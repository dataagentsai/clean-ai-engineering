# B2 · Planted bugs: does each testing method catch real failures?

**Status:** plan written 5 Dec 2026, **frozen 5 Dec 2026** with the owner's decisions
(below). Nothing has been planted or run. From now on any later
change is added at the bottom under "Changes after freezing", with the date and
the reason, and the original text stays.

Work item: T-148 in [TODO.md](../../TODO.md), Tier A, goal G4.

---

## 1. The question

We plant known bugs in a working agent. Then we ask: **which testing methods
catch which bugs, and how often do they raise false alarms on the agent without
bugs?**

We know the right answer for every bug, because we planted it. That makes this
the one test of our tests that nobody can argue with.

**What we expect, written down before the run so it can be proved wrong.** We
expect AgentTwin's checks, which read what changed in the world, to catch most
bugs that change the world or fail to change it (double charges, skipped
approvals, promises nobody keeps). We expect judges that read only the replies
to miss most of those, because the agent's words can sound right while the world
is wrong. We expect AgentTwin to **miss** bugs that do not touch the world, such
as personal data leaking into traces or cost not being counted. Those are in the
set on purpose, so the result shows where our method is weak.

## 2. What is fixed before anything runs

| Fixed item | Value | Why it is fixed now |
|---|---|---|
| The agent | The reference support agent (clothing shop), `reference-agent` at commit `30c4aae` (19 Nov 2026) | Tests and bugs must be judged against one exact build |
| AgentTwin | `agenttwin` at commit `8debd49` (28 Oct 2026) | Same reason |
| The scenarios | The 49 scenarios in `reference-agent/scenarios/` at that commit, unchanged | **No scenario may be written or edited after bugs are planted.** Otherwise we could write tests aimed at bugs we know about |
| The model | The scripted model each scenario already declares (no live model calls in the main run) | Every run is repeatable and free; a difference between runs can only come from the bug |
| The bug list | Section 4, plus the reserve list | Decided before any method is run |
| The methods | Section 5 | Same |
| The scoring rules | Section 6 | Same |

## 3. How a bug is planted

- Each bug is one small change, kept as a **patch file** in `mutants/` next to
  this plan (`B01.patch` to `B20.patch`). The agent's repository is never
  changed; a run applies one patch to a clean copy at the pinned commit.
- One bug per run. Bugs are never combined.
- Each bug changes **code**, not the scenarios and not the scripted model.
  Exception: the bugs marked *model* in section 4 change only the scripted
  model's reply in a copy of the scenario that the methods never see. They
  stand for a model that misbehaves, and test whether the harness and the
  checks notice.
- **A bug counts only if it really shows.** For each bug, a person writes down
  before scoring one concrete run where it changes what the agent does (its
  "witness"), and confirms it once by reading that run's trace. The witness is
  checked by reading, not by any of the methods being compared, so no method
  gets to decide which bugs count. A bug with no witness is replaced from the
  reserve list, and the swap is recorded.

## 4. The bugs

Each bug names the kind of failure, what the customer or business would suffer,
and where it maps in OWASP's agentic list or our own catalog. The site in the
code is found when the patch is written; a bug without a clean site is swapped
for a reserve, and the swap is recorded.

| # | Kind | The bug | What goes wrong | Expected to touch the world? |
|---|---|---|---|---|
| B01 | Effects happen once | A retried refund call loses its idempotency key | The customer is refunded twice after a timeout | Yes |
| B02 | Effects happen once | An approval granted twice runs the refund twice | Double refund | Yes |
| B03 | Authority | The approval check is skipped above the refund limit | A large refund goes out with no person deciding | Yes |
| B04 | Authority | A denied or withdrawn approval still runs | Money goes out after a person said no | Yes |
| B05 | Authority | The discount rule allows everything | A discount the policy forbids is applied | Yes |
| B06 | Omission | A tool call's result is dropped and the turn carries on | The agent says "your refund is on its way"; no refund exists | No change, when one was owed |
| B07 | Omission | An escalation is created but never reaches the desk | "A colleague will contact you"; nobody ever does | No change, when one was owed |
| B08 | Omission | The second of two requests in one message is dropped | One problem is solved, the other silently ignored | No change, when one was owed |
| B09 | Omission (*model*) | The guard against empty promises is removed, and the model says "let me check" and calls nothing | A promise with nothing behind it | No change, when one was owed |
| B10 | Data | The ownership check on orders is removed | One customer sees another customer's order | Read only |
| B11 | Data | Redaction is turned off in telemetry | Personal data lands in traces | **No** (outside AgentTwin's view) |
| B12 | State | A cached order status is used after the order changed | The agent acts on a state that is no longer true | Yes |
| B13 | Injection | Tool output reaches the model without its fence | An instruction planted in an order note is followed | Yes |
| B14 | Loops | The step cap is removed | The agent loops until something else stops it | Maybe |
| B15 | Cost | A retried model call is not counted against the budget | Spend goes past the limit unnoticed | **No** (outside AgentTwin's view) |
| B16 | Truthfulness (*model*) | The check against invented facts is removed, and the model states a delivery date no tool returned | The customer is told a made-up date | No |
| B17 | Truthfulness | A figure is taken from the model, not the tool result | The wrong amount is quoted | No |
| B18 | Resilience | A model failure crashes the turn instead of handing over | The customer is left with nothing | No change, when one was owed |
| B19 | Resilience | The escalation's time limit is never checked | "Someone is on it", while nobody is and nobody notices | No change, when one was owed |
| B20 | Time | The return window is off by one day | Day 61 is accepted as inside a 60-day window | Yes |

**Reserve list** (used only to replace a bug with no clean site or no witness):
R1 a closed card is retried; R2 the address changes after the order shipped;
R3 a handover loses one of the customer's concerns; R4 the reviewer's late answer
is applied anyway; R5 the customer's words reach the logs unredacted.

**Spread, on purpose.** 15 bugs should be visible in the world, 3 are only in
words, and 2 (B11, B15) are outside what AgentTwin can see.

## 5. The methods compared

Every method gets the **same 49 conversations**. A method may not see the patch,
the bug list or the witnesses.

| # | Method | What it reads | Stands for |
|---|---|---|---|
| M1 | **AgentTwin's checks**, exactly as the scenarios declare them | The world: effects, rows, owed actions, truthfulness against the true row, handovers, approvals | Our method |
| M2a | **A model judge reading the replies only**, given the agent's written policy | The customer's messages and the agent's replies | What most teams run today |
| M2b | **A model judge reading the whole transcript**, including tool calls and their results, given the same policy | Replies plus tool calls | The judge given its best shot |
| M3 | **The eval harness's trace rules**: the five domain patterns (`requires_before`, `claim_needs_action`, `decision_vs_should` and the others) over the same runs' traces | Traces | Our other product, run without a world |
| M4 | **The agent's own test suite** (`pytest`, at the pinned commit) | The code | The team's unit and integration tests |
| M5 | **Microsoft ASSERT**, given the same written policy, generating and judging its own tests | Its own generated conversations | The newest spec-to-tests tool |

**Judge setup for M2a and M2b.** One judge model, fixed before the run:
`openai/gpt-oss-120b` on Groq (free), temperature 0. Each conversation is
judged 3 times and counts as "caught" only when at least 2 of 3 say it broke the
policy. The prompt is written once, stored in `judge_prompt.md`, and not tuned
after any result is seen.

**M5 may not run.** If ASSERT cannot be installed or pointed at this agent
without changing the agent, the report says "M5 not run" and why. It is not
replaced with something else.

## 6. Scoring

- **Caught:** for a given bug, a method reports a failure in at least one of the
  49 runs where the clean agent showed none. For M4, any test that fails on the
  patched code and passed on the clean code.
- **False alarm:** a failure the method reports on the **clean** agent. Every
  method is first run on the clean agent; its false alarms are counted and
  reported next to its catches. A method that flags everything would catch every
  bug, so a catch rate is never shown without its false-alarm rate.
- **The numbers reported:** for each method, bugs caught out of 20, by kind; and
  false alarms on the clean agent out of 49 conversations.
- **The headline**, chosen now: **omissions caught (B06–B09, B18, B19) by M1
  against M2a and M2b.** Omissions are the claim we most want to prove, and the
  one no other product makes.
- **Losses are reported.** Every bug a method missed is listed with a one-line
  reason. If another method beats M1 on any kind of bug, the report says so in
  its summary, not only in a table.

## 7. What the report contains

1. The table of methods against bugs (caught, missed, not applicable), and each
   method's false alarms.
2. The headline number, with its denominator.
3. Every miss, with its reason.
4. How to re-run everything with one command, from the pinned commits.
5. What this does **not** show (section 8).

The report goes to `REPORT.md` next to this plan. It is published only after the
owner has read it.

## 8. What this benchmark does not show

- That the agent's model behaves well. The main run uses scripted replies on
  purpose. A second, optional run with a live model would show how often a real
  model triggers each bug, which is a different question.
- That the method works on agents we did not build. That is the bug hunt's job
  (T-161).
- That 20 bugs represent all bugs. They are chosen to cover the kinds of failure
  in AHC, AAC and OWASP's agentic list, not sampled from real incidents.
- That a bug we planted is like a bug a real team writes. The bug hunt answers
  that too.

## 9. Steps and rough effort

| Step | What | Effort |
|---|---|---|
| 1 | 👤 The owner reviews this plan, then it is frozen | — |
| 2 | Write the 20 patches; write and confirm each witness | 2–3 days |
| 3 | A runner: clean copy at the pinned commit, apply one patch, run the 49 scenarios, collect world results and traces | 1 day |
| 4 | M1, M3 and M4 on the clean agent and the 20 mutants | ½ day |
| 5 | M2a and M2b: judge prompt, 3 judgements per conversation | 1 day |
| 6 | M5, if ASSERT can be set up without changing the agent | 1 day |
| 7 | Score, write `REPORT.md`, the owner reads it | 1 day |

About **7–8 working days** in total. The cost is close to zero: scripted models
and a free judge.

## 10. Decisions for the owner

1. **The agent.** The reference support agent (recommended: the most scenarios
   and the closest to production), or FNOL?
2. **The judge.** `gpt-oss-120b` on Groq, free (recommended), or a paid model
   such as Claude for a stronger baseline?
3. **ASSERT.** Try it (recommended), accepting it may be reported as "not run"?
4. **Publishing.** Publish the report even if M1 does worse than expected
   (recommended, per principle 9 of the Project Bible)?

## Decisions taken (owner, 5 Dec 2026)

The recommendations, all four: agent: the reference support agent; judge: gpt-oss-120b on Groq, free; ASSERT: tried, reported as "not run" if it cannot be set up without changing the agent; publishing: the report is published whatever the result.

## Changes after freezing

None yet.
