# AgentTwin peers: market scan, December 2026

Date of scan: 5 December 2026. About 27 searches and fetches were made. Every claim either has a URL next to it or is marked "(unverified, background knowledge)". Funding figures and customer claims are what the companies or the press reported. They have not been checked independently.

## What we are comparing against

AgentTwin is a simulated world for testing AI agents before release. It reads a written agent spec and generates stand-in versions of the business systems the agent uses. These stand-ins keep state and enforce the spec's business rules in code, so they refuse what the real system would refuse. No LLM plays the API. AgentTwin judges the agent by what changed in the world state. It also runs "owed" checks, which catch actions the agent promised or was required to take but never took. One world format drives mock, record/replay, real and shadow modes. Faults and attacks are injected into the world itself, and reliability is reported as pass^k.

## Comparison table

Column meanings:
- "Simulates" says whether the product simulates the user, the systems, or both.
- "Rules" says whether the simulated systems enforce hard rules in code or are played by an LLM.
- "By state?" says whether the agent is judged by the end state of the world.
- "Omissions?" says whether the product checks for owed actions that were never taken.
- "From your spec?" says whether the world is generated from the customer's own spec or comes from fixed benchmark domains.

| Product | Simulates | Rules enforced or LLM-played | By state? | Omissions? | From your spec? | Overlap | Verdict for us |
|---|---|---|---|---|---|---|---|
| **Veris AI** (startup) | Both. Mock tools, "realistic state transitions" and simulated users ([Microsoft Foundry blog](https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/how-veris-ai-and-lume-security-built-a-self-improving-ai-agent/ba-p/4504424)). Its SDK has a `@veris.mock()` decorator, plus a spy mode that runs the real function and logs it ([PyPI](https://pypi.org/project/veris-ai/1.10.0/)). | Not stated publicly. The decorator design suggests responses are generated, probably by an LLM (unverified). | Partly. It uses LLM judges plus code verifiers over "full trajectories" ([Foundry blog](https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/how-veris-ai-and-lume-security-built-a-self-improving-ai-agent/ba-p/4504424)). | No evidence. | Partly. Scenarios are expanded from production failures, not from a spec. | High | **Compete.** This is the closest commercial "digital twin" pitch. Our differences are rules enforced in code from the spec, owed checks, and being open. |
| **Rystic** (YC F26) | Systems. It offers local simulators of Slack, Stripe, Google Drive and 14 more ([YC](https://www.ycombinator.com/companies/rystic), [Fondo](https://fondo.com/blog/rystic-gives-ai-agents-a-rehearsal-before-they-touch-production)). | Stateful. It reports fidelity against the live API, for example 99.1% agreement with Stripe over 1,813 checks, rechecked daily ([Fondo](https://fondo.com/blog/rystic-gives-ai-agents-a-rehearsal-before-they-touch-production)). Whether it runs on code or an LLM is not stated. | Largely. Developers inspect what changed ([Fondo](https://fondo.com/blog/rystic-gives-ai-agents-a-rehearsal-before-they-touch-production)). | No evidence. | No. It clones public SaaS APIs, not your own business rules. It can be seeded from recorded traces. | Medium-high | **Integrate, and watch it.** It is a good source of stand-ins for third-party SaaS. It does not model the customer's own order or refund rules. Seed funding is reported at $125k ([Dealroom](https://app.dealroom.co/companies/rystic), unverified). |
| **Plurai** (startup) | Both. It builds a "digital twin of the agent and its operating environment" from the customer's knowledge bases, tools and policies ([Unite.AI](https://unite.ai/plurai-raises-13m-seed-and-opens-ai-agent-simulation-platform)). | Not stated. Mocked services and world state can be reset between runs. | Not stated. It flags policy violations, incorrect actions and failed tasks. | No evidence. | **Yes, partly.** It builds from your policies and tools. | High | **Compete.** It is the closest match for "generated from your spec". It raised a $13M seed led by Team8 and went GA in November 2026 ([Dealroom](https://dealroom.co/news/172033-plurai-raises-13m-seed-to-stress-test-ai-agents-before-launch/)). |
| **Raindrop Simulations** | Both. It "rebuilds an agent's production environment" including tools, APIs and databases ([i-Scoop summary](https://www.i-scoop.eu/raindrop-simulations/), [New Stack headline](https://thenewstack.io/raindrop-simulations-ai-agents/)). | Not stated. The New Stack article body could not be fetched. | Compares runs with production history ([search summary of New Stack](https://thenewstack.io/raindrop-simulations-ai-agents/)). | No evidence. | Built from production traces, not from a spec. | Medium-high | **Compete.** It starts from observability. It was in public beta in November 2026, with total funding of about $50M ([TNW](https://thenextweb.com/news/raindrop-series-a-50m-crv-agent-failures-simulations)). |
| **τ-bench / τ²-bench** (Sierra, open source) | Both. It has an LLM user, and in τ² the user can also call tools ("dual control") ([repo](https://github.com/sierra-research/tau2-bench)). | **Enforced.** Tools are code over a database. The policy is written text that the agent must follow, and the database refuses invalid operations (the code-tools detail is background knowledge, unverified). | **Yes.** It compares the final database with the expected database ([τ-bench paper](https://export.arxiv.org/pdf/2406.12045)). It also checks expected actions, plus an LLM judge for "communicate" and NL assertions ([repo](https://github.com/sierra-research/tau2-bench)). | Indirectly. A missing write shows up as a database mismatch, but no explicit "owed" ledger exists. | No. Fixed domains (airline, retail, telecom, banking_knowledge, intake). New domains can be contributed by hand ([repo](https://github.com/sierra-research/tau2-bench)). | High (method) | **Adopt.** Use its domain format, pass^k and database-diff grading as the reference and as a conformance target. Do not rebuild it. |
| **AWS Strands ToolSimulator** | Systems (tools), with a separate user simulator. | **LLM-played**, with shared state across tools through `share_state_id` and an `initial_state_description` ([Strands docs](https://strandsagents.com/docs/user-guide/evals-sdk/simulators/tool_simulation/), [AWS blog](https://aws.amazon.com/blogs/machine-learning/toolsimulator-scalable-tool-testing-for-ai-agents/)). | Uses goal-success evaluators. Not judged by state. | No. | No. | Medium | **Ignore as a core piece.** It is the "LLM plays the API" approach that AgentTwin rejects. It could serve as a fallback for tools that have no spec. |
| **Guardrails AI Snowglobe** | Mostly user. Persona-driven conversations, with tool calls intercepted and answered by Snowglobe ([docs](https://guardrailsai.com/snowglobe/docs/tools/overview)). | The mock tool responses appear LLM-generated (unverified, the concepts page returned 404). | No. | No. | No. | Low-medium | **Ignore.** A commercial user simulator. LangWatch Scenario covers this need in open source. |
| **LangWatch Scenario** (open source) | User. | Not applicable. It has no system simulation. | Through custom assertions on scenario state (tool calls) plus an LLM judge ([GitHub](https://github.com/langwatch/scenario)). | No. | No. | Low | **Adopt (already planned)** as the user simulator. |
| **Google ADK user simulation** | User, with conversation plans and personas ([ADK docs](https://adk.dev/evaluate/user-sim/)). | Not applicable. | No. | No. | No. | Low | **Ignore.** It is tied to ADK. |
| **LangSmith multi-turn simulation** | User, through openevals ([docs](https://docs.langchain.com/langsmith/multi-turn-simulation)). | Not applicable. | No. It uses LLM judges on threads. | No. | No. | Low | **Ignore.** It could be an export target for traces. |
| **Azure AI Evaluation Simulator / AdversarialSimulator** | User, including adversarial users ([MS Learn](https://learn.microsoft.com/en-us/azure/ai-studio/how-to/develop/simulator-interaction-data)). | Not applicable. | No. | No. | No. | Low | **Ignore.** PyRIT already covers attacks. |
| **Microsoft ASSERT** (open source, June 2026) | User. It generates test cases from a natural-language spec ([GitHub](https://github.com/microsoft/ASSERT/), [TechCrunch](https://techcrunch.com/2026/06/02/new-microsoft-tool-lets-devs-spin-up-ai-behavior-tests-using-text-descriptions/)). | Not applicable. It has no world simulation. | No. An LLM judge scores each conversation against the policies. | No. | **Yes**, a spec turned into a taxonomy and then into tests. | Medium | **Integrate.** Its spec-to-taxonomy-to-tests step can feed AgentTwin scenarios. The world and the state-based judging are ours. |
| **Coval** | Mostly user (voice and chat) ([TechCrunch](https://techcrunch.com/2025/01/23/coval-evaluates-ai-voice-and-chat-agents-like-self-driving-cars)). | Not applicable. | No (unverified). | No. | No. | Low | **Ignore.** It is a voice QA platform. It raised a $28M Series A led by Norwest, $31M in total ([TNW](https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing)). |
| **Cekura** | User (voice) | Not applicable. | No (unverified). | No. | No. | Low | **Ignore.** It raised about $2.4M. This figure came from a search summary with no primary source, so treat it as unverified. |
| **Hamming** | User (voice) | Not applicable. | No (unverified). | No. | No. | Low | **Ignore.** It raised a $3.8M seed ([Axios](https://www.axios.com/pro/media-deals/2024/12/18/hamming-ai-voice-agent-testing)). |
| **Bluejay** | User ("replicas of your real customers") ([Homebrew](https://homebrew.co/blog/2025/08/27/ai-models-are-evolving-fast-but-their-use-is-gated-by-how-easy-it-is-to-test-bluejay-makes-testing-voice-and-text-ai-agents-easy-with-a-usd4-million-seed)). | Not applicable. | No. | No. | No. | Low | **Ignore.** It raised a $4M seed. |
| **Simulithic** (YC F26) | User, built from session data ([YC](https://www.ycombinator.com/companies/simulithic)). | Not applicable. | No. | No. | No. | Low | **Ignore.** |
| **Collinear (SimLab)** | Both. It offers enterprise API sandboxes (Jira, ServiceNow, Shopify, EMR, airline and hotel) with verifiers ([RL List](https://www.rl-list.com/vendors/collinear), [AWS case study](https://aws.amazon.com/solutions/case-studies/collinear-sagemaker/)). | Sandboxed environments with verifiers. Probably code (unverified). | Verifiers "score what matters" (no detail). | No evidence. | No. It sells curated domains, mostly to AI labs. | Medium | **Ignore.** It is an RL-environment vendor aimed at labs. Funding is not confirmed. |
| **Patronus AI Generative Simulators** | Both. It co-generates tasks, world dynamics and rewards ([Patronus blog](https://patronus.ai/blog/introducing-generative-simulators)). | Generated. The rules change adaptively, so they are not a fixed spec. | Verifiable rewards. | No evidence. | No. Domains are chosen for RL. | Medium | **Ignore.** It is for training and is the opposite of a deterministic test. |
| **Salesforce CRMArena-Pro / eVerse** | Both, in a Salesforce-schema sandbox ([eVerse](https://www.salesforce.com/blog/everse/), [CRMArena](https://arxiv.org/html/2411.02305v2)). | A sandbox org with real schema (stateful). | Task outcome checks (CRMArena, unverified detail). | No evidence. | No. It is Salesforce-only. | Medium | **Ignore**, unless a client is on Salesforce. |
| **Halluminate ("Westworld")** | Systems. Synthetic clones of Salesforce, Slack and ticketing apps for computer-use agents ([YC launch](https://www.ycombinator.com/launches/Nme-halluminate-data-and-sandboxes-to-train-computer-use-ai)). | Clone apps (code). | RL rewards (unverified). | No. | No. | Low-medium | **Ignore.** It is aimed at labs and computer use. A $30M Series A was reported by one source ([Crypto Briefing](https://cryptobriefing.com/halluminate-raises-30m-ai-finance-training/)). |
| **Deeptune, Bespoke Labs, Mechanize, Prime Intellect Env Hub, Scale agent envs** | Systems (RL environments for labs). | Mostly code environments (unverified). | RL rewards. | No. | No. | Low | **Ignore.** These sell training data. Deeptune raised a $43M Series A ([Fortune](https://fortune.com/2026/03/19/andreessen-horowitz-ai-startups-deeptune-series-a/)). Bespoke Labs raised $40M ([Bespoke](https://bespokelabs.ai/blog/bespoke-labs-raises-40m-to-build-environments-that-enable-reliable-agents)). Details for Mechanize, Prime Intellect and Scale are background knowledge (unverified). |
| **OpenEnv** (Meta, HF, now AAIF) | An environment interface, Gymnasium-style ([GitHub](https://github.com/meta-pytorch/openenv), [AAIF](https://aaif.io/blog/training-agents-for-real-world-tasks-with-openenv)). | Depends on each environment. | Depends on each environment. | No. | No. | Low (it is a standard) | **Integrate.** Expose AgentTwin worlds as OpenEnv environments to get distribution. It is a vendor-neutral standard with about 4,200 environments on the HF hub ([Magica](https://magica.com/news/hugging-face-openenv-aaif-shared-agent-training-governance)). |
| **Agent World Model (Snowflake), EnvScaler, Agent-World** (research) | Systems. They synthesize stateful database plus tool environments automatically ([AWM](https://arxiv.org/html/2602.10090v2), [EnvScaler](https://arxiv.org/html/2601.05808)). | **Code**, with rule-based validators. | **Yes.** AWM compares the database before and after the run. | No. | Generated from themes or topics, not from a customer's agent spec. | Medium-high (technique) | **Adopt the technique.** This is the closest prior art for "spec to stateful code world". Cite it, and borrow its pipeline ideas. |
| **AgentDojo** (ETH, open source) | Systems (workspace, banking, slack, travel as Python state) (unverified, background knowledge). | **Code.** | **Yes.** Utility and security are checked on the environment state (unverified, background knowledge). | No. | No. Fixed suites. | Medium | **Adopt (already planned)** for injection-in-data attacks. |
| **AppWorld / WebArena / TheAgentCompany** | Systems (real apps or app clones) (unverified, background knowledge). | Code (real apps). | **Yes.** State-based checks (unverified, background knowledge). | No. | No. | Low-medium | **Ignore.** These are benchmarks. Use them as references only. |
| **Inspect (UK AISI) sandboxes** | Sandboxed tool execution in Docker (unverified, background knowledge). | Real tools in a container. | Scorers can inspect the sandbox. | No. | No. | Low | **Integrate**, optionally, as a runner or log format. |
| **Microsoft Magentic Marketplace** | Multi-agent market (buyers and sellers) ([MSR](https://microsoft.com/en-us/research/publication/magentic-marketplace-an-open-source-environment-for-studying-agentic-markets/)). | Environment in code. | Welfare outcomes. | No. | No. | Low | **Ignore.** It is a research tool. |
| **WireMock (Cloud, MCP, Runner), MockServer, Speedscale proxymock** | Systems (HTTP APIs). | **Deterministic stubs**. Stateful scenarios are possible. They record live APIs and replay them ([WireMock AI](https://wiremock.org/docs/solutions/ai/), [cleanroom](https://www.wiremock.io/solutions/cleanroom)). | No agent judging. | No. | They generate from OpenAPI, not from business rules. | Medium (for record/replay) | **Adopt for record/replay transport.** Do not build an HTTP recorder. AgentTwin adds the rules and the judging on top. |

## Answers to the six questions

**1. Who simulates stateful systems, and are the rules enforced or played by an LLM?** Most commercial "agent simulation" products (Coval, Cekura, Hamming, Bluejay, Simulithic, Snowglobe, LangWatch Scenario, ADK, LangSmith, Azure) simulate only the user. Products that simulate stateful systems fall into three groups. The first group plays systems with an LLM: Strands ToolSimulator does this explicitly, and Veris and Plurai probably do too, though neither says so. The second group uses code-based clones of public SaaS or fixed domains: Rystic, Halluminate, Collinear, CRMArena, τ-bench, AgentDojo and AppWorld. The third group generates code worlds automatically: AWM, EnvScaler and Agent-World, all of which are research projects. Only the second and third groups enforce hard rules. None of them derives those rules from a customer's agent spec.

**2. Who judges by world state, and does anyone check omissions?** τ-bench, AWM, AgentDojo, AppWorld and WebArena judge by end state, and Rystic largely does. A missing required write shows up in τ-bench only as a database mismatch, not as a named "owed" action. A search for omission and required-action checks found only research on process-level errors ([arXiv 2603.03116](https://arxiv.org/html/2603.03116)), not a product feature. **No product we found has an explicit owed-actions or omissions ledger.**

**3. Who generates the world from the user's own spec?** Plurai builds from your policies, knowledge base and tools, but the mechanism is not public. ASSERT builds tests, not worlds, from a written spec. AWM and EnvScaler build code worlds from themes, not from a customer spec. Nobody we found publicly claims "spec in, deterministic rule-enforcing stand-ins out".

**4. Who supports record/replay and shadow mode?** WireMock, MockServer and Speedscale support record/replay at the HTTP level. Veris has a spy mode, which runs the real function and logs the call. Rystic seeds from recorded traces. Raindrop rebuilds from production traces. We found no product with one world format that spans mock, replay, real and shadow modes, and no product with shadow-mode comparison against a live system.

**5. Funding and traction.** The figures below are from the cited sources.
- Raindrop: about $50M in total.
- Deeptune: $43M Series A.
- Bespoke Labs: $40M.
- Halluminate: $30M Series A (one source only).
- Coval: $31M in total.
- Plurai: $13M seed.
- Veris: $8.5M seed ([BusinessWire](https://www.businesswire.com/news/home/20250603868539/en)).
- Bluejay: $4M seed.
- Hamming: $3.8M seed.
- Cekura: about $2.4M.
- Rystic and Simulithic: YC F26, pre-seed.

Money is flowing into "simulation before release" in two streams. One is RL environments sold to labs. The other is pre-release QA for enterprise agents.

**6. Verdict.** See below.

## Uniqueness verdict

**The individual pieces are taken. AgentTwin's combination is not taken, as far as public evidence shows in December 2026.**

These pieces are already done elsewhere:
- Stateful worlds judged by state are done by τ-bench, AgentDojo and AWM.
- Simulated users are done by many products.
- Fault injection into a stateful SaaS stand-in is done by Rystic.
- Turning a spec into tests is done by ASSERT.
- Record/replay is done by WireMock.
- pass^k comes from τ-bench.
- Building a "digital twin from your policies" is claimed by Plurai and Veris.

These pieces appear to be unclaimed:
1. **Owed and omission checks** as a first-class judgment. No product or benchmark names them.
2. **Rules enforced in code and generated from the customer's own agent spec.** Plurai and Veris build from customer material but do not say the rules are enforced in code. AWM generates code worlds, but from themes, not customer specs.
3. **One world format across mock, replay, real and shadow modes.** Shadow mode in particular is absent everywhere we looked.

The closest competitors, from most to least relevant:
1. Plurai: built from your policies, $13M, GA in November 2026.
2. Veris AI: digital-twin sandboxes, $8.5M.
3. Raindrop Simulations: rebuilds the production world, about $50M.
4. Rystic: high-fidelity stateful SaaS simulators.
5. τ²-bench: the method and benchmark reference.

The risk is that Plurai, Veris or Raindrop adds code-enforced rules and omission checks within months. They have the funding and the customers. Our defensible ground is being open, enforcing rules in code from the spec, treating omissions as first-class, and running in shadow mode.

**Adopt rather than build:**
- τ²-bench: domain format, pass^k and database-diff grading.
- LangWatch Scenario: user simulator.
- AgentDojo and PyRIT: attacks.
- WireMock or Speedscale: HTTP record/replay.
- Hypothesis, Faker and SimPy, as already planned.

**Integrate:**
- ASSERT: spec-to-test-taxonomy front end.
- OpenEnv: export worlds as environments.
- Rystic: third-party SaaS stand-ins such as Stripe and Slack.
- Inspect: optional runner.

**Build only the delta:**
- the spec-to-rule compiler;
- the owed-action ledger;
- the four-mode world format with shadow diffing.
