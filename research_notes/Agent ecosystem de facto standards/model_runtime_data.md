# Model-access, runtime, durable-execution and data/context standards: what is de facto as of December 2026

Research date: 5 Dec 2026. 16 tool calls (searches and fetches). Anything marked **[background, not re-verified]** comes from knowledge before June 2026 and was not confirmed by a source in this session. The report writer should treat those items as context only.

Reader context: an open "Lego assembler" agent suite (runtime reference impl, eval harness, guardrails, stateful simulation, catalogs) that integrates with every framework. Each item ends with an Adopt / Align / Watch suggestion.

---

## Q1. What is the de facto lingua franca for calling models across vendors in late 2026?

### Takeaway
In practice there are two dialects, both from OpenAI. Chat Completions is still the lowest common denominator that every server, gateway and cloud speaks. The Responses API, now opened up as **Open Responses** (donated to the Linux Foundation's Agentic AI Foundation on 22 Oct 2026), is the agent-era shape that the ecosystem is converging on. The Anthropic Messages shape is a strong second dialect: local and open servers (Ollama, vLLM) expose it mainly so Claude Code and other Anthropic-native tools can point at them. JSON Schema is the shared format for tool parameters and structured outputs in all three dialects.

### Cited Findings

**Open Responses (open spec of the OpenAI Responses API)**
- OpenAI released Open Responses as an open specification around 2 Feb 2026. It standardises agentic loops, reasoning visibility, and internal versus external tool execution, so developers can switch between proprietary and open models without rewriting integration code. The spec, schema and a compliance test tool are on the project website. — [InfoQ, Feb 2026](https://www.infoq.com/news/2026/02/openai-open-responses)
- Launch support came from Hugging Face, OpenRouter and Vercel. Local inference servers LM Studio, Ollama and vLLM also adopted it. InfoQ found no official position from Anthropic or Google. — [InfoQ](https://www.infoq.com/news/2026/02/openai-open-responses)
- The spec is published as an OpenAPI 3.1 document. Its endpoints are `POST /v1/responses` and `POST /v1/responses/compact`. It ships a compliance tool for testing any endpoint. — [openresponses.org/specification](https://openresponses.org/specification); [openresponses.org](https://openresponses.org/)
- Critics note the irony of an "open" standard built on OpenAI's own API. Its core schema files are copied from OpenAI's API, so it inherits OpenAI's limitations. — [InfoQ](https://www.infoq.com/news/2026/02/openai-open-responses); [Simon Willison, standards tag](https://simonwillison.net/tags/standards)
- **Governance:** On 22 Oct 2026 OpenAI contributed Open Responses to the Agentic AI Foundation (AAIF), the Linux Foundation body that hosts MCP. It was one of four new projects that day. The others were Agent Skills (from Anthropic), OpenEnv (from Hugging Face) and OpenSandbox (from Alibaba). That brought AAIF to 10 hosted projects. — [SiliconANGLE, 22 Oct 2026](https://siliconangle.com/2026/10/22/agentic-ai-foundation-adds-four-more-open-source-ai-tools/); [VMblog](https://vmblog.com/news/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox/); [The New Stack](https://thenewstack.io/openai-donates-open-responses/)
- The AAIF announcement names two implementations. Databricks Model Serving exposes an Open Responses endpoint for Claude, Gemini and Databricks-hosted open models. Vercel AI Gateway also implements it. — [SiliconANGLE](https://siliconangle.com/2026/10/22/agentic-ai-foundation-adds-four-more-open-source-ai-tools/); [Vercel AI Gateway docs](https://vercel.com/docs/ai-gateway/sdks-and-apis/openresponses)
- AWS published "Open Responses Joins AAIF with AWS Support". Only the headline could be retrieved, so the specific commitments are unknown. — [AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/open-responses-joins-aaif-with-aws-support/)
- AAIF passed 305 member organisations as of the October 2026 update. — [Linux Foundation press release](https://www.linuxfoundation.org/press/agentic-ai-foundation-surpasses-300-members-in-less-than-one-year)

**OpenAI-compatible APIs on hyperscalers**
- Amazon Bedrock supports the OpenAI-compatible Chat Completions and Responses APIs on two endpoints, `bedrock-runtime` and `bedrock-mantle`. Feature coverage differs between the two, and AWS docs are inconsistent about which endpoint to recommend. — [AWS Bedrock API compatibility](https://docs.aws.amazon.com/bedrock/latest/userguide/models-api-compatibility.html); [OpenAI docs: Amazon Bedrock](https://developers.openai.com/api/docs/guides/amazon-bedrock)
- Bedrock added the Responses API from OpenAI in Dec 2025. — [AWS What's New, Dec 2025](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-bedrock-responses-api-from-openai)
- In Aug 2026, Bedrock added OpenAI GPT-5.6 models on `bedrock-runtime` with the Responses, Converse and Chat Completions APIs. — [AWS What's New, Aug 2026](https://aws.amazon.com/about-aws/whats-new/2026/08/amazon-bedrock-cross-region-openai-v2)

**Anthropic Messages API as a second compatibility dialect**
- Ollama supports a subset of the Anthropic Messages API on `/v1/messages`: messages, streaming, system prompts, multi-turn chat, vision and tool calling. Token counts are approximate. — [Ollama docs](https://docs.ollama.com/api/anthropic-compatibility)
- vLLM merged an Anthropic `/v1/messages` endpoint in Oct 2025 (PR #22627). It is built on the OpenAI-compatible server, so the existing tool-call parsers carry over. It is still present in the v0.21 docs. — [vLLM PR #22627](https://github.com/vllm-project/vllm/pull/22627); [vLLM docs](https://docs.vllm.ai/en/stable/api/vllm/entrypoints/anthropic/serving/)
- The NVIDIA NeMo Gym model server speaks all three shapes: Messages, Responses and Chat Completions. Its docs warn that chat-only hosts return 404 on the Responses path. — [NVIDIA NeMo Gym docs](https://docs.nvidia.com/nemo/gym/model-server/anthropic-messages)
- An analyst (Sam Witteveen) predicts that open model labs (Qwen, Kimi, DeepSeek) will train for compatibility with both Open Responses and the Anthropic API. This is an opinion, not a fact. — [InfoQ](https://www.infoq.com/news/2026/02/openai-open-responses)

**Gateways and routers**
- Envoy AI Gateway released v1.1.0 on 21 Aug 2026, the first minor release on its stable 1.x API. It added MCP hostname routing. — [Envoy AI Gateway v1.1 release notes](https://aigateway.envoyproxy.io/release-notes/v1.1); [v1.0 announcement](https://aigateway.envoyproxy.io/blog/v1.0-release-announcement/); [MCP implementation blog](https://aigateway.envoyproxy.io/blog/mcp-implementation/)
- Tetrate and Tyk pages say Envoy AI Gateway is becoming "Agent Router" and joining AAIF. I could not confirm this from an official source. — [Tetrate](https://tetrate.io/learn/ai/best-enterprise-ai-gateway); [Tyk comparison](https://tyk.io/learning-center/open-source-ai-gateways/)
- Portkey's gateway was reportedly made fully open source in March 2026, with a claim of more than 1 trillion tokens processed per day. Its MCP Gateway was GA by Jan 2026. One source says Portkey became the Prisma AIRS AI Gateway inside Palo Alto Networks. — [AOL/press, 24 Mar 2026](https://lite.aol.com/tech/story/0022/20260324/9677252.htm); [Portkey changelog Jan 2026](https://portkey.ai/docs/changelog/2026/january); [Portkey MCP](https://portkey.ai/features/mcp-new)
- LiteLLM was cited at v1.98.0 (22 Aug 2026). — [Vercel "LiteLLM alternatives"](https://vercel.com/i/litellm-alternatives)
- Tetrate, a competitor, claims LiteLLM shipped malware in March and on 21 Oct 2026 and has at least six CVEs. **Unverified, and the source has a conflict of interest.** Check primary advisories before relying on this. — [Tetrate](https://tetrate.io/learn/ai/best-enterprise-ai-gateway)
- OpenRouter was a launch supporter of Open Responses and is listed in Temporal's integrations directory. — [InfoQ](https://www.infoq.com/news/2026/02/openai-open-responses); [Temporal blog, 19 Nov 2026](https://temporal.io/blog/temporal-ai-partner-ecosystem)

### Inferences
- **Lingua franca, plainly stated:** If you can call a model only one way, use the OpenAI Chat Completions shape. Every gateway, open server and major cloud accepts it. For agent loops that need reasoning items, hosted tools and multi-turn state, Open Responses is the forward path, and it now has neutral governance under AAIF. Anthropic Messages is the dialect you need for the Claude-native tooling ecosystem. A neutral suite should model requests internally in a Responses-like item model and ship adapters for all three.
- The missing piece is that Anthropic and Google had not publicly backed Open Responses as of the sources found. Databricks serving Claude and Gemini behind an Open Responses endpoint shows gateways are filling that gap instead of the model labs.
- Tool and function calling converge on JSON Schema for parameters in all three dialects. **[background, not re-verified]**: OpenAI strict structured outputs, Anthropic tool `input_schema` and Gemini function declarations all take JSON Schema subsets. Each vendor supports a different subset, which is a known portability trap.

### Verdicts and suggestions

| Item | Governs | Verdict | Suggestion |
|---|---|---|---|
| OpenAI Chat Completions shape | OpenAI (de facto) | **De facto** (compatibility floor) | **Adopt** as the baseline adapter every component must accept. |
| Open Responses / Responses API | AAIF (Linux Foundation) since 22 Oct 2026; Apache-2.0 | **Emerging, moving fast toward de facto** | **Align**: use it as the internal canonical request/response model; run its compliance tool in CI. |
| Anthropic Messages shape | Anthropic (de facto) | **De facto second dialect** (Ollama, vLLM, NeMo) | **Adopt** an adapter; needed for Claude-native agents. |
| JSON Schema for tools and structured output | JSON Schema org; vendor subsets | **De facto** | **Adopt**; keep a "portable subset" lint in guardrails. |
| LiteLLM | BerriAI (open-core) | **De facto** Python proxy, but **contested** on security (unverified claims) | **Align** (support it as a backend); pin versions and verify supply chain. |
| OpenRouter | Commercial | **De facto** hosted router for open models | **Align** (test target). |
| Envoy AI Gateway (maybe "Agent Router") | Envoy/CNCF community; AAIF move unconfirmed | **Emerging** (v1.x stable, K8s-native) | **Watch**; align if the AAIF move is confirmed. |
| Portkey | Open-sourced in 2026; Palo Alto ownership reported | **Contested** (ownership change) | **Watch**. |

### Gaps
- No primary source found for Google Gemini's OpenAI-compatibility endpoint status in 2026. **[background, not re-verified]**: Gemini offered an OpenAI-compatible endpoint from late 2024.
- The Open Responses spec version number and the full adopter list after the AAIF donation were not retrieved; The New Stack and AWS article bodies were truncated.
- No confirmed Azure AI Foundry / Microsoft position on Open Responses was found. **[background, not re-verified]**: Azure OpenAI serves the Responses API natively.
- No GitHub star counts were retrieved for LiteLLM, vLLM or Ollama.

---

## Q2. Which durable-execution engines are agent frameworks converging on?

### Takeaway
**Temporal is the de facto durable-execution engine for agents.** It has first-party integrations with the OpenAI Agents SDK (GA 23 Mar 2026), Google ADK, Strands, Pydantic AI and LangGraph (preview, Jul 2026). The second tier is Postgres-native **DBOS** and lightweight **Restate**. Pydantic AI is the most engine-neutral framework, supporting Temporal, DBOS, Prefect, Restate, AWS Lambda durable functions, Azure Durable Task and Airflow. The clouds are shipping their own: AWS Lambda durable functions (Dec 2025) and Azure Durable Task for LangGraph (preview, Nov 2026). LangGraph checkpointing is state persistence, not durable execution.

### Cited Findings

**Temporal**
- The OpenAI Agents SDK + Temporal integration went from public preview (mid-2025) to **GA on 23 Mar 2026**. Each model call and tool call runs as a retried, recorded Temporal Activity. — [Temporal blog](https://temporal.io/blog/announcing-openai-agents-sdk-integration); [InfoQ, Sep 2025](https://www.infoq.com/news/2025/09/temporal-aiagent)
- In Apr 2026, Temporal shipped an extension for OpenAI's sandbox agents inside OpenAI's own repository. — [Temporal blog](https://temporal.io/blog/introducing-temporal-and-agentic-sandboxes-openai-agents-sdk)
- Temporal's 19 Nov 2026 ecosystem post names integrations with the OpenAI Agents SDK, Google ADK, the Google Gen AI SDK, AWS Strands Agents and Pydantic AI. It also lists partners Fireworks, Braintrust, Langfuse, Arize and OpenRouter. In Temporal's 2026 survey, daily-or-more agent use rose from 47.3% to 80.8% in a year, and "tracking state" was named the biggest blocker. — [Temporal blog, 19 Nov 2026](https://temporal.io/blog/temporal-ai-partner-ecosystem)
- Temporal's AI docs also list Mastra and the TypeScript OpenAI Agents SDK. — [Temporal Durable AI docs](https://docs.temporal.io/ai.md)
- The Temporal LangGraph plugin (Python) was announced in **Jul 2026, in public preview**. It runs a graph as a Workflow and each node as an Activity. It requires temporalio ≥ 1.27.0, and long graphs need continue-as-new to stay under the history size limit. — [Temporal blog](https://temporal.io/blog/temporal-langgraph-plugin-durable-execution); [Temporal docs](https://docs.temporal.io/develop/python/integrations/langgraph)

**Pydantic AI as the neutral framework**
- Pydantic AI officially supports Temporal, DBOS, Prefect and Restate as durable-execution engines. Its docs also list AWS Lambda, Absurd, pgtask, Azure Durable Task and Apache Airflow backends. — [Pydantic AI durable execution docs](https://pydantic.dev/docs/ai/durable-execution/overview/); [backends](https://pydantic.dev/docs/ai/capabilities/durable_execution/backends/index.md)
- The Restate + Pydantic AI integration (12 May 2026) adds durable execution, sessions and human-in-the-loop pauses. — [Pydantic article](https://pydantic.dev/articles/restate-durable-execution-pydanticai.md)
- DBOS + Pydantic AI is a native integration. — [Pydantic article](https://pydantic.dev/articles/pydantic-ai-dbos.md)

**DBOS**
- DBOS is a library that keeps the workflow log in Postgres, with no separate workflow server. One comparison calls it the youngest option. — [HackerNoon comparison](https://hackernoon.com/durable-execution-for-ai-agents-langgraph-dbos-inngest-and-temporal-compared)
- A secondary blog reports a 20 Jul 2026 release with Vercel AI SDK middleware and a Temporal-compatible Python SDK. **Not confirmed from a primary source.** — [dev.to](https://dev.to/mr_manushukla/durable-ai-agents-without-temporal-exactly-once-workflows-on-postgres-with-dbos-2026-5a6n)
- No official LangGraph–DBOS integration was found.

**Cloud-native durable functions**
- AWS Lambda durable functions launched on 2 Dec 2025 for Python and Node.js. They work by checkpoint-and-replay. — [AWS What's New, Dec 2025](https://aws.amazon.com/about-aws/whats-new/2025/12/lambda-durable-multi-step-applications-ai-workflows); [InfoQ](https://www.infoq.com/news/2025/12/aws-lambda-durable-functions)
- The Lambda durable functions + Pydantic AI integration (10 Sep 2026) makes each model and tool call a durable step. AWS also has a multi-agent blog and a Bedrock AgentCore Runtime case study (Weathernews). — [AWS What's New, Sep 2026](https://aws.amazon.com/about-aws/whats-new/2026/09/aws-lambda-durable-pydantic-ai/); [AWS Compute Blog](https://aws.amazon.com/blogs/compute/building-fault-tolerant-multi-agent-ai-workflows-with-aws-lambda-durable-functions/); [AWS builders-flash](https://aws.amazon.com/jp/builders-flash/202607/weathernews-ai-doc-generation/)
- A Kiro power for durable functions launched on 5 Mar 2026. — [AWS What's New](https://aws.amazon.com/about-aws/whats-new/2026/03/lambda-durable-kiro-power)
- Azure Durable Task for LangGraph agents is in **public preview (Nov 2026)** in `langchain-azure-compute` ≥ 0.2.0. It keeps the LangGraph checkpointer and uses the Durable Task Scheduler for execution, retries and failover. — [Microsoft Tech Community](https://techcommunity.microsoft.com/blog/appsonazureblog/introducing-azure-durable-task-for-langgraph-agents/4574019); [MS Learn: Durable Task for AI agents](https://learn.microsoft.com/azure/durable-task/sdks/durable-task-for-ai-agents)

**LangGraph checkpointing vs durable execution**
- LangGraph checkpoints state, but a run lives in a single process, so if the process dies the run dies too. When it is combined with Temporal, the integration recommends `InMemorySaver` only where LangGraph requires a checkpointer, so Temporal history and LangGraph checkpoints can diverge. — [HackerNoon](https://hackernoon.com/durable-execution-for-ai-agents-langgraph-dbos-inngest-and-temporal-compared); [DZone: state ownership](https://dzone.com/articles/temporal-langgraph-state-ownership)
- LangChain's own comparison page argues against Temporal for agents. This is vendor marketing. — [LangChain: LangGraph vs Temporal](https://langchain.com/resources/langgraph-vs-temporal)

**Inngest**
- Inngest promotes durable execution for agents and publishes a 2026 benchmark report. No framework-integration evidence was found in this session. — [Inngest blog](https://www.inngest.com/blog/durable-execution-key-to-harnessing-ai-agents)

### Inferences
- The pattern frameworks are converging on is "each model call and tool call is a durable step or activity". OpenAI Agents SDK + Temporal, Pydantic AI + all of its backends, and Lambda durable functions all use it. That pattern is the real standard. No engine is the standard, and there is no cross-engine spec.
- Temporal leads on breadth of first-party framework integrations, including one shipped inside OpenAI's own repo. DBOS fits teams that already run Postgres. The clouds lock agents in through Lambda durable functions and Azure Durable Task.
- For the reader's suite, define a small durable-step port (run step, record result, replay) with adapters for Temporal and DBOS first, then Lambda and Durable Task. The stateful-simulation component can reuse replay logs for evals.

### Verdicts and suggestions

| Engine | Governs | Agent framework integrations found | Verdict | Suggestion |
|---|---|---|---|---|
| Temporal | Temporal Technologies (MIT open source + cloud) | OpenAI Agents SDK (GA Mar 2026), Google ADK, Gen AI SDK, Strands, Pydantic AI, Mastra, LangGraph (preview Jul 2026) | **De facto** | **Adopt**: first adapter behind a durable-step port. |
| DBOS | DBOS Inc. (open source library) | Pydantic AI (native); Vercel AI SDK (unconfirmed) | **Emerging** | **Align**: second adapter (Postgres-only, light). |
| Restate | Restate (open source runtime) | Pydantic AI (May 2026) | **Emerging** | **Watch**. |
| Inngest | Inngest (commercial/OSS SDKs) | None confirmed | **Emerging / niche** (TypeScript event-driven) | **Watch**. |
| LangGraph checkpointing | LangChain | LangGraph only | **De facto inside LangGraph**, but not durable execution | **Align**: map checkpoints into the suite's state model; don't treat them as durability. |
| AWS Lambda durable functions | AWS | Pydantic AI (Sep 2026), AgentCore case studies | **Emerging** (cloud-native) | **Align** via adapter for AWS users. |
| Azure Durable Functions / Durable Task | Microsoft | LangGraph (preview Nov 2026), Pydantic AI | **Emerging** | **Align** via adapter for Azure users. |
| AWS Step Functions | AWS | None agent-specific found | **Fading for agent loops** (my inference; still used for orchestration) | **Watch**. |

### Gaps
- No confirmed Microsoft Agent Framework or CrewAI durable-execution integrations were found in this session.
- No adoption numbers for DBOS, Restate or Inngest, and no GitHub stars, were retrieved.
- No primary source was found for the DBOS Jul 2026 release.

---

## Q3. Data, context, packaging and prompt formats: candidate-by-candidate status

### Takeaway
**MCP is the de facto standard for agent data and tool access.** Its 2026-07-28 spec moved to a stateless core with OAuth/OIDC-aligned auth, under AAIF governance. **pgvector/Postgres is the default vector store for agent memory**, though no market-share data was found. **Semantic-layer standards are converging on OSI**, which is now **Apache Ossie (incubating)**, but it is still at spec v0.1.x. **Prompt file formats are fragmented**: Dotprompt and Prompty have not become standards, and Jinja-style templating remains the de facto approach.

### Cited Findings

**MCP**
- The MCP spec **2026-07-28** shipped on 28 Jul 2026, after the release candidate was locked on 21 May 2026. It redesigns MCP around a stateless core so it works the same on a laptop and behind an enterprise gateway. It aligns auth with how OAuth 2.0 and OIDC are deployed in practice. Extensions (including Tasks and MCP Apps) now have reverse-DNS IDs and their own versioning. A 12-month deprecation window applies to legacy versions. — [MCP blog, 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/); [AAIF migration guide](https://aaif.io/blog/mcp-2026-07-28-whats-changing-and-how-to-migrate); [The Register, 29 Jul 2026](https://theregister.com/ai-and-ml/2026/07/29/mcp-gets-an-enterprise-makeover/5280027)
- Anthropic donated MCP to the AAIF (Linux Foundation) in Dec 2025. — [AAIF blog](https://aaif.io/blog/mcp-graduates-to-enterprise-infrastructure-stateless-architecture-formal-governance-and-security)
- Gateways now route MCP as well as models: Envoy AI Gateway has MCP hostname routing, and Portkey has an MCP Gateway. — [Envoy AI Gateway](https://aigateway.envoyproxy.io/blog/mcp-implementation/); [Portkey](https://portkey.ai/features/mcp-new)

**Semantic layer: OSI, now Apache Ossie**
- Snowflake announced the first OSI spec on 27 Jan 2026 in an Apache-2.0 Git repo. — [Snowflake blog](https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/)
- An April 2026 community update set up working groups, including one on model converters and developer tools. — [Ossie update, Apr 2026](https://ossie.apache.org/updates/osi-april-2026-community-update/)
- On 10 Jul 2026 the project was accepted into the Apache Incubator as **Apache Ossie (incubating)**. — [ossie.apache.org](https://ossie.apache.org/)
- The released spec is 0.1.1, with 0.2.0.dev0 in draft (per a third-party source). — [Atlan](https://atlan.com/know/ai-agent/semantic-layer/what-is-open-semantic-interchange/)

**Vector stores and pgvector**
- pgvector 0.8 added iterative index scans, which fix filtered-search recall. A dedicated vector DB is still justified for sub-20 ms p99 latency, billions of vectors, or GPU ANN. — [ClickHouse guide, Jun 2026](https://clickhouse.com/resources/engineering/scale-vector-search-postgres)
- Agent memory is consolidating onto Postgres extensions. This is a vendor source. — [Tiger Data, Jan 2026](https://www.tigerdata.com/learn/building-ai-agents-with-persistent-memory-a-unified-database-approach)
- AWS supports pgvector 0.8.0 on Aurora and RDS PostgreSQL. — [AWS What's New, Aurora](https://aws.amazon.com/about-aws/whats-new/2025/04/pgvector-0-8-0-aurora-postgresql); [RDS](https://aws.amazon.com/about-aws/whats-new/2024/11/amazon-rds-for-postgresql-pgvector-080)
- Debian packages pgvector 0.8.2. — [Debian sources](https://sources.debian.org/src/pgvector/0.8.2-1/README.md)

**Prompt formats**
- Dotprompt (Google/Genkit) uses Handlebars templates with YAML frontmatter for model and schema settings. It has implementations in JS/TS, Python, Go, Rust, Java and Dart against a shared spec. — [google/dotprompt](https://github.com/google/dotprompt); [Genkit docs](https://genkit.dev/docs/dotprompt/); [DeepWiki](https://deepwiki.com/google/dotprompt/1.1-what-is-dotprompt)
- Prompty (Microsoft) uses markdown with YAML frontmatter. Its v2 branch is **alpha**, and the file format may change. The PyPI package is at 2.1.0, and v1 files auto-migrate with deprecation warnings. — [microsoft/prompty](https://github.com/Microsoft/prompty/); [PyPI prompty](https://pypi.org/project/prompty/)
- Agent Skills (SKILL.md folders, from Anthropic) were contributed to AAIF on 22 Oct 2026. This is a packaging format for instructions and context, adjacent to prompt formats. — [SiliconANGLE](https://siliconangle.com/2026/10/22/agentic-ai-foundation-adds-four-more-open-source-ai-tools/)

### Inferences
- Prompt formats have converged loosely on the pattern "YAML frontmatter + templated body", but no single file format has won. Agent Skills (SKILL.md) now under AAIF is the most likely neutral packaging standard for agent instructions. That is an inference from governance, not adoption data.
- OSI/Ossie is the only cross-vendor semantic-layer interchange spec. At v0.1.x it is too early to call de facto, while dbt MetricFlow is the most used implementation **[background, not re-verified]**.

### Verdicts and suggestions

| Item | Governs | Status / version | Verdict | Suggestion |
|---|---|---|---|---|
| MCP | AAIF (LF) since Dec 2025 | Spec 2026-07-28 (stateless core, OAuth/OIDC) | **De facto** | **Adopt**: catalogs and guardrails should be MCP-native; test against the 2026-07-28 spec and its 12-month deprecation window. |
| Agent Skills (SKILL.md) | AAIF since 22 Oct 2026 | Newly donated | **Emerging** | **Align**: catalog entries should be packageable as skills. |
| pgvector / Postgres | Open source (pgvector project) | 0.8.x; on Aurora and RDS | **De facto default** for small and medium agent memory (no market-share data) | **Adopt** as the reference store; keep a vector-store port for dedicated DBs. |
| Dedicated vector DBs (Pinecone, Qdrant, Weaviate, Milvus) | Vendors | No 2026 data retrieved | **Contested** (scale niche) | **Watch** / adapter only. |
| OSI → Apache Ossie | Apache Incubator (since 10 Jul 2026) | Spec 0.1.1; 0.2 draft | **Emerging** | **Watch**; align the semantic catalog schema once 0.2 lands. |
| dbt MetricFlow | dbt Labs | Not verified this session | **De facto implementation** [background] | **Align** (OSI-compatible import). |
| Apache Iceberg / Delta for agent data | Apache / LF | Not researched this session | [background]: Iceberg is the cross-engine table-format winner; Delta is dominant in Databricks | **Align** for eval and trace storage at scale. |
| Dotprompt | Google | Multi-language implementations | **Emerging / niche** (Genkit-centric) | **Watch**. |
| Prompty | Microsoft | v2 alpha, PyPI 2.1.0 | **Contested** (unstable format) | **Watch**. |
| Jinja2 templates | Pallets | [background] used by Hugging Face chat templates and many frameworks | **De facto** for templating | **Adopt** internally. |
| GGUF / safetensors / ONNX | llama.cpp (GGUF), Hugging Face (safetensors), LF AI (ONNX) | Not researched this session | [background]: GGUF de facto for local quantised models; safetensors de facto for weights; ONNX fading for LLMs but alive for edge and classic ML | **Align** (consume only; the suite does not package models). |
| Ollama / vLLM serving | Ollama Inc.; vLLM (PyTorch Foundation) [background] | vLLM v0.21 docs; Ollama serves OpenAI, Anthropic and Open Responses shapes | **De facto** for local and self-hosted serving | **Adopt** as test targets for adapter conformance. |

### Gaps
- No 2026 primary data was retrieved on vector-store market share, embedding format standards, or Iceberg/Delta use specifically for agent data.
- No confirmed linkage between Prompty and Microsoft Agent Framework was found.
- No dbt MetricFlow or OSI adoption numbers were found.
- No data was retrieved on GGUF, safetensors or ONNX versions or governance changes in 2026.
