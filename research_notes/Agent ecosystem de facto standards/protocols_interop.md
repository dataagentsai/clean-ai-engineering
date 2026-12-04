# Agent ecosystem de facto standards: protocols, interop, definition and UI specs (as of 5 Dec 2026)

Scope: tool/context protocols (MCP), agent-to-agent (A2A, ACP, ANP, AGNTCY), repo/instruction files (AGENTS.md, Agent Skills, llms.txt), UI protocols (AG-UI, A2UI, MCP Apps, OpenAI Apps SDK), agent definition formats (Oracle Agent Spec, Docker cagent, Microsoft declarative agents), and Agentic AI Foundation (AAIF) governance. Research ran 5 Dec 2026 with about 18 search/fetch calls. Many search hits were secondary blogs. Primary sources (MCP blog, AAIF blog, Microsoft devblogs, VS Code blog) are preferred where they were found. Where sources disagree, these notes say so.

## Q1. Which standards are de facto, and which are vendor-pushed but contested? (per-standard status and governance)

### Takeaway
By December 2026 the main agent protocols sit under one neutral body: the Linux Foundation's Agentic AI Foundation (AAIF). It hosts MCP, A2A, AGENTS.md, Agent Skills and six other projects. MCP, AGENTS.md and Agent Skills are de facto standards. A2A is a stable v1.0 standard with cloud-level adoption, but framework support is thinner. In the UI layer, MCP Apps has absorbed MCP-UI and the OpenAI Apps SDK. AG-UI is the de facto agent-to-frontend event stream. A2UI is still emerging. Agent definition formats (Oracle Agent Spec, cagent YAML, Microsoft declarative YAML) remain fragmented and vendor-specific. None of them is a standard.

### Cited Findings

**Agentic AI Foundation (AAIF): the umbrella**
- The Linux Foundation announced AAIF on 9 Dec 2025. Its three founding projects were MCP (from Anthropic), goose (from Block) and AGENTS.md (from OpenAI) — [Unite.AI](https://www.unite.ai/agentic-ai-foundation-adds-four-projects-to-reach-10-in-first-year/)
- The Platinum members at formation were AWS, Anthropic, Block, Bloomberg, Cloudflare, Google, Microsoft and OpenAI — [Unite.AI](https://www.unite.ai/agentic-ai-foundation-adds-four-projects-to-reach-10-in-first-year/)
- On 22 Oct 2026, AAIF added four projects: Agent Skills (Anthropic), Open Responses (OpenAI), OpenEnv (Hugging Face) and OpenSandbox (Alibaba). That brought it to 10 hosted projects in its first year — [Unite.AI](https://www.unite.ai/agentic-ai-foundation-adds-four-projects-to-reach-10-in-first-year/)
- The full list of 10 projects is Agent Router, Agent Skills, A2A, AGENTS.md, agentgateway, goose, MCP, Open Responses, OpenEnv and OpenSandbox — [Credal summary of the AAIF projects page](https://credal.ai/blog/what-is-the-agentic-artificial-intelligence-foundation-aaif). Join dates and contributors for Agent Router and agentgateway were not found.
- One secondary source claims 146 members after 18 Gold and 79 Silver members joined in early 2026. This figure has a single source and is unverified — [search summary citing AAIF guides](https://alatirok.com/agentic-ai-foundation/)
- AGNTCY (from Cisco's Outshift) has an open project proposal to join AAIF — [aaif/project-proposals #57](https://github.com/aaif/project-proposals/issues/57)

**Model Context Protocol (MCP): tools and context**
- Governance: MCP was donated to AAIF at the foundation's formation in December 2025 — [Unite.AI](https://www.unite.ai/agentic-ai-foundation-adds-four-projects-to-reach-10-in-first-year/)
- AAIF reported more than 10,000 published MCP servers at its formation — [Unite.AI](https://www.unite.ai/agentic-ai-foundation-adds-four-projects-to-reach-10-in-first-year/)
- **Current spec: 2026-07-28**, published 28 Jul 2026. It replaces 2025-11-25. The release candidate came out 21 May 2026 and beta SDKs on 29 Jun 2026 — [MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/); [hidekazu-konishi timeline](https://hidekazu-konishi.com/entry/mcp_specification_version_timeline.html)
- Main changes in 2026-07-28:
  - **Stateless core.** The `initialize`/`initialized` handshake and the `Mcp-Session-Id` header are removed (SEP-2575, SEP-2567). Each request carries its own version, client info and capabilities in `_meta`. An optional `server/discover` call reports capabilities up front. Any server instance behind a load balancer can serve any request.
  - **Multi Round-Trip Requests (SEP-2322)** replace server-initiated elicitation, sampling and roots.
  - **Header-based routing (SEP-2243).** `Mcp-Method`/`Mcp-Name` headers let gateways route and meter without parsing the body.
  - **Cacheable lists (SEP-2549).**
  - **Tasks** moved into the `io.modelcontextprotocol/tasks` extension (SEP-2663).
  - **Formal extensions framework.** Tasks, MCP Apps and Enterprise Managed Authorization are named as extensions.
  - **Authorization.** Adds RFC 9207 issuer validation. Dynamic Client Registration (DCR) is deprecated in favour of Client ID Metadata Documents (CIMD).
  - **Deprecations (SEP-2577).** Roots, Sampling and Logging are deprecated with at least 12 months of support. The legacy HTTP+SSE transport is also deprecated.
  - **SDKs.** TypeScript, Python, Go and C# support the new version. Rust support is in beta.
  - Source for all of the above — [MCP blog 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- "MCP 2.0" is an informal nickname. Spec revisions are named by date. A roadmap for the next revision was published around 22 Aug 2026 with no release date — [search summary of mcpstepbystep / theaicareerlab](https://mcpstepbystep.com/learn/the-2026-reset/)
- Anthropic is bringing 2026-07-28 to Claude — [Claude blog](https://claude.com/blog/bringing-mcp-2026-07-28-to-claude). Microsoft shipped MCP C# SDK v2.0 — [.NET Blog](https://devblogs.microsoft.com/dotnet/announcing-v20-of-the-official-mcp-csharp-sdk/). Cloudflare published "The next generation of MCP" — [Cloudflare blog](https://blog.cloudflare.com/mcp-v2)
- **MCP Registry.** It launched in preview on 8 Sep 2025 with an open OpenAPI spec so others can build compatible sub-registries — [MCP blog](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/). The official docs still say "currently in preview… breaking changes or data resets may occur before general availability" — [modelcontextprotocol.io/registry/about](https://modelcontextprotocol.io/registry/about). No 2026 GA announcement was found.

**MCP Apps (absorbed MCP-UI and the OpenAI Apps SDK)**
- MCP Apps was announced on 26 Jan 2026 as the first official MCP extension. Anthropic, OpenAI and open-source contributors co-developed it, building on MCP-UI and the OpenAI Apps SDK (proposal SEP-1865, Nov 2025). It launched in Claude (web and desktop), goose and VS Code Insiders, with ChatGPT "starting this week" — [MCP blog](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/); [VS Code blog](https://code.visualstudio.com/blogs/2026/01/26/mcp-apps-support); [The Register](https://www.theregister.com/2026/01/26/claude_mcp_apps_arrives); [The New Stack](https://thenewstack.io/anthropic-extends-mcp-with-an-app-framework/)
- One secondary source says OpenAI's own docs now tell developers to start with MCP Apps. Later reports add Cursor, GitHub Copilot and Postman as clients. Both claims are unverified — [Artificial Wit](https://www.artificialwit.com/blog/generative-ui-explained); [search summary](https://dev.to/abewheeler/sunpeak-is-all-in-on-mcp-apps-2lg8)
- MCP Apps appears on the Thoughtworks Technology Radar (platforms) — [Thoughtworks](https://www.thoughtworks.com/es-cl/radar/platforms/mcp-apps)

**Agent2Agent (A2A) and Agent Cards**
- Google launched A2A in April 2025. The Linux Foundation launched the A2A project in June 2025 with founding members AWS, Cisco, Google, Microsoft, Salesforce, SAP and ServiceNow — [LF press release](https://linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents); [AAIF blog](https://aaif.io/blog/a2a-joins-aaif)
- **A2A v1.0, "the first stable specification, shipped in March 2026."** — [AAIF blog](https://aaif.io/blog/a2a-joins-aaif). One secondary source claims v0.3.0 RC in Feb 2026 instead. The AAIF primary source is preferred.
- A2A **moved into AAIF on 17 Aug 2026** — [AAIF blog](https://aaif.io/blog/a2a-joins-aaif); [Axios](https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards); [Techzine](https://www.techzine.eu/news/devops/143659/google-transfers-a2a-to-the-agentic-ai-foundation/). Some coverage says 20 Aug.
- AAIF says A2A is backed by "over 150 organizations". It names native integration in Google Cloud (ADK, Agent Engine, Cloud Run, GKE), Azure AI Foundry and AWS Bedrock AgentCore, plus Huawei Celia, Tencent WeChat, and PayPal/Google via the Agent Payments Protocol (AP2) — [AAIF blog](https://aaif.io/blog/a2a-joins-aaif)
- In v1.0, Agent Cards are served at `/.well-known/agent-card.json` and can optionally be signed with JWS over JCS (RFC 8785) canonicalisation — [A2A 1.0 announcement (search snippet)](https://raw.githubusercontent.com/a2aproject/A2A/main/docs/announcing-1.0.md); [AAIF builder's guide part 2](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-2-migration-security-and-production). Critics point out that signatures prove integrity, not identity or truthful capability claims — [Level Up](https://levelup.gitconnected.com/a2as-signed-agent-cards-prove-integrity-not-identity-2b1a017341ce); [arXiv 2611.18887](https://arxiv.org/pdf/2611.18887). There is also an IETF individual draft, "AgentCard" (Apr 2026) — [IETF draft-aevum-agentcard-00](https://www.ietf.org/ietf-ftp/internet-drafts/draft-aevum-agentcard-00.html)

**IBM ACP (merged into A2A)**
- IBM's BeeAI team announced that ACP would merge into A2A under the Linux Foundation and wound down ACP development. The ACP repo was archived on 27 Aug 2025 — [i-am-bee discussion #5](https://github.com/orgs/i-am-bee/discussions/5); [Zuplo](https://zuplo.com/blog/agent-protocol-stack-mcp-a2a-acp-2026)
- Naming collision: "ACP" also commonly means Zed's Agent Client Protocol (editor-to-coding-agent). That is a different spec and was not researched here — [dev.to mapping](https://dev.to/kanywst/mapping-mcp-a2a-and-acp-telling-ai-agent-protocols-apart-in-2026-1hha)

**ANP and AGNTCY**
- ANP (Agent Network Protocol, a DID-based decentralised protocol): no 2026 adoption evidence was found.
- AGNTCY includes OASF (the Open Agentic Schema Framework), Agent Directory, SLIM and Identity. OASF v1.1.0 was released on 10 Jul 2026. AGNTCY has proposed itself to AAIF. Its self-reported reference-app traction is small (109 stars, 18 contributors) — [AAIF proposal #57](https://github.com/aaif/project-proposals/issues/57); [Safeguard explainer](https://safeguard.sh/resources/blog/agntcy-explained-agent-directory-oasf-slim-and-agent-identity-under-the-linux-foundation)
- OASF records can travel inside A2A Agent Cards through a discovery extension. That makes OASF a skills taxonomy that complements A2A rather than competing with it — [AAIF proposal #57 quoting the OASF README](https://github.com/aaif/project-proposals/issues/57)

**AGENTS.md**
- OpenAI contributed AGENTS.md to AAIF at its founding. AAIF reported more than 60,000 open-source projects using it at formation — [Unite.AI](https://www.unite.ai/agentic-ai-foundation-adds-four-projects-to-reach-10-in-first-year/)

**Agent Skills (SKILL.md)**
- Anthropic published the open spec at agentskills.io on 18 Dec 2025 — [paperclipped](https://www.paperclipped.de/en/blog/agent-skills-open-standard-interoperability/). It was donated to AAIF on 22 Oct 2026 — [Unite.AI](https://www.unite.ai/agentic-ai-foundation-adds-four-projects-to-reach-10-in-first-year/)
- AAIF figures: more than 70 agent platforms support it, with over 1 million skills published and about 280 million installs — [Unite.AI quoting AAIF](https://www.unite.ai/agentic-ai-foundation-adds-four-projects-to-reach-10-in-first-year/)
- Reported vendor uptake (secondary sources):
  - VS Code 1.109 made Agent Skills GA by 5 Feb 2026. Copilot supports skills in VS Code, Copilot CLI and the cloud agent.
  - OpenAI Codex reads `.agents/skills/` and deprecated its custom prompts in favour of SKILL.md.
  - Google Antigravity and Gemini CLI adopted it in January 2026.
  - Sources: [aictrl.dev](https://aictrl.dev/blog/skill-md-adoption-trajectory); [sharepointaiskills](https://www.sharepointaiskills.com/articles/agent-skills-standard-skill-md-cross-platform); [claudiasop](https://claudiasop.com/blog/agent-skills-open-standard.html)

**llms.txt**
- There is no foundation and no formal spec body. About 10% of 300k domains have the file (SE Ranking). In one study, 97% of llms.txt files got zero AI-crawler requests in the study month. No major AI search provider has publicly confirmed reading the file — [Project LLMs.txt](https://projectllmstxt.com/blog/llms-txt-adoption-2026); [Casey Burridge](https://caseyrb.com/blog/state-of-llms-txt-adoption/); [Limy](https://limy.ai/blog/llms-txt-in-2026-the-full-guide)

**AG-UI (CopilotKit)**
- AG-UI is an event-based agent-to-frontend protocol — [AG-UI docs](https://docs.ag-ui.com/introduction)
- Integration tiers listed in the AG-UI README and secondary sources:
  - Partnerships: LangGraph and CrewAI.
  - First-party: Microsoft Agent Framework, Google ADK, AWS Strands, Bedrock AgentCore and Pydantic AI. One review puts Pydantic AI in the community tier instead.
  - Also supported: Mastra, Agno, LlamaIndex and AG2.
  - Community integrations: Claude Agent SDK.
  - In progress: OpenAI Agents SDK and Cloudflare Agents.
  - Sources: [rywalker review](https://rywalker.com/research/ag-ui); [AG-UI GitHub mirror](https://github.com/MyPrototypeWhat/ag-ui)
- AWS reportedly added runtime-level AG-UI support in March 2026 (single secondary source) — [rywalker](https://rywalker.com/research/ag-ui)

**A2UI (Google)**
- Google's developer blog (April 2026) called A2UI v0.9 "the new standard for portable, framework-agnostic generative UI" — [Google Developers Blog](https://developers.googleblog.com/a2ui-v0-9-generative-ui/)
- One blog claims A2UI 1.0 shipped on 11 Nov 2026. This was not confirmed by a primary source — [Applied Technology Index](https://appliedtechnologyindex.com/research/2026-comparative-analysis-agent-user-interface-protocols-generative-ui/)
- The layering is usually described as complementary: AG-UI is the transport, A2UI is the declarative UI payload, and MCP Apps is the tool-attached embedded app. A2UI can run over AG-UI — [Artificial Wit](https://www.artificialwit.com/blog/generative-ui-explained); [AG-UI docs](https://docs.ag-ui.com/introduction)

**Agent definition formats**
- **Oracle Open Agent Specification (Agent Spec).** A declarative, framework-agnostic language for defining agents and workflows, "inspired by ONNX". It uses runtime adapters to compile to target frameworks. Its technical report was published in Oct 2025 — [Oracle blog](https://blogs.oracle.com/ai-and-datascience/introducing-open-agent-specification); [arXiv 2510.04173](https://arxiv.org/pdf/2510.04173). No 2026 adoption evidence by other major frameworks was found.
- A separate, unrelated "Open Agent Spec" with an `oa` CLI at v1.5.0 exists at openagentspec.dev. Do not confuse the two — [openagentspec.dev](https://www.openagentspec.dev/)
- **Docker cagent.** Agent teams, tools and model providers are defined in YAML — [Cloud Native Now](https://cloudnativenow.com/contributed-content/build-and-orchestrate-agents-using-docker-cagent/); [DeepWiki](https://deepwiki.com/docker/cagent). No link to Agent Spec or to any cross-vendor standard was found.
- **Microsoft Agent Framework declarative agents.** Instructions, tools, memory and orchestration are defined in version-controlled YAML. In July 2026, declarative workflows reached 1.0 in both SDKs (Python `agent-framework-declarative` 1.0.0 and .NET `Microsoft.Agents.AI.Workflows.Declarative`) — [Microsoft devblogs, MAF 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/); [Microsoft devblogs, July 2026](https://devblogs.microsoft.com/agent-framework/?p=5678)

### Inferences
- **Status verdicts**, each with a one-line suggestion for the reader's "Lego assembler" suite:
  - **MCP — de facto** (the OpenTelemetry-equivalent of the agent stack). **Adopt.** Target spec 2026-07-28, stateless, with CIMD auth. Keep 2025-11-25 compatibility through the 12-month deprecation window.
  - **MCP Registry — emerging.** It is still in preview. **Align.** Publish `server.json` metadata and consume the registry OpenAPI. Do not depend on its uptime or data stability.
  - **MCP Apps — de facto for in-chat UI** (merged MCP-UI and the Apps SDK). **Adopt** for any tool that returns UI.
  - **OpenAI Apps SDK (standalone) — merged/fading** into MCP Apps. **Watch only.** Build to MCP Apps instead.
  - **A2A v1.0 — de facto at protocol level, emerging in framework practice.** It is under AAIF with 150+ organisations and native in all three hyperscaler agent platforms. **Adopt** for cross-framework agent calls. Publish an Agent Card per agent and verify signed cards when present, but do not treat a signature as proof of trust.
  - **IBM ACP — merged** into A2A. **Drop.**
  - **ANP — fading or niche** (no evidence found). **Watch only if** decentralised DID identity matters.
  - **AGNTCY / OASF — emerging/contested** (AAIF proposal pending, small traction). **Watch.** If needed, carry OASF skill taxonomy inside A2A cards rather than running a separate directory.
  - **AGENTS.md — de facto** for repo instructions to coding agents. **Adopt.** Ship one in every repo.
  - **Agent Skills / SKILL.md — de facto** (AAIF, 70+ platforms, adopted by OpenAI, Google and Microsoft). **Adopt** as the suite's skill-packaging format.
  - **llms.txt — contested/fading** (widely published, rarely read). **Watch.** It is cheap to emit, but do not rely on it.
  - **AG-UI — de facto for agent-to-frontend streaming** (first-party in MAF, ADK, Strands, AgentCore; partnerships with LangGraph and CrewAI). **Adopt** as the suite's UI event bus.
  - **A2UI — emerging.** **Align.** Accept A2UI payloads over AG-UI, but do not make it the primary format until 1.0 is confirmed.
  - **Oracle Agent Spec, Docker cagent YAML, MAF declarative YAML — contested/fragmented.** No cross-vendor agent-manifest standard exists. **Watch.** Keep your own neutral manifest and write import/export adapters, starting with MAF YAML and Agent Spec.
  - **Open Responses, OpenEnv, OpenSandbox, agentgateway, Agent Router — emerging** (new AAIF projects, Oct 2026). **Watch.** Open Responses is most relevant if the suite abstracts model APIs, and agentgateway if it proxies MCP or A2A traffic.
- **The de facto pattern:** de facto status in 2026 correlated with being (a) donated to AAIF and (b) implemented by at least two rival model vendors. MCP, AGENTS.md, Skills and MCP Apps meet both tests. A2A met (a) only in Aug 2026 and is still catching up on (b) at the framework level.
- **Consolidation:** consolidation happened through merging, not competition. ACP merged into A2A. MCP-UI and the Apps SDK merged into MCP Apps. A2A moved from a standalone LF project into AAIF. The remaining real contest is the agent definition/manifest layer, plus UI payload formats (A2UI against MCP Apps HTML resources).

### Gaps
- AAIF's exact total membership and its 2026 tier list come from one secondary source (146 members).
- Join dates and contributors for Agent Router and agentgateway were not found.
- The exact A2A v1.0 day in March 2026 and the full v1.0 changelog: the official announcement URL returned 404.
- Whether the MCP Registry reached GA in 2026 is not settled. The docs still say preview.
- A2UI 1.0 (claimed 11 Nov 2026) is unverified.
- No 2026 evidence was found on ANP, on Oracle Agent Spec adoption outside Oracle (WayFlow), or on Docker cagent's status.
- Microsoft 365 "declarative agents" (Copilot manifest) were not researched separately from MAF declarative YAML.

## Q2. What did the major frameworks actually ship in 2026?

### Takeaway
Every major framework now speaks MCP as a client. AG-UI support is broad and mostly first-party. A2A is native in the Google, AWS and Azure platforms, but Microsoft Agent Framework 1.0 shipped with A2A 1.0 support still "coming soon". Per-framework 2026 release-note evidence for LangGraph, CrewAI, OpenAI Agents SDK, Claude Agent SDK and Pydantic AI was not gathered in this pass, so those rows rely on AG-UI integration listings.

### Cited Findings
- **Microsoft Agent Framework (MAF)** (AutoGen and Semantic Kernel converged):
  - **1.0 GA on 2–3 Apr 2026** (sources differ by a day) for .NET and Python — [Microsoft devblogs](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/); [Visual Studio Magazine](https://visualstudiomagazine.com/articles/2026/04/06/microsoft-ships-production-ready-agent-framework-1-0-for-net-and-python.aspx)
  - It ships an MCP client.
  - It ships AG-UI, CopilotKit and ChatKit frontend adapters, including human-in-the-loop flows.
  - It ships declarative YAML agents.
  - "A2A 1.0 support coming soon" at GA — [Microsoft devblogs](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/); [Atlan](https://atlan.com/know/ai-agent/microsoft/agent-framework.md)
  - Declarative workflows reached 1.0 in July 2026 — [devblogs](https://devblogs.microsoft.com/agent-framework/?p=5678)
- **Google ADK / Agent Engine / Cloud Run / GKE:** native A2A — [AAIF blog](https://aaif.io/blog/a2a-joins-aaif). ADK natively emits AG-UI events (secondary source) — [rywalker](https://rywalker.com/research/ag-ui)
- **AWS Bedrock AgentCore:**
  - Native A2A — [AAIF blog](https://aaif.io/blog/a2a-joins-aaif)
  - AgentCore and Strands are first-party AG-UI integrations, with runtime AG-UI support reported for March 2026 — [rywalker](https://rywalker.com/research/ag-ui)
- **Azure AI Foundry:** native A2A — [AAIF blog](https://aaif.io/blog/a2a-joins-aaif)
- **LangGraph and CrewAI:** AG-UI launch partners ("partnership" tier) — [rywalker](https://rywalker.com/research/ag-ui)
- **Pydantic AI:** can expose an agent as an AG-UI endpoint directly. Its tier is listed as first-party by some sources and community by others — [rywalker](https://rywalker.com/research/ag-ui)
- **Claude Agent SDK:** a community AG-UI integration — [rywalker](https://rywalker.com/research/ag-ui)
- **OpenAI Agents SDK:** AG-UI integration "in progress" — [rywalker](https://rywalker.com/research/ag-ui)
- **MCP 2026-07-28 SDK support:** TypeScript, Python, Go and C# are at GA; Rust is in beta — [MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/). The MCP C# SDK is at v2.0 — [.NET Blog](https://devblogs.microsoft.com/dotnet/announcing-v20-of-the-official-mcp-csharp-sdk/)
- **Coding-agent hosts:**
  - SKILL.md is supported in VS Code/Copilot, Codex, Gemini CLI and Antigravity — [aictrl.dev](https://aictrl.dev/blog/skill-md-adoption-trajectory)
  - MCP Apps is supported in VS Code, Claude, goose and ChatGPT — [MCP blog](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/)

### Inferences
- **What a framework-neutral assembler can count on in Dec 2026:**
  - On the tool side: MCP (2026-07-28 with a fallback to 2025-11-25).
  - On the UI side: the AG-UI event stream.
  - For packaging: SKILL.md plus AGENTS.md.
  - For cross-framework agent calls: A2A v1.0. Expect to write A2A adapters yourself for frameworks whose native A2A support is late or partial (MAF at its 1.0 launch; the OpenAI Agents SDK and Claude Agent SDK are unconfirmed).
- **Stateless MCP (2026-07-28)** plus header-based routing makes gateway-style mediation (agentgateway, Cloudflare) much easier. A suite that sits between frameworks should plan a gateway component around these headers.

### Gaps
- No verified 2026 release notes were gathered for A2A/MCP support in LangGraph, CrewAI, OpenAI Agents SDK, Claude Agent SDK, Pydantic AI or Strands. These need a follow-up per framework.
- **Unverified recollection, not sourced this session; treat as older info:**
  - In 2025, OpenAI Agents SDK, Pydantic AI, Strands, Google ADK and LangGraph all had MCP client support.
  - In 2025, Google ADK, Strands, Pydantic AI (`to_a2a`) and the LangGraph Platform shipped A2A server endpoints.
- It is unconfirmed whether MAF shipped A2A 1.0 after April 2026.
- Whether the OpenAI Agents SDK has adopted A2A at all is unknown.
