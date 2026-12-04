# AI governance standards and agent payment/commerce protocols: what is de facto as of December 2026

State as of 5 December 2026. Items marked "(prior knowledge, not re-verified)" come from the researcher's background knowledge (cutoff mid-2026) and were not confirmed by a source this session. Treat them as unverified.

## Key Question 1: Which AI governance standard do enterprises actually certify to or get audited against?

### Takeaway
ISO/IEC 42001 is the only AI governance standard that enterprises are actually being certified against at scale. As of late November 2026 there were 600+ publicly announced certificates, 2026 issuance was more than double 2025's, and major AI and cloud vendors hold it. Its audit backbone (ISO/IEC 42006) is published, and the EU's first harmonised AI Act standard (EN 18286, quality management) is explicitly built to layer on top of it. NIST AI RMF is the dominant US reference framework, but no one certifies against it. The EU AI Act's high-risk obligations were pushed to December 2027 and August 2028 by the AI Omnibus, which entered into force on 27 July 2026. GPAI obligations have been enforceable since 2 August 2026, via the GPAI Code of Practice.

### Cited Findings

**ISO/IEC 42001 (AI management system): certification uptake**
- Public tracker count: "600+ certified companies with public announcements" as of 27 Nov 2026. 304 new certificates so far in 2026, against 144 in all of 2025. The tracker counts only issued, publicly announced certificates and excludes "aligned" or "in progress" claims, so the true number is higher — [xtrace ISO 42001 tracker](https://xtrace.ai/iso-42001)
- The same tracker site gives conflicting figures on different pages: one says 328 companies, another 639. October 2026 was its busiest month on record, with 45 new certificates — [xtrace insight report](https://xtrace.ai/blog/iso-42001-insight-report-2026). There is no official ISO global count. One industry estimate put the total at about 350 by mid-2026 — [NovelVista](https://www.novelvista.com/blogs/quality-management/ai-governance-forecast-iso-42001-ai-talent)
- Certified vendors named by the tracker: AWS (Nov 2024), Anthropic (Jan 2025), Microsoft (Mar 2025), Salesforce (Oct 2025), Atlassian (Oct 2026), plus Google Cloud, Workday and CrowdStrike without dates. The tracker does not list IBM, ServiceNow, Databricks, Snowflake or OpenAI. That means they have no public announcement captured, not necessarily no certificate — [xtrace](https://xtrace.ai/iso-42001)
- Oracle publishes a responsible-AI / ISO 42001 page — [Oracle](https://www.oracle.com/se/corporate/responsible-ai-iso-42001/)
- Certification bodies are scaling up. BSI awarded its 50th ISO/IEC 42001 certificate in November 2026, having issued 11 in 2025 — [BSI press release, Nov 2026](https://www.bsigroup.com/en-GB/insights-and-media/media-centre/press-releases/2026/november/bsi-awards-its-50th-iso-iec-42001-certificate/). BSI gained ANAB accreditation to certify 42001 in March 2026 — [BSI, Mar 2026](https://www.bsigroup.com/en-PH/insights-and-media/media-centre/press-releases/2026/march/bsi-secures-anab-accreditation-to-certify-isoiec-42001/). Bureau Veritas also offers accredited 42001 certification — [Bureau Veritas](https://certification.bureauveritas.com/newsroom/iso-42001-accredited-certification-artificial-intelligence)

**ISO/IEC 42006 (requirements for bodies that audit and certify 42001)**
- Published July 2025, first edition. It supplements ISO/IEC 17021-1 with AI-specific audit requirements. Accreditation bodies use it as their criteria, and ANAB runs a 42001 accreditation programme — [ISO](https://www.iso.org/standard/42006); [ANSI blog](https://blog.ansi.org/anab/iso-iec-42006-2025-aims-audit-certification/)

**ISO/IEC 42005 (AI system impact assessment) and ISO/IEC 23894 (AI risk management guidance)**
- No source was confirmed this session (see Gaps). From prior knowledge, not re-verified: 42005 was published in 2025 as guidance, and 23894 was published in 2023 as guidance. Neither is a certifiable requirements standard. Both are referenced from 42001's risk and impact assessment clauses.

**EU AI Act: timeline as of December 2026**
- The Commission proposed the "Digital Omnibus on AI" on 19 Nov 2025 — [Euronews](https://www.euronews.com/2025/11/19/european-commission-delays-full-implementation-of-ai-act-to-2027). The provisional agreement came on 7 May 2026 — [CMS](https://cms.law/en/gbr/publication/The-EU-s-Digital-Omnibus-on-AI-What-the-Provisional-Agreement-Really-Changes)
- The Council gave final approval on 29 Jun 2026 — [DLA Piper](https://www.dlapiper.com/en/insights/publications/law-in-tech/2026/digital-omnibus-on-ai). It was signed on 8 Jul 2026 and entered into force on 27 Jul 2026 — [White & Case](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act). It was published in the Official Journal on 24 Jul 2026 as Regulation (EU) 2026/1744 — [Cuatrecasas](https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published)
- New dates: stand-alone high-risk (Annex III) obligations apply from 2 Dec 2027. High-risk systems embedded in regulated products apply from 2 Aug 2028. The Omnibus also adds new prohibitions, including sexual deepfakes and CSAM — [Cuatrecasas](https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published)
- Providers must still register in the EU high-risk database even if they consider their system exempt from high-risk classification — [Pinsent Masons](https://www.pinsentmasons.com/out-law/news/rules-high-risk-ai-delayed-under-eu-omnibus-deal)
- The broader Digital Omnibus (GDPR, NIS2, Data Act) is a separate file. It was still in the legislative process as of July 2026 — [Addleshaw Goddard](https://www.addleshawgoddard.com/link/af39a9d031ef435783624cfc029d00b4.aspx)

**EU harmonised standards (CEN-CENELEC JTC 21)**
- prEN 18286 (quality management for AI Act purposes) went to public enquiry on 30 Oct 2025, the first AI harmonised standard to do so — [EC AI Act standardisation](https://digital-strategy.ec.europa.eu/en/policies/ai-act-standardisation)
- EN 18286:2026 was cited by Commission Implementing Decision (EU) 2026/2274. EUR-Lex gives 12 Oct 2026 and a law-firm summary says it was published 14 Oct 2026, so the exact date needs checking. It gives presumption of conformity for Art. 11(1) (technical documentation) and Art. 17(1) (QMS) — [EUR-Lex](https://eur-lex.europa.eu/eli/dec_impl/2026/2274/oj); [Orrick, Oct 2026](https://www.orrick.com/en/Insights/2026/10/First-Harmonised-Technical-Standard-Published-Under-the-EU-AI-Act)
- The Commission says EN 18286 is "designed to be layered on top of the existing international standards – such as ISO/IEC 42001, ISO 9001 or a sectoral QMS." Using harmonised standards is voluntary, and their paid-access model is legally contested — [Orrick](https://www.orrick.com/en/Insights/2026/10/First-Harmonised-Technical-Standard-Published-Under-the-EU-AI-Act); [EC FAQ](https://digital-strategy.ec.europa.eu/en/faqs/understanding-standardisation-ai-act)
- The other JTC 21 deliverables (risk management, data governance, logging, accuracy, robustness, cybersecurity, conformity assessment) were not confirmed as cited by December 2026.

**EU GPAI Code of Practice**
- AI Office enforcement began on 2 Aug 2026 for models placed on the market after August 2025. Models already on the market before then have until 2 Aug 2027 — [CSA research note, 3 Aug 2026](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/08/CSA_research_note_eu_ai_act_gpai_enforcement_20260803-csa-styled.pdf); [ITPro](https://www.itpro.com/uk/business/policy-and-legislation/the-second-enforcement-deadline-for-the-eu-ai-act-is-approaching-heres-what-businesses-need-to-know-about-the-general-purpose-ai-code-of-practice)
- Signatories: Meta declined to sign, and xAI signed only the Safety & Security chapter. Amazon, Anthropic, Google, IBM, Microsoft, OpenAI, Mistral and Aleph Alpha are reported as full signatories. These come from secondary trackers, and the official list is on the EC portal — [EC GPAI code page](https://digital-strategy.ec.europa.eu/en/policies/gpai-code-practice); [Euronews, Aug 2025 (older): ~26 signatories](https://www.euronews.com/2025/08/01/some-26-tech-companies-sign-up-to-eu-commissions-ai-code)
- The Commission set up a Signatory Taskforce for the code — [EC](https://digital-strategy.ec.europa.eu/en/pages/signatory-taskforce-gpai-code-practice). A separate Code of Practice on transparency of AI-generated content got "strong backing" — [EC news](https://digital-strategy.ec.europa.eu/en/news/strong-backing-code-practice-transparency-ai-generated-content)

**NIST (US)**
- CAISI (Center for AI Standards and Innovation) launched the AI Agent Standards Initiative on 17 Feb 2026. It rests on three pillars: industry-led standards, community-led open-source protocols, and research on agent authentication and identity — [NIST](https://www.nist.gov/caisi/ai-agent-standards-initiative); [NIST news](https://nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure)
- Inputs so far: a CAISI RFI on AI agent security (Jan 2026, due 9 Mar), an ITL concept paper on AI Agent Identity and Authorization (comments due 2 Apr), and sector listening sessions from April — [ANSI](https://www.ansi.org/standards-news/all-news/1-15-26-mitigating-risks-of-ai-agent-systems-nist-center-for-ai-standards-and-innovation-issues-rfi); [NIST](https://www.nist.gov/artificial-intelligence/ai-agent-standards-initiative)
- As of early March 2026, the NIST overlays for AI agents (control overlays on SP 800-53) had not been published as drafts — [CSA research note, Mar 2026](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/03/CSA_research_note_nist_caisi_ai_agent_standards_compliance_20260311.pdf). Their status by December 2026 is unconfirmed.
- AI RMF 1.0 (Jan 2023) and the Generative AI Profile NIST AI 600-1 (Jul 2024) remain the base documents (prior knowledge, not re-verified). There is no certification scheme for either.

**Singapore**
- IMDA launched the Model AI Governance Framework for Agentic AI on 22 Jan 2026 at Davos, billed as a global first. It covers four dimensions: bound risks upfront, make humans meaningfully accountable, technical controls, and end-user responsibility — [MDDI](https://www.mddi.gov.sg/newsroom/singapore-launches-new-model-ai-governance-framework-for-agentic-ai--/); [Baker McKenzie](https://www.bakermckenzie.com/en/insight/publications/2026/01/singapore-governance-framework-for-agentic-ai-launched)
- v1.5 was published on 20 May 2026 and incorporates feedback from 60+ companies. It is a non-binding "living document," and IMDA is developing guidelines for testing agentic AI — [IMDA PDF](https://www.imda.gov.sg/assets/d1e45a56-d898-4b9f-972e-8ae94be1a5a5.pdf); [CMS](https://cms.law/en/sgp/legal-updates/singapore-issues-global-first-agentic-ai-model-governance-framework-at-davos)

**India**
- MeitY released the India AI Governance Guidelines on 5 Nov 2025 under the IndiaAI Mission. The drafting committee was chaired by Prof. B. Ravindran (IIT Madras). The approach is principle-based ("Do No Harm") and relies on existing law rather than a new AI statute — [PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2186639); [AZB & Partners](https://www.azbpartners.com/?p=87781). No post-launch implementation update was found (older item, November 2025).

**UK**
- No source was found this session for a UK-specific agentic AI governance framework (see Gaps).

### Inferences

The single quantitative signal is ISO/IEC 42001. Certification volume (600+ public certificates, 2026 more than double 2025), dedicated accreditation (42006, ANAB, UKAS) and the EU's explicit layering of EN 18286 on top of it make it **de facto**. 42001 does not itself give AI Act conformity. EN 18286 does, for Arts. 11 and 17, so the path for EU providers is likely "42001 + EN 18286 delta."

Per-item maturity verdict and suggestion for the AAC (assurance catalog):

| Item | Governed by | Version / date | Verdict | AAC suggestion |
|---|---|---|---|---|
| ISO/IEC 42001 | ISO/IEC JTC 1/SC 42 | 2023; 600+ public certs as of Nov 2026 | De facto | **Adopt**: make 42001 clauses a first-class obligation source, with rule-to-clause trace IDs. |
| ISO/IEC 42006 | ISO/IEC JTC 1/SC 42 | Jul 2025 | De facto (for auditors) | **Align**: shape AAC evidence exports to what 42006 auditors ask for. |
| ISO/IEC 42005 | ISO/IEC JTC 1/SC 42 | 2025 (unverified) | Emerging | **Align**: map the impact-assessment template to it. |
| ISO/IEC 23894 | ISO/IEC JTC 1/SC 42 | 2023 (unverified) | Established guidance, not certified | **Align**: use as the risk-process vocabulary. |
| NIST AI RMF + AI 600-1 | NIST | 2023 / 2024 | De facto in US as a reference, not certifiable | **Align**: cross-map AAC rules to Govern/Map/Measure/Manage. |
| NIST CAISI agent initiative and overlays | NIST CAISI | Launched Feb 2026; overlays unconfirmed | Emerging | **Watch**: agent identity/authorization guidance is directly relevant. |
| EU AI Act (as amended by Reg. 2026/1744) | EU | High-risk: 2 Dec 2027 / 2 Aug 2028 | Binding law | **Adopt** as an obligation source, and track dates in the catalog. |
| EN 18286:2026 (JTC 21 QMS) | CEN-CENELEC JTC 21 | Cited Oct 2026 | Emerging; first and only harmonised standard so far | **Align**: add as a layer over 42001 for EU high-risk. |
| GPAI Code of Practice | EU AI Office | Enforced from 2 Aug 2026 | De facto for frontier labs, but contested (Meta out, xAI partial) | **Watch**: relevant only to model providers, not to the assembler. |
| Singapore MGF for Agentic AI | IMDA | v1.0 Jan 2026; v1.5 May 2026 | Emerging; the leading agent-specific governance text | **Align**: its four dimensions map well onto agent rules. |
| India AI Governance Guidelines | MeitY | Nov 2025 | Emerging, non-binding | **Watch**. |

Model and system cards: no source was found this session for a formal standard. The convention, from prior knowledge, is vendor-specific model cards and system cards. EU GPAI Code transparency documentation is the closest thing to a mandated format (verdict: contested convention, **watch**).

### Gaps
- There is no authoritative global 42001 certificate count. ISO does not publish one, and the ISO Survey with 42001 data was not found.
- The publication status of ISO/IEC 42005 and the 23894 details were not confirmed by a source this session.
- Whether IBM, ServiceNow, Databricks, Snowflake or OpenAI hold 42001 is not shown by the tracker. They may simply not have announced.
- The NIST agent overlays and any SP 800-53 "COSAIS" overlays may have been published after March 2026. Not confirmed.
- No sources were found for UK agentic governance (e.g. DSIT or AI Security Institute agent guidance), for the full JTC 21 delivery schedule beyond EN 18286, or for regulators citing 42001 by name in rules. EU EN 18286's reference to 42001 is the strongest found.
- No GPAI enforcement actions after August 2026 were found.

## Key Question 2: Which agent payment/commerce protocol has real merchant and network adoption versus announcements?

### Takeaway
None is de facto yet. Real adoption is thin and mostly pilots. The stack is layering rather than converging on one winner:
- **Checkout/commerce layer:** ACP (OpenAI/Stripe) and UCP (Google/Shopify) compete.
- **Authorization layer:** AP2, now at the FIDO Alliance together with Mastercard's Verifiable Intent.
- **Agent identity:** Visa TAP and Web Bot Auth (RFC 9421).
- **Machine micropayments:** x402, now at the Linux Foundation.

UCP has the most visible merchant footprint (Shopify brands publishing `/.well-known/ucp`). ACP's flagship surface, ChatGPT Instant Checkout, was reportedly scaled back in March 2026 toward merchant-controlled checkout. Visa and Mastercard have live but small-scale agent transactions secured by passkeys. x402 has the strongest neutral governance, but its volume is disputed.

### Cited Findings

**ACP: Agentic Commerce Protocol (OpenAI + Stripe)**
- Launched 29 Sep 2025 with ChatGPT Instant Checkout. It started with US Etsy sellers and single-item purchases, and is Apache-2.0 licensed — [OpenAI](https://openai.com/index/buy-it-in-chatgpt/); [Stripe](https://stripe.com/se/blog/developing-an-open-standard-for-agentic-commerce)
- The 2026-04-17 spec release added cart, product feed, orders, authentication and MCP compatibility. The four building blocks are agentic checkout, cart/feed, delegated payment and delegated authentication — [OpenAI developers](https://developers.openai.com/commerce/guides/key-concepts); [commercetools](https://commercetools.com/blog/agentic-commerce-protocol-acp-deep-dive-guide)
- Reported scale-back: OpenAI said in March 2026 that Instant Checkout purchases are moving to third-party apps and merchant checkout — [Klaviyo](https://klaviyo.com/solutions/ai/what-is-agentic-commerce-protocol); [Checkout.com](https://checkout.com/blog/openai-agentic-commerce-shift). No primary OpenAI statement was found, and the claim that "it is gone entirely" is unconfirmed.
- Ecosystem: Checkout.com adopted ACP — [Checkout.com](https://www.checkout.com/en-ae/news/checkout-adopts-acp-backed-by-openai-to-power-agentic-commerce-for-enterprise-merchants). Stripe powers Microsoft Copilot Checkout (January 2026), and PayPal said it is adopting ACP — [Checkout.com blog summary via search](https://checkout.com/blog/openai-agentic-commerce-shift). No merchant count or volume has been published — [Massive market map, Oct 2026](https://www.joinmassive.com/blog/agentic-commerce)

**UCP: Universal Commerce Protocol (Google + Shopify)**
- Launched 11 Jan 2026. Co-developers and supporters listed include Shopify, Etsy, Wayfair, Target, Walmart, Amazon, Microsoft, Meta, Salesforce and Stripe — [Shopify UCP](https://www.shopify.com/za/ucp); [Massive](https://www.joinmassive.com/blog/agentic-commerce)
- UCP-powered checkout on Google AI Mode and Gemini is available to "selected merchants" in the US, Canada and Australia. Merchants must implement the spec and then fill out an interest form. Lodging and Food verticals have waitlists. The merchant remains Merchant of Record — [Google Merchant UCP](https://developers.google.com/merchant/ucp); [Google support](https://support.google.com/merchants/answer/16837055?hl=en-IE)
- Independent storefront check on 19 Oct 2026 — [Massive](https://www.joinmassive.com/blog/agentic-commerce):
  - 11 of 36 storefronts served `/.well-known/ucp`. Nine were Shopify brands with identical profiles (spec `2026-08-25`), plus Chewy and Zara.
  - Only 2 of 22 large retailers and marketplaces published a profile.
- UCP has bindings for REST, MCP, A2A and embedded checkout. It can carry AP2 mandates, and a merchant can support both ACP and UCP — [Tacnode comparison](https://tacnode.io/post/ucp-vs-acp); [Massive](https://www.joinmassive.com/blog/agentic-commerce)

**AP2: Agent Payments Protocol (Google, now FIDO Alliance)**
- Announced 16 Sep 2025 with 60+ backing organisations — [Massive](https://www.joinmassive.com/blog/agentic-commerce)
- Google donated AP2 to the FIDO Alliance, announced 28 Apr 2026. AP2 v0.2 added "Human Not Present" pre-authorised payments — [Google blog](https://blog.google/products-and-platforms/platforms/google-pay/agent-payments-protocol-fido-alliance/); [FIDO](https://fidoalliance.org/google-donates-agent-payments-protocol-to-fido-alliance/?cst)
- FIDO formed an Agentic Authentication Technical Working Group drawing on AP2 and Mastercard's Verifiable Intent. Its Payments TWG, chaired by Mastercard and Visa members, is specifying agent-initiated commerce — [FIDO](https://fidoalliance.org/fido-alliance-to-develop-standards-for-trusted-ai-agent-interactions/); [PYMNTS via FIDO](https://fidoalliance.org/pymnts-google-and-mastercard-contribute-agentic-commerce-standards-to-fido-alliance/)
- No adoption metrics have been published. Research notes that prompt injection can corrupt mandate construction before signature — [Tacnode](https://tacnode.io/post/ucp-vs-acp)

**x402 (Coinbase, now x402 Foundation under the Linux Foundation)**
- The Linux Foundation announced the x402 Foundation on 2 Apr 2026, with operational launch on 14 Jul 2026 and 40 founding members. Members include AWS, American Express, Cloudflare, Google, Mastercard, Stripe and Visa — [Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-ai-agents-and-applications); [Phoronix](https://phoronix.com/news/Linux-Foundation-x402)
- Volume is disputed:
  - Peak of about 13.7M transactions/week in early November 2025, then a decline in 2026 — [Cointelegraph](https://cointelegraph.com/news/big-tech-companies-join-x402-protocol-agentic-ai)
  - About 75M transactions and about $24M in the 30 days before launch, roughly $0.32 average — [BIIA citing CoinDesk](https://www.biia.com/visa-mastercard-and-stripe-back-open-standard-letting-ai-agents-pay-autonomously/)
  - Argued to be mostly not real activity — [Forkast](https://forkast.news/?p=127763)
- AWS AgentCore Payments supports x402 (Coinbase CDP / Stripe Privy). This comes from the AWS Bedrock skill catalogue in this environment, not from a web source.

**Visa: Intelligent Commerce / Trusted Agent Protocol (TAP)**
- TAP was introduced on 14 Oct 2025 with Cloudflare. It is an agent-identity signature framework based on Web Bot Auth / RFC 9421 — [Visa](https://corporate.visa.com/en/sites/visa-perspectives/press-releases/visa-unveils-trusted-agent-protocol-for-ai-commerce.html); [Massive](https://www.joinmassive.com/blog/agentic-commerce)
- Visa reported "hundreds" of controlled real-world agent transactions, with mainstream adoption targeted for 2026 — [Visa](https://corporate.visa.com/en/sites/visa-perspectives/press-releases/visa-partners-complete-secure-agentic-transactions.html)
- July 2026, Paris: live agent purchases with independent merchants, more than 30 European issuers enabling, secured with Visa Payment Passkeys. This is per search summary of Visa materials. A secondary claim of "100+ TAP partners" is unverified.
- Visa released a card specification and SDK for the Machine Payments Protocol (MPP) — [Visa](https://corporate.visa.com/en/sites/visa-perspectives/innovation/visa-card-specification-sdk-for-machine-payments-protocol.html?utm_id=MPPspecsdk)

**Mastercard Agent Pay**
- March 2026: live, fully authorised agent transactions across Latin America and the Caribbean, but run "in controlled environments" — [Mastercard LAC](https://www.mastercard.com/news/latin-america/en/newsroom/press-releases/pr-en/2026/march/mastercard-advances-agentic-payments-in-latin-america-and-the-caribbean-with-live-transactions-completed-across-the-region)
- Europe: all Mastercard issuers are enabled for Agent Pay at network level, and some banks have completed controlled live transactions with passkeys — [Mastercard Europe](https://newsroom.mastercard.com/news/europe/en/perspectives/en/2026/europe-is-building-the-foundations-for-trusted-agentic-commerce/)
- Mastercard contributed Verifiable Intent to FIDO — [FIDO/PYMNTS](https://fidoalliance.org/pymnts-google-and-mastercard-contribute-agentic-commerce-standards-to-fido-alliance/)

**Convergence picture**
- Analysts describe a layered stack: ACP or UCP talk to the merchant, AP2 proves approval, TAP proves agent identity, and x402 or MPP serve machine and stablecoin rails — [Forter](https://ai.forter.com/agentic-commerce-protocols); [Tacnode](https://tacnode.io/post/ucp-vs-acp); [agnostack](https://go.agnostack.com/blog/engineering/agentic-commerce-protocols)
- Convergence shows at three points: UCP carries AP2 mandates; TAP and UCP signing keys share RFC 9421; and Visa and Mastercard sit in both FIDO and the x402 Foundation. Divergence remains at checkout, where ACP and UCP compete — [Massive](https://www.joinmassive.com/blog/agentic-commerce)

### Inferences

| Protocol | Governed by | Version / dates | Real adoption evidence | Verdict | Suggestion |
|---|---|---|---|---|---|
| UCP | Google + Shopify (vendor-led, open spec) | Jan 2026; spec 2026-08-25 | Shopify brand profiles live; Google AI Mode checkout for selected merchants in US/CA/AU; 2 of 22 big retailers | Emerging; leading on merchant surface | **Align**: model commerce tools on UCP capabilities. |
| ACP | OpenAI + Stripe | Sep 2025; 2026-04-17 release | Stripe, Checkout.com and PayPal processors; flagship Instant Checkout scaled back March 2026 | Contested | **Watch**: support it only via a payment-port adapter. |
| AP2 | FIDO Alliance (since April 2026) | v0.2 | Spec work only; no metrics | Emerging; most likely neutral authorization standard | **Align**: AAC rule for "signed user mandate before spend." |
| x402 | x402 Foundation / Linux Foundation | Operational July 2026 | On-chain volume, disputed quality; cloud SDKs (AWS AgentCore) | Emerging; best neutral governance | **Watch** or adopt behind a port for machine-to-machine paid APIs. |
| Visa TAP / Intelligent Commerce | Visa (with Cloudflare) | Oct 2025 | Live EU purchases, 30+ issuers (July 2026), passkeys | Emerging (network-backed) | **Align**: agent identity via RFC 9421 signing. |
| Mastercard Agent Pay | Mastercard | 2025–26 | All EU issuers enabled; controlled live transactions | Emerging (network-backed) | **Watch**. |

Overall: what is de facto is the card networks' tokenisation and passkeys underneath. No commerce protocol is de facto yet. Because they plug into each other, the low-regret path for an assembler is ports for:
- checkout (UCP or ACP adapters)
- mandate (AP2)
- agent identity (RFC 9421 / TAP)
- micropayment (x402)

### Gaps
- No published merchant counts or GMV exist for ACP, UCP, AP2, TAP or Agent Pay.
- There is no primary OpenAI statement on the 2026 Instant Checkout change.
- Shopify's live UCP merchant count is not independently verified. "Millions of merchants supported" is Shopify's own marketing.
- The Visa July 2026 Paris figures come from a search summary. The Visa primary page was not fetched.
- Amazon's stance (blocking agents vs a UCP co-developer) is unclear.
- x402 real versus wash volume is unresolved.
- Whether ACP was donated to a neutral body is not found, and it appears to still be under OpenAI/Stripe.
