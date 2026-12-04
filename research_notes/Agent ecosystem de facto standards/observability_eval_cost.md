# Observability, Evaluation and Cost Standards for AI Agents and LLM Apps (state as of 5 December 2026)

Labels used below:
- **[web, date]** means confirmed by a search or fetch done on 5 Dec 2026, with the source's date where known.
- **[pre-2026 knowledge, unverified]** means it comes from model training knowledge (cutoff mid-2026, mostly 2025 facts) and was not re-checked this session. Treat these as things to check, not settled facts.
- Each item ends with a one-line suggestion (Adopt / Align / Watch) for the reader's suite: the Lego-style agent assembler, the Eval Harness with ports TraceSource, Evaluator, Judge and ResultSink, the cost rules, and AgentTwin.

---

## Q1. Is OpenTelemetry GenAI truly de facto for agent tracing yet, or still fragmented?

### Takeaway
OTel GenAI is the **de facto target**. Every serious framework and backend now emits it, ingests it, or translates to it. But the spec itself is **not stable**: every `gen_ai.*` item is still marked "Development". Its first standalone release (v0.1.0, 21 Nov 2026) shipped many breaking changes, and two competing attribute dialects, OpenInference and vendor-native names such as Claude Code's `claude_code.*`, are still live. The practical verdict is "de facto in direction, fragmented in detail". Teams handle it by normalizing at ingest.

### Cited Findings

**The spec, its governance and its status**
- In June 2026 the GenAI conventions moved out of the main semantic-conventions repo into `open-telemetry/semantic-conventions-genai`. Semconv v1.42.0 (12 Jun 2026) deprecated the main-repo definitions. The last main-repo release carrying them was v1.41.0 (28 Apr 2026). — [DEV, Palriwala, 3 Dec 2026](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk) (the author's company, Agnost AI, sells a backend)
- First standalone release **v0.1.0 on 21 Nov 2026**, built on semconv v1.45.0. It is pre-1.0 and has many breaking changes:
  - removed the `gen_ai.client.token.usage` histogram
  - split the duration metrics
  - folded `invoke_workflow` into `invoke_agent`
  - renamed `gen_ai.usage.cache_creation.input_tokens` to `gen_ai.usage.cache_write.input_tokens`
  - added A2A conventions, a `plan` operation and memory spans

  More breaking changes were queued on main as of 3 Dec. — [same source](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- On 3 Dec 2026, "every `gen_ai.*` attribute, span, event and metric is marked Development". In the v0.1.0 docs the only Stable badges are on shared core attributes such as `error.type`. — [same source](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk); a July 2026 snapshot agrees: [John Hodge, Jul 2026](https://john-hodge.com/blog/opentelemetry-genai-semantic-conventions/); [Particula, "0 of 63 are Stable"](https://particula.tech/blog/opentelemetry-genai-semantic-conventions-stable)
- Stabilization issue #511 (opened 11 Sep 2026) covers only **inference, agent invocation and tool execution**. MCP, embeddings, retrieval and **evaluations** are "scope not yet decided". No date is given. — [issue #511](https://github.com/open-telemetry/semantic-conventions-genai/issues/511) via [DEV, 3 Dec 2026](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- The repo's README says it covers spans, metrics and events for GenAI clients, MCP, and provider-specific conventions such as OpenAI. It is managed with Weaver and its Schema URL is still "TODO". At fetch time it had 162 open issues. — [GitHub repo](https://github.com/open-telemetry/semantic-conventions-genai)
- **Evaluation in OTel:** there is a `gen_ai.evaluation.result` event, but it is outside the stabilization scope. **Cost in OTel:** there is no cost attribute. Tools either compute cost from tokens or read non-spec attributes such as `gen_ai.usage.cost` or `cost_usd`. — [DEV, 3 Dec 2026](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- Conflicting dates: one August 2026 post reported zero tagged releases, which was true at that time. The v0.1.0 date above comes from the December post and agrees with the GitHub release list shown in search results. — [Eazler blog](https://blog.eazler.com/en/opentelemetry-genai-conventions)
- Governance: the work is run by the OTel GenAI SIG inside the CNCF OpenTelemetry project. — [pre-2026 knowledge, unverified for current SIG chairs]

**OpenInference (Arize)**
- Several secondary sources report that Arize donated the OpenInference spec to OpenTelemetry in late May or June 2026, that the OTel governance board accepted it, and that the merge landed in mid-June. One expects it to become a foundation of the OTel GenAI project. — [Dynatrace community](https://community.dynatrace.com/t5/Voices/Let-s-Learn-About-the-OpenTelemetry-GenAI-Normalizer/ba-p/304018), [DEV (azena-ai)](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke). **Not confirmed from a primary OTel or Arize source.** The futureagi page that was cited for it returned 404.
- OpenInference still uses its own span naming as of Dec 2026. — [DEV, 3 Dec 2026](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- Arize Phoenix converts `gen_ai.*` to OpenInference from version 15.10.0, and Arize AX translates `gen_ai.*` at ingest. In other words, Arize ingests OTel GenAI but stores OpenInference internally. — [same](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)

**OpenLLMetry (Traceloop, now ServiceNow)**
- ServiceNow announced the Traceloop acquisition in early March 2026 and completed it by May 2026. Reported price was about $60–80M (not disclosed officially). Traceloop says OpenLLMetry stays open source under Apache-2.0 and keeps contributing to OTel. It will feed ServiceNow AI Control Tower. — [Traceloop blog](https://www.traceloop.com/blog/traceloop-is-joining-servicenow), [Calcalist](https://www.calcalistech.com/ctechnews/article/sjghwiqf11e), [Dutch IT Channel, 3 Mar 2026](https://www.dutchitchannel.nl/news/726264/servicenow-neemt-ai-start-up-traceloop-over)
- OpenLLMetry is listed as emitting GenAI conventions, but one source says it still emits some deprecated attributes. Dynatrace announced end of life for its OpenLLMetry-specific support, continuing through end of January, and replaced it with a collector-side **GenAI Normalizer**. The normalizer requires Collector v0.153.0 or later and translates OpenInference and OpenLLMetry attributes into OTel GenAI. — [Dynatrace community](https://community.dynatrace.com/t5/Voices/Let-s-Learn-About-the-OpenTelemetry-GenAI-Normalizer/ba-p/304018), [Dynatrace blog](https://dynatrace.com/news/blog/dynatrace-unifies-ai-observability-ingest-across-coding-agents-oneagent-and-openinference)

**Frameworks that emit OTel (native or near-native)**
- **Microsoft Agent Framework:** built-in OTel with no extra SDK needed. `configure_otel_providers()` reads `OTEL_EXPORTER_OTLP_*`. One `Agent.run()` produces nested `invoke_agent` and `chat` spans with `gen_ai.operation.name`, `gen_ai.agent.name` and token counts. Content capture is off by default (`enable_sensitive_data=True` turns it on). Traces flow into Azure AI Foundry alongside LangChain, LangGraph and OpenAI Agents SDK traces. — [Microsoft Learn: observability](https://learn.microsoft.com/agent-framework/agents/observability), [MS tutorial](https://learn.microsoft.com/en-us/agent-framework/tutorials/agents/enable-observability), [Dynatrace MAF integration](https://docs.dynatrace.com/docs/observe/dynatrace-for-ai-observability/integrations/microsoft-agent-framework)
- **Claude Agent SDK:** the SDK itself emits no telemetry. It passes configuration to the bundled Claude Code CLI, which has OTel built in.
  - Turning it on: set `CLAUDE_CODE_ENABLE_TELEMETRY=1` plus an exporter.
  - Traces are **beta** and need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`.
  - Span names are vendor-specific, for example `claude_code.tool.execution`, while attributes include `gen_ai.request.model`, `gen_ai.usage.input_tokens` and `gen_ai.tool.name`.
  - Names may change between releases.
  - Third-party `opentelemetry-claude-agent-sdk` uses `invoke_agent` and `execute_tool` instead, so the two **don't match**.

  — [Claude Agent SDK observability docs](https://code.claude.com/docs/en/agent-sdk/observability), [Claude cookbook](https://platform.claude.com/cookbook/observability-opentelemetry-tracing), [PyPI opentelemetry-claude-agent-sdk](https://pypi.org/project/opentelemetry-claude-agent-sdk/)
- **OTel Python GenAI contrib instrumentations** exist for OpenAI, the OpenAI Agents SDK, Anthropic, Bedrock, Google GenAI, LangChain, LlamaIndex, DSPy, Agno, smolagents, Portkey and Qwen Agent. Claude Agent SDK, CrewAI and Ollama were listed as unreleased.
- **Emitting GenAI conventions:**
  - Vercel AI SDK (`@ai-sdk/otel`)
  - **Pydantic AI** (v1.37.0)
  - **Google ADK**, which uses some pre-v0.1.0 names
  - Mastra (v1.41.0)
  - OpenLIT
  - OpenLLMetry

  — [DEV, 3 Dec 2026](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- **Strands Agents (AWS):** emits OTel natively with gen_ai attributes. — [pre-2026 knowledge, unverified; the search returned nothing]
- **LangChain/LangGraph:** the native path is the LangSmith SDK, and OTel comes via contrib instrumentation or LangSmith's OTel export. — [pre-2026 knowledge + DEV list above]
- **OpenAI Agents SDK:** built-in tracing goes to the OpenAI dashboard by default, and OTel needs the contrib instrumentation or a processor. — [pre-2026 knowledge + DEV list above]
- **CrewAI:** the native OTel GenAI instrumentation was unreleased per the Dec post. In practice it is traced through OpenInference or OpenLLMetry. — [DEV, 3 Dec 2026](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)

**Backends that ingest it**
- **Datadog LLM Observability:** OTLP over http/protobuf, supports semconv 1.37+. — [Datadog docs](https://docs.datadoghq.com/llm_observability/instrument/otel_instrumentation/?tab=python), [DEV](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- **Langfuse:** OTLP over HTTP at `/api/public/otel` (no gRPC). — [DEV](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- **MLflow:** ingests **and exports** OTel GenAI format. Export is turned on with `MLFLOW_ENABLE_OTEL_GENAI_SEMCONV`. It has built-in translators for OpenInference, Traceloop/OpenLLMetry and Langfuse attributes. Databricks documents the same. — [MLflow GenAI semconv](https://mlflow.org/docs/latest/genai/tracing/opentelemetry/genai-semconv/), [MLflow attribute mapping](https://www.mlflow.org/docs/latest/genai/tracing/opentelemetry/attribute-mapping/), [Databricks docs](https://docs.databricks.com/gcp/en/mlflow3/genai/tracing/third-party/otel-span-attributes)
- **LangSmith:** OTel ingest launched with the **OpenLLMetry** convention, and the team promised gen_ai convention support "as they evolve". I could not confirm whether native gen_ai ingest has shipped since. — [LangChain blog](https://blog.langchain.com/opentelemetry-langsmith)
- **Grafana Cloud AI Observability:** built on OpenLIT. — [DEV](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- **Azure AI Foundry / App Insights:** ingests Agent Framework, LangChain, LangGraph and OpenAI Agents SDK OTel traces. — [Microsoft Learn](https://learn.microsoft.com/agent-framework/agents/observability)
- **Dynatrace:** OTel ingest plus the GenAI Normalizer. — [Dynatrace blog](https://dynatrace.com/news/blog/dynatrace-unifies-ai-observability-ingest-across-coding-agents-oneagent-and-openinference)
- **AWS CloudWatch:** offers ADOT tracing and AI agent quality evaluation from traces. — [pre-2026 knowledge plus tooling hints; not verified on the web this session]

### Inferences
- **OTel GenAI semconv** — Verdict: **de facto (direction) / emerging (spec)**. Nobody builds a new proprietary trace wire format any more. OTLP plus `gen_ai.*` is the common language, but names will keep changing until #511 stabilizes the inference, agent and tool spans. Expect that in 2027 at the earliest; no date is published.
  - Suggestion: **Adopt** OTLP plus `gen_ai.*` as the canonical TraceSource schema. Pin to semconv-genai v0.1.0 and keep a version-tagged mapping table so the next breaking release is one adapter change.
- **OpenInference** — Verdict: **contested, converging**. It is still the native format for the Phoenix/Arize stack. If the donation is real, it gets folded into OTel over time.
  - Suggestion: **Align**. Accept OpenInference at ingest through a translator, as MLflow and Dynatrace already do, and never store it as canonical.
- **OpenLLMetry** — Verdict: **fading as a separate dialect**. The library lives on under ServiceNow and is moving to gen_ai names, and vendors are dropping OpenLLMetry-specific support.
  - Suggestion: **Align**. Translate at ingest and don't depend on its deprecated attributes.
- **Normalizing at ingest is the real industry pattern.** The Dynatrace GenAI Normalizer, MLflow's translators and Arize's translate-at-ingest all point the same way. That maps cleanly onto the reader's TraceSource port: one adapter per dialect into one internal schema.
- **Vendor-native agent spans are a fragmentation risk.** Claude Code's `claude_code.*` and the different Agent SDK packages don't match. Gaps remain exactly at the agent and tool span level, even though model-call attributes have converged.

### Gaps
- No primary OTel or Arize announcement of the OpenInference donation was retrieved. The dates come from secondary sources only.
- Native OTel status for Strands, LangGraph, the OpenAI Agents SDK and CrewAI as of Dec 2026 was not verified from vendor docs this session.
- Whether LangSmith ingests native `gen_ai.*` by Dec 2026 is unknown.
- OTel GenAI SIG membership and chairs were not checked.

---

## Q2. Is any evaluation format becoming a standard the way OTel did for traces?

### Takeaway
**No single eval format is de facto.** Three tools are de facto inside their own niches:
- **Inspect AI** (UK AISI) for safety and agentic evaluation by governments and labs
- **lm-evaluation-harness** for open-weight base-model benchmarking
- **promptfoo** for app and CI testing plus red teaming

The only serious cross-tool **results schema** is **Every Eval Ever (EEE, schema v0.2.0)**. It is emerging and research-led, with converters from Inspect, HELM and lm-eval-harness. Dataset interchange is de facto **JSONL and Hugging Face datasets**. OTel's `gen_ai.evaluation.result` event exists but is unstable and out of stabilization scope.

### Cited Findings

**Eval frameworks**
- **UK AISI Inspect / inspect_evals**
  - Apollo Research deprecated its internal framework after a 3-month trial and builds all new evals on Inspect. Other government institutes have adopted Inspect and its sandboxing toolkit. — [AISI engineering playbook blog](https://www.aisi.gov.uk/blog/releasing-aisis-engineering-playbook)
  - METR reportedly migrated from Vivaria to Inspect. This is third-party commentary only. — [CASRAI guide](https://casrai.org/guides/inspect-ai-evaluation-framework-uk-aisi)
  - inspect_evals is a community repo from UK AISI, Arcadia Impact and the Vector Institute. Since 8 May 2026, contributions go to a `/register/` folder and need only a YAML submission. — [AISI inspect-evals](https://www.aisi.gov.uk/work/inspect-evals), [inspect_evals wiki](https://github.com/UKGovernmentBEIS/inspect_evals/wiki)
  - Versions seen: inspect-ai 0.3.224 (20 May 2026) and inspect-evals 0.30.0, both still 0.x. — [PyPI mirror](https://simple-repository.app.cern.ch/project/inspect_ai), [PyPI mirror](https://simple-repository.app.cern.ch/project/inspect_evals)
  - AISI released Inspect Cyber to standardize agentic cyber evals. — [AISI blog](https://www.aisi.gov.uk/blog/inspect-cyber)
- **Every Eval Ever (EEE)**
  - A unifying schema plus a community repository of eval results. `eval.schema.json` is at v0.2.0, with a separate instance-level schema for per-sample data.
  - It ships converters for Inspect AI, HELM and lm-eval-harness.
  - The database spans 22,235 models, 2,273 benchmarks and 31 eval formats, according to the paper's own figures.

  — [arXiv 2606.14516 (Jun 2026)](https://arxiv.org/pdf/2606.14516), [HF dataset README](https://huggingface.co/datasets/evaleval/EEE_datastore/blob/refs%2Fpr%2F25/README.md)
  - IBM Research used EEE's JSON format to compare its re-run HELM scores against the official records. — [IBM Research blog](https://research.ibm.com/blog/every-evaluation-ever)
  - The "Evaluation Cards" paper (Jun 2026) proposes a reporting layer on top of EEE. — [arXiv 2606.09809](https://arxiv.org/html/2606.09809)
- **Microsoft ASSERT** (Adaptive Spec-driven Scoring for Evaluation and Regression Testing)
  - Announced around Build 2026 (2 Jun 2026). It turns written policies and requirements into single-turn and multi-turn test cases, runs them against a live agent, and **captures execution via OpenTelemetry**. Specs, cases, judge rationale and metrics can all be inspected locally.
  - It targets LangGraph, CrewAI, OpenAI Agents SDK, DSPy, LlamaIndex, AutoGen and LiteLLM.
  - It is paired with the **Agent Control Specification (ACS)**, a runtime control spec that Microsoft calls an "open industry specification".
  - MIT license per one secondary source, unverified.

  — [Microsoft Foundry devblog](https://devblogs.microsoft.com/foundry/build-2026-open-trust-stack-ai-agents/), [Microsoft Command Line](https://commandline.microsoft.com/assert-written-intent-executable-evals/), [GitHub microsoft/ASSERT](https://github.com/microsoft/ASSERT/), [TechCrunch 2 Jun 2026](https://techcrunch.com/2026/06/02/new-microsoft-tool-lets-devs-spin-up-ai-behavior-tests-using-text-descriptions/), [LiteLLM blog](https://docs.litellm.ai/blog/litellm-microsoft-assert)
- **promptfoo**
  - OpenAI announced its acquisition on 9 Mar 2026. It is being folded into OpenAI Frontier, the enterprise agent platform. OpenAI says the open-source CLI and library will keep being improved. Promptfoo had raised more than $23M.

  — [OpenAI](https://openai.com/index/openai-to-acquire-promptfoo/), [Bloomberg](https://www.bloomberg.com/news/articles/2026-03-09/openai-buying-ai-security-startup-promptfoo-to-safeguard-ai-agents), [SecurityWeek](https://www.securityweek.com/openai-to-acquire-ai-security-startup-promptfoo/amp/)
- **MLflow evaluate** — [pre-2026 knowledge, unverified for Dec 2026 details]
  - Uses the MLflow 3 GenAI scorers and judges, and stores results against traces in the MLflow trace and assessment model.
  - De facto within Databricks.
- **OpenAI Evals** — [pre-2026 knowledge, unverified]
  - The original open-source repo has mostly given way to OpenAI's hosted Evals API and graders.
  - Its registry YAML format is not a cross-vendor standard. Verdict: fading.
- **HELM** (Stanford CRFM) — [pre-2026 knowledge; EEE converter confirms it is still in use](https://arxiv.org/pdf/2606.14516)
  - A reference holistic benchmark and leaderboard. The live format is its own.
- **lm-evaluation-harness** (EleutherAI) — [pre-2026 knowledge; EEE converter confirms it is still in use](https://arxiv.org/pdf/2606.14516)
  - Backs the HF Open LLM Leaderboard. De facto for base-model benchmarking.
- **DeepEval** (Confident AI) — [pre-2026 knowledge, unverified]
  - A pytest-style LLM test framework with an LLM-as-judge metric library, popular with app teams.
  - Its own result format. Verdict: emerging/popular, not a standard.

**Agent benchmarks**
- **SWE-bench Verified:** OpenAI stopped reporting it in Feb 2026 after finding broken grading and contamination (models could reproduce gold patches). Vals.ai marks it saturated and no longer runs it, with a top score of about 97%. Successors are SWE-bench Pro and others. — [decodethefuture](https://decodethefuture.org/en/ai-agent-benchmarks-2026/?noamp=mobile), [Vals.ai archived](https://www.vals.ai/benchmarks/swebench-2025-09-29). These are aggregator sources with inconsistent numbers, so verify them.
- **Terminal-Bench:**
  - Version 2.0 has 89 tasks. The Vals.ai 2.0 top score was 73.2% for GPT-5.5 with Terminus 2 (4 Jun 2026).
  - Later versions exist (2.1, and a reported "4.0"), so scores must be quoted with their version.

  — [Vals.ai](https://vals.ai/benchmarks/terminal-bench-2), [capitalandcompute](https://capitalandcompute.net/md/ai-agent-benchmarks-2026.md)
- **GAIA, OSWorld-Verified, τ²-bench:** reported at or above the human baseline, or near the ceiling (GAIA 94.0%, OSWorld-Verified 90.2%, τ²-bench text 87.9% pass^1). Newer suites are OSWorld 2.0 and τ³-Banking. — [decodethefuture](https://decodethefuture.org/en/ai-agent-benchmarks-2026/?noamp=mobile). Single aggregator, so these need verifying.

**Red teaming**
- **PyRIT** (Microsoft)
  - Reported 1.0.0 on 24 Jul 2026 and v1.2.x in Nov 2026, per secondary sources.
  - The active repo is microsoft/PyRIT; Azure/PyRIT is an archived stub.
  - It underlies the Microsoft Foundry AI Red Teaming Agent.

  — [StationX](https://app.stationx.net/articles/pyrit-microsoft), [andrew.ooo review](https://andrew.ooo/posts/pyrit-review-microsoft-ai-red-teaming-toolkit/), [PyRIT docs 1.2.0](https://microsoft.github.io/PyRIT/1.2.0/), [MS Tech Community Apr 2026](https://techcommunity.microsoft.com/t5/apps-on-azure-blog/securing-your-ai-agents-before-they-ship-red-teaming-with/ba-p/4515514), [CSA evaluation of PyRIT for agentic red teaming](https://cloudsecurityalliance.org/artifacts/evaluating-pyrit-for-agentic-ai-red-teaming)
- **garak** (NVIDIA)
  - An LLM vulnerability scanner, used in Red Hat's walkthrough of 29 Sep 2026.
  - Comparisons position it for broad baseline scans and PyRIT for custom multi-turn campaigns.
  - No 2026 release notes were found.

  — [Red Hat Developer](https://developers.redhat.com/articles/2026/09/29/red-team-your-ai-model-garak), [Braintrust comparison](https://www.braintrust.dev/articles/best-llm-red-teaming-tools-2026)

### Inferences

**Frameworks and schemas**
- **Inspect AI:** **de facto** for frontier safety and agentic evals (AISI, other AISIs, Apollo, likely METR). Its `.eval` log format is the closest thing to a standard eval log in that community, but it is a tool format, not a neutral spec, and still 0.x.
  - Suggestion: **Align**. Make an Inspect task or log adapter on the Evaluator and ResultSink ports, so suites can run under Inspect and import logs from it.
- **inspect_evals:** **emerging reference catalog**.
  - Suggestion: **Watch / reuse**. Borrow tasks, especially agentic and cyber ones, as AgentTwin scenarios.
- **Every Eval Ever schema:** **emerging**. It is the only neutral results schema with converters and a public datastore. It plays a role like OTel's, but at the 0.2.0, research-led stage.
  - Suggestion: **Align**. Have ResultSink emit EEE-compatible JSON alongside the internal format; it is cheap and future-proof.
- **OTel `gen_ai.evaluation.result`:** **emerging, out of stabilization scope**.
  - Suggestion: **Align**. Also emit eval scores as this event on the trace, so backends such as Langfuse, MLflow and Datadog show them next to spans.
- **Microsoft ASSERT and ACS:** **emerging** and vendor-led, but philosophically very close to spec-compiled, deterministic-first rules.
  - Suggestion: **Watch closely**. Compare ACS to the reader's assurance layer, and consider ASSERT as an Evaluator adapter since it already uses OTel capture.

**Tools**
- **lm-eval-harness:** **de facto** for base-model benchmarks.
  - Suggestion: **Watch**. It is not relevant to agent eval except as a benchmark source.
- **HELM:** **de facto as a reference leaderboard**, not a format.
  - Suggestion: **Watch**.
- **OpenAI Evals (open-source repo):** **fading**.
  - Suggestion: **Watch / skip**.
- **promptfoo:** **de facto for app CI testing and red-team YAML**, but now owned by OpenAI, which creates neutrality risk.
  - Suggestion: **Align** through an adapter. Don't make its YAML canonical.
- **DeepEval:** **popular, not a standard**.
  - Suggestion: **Watch**. Treat its metrics as candidate Judge implementations.
- **MLflow evaluate:** **de facto inside Databricks**.
  - Suggestion: **Align** through the TraceSource/ResultSink adapter, given the reader's Databricks work.

**Benchmarks and data**
- **SWE-bench Verified:** **fading** (saturated and contaminated).
  - Suggestion: **Watch** SWE-bench Pro instead.
- **Terminal-Bench:** **de facto for coding and terminal agents**, but version-sensitive.
  - Suggestion: **Watch**. Always record the version in results.
- **τ²/τ³-bench:** **de facto pattern** for tool-and-user simulated conversation evals. The user-simulator design is directly relevant to AgentTwin.
  - Suggestion: **Align**. Study its user-simulator and policy-domain design for AgentTwin.
- **GAIA and OSWorld-Verified:** **fading as differentiators** at the frontier.
  - Suggestion: **Watch**.
- **Dataset formats:** JSONL plus Hugging Face datasets are **de facto**.
  - Suggestion: **Adopt** JSONL as the on-disk case format, publishable to the HF Hub.

**Red teaming**
- **PyRIT:** **de facto in the Microsoft/Azure ecosystem**, and v1.x is the maturity signal.
  - Suggestion: **Align**. Use it as an adversarial scenario generator feeding AgentTwin.
- **garak:** **de facto for quick model-level scanning**.
  - Suggestion: **Watch / optional**. It is a CI baseline scan only.
- **promptfoo red team:** **de facto for app-level CI red teaming** (OpenAI-owned).
  - Suggestion: **Align**.

**Overall**
- There is no equivalent of OTel for evals because there is no shared consumer. Traces flow to observability backends that compete on ingest, while eval results mostly flow to leaderboards and reports. EEE plus the OTel evaluation event are the two candidates to watch for convergence.

### Gaps
- No independent adoption survey of eval frameworks was found. Inspect adoption claims come mostly from AISI and partners.
- DeepEval, MLflow evaluate, OpenAI Evals and HELM status in Dec 2026 were not re-verified on the web. Claims above about them are training knowledge.
- Benchmark scores come from aggregators with conflicting numbers. No frontier model card was retrieved to confirm which benchmarks labs report in late 2026.
- No 2026 garak release information was found. The PyRIT 1.x dates come from secondary sources.
- ASSERT's license and adoption beyond Microsoft and LiteLLM are unverified.

---

## Q3. Cost: FinOps FOCUS, OTel cost attributes, cloud billing exports

### Takeaway
**FOCUS is de facto for cloud and SaaS billing data.** The current ratified version is **1.4 (4 Jun 2026)**. **Token-level AI cost is not yet native**: tokens are mapped into generic columns, and native AI token tracking is slated for **FOCUS 1.5, targeted for December 2026**, with ratification not yet confirmed. **OTel has no cost attribute.** Per-call cost is computed from `gen_ai.usage.*` tokens times a price table, or read from non-standard attributes.

### Cited Findings
- FOCUS 1.3 was ratified on 5 Dec 2025. It added contract-commitment tracking, split cost allocation, and data recency and completeness dimensions. — [FinOps: Introducing FOCUS 1.3](https://finops.org/insights/introducing-focus-1-3/), [Linux Foundation press](https://www.linuxfoundation.org/press/finops-foundation-launches-focus-1.3-to-deepen-cloud-and-saas-billing-transparency-announces-expanded-vendor-support-for-focus-1.2)
- **FOCUS 1.4 was ratified on 4 Jun 2026.** It adds 2 datasets (Invoice Detail, Billing Period), 47 columns, 6 attributes and 17 glossary entries, aimed at invoice reconciliation and commitments. — [FinOps: Introducing FOCUS 1.4](https://www.finops.org/insights/introducing-focus-1-4/), [Flexera FinOps X 2026 recap](https://www.flexera.com/blog/finops/finops-x-2026-recap)
- Per Cast.ai, 1.4 expanded ServiceCategory to include "AI and Machine Learning", but token-level spend "remains largely outside the standard" and token economics are targeted for 1.5. — [Cast.ai](https://cast.ai/blog/focus-spec-kubernetes-ai-costs/)
- Flexera says the FOCUS 1.5 roadmap is confirmed for **December 2026**, bringing native AI token tracking and a Price Sheet dataset. It also mentions a FinOps Foundation FOCUS MCP server. — [Flexera](https://www.flexera.com/blog/finops/finops-x-2026-recap)
- The FOCUS-for-AI guidance maps token volumes to ConsumedQuantity and ConsumedUnit (for example 1,000,000 input tokens), model and price to SkuId, SkuPriceId and PublisherName, service to ServiceCategory "AI and ML", and reserved throughput to the CommitmentDiscount columns. It names Snowflake and Nebius as delivering FOCUS-format AI usage. — [FOCUS for AI](https://focus.finops.org/technology-categories/focus-for-ai/)
- Microsoft's FinOps toolkit computes the per-token unit cost for Azure OpenAI as BilledCost divided by ConsumedQuantity on FOCUS data. — [MS Tech Community](https://techcommunity.microsoft.com/blog/finopsblog/managing-azure-openai-costs-with-the-finops-toolkit-and-focus-turning-tokens-int/4413886)
- The FinOps Foundation launched "Tokenomicon" at FinOps X 2026, along with a token economics working group. — [TechTarget](https://www.techtarget.com/searchcio/news/366644142/linux-foundation-announces-tokenomicon-at-finops-x), [FinOps WG](https://www.finops.org/wg/token-economics-saas/), [SiliconANGLE 8 Jun 2026](https://siliconangle.com/2026/06/08/ai-token-economics-focus-specification-updates-finopsx/)
- OTel GenAI defines token usage attributes, including cache read and write tokens after the v0.1.0 rename, but **no cost attribute**. `gen_ai.usage.cost` is a vendor extension. — [DEV, 3 Dec 2026](https://dev.to/shubhampalriwala/opentelemetry-genai-semantic-conventions-what-they-cover-their-status-in-2026-and-which-tools-4nhk)
- Cloud billing exports: AWS CUR 2.0/Data Exports, Azure Cost Management exports and GCP BigQuery billing export all offer FOCUS-format exports. Oracle and some SaaS vendors such as Snowflake do too. — [pre-2026 knowledge; the 1.3 LF press release says vendor support for 1.2 expanded](https://www.linuxfoundation.org/press/finops-foundation-launches-focus-1.3-to-deepen-cloud-and-saas-billing-transparency-announces-expanded-vendor-support-for-focus-1.2). Exact per-cloud FOCUS version support was not verified.

### Inferences
- **FOCUS (1.4):** **de facto** for billing-side cost.
  - Suggestion: **Adopt** FOCUS column names (BilledCost, EffectiveCost, ConsumedQuantity, ConsumedUnit, SkuId, ServiceCategory) as the cost-rule output schema.
- **FOCUS AI token coverage:** **emerging**. Version 1.5 is expected around now but not confirmed ratified.
  - Suggestion: **Watch** 1.5 and design token columns so they map cleanly.
- **OTel cost attributes:** **absent / contested**, since vendors each invent `gen_ai.usage.cost`, `cost_usd` and similar.
  - Suggestion: **Align**. Compute cost from `gen_ai.usage.*` tokens times a versioned price table inside the cost rules. Don't depend on a span cost attribute. Optionally emit a namespaced custom attribute.
- Best practice is to join the two worlds: trace-side token counts give per-agent and per-tool attribution, and FOCUS billing data gives reconciled truth. The reader's cost rules sit naturally at that join, so reconcile estimated trace cost against FOCUS BilledCost periodically.

### Gaps
- Whether FOCUS 1.5 was actually ratified in early December 2026 could not be confirmed; the search returned nothing after September 2026 on this.
- Which AI-native providers (OpenAI, Anthropic, Databricks) publish FOCUS-format exports was not verified. The FOCUS AI page names only Snowflake and Nebius.
- The validator status for FOCUS 1.4 was not confirmed (it was expected in Q3 2026).
