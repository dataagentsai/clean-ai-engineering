# Security, guardrail/policy, and identity/auth standards for AI agents (state as of 5 Dec 2026)

Scope note: these notes come from about 20 web searches and fetches on 5 Dec 2026. Most sources are primary (OWASP, MCP spec, IETF datatracker, AWS, Microsoft, CSA, OpenID Foundation). Where a source is a vendor blog or secondary write-up, the bullet says so. Items marked "[prior knowledge, not re-verified]" come from the researcher's training data (cutoff mid-2026) and were not checked against a live page this session. The report writer should treat them as background, not as cited fact.

Verdict scale: **de facto** means most of the ecosystem builds on it or maps to it. **Emerging** means it is real and growing but not yet the default. **Contested** means there are rival options and no winner. **Fading** means it is being replaced.
Suggestion scale for the reader's suite (Lego assembler, AAC assurance catalog, AOAS spec that compiles to rules): **Adopt** means build on it directly. **Align** means map to it or keep compatible without depending on it. **Watch** means track it, no work yet.

---

## Q1. Which taxonomy do security vendors and clouds actually map controls to?

### Takeaway
The OWASP GenAI Security Project family is the de facto vocabulary that vendors map their products to. That means the LLM Top 10 (2026 edition, Sept 2026) and the Top 10 for Agentic Applications 2026 (Dec 2025). MITRE ATLAS is the de facto adversary-technique catalog: OWASP maps to it, and threat-detection products cite its technique IDs. CSA AICM is the control catalog for audit and assurance (ISO 42001 and STAR for AI). CoSAI is an emerging source of design guidance for agentic IAM and MCP. In practice, vendor products say "covers OWASP Top 10". Auditors and GRC teams map to AICM, ISO 42001 or NIST.

### Cited Findings

**OWASP Top 10 for Agentic Applications 2026 (OWASP GenAI Security Project, "ASI" risk IDs)**
- Released 9 Dec 2025 as a "globally peer-reviewed framework" for the most critical risks to autonomous and agentic AI systems — [OWASP GenAI](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/); [resource page](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026)
- Palo Alto Networks published guidance that positions Prisma AIRS AI Agent Security as an implementation of the Agentic Top 10. This is vendor marketing, but it is evidence that vendors map to the list — [Palo Alto Networks blog](https://paloaltonetworks.com/blog/cloud-security/owasp-agentic-ai-security/)
- Tenable's Keren Katz co-leads the list, and Zenity and Palo Alto publicly backed it. OWASP runs an "Agentic Adoption Challenge" with recognition and RSAC showcases for organizations that implement it. OWASP has mapped the Agentic Top 10 to its Non-Human Identities Top 10 — [OWASP GenAI announcement](https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/)

**OWASP Top 10 for LLM Applications, 2026 edition**
- The 2026 edition was released 1–2 Sept 2026 with updated rankings, drawing on "thousands of real-world AI security incidents". Excessive Agency rose to #3, according to Zenity's Michael Bargury. It maps to NIST, MITRE ATLAS, CWE and the Agentic Top 10. OWASP also publishes a GenAI Security Industry Framework Crosswalk — [OWASP GenAI announcement, Sept 2026](https://genai.owasp.org/announcement/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/)
- The community has more than 30,000 members (LinkedIn count) and the 2026 list had more than 10,000 downloads in its first 48 hours. New sponsors are F5 and WitnessAI (Gold) and Evoke Security and Mondoo (Silver) — [same](https://genai.owasp.org/announcement/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/)
- The same announcement says an **Agent Control Standard (ACS)** was donated to the OWASP GenAI Security Project, which "extends agentic guidance toward runtime enforcement". The page does not name who donated it — [same](https://genai.owasp.org/announcement/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/). See Q2 for the possible link to Microsoft's ACS.
- The full 2026 list is at the [OWASP LLM Top 10 2026 resource page](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/). This session did not extract the items.

**MITRE ATLAS**
- MITRE CTID's "Secure AI v2" (6 May 2026) added more than 45 new techniques and sub-techniques, and the work continues into "Secure AI 2026" — [MITRE CTID blog](https://ctid.mitre.org/blog/2026/05/06/secure-ai-v2-release)
- Secondary sources report agentic techniques added in early 2026, including "Publish Poisoned AI Agent Tool" (AML.T0104) and "Escape to Host" — [DEV Community](https://dev.to/brennhill/mitre-atlas-now-has-agentic-attack-techniques-3815)
- A third party reports that release v2026.09 (15 Sept 2026) has 16 tactics, 120 techniques, 88 sub-techniques, 40 mitigations and 73 case studies. It also reports that every technique has carried a platform tag since May 2026, with 139 of 208 entries tagged "Agentic AI" — [Speakeasy blog](https://www.speakeasy.com/blog/mitre-atlas-explained). Counts conflict with a LinkedIn post about v2026.07 (101 techniques). The official changelog was not verified.
- CSA published an "ATT&CK and ATLAS Agentic Gap Analysis" (27 Mar 2026) on techniques unique to agent control planes — [CSA Labs](https://labs.cloudsecurityalliance.org/research/csa-research-note-atlas-agentic-gap-analysis-20260327/)
- Thoughtworks Technology Radar lists MITRE ATLAS as a technique — [Thoughtworks Radar](https://www.thoughtworks.com/en-de/radar/techniques/mitre-atlas)

**CSA AI Controls Matrix (AICM)**
- AICM v1.1 was released 22 June 2026. It has 247 control objectives across 18 domains and comes with mappings to ISO 42001, NIST AI RMF and AI 600-1, the EU AI Act, BSI AIC4 and AIUC-1 — [CSA AICM](https://cloudsecurityalliance.org/AICM); [v1.1 blog](https://cloudsecurityalliance.org/blog/2026/07/14/ai-controls-matrix-v1-1-strengthening-the-foundation-for-trustworthy-ai)
- CSA's own gap analysis says 59% of ISO 42001 requirements show "No Gap" and 2% show "Full Gap". This is a self-assessment — [CSA v1.1 article](https://cloudsecurityalliance.org/articles/ai-controls-matrix-v1-1-strengthening-the-foundation-for-trustworthy-ai)
- The STAR for AI program works as follows. Level 1 is an AI-CAIQ self-assessment published to the STAR Registry. "STAR for AI 42001" is a provisional Level 2 for organizations already certified to ISO 42001. Auditor guidance was published in March 2026 — [CSA AICM/ISO 42001 mapping](https://cloudsecurityalliance.org/blog/2025/08/20/announcing-the-ai-controls-matrix-and-iso-iec-42001-mapping-and-the-roadmap-to-star-for-ai-42001); [CSA publications](https://cloudsecurityalliance.org/research/publications?term=star-for-ai)

**CoSAI (Coalition for Secure AI, an OASIS Open Project)**
- The MCP Security white paper (Jan 2026) covers about 40 threats across 12 categories, with mitigations — [OASIS press release, 27 Jan 2026](https://www.oasis-open.org/2026/01/27/coalition-for-secure-ai-releases-extensive-taxonomy-for-model-context-protocol-security). One secondary source mentions a v2.0 in Aug 2026, described as a "strict superset". That is unconfirmed.
- The Agentic IAM framework (around RSAC 2026, April–May) treats agents as first-class identities, with no long-lived credentials and access that is just-in-time, task-scoped and revocable. CoSAI also published "The Future of Agentic Security" — [CoSAI press via WBOC](https://www.wboc.com/online_features/press_releases/coalition-for-secure-ai-unveils-new-agentic-identity-and-security-research-following-high-profile-sessions/article_82172733-7cbb-54c7-9645-76cb1131fc9b.html); [CoSAI blog](https://www.coalitionforsecureai.org/after-rsac-2026-the-mcp-security-question-everyone-kept-asking/)

**Government and standards bodies**
- NIST launched an AI Agent Standards Initiative in Feb 2026. Its concept paper asks whether OAuth, OIDC and SPIFFE are sufficient for agents. This is a secondary source — [DEV Community](https://dev.to/iamdevbox/ietf-aims-how-ai-agents-authenticate-with-spiffe-and-oauth-20-2g0i). NIST ran an RFI on securing AI agent systems (NIST-2025-0035), and the OpenID Foundation answered it in Mar 2026 — [OIDF](https://openid.net/oidf-responds-to-nist-on-ai-agent-security/)
- NIST AI 100-2 (Adversarial ML taxonomy): the E2025 edition was published in March 2025 [prior knowledge, not re-verified]. No 2026 edition was found this session.

### Per-item verdict table (taxonomies)
| Item | Governs | Latest version / date | Verdict | Suggestion for the suite |
|---|---|---|---|---|
| OWASP Top 10 for LLM Apps | OWASP GenAI Security Project | 2026 edition, Sept 2026 | **De facto** (vendors, sponsors, crosswalks) | **Adopt**: every AAC rule carries an LLM-Top-10 ID |
| OWASP Top 10 for Agentic Apps (ASI) | OWASP GenAI Security Project | 2026 edition, 9 Dec 2025 | **De facto** for agent risk vocabulary | **Adopt**: primary risk key for AAC agent obligations |
| MITRE ATLAS | MITRE (CTID) | v2026.x releases, agentic tags since May 2026 | **De facto** for adversary techniques and red-team mapping | **Align**: add ATLAS technique IDs to AgentTwin attack scenarios |
| CSA AICM v1.1 | Cloud Security Alliance | v1.1, 22 Jun 2026 | **Emerging toward de facto** for controls and audit (ISO 42001 bridge) | **Align**: map AAC mechanisms to AICM control IDs for audit export |
| CoSAI frameworks (MCP security, Agentic IAM) | CoSAI / OASIS | MCP paper Jan 2026 (v2 reportedly Aug 2026); IAM around Apr 2026 | **Emerging**: design guidance, not a mapping target | **Watch / borrow** threat lists for MCP and identity rules |
| NIST AI 100-2 | NIST | E2025 (Mar 2025) [prior knowledge] | **De facto as reference** for adversarial-ML terms, but rarely the product mapping target | **Align** (glossary level only) |

### Inferences
- The layering most vendors use is: OWASP for "what risk", ATLAS for "what attack technique", AICM, ISO 42001 or NIST AI RMF for "what control or audit evidence". An assurance catalog like AAC should carry all three IDs per rule rather than pick one.
- OWASP has become the hub. The 2026 LLM list explicitly maps to NIST, ATLAS and CWE and to the Agentic list, and OWASP now also hosts a runtime-enforcement standard (ACS). That makes OWASP the most likely anchor for "rule traces to standard".

### Gaps
- No independent census of how many security products map to OWASP versus ATLAS. Adoption evidence is mostly vendor blogs and sponsorships.
- The exact 2026 LLM Top 10 item list and its ID changes were not extracted. ATLAS's official version and technique counts were not verified against atlas.mitre.org because third-party figures conflict.
- No confirmation of the CoSAI MCP paper v2.0, and no named cloud provider that maps products to CoSAI.

---

## Q2. Is there convergence on a policy language for agent tool calls, or is it contested (Cedar vs Rego vs ACS)?

### Takeaway
The language is **contested, but the architecture has converged**. Everyone uses the same pattern: a deterministic, fail-closed policy decision point at fixed intervention points (pre-tool-call, post-tool-call, input, output), separate from probabilistic guardrail classifiers. The language choice splits by camp. AWS has made Cedar the tool-call language on AgentCore Policy (GA Mar 2026), plus Dogwood, a temporal superset of Cedar (Aug 2026). OPA/Rego remains the CNCF-graduated default for platform teams. Microsoft's Agent Control Specification (ACS) is not a language but a **manifest and runtime that dispatches to Rego or Cedar**, and an "Agent Control Standard" was donated to OWASP (Sept 2026). The convergence point is therefore an engine-agnostic contract (a manifest plus intervention points), not a single language.

### Cited Findings

**Cedar and AWS AgentCore Policy**
- AgentCore Policy launched in preview Dec 2025 and became GA on 3 Mar 2026 in 13 regions. It gives "centralized, fine-grained controls for agent-tool interactions" — [AWS What's New, GA](https://aws.amazon.com/about-aws/whats-new/2026/03/policy-amazon-bedrock-agentcore-generally-available); [preview](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-bedrock-agentcore-policy-evaluations-preview)
- The policy engine intercepts all agent traffic through AgentCore Gateway and evaluates each tool request against Cedar policies. Policies can be authored in natural language, which is converted to Cedar — [AWS Security Blog](https://aws.amazon.com/blogs/security/why-policy-in-amazon-bedrock-agentcore-chose-cedar-for-securing-agentic-workflows/); [AWS docs](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-natural-language.html)
- AgentCore Policy integrates with Bedrock Guardrails (June 2026) — [Classmethod](https://dev.classmethod.jp/en/articles/20260617-amazon-bedrock-agentcore-policy-guardrails/)
- Cedar joined CNCF as a Sandbox project (accepted 8 Oct 2025). AWS aims for Incubation and then Graduation — [AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/cedar-joins-cncf-as-a-sandbox-project); [InfoQ](https://www.infoq.com/news/2026/01/cedar-joins-cncf-sandbox)
- Strands Agents ships a built-in Cedar authorization handler that denies a tool call when no permit matches — [Strands docs](https://strandsagents.com/docs/user-guide/concepts/agents/interventions/cedar-authorization/). AWS also has guidance on Cedar for least privilege in multi-agent chains — [AWS Security Blog](https://aws.amazon.com/blogs/security/enforce-least-privilege-authorization-in-multi-agent-ai-chains-using-cedar/)
- NVIDIA OpenShell research notes (9 Nov 2026) discuss Cedar for agent policy — [NVIDIA OpenShell-Research](https://nvidia.github.io/OpenShell-Research/dev-notes/posts/2026-11-09-cedar-policy-language/)
- **Dogwood** (Aug 2026, Apache 2.0) is AWS's open-source temporal extension of Cedar. Its policies can condition on the agent's prior actions. Every Cedar policy is a valid Dogwood policy. It is a separate language because temporal conditions break Cedar's automated-reasoning analysis. The reference interpreter is not for production, outside contributions are not yet accepted, and AgentCore Policy supports it — [InfoQ, Aug 2026](https://infoq.com/news/2026/08/aws-dogwood-agent-policy)

**OPA / Rego**
- OPA is CNCF-graduated. The common agent pattern is OPA as a sidecar called by the tool gateway before tool invocation. At least one open project's ADR chose OPA over Cedar because of OPA's graduated status and community — [OpenClaw ADR-001](https://szaher.github.io/openclaw-enterprise/reference/adr/001-opa-over-cedar); [tianpan.co](https://tianpan.co/blog/2026/04/25/policy-as-code-agent-permissions-opa-rego)
- Comparison claims are mostly from interested parties (Styra, Permit.io, Oso, AWS). Cedar is described as better suited to application-level authorization with a fixed schema and analyzability, and OPA to infrastructure and flexible policy. One cited weakness is that Cedar ships only an official Rust library, with no official deployable service — [Permit.io](https://permit.io/blog/opa-vs-cedar); [Oso](https://osohq.com/learn/opa-vs-cedar-vs-zanzibar)
- AWS publishes a "migrating from OPA to Amazon Verified Permissions" guide, a sign of active competition between the camps — [AWS Security Blog](https://aws.amazon.com/blogs/security/migrating-from-open-policy-agent-to-amazon-verified-permissions)
- Gartner published a comparison of Cedar, OPA, XACML and Zanzibar on 16 Jun 2026. Only the abstract was visible — [Gartner](https://www.gartner.com/en/documents/8005069)

**Microsoft Agent Governance Toolkit (AGT) and Agent Control Specification (ACS)**
- AGT was introduced 2 Apr 2026 as an open-source toolkit — [Microsoft Open Source Blog](https://opensource.microsoft.com/blog/2026/04/02/introducing-the-agent-governance-toolkit/). ACS was covered by TechCrunch on 2 Jun 2026. It checks before input, before tool calls, after tool results and before the final response — [TechCrunch](https://techcrunch.com/2026/06/02/microsoft-offers-devs-a-better-way-to-control-ai-agent-behavior/)
- ACS is a "stateless, deterministic, fail-closed policy decision runtime". The host passes a manifest and a snapshot, and gets back allow, deny or transform. It has a Rust core with Python, Node, .NET and Rust bindings, and eight intervention points: agent_startup, input, pre_model_call, post_model_call, pre_tool_call, post_tool_call, output, agent_shutdown. **Policy languages: `rego` (OPA dispatcher), `cedar` (built-in), `custom`, `test`.** It was formerly named "AgentShield". Its source is in `responsibleai/agent-control-spec`. The PyPI release 0.3.1b1 is marked stale — [ACS docs](https://microsoft.github.io/agent-governance-toolkit/packages/agent-control-specification/)
- Status is public or private preview, and APIs and manifest may change before GA — [ACS docs](https://microsoft.github.io/agent-governance-toolkit/packages/agent-control-specification/); [Microsoft Command Line](https://commandline.microsoft.com/agent-control-specification-runtime-governance/)
- Naming: Microsoft says "Agent Control Specification" and a community site says "Agent Control Standard". Separately, OWASP announced in Sept 2026 that an "Agent Control Standard (ACS)" was donated to the OWASP GenAI project — [OWASP](https://genai.owasp.org/announcement/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/). One secondary source claims Apache 2.0 and community governance — [Enterprise DNA](https://enterprisedna.co/resources/news/microsoft-agent-control-specification-open-source-ai-governance-2026/). **This session could not confirm that the OWASP-donated ACS is the Microsoft ACS**, although the names and timing strongly suggest it.

**Guardrail classifiers and APIs (probabilistic layer, complementary to policy)**
- Azure AI Content Safety Prompt Shields detects direct jailbreaks and indirect (document) attacks. Bedrock Guardrails offers content filters, denied topics and PII masking. Meta Llama Guard 4 (12B, multimodal, Llama 4 Community License with an EU clause flagged for legal review) and Prompt Guard 2 (86M injection detector) are self-hosted. NeMo Guardrails is an orchestration layer (Colang) that calls detectors such as Llama Guard and Presidio, and it sends telemetry by default. These are all secondary comparison blogs — [andrew.ooo](https://andrew.ooo/answers/best-llm-guardrails-tools-2026/); [wz-it](https://wz-it.com/en/knowledge/ki/ai-guardrails/); [bigdataboutique](https://bigdataboutique.com/blog/ai-guardrails-implementing-safety-production-llm-apps)
- Practitioner consensus is to layer an orchestrator (NeMo) over a classifier (Llama Guard), with the cloud's managed service if you are already on that cloud — [same sources]
- Presidio (Microsoft OSS PII detection and anonymization) is widely embedded as the PII detector in guardrail stacks [prior knowledge, not re-verified; NeMo integration cited above]

### Per-item verdict table (policy and guardrails)
| Item | Governs | Version / date | Verdict | Suggestion for the suite |
|---|---|---|---|---|
| Cedar | AWS → CNCF Sandbox (Oct 2025) | AgentCore Policy GA 3 Mar 2026 | **Emerging, leading on AWS** for tool-call authorization | **Adopt as one backend**: AOAS compiles to Cedar for AWS bindings |
| Dogwood | AWS (Apache 2.0, closed to contributions) | Aug 2026 | **Emerging / experimental** | **Watch**: its temporal ("has the agent done X before") rules match AOAS sequence rules |
| OPA / Rego | CNCF (graduated) | n/a | **De facto for platform policy**, contested for agent tool calls | **Adopt as one backend**: AOAS compiles to Rego too |
| Microsoft ACS + AGT | Microsoft (responsibleai) and possibly OWASP (donated "Agent Control Standard") | Preview; AGT Apr 2026, ACS Jun 2026 | **Emerging**; the best candidate for an engine-neutral contract | **Align**: model AOAS intervention points on ACS's eight hooks; watch the OWASP governance outcome |
| NeMo Guardrails / Colang | NVIDIA OSS | n/a | **Emerging, niche** (orchestrator); Colang is not spreading as a standard | **Watch**: use as an adapter, don't make Colang a target |
| Azure Prompt Shields / Bedrock Guardrails / GCP Model Armor | Cloud vendors | managed services | **De facto per cloud**, not portable | **Align**: wrap each behind a guardrail port |
| Llama Guard 4 / Prompt Guard 2 | Meta (community license) | Llama 4 era | **De facto open classifier**, licensing caveat | **Adopt** behind the port if licence review passes |
| Presidio | Microsoft OSS | n/a | **De facto** OSS PII detector [prior knowledge] | **Adopt** as the PII adapter |

### Inferences
- There is no single winning language. Cedar wins where AWS is the platform. Rego wins where a platform team already runs OPA. ACS shows the likely end state: a neutral manifest and intervention-point contract with pluggable language backends. For an "every vendor behind a port" suite, AOAS should compile to an intermediate rule IR and emit Cedar and Rego, with the hook vocabulary aligned to ACS.
- Deterministic policy (Cedar, Rego, ACS) and probabilistic classifiers (Prompt Shields, Llama Guard) are now treated as separate layers. AgentCore Policy plus Bedrock Guardrails, and ACS's "transform" verdict, both combine them at the enforcement point.

### Gaps
- No adoption numbers for Cedar versus Rego in agent products. The comparison sources are biased (vendor blogs).
- The OWASP ACS and Microsoft ACS relationship is unconfirmed. Whether ACS has a version number or a GA date is unknown.
- Gartner's Cedar/OPA comparison conclusions are behind a paywall.
- No primary-source check this session on Prompt Shields, Bedrock Guardrails or Llama Guard feature or version changes in late 2026.

---

## Q3. What is the de facto way agents authenticate to tools in late 2026?

### Takeaway
The de facto pattern is **OAuth 2.1 as profiled by the MCP authorization spec**. The MCP server is an OAuth resource server that publishes Protected Resource Metadata (RFC 9728). Clients discover the authorization server, use PKCE, and send resource indicators (RFC 8707). Client registration has moved to **Client ID Metadata Documents (CIMD)**: they became the preferred method in 2025-11-25, and Dynamic Client Registration was **deprecated in 2026-07-28**. For enterprises, the stable **Enterprise-Managed Authorization extension** (ID-JAG / Okta "Cross App Access") lets the corporate IdP issue the grant, adopted by Anthropic, Microsoft and Okta. Agent identity itself (who the agent is, separate from the user) is still being settled. Vendor products are GA (Entra Agent ID, Okta for AI Agents, AgentCore Identity). SPIFFE is the favoured workload identity underneath. IETF work (WIMSE AIMS, draft-klrc-aiagent-auth) composes OAuth, WIMSE and SPIFFE rather than inventing new protocols.

### Cited Findings

**MCP authorization spec**
- In 2025-11-25, authorization servers and clients SHOULD support OAuth Client ID Metadata Documents (SEP-991), which became the preferred default for registration — [MCP spec 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization); [Auth0](https://auth0.com/blog/mcp-november-2025-specification-update/); [WorkOS](https://workos.com/blog/mcp-2025-11-25-spec-update)
- In 2026-07-28, the client priority order is pre-registration, then CIMD (if `client_id_metadata_document_supported`), then DCR as a fallback, then asking the user. **DCR is deprecated as of 2026-07-28 (PR #2858) and stays for at least 12 months.** CIMD client_ids are portable across authorization servers. Clients MUST bind credentials to the issuing authorization server's `issuer` and re-register when protected resource metadata points to a new authorization server — [MCP spec 2026-07-28, client registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration.md)
- CIMD is based on the IETF OAuth WG draft `draft-ietf-oauth-client-id-metadata-document`, presented at IETF 124 and 125 — [IETF datatracker slides](https://datatracker.ietf.org/meeting/125/materials/slides-125-oauth-client-id-metadata-document-00)
- GitLab has an issue to implement CIMD for MCP — [GitLab #585069](https://gitlab.com/gitlab-org/gitlab/-/issues/585069)
- The baseline MCP auth profile (OAuth 2.1 with PKCE, RFC 9728 protected resource metadata, RFC 8707 resource indicators, audience-bound tokens, no token passthrough) dates from the 2025-06-18 revision onward [prior knowledge, not re-verified this session; the spec index is at the links above]

**Enterprise-Managed Authorization (ID-JAG / Cross App Access)**
- The MCP blog says the Enterprise-Managed Authorization extension is stable, with Anthropic, Microsoft and Okta among adopters — [MCP blog](https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/)
- The client gets an Identity Assertion JWT Authorization Grant (ID-JAG, an IETF draft) from the enterprise IdP and exchanges it at the MCP server's authorization server for an access token scoped to the MCP server — [WorkOS](https://workos.com/blog/mcp-enterprise-managed-authorization-id-jag); [Okta newsroom](https://www.okta.com/newsroom/articles/cross-app-access-extends-mcp-to-bring-enterprise-grade-security-to-ai-agents/)
- Implementations: Auth0 documents XAA — [Auth0 docs](https://auth0.com/docs/ai-agents-mcp/cross-app-access). The Atlassian Rovo MCP server supports it — [Atlassian](https://www.atlassian.com/blog/development/enterprise-managed-authorization-rovo-mcp-xaa-id-jag). The Claude Enterprise plus Okta XAA beta is limited to approved participants — [Okta support](https://support.okta.com/help/s/article/claude-enterprise-managed-auth-with-okta-cross-app-access-xaa-beta-participation-guide). One source says Okta is so far the only IdP that has shipped it — [The New Stack](https://thenewstack.io/mcp-gets-its-missing-enterprise-authorization-layer/)

**Vendor agent-identity products**
- Microsoft Entra Agent ID is GA per Microsoft's "What's new" and is available in Microsoft Agent 365 and M365 E7 plans. It uses specialized OAuth flows for agents — [Microsoft Learn](https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id); [RSAC 2026 Entra blog](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/microsoft-entra-innovations-announced-at-rsac-2026/4502146). The exact GA date was not found.
- Okta for AI Agents became GA on 29 Apr 2026. It works alongside non-Okta IdPs and integrates with Bedrock AgentCore — [Okta GA blog](https://www.okta.com/es-es/blog/ai/okta-for-ai-agents-general-availability/); [Okta any-IdP](https://www.okta.com/en-se/newsroom/articles/okta-expands-ai-agent-security-to-any-idp/)
- AWS AgentCore Identity (inbound and outbound OAuth, token vault) [prior knowledge, not re-verified; not separately searched]

**IETF agent identity drafts**
- `draft-klrc-aiagent-auth` ("AI Agent Authentication and Authorization") is an individual draft, -00 in Mar 2026 to -03 in Jul 2026, with Aaron Parecki (Okta) among its authors. It expires 7 Jan 2027. It "leverages existing standards such as WIMSE and the OAuth 2.0 family" and says an agent MUST have exactly one WIMSE identifier, which MAY be a SPIFFE ID — [IETF datatracker -03](https://datatracker.ietf.org/doc/html/draft-klrc-aiagent-auth-03)
- `draft-ietf-wimse-aims-00` ("AI Identity Management System", Sept 2026) is a **WIMSE working-group document**. It applies existing, widely deployed standards to agent authentication and authorization rather than new protocols — [IETF datatracker](https://datatracker.ietf.org/doc/html/draft-ietf-wimse-aims-00)

**SPIFFE / SPIRE**
- Vendors are positioning SPIFFE SVIDs as agent workload identity, paired with OAuth for delegation: Palo Alto Networks (Idira), HashiCorp, Red Hat (Kagenti with SPIFFE plus token exchange, June 2026) and TrueFoundry — [Palo Alto](https://www.paloaltonetworks.com/blog/identity-security/ai-agent-security-spiffe-machine-identity/); [HashiCorp](https://hashicorp.com/blog/spiffe-securing-the-identity-of-agentic-ai-and-non-human-actors); [Red Hat Next](https://next.redhat.com/2026/06/10/wiring-zero-trust-identity-for-ai-agents-spiffe-token-exchange-and-kagenti/)
- Caveats: SPIFFE gives identity, not permissions — [InformationWeek](https://www.informationweek.com/responsible-ai/spiffe-can-identify-your-ai-agents-but-can-it-control-them-). Operating SPIRE is hard — [CSA](https://cloudsecurityalliance.org/articles/everyone-wants-spiffe-almost-no-one-can-afford-to-build-it-right)

**OpenID Foundation**
- AIIM Community Group, chaired by Atul Tulshibagwale (CrowdStrike) and Jeff Lombardo (AWS). Its whitepaper "Identity Management for Agentic AI" was published Oct 2025. Protocol work is deferred to working groups. In 2026 it responded to the NIST RFI (Mar 2026) and presented to ITU-T (Jun 2026) — [OIDF AIIM CG](https://openid.net/cg/artificial-intelligence-identity-management-community-group/); [OIDF whitepaper](https://openid.net/new-whitepaper-tackles-ai-agent-identity-challenges/); [NIST response](https://openid.net/oidf-responds-to-nist-on-ai-agent-security/)
- New AuthZEN WG drafts (15 Jun 2026) are framed around "authorization for the agent era". AuthZEN is a standard PDP/PEP API, relevant as a neutral interface to Cedar, OPA and other engines — [OIDF AuthZEN](https://openid.net/openid-foundation-advances-authorization-for-the-agent-era-with-new-authzen-working-group-drafts/)
- A W3C Agent Identity Registry Protocol Community Group also exists — [W3C](https://www.w3.org/groups/cg/agent-identity/)

**Token exchange / on-behalf-of**
- RFC 8693 (OAuth 2.0 Token Exchange, 2020) is the standard primitive for delegation and downscoping. Red Hat's Kagenti uses it with SPIFFE — [Red Hat Next](https://next.redhat.com/2026/06/10/wiring-zero-trust-identity-for-ai-agents-spiffe-token-exchange-and-kagenti/). Entra's on-behalf-of flow is the Microsoft equivalent [prior knowledge].

### Per-item verdict table (identity and auth)
| Item | Governs | Version / date | Verdict | Suggestion for the suite |
|---|---|---|---|---|
| OAuth 2.1 + MCP authorization (PRM RFC 9728, PKCE, RFC 8707) | MCP project (Linux Foundation [prior knowledge]) / IETF | spec 2026-07-28 | **De facto** | **Adopt**: the only tool-auth path in the harness |
| CIMD (client ID metadata documents) | IETF OAuth WG draft + MCP | preferred since 2025-11-25 | **De facto for new MCP clients** | **Adopt**: publish a CIMD URL per agent client |
| Dynamic Client Registration (RFC 7591) | IETF | deprecated in MCP 2026-07-28 | **Fading** | **Drop** for new work; keep only as a fallback adapter |
| Enterprise-Managed Authorization (ID-JAG / XAA) | MCP extension + IETF OAuth draft | stable 2026 | **Emerging, fast** (Anthropic, Microsoft, Okta, Atlassian, Auth0) | **Align**: support it as the enterprise SSO mode |
| RFC 8693 token exchange / OBO | IETF | RFC 2020 | **De facto primitive** for delegation | **Adopt** for agent-to-agent downscoping |
| SPIFFE/SPIRE | CNCF (graduated [prior knowledge]) | n/a | **Emerging as the agent workload-identity layer** | **Align**: make agent identity a port with a SPIFFE adapter |
| IETF WIMSE AIMS / draft-klrc-aiagent-auth | IETF WIMSE WG / individual | -00 Sept 2026 / -03 Jul 2026 | **Emerging** (drafts) | **Watch**: matches "compose OAuth + SPIFFE" |
| Entra Agent ID / Okta for AI Agents / AgentCore Identity | Vendors | GA 2026 | **De facto per platform**, not portable | **Align** via adapters behind the identity port |
| OIDF AIIM CG / AuthZEN | OpenID Foundation | whitepaper Oct 2025; AuthZEN drafts Jun 2026 | **Emerging** | **Watch** AuthZEN as a neutral PDP API for AOAS-compiled rules |

### Inferences
- In late 2026 "how an agent authenticates to a tool" has a clear default: MCP-profiled OAuth 2.1 with CIMD, plus ID-JAG in enterprises. "What the agent is" (non-human identity, attestation, lineage) is not yet standardized beyond vendor products and IETF drafts.
- AuthZEN plus ACS-style intervention points plus Cedar or Rego backends would give AOAS a fully standards-traced enforcement path. This is the researcher's synthesis, not a stated industry position.

### Gaps
- The exact Entra Agent ID GA date and AgentCore Identity's 2026 changes were not verified.
- Whether ID-JAG has become an OAuth WG document or RFC was not checked. The status of the CIMD draft (RFC or not) by Dec 2026 is unknown.
- No adoption data on how many MCP servers in the wild implement PRM and CIMD versus static API keys. API keys likely remain common for local stdio servers. That is unverified.

---

## Q4 (added). Supply chain: AI-BOM, model signing, MCP server scanning

### Takeaway
Model signing has a de facto open answer: OpenSSF Model Signing (OMS) on Sigstore, used by NVIDIA NGC and Kaggle. AI-BOM is **contested between two maturing formats**: CycloneDX ML-BOM 1.7 leads in tooling adoption, and the SPDX 3.0.1 AI profile has richer metadata and ISO standing. Neither covers agent-specific elements (tools, MCP servers, policies). MCP server scanning has two leading open tools, Snyk Agent Scan (formerly Invariant mcp-scan) and Cisco MCP Scanner, with no standard behind either.

### Cited Findings
- OpenSSF model-signing v1.0 (Apr 2025) is a library and CLI from the OpenSSF AI/ML WG, co-developed with NVIDIA and HiddenLayer and announced by Google. It supports Sigstore, key and PKI signing. It is formalized as the OMS spec, with signatures in Sigstore Bundle format — [Sigstore blog](https://blog.sigstore.dev/model-transparency-v1.0); [Google](https://blog.google/security/taming-wild-west-of-ml-practical-mode/)
- NVIDIA has signed all NGC-published models with OMS since March 2025, and OMS is integrated into Kaggle (OpenSSF case study, per search summary). NVIDIA source — [NVIDIA dev blog](https://developer.nvidia.com/blog/?p=103777); [HiddenLayer](https://hiddenlayer.com/insight/openssf-model-signing-for-safer-ai-supply-chains)
- NIST's May 2026 BOM ecosystem talk says the SPDX 3.0.1 AI profile has the deepest AI metadata, while CycloneDX leads adoption in security and DevOps tooling. It also mentions G7 "Minimum Elements for AI SBOM" guidance (May 2026), which was not verified separately — [NIST CSRC slides, 19 May 2026](https://csrc.nist.gov/csrc/media/Presentations/2026/the-evolving-bom-ecosystem/20260519-Crossley-BOM-Ecosystem.pdf)
- Mend exports AI-BOMs in CycloneDX 1.7 or SPDX 3.0.1 — [Mend docs](https://docs.mend.io/platform/latest/the-ai-bill-of-materials-report). The OSS `ai-bom` scanner emits CycloneDX 1.6, and its SPDX output is not validated — [PyPI ai-bom](https://pypi.org/project/ai-bom/). Snyk Evo supports CycloneDX — [Snyk](https://snyk.io/pt-BR/blog/evo-adds-cyclonedx/)
- Agentic AIBOM fields (runtime state, decision provenance) exist only as a 2026 research proposal — [arXiv 2603.10057](https://arxiv.org/abs/2603.10057)
- The Invariant mcp-scan project now redirects to **Snyk Agent Scan**. It scans MCP configs, tools, prompts, resources and skills, needs a Snyk token, and sends component info to Snyk's API — [GitHub snyk/agent-scan](https://github.com/snyk/agent-scan). **Cisco MCP Scanner** (OSS, PyPI v4.x) uses YARA and key-free checks plus optional LLM and VirusTotal analysis — [GitHub cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner); [Cisco blog](https://blogs.cisco.com/ai/securing-the-ai-agent-supply-chain-with-ciscos-open-source-mcp-scanner)
- CSA published a RiskRubric MCP Scanner spec (Mar 2026) — [CSA Labs](https://labs.cloudsecurityalliance.org/agentic/csa-research-note-riskrubric-mcp-scanner-spec-20260327/)

### Per-item verdict table (supply chain)
| Item | Governs | Version / date | Verdict | Suggestion for the suite |
|---|---|---|---|---|
| OpenSSF Model Signing (OMS) / Sigstore | OpenSSF (Linux Foundation) | v1.0 Apr 2025 | **De facto** open model signing | **Adopt**: verify signatures in the model-loading port |
| CycloneDX ML-BOM | OWASP / Ecma (TC54 [prior knowledge]) | 1.7 | **Emerging toward de facto** (tooling lead) | **Adopt** as the emitted AI-BOM format |
| SPDX 3.0.1 AI profile | Linux Foundation; SPDX is ISO/IEC 5962 | 3.0.1 | **Emerging** (regulatory weight) | **Align**: offer an export |
| Snyk Agent Scan / Cisco MCP Scanner | Vendors (OSS) | 2026 | **Emerging tools**, no standard | **Adopt** Cisco (no key, local) as an MCP admission check; **watch** Snyk because of data egress |

### Inferences
- The agent-specific BOM (listing tools, MCP servers, policies, prompts) is an open gap. A suite that emits CycloneDX with custom properties for those items would be ahead of the standards rather than off them.

### Gaps
- Official CycloneDX 1.7 and SPDX 3.x release notes were not checked. The Kaggle OMS rollout depth is unclear across sources.
- No standards body has yet defined an MCP server security baseline. CoSAI's MCP threat taxonomy is the closest reference.
