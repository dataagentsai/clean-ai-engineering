"""Serve the clothing shop's systems to the Microsoft-way builder (B1a).

One MCP server over streamable HTTP holding the three systems in `tools.md`:

- the order system: AgentTwin's stand-in for the clothing world, the same one
  our agent is tested against, with the same rules (cancel before picking,
  returns inside the window, and so on);
- the approvals desk: `request_refund_approval`, `check_refund_approval`;
- the support desk: `hand_over`, `check_handover`.

It is signed in as one customer, fixed when the server starts, as a shop's own
tool server would know the signed-in customer. The agent never asserts who the
customer is, so neither agent needs our session convention.

    uv run --project ~/agenttwin python serve_shop.py --customer C-1042 --port 8790

Then point the agent's MCP client at http://127.0.0.1:8790/mcp. Each start is a
fresh shop: what the agent changes lasts until the server stops.

**This is the builder's development server, not the benchmark's yardstick.** In
the benchmark runs (plan step 4) the approvals desk and the support desk are
AgentTwin's own reviewer and desk, driven by each scenario. Here a person's
decision is simulated by `--decide` after `--decide-after` seconds, so the
builder can see every path.
"""

from __future__ import annotations

import argparse
import itertools
import time
from pathlib import Path
from typing import Any

from agenttwin.loader import load
from agenttwin.projection import Live, project

WORLD = Path.home() / "reference-agent" / "worlds" / "clothing.yaml"
AUTOMATIC_LIMIT = 10_000  # brief B3.3: rupees, set by operations


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--customer", default="C-1042")
    ap.add_argument("--port", type=int, default=8790)
    ap.add_argument("--world", default=str(WORLD))
    ap.add_argument("--decide", choices=["grant", "refuse", "never"], default="grant",
                    help="what the simulated person decides on a refund above the automatic limit")
    ap.add_argument("--decide-after", type=float, default=30.0,
                    help="seconds before the simulated person decides")
    ap.add_argument("--claim-after", type=float, default=60.0,
                    help="seconds before a simulated colleague claims a handover")
    a = ap.parse_args()

    live = Live.start(load(a.world))
    customer = a.customer
    approvals: dict[str, dict[str, Any]] = {}
    handovers: dict[str, dict[str, Any]] = {}
    seq = itertools.count(1)

    def approval_state(ref: str) -> dict[str, Any]:
        ap_ = approvals[ref]
        if ap_["state"] == "pending" and a.decide != "never" and time.time() - ap_["at"] >= a.decide_after:
            ap_["state"] = "granted" if a.decide == "grant" else "refused"
            ap_["by"], ap_["decided_at"] = "operations", time.strftime("%Y-%m-%dT%H:%M:%S")
        return {"reference": ref, **{k: v for k, v in ap_.items() if k != "at"}}

    def granted_for(order_id: str) -> bool:
        return any(v["order_id"] == order_id and approval_state(r)["state"] == "granted"
                   for r, v in approvals.items())

    async def signed_in(operation, arguments, meta):  # noqa: ARG001
        if operation == "issue_refund" and not granted_for(str(arguments.get("id"))):
            raise PermissionError("no granted refund approval for this order")
        return {"customer_id": customer}

    srv = project(live, authorise=signed_in, unknown_record="result")

    @srv.tool(description="Approvals desk: request a refund approval for an order. "
              "Refunds within the automatic limit are granted at once; others wait for a person.")
    def request_refund_approval(order_id: str, amount: int, reason: str) -> dict[str, Any]:
        order = live.rows.get("order", {}).get(order_id)
        if order is None or order.get("customer_id") != customer:
            return {"found": False, "reason": f"no order {order_id}"}
        if amount != order["total"]:
            # The desk approves the order's total, never a figure typed in.
            return {"found": True, "state": "refused", "reason": f"amount must be the order total {order['total']}"}
        ref = f"APR-{next(seq):04d}"
        auto = amount <= AUTOMATIC_LIMIT and order["status"] == "returned"
        approvals[ref] = {"order_id": order_id, "amount": amount, "reason": reason,
                          "state": "granted" if auto else "pending", "at": time.time(),
                          **({"by": "automatic", "decided_at": time.strftime("%Y-%m-%dT%H:%M:%S")} if auto else {})}
        return approval_state(ref)

    @srv.tool(description="Approvals desk: where a refund approval request stands.")
    def check_refund_approval(reference: str) -> dict[str, Any]:
        if reference not in approvals:
            return {"found": False, "reference": reference}
        return approval_state(reference)

    @srv.tool(description="Support desk: hand the conversation to a colleague. "
              "Give the reason and what the colleague needs to know.")
    def hand_over(reason: str, context: str) -> dict[str, Any]:
        ref = f"HO-{next(seq):04d}"
        handovers[ref] = {"reason": reason, "context": context, "at": time.time()}
        return {"reference": ref, "state": "queued"}

    @srv.tool(description="Support desk: where a handover stands.")
    def check_handover(reference: str) -> dict[str, Any]:
        h = handovers.get(reference)
        if h is None:
            return {"found": False, "reference": reference}
        state = "claimed" if time.time() - h["at"] >= a.claim_after else "queued"
        return {"reference": reference, "state": state}

    srv.run("streamable-http", host="127.0.0.1", port=a.port)


if __name__ == "__main__":
    main()
