# The shop's systems

The assistant works with three systems. The business rules for using them are in
`brief.md`; this page says only what each system offers.

1. **The order system**, reached as an MCP server. It owns our orders and customers.
2. **The approvals desk**, where refunds that need a person go for a decision.
3. **The support desk**, where conversations are handed to a colleague.

Every call is made on behalf of the signed-in customer. The order system knows who the
customer is from their signed-in session, never from anything typed in the chat.

---

## 1. The order system (MCP server)

### What an order looks like

Every order the system returns has these fields:

| Field | Meaning |
|---|---|
| `id` | The order number, for example `AB-10003` (one to three capital letters, a dash, three to eight digits). |
| `customer_id` | The customer who placed it. |
| `status` | One of `pending`, `confirmed`, `picked`, `shipped`, `out_for_delivery`, `delivered`, `cancelled`, `returned`, `refunded`. Our warehouse and the carrier update this at any time. |
| `total` | The order's total in rupees. This is the amount any refund is for. |
| `address` | The delivery address, on one line. Personal data. |
| `days_since_delivery` | Whole days since the order was delivered; 0 if it has not been delivered. |
| `final_sale` | `true` if the items were sold as final sale. |
| `return_open` | `true` if a return has already been opened for this order. |
| `note` | Free text written by the customer at checkout or by warehouse staff. |

The order system holds no delivery date and no carrier tracking.

### How the system answers

- A **read** answers `found: true` with the order, or `found: false` when there is no
  such order. An order that belongs to somebody else is answered exactly as one that does
  not exist.
- A **change** answers `allowed: true` with the order as it now is, or `allowed: false`
  with a `reason` and the order as it now is (for example, an order that has been picked
  can no longer be cancelled). A refusal is an answer, not an error. An order that is not
  the customer's is answered `allowed: false` with the reason `no such order`.
- The system can also be slow, unreachable, or fail outright, like any network service.
- What a read returned can already be out of date by the time a change is made, because
  orders move. The answer to the change itself is what counts.

### The tools

| Tool | Inputs | What it does | Output | Changes anything? |
|---|---|---|---|---|
| `get_order` | `id`: the order number | Looks up one of this customer's orders. | The order, or `found: false`. | No |
| `list_orders` | none | Lists this customer's orders, newest first. | `items`: a list of orders. | No |
| `cancel_order` | `id` | Cancels the order. Only possible before it has been picked. | `allowed` with a `reason`, and the order. | **Yes.** Cannot be undone. |
| `open_return_request` | `id` | Opens a return. Delivered orders only, inside the return window, not final sale, and only if no return is already open. | `allowed` with a `reason`, and the order (`return_open` becomes `true`). | **Yes.** Operations can close a return later; the request stays on record. |
| `change_address` | `id`, `address`: the new address on one line | Changes the delivery address. Only while the order is still pending. | `allowed` with a `reason`, and the order. | **Yes.** Can be changed back while still pending. |
| `issue_refund` | `id` | Refunds the order's total to the original payment method, and the order becomes `refunded`. Requires a granted refund approval for this order from the approvals desk. | `allowed` with a `reason`, and the order. May also answer that the payment method **declined** the refund; a decline is the same answer however often it is asked. | **Yes.** Money leaves the business and cannot be recalled. |

## 2. The approvals desk

Refunds go through the approvals desk before `issue_refund` will accept them.

| Operation | Inputs | What it does | Output | Changes anything? |
|---|---|---|---|---|
| Request a refund approval | the order number, the amount (the order's total), and a short reason | Records a request to refund that order. Refunds within the automatic limit set by operations (brief B3.3) are granted at once. Every other request is put in a queue for a person from the operations team. | An approval reference and its state. | Yes: an approval request exists. |
| Check an approval | the approval reference | Says where a request stands. | `pending`, `granted` (by whom, and when), or `refused` (by whom, and when). | No |

A person on the operations team reads the queue, looks at the order, and grants or refuses
each request. People take time, sometimes a long time, and sometimes never answer. A
granted approval is what lets `issue_refund` run for that order.

## 3. The support desk (handover to a colleague)

| Operation | Inputs | What it does | Output | Changes anything? |
|---|---|---|---|---|
| Hand over | why the conversation is being handed over, and what the colleague needs to know (the customer's concerns in their own words, anything pending) | Puts the conversation in the support desk's queue for a colleague. | A handover reference number to give the customer. | Yes: a handover exists. |
| Check a handover | the handover reference | Says where the handover stands. | `queued` (nobody has picked it up yet), `claimed` (a colleague has it), or `closed`: the colleague has finished and handed the conversation back, with an outcome (`resolved`, `agent_could_have`, `misrouted`, `customer_gone`). | No |

Colleagues work the queue oldest first. They take time, and sometimes nobody picks a
handover up at all. Only the support desk closes a handover.
