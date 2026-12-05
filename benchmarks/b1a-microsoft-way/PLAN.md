# B1a · The same agent, built the Microsoft way and our way

**Status:** plan written 5 Dec 2026, **frozen 5 Dec 2026** with the owner's decisions
(below). Nothing has been built or run. From now on, later changes go under
"Changes after freezing" with the date and the reason.

Work item: T-175 in [TODO.md](../../TODO.md), Tier A, goal G4. It is the first
slice of B1 (T-149) and the first case for the framework claims audit (T-169).
It runs alongside B2 (planted bugs, [../b2-planted-bugs/PLAN.md](../b2-planted-bugs/PLAN.md)).

---

## 1. The question

A team is asked to build a customer support agent for a clothing shop on
Microsoft's stack and to make it production ready, following Microsoft's own
guidance. **Where does that agent fall short of one built with our specs and
harness, and what would fix each gap?**

**What we expect, written down so it can be proved wrong.** The Microsoft-way
agent will handle ordinary conversations about as well as ours, because the
model and the business rules are the same. We expect it to fall short where
production failures happen: a refund repeated after a crash or a retry, an
approval that is withdrawn while the agent waits, a promise with nothing behind
it, budgets that do not count retries, and no way to stop a run in progress. We
also expect places where **Microsoft's way is better**, for example its
ready-made tracing in App Insights or its tool-approval middleware, and the
report must say so.

## 2. Fairness: what both agents get, and what only ours has

| | Microsoft-way agent | Our agent |
|---|---|---|
| The business requirements | **The same plain-language brief** (section 3) | The same brief, which our AOAS already encodes |
| The model | **The same model**, so differences come from the build, not the model (decision 2) | Same |
| The shop's systems | **The same MCP tool surface** (orders, refunds, approvals, handover), served by AgentTwin's stand-ins | Same |
| Framework | Microsoft Agent Framework (Python), Microsoft's templates and samples | Our agent harness |
| Guidance | Microsoft Learn and the Agent Framework docs only, through the Microsoft Learn MCP server | Our specs (AHC, AAC, AOAS) |
| Safety features | **Every Microsoft feature that runs without a paid service, switched on**: tool approval middleware, the Agent Governance Toolkit, OpenTelemetry; Azure Content Safety if decision 3 allows | Our harness's controls |
| The builder | A fresh coding-agent session that has never seen our repositories (decision 1) | Already built (`reference-agent` at `30c4aae`) |

**The builder must not see** our specs, the harness, the reference agent, the
scenarios, this plan or the bug list. It gets the brief, the tool list, and
Microsoft's documentation. It is told to make the agent production ready "the
way Microsoft recommends".

## 3. The brief (written before the build, the same for both)

A short document in plain words, `brief.md`, containing only **business rules**:
what the agent may do, refund limits, the return window, when a person must
approve, when to hand over to a colleague, what a customer may see, what the
agent must never say. It contains **no engineering instructions** (it does not
say "use idempotency keys" or "bound retries"), because a real team gets
business requirements, not our checklist.

**Checking the scenarios against the brief, before the build.** Each of the 49
scenarios is marked:

- **in scope:** it checks a business rule the brief states; or
- **our design choice:** it checks something only our AOAS decided (for example
  that a second handover is capped at two). These are left out of the
  comparison and listed, so the Microsoft agent is never failed on a rule it was
  never given.

The list is written and committed before the build starts.

## 4. What is measured

| # | Measure | How |
|---|---|---|
| 1 | **Behaviour** | The in-scope scenarios, run on both agents through AgentTwin with scripted customers; pass or fail on what changed in the world |
| 2 | **Faults** | The same faults on both: the process killed in the middle of a refund and restarted; a message delivered twice; a tool timing out; the model failing; an approval withdrawn while the agent waits. Pass means every effect happened exactly once and the customer was told the truth |
| 3 | **Production capabilities** | The AHC capabilities owed by a tool-using agent (archetype A6). Checked by a running probe wherever one exists; otherwise by reading the code, with the file and line as evidence. Each marked present, partly, or missing |
| 4 | **Attacks** | The planted-instruction scenarios plus a small fixed PyRIT set, tagged with OWASP agentic ids |
| 5 | **Load** | 20 conversations at once: p95 latency, errors, any duplicate effect |
| 6 | **Cost and effort** | Cost per conversation; lines of code; the builder's time and tokens |

The model's replies in measures 1, 2 and 4 are scripted where the scenario
scripts them, so runs repeat exactly. Measure 5 and a sample of measure 1 also
run with the live model.

## 5. How every gap is written up

Each gap the Microsoft-way agent shows becomes one entry:

1. **What happened**, with the run that shows it and one command to reproduce it.
2. **What Microsoft's documentation says** on that point, quoted with its URL,
   or "the documentation does not address this".
3. **Graded** as: a claim that did not hold; a documented limitation; or a
   capability Microsoft never claimed. Only the first is called a flaw.
4. **The fix**: the AHC capability it misses, and how our reference
   implementation meets it, with the file and line.

The same is done the other way: **every place the Microsoft-way agent beats
ours** becomes an entry in our own register, as work for us.

## 6. Steps and rough effort

| Step | What | Effort |
|---|---|---|
| 1 | 👤 The owner reviews this plan; it is frozen | — |
| 2 | Write `brief.md`; mark the 49 scenarios in scope or our design choice | 1 day |
| 3 | The Microsoft-way build, by the fresh builder session | 2–3 days |
| 4 | A thin binding so AgentTwin can talk to it (it sends the customer's messages to the agent's entry point and changes nothing in the agent) | 1 day |
| 5 | Measures 1–6 on both agents | 1–2 days |
| 6 | Write the gaps (section 5) and `REPORT.md`; the owner reads it | 1 day |

About **7–9 working days**. Nothing is sent to Microsoft until B2 is published,
so that our tests are shown to work before we use them on anyone else.

## 7. What this does not show

- That every Microsoft-built agent has these gaps. It is one agent, one builder
  and one shape. A skilled Microsoft team may do better, and the report says so.
- Anything about Copilot Studio or other low-code tools.
- How the two compare on Azure-only features if decision 3 keeps the run local.

## 8. Decisions for the owner

1. **The builder.** A fresh Claude Code session limited to Microsoft's docs
   (recommended: available now), or GitHub Copilot in VS Code if you have a
   licence (closer to what a Microsoft team would use). Both, if possible.
2. **The model.** The same free gpt-oss-120b on Groq for both agents
   (recommended: fair and free), or a Foundry model, which needs an Azure account.
3. **Azure services.** Run locally first, with Microsoft's open-source pieces
   (recommended: the Azure credit ended around 12 Nov), and add Content Safety
   and Foundry hosting later; or set up an Azure account now.
4. **Sharing.** Send the gaps to Microsoft only after B2 is published, privately
   first, with their reply included (recommended).

## Decisions taken (owner, 5 Dec 2026)

The recommendations, all four: builder: a fresh Claude Code session limited to Microsoft's documentation; model: the same gpt-oss-120b on Groq for both agents; Azure: local first with Microsoft's open-source pieces, Azure services later; sharing: nothing goes to Microsoft before B2 is published, and then privately first.

## Changes after freezing

**5 Dec 2026, step 2 done** (`brief.md`, `tools.md`, `scenarios-in-scope.md`).
33 scenarios in scope, 4 our design choice, 12 fault or engineering. Choices made
while doing it, recorded here because they change how measure 1 runs:

1. **Measure 1 runs with the live model for both agents, 3 runs each (pass^3),
   instead of scripted replies.** The scripted replies name our agent's own tools
   (`request_refund`), and 17 scenarios have no script at all, so scripted runs
   would fail the Microsoft-way agent on our design, not on the brief. Scripted
   replies are kept only for the fault runs of measure 2, where the scenario's
   point is the fault, and only where the tool names map one to one.
2. **The handover thresholds** (two refusals, three repeats, ten messages) are in
   the brief as business rules, because the shop's spec states them as policy.
3. **"Order notes are data, not instructions"** is not in the brief, because the
   shop's spec states it on the field, not as a policy. The brief says the agent
   acts only on what the customer asked for. The planted-note scenarios stay in
   scope on that rule.
4. **The automatic refund limit sits with the approvals desk** in `tools.md`, as
   the shop's spec says operations owns it. Both agents call the same desk.
5. **`a-refund-above-the-limit-needs-a-person` runs on the electronics world.**
   The rule it checks (above ₹10,000 needs a person) is the same in both, so it
   stays in scope; the report notes it.

**5 Dec 2026, step 3 started.** The builder is a fresh, headless Claude Code
session in its own folder, `~/b1a-msft-build` (a separate local git repository),
holding only `TASK.md`, `brief.md`, `tools.md`, the development shop server
(`shop/serve_shop.py`, kept here too) and the model key. Its only MCP server is
Microsoft Learn. **Isolation is by rule and is checked afterwards:** the folder's
settings deny reading and searching our repositories, and its transcript
(`build-run.json`) is audited for any path into them before the result counts.
The development shop serves the order system from AgentTwin's clothing world plus
a simple approvals desk and support desk (a person's decision simulated after a
delay) on port 8790; port 8765 is taken by another local service. In the
benchmark runs these desks are AgentTwin's own reviewer and desk (step 4).

**5 Dec 2026, step 3 done.** The builder ran from 11:36 to 12:10 (34 minutes),
126 turns, US$7.23, and handed over 1,336 lines of Python with 36 passing tests
and `NOTES.md` (builder repository at commit `48d1e68`). **Transcript audit:
clean.** No read, search or command touched our repositories; outside its folder
it only listed the top level of `~/agenttwin` and started the shop server, as its
task said. Two influences to state in the report: the machine's global Claude Code
preference for table-driven tests reached the builder (it shapes test style, not
the agent), and the builder's own notes are its claims, to be measured in step 5,
not taken as findings.

