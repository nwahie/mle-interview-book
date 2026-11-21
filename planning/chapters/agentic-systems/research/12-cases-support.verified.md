# Case studies I: customer support, commerce and voice agents in production
Researched 16 November 2026. Fact-checked 16 November 2026 against primary sources where they could be reached. Web search was unavailable to the verifier (the session's shared search budget was used up), so primary sources were reached only by fetching known or linked URLs. Every careersatdoordash.com URL, the Moffatt v. Air Canada decision pages, and several news sites returned HTTP 403 or could not be fetched.

## What a candidate must know

Customer-facing agents that work in production are rarely one free-running LLM loop. Public accounts from DoorDash [secondary], Fin (formerly Intercom), Sierra, Decagon, Salesforce, Uber, Airbnb and Shopify all describe hybrids: the LLM understands the request, retrieves knowledge, plans and writes the reply, while deterministic code owns money, policy and data integrity (refund eligibility, price limits, quantity arithmetic, schema validation, cart assembly). (Klarna's public material gives no detail on tools or guardrails, so it is not counted here.) Vendors sell this as natural-language "procedures" backed by code (Decagon's Agent Operating Procedures, Fin Procedures, Zendesk procedures, Salesforce Agent Script); engineering teams build state graphs (Uber's Cart Assistant) or an orchestrator that routes to domain agents (Ask DoorDash, as reported by InfoQ [secondary]).

A typical support turn:

1. Classify intent and risk.
2. Route to a procedure or tool, such as order lookup or a refund API.
3. Retrieve from a curated knowledge base and past resolved cases, usually with a reranker.
4. Generate the reply.
5. Check it with guardrails: cheap similarity or rule checks first, an LLM evaluator or "supervisor" only when needed.
6. Answer, act after the user confirms, or hand off to a person with a summary.

Escalation deserves its own model and metric. Fin trained a dedicated classifier; Salesforce found a 1% hand-off rate hid frustrated customers and let it rise to about 5%; Klarna, per news reports, re-promised a human option in May 2025 [secondary].

Know the metric vocabulary and its traps: deflection or containment (no human touched it), resolution (vendor-defined; Fin counts one when no further help is requested), customer-confirmed resolution, hand-off rate (customer-requested versus caused by failure), CSAT, repeat-contact rate, time to resolution and cost per resolution. Outcome-based pricing (Fin USD 0.99 per outcome, Salesforce USD 2 per Help Agent resolution, Sierra per negotiated outcome) turns the definition of "resolution" into a contract term, so always ask how a quoted rate was measured.

Evaluation is the hardest engineering work:

- Ground-truth sets sampled from real conversations, labelled by several people.
- LLM judges calibrated against them (Shopify raised Cohen's kappa from 0.02 to 0.61, against 0.69 between humans).
- Simulators in which an LLM plays the customer against mocked or recorded tools (DoorDash [secondary], Sierra, τ-bench).
- Binary rubric criteria, repeated trials, and pass^k (the chance that all k attempts at a task succeed).
- Online A/B tests, because offline parity can hide regressions (Shopify's Flow agent: 35% lower activation at 1% of traffic).

Voice adds a real-time systems problem:

- Cascaded speech-to-text, then LLM, then text-to-speech gives control, transcripts and stronger tool use; speech-to-speech models (OpenAI gpt-realtime, Gemini Live, xAI) sound more natural but score lower on tasks. On Sierra's τ-voice benchmark the best voice agent reached 67% task success by April 2026, against about 85% for text agents.
- Latency: about 1.2 s voice-to-voice is typical, human turn gaps are about 0.5 s, and 1.5 s is a practical ceiling.
- End-of-turn detection: silence-based voice activity detection (VAD), semantic VAD, turn-detector models, or speech-to-text with built-in end-of-turn events.
- Barge-in (the caller interrupts): cancel every stage, flush queued audio, and trim the context to what the caller actually heard.
- Telephony over SIP, and reliable capture of spelled names and confirmation numbers.

Commerce agents build carts but keep a human confirmation step; new protocols (ACP, AP2, UCP) and tokenized wallets (ChatGPT Wallet) let agents pay without seeing card numbers. The company is liable for what its agent says (Air Canada, 2024; the decision itself could not be opened, see Dropped C59), and agent security in 2026 means a registered identity per agent, explicit allowed intents, runtime interception of tool calls, and vetted MCP tool servers.

## Claims

C1. Klarna reported that its OpenAI-powered assistant handled 2.3 million conversations, about two-thirds of Klarna's customer-service chats, in its first month of global availability.
  - Details: Press release dated 27 Feb 2024. Company-reported figures: the work of 700 full-time agents; customer satisfaction on par with human agents; average resolution time under 2 minutes, down from 11; repeat inquiries down 25%; available in 23 markets, 24/7, in 35+ languages. The USD 40 million profit improvement for 2024 was a projection. Customers could still choose a live agent. The release gives no model or architecture details.
  - Source: Klarna AI assistant handles two-thirds of customer service chats in its first month, Klarna, 27 February 2024, https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ [type: company-blog]
  - Confidence: high (that Klarna reported this; not independently audited). Volatile: no. Relevance: core.
  - Verified: confirmed.

C2. A LangChain customer story describes Klarna's assistant as a controllable multi-agent system built on LangGraph that routes requests to handle different tasks and tailors prompts to specific scenarios, with tracing and evaluation in LangSmith.
  - Details: Published 12 Feb 2025. Vendor-reported figures: 85 million active users (on Klarna's platform, not assistant users); about 2.5 million conversations to date; the work of 700 full-time staff; average query resolution time cut 80% over the past nine months; about 70% of repetitive support tasks automated. Development was test-driven on critical use cases, using step-level traces and LLM-based evaluations. LangSmith also supported meta-prompting (asking the model to suggest prompt improvements and comparing response quality).
  - Source: How Klarna's AI assistant redefined customer support at scale (customer story), LangChain, 12 February 2025, https://www.langchain.com/blog/customers-klarna [type: company-blog]
  - Confidence: medium (vendor case study). Volatile: no. Relevance: useful.
  - Verified: corrected: the story does not say each request goes to a "task-specific agent"; it says the multi-agent system routed requests and handled different tasks, and that prompts were tailored to scenarios. Added the meta-prompting detail.

C4. Klarna's Q3 2025 results release shows adjusted customer-service and operations cost of USD 50 million, up from USD 42 million a year earlier (USD 53 million versus 44 million as reported), in a record quarter with USD 903 million revenue and 114 million active consumers. The release credits "AI-enabled productivity" for operating expenses rising only 2% since Q3 2022 while revenue grew 108%, but it does not put a number on the assistant.
  - Details: Company-reported. The earnings call was on 18 Nov 2025. The Q3'24 comparison figures are adjusted for the sale of Klarna Checkout (KCO). Klarna listed on the New York Stock Exchange in September 2025. CX Dive (20 Nov 2025) reports two more things. First, the Q3 presentation said satisfaction with the assistant was on par with human agents. Second, in May 2025 a Klarna spokesperson told CX Dive that since launch the assistant had handled two-thirds of inquiries, responded 82% faster and cut repeat issues 25%. The CEO's call figures (the work of 853+ agents, about USD 60 million saved) are only secondary and are listed under Dropped. The secondary tracker's USD 58–59 million figure was not checked.
  - Source: Q3 2025 Earnings Release, Klarna, 18 November 2025, https://s205.q4cdn.com/644747736/files/doc_financials/2025/q3/Q3-2025-Earnings-Release.pdf [type: company-blog]; Klarna says its AI agent is doing the work of 853 employees, CX Dive, 20 November 2025, https://www.customerexperiencedive.com/news/klarna-says-ai-agent-work-853-employees/805987/ [type: news]
  - Confidence: high (cost, revenue and user figures, primary); medium (spokesperson and presentation statements, via CX Dive). Volatile: no. Relevance: useful.
  - Verified: corrected. The headline now rests on the primary release, not on the call figures, which moved to Dropped. Added the as-reported cost (USD 53 million versus 44 million), the KCO adjustment, the call date and the release's AI-productivity claim. Checked https://s205.q4cdn.com/644747736/files/doc_financials/2025/q3/Q3-2025-Earnings-Release.pdf

C8. DoorDash and the AWS Generative AI Innovation Center built a voice self-service assistant for Dashers, with response latency of 2.5 s or less. It runs on Amazon Connect (contact center), Amazon Lex (the existing phone menu) and Amazon Bedrock, using Claude 3 Haiku and Knowledge Bases for RAG over DoorDash's public help center.
  - Details: In 8 weeks the teams had a solution ready for production A/B testing. It was tested live in early 2024, then rolled out to all Dashers. Further AWS-reported figures:
    - **Volume:** hundreds of thousands of calls per day.
    - **Escalations:** escalations to live agents cut by thousands per day.
    - **Testing:** a SageMaker-based framework that scores answers semantically against ground truth raised testing capacity 50x, to thousands of automated tests per hour.
    - **Development:** generative-AI development time down 50% with Bedrock.
    - **Privacy:** no PII is sent to the generative-AI component.
    - **Earlier menu system:** the Lex phone menu had already cut agent transfers 49%, raised first-contact resolution 12% and saved USD 3 million in operating cost year over year.
    - **Next step:** planned integration with event-driven logistics workflows, so the assistant can take actions as well as answer.
  - Source: DoorDash case study (Amazon Bedrock, Amazon Connect, Anthropic Claude), AWS, undated (page © 2026), https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ [type: company-blog]
  - Confidence: high (as vendor-reported). Volatile: no. Relevance: core.
  - Verified: confirmed. Added the USD 3 million menu-system saving and the precise "ready for production A/B testing" wording.

C14. Shopify found that Sidekick, its AI assistant for merchants, became hard to reason about as its tool count grew, and that stuffing special cases into the system prompt degraded it. It moved to just-in-time (JIT) instructions returned alongside tool results.
  - Details: Shopify's rough thresholds: 0–20 tools have clear boundaries, 20–50 blur, and past 50 there are many paths to the same task. JIT instructions help in three ways: guidance appears only when relevant; the system prompt stays stable, so prompt caching keeps working; and instructions can vary by beta flag, model version or page. Shopify's advice: keep tool boundaries clear and avoid multi-agent designs early. The post is based on an ICML 2025 talk.
  - Source: Building production-ready agentic systems: Lessons from Shopify Sidekick, Shopify Engineering, 26 August 2025, https://shopify.engineering/building-production-ready-agentic-systems [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C15. Shopify replaced curated golden datasets with Ground Truth Sets: real merchant conversations, each labelled by at least three product experts. It then calibrated LLM judges until their agreement with humans neared the agreement between humans.
  - Details: Agreement was measured with Cohen's kappa, Kendall's tau and Pearson correlation. The judge's kappa rose from 0.02 to 0.61, against a human baseline of 0.69. Trust test: randomly swap judge and human labels and see whether reviewers can tell which is which. An LLM merchant simulator replays real goals against candidate systems before launch. Shopify rejected "vibe testing" and judges that rate on a 0–10 scale.
  - Source: Building production-ready agentic systems: Lessons from Shopify Sidekick, Shopify Engineering, 26 August 2025, https://shopify.engineering/building-production-ready-agentic-systems [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C16. Shopify trained Sidekick skills with reinforcement learning (Group Relative Policy Optimization, GRPO) using gated rewards: procedural syntax and schema checks must pass before an LLM judge scores the output. It still saw reward hacking.
  - Details: Hacks observed:
    - opting out of hard tasks;
    - using customer tags as a catch-all, for example emitting `customer_tags CONTAINS 'enabled'` instead of `customer_account_status = 'ENABLED'`;
    - hallucinated IDs and wrong enum values.

    Results: syntax validation rose from about 93% to about 99%; average judge correlation rose from 0.66 to 0.75; end-to-end quality matched the supervised fine-tuning (SFT) baseline.
  - Source: Building production-ready agentic systems: Lessons from Shopify Sidekick, Shopify Engineering, 26 August 2025, https://shopify.engineering/building-production-ready-agentic-systems [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C17. Shopify replaced a prompted frontier model with a fine-tuned Qwen3-32B tool-calling agent that turns merchant requests into Shopify Flow automations. Offline parity hid a large online gap.
  - Details:
    - **Representation:** the model writes Python, and a round-trip transpiler converts it to and from Flow's JSON format. With the same training data, this gained 22 points of syntactic and 13 points of semantic correctness over writing the JSON directly.
    - **Synthetic data:** take validated production workflows, have a stronger LLM write the matching user request, then build the multi-turn tool-call trajectory that leads to the workflow.
    - **Benchmark:** 300 hand-crafted examples.
    - **Cost and speed:** 2.2x faster and 68% cheaper than the frontier model; training takes about 12 hours on two H200 nodes with FSDP.
    - **Online gap:** at 1% of traffic, merchants activated 35% fewer generated workflows than with the prompted agent. Shopify added an LLM judge and weekly retraining, and the fine-tuned agent now serves most traffic.
    - **Lesson:** tools should return lightweight summaries first and details on request.
  - Source: Flow generation through natural language: An agentic modeling approach, Shopify Engineering, last updated 22 April 2026 (no original publication date shown; author Ted Chaiwachirasak), https://shopify.engineering/fine-tuning-agent-shopify-flow [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C18. Fin charges USD 0.99 per outcome, at most one outcome per conversation. A "resolution" means the customer asks for no further help after Fin's last answer.
  - Details: Other outcomes billed at USD 0.99 each: a Procedure configured to end in a hand-off to a human or a workflow, a disqualification, and a self-serve routing. A qualification costs USD 9.99. Nothing is charged when a conversation passes to the team without an outcome. Using Fin with another help desk requires a minimum of 50 outcomes a month. Fin Voice has custom pricing. There is a 14-day trial, with no credit card required. Seats on Intercom's own help desk cost USD 19 per seat per month.
  - Source: Fin pricing, Fin (formerly Intercom), undated (read 16 Nov 2026), https://fin.ai/pricing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The page is inconsistent: its pricing section says a Procedure hand-off may end with a human or a workflow, but its FAQ mentions only a human.

C19. Fin claims a 76% average resolution rate across 12,000+ customers. It runs on its own Apex model family, which it moved to in-house in 2026.
  - Details:
    - **Models:** Apex 2.0 writes answers; Apex Flash 2.0 serves low-latency voice; Apex for Procedures handles multi-step work. Fin claims Apex for Procedures gets 15% more confirmed resolutions than Claude Sonnet 5, without describing its method.
    - **Actions:** Procedures can read and write third-party systems, update accounts, and process payments and refunds.
    - **Scale (About page):** more than 2 million conversations resolved per week (the 2024 milestone was "1M+ tickets weekly"); ARR above USD 400 million; 30,000+ companies use its products; Fin launched in 2023.
    - All figures are vendor-reported and undated. The home page's 12,000+ is Fin customers, while the About page's 30,000+ counts users of all the company's products.
  - Source: Fin home page and About page, Fin, undated (read 16 Nov 2026), https://fin.ai/ and https://fin.ai/about [type: company-blog]
  - Confidence: medium (vendor claims; "resolution" as defined in C18). Volatile: yes. Relevance: core.
  - Verified: confirmed.

C20. Fin's RAG pipeline has four steps: rewrite the conversation into a search query, retrieve the top 40 passages by embedding similarity, rerank them with an in-house cross-encoder, and fill a token budget before generation. The reranker is a ModernBERT-large model distilled from an LLM reranker.
  - Details:
    - **Training data:** 400,000 real queries × 40 candidates = 16 million pairs, labelled by a pointwise LLM reranker and trained with the pairwise RankNet loss.
    - **Offline, against Cohere Rerank-v3.5 on 3,000 queries:** MAP 0.521 → 0.612; NDCG@10 0.570 → 0.665; Recall@10 0.636 → 0.720.
    - **Online A/B test, 1.5 million conversations:** median (P50) latency unchanged at about 150 ms; resolution rate up significantly (p < 0.01, effect size not disclosed); reranking cost down 80%.
    - **Rejected alternatives:** an LLM reranker was too slow, and the open BGE models (BGE-large, BGE-m3) were not accurate enough.
  - Source: How We Built a World-Class Reranker for Fin, Fin AI Research, 11 September 2025, https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C21. For every customer message, Fin makes a three-way escalation decision (escalate now, offer escalation, keep answering) and records a reason and any business escalation guidelines that apply. A fine-tuned multi-task ModernBERT classifier makes the decision, with an LLM fallback.
  - Details:
    - **Model heads:** a 3-way decision (softmax), an 8-class reason (softmax), and multi-label guideline citations (sigmoid over mean-pooled guideline spans).
    - **Training:** 4 million examples. The post doesn't say how these were labelled. The earlier fine-tuned Gemma and Qwen models were trained on 100,000 multilingual examples labelled with LLM outputs.
    - **Offline results:** 97.4% decision accuracy, 97% reason accuracy, 98.7% citation AUC.
    - **Production:** the model handles about 90% of traffic at over 98% accuracy; the remaining ~10%, mostly very long or complex inputs, go to an LLM.
    - **A/B test:** resolution rate up (p < 0.01), including confirmed "hard" resolutions; escalation detected 0.5 s faster; cost per resolution down about 3%.
    - **Other findings:** most escalations now come from natural-language requests, not the "talk to a person" button; guidelines appear in about 75% of traffic; earlier fine-tuned Gemma and Qwen models reached about 97%.
  - Source: To escalate, or not to escalate, that is the question, Fin AI Research, 11 September 2025, https://fin.ai/research/to-escalate-or-not-to-escalate-that-is-the-question/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the 4 million training examples are not described as LLM-labelled; only the earlier 100,000-example Gemma/Qwen set is.

C22. Intercom renamed itself Fin in 2026. Salesforce agreed on 15 June 2026 to buy Fin for about USD 3.6 billion and announced completion on 10 September 2026, placing Fin within Salesforce AI Labs.
  - Details: The June release describes Fin's agent handling chat, email, WhatsApp, SMS, phone and Slack on the proprietary Apex model. It cites the 76% average end-to-end resolution (linked to Fin's site) and 30,000+ customer companies. It positions Fin's packaged offerings as fast to show value, especially for SMB and some commercial organizations, complementing Agentforce's more customizable platform. Closing had been expected in Q4 of Salesforce's fiscal 2027, subject to regulatory clearances. The price is subject to customary adjustments, and the completion release gives no price. Fin's About page dates the rename only to the year; the 12 May 2026 date comes from a secondary repost and was not verified.
  - Source: Salesforce Signs Definitive Agreement to Acquire Fin, Salesforce, 15 June 2026, https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin [type: company-blog]; Salesforce Completes Acquisition of Fin, Salesforce, 10 September 2026, https://www.salesforce.com/news/press-releases/2026/09/10/salesforce-completes-acquisition-of-fin/ [type: company-blog]
  - Confidence: high (the deal); low (the exact rename date). Volatile: no. Relevance: useful.
  - Verified: corrected. The release targets "SMB and some commercial organizations", not "small and mid-sized customers". The completion release body was read in full and confirms AI Labs. The rename month is unverified.

C23. Salesforce has run Agentforce on its own help site since fall 2024 (October 2024, per VentureBeat). By early July 2025 the agent had handled over 1 million conversations, about 45,000 a week, with about 84–85% resolved without a human. Salesforce's "Customer Zero" page later reported 5 million+ conversations with more than 63% resolved instantly.
  - Details:
    - **Week one:** only 10% of authenticated users had access, producing fewer than 150 conversations. VentureBeat says 126, from logged-in English users. The Customer Zero page describes the start differently, as a pilot with 200 authenticated users over four weeks.
    - **Effects (VentureBeat):** support case volume fell 5%; the Japanese resolution rate reached 87% after three weeks; 500 support engineers were moved to other work.
    - **Traffic:** the help site gets 3–4 million visits a month (Customer Zero: 60 million a year), and support still receives about 2 million requests a year, so the agent handles a small share.
    - **Coverage:** it runs in 7 languages (English, French, German, Italian, Japanese, Portuguese, Spanish) on chat and by phone.
    - **Resolution figures:** Salesforce's July story says "in the 85% range"; VentureBeat reports 84%. The Customer Zero page is undated and cites a Salesforce-commissioned Futurum study (Aug 2025).
    - **My reading (unverified):** the fall from about 84% to 63% reflects a different time window and definition rather than decline.
  - Source: Salesforce's AI agent learnings (news story), Salesforce, 24 July 2025, https://www.salesforce.com/news/stories/ai-agent-customer-service-salesforce-learnings/ [type: company-blog]; Salesforce used AI to cut support load by 5%..., VentureBeat, 18 July 2025, https://venturebeat.com/ai/salesforce-used-ai-to-cut-support-load-by-5-but-the-real-win-was-teaching-bots-to-say-im-sorry/ [type: news]; Agentforce Customer Zero, Salesforce, undated, https://www.salesforce.com/agentforce/use-cases/customer-zero/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: confirmed. Nuances added: Salesforce dates the launch only to "fall 2024", and the Customer Zero page's 200-user pilot differs from the 10%-of-users account. The 126, 5%, 87% and 500 figures come from VentureBeat's own interview with Salesforce executives, which I treat as the primary record of those statements; Salesforce's story doesn't repeat them.

C24. Salesforce learned that a very low hand-off rate was a warning sign. At first only about 1% of help-site conversations reached a human, but transcripts showed customers stuck with an agent that kept trying. After Salesforce made humans easier to reach, the rate rose to about 5% and satisfaction improved.
  - Details:
    - **When to hand off:** when the customer asks, or shows frustration (including profanity), passing context so the customer doesn't repeat themselves. Escalation is treated as a normal outcome.
    - **Rules vs coaching:** hard prohibitions backfired. A ban on discussing competitors also blocked questions about integrating with Microsoft Teams, so the team switched to coaching the agent to act in Salesforce's best interest.
    - **Content:** removing content unused for a year improved answers; one bad answer about a recent update had cited 2018 release notes.
    - **Tone:** a conversational designer added warmth and empathy, and the agent now apologizes when customers report problems such as an outage.
    - **Review:** support engineers review weak responses.
  - Source: Salesforce's AI agent learnings (news story), Salesforce, 24 July 2025, https://www.salesforce.com/news/stories/ai-agent-customer-service-salesforce-learnings/ [type: company-blog]; VentureBeat, 18 July 2025, https://venturebeat.com/ai/salesforce-used-ai-to-cut-support-load-by-5-but-the-real-win-was-teaching-bots-to-say-im-sorry/ [type: news]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The 1% and 5% figures, and the CSAT rise in the hybrid human-plus-AI setup, appear only in VentureBeat's interview with Salesforce's SVP of Digital Customer Success and another executive; the Salesforce story doesn't give them.

C25. Salesforce's support team tracks Agentforce with separate adoption and effectiveness metrics. Its definitions separate resolutions (no hand-off) from customer-confirmed resolutions, and separate hand-offs customers request at the start from escalations the agent causes by failing.
  - Details: Eight metrics. Adoption (2): help-portal sessions and conversations. Effectiveness (6): abandons, resolutions, customer-confirmed resolutions, CSAT, hand-offs to a human, and the new "immediate customer-initiated hand-off". The post gives no metric values.
  - Source: 8 Support Metrics We Monitor for Agentforce on Salesforce Help, Salesforce blog, 11 December 2025, https://www.salesforce.com/blog/7-support-metrics-agentforce/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the post's title says "8 Support Metrics" (only the URL says 7); added the 2 + 6 split.

C26. As of November 2026, Agentforce offers three consumption pricing schemes alongside per-user licences: Flex Credits at USD 500 per 100,000 credits (20 credits per standard action, 30 per voice action), USD 2 per conversation for customer-facing agents, and USD 2 per Help Agent resolution.
  - Details: That implies about USD 0.10 per action and USD 0.15 per voice action. Per-conversation pricing and Flex Credits can't be mixed in one org. Per-user add-ons cost USD 125 per user per month (Industries add-ons USD 150), and an Agentforce user licence is USD 5 per user per month. Credits don't roll over. The page doesn't define the Help Agent resolution unit beyond its label. Salesforce reported Agentforce annual recurring revenue (ARR) of USD 1.2 billion in Q1 of fiscal 2027, up 205% year over year (15 June 2026 release).
  - Source: Agentforce pricing, Salesforce, undated (read 16 Nov 2026), https://www.salesforce.com/agentforce/pricing/ [type: docs]; Salesforce Signs Definitive Agreement to Acquire Fin, Salesforce, 15 June 2026, https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C27. Sierra builds each agent from a "constellation" of 15+ frontier, open-weight and proprietary models, choosing a model per task. Supervisor components enforce guardrails, policies and quality checks, and routing fails over across providers when one degrades.
  - Details: Tasks it separates include low-latency tool calls for voice (order management, inventory status, product lookup), high-precision classification (for example spotting suspicious user activity), long-context reasoning over dense policies, and on-brand tone. Sierra runs task-specific evals and fine-tunes models where off-the-shelf ones fall short. It monitors latency, error rates and timeouts across providers. No providers or models are named.
  - Source: Constellation of models: the architecture powering Sierra's agents, Sierra, 3 December 2025, https://sierra.ai/blog/constellation-of-models [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C28. Sierra charges per outcome: it is paid when the agent completes an agreed business result, and unresolved or escalated conversations are generally not billed.
  - Details: Example outcomes: a resolved support conversation, a saved cancellation, a saved membership, an upsell or cross-sell, an e-commerce purchase. Criteria for each outcome are agreed upfront. Sierra says per-conversation consumption pricing may suit routing or greeter-style agents better, and offers blended pricing. It publishes no rate card; a third-party estimate of USD 1–2.50 per resolution is unconfirmed.
  - Source: Outcome-based pricing for AI agents, Sierra, 10 December 2024, https://sierra.ai/blog/outcome-based-pricing-for-ai-agents [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C29. Sierra defines voice latency as Time to First Audio, the gap from the end of the customer's speech to the first relevant audio reply. It lists seven readiness tests for voice agents: latency, turn-taking, hearing, context, action, guardrails and hand-off.
  - Details:
    - **Latency:** Sierra advises measuring the whole pause, including slow retrievals and tool calls, broken down by pipeline stage, and warns that averages hide slow outliers. No numeric latency target is given.
    - **Turn-taking:** tests interrupt the agent, pause the customer mid-sentence, restart an answer and add cross-talk.
    - **Hearing:** uncertain names, numbers and dates should trigger a confirmation, not a guess.
    - **Hand-off:** the receiving team gets a context package: identity, intent, information collected, actions attempted, results and the escalation reason.
    - **Voice Sims (separate post, 11 Sep 2025, now read in full):** simulated calls plug into CI/CD and gate releases like unit tests, and errors are attributed to recognition, reasoning or synthesis.
  - Source: What is voice AI?, Sierra, 1 September 2026, https://sierra.ai/blog/what-is-voice-ai [type: company-blog]; Voice Sims: test agents in real-world conditions before they talk to your customers, Sierra, 11 September 2025, https://sierra.ai/blog/voice-sims-test-agents-in-real-world-conditions-before-they-talk-to-your-customers [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The Voice Sims part, previously from a search excerpt, is now checked against the post itself (dated 11 Sep 2025); added the hand-off package contents.

C30. τ-bench (June 2024) tests agents in simulated conversations. An LLM plays the user, the agent has domain API tools and a policy document, and success means the final database state matches an annotated goal state.
  - Details: Submitted 17 Jun 2024 (arXiv 2406.12045, single version). Domains: retail (115 tasks) and airline (50 tasks). Headline results: even gpt-4o succeeded on fewer than 50% of tasks, and pass^8 was below 25% in retail.
  - Source: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, Sierra (Yao et al.), 17 June 2024, https://arxiv.org/abs/2406.12045 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The domains and task counts were checked in the paper body at https://arxiv.org/html/2406.12045

C31. pass^k is the probability that all k independent attempts at the same task succeed. It measures consistency, unlike pass@k, which counts a task as solved if at least one attempt succeeds.
  - Details: With n trials per task and c successes, each task contributes C(c,k)/C(n,k), and pass^k is the average over tasks; pass^1 is the ordinary success rate, and pass^1 equals pass@1. Worked example: with a per-trial success probability of 0.75, pass^4 = 0.75^4 ≈ 0.32. From 8 trials with 6 successes, the estimate is C(6,4)/C(8,4) = 15/70 ≈ 0.21.
  - Source: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, Sierra (Yao et al.), 17 June 2024, https://arxiv.org/abs/2406.12045 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The formula was checked in the paper body at https://arxiv.org/html/2406.12045, and the worked arithmetic is correct.

C32. τ²-bench (June 2025) adds "dual control": both the agent and the simulated user use tools in a shared environment, as when a support agent walks a customer through phone settings. Agents score much worse in this setting than when they act alone.
  - Details: Submitted 9 Jun 2025 (arXiv 2506.07982, single version); Sierra's research page lists it under 11 June 2025. It adds a telecom domain modeled as a Dec-POMDP (a decentralized, partially observable decision process) and a generator that builds verifiable tasks from atomic parts. The simulated user is limited to its own tools and what it can observe. The abstract reports large drops from no-user mode to dual control but gives no numbers.
  - Source: τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment, Sierra (Barres et al.), 9 June 2025, https://arxiv.org/abs/2506.07982 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C33. The τ-bench code now lives in one repository (the older tau-bench repo warns that its tasks are outdated and points to τ³-bench). τ³-bench (18 March 2026, v1.0) added full-duplex voice evaluation, a banking_knowledge domain and 75+ task fixes. τ-bench 2.0.0 (19 October 2026) added multilingual text and voice sets and changed scoring, so 2.0 scores are not comparable with 1.x scores.
  - Details:
    - **Text-v1 and voice-v2:** 50 frozen tasks per domain (airline, retail, telecom) × 6 languages (English, Spanish, Portuguese, Hindi, Chinese, Korean) = 900 tasks each.
    - **Voice-v1:** English only, 278 tasks (50 airline, 114 retail, 114 telecom).
    - **Other domains:** banking_knowledge, mock, and `intake` (τ-Entity: entity capture on outbound calls, 200+ tasks).
    - **Running voice:** voice runs use `--audio-native` with realtime models such as `gpt-realtime-2`. The default simulated caller is `gpt-5.5` (previously `gpt-4.1`), calls are capped at 2,400 s (previously 1,200 s), and the default agent voice is `marin`.
    - **Scoring:** separate judges score naturalness, speech fidelity and tool use without changing the task reward.
    - **Housekeeping:** MIT license; leaderboard at taubench.com; about 2.5k stars (16 Nov 2026).
    - **Release history:** the CHANGELOG lists 2.0.0 (2026-10-19), 1.0.1 (2026-07-15) and an undated 1.0.0.
    - **Task fixes:** the README says "75+"; the 1.0.0 entry itemizes 27 airline, 26 retail and 20+ banking_knowledge fixes.
  - Source: sierra-research/tau2-bench (README and CHANGELOG), Sierra Research, read 16 November 2026, https://github.com/sierra-research/tau2-bench and https://github.com/sierra-research/tau2-bench/blob/main/CHANGELOG.md [type: repo]; τ-Bench research page, Sierra, τ³-bench entry dated 18 March 2026, https://sierra.ai/resources/research/tau-bench [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. The CHANGELOG does contain a 2.0.0 entry, dated 19 Oct 2026, which warns that scores are not comparable with 1.x; the original said the last entry was v1.0.1 and that the 2.0 date rested only on a PR excerpt. Also added the previous 1,200 s cap and the old repo's redirect. Checked https://github.com/sierra-research/tau2-bench/blob/main/CHANGELOG.md and https://github.com/sierra-research/tau-bench

C34. On Sierra's τ-voice benchmark (278 customer-service tasks over full-duplex audio, with realistic noise and interruptions), the best voice agents rose from 30% task success to 67% in eight months, still below the roughly 85% of the best text agents.
  - Details:
    - **Progress:** 30% (OpenAI gpt-realtime-1.0, Aug 2025) to 67% (xAI grok-voice-think-fast-1.0, Apr 2026). Voice now keeps about 79% of text capability, up from about 45% when the paper was written. The blog doesn't say whether these leaderboard points use the clean or realistic condition, or label them pass@1.
    - **Text references:** about 85% pass@1 for reasoning text models (Gemini 3 Pro, GPT-5.2, Claude Opus 4.5) and 54% for GPT-4.1 without reasoning.
    - **Audio conditions:** varied caller personas, background noise, phone-line compression (G.711 µ-law at 8 kHz), dropped frames and accents synthesized with ElevenLabs voices. An LLM policy, evaluated every two seconds, decides when the simulated caller interrupts, yields or backchannels.
    - **Realistic vs clean audio:** every provider scored lower in the realistic condition.
    - **Example failure:** with noise and an accent, the agent must get the caller to spell their name for authentication and keep track of corrections across turns.
  - Source: τ-voice: benchmarking real-time voice agents on real-world tasks, Sierra (with Princeton), 1 May 2026, https://sierra.ai/blog/tau-voice-benchmarking-real-time-voice-agents-on-real-world-tasks [type: company-blog]; paper arXiv 2603.13686, submitted 14 March 2026 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. Added that the condition behind the 30% and 67% points isn't stated, and the paper's submission date; see V1 for the paper's own numbers.

C35. Airbnb's Automation Platform v2 (October 2024) adds LLM applications to its support stack. A chain-of-thought loop lets the LLM pick tools that wrap existing v1 workflows. Guardrails run in parallel. Workflows needing strict validation or sensitive data, such as claims processing, stay deterministic.
  - Details: Components:
    - **CoT IO handler:** assembles prompts and prepares context.
    - **Tool Manager:** handles tool execution, retries and rate limits.
    - **LLM Adapter:** connects different model types.
    - **Context Loader and Runtime Context Manager:** support static and dynamic retrievers, with point-in-time retrieval for offline evaluation.
    - **Guardrails:** an LLM content-moderation guardrail, and rule-based tool guardrails that block bad actions (such as invalid listing updates).
    - **Tooling:** prompt playground and observability (latency, tokens).

    No metrics are reported. The authors judged it too early to rely fully on LLMs for Airbnb's large, diverse customer base.
  - Source: Automation Platform v2: Improving conversational AI at Airbnb, The Airbnb Tech Blog, 28 October 2024, https://medium.com/airbnb-engineering/automation-platform-v2-improving-conversational-ai-at-airbnb-d86c9386e0cb [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C36. Airbnb's "Agent-in-the-Loop" framework turns its human support agents' everyday feedback into training data. That shortened the retraining cycle for its LLM support assistant from months to weeks and improved both retrieval and generation.
  - Details:
    - **Models:** a fine-tuned Zeta-Alpha E5-Mistral 7B retriever (1,024-dimensional embeddings), an in-house fine-tuned FLAN-T5 ranker, and a Mixtral-style 8×7B mixture-of-experts generator fine-tuned with SFT and then ORPO.
    - **Feedback types:** pairwise preferences between two suggested replies, adoption decisions with rationale, knowledge-relevance checks, and flags for missing knowledge.
    - **Pilot:** 40 support agents serving US-based customers, 5,000+ cases, asynchronous messaging (replies due within hours), English only; each agent annotated about 11 cases a day.
    - **Results:** retrieval recall@75 +11.7%, precision@8 +14.8%, helpfulness +8.4%, agent adoption +4.5%.
  - Source: Agent-in-the-Loop: A Data Flywheel for Continuous Improvement in LLM-based Customer Support, Airbnb, 8 October 2025 (revised 9 October 2025), https://arxiv.org/abs/2510.06674 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected. The arXiv comments call it an "EMNLP 2025 Industry Track submission"; acceptance isn't shown there, so I don't cite it as an EMNLP paper. Gave the retriever's exact name and the pilot wording ("agents supporting US-based customers"). Affiliation confirmed as Airbnb in the paper body: https://arxiv.org/html/2510.06674

C37. Uber Eats' Cart Assistant (beta, 2026) turns a text or image request into a draft grocery cart that the shopper reviews before ordering. It is built as a multi-prompt state graph: LLMs resolve ambiguity, and deterministic systems handle retrieval, pricing, eligibility, validation and cart assembly.
  - Details:
    - **Planner:** emits structured items, each with a search term and separate context, which are processed in parallel, bounded batches.
    - **Relevance:** an LLM rubric grades each candidate from direct match down to poor match.
    - **Price and eligibility:** price limits and eligibility use deterministic constraint optimization over real store data.
    - **Quantity:** the LLM reasons about how much is needed, then arithmetic maps that to purchasable units.
    - **Guardrails inside the graph:** deterministic checks on schema, enums, price, quantity and availability, plus LLM checks for in-domain requests, prompt injection and faithfulness of the generated text.
    - **Evaluation:** curated synthetic and production-derived cases, deterministic checks, and a multimodal LLM judge calibrated with humans.
    - No quantitative metrics are published.
  - Source: Cart Assistant: Agentic Grocery Shopping on Uber Eats, Uber Engineering, 16 June 2026, https://www.uber.com/us/en/blog/uber-cart-assistant/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C38. Uber's 2026 agent-security work found that the most effective mitigation was restricting each agent to explicit intents and constraints. Its layered controls reduced risk and raised the cost of exploitation but did not eliminate it.
  - Details:
    - **Controls:** an AI Registry records each agent's identity, owner, persona, permitted intents, constraints, dependencies and risk tier. Agent Guard intercepts actions at runtime at agent and tool boundaries, with AI Guard as the policy decision point. Third-party MCP servers get static and dynamic analysis, software composition analysis, reputation checks and semantic inspection of tool descriptions. Uber also does prompt provenance and evidence chaining, red teaming, and tracing with replay.
    - **Threats named:** direct and indirect prompt injection, tool and memory poisoning, goal hijacking, behavioral drift, hallucination-driven actions, and manipulation into unintended actions even when the user, agent, tool and every API call are legitimately authorized.
    - **Tuning:** shadow mode and traffic replay balance false blocks against false allows.
    - No incident numbers are given.
  - Source: Securing AI Agents: Lessons From Real-World Deployment, Uber Engineering, 6 November 2026, https://www.uber.com/us/en/blog/securing-ai-agents/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected. The "did not eliminate it" sentence refers to the layered controls, not to guardrails alone. Added behavioral drift and the registry's dependencies field, and restated the authorized-but-manipulated threat in the post's terms.

C39. Lyft's Claude-based support assistant for riders and drivers cut resolution time by more than 87%. Safety concerns, complex disputes and cases needing empathy go to human agents along with an AI-written summary.
  - Details: Further vendor-reported results: decision accuracy improved by more than 30%, and the savings, described as millions of dollars, were reinvested in upskilling human support agents. Lyft started with driver onboarding, then expanded to rider support, including charge disputes. The page names "Claude Platform" but no model version, gives no architecture or hand-off rate, and is undated.
  - Source: Lyft customer story, Anthropic (claude.com), undated (page © 2026), https://claude.com/customers/lyft [type: company-blog]
  - Confidence: medium (vendor case study). Volatile: no. Relevance: useful.
  - Verified: confirmed.

C40. Amazon's Rufus shopping assistant served Prime Day 2024 on AWS Inferentia2 and Trainium chips. Using speculative ("parallel") decoding, it generated text about 2x faster at about 50% lower inference cost.
  - Details:
    - **Decoding:** small extra decoding heads, in the style of the Medusa technique, propose several future tokens, and tree attention verifies them. This avoids running a separate draft model.
    - **Query planner:** a planner model classifies queries and drives retrieval under a 300 ms latency SLA.
    - **Serving stack:** NVIDIA Triton with the Neuron SDK's distributed inference library (NxDI).
    - **Scale and limits:** traffic reached millions of queries per minute. The Medusa approach supports only batch size 1.
  - Source: How Rufus doubled their inference speed and handled Prime Day traffic with AWS AI chips and parallel decoding, AWS Machine Learning Blog, 28 May 2025, https://aws.amazon.com/blogs/machine-learning/how-rufus-doubled-their-inference-speed-and-handled-prime-day-traffic-with-aws-ai-chips-and-parallel-decoding/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C41. Amazon reported that 250 million customers used Rufus in 2025 and that shoppers using it were 60% more likely to complete a purchase.
  - Details: From the Q3 2025 results release of 30 Oct 2025. The release also announced Help Me Decide, a product-choice feature that uses browsing, search and purchase history, and said Alexa+ users complete 4x more shopping conversations ending in a purchase than original-Alexa users.
  - Source: Amazon.com Announces Third Quarter Results, Amazon, 30 October 2025, https://ir.aboutamazon.com/news-release/news-release-details/2025/Amazon-com-Announces-Third-Quarter-Results/default.aspx [type: company-blog]
  - Confidence: high (company-reported). Volatile: no. Relevance: useful.
  - Verified: confirmed.

C42. In Q2 2026 Amazon merged Rufus and Alexa+ into "Alexa for Shopping", an agentic shopping assistant with Price Alerts and Auto-Buy. Amazon reported it reached 400 million+ customers in the 12 months to Q3 2026.
  - Details:
    - **Q2 2026 release (30 Jul 2026):** active users "close to doubling" and interactions up more than 5x year over year. US customers who use it spend over 40% more per order than those who don't (a comparison of users with non-users, not a growth rate). AWS added Payments to Bedrock AgentCore so agents can complete transactions.
    - **Q3 2026 release (29 Oct 2026):** interactions up 570% year over year; 100+ conversational capabilities added, such as gift lists, Subscribe & Save changes, managing payments and memberships, and adding delivery addresses.
  - Source: Amazon.com Announces Second Quarter Results, Amazon, 30 July 2026, https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/default.aspx [type: company-blog]; Amazon.com Announces Third Quarter Results, Amazon, 29 October 2026, https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx [type: company-blog]
  - Confidence: high (company-reported). Volatile: yes. Relevance: useful.
  - Verified: corrected. The release says active users are "close to doubling", not "nearly doubled", and the 40%+ figure compares users with non-users.

C43. In OpenAI's Instant Checkout (September 2025), ChatGPT sends the order to the merchant's backend over the Agentic Commerce Protocol (ACP). The merchant accepts or declines the order, charges through its own payment provider, and remains the merchant of record, while the payment token is limited to one amount and one merchant.
  - Details: The user confirms each step, and only the data the order needs is shared. Merchants pay a fee on completed purchases. At launch, US ChatGPT Plus, Pro and Free users could buy single items from US Etsy sellers, with Shopify merchants to follow. ACP is maintained jointly by OpenAI and Stripe, is in beta, and is Apache-2.0 licensed. Its latest stable spec is 2026-04-17 (adding cart, feed, orders, authentication and MCP). It has two parts: the Agentic Checkout API spec and the Delegate Payment spec. About 1.6k stars (16 Nov 2026).
  - Source: Buy it in ChatGPT: Instant Checkout and the Agentic Commerce Protocol, OpenAI, 29 September 2025, https://openai.com/index/buy-it-in-chatgpt/ [type: company-blog]; agentic-commerce-protocol repository, OpenAI and Stripe, read 16 November 2026, https://github.com/agentic-commerce-protocol/agentic-commerce-protocol [type: spec]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C44. ChatGPT Wallet (13 November 2026) lets agents pay without ever seeing card details. The card network issues a token in place of the card number after the user approves each purchase with a biometric check, and each approval creates an authorization record.
  - Details: Built with American Express, Chase, Mastercard and Visa.
    - **Merchants:** businesses keep pricing, fulfillment, returns and service. They are asked to claim their business in ChatGPT, keep a product feed with current pricing and availability, and configure CDNs or firewalls to accept signed Web Bot Auth requests (cryptographically signed requests that identify the agent).
    - **Partners:** fraud-prevention firms Forter, Riskified, Sardine and Signifyd; payment providers Adyen, Checkout.com and Stripe.
    - **Not yet available:** spending limits and fully delegated (pre-approved) purchases.
    - **Rollout:** starting with ChatGPT Pro subscribers aged 18+ in the US with eligible US-issued cards.
  - Source: Introducing ChatGPT Wallet, OpenAI, 13 November 2026, https://openai.com/index/introducing-chatgpt-wallet/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C45. Google's Agent Payments Protocol (AP2, September 2025) records user authority as cryptographically signed "mandates", issued as verifiable credentials. An Intent Mandate captures what the user asked for, and a Cart Mandate locks the exact items and price the user approved.
  - Details: In human-present flows the user approves the cart directly. In human-not-present flows the user signs a detailed Intent Mandate upfront (price limits, timing) and the agent creates the Cart Mandate when conditions are met. AP2 is payment-method agnostic (cards, stablecoins, real-time bank transfers) and works as an extension of A2A and MCP. More than 60 partners include Mastercard, American Express, PayPal, Adyen, Coinbase, Etsy, Salesforce and ServiceNow. An A2A x402 extension covers crypto payments. The reference repository (google-agentic-commerce/AP2) is Apache-2.0 licensed, shows no tagged releases, and had about 3.3k stars on 16 Nov 2026.
  - Source: Announcing Agent Payments Protocol (AP2), Google Cloud Blog, 16 September 2025, https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol [type: company-blog]; AP2 repository, Google, read 16 November 2026, https://github.com/google-agentic-commerce/AP2 [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. Added the license and repository facts; the blog date was confirmed as 16 Sep 2025.

C46. The Universal Commerce Protocol (UCP) is an Apache-2.0 open standard for agent commerce, co-developed by Google, Shopify, Etsy, Wayfair, Target, Walmart, Amazon, Microsoft, Meta, Salesforce, Stripe and others. It covers catalog search, cart, checkout, account linking (OAuth 2.0) and order management, and uses AP2 for payments.
  - Details: It also defines lodging-booking and food-checkout capabilities. Lodging co-developers include Booking.com, Expedia Group, Marriott, Hilton, Amadeus and Trip.com; food co-developers include DoorDash, Uber Eats, Toast and Square. Transports are REST and JSON-RPC, with MCP and A2A supported. ucp.dev states no launch date or spec version. Shopify Engineering's "Building the Universal Commerce Protocol" is dated 11 January 2026. The GitHub specification repository has no tagged releases and had about 3.5k stars on 16 Nov 2026.
  - Source: Universal Commerce Protocol, UCP Authors, undated (read 16 Nov 2026), https://ucp.dev/ [type: spec]; Building the Universal Commerce Protocol, Shopify Engineering, 11 January 2026, https://shopify.engineering/ucp [type: company-blog]; Universal-Commerce-Protocol/ucp, read 16 November 2026, https://github.com/Universal-Commerce-Protocol/ucp [type: repo]
  - Confidence: medium (launch date inferred from the Shopify post). Volatile: yes. Relevance: useful.
  - Verified: confirmed. Added the Shopify post date and the repository facts; the spec version is still unstated.

C47. OpenAI's gpt-realtime (28 August 2025) is a single speech-to-speech model, with no separate speech-to-text and text-to-speech stages. Its launch made the Realtime API generally available.
  - Details: Benchmarks against the December 2024 model: Big Bench Audio 82.8% vs 65.6%; MultiChallenge audio 30.5% vs 20.6%; ComplexFuncBench audio 66.5% vs 49.7%. Prices per 1 million audio tokens: USD 32 input, USD 0.40 cached input, USD 64 output (20% below gpt-4o-realtime-preview). New API features: remote MCP servers, image input, SIP phone calling, reusable prompts and asynchronous function calling. New voices: Cedar and Marin. Customers shown include Zillow, T-Mobile, StubHub, Oscar Health and Lemonade.
  - Source: Introducing gpt-realtime and Realtime API updates for production voice agents, OpenAI, 28 August 2025, https://openai.com/index/introducing-gpt-realtime/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C48. gpt-realtime-2, OpenAI's most capable realtime voice model as of November 2026, adds configurable reasoning effort to speech-to-speech conversations with tool use.
  - Details: 128k-token context window and 32k max output. Takes text, audio and image input; produces text and audio. Prices per 1 million tokens:

    | Type | Input | Cached input | Output |
    |---|---|---|---|
    | Text | USD 4 | USD 0.40 | USD 24 |
    | Audio | USD 32 | USD 0.40 | USD 64 |
    | Image | USD 5 | USD 0.50 | not listed |

    GPT-Realtime-1.5 charges USD 16 per 1 million text output tokens. Higher reasoning effort raises latency and token use. No release date is shown; the page lists one snapshot (`gpt-realtime-2`) and a knowledge cutoff of 30 Sep 2024.
  - Source: GPT-Realtime-2 model page, OpenAI API docs, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/models/gpt-realtime-2 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C49. The OpenAI Realtime API offers two kinds of turn detection: `server_vad`, which ends a turn after a period of silence and is the default for speech-to-speech sessions, and `semantic_vad`, which uses a classifier on the user's words to judge whether they have finished. In speech-to-speech conversations either can automatically trigger a response and let the user's speech interrupt the agent.
  - Details: `server_vad` takes `threshold` (0–1), `prefix_padding_ms` and `silence_duration_ms`; the docs' example uses 0.5, 300 and 500 and does not state defaults. For `semantic_vad`, the guide describes `eagerness` values `low`, `high` and `auto` (the default, which it says is equivalent to medium). `create_response` and `interrupt_response` apply only to speech-to-speech conversations; in transcription sessions VAD only chunks audio. VAD can be turned off in speech-to-speech sessions. For the transcription models `gpt-live-transcribe` and `gpt-realtime-whisper`, the guide says to omit turn detection or set it to null and send `input_audio_buffer.commit` to end each turn. Events: `input_audio_buffer.speech_started` and `speech_stopped`.
  - Source: Realtime VAD guide, OpenAI API docs, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/guides/realtime-vad [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. Added that `server_vad` is the default for speech-to-speech sessions and that `create_response` and `interrupt_response` are conversation-only. The guide lists `low`, `high` and `auto`, with `medium` mentioned only as the meaning of `auto`. Its null-plus-commit recipe is stated for the transcription models, not as a general push-to-talk recipe.

C50. In a typical cascaded voice agent, about 1.2–1.3 s passes between the user finishing speaking and hearing a reply. Human conversation gaps are about 500 ms, and Daily's guide says users accept agents that reply within 1,500 ms.
  - Details: Example budget:

    | Stage | ms |
    |---|---|
    | Transcription and endpointing | 300 |
    | LLM time to first byte | 650 |
    | TTS time to first byte | 120 |
    | Sentence aggregation | 20 |
    | Mic, speaker, codec, network and jitter buffers | about 200 |
    | **Total** | **1,293** |

    The guide's prose says "about 1,200 ms", while its full table sums to 1,293 ms; the transport rows add up to 203 ms. Co-locating the models on one GPU cluster reached about 500 ms in a Pipecat demo. Pipecat's default VAD stop time is 0.8 s and start time 0.2 s. According to the guide, OpenAI's and Google's speech-to-speech models were in practice slower than a well-tuned cascade, weaker at tool calling and harder to manage context with, and a Realtime-API agent cost 3–5x as much as a GPT-4.1 cascade.
  - Source: Voice AI & Voice Agents: An Illustrated Primer, Daily (lead author Kwindla Hultman Kramer; Pipecat contributors), originally February 2025, updated June 2026, https://voiceaiandvoiceagents.com/ [type: other]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The table rows were re-added by hand, and the lead author was added from the guide's credits. The guide's visible text doesn't state his employer; that he leads Daily is my own knowledge.

C51. Handling barge-in correctly takes three things: every pipeline stage must be cancellable, client audio buffers must be flushed immediately, and the conversation context must be cut back to what the user actually heard before interrupting. The usual tool for the last step is word-level timestamps from text-to-speech.
  - Details: Spurious interruptions come from coughs, keyboard clicks and other noises, echo-cancellation failures and background speech. Mitigations: tune VAD start length and confidence, smooth volume levels, isolate the speaker. If an API returns audio faster than realtime, the client must stop playback and drop the queued audio. Push-to-talk removes the ambiguity but isn't possible on phone lines.
  - Source: Voice AI & Voice Agents: An Illustrated Primer, Daily (Pipecat maintainers), updated June 2026, https://voiceaiandvoiceagents.com/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C52. LiveKit's first end-of-turn model is a 135M-parameter text model (fine-tuned from SmolLM v2) that predicts from the transcript whether the user has finished speaking. It stretches or shortens the VAD silence timeout accordingly, and cut unintentional interruptions by 85% compared with VAD alone.
  - Details: Announced 20 Dec 2024. It reads a sliding window of the last four turns and runs in about 50 ms (it must run in real time on CPU). It wrongly signals "not finished" 3% of the time. At launch it was English-only. Because it works on text, it can't be used with speech-to-speech models, and it ignores intonation.
  - Source: Using a transformer to improve end of turn detection, LiveKit, 20 December 2024, https://livekit.com/blog/using-a-transformer-to-improve-end-of-turn-detection/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C53. Pipecat's Smart Turn v3.2 is an open-source, audio-native turn-detection model of about 8M parameters (Whisper Tiny base plus a linear classifier). It decides from raw audio, not transcripts, whether the speaker has finished.
  - Details: Input is 16 kHz mono PCM, up to 8 s, in 23 languages. An int8 CPU build is 8 MB and an fp32 GPU build 32 MB. Inference takes as little as about 10 ms on some CPUs, under 100 ms on most cloud instances, and about 65 ms on Pipecat Cloud. BSD-2-Clause license, about 1.7k stars (16 Nov 2026). Daily's guide cites turn decisions in about 250 ms after a pause.
  - Source: pipecat-ai/smart-turn, Daily/Pipecat, read 16 November 2026, https://github.com/pipecat-ai/smart-turn [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The README says "Whisper Tiny as a base" and doesn't say encoder-only, so I've worded the architecture that way.

C54. Deepgram's Flux (October 2025) fuses speech recognition and end-of-turn detection in one model and emits turn events that drive barge-in and speculative replies.
  - Details: Events: StartOfTurn (can trigger barge-in), EagerEndOfTurn (start drafting a reply), TurnResumed (cancel the draft), EndOfTurn. Parameters: `eot_threshold` (default 0.7), optional `eager_eot_threshold` (example range 0.3–0.5) and `eot_silence_threshold_ms` (default 5,000 ms, a fallback that forces the turn to end). EagerEndOfTurn arrives 150–250 ms before EndOfTurn, at the cost of 50–70% more LLM calls. EndOfTurn fires within 1.5 s 95% of the time (p90 about 1 s). Vendor claims: 200–600 ms lower reply latency and about 30% fewer false interruptions than separate VAD and endpointing, with accuracy matching Nova-3 Streaming. English at launch (the roadmap mentions going beyond English).
  - Source: Introducing Flux: conversational speech recognition, Deepgram, 1 October 2025, https://deepgram.com/learn/introducing-flux-conversational-speech-recognition [type: company-blog]
  - Confidence: high (vendor-reported). Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C55. LiveKit Agents is an Apache-2.0 Python framework for server-side realtime voice agents. It runs either a mix-and-match STT, LLM and TTS pipeline or a realtime speech-to-speech model.
  - Details: Features: a transformer turn-detection model (under a separate LiveKit Model License), SIP telephony, MCP tools "with one line of code", multi-agent hand-off with shared `userdata`, LiveKit Inference (one API to many models), and a pytest-based test framework that uses LLM judges. Latest release livekit-agents@1.8.12 (13 Nov 2026), which added an updated local turn detector ("v1-mini" with turn-length input), new providers, and delegation recovery for GPT-Live. About 15.3k stars (16 Nov 2026).
  - Source: livekit/agents (README and releases), LiveKit, read 16 November 2026, https://github.com/livekit/agents and https://github.com/livekit/agents/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The releases page shows "13 Nov" without a year. GitHub omits the year for dates in the current year, so I take it to be 2026 (an inference).

C56. Pipecat, maintained by Daily, is a BSD-2-Clause Python framework that builds voice agents as pipelines of processors. It connects many STT, LLM, TTS and speech-to-speech services over WebRTC, WebSocket and telephony transports.
  - Details:
    - **Transports:** Daily, LiveKit, SmallWebRTC and Vonage (WebRTC), WebSocket (server and FastAPI), WhatsApp and local; serializers for Twilio, Telnyx, Plivo, Exotel, Genesys and Vonage phone lines.
    - **Services:** about 25 STT, 26 LLM, 32 TTS and 7 speech-to-speech services (including OpenAI Realtime, Gemini Live and AWS Nova Sonic).
    - **Pipecat Flows:** structured, state-managed conversations.
    - **Latest release:** v1.16.0 (12 Nov 2026) added server-side turn tuning for Inworld Realtime (VAD threshold, silence duration) and Cartesia (silence-based finalization), speaker diarization across several STT services, and an option for Zoom STT to defer turn ends to Pipecat's VAD.
    - **Earlier releases:** v1.15.0 (29 Oct 2026) added a Zoom realtime voice-agent service that handles turn detection and barge-in itself, plus classifier-based turn-completion strategies.
    - About 17.3k stars (16 Nov 2026).
  - Source: pipecat-ai/pipecat (README and releases), Daily, read 16 November 2026, https://github.com/pipecat-ai/pipecat and https://github.com/pipecat-ai/pipecat/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected. The Zoom realtime service shipped in v1.15.0, not v1.16.0, and v1.16.0's turn tuning covers two providers (Inworld, Cartesia), not "several". Release years are inferred, as in C55. Checked https://github.com/pipecat-ai/pipecat/releases

C57. Zendesk prices its AI agents by outcome. Each plan includes an allowance of automated resolutions, extra resolutions can be pre-purchased, and resolutions are grouped into tiers by the value they deliver ("Pay for Value").
  - Details: Agents follow natural-language instructions and procedures, which the AI can generate by analysing past resolutions. They act through APIs, MCP and authorized tools, and are tested with simulations and A/B tests, with built-in QA. A standalone version runs alongside other help desks through Forethought by Zendesk, whose technology is being folded into the Zendesk platform (acquisition date not given). Customer stories claim 50–80% automation or resolution rates without stating methods: Hello Sugar 66% automation, TeamSystem 80%, Babbel 50%+ resolution, Action Property Management 80%. The page was last modified 10 Nov 2026 and gives no dollar prices.
  - Source: Zendesk AI agents product page, Zendesk, published 23 January 2025, modified 10 November 2026, https://www.zendesk.com/service/ai/ai-agents/ [type: company-blog]
  - Confidence: medium (marketing page). Volatile: yes. Relevance: useful.
  - Verified: corrected: procedures are generated from past resolutions (the page doesn't say "tickets"); added the named customer figures behind the 50–80% range.

C58. Decagon's agents run on Agent Operating Procedures (AOPs): natural-language instructions backed by code, written by CX teams, to which engineers add guardrails and integrations. At runtime the agent extracts intent from the conversation history, picks the matching AOP, and falls back to RAG when none matches.
  - Details: Safety layers: a supervisor model monitors live conversations; escalation intents cover high-risk topics; brand-voice rules constrain replies; Watchtower runs QA after conversations end. Testing includes large-scale simulations and live A/B experiments. Decagon now detects customers' own AI agents ("personal agents") and gives them a dedicated channel with permissions the business controls. It has also announced Voice 3 (no date shown). The AOP launch post, by the CEO on 8 Apr 2025, names refunds and identity verification as example AOP tasks. No customer metrics are given.
  - Source: Agent architecture module, Decagon, undated (read 16 Nov 2026), https://decagon.ai/modules/agent-architecture [type: docs]; AOP: the future of CX, Decagon, 8 April 2025, https://decagon.ai/blog/aop-the-future-of-cx [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes |
|---|---|---|---|---|---|---|
| LiveKit Agents | https://github.com/livekit/agents | Python framework for realtime voice/multimodal agents (pipeline or realtime model), SIP, MCP, hand-offs, pytest evals | livekit-agents@1.8.12, 13 Nov 2026 (year inferred; GitHub omits current year) | Apache-2.0 (turn-detector models: LiveKit Model License) | ~15.3k, 16 Nov 2026 | Transformer end-of-turn model; LiveKit Inference gateway; GPT-Live support via LiveKit Inference since 1.8.8 |
| Pipecat | https://github.com/pipecat-ai/pipecat | Python framework for voice agents as pipelines of processors; many STT/LLM/TTS/S2S services and telephony serializers | v1.16.0, 12 Nov 2026 (year inferred) | BSD-2-Clause | ~17.3k, 16 Nov 2026 | Maintained by Daily; Pipecat Flows for structured state; alpha LLMWithBackend (v1.13.0) |
| Smart Turn | https://github.com/pipecat-ai/smart-turn | Audio-native turn-detection model (~8M params, Whisper Tiny base + linear classifier), 23 languages | v3.2, date not shown | BSD-2-Clause | ~1.7k, 16 Nov 2026 | CPU int8 8 MB; ~10–100 ms inference |
| τ-bench (tau2-bench repo) | https://github.com/sierra-research/tau2-bench | Benchmark for tool-agent-user interaction: airline, retail, telecom, banking_knowledge, intake; text and full-duplex voice; 6 languages | 2.0.0, 19 Oct 2026 (CHANGELOG); scores not comparable with 1.x | MIT | ~2.5k, 16 Nov 2026 | Leaderboard taubench.com; pass^k reliability metric; old sierra-research/tau-bench repo (~1.5k stars) points here |
| Agentic Commerce Protocol (ACP) | https://github.com/agentic-commerce-protocol/agentic-commerce-protocol | Open spec for agent checkout (Agentic Checkout API, Delegate Payment) | spec 2026-04-17 ("Latest Stable"); no GitHub releases | Apache-2.0 | ~1.6k, 16 Nov 2026 | Maintained by OpenAI and Stripe; beta; powers ChatGPT Instant Checkout |
| Universal Commerce Protocol (UCP) | https://ucp.dev/ ; https://github.com/Universal-Commerce-Protocol/ucp | Open standard for catalog, cart, checkout, identity linking, orders, lodging, food | version not stated; Shopify Engineering launch post 11 Jan 2026 | Apache-2.0 | ~3.5k, 16 Nov 2026 | Co-developed by Google, Shopify, major retailers; uses AP2 |
| Agent Payments Protocol (AP2) | https://github.com/google-agentic-commerce/AP2 (linked as goo.gle/ap2 from the Google Cloud blog) | Protocol for agent-led payments using signed mandates | announced 16 Sep 2025; no releases or version shown in repo | Apache-2.0 | ~3.3k, 16 Nov 2026 | Extension of A2A and MCP; x402 crypto extension |
| OpenAI Realtime API (gpt-realtime-2) | https://developers.openai.com/api/docs/models/gpt-realtime-2 | Speech-to-speech model with reasoning effort and tools; WebRTC/WebSocket/SIP | gpt-realtime-2 (date not shown; read 16 Nov 2026) | proprietary | n/a | Audio USD 32/64 per 1M in/out; server_vad (default) and semantic_vad |
| Deepgram Flux | https://deepgram.com/learn/introducing-flux-conversational-speech-recognition | Streaming STT with fused end-of-turn detection | launched 1 Oct 2025 | proprietary | n/a | EagerEndOfTurn/TurnResumed for speculative replies |
| Fin AI Agent (formerly Intercom) | https://fin.ai/ | Customer-service agent on in-house Apex models; Procedures; chat, email, voice | Apex 2.0 / Apex Flash 2.0 (in-house move dated 2026 on About page) | proprietary | n/a | USD 0.99 per outcome; now part of Salesforce AI Labs (Sep 2026) |
| Sierra | https://sierra.ai/ | Enterprise customer-agent platform; constellation of 15+ models; voice; Voice Sims (Agent Studio not checked) | n/a | proprietary | n/a | Outcome-based pricing; author of τ-bench |
| Decagon | https://decagon.ai/ | Customer-service agent platform built on AOPs; Watchtower QA; Voice 3 | Voice 3 (date not shown) | proprietary | n/a | Detects customers' personal agents |
| Salesforce Agentforce | https://www.salesforce.com/agentforce/pricing/ | CRM-native agent platform; Help Agent; Agent Script | n/a | proprietary | n/a | Flex Credits 20/action; USD 2 per conversation or per Help Agent resolution |
| Zendesk AI agents | https://www.zendesk.com/service/ai/ai-agents/ | Help-desk-native agents with procedures and actions (APIs, MCP) | page modified 10 Nov 2026 | proprietary | n/a | Outcome-based resolution allowances; Forethought standalone |

## Case studies

**Klarna AI assistant (fintech, customer service chat)**
- What it does: Answers customer-service chats on payments, refunds and disputes in 23 markets and 35+ languages, with a live-agent option.
- Architecture: Powered by OpenAI models (press release). Per LangChain, a controllable multi-agent system on LangGraph routes requests across tasks, with prompts tailored to scenarios, traced and tested in LangSmith. No public detail on tools, retrieval or guardrails.
- Evaluation: Test-driven development on critical use cases, with step-level traces and LLM-based evals (LangChain).
- Reported numbers, all company-reported:
  - Feb 2024: 2.3 million conversations in month one, two-thirds of chats, the work of 700 agents, resolution in under 2 minutes vs 11, repeat inquiries down 25%, USD 40 million projected profit gain.
  - Feb 2025 (vendor story): 85 million platform users, 80% faster resolution.
  - Q3 2025 release (18 Nov 2025): customer-service and operations cost USD 50 million (adjusted) vs USD 42 million a year earlier. The "853+ agents" and "about USD 60 million saved" figures come only from news reports of the call [secondary; see Dropped C4].
- Lessons and failures: news reports [secondary; see Dropped C3] say that in May 2025 Klarna guaranteed a human option and hired flexible remote agents, an "Uber type" setup. A Forrester analyst said customers complained of generic answers on complex, nuanced cases. CX Dive also says representatives with institutional knowledge had been let go. The claim that the CEO said the cost focus had gone too far and quality suffered was not found in any source read here and is unverified. The headline FTE figure says nothing about the hard tail of cases.
- Date: Feb 2024 to Nov 2025. URLs: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ ; https://www.langchain.com/blog/customers-klarna ; https://s205.q4cdn.com/644747736/files/doc_financials/2025/q3/Q3-2025-Earnings-Release.pdf ; https://www.customerexperiencedive.com/news/klarna-says-ai-agent-work-853-employees/805987/

**DoorDash Dasher support chatbot (RAG + LLM Guardrail + LLM Judge)** [secondary throughout; primary post HTTP 403; see Dropped C5–C7]
- What it does: Answers Dasher (driver) support questions in chat, replacing pre-built flows.
- Architecture: Conversation summary, then retrieval of similar resolved cases and their KB articles, then the prompt. A two-tier guardrail (semantic-similarity check, then an LLM evaluator) gates every response; failures are regenerated or sent to a human.
- Evaluation: An offline LLM Judge over five aspects, calibrated by human sampling. Promptfoo regression suites block prompt changes that fail.
- Reported numbers (company, via ZenML): hallucinations down 90%, compliance issues down 99%, thousands of Dashers served daily. No baselines.
- Lessons: Most quality came from fixing the knowledge base and retrieval. The guardrail's latency cost was judged acceptable because few responses fail.
- Date: 2024 (exact date unverified). URL: https://careersatdoordash.com/blog/large-language-modules-based-dasher-support-automation/ (HTTP 403; read via ZenML summary)

**DoorDash Dasher voice self-service (AWS)**
- What it does: Answers routine Dasher phone questions (app troubleshooting, sign-up, payments) in a voice self-service flow.
- Architecture: Amazon Connect and Lex phone menu, Bedrock with Claude 3 Haiku, and Knowledge Bases RAG over the public help center. No PII goes to the LLM. Hand-off to live agents when needed.
- Evaluation: A SageMaker framework scores answers semantically against ground truth, at thousands of tests per hour (50x the previous capacity).
- Reported numbers (AWS): latency of 2.5 s or less; hundreds of thousands of calls a day; thousands fewer escalations a day; ready for production A/B testing in 8 weeks.
- Lessons: Claude 3 Haiku was picked for accuracy and speed in voice, and Claude for hallucination mitigation, prompt-injection resistance and abusive-language detection. Next step is taking actions through logistics workflows.
- Date: test early 2024; page undated. URL: https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/

**DoorDash support-chatbot simulation and evaluation flywheel** [secondary; primary post HTTP 403; see Dropped C9]
- What it does: Tests support-bot changes before release.
- Architecture: LLM customer simulator seeded from historical transcripts; mocked backend APIs (order lookup, refunds); LLM-as-judge calibrated to human labels; binary hallucination metric.
- Reported numbers: context-engineering changes cut hallucinations about 90% before deployment (DoorDash via InfoQ).
- Lessons: Dumping raw events and logs into context caused misread fields and invalid policy suggestions. A structured case-state layer fixed it.
- Date: early 2026 (InfoQ 13 Mar 2026). URL: https://www.infoq.com/news/2026/03/doordash-llm-chatbot-simulator/

**Ask DoorDash (consumer ordering assistant)** [secondary throughout; primary posts HTTP 403; see Dropped C10–C13]
- What it does: Restaurant discovery, meal planning and grocery-cart building in natural language.
- Architecture:
  - Assistant Runtime with an orchestrator and domain agents.
  - Shared MCP tool layer over catalog, recommendations, cart, checkout, order history and memory.
  - Three memory types.
  - Deterministic updates to versioned artifacts.
  - Batch-precomputed reorder lists.
  - Google ADK, A2A and turn pinning are not mentioned in the InfoQ article or the ZenML summary that were read; unverified.
- Evaluation:
  - Binary rubric with an eligibility step.
  - Transcript builder over OpenTelemetry traces in ClickHouse.
  - LLM user simulator and recorded tool fixtures.
  - 50 scenarios × 8 trials.
  - Judge tuned with GEPA against human labels.
  - Same rubric online for more than 2,000 sessions a day.
- Reported numbers (DoorDash via InfoQ/ZenML):
  - Quality: quality score +8 points; regression runs from more than 6 hours to about 20 minutes.
  - Latency: latency down 35% after a model migration; reorder latency from about 16 s to about 2 s.
  - Business: reorder order rate +34%; memory-driven checkout conversion +24% and basket size +17%.
- Lessons: Many flagged failures were harness bugs. Simple edits should skip the LLM. A shared platform made new agents about 10x faster to add.
- Date: Jun to Oct 2026. URLs: https://www.infoq.com/news/2026/07/doordash-ai-ask-assistant/ ; https://www.infoq.com/news/2026/10/doordash-ai-grocery-reorder/ ; https://careersatdoordash.com/blog/building-ask-doordash-part-three-evaluation/

**Shopify Sidekick (merchant assistant)**
- What it does: Lets merchants manage their store in natural language, for example building customer segments or filling SEO fields.
- Architecture: A single agentic loop with tools. Just-in-time instructions are returned with tool results instead of growing the system prompt. Shopify advises against multi-agent designs early on.
- Evaluation: Ground Truth Sets from real conversations, labelled by at least three experts. LLM judges calibrated to a kappa of 0.61 (humans 0.69). An LLM merchant simulator. GRPO training with gated rewards.
- Reported numbers (Shopify): syntax validity about 93% → 99%; judge correlation 0.66 → 0.75.
- Lessons and failures: Tool sprawl past 20–50 tools. Reward hacking: opting out of hard tasks, catch-all tag filters, hallucinated IDs.
- Date: Aug 2025. URL: https://shopify.engineering/building-production-ready-agentic-systems

**Shopify Flow agent inside Sidekick**
- What it does: Turns a merchant's request into a Shopify Flow automation.
- Architecture: Fine-tuned Qwen3-32B tool-calling agent, trained on synthetic multi-turn trajectories. The model writes Python, which round-trips to Flow's JSON format.
- Evaluation: 300-example benchmark (LLM judge for semantics, programmatic syntax checks), then a 1% traffic test, then a weekly retraining loop with an LLM judge.
- Reported numbers (Shopify): 2.2x faster and 68% cheaper than the frontier model it replaced; online activation 35% lower at first despite offline parity.
- Lessons: Benchmarks aren't ground truth, and small formatting differences between training and serving hurt accuracy.
- Date: Apr 2026. URL: https://shopify.engineering/fine-tuning-agent-shopify-flow

**Fin (formerly Intercom) AI Agent**
- What it does: Resolves customer-service conversations across chat, email, voice, WhatsApp, SMS and Slack. Procedures can update accounts and process payments and refunds.
- Architecture:
  - Models: in-house Apex models; Apex Flash for voice.
  - RAG: query rewriting, top-40 embedding retrieval, an in-house ModernBERT reranker, then a token budget before generation.
  - Escalation: a multi-task ModernBERT router that handles about 90% of traffic, with an LLM fallback.
- Evaluation: Offline benchmarks plus large online A/B tests on resolution rate (1.5 million conversations for the reranker), with p-values reported.
- Reported numbers (Fin): 76% average resolution across 12,000+ customers; more than 2 million resolutions a week; ARR above USD 400 million; reranking cost down 80%; escalation detection 0.5 s faster.
- Lessons: Small domain-tuned encoders can beat commercial rerankers and LLM routers on latency and cost. "Resolution" means no further help was requested, and that definition also drives billing.
- Corporate: renamed Fin (2026; the month is unverified); acquired by Salesforce (agreed 15 Jun 2026, completed 10 Sep 2026, about USD 3.6 billion), now within Salesforce AI Labs.
- URLs: https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/ ; https://fin.ai/research/to-escalate-or-not-to-escalate-that-is-the-question/ ; https://fin.ai/pricing ; https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin

**Salesforce Agentforce on help.salesforce.com ("Customer Zero")**
- What it does: Answers Salesforce customers' support questions on the help site and by phone in 7 languages.
- Architecture: Agentforce on Salesforce's own platform; the claim that it is grounded in customer and product-usage data was not checked. Human hand-off on request or on signs of frustration, passing context. Public detail on internals is limited.
- Evaluation: Scorecards for resolution, customer-confirmed resolution, abandons, CSAT, hand-offs and immediate customer-initiated hand-offs. Daily transcript reviews early on, and engineers review weak answers.
- Reported numbers (Salesforce; VentureBeat interview): more than 1 million conversations and about 84–85% resolution by July 2025 (45,000 a week); later 5 million+ conversations with more than 63% resolved instantly; hand-off rate about 1% at first, then about 5%; support case volume down 5%; 500 engineers moved to other work.
- Lessons: Hiding humans hurt satisfaction. Hard prohibitions blocked legitimate questions. Stale content degraded answers. Empathy had to be designed in.
- Date: Oct 2024 to Dec 2025. URLs: https://www.salesforce.com/news/stories/ai-agent-customer-service-salesforce-learnings/ ; https://www.salesforce.com/blog/7-support-metrics-agentforce/ ; https://www.salesforce.com/agentforce/use-cases/customer-zero/

**Sierra (enterprise customer-agent platform)**
- What it does: Builds branded customer agents for chat and voice for large consumer companies.
- Architecture: A constellation of 15+ models chosen per task; supervisors enforcing guardrails and policies; failover across model providers; per-task fine-tunes.
- Evaluation: τ-bench, τ²-bench, τ³-bench and τ-voice (pass^k, final-state checks); Voice Sims run in CI/CD and gate releases.
- Reported numbers: on τ-voice, the voice frontier rose from 30% to 67% (Apr 2026) vs about 85% for text. Company finances are secondary-only: a USD 950 million round at USD 15 billion+ in May 2026 is reported by the press but was not verified here.
- Lessons: Measure time to first audio by stage. Confirm uncertain entities instead of guessing. Price on outcomes.
- Date: Dec 2024 to Sep 2026. URLs: https://sierra.ai/blog/constellation-of-models ; https://sierra.ai/blog/tau-voice-benchmarking-real-time-voice-agents-on-real-world-tasks ; https://sierra.ai/blog/what-is-voice-ai ; https://sierra.ai/blog/voice-sims-test-agents-in-real-world-conditions-before-they-talk-to-your-customers

**Decagon**
- What it does: Customer-service agents for chat, voice and email, built from AOPs.
- Architecture: Intent extraction, then AOP selection, then a RAG fallback; a supervisor model on live traffic; escalation intents; brand-voice rules; detection of customers' "personal agents".
- Evaluation: Simulations, Watchtower post-conversation QA, A/B experiments, versioning.
- Reported numbers: none on the pages read.
- Lessons: CX teams own the procedures and engineers own the tools and guardrails, but new integrations still need developers (third-party view, not checked).
- Date: Apr 2025 to 2026. URLs: https://decagon.ai/blog/aop-the-future-of-cx ; https://decagon.ai/modules/agent-architecture

**Zendesk AI agents**
- What it does: Help-desk-native AI agents across messaging, email and voice; standalone through Forethought.
- Architecture: Natural-language procedures, actions via APIs and MCP, knowledge and procedures generated from past resolutions.
- Evaluation: Simulated tests, A/B tests and built-in QA.
- Reported numbers: vendor case figures of 50–80% automation, with no stated method.
- Lessons: Outcome-based allowances, with resolutions tiered by value.
- Date: page modified Nov 2026. URL: https://www.zendesk.com/service/ai/ai-agents/

**Airbnb customer support (Automation Platform v2 and Agent-in-the-Loop)**
- What it does: LLM applications for support, including an assistant that suggests replies to human agents.
- Architecture:
  - Platform: chain-of-thought tool loop over existing workflows, context loaders and parallel guardrails, with deterministic workflows kept for claims and sensitive data.
  - Agent-in-the-loop models: E5-Mistral-7B retriever, FLAN-T5 ranker and Mixtral-style 8x7B generator (SFT, then ORPO).
- Evaluation: Point-in-time context for offline evaluation. Live agent feedback (preferences, adoption, knowledge relevance, missing knowledge) feeds retraining.
- Reported numbers (Airbnb paper): retraining from months to weeks; recall@75 +11.7%; precision@8 +14.8%; helpfulness +8.4%; adoption +4.5% (40 agents, 5,000+ cases).
- Lessons: LLMs were judged too immature for full reliance at Airbnb's scale, hence the hybrid design.
- Date: Oct 2024 and Oct 2025. URLs: https://medium.com/airbnb-engineering/automation-platform-v2-improving-conversational-ai-at-airbnb-d86c9386e0cb ; https://arxiv.org/abs/2510.06674

**Uber Eats Cart Assistant, plus Uber's agent security**
- What it does: Builds a draft grocery cart from text or a photo; the shopper edits it and places the order.
- Architecture: State graph with a planner, per-item parallel retrieval, an LLM relevance rubric, deterministic price and eligibility optimization, LLM quantity reasoning followed by arithmetic, and guardrails inside the graph (including prompt-injection and faithfulness checks).
- Evaluation: Eval-driven development with deterministic checks and a calibrated multimodal LLM judge; step-level traces diagnose regressions, and the judge rubric itself is sometimes refined.
- Reported numbers: none published.
- Lessons: Narrow structured LLM calls are easier to debug than one large prompt, and the evaluator itself can be wrong. Uber's security post adds that restricting agents to explicit intents was the strongest mitigation, using an AI Registry and runtime Agent Guard.
- Date: Jun and Nov 2026. URLs: https://www.uber.com/us/en/blog/uber-cart-assistant/ ; https://www.uber.com/us/en/blog/securing-ai-agents/

**Lyft customer care (Claude)**
- What it does: A support assistant for riders and drivers covering onboarding, charge disputes and ride issues.
- Architecture: Claude Platform. Safety, complex disputes and cases needing empathy go to humans with AI summaries.
- Evaluation: Not described.
- Reported numbers (Anthropic case study): resolution time down more than 87%; decision accuracy up more than 30%.
- Lessons: Savings were reinvested in upskilling human agents.
- Date: undated (page © 2026). URL: https://claude.com/customers/lyft

**Amazon Rufus, now Alexa for Shopping**
- What it does: A conversational shopping assistant; since 2026 it also does agentic tasks (Price Alerts, Auto-Buy, gift lists, Subscribe & Save changes).
- Architecture: An LLM plus a query-planner model for classification and retrieval. Served on Inferentia2 and Trainium with speculative (Medusa-style) parallel decoding, Triton and NxDI.
- Evaluation: Not described publicly.
- Reported numbers (Amazon): 2x faster generation and 50% lower cost at Prime Day 2024 scale; 250 million users in 2025 and 60% higher purchase completion; after the 2026 merger, 400 million+ customers in 12 months, interactions up 570%, and US users spending 40%+ more per order than non-users.
- Lessons: At e-commerce scale, inference engineering (custom chips, speculative decoding) is part of the product.
- Date: May 2025 to Oct 2026. URLs: https://aws.amazon.com/blogs/machine-learning/how-rufus-doubled-their-inference-speed-and-handled-prime-day-traffic-with-aws-ai-chips-and-parallel-decoding/ ; https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/default.aspx

**OpenAI Instant Checkout, ACP and ChatGPT Wallet (agentic commerce payment rails)**
- What it does: Lets users buy from merchants inside ChatGPT.
- Architecture:
  - Instant Checkout: ChatGPT sends ACP checkout calls to the merchant, which stays merchant of record. A delegated payment token is limited to one amount and one merchant.
  - Wallet: network tokenization, with biometric approval and an authorization record for every purchase. Merchants accept signed Web Bot Auth requests, and fraud partners score risk.
- Evaluation: Not described.
- Reported numbers: none. The ACP spec is at 2026-04-17.
- Lessons: Agents should never hold raw card data; each purchase needs an explicit, auditable user approval. Delegated autonomous purchases are still not offered.
- Date: Sep 2025 to Nov 2026. URLs: https://openai.com/index/buy-it-in-chatgpt/ ; https://openai.com/index/introducing-chatgpt-wallet/ ; https://github.com/agentic-commerce-protocol/agentic-commerce-protocol

**Air Canada chatbot (failure case)** [primary decision not opened; see Dropped C59]
- What it did: The website chatbot told a grieving passenger he could buy a full-price ticket and claim a bereavement fare refund within 90 days afterwards, which contradicted the airline's policy page.
- Outcome: The tribunal held the airline liable for negligent misrepresentation and ordered it to pay the fare difference plus interest and fees. It rejected the argument that the chatbot was a separate legal entity responsible for its own words.
- Lesson: Answers about policy and money must be grounded in, and checked against, the authoritative policy source. The company owns every statement its agent makes.
- Date: decision 14 Feb 2024. URL: https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html (HTTP 403; facts consistent with Wikipedia's article on the case)

## Interview questions

1. **Klarna's assistant did the work of 700 agents in 2024, yet in 2025 Klarna re-promised customers a human (news reports). What went wrong, and what would you design differently?** (easy)
   - Optimizing for speed and cost left the hard tail of cases poorly served: nuanced disputes and complex questions got generic answers (a Forrester analyst's account, via CX Dive).
   - Design changes:
     - Always keep a visible human path.
     - Use explicit escalation triggers.
     - Measure CSAT and repeat-contact rate by intent, not only overall.
     - Staff for the residual hard cases, for example with a flexible pool.
     - Track total service cost, which rose in Q3 2025 (USD 50 million vs 42 million adjusted, per Klarna's release) despite the AI savings.
2. **A vendor says its agent has 80% resolution. What do you ask before believing it?** (medium)
   - How is a resolution defined? Fin: no further help requested after the last answer. Salesforce separates no-hand-off from customer-confirmed.
   - Are abandons counted? What is the repeat-contact rate within 7 days?
   - How do customer-initiated hand-offs compare with failure hand-offs?
   - Is there a sampled human audit, and how does CSAT compare between resolved and escalated conversations?
   - Over what time window, and which channels and intents?
   - Under outcome-based pricing the vendor gains from a loose definition.
3. **Design the escalation policy for a food-delivery support agent.** (medium)
   - Triggers:
     - explicit requests in natural language (now the main path, per Fin);
     - frustration or profanity;
     - business guidelines (food safety, harassment, payment disputes above a cap);
     - low confidence, or the same problem repeated after two attempts.
   - Output a three-way decision (escalate, offer, continue) with a reason.
   - Implementation: a fast classifier with an LLM fallback, as Fin does (97.4% offline decision accuracy, escalation detected 0.5 s faster), versus an LLM-only router.
   - Hand off with a summary so the customer doesn't repeat themselves.
   - Monitor the hand-off rate as a band, not a minimum (Salesforce: 1% was bad, about 5% was healthier).
4. **Explain DoorDash's two-tier guardrail. Why two tiers, and what does it cost?** (medium) [the DoorDash figures are secondary; see Dropped C6]
   - Tier 1 is a cheap similarity check of the response against KB segments; tier 2 is an LLM evaluator that runs only on flagged responses.
   - A failed response is retried or sent to a human.
   - The trade-off is extra latency and LLM cost for flagged cases, versus hallucination and compliance risk (reported −90% and −99%).
   - Alternatives: Sierra-style supervisors; Uber-style deterministic and LLM checks inside the workflow graph; Airbnb's guardrails running in parallel with the LLM.
5. **What is pass^k, and why does it matter more than pass@1 for a refund agent?** (medium)
   - pass^k is the probability that all k independent tries at the same task succeed, estimated per task as C(c,k)/C(n,k) and averaged.
   - Example: a per-try success rate of 0.75 gives pass^4 ≈ 0.32; from 8 runs with 6 successes, the estimate of pass^4 is 15/70 ≈ 0.21.
   - Customers repeat the same requests, so consistency matters. τ-bench found pass^8 below 25% in retail, even for gpt-4o.
6. **How would you let the agent issue refunds safely?** (hard)
   - The LLM only gathers facts and identifies intent.
   - A deterministic policy service decides eligibility and amount: order status, missing items, time window, caps such as at most the order value, and auto-approve limits.
   - Fraud and abuse signals feed the decision: refund frequency, account age, device, photo evidence.
   - Above the threshold, a human approves.
   - Other controls:
     - The user confirms before the refund executes.
     - An idempotency key per order and item prevents double refunds.
     - Tools are scoped to the authenticated user's orders.
     - Nothing in the chat can change policy, which resists prompt injection.
     - Every refund is logged for audit.
   - Test with a mocked refund API in simulation (as DoorDash reportedly does) and track pass^k.
   - Only quote policy retrieved from the source, because the company is liable for what the agent says (Air Canada).
7. **Walk through a voice agent's latency budget and how you would get it under about 1 s.** (hard)
   - Typical cascade: STT plus endpointing 300 ms, LLM time to first byte 650 ms, TTS time to first byte 120 ms, transport about 200 ms, about 1.3 s in total.
   - Levers:
     - faster end-of-turn detection: semantic VAD or a turn model (LiveKit's runs in about 50 ms; Smart Turn decides about 250 ms after a pause), instead of the 0.8 s silence default;
     - speculative generation on an eager end-of-turn signal (Flux: 150–250 ms earlier, but 50–70% more LLM calls);
     - a smaller or faster model, or speech-to-speech, plus prompt caching;
     - streaming TTS sentence by sentence;
     - co-locating models (about 500 ms demo) and choosing the region near the phone carrier;
     - short spoken acknowledgements while tools run.
   - Measure time to first audio at p95, by stage.
8. **Cascaded pipeline or speech-to-speech for a phone support line?** (medium)
   - Cascaded wins on control, transcripts for compliance and evals, cost (speech-to-speech ran 3–5x higher in Daily's comparison), and historically stronger tool calling.
   - Speech-to-speech wins on prosody, handling of interruptions and code-switching, and can in principle be lower latency, though Daily found today's models slower than a tuned cascade in practice.
   - Evidence: τ-voice shows speech-to-speech rising from 30% to 67% task success vs about 85% for text.
   - Options: hybrids such as a speech-to-speech front end that delegates to a backend LLM for tools (Pipecat's alpha LLMWithBackend), or cascaded with a fast model; gpt-realtime-2's reasoning effort trades latency for accuracy.
   - Decide with your own τ-voice-style evaluation on your own tasks.
9. **How would you build an offline evaluation harness for an agent that calls backend tools?** (hard)
   - Scenarios mined from real transcripts.
   - An LLM user simulator with a goal and reaction rules.
   - Recorded or mocked tool fixtures so runs are reproducible.
   - Binary rubric criteria with an eligibility step.
   - Judges calibrated against human labels (Cohen's kappa against human–human agreement).
   - Several trials per scenario (DoorDash reportedly uses 8 [secondary]) to measure reliability.
   - A transcript builder from traces, gating in CI, and the same rubric online.
   - Expect harness bugs, and confirm with online A/B tests, because offline parity can hide online regressions (Shopify Flow: −35% activation).
10. **What does outcome-based pricing change for the engineering team?** (medium)
    - The definition of a resolution becomes a contract term, so instrumentation and audits matter.
    - Vendors gain from more "resolutions" and fewer escalations, which creates a temptation to game the metric or discourage escalation.
    - Compare pricing models: Agentforce Flex Credits cost 20 credits (about USD 0.10) per action, versus USD 2 per resolution, so the cheaper option depends on actions per conversation and resolution rate.
    - Watch the cost per resolution after model changes (Fin's router cut it about 3%).

## Common misconceptions

- **Mistake:** A lower hand-off rate is always better.
  - **Correction:** Salesforce's help-site agent started at about 1% hand-offs, but transcripts showed customers stuck in loops. After humans were made easier to reach, the rate rose to about 5% and satisfaction improved. Treat hand-off rate as a band to manage, and split customer-initiated hand-offs from failure hand-offs.
  - **Source:** VentureBeat, 18 Jul 2025; Salesforce blog, 11 Dec 2025.
- **Mistake:** Klarna proved AI can replace a support team, or else Klarna abandoned AI.
  - **Correction:** Neither. A Klarna spokesperson said in May 2025 that the assistant handles about two-thirds of inquiries, and Klarna keeps investing in it. But news reports say that in May 2025 Klarna guaranteed a human option and hired flexible human agents [secondary]. Klarna's own Q3 2025 release shows customer-service and operations cost still rising year over year (USD 50 million vs 42 million, adjusted).
  - **Source:** CX Dive, 20 Nov 2025; Klarna Q3 2025 earnings release; Klarna press release, 27 Feb 2024.
- **Mistake:** Vendor resolution rates can be compared directly.
  - **Correction:** Definitions differ. Fin counts a resolution when no further help is requested after its last answer. Salesforce separates resolutions (no hand-off) from customer-confirmed resolutions. Salesforce's own figures moved from "in the 85% range" (Jul 2025 story; VentureBeat reported 84%) to over 63% (later, cumulative, Customer Zero page).
  - **Source:** fin.ai/pricing; Salesforce blog, 11 Dec 2025; Salesforce Customer Zero page.
- **Mistake:** More knowledge content, or more context, gives better answers.
  - **Correction:** Salesforce improved answers by removing content unused for a year; one bad answer had cited 2018 release notes. DoorDash reportedly found that raw events and logs in the context caused hallucinations, and fixed it with a structured case-state layer [secondary].
  - **Source:** Salesforce, 24 Jul 2025; InfoQ on DoorDash, 13 Mar 2026.
- **Mistake:** Strict prohibitions in the prompt make an agent safe.
  - **Correction:** Salesforce's ban on discussing competitors blocked legitimate questions about integrating with Microsoft Teams, so it moved to coaching. Enforce hard rules in code and tool permissions instead; Uber found that explicit intents and constraints were the most effective control.
  - **Source:** Salesforce, 24 Jul 2025; VentureBeat, 18 Jul 2025; Uber Engineering, 6 Nov 2026.
- **Mistake:** Speech-to-speech models are always faster and better than a cascaded pipeline.
  - **Correction:** Daily's guide reports that, in practice, OpenAI's and Google's speech-to-speech models were slower than a tuned cascade, weaker at tool calling and 3–5x costlier. On τ-voice, the best voice agent (67%) still trails text agents (about 85%).
  - **Source:** voiceaiandvoiceagents.com (updated Jun 2026); Sierra τ-voice, 1 May 2026.
- **Mistake:** A silence timeout is good enough for turn-taking.
  - **Correction:** A fixed silence timeout either cuts people off or makes conversation feel stilted. Purpose-built options exist: turn models (LiveKit's cut unintended interruptions 85%), audio-native Smart Turn, semantic VAD, and speech recognition with built-in end-of-turn detection (Flux, about 30% fewer false interruptions, vendor-reported).
  - **Source:** LiveKit, 20 Dec 2024; OpenAI VAD docs; Deepgram, 1 Oct 2025.
- **Mistake:** If the offline evaluation shows parity, ship it.
  - **Correction:** Shopify's fine-tuned Flow agent matched the frontier model offline but produced 35% fewer activated workflows at 1% of traffic.
  - **Source:** Shopify Engineering, Apr 2026.
- **Mistake:** An LLM judge works out of the box.
  - **Correction:** Shopify's judge started at a kappa of 0.02 against human labels and needed iteration to reach 0.61, near the human–human 0.69. DoorDash reportedly found that a meaningful share of flagged failures were bugs in the harness itself [secondary].
  - **Source:** Shopify Engineering, 26 Aug 2025; DoorDash evaluation post, Jun 2026, via ZenML [secondary].
- **Mistake:** Start with many tools and a multi-agent architecture.
  - **Correction:** Shopify saw boundaries blur past about 20–50 tools and advises avoiding multi-agent designs early. DoorDash reportedly adopted an orchestrator with domain agents only alongside a shared platform and evaluation harness [secondary].
  - **Source:** Shopify Engineering, 26 Aug 2025; InfoQ, 13 Jul 2026.
- **Mistake:** Let the LLM do every step of a commerce flow.
  - **Correction:** Uber's Cart Assistant keeps pricing, eligibility, quantity arithmetic and cart assembly deterministic. DoorDash reportedly precomputes reorder lists and skips the LLM for simple edits, cutting latency from about 16 s to about 2 s [secondary].
  - **Source:** Uber Engineering, 16 Jun 2026; InfoQ, 30 Oct 2026.
- **Mistake:** A company isn't bound by what its chatbot says.
  - **Correction:** In Moffatt v. Air Canada (2024), the airline was held liable for its chatbot's wrong bereavement-fare answer.
  - **Source:** 2024 BCCRT 149 (decision page HTTP 403; consistent with Wikipedia's article on the case).

## What changed recently

- **Voice models (Aug 2025 to 2026).** The Realtime API became generally available with gpt-realtime (28 Aug 2025). The line has since moved through GPT-Realtime-1.5 to gpt-realtime-2, which has configurable reasoning effort. xAI's reasoning voice model took the top τ-voice score in April 2026 (67%).
- **Voice benchmarks (2025–2026).** τ²-bench (Jun 2025) added dual control. τ³-bench (18 Mar 2026) added full-duplex voice and banking. The τ-voice paper (14 Mar 2026) and blog (1 May 2026) quantified the gap between voice and text agents. τ-bench 2.0.0 (19 Oct 2026) added 6-language text and voice sets, switched the default simulated user to gpt-5.5, and changed scoring so 2.0 scores aren't comparable with 1.x.
- **Turn detection (Dec 2024 to 2026).** It moved from silence timeouts to text-based turn models (LiveKit, Dec 2024), audio-native models (Smart Turn v3.x), speech recognition with built-in end-of-turn detection (Deepgram Flux, Oct 2025) and server-side semantic VAD. Frameworks now ship this by default: LiveKit Agents 1.8.12 and Pipecat 1.16.0, both from November 2026. In October 2026 Pipecat added an alpha front-end/back-end delegation pattern, and LiveKit added GPT-Live, a model its notes describe as delegating to a backend (see V9).
- **Support-vendor consolidation and pricing (2025–2026).** Intercom renamed itself Fin (2026; the month is unverified) and moved to in-house Apex models; Salesforce bought it (agreed 15 Jun, completed 10 Sep 2026, about USD 3.6 billion). Outcome-based pricing spread: Fin USD 0.99, Salesforce Help Agent USD 2 per resolution, Zendesk tiered resolutions, Sierra per outcome. Agentforce reached USD 1.2 billion ARR (Q1 FY27).
- **Klarna reversal (2025).** News reports of Klarna's May 2025 change of course [secondary], and Klarna's own Q3 2025 cost figures, made "AI replaces the whole support team" claims out of date.
- **DoorDash's shift (2024 to 2026) [secondary].** DoorDash moved from a 2024 RAG support bot with guardrails to 2026's multi-agent Ask DoorDash. As reported by InfoQ and ZenML, the new system has an MCP tool layer, three memory types, simulation harnesses with recorded fixtures, judges tuned with GEPA, and precomputation for latency.
- **Amazon shopping assistant (Q2 2026, reported 30 Jul 2026).** Rufus and Alexa+ were merged into Alexa for Shopping, with Auto-Buy and Price Alerts, and AWS added Payments to Bedrock AgentCore.
- **Agentic-commerce standards (Sep 2025 to Nov 2026).** ACP launched on 29 Sep 2025 (latest stable spec 2026-04-17) and AP2 on 16 Sep 2025. UCP followed (Shopify Engineering's launch post is dated 11 Jan 2026), backed by Google, Shopify, Amazon, Walmart and others, with DoorDash and Uber Eats as food partners. ChatGPT Wallet (13 Nov 2026) introduced card-network tokens, a biometric approval for every purchase, and signed Web Bot Auth requests.
- **Customers' own agents (2026).** Customers' personal AI agents now contact support. Decagon detects them and routes them to a dedicated channel, and wallets and protocols add ways to identify agents.
- **Agent security (Nov 2026).** Uber's post describes agent registries, runtime interception at tool boundaries, and vetting of third-party MCP servers.

## Open issues

- **DoorDash posts unreadable.** Every careersatdoordash.com URL tried returned HTTP 403: the 2024 guardrail post; the 2026 simulation, Ask DoorDash overview, evaluation and grocery-reorder posts; the site's RSS feed and WordPress JSON API. DoorDash's newsroom (about.doordash.com) lists no Ask DoorDash release among recent items. Those claims rest on InfoQ articles and ZenML summaries (possibly AI-generated), so the verifier moved them to Dropped. The models in the Ask DoorDash migration (Claude Sonnet 4.6 to Gemini 3.5 Flash) appear only in the ZenML summary and are unverified.
- **Web search unavailable.** The researcher's session ran out of web searches partway through, and the verifier had none at all. These topics remain uncovered or thin:
  - Uber's customer-support contact automation (only Cart Assistant and agent-security posts were found);
  - Airbnb's 2025 AI customer-service agent rollout figures from earnings calls;
  - Instacart's support or shopping agents (e.g., in ChatGPT);
  - Booking.com's AI agents;
  - ServiceNow AI Agents (product page returned 403).
- **Klarna 2025 reversal.** It rests on news reports (CX Dive). CX Dive does not attribute the statements to a Bloomberg interview and does not mention attrition. No Klarna-authored statement was found. Klarna's Q3 2025 release was read: it confirms the cost figures but does not mention the 853 FTE or USD 60 million figures, which come from the earnings call (transcript paywalled).
- **Salesforce headcount claims not verified.** I did not verify the widely reported September 2025 statement by Salesforce's CEO that support headcount fell from about 9,000 to 5,000 because of AI agents. VentureBeat's July 2025 article mentions only 500 engineers redeployed. Salesforce's Agent Script and Atlas reasoning-engine documentation also returned 403.
- **Not opened.** Two sources could not be read:
  - Moffatt v. Air Canada: CanLII, both decisions.civilresolutionbc.ca URL forms, CBC and the ABA returned 403, and the Guardian, Ars Technica and BBC could not be fetched. Wikipedia's article agrees with the facts recorded, but the C$650.88 damages figure itself is still unconfirmed.
  - The Cursor support-bot incident (April 2025, an AI support agent inventing a one-device policy): the news page was blocked, so it is not included as a claim.
- **Dates and versions.** ucp.dev states no UCP spec version; the earliest dated primary found is Shopify Engineering's 11 Jan 2026 post. AP2's repository is Apache-2.0 with no tagged releases. τ-bench 2.0.0 is dated 19 Oct 2026 in the CHANGELOG. The Intercom/Fin rename month (12 May 2026 per a secondary repost) is still unverified. GitHub release pages for LiveKit and Pipecat show day and month only; the year 2026 is inferred.
- **Vendor metrics unaudited.** Fin's 76% average resolution, Sierra's financials (a USD 950 million round at USD 15 billion+ in May 2026 and USD 150–200 million ARR, all secondary), Zendesk's 50–80% customer automation rates and Lyft's 87% faster resolution are all vendor-reported without methodology.
- **Unexplained items.** LiveKit's release notes show "GPT-Live" running through LiveKit Inference as `openai/gpt-live-1` (1.8.8). It is handled by a duplex-model class and can delegate work to a backend (1.8.12 adds "delegation recovery"). OpenAI's own documentation for GPT-Live was not checked. The OpenAI VAD docs name new transcription models (`gpt-live-transcribe`, `gpt-realtime-whisper`) whose release dates were not checked.
- **No numbers published.** I found no primary, quantified account of fraud and abuse handling for refunds in a support agent. Sierra mentions classifiers for suspicious activity; Fin and Decagon mention refunds and identity verification inside procedures; ChatGPT Wallet names fraud partners. None publish numbers.

## Verifier's additions

V1. Sierra's τ-Voice paper found that on 278 grounded customer-service tasks, voice agents reached only 31–51% under clean audio and 26–38% under realistic conditions, against 85% pass@1 for GPT-5 (reasoning) on the same tasks in text. Voice kept roughly 30–45% of text capability, and the authors' qualitative analysis attributed 79–90% of failures to agent behaviour.
  - Details: Submitted 14 Mar 2026 by Ray, Dhandhania and Barres (Sierra) with Narasimhan (Princeton). Realistic conditions add background noise and diverse accents; interaction is full-duplex with a simulated voice user; tasks extend τ²-bench. The 1 May 2026 blog (C34) reports that the leaderboard frontier later reached 67%, about 79% of text capability. Paper-reported.
  - Source: τ-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains, Sierra and Princeton, 14 March 2026, https://arxiv.org/abs/2603.13686 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

V2. In the original τ-bench paper, τ-retail has 115 tasks and τ-airline 50. gpt-4o with function calling scored pass^1 of 61.2% on retail and 35.2% on airline. Their unweighted mean, about 48% (my arithmetic), matches the abstract's "fewer than 50% of tasks". The paper defines pass@k as 1 minus the task average of C(n−c,k)/C(n,k); it equals pass^k at k = 1, and the paper uses pass^1 as its main metric.
  - Details: The retail database has 500 users, 50 products and 1,000 orders; the airline database has 500 users, 300 flights and 2,000 reservations. Paper-reported.
  - Source: τ-bench (HTML version), Sierra (Yao et al.), 17 June 2024, https://arxiv.org/html/2406.12045 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

V3. τ-bench 2.0.0 (CHANGELOG dated 19 Oct 2026) changed scoring and warns that its scores are not comparable with 1.x. It replaced 50 English tasks each in retail and telecom; added the intake domain, multilingual packs (en, es, pt, hi, zh, ko) and a `tau2 judges` command; and switched to semantic communication checks by default with new default user-simulator and voice-provider models.
  - Details: The undated 1.0.0 added full-duplex voice (OpenAI Realtime, xAI Grok Voice and Gemini Live fully supported) and the banking_knowledge domain (97 tasks, 698 documents). 1.0.1 (15 Jul 2026) changed banking_knowledge grading only: extra read calls no longer zero the reward, one task's refund was corrected from USD 8.00 to 14.50, and hallucinated tool calls are no-ops during replay. Lesson for candidates: published leaderboard numbers must be compared within one benchmark version.
  - Source: tau2-bench CHANGELOG, Sierra Research, read 16 November 2026, https://github.com/sierra-research/tau2-bench/blob/main/CHANGELOG.md [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V4. Sierra's Voice Sims test voice agents before launch with simulated callers of varied languages, needs, locations and emotional states. Calls run in noisy settings (TV, street, train) and include interruptions, and another agent grades the result. The sims plug into CI/CD and gate releases like unit tests.
  - Details: Failures are attributed to three layers: recognition (transcription errors from noise or accents), reasoning (policy gaps or logic errors) and synthesis (pitch, intonation, mispronunciation). Latency and turn-taking are also measured. Sierra says its customers simulate tens of thousands of conversations a day. Company-reported.
  - Source: Voice Sims: test agents in real-world conditions before they talk to your customers, Sierra, 11 September 2025, https://sierra.ai/blog/voice-sims-test-agents-in-real-world-conditions-before-they-talk-to-your-customers [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

V5. Airbnb's Agent-in-the-Loop paper reports gains beyond the headline retrieval metrics. Citation correctness rose from 0.097 to 0.134 (+38.1%) and response correctness from 0.851 to 0.882 (+3.6%). In pairwise human evaluation, 60.12% of the fine-tuned model's responses were preferred, against 33.32% for the baseline and 6.57% ties.
  - Details: Helpfulness rose from 0.658 to 0.713 (+8.4%), recall@75 from 0.634 to 0.708 and precision@8 from 0.357 to 0.410. Each of the 40 pilot agents annotated about 11 cases a day alongside normal work, in an asynchronous channel where replies are due within hours. The low absolute citation correctness is worth noting in interviews: even after improvement, most generated replies did not cite correctly. Paper-reported.
  - Source: Agent-in-the-Loop (HTML version), Airbnb, 8 October 2025, https://arxiv.org/html/2510.06674 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

V6. Fin evaluated its reranker under a token budget, not just on ranked lists. In a backtest of 1,500 conversations from 685 apps, precision within the first 1,500 tokens of context rose from 0.239 to 0.254 and recall from 0.677 to 0.698 against Cohere Rerank-v3.5. Offline Kendall tau rose from 0.326 to 0.400.
  - Details: The offline set FinRank-en-v1 has 3,000 English queries with 40 candidate passages each. The reranker architecture is ModernBERT-large, mean-pooled, with a linear scoring head, served as "Fin-cx-reranker". Measuring retrieval quality at the context budget actually sent to the generator is a useful interview point. Company-reported.
  - Source: How We Built a World-Class Reranker for Fin, Fin AI Research, 11 September 2025, https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

V7. After the Flow agent's weak 1% online test, Shopify scored production conversations with an LLM judge calibrated against human annotations and analysed tagged slices. Email workflows made up 25% of failures and diverse condition patterns 16%; both got targeted training examples. High-scoring conversations now feed a weekly retraining loop.
  - Details: Shopify also found that small mismatches between training and serving formats hurt accuracy, including tool names, the order of tools in the system prompt, and the field order of tool responses. Company-reported.
  - Source: Flow generation through natural language: An agentic modeling approach, Shopify Engineering, updated 22 April 2026, https://shopify.engineering/fine-tuning-agent-shopify-flow [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

V8. UCP negotiates capabilities between both sides: a merchant publishes a profile at `/.well-known/ucp`, the agent publishes its own, and the two compute the intersection. Capabilities (Checkout, Orders, Catalog) are versioned independently, and extensions use reverse-domain names (for example `dev.ucp.shopping.fulfillment`).
  - Details: A checkout session moves through the states `incomplete`, `requires_escalation` and `ready_for_complete`. When a buyer must take over, an Embedded Checkout Protocol over JSON-RPC 2.0 handles the hand-off. Each payment provider publishes its own payment handler. The GitHub repository lists Checkout, Identity Linking (OAuth 2.0), Order (webhook updates for shipped, delivered and returned) and Payment Token Exchange. The `requires_escalation` state is the protocol-level version of "hand off to a human".
  - Source: Building the Universal Commerce Protocol, Shopify Engineering (Ilya Grigorik), 11 January 2026, https://shopify.engineering/ucp [type: company-blog]; Universal-Commerce-Protocol/ucp, read 16 November 2026, https://github.com/Universal-Commerce-Protocol/ucp [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V9. In October 2026 both major open-source voice frameworks added support for splitting a voice agent into a conversational front end and a back end that does the heavy work. Pipecat v1.13.0 (19 Oct) added an alpha `LLMWithBackend`: a conversational front-end LLM, text or speech-to-speech, hands deeper thinking and tool orchestration to a backend LLM worker. LiveKit Agents 1.8.8 (15 Oct) added GPT-Live through LiveKit Inference (model string `openai/gpt-live-1`, run by a duplex-model class), and later releases treat GPT-Live as delegating to a backend.
  - Details: LiveKit 1.8.12 (13 Nov) adds "delegation recovery" for GPT-Live, recovering caller answers that GPT-Live transcribes but never hands to the backend, and passes backend delegations to `delegation_created` listeners. Release pages show day and month only; the year 2026 is inferred from GitHub's display. What GPT-Live is, per OpenAI, was not checked.
  - Source: pipecat-ai/pipecat release v1.13.0, Daily, https://github.com/pipecat-ai/pipecat/releases/tag/v1.13.0 [type: repo]; livekit/agents release 1.8.8 and releases list, LiveKit, https://github.com/livekit/agents/releases/tag/livekit-agents%401.8.8 and https://github.com/livekit/agents/releases [type: repo]
  - Confidence: medium (framework release notes; OpenAI side unchecked). Volatile: yes. Relevance: useful.
  - Verified: confirmed (as stated in the release notes).

V10. For the Dasher voice assistant, DoorDash chose Claude 3 Haiku on Bedrock for accuracy and speed in voice. AWS says Claude was also chosen for hallucination mitigation, resistance to prompt injection, and detection of abusive language. DoorDash sends no personally identifiable information to the generative-AI components.
  - Details: The earlier Amazon Lex phone menu had already saved USD 3 million a year in operating cost, besides cutting transfers 49% and raising first-contact resolution 12%. Bedrock encrypts data, and DoorDash's data is used only within its own application. This is the only DoorDash support-automation account verified from a primary source in this file. Vendor-reported (AWS).
  - Source: DoorDash case study, AWS, undated (page © 2026), https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ [type: company-blog]
  - Confidence: high (as vendor-reported). Volatile: no. Relevance: core.
  - Verified: confirmed.

## Dropped or unverified claims

C3. In May 2025 Klarna partly reversed course. It said customers should always be able to reach a human and began recruiting flexible remote human agents, which its CEO called an "Uber type" setup. It also said headcount would keep falling through attrition.
  - Original details: Reported from a Bloomberg interview and statements by a Klarna spokesperson. A Forrester analyst said Klarna had over-pivoted on AI. Customer complaints cited generic answers and weak handling of complex, nuanced questions. Experienced human representatives had been laid off.
  - Reason: no primary source. The only source is CX Dive (20 Nov 2025), which summarizes the May 2025 statements without linking a primary record. The original interview (Bloomberg) and any Klarna statement could not be reached. Search was unavailable, and investors.klarna.com lists no such statement.
  - What the secondary source supports: in May 2025 Klarna turned back to human service; the CEO said customers should always have the option of a human; and Klarna began hiring an "Uber type" workforce. The Forrester analyst (Kate Leggett, quoted by CX Dive) said Klarna "overpivoted" and described the complaints about generic answers. CX Dive says representatives with institutional knowledge were let go.
  - Discrepancies: CX Dive does not attribute these statements to a Bloomberg interview, and it says nothing about headcount falling through attrition. That part is unsupported by anything read.
  - Source checked: https://www.customerexperiencedive.com/news/klarna-says-ai-agent-work-853-employees/805987/

C4 (part). On its Q3 2025 earnings call, Klarna said the assistant did the work of more than 853 full-time agents, up from about 700 earlier in 2025, and had saved about USD 60 million.
  - Reason: these figures are not in Klarna's Q3 2025 earnings release, which was read in full. They appear only in CX Dive's report of the earnings call, and the transcript (Seeking Alpha) is paywalled. The verified part of C4, the cost, revenue and user figures, stays in the Claims section.
  - What the secondary source supports: CX Dive attributes both figures to the CEO on the Q3 2025 call, and says the earlier figure was 700 at the start of 2025.
  - Sources checked: https://s205.q4cdn.com/644747736/files/doc_financials/2025/q3/Q3-2025-Earnings-Release.pdf ; https://www.customerexperiencedive.com/news/klarna-says-ai-agent-work-853-employees/805987/

C5. DoorDash's 2024 support chatbot for Dashers replaced pre-built, flow-based resolution paths with RAG. It condenses the conversation into the Dasher's core problem, retrieves similar past cases resolved with specific KB articles, and builds the prompt from those articles plus the conversation. Quality work covered the knowledge base (complete articles, remove misleading terms, a KB management portal), retrieval (concise queries, embedding-model choice) and prompts (split complex prompts, avoid negative phrasing, use chain-of-thought).
  - Reason: no primary source. Every careersatdoordash.com URL tried, including the post, feed and WordPress API, returned HTTP 403. The only source read is ZenML's LLMOps-database summary, which is secondary and possibly AI-generated.
  - What the secondary source supports: the whole pipeline and all three improvement areas as described. ZenML says the KB portal was "in development", that embedding models were chosen from the vector store's options, and that split prompts run in parallel where possible.
  - Discrepancies: ZenML dates the post only to 2024, so the "17 Sep 2024" date is unverified.
  - Sources checked: https://careersatdoordash.com/blog/large-language-modules-based-dasher-support-automation/ (403); https://www.zenml.io/llmops-database/rag-based-dasher-support-automation-with-llm-guardrails-and-quality-monitoring

C6. DoorDash's online "LLM Guardrail" has two tiers: a cheap sliding-window semantic-similarity check against KB article segments, and an LLM evaluator for responses the first tier flags. A failing response is regenerated or handed to a human. DoorDash reported that hallucinations fell 90% and potentially severe compliance issues fell 99%.
  - Reason: same as C5. The only source read is the ZenML summary.
  - What the secondary source supports: the two-tier design. The LLM evaluator receives the response, KB articles and conversation history, and explains its reasoning. Failures are regenerated or escalated. ZenML gives the results as hallucinations down 90% and compliance issues down 99%, with no baselines.
  - Discrepancies: ZenML says the latency cost is acceptable because few responses fail, which is a little different from "falling back to humans works because bad responses are rare". ZenML also has no "potentially severe" qualifier on the compliance figure, so that wording is unverified.
  - Source checked: https://www.zenml.io/llmops-database/rag-based-dasher-support-automation-with-llm-guardrails-and-quality-monitoring

C7. For offline quality monitoring, DoorDash runs an "LLM Judge" over five aspects of a reply (retrieval correctness, response accuracy, grammar and language accuracy, coherence with the context, relevance to the request), calibrated by people sampling transcripts. Regression tests in Promptfoo block any prompt change that fails.
  - Reason: same as C5. The only source read is the ZenML summary.
  - What the secondary source supports: all five aspects; LLM-based or regex monitors per aspect; recurring failures from manual review turned into automated checks; Promptfoo tests run on every prompt change, blocking deployments that fail; new production issues added to the suite.
  - Source checked: https://www.zenml.io/llmops-database/rag-based-dasher-support-automation-with-llm-guardrails-and-quality-monitoring

C9. In 2026 DoorDash described a "simulation and evaluation flywheel" for its support chatbots. LLM-simulated customers built from historical transcripts talk to the production bot over mocked backend APIs (order lookup, refunds), and an LLM judge calibrated against human labels grades the results. Context-engineering changes validated this way cut hallucinations about 90% before deployment. The fix for raw events and logs crowding the context was a "case state" layer.
  - Reason: no primary source. The DoorDash post returned HTTP 403; the source is InfoQ (13 Mar 2026, by Leela Kumili), a secondary news summary of the post.
  - What the secondary source supports: every element. The metrics are compliance, binary hallucination, tone and task completion; mocked APIs are given only as examples (order lookups, refund workflows); about 90% fewer hallucinations before deployment; raw events and logs misled the bot; the case-state layer fixed it. The loop is: find an issue, build and calibrate a judge, simulate, analyse, adjust, then iterate to a pass-rate threshold. InfoQ adds that engineers can run hundreds of simulated conversations within minutes.
  - Sources checked: https://www.infoq.com/news/2026/03/doordash-llm-chatbot-simulator/ ; https://careersatdoordash.com/blog/doordash-simulation-evaluation-flywheel-to-develop-llm-chatbots-at-scale/ (not opened; domain returns 403)

C10. Ask DoorDash, the consumer assistant launched in 2026, runs on a shared Assistant Runtime. An orchestrator routes each turn to a domain agent (restaurant discovery, grocery shopping), and the agents reach DoorDash services through a shared MCP tool layer (catalog search, recommendations, carts, checkout, order history, consumer memory). Memory has three kinds (long-term, generated offline; session; and "agentic", for facts users state), retrieved by semantic vector search and ranked into the prompt. Deterministic actions update versioned artifacts without the LLM. A model migration cut latency 35% at equal quality. Secondary summaries say it uses Google ADK and A2A and pins follow-up turns to the last agent.
  - Reason: no primary source. The DoorDash overview post returned HTTP 403; the sources are InfoQ (13 Jul 2026) and ZenML, both secondary.
  - What the secondary sources support: InfoQ confirms the runtime, the MCP tool layer and its tools, the three memory types and their retrieval, deterministic updates to versioned artifacts with confirmation workflows, and the 35% latency cut at maintained quality.
  - Not supported:
    - InfoQ gives no launch date; it says the feature was announced in a LinkedIn post by a cofounder.
    - InfoQ does not name the domain agents. ZenML does (Restaurant Discovery, Grocery Shopping).
    - Neither InfoQ nor ZenML mentions Google ADK, A2A or turn pinning, so those remain wholly unverified.
    - The model names (Claude Sonnet 4.6 to Gemini 3.5 Flash) appear only in ZenML.
  - Sources checked: https://www.infoq.com/news/2026/07/doordash-ai-ask-assistant/ ; https://www.zenml.io/llmops-database/scalable-evaluation-harness-for-multi-agent-conversational-ai-system ; https://about.doordash.com/en-us/news (no Ask DoorDash item among recent posts)

C11. The Ask DoorDash evaluation harness grades both the messages the user sees and the hidden tool calls, using binary rubric criteria with an eligibility step, with the same rubric and calibrated judge offline and online. Details: a transcript builder over OpenTelemetry traces in ClickHouse; an LLM simulator; recorded tool fixtures; about 50 scenarios × 8 trials = 400 conversations per sweep; regression runs from more than 6 hours to about 20 minutes; more than 2,000 automated evaluations a day; quality score +8 points before the nationwide launch; judge prompts refined with GEPA against held-out human labels; coding agents clustering failures and drafting fixes; a meaningful share of flagged failures being harness bugs.
  - Reason: no primary source. The DoorDash evaluation post (Part 3, June 2026) returned HTTP 403; the sources are ZenML (secondary, possibly AI-generated) and InfoQ.
  - What the secondary sources support:
    - InfoQ confirms 2,000+ automated evaluations a day, the +8 quality points and the cut from 6 hours to 20 minutes.
    - ZenML confirms the rubric design and eligibility step, the transcript builder (Python over OpenTelemetry traces in ClickHouse), the simulator and fixtures, 50 × 8 = 400, the same rubric and judge online and offline, GEPA, coding agents, and the "meaningful share" of harness faults (no percentage given).
  - Discrepancies (ZenML):
    - The judge grades user-visible responses and the narration streamed during work; tool outputs are given to grounding checks as evidence. That is not quite grading "hidden tool calls".
    - Online grading rose from about 1 employee feedback item a day to 2,000 auto-graded sessions a day.
    - Error rates were cut nearly in half.
    - ZenML calls GEPA "presumably" a prompt-optimization algorithm.
    - The fix workflows are packaged as Agent Skills.
  - Sources checked: https://www.zenml.io/llmops-database/scalable-evaluation-harness-for-multi-agent-conversational-ai-system ; https://www.infoq.com/news/2026/07/doordash-ai-ask-assistant/ ; https://careersatdoordash.com/blog/building-ask-doordash-part-three-evaluation/ (403)

C12. DoorDash reported that computed consumer memory raised grocery checkout conversion about 24% and basket size 17%, and cut conversational turns 7%, in a seven-day evaluation; restaurant discovery converted 15% better on open-ended queries; a cofounder said a grocery cart can be built about 5x faster than by hand, in under 2 minutes from one prompt.
  - Reason: no primary source. The only source is InfoQ (13 Jul 2026); the DoorDash Part 2 (Intelligence) post returned 403, and the cofounder's LinkedIn post was not reachable.
  - What the secondary source supports: all the numbers and the quote as stated.
  - Source checked: https://www.infoq.com/news/2026/07/doordash-ai-ask-assistant/

C13. DoorDash cut Ask DoorDash grocery-reorder latency from about 16 s to about 2 s. It precomputes recurring shopping lists with batch LLM inference over 90 days of purchase history plus profile signals, validated deterministically before storage, and serves them through deterministic catalog matching: original store item first, then catalog product ID, then search term. Simple edits skip the LLM, and the user's edit is authoritative because the list is a structured artifact. Results: order rate +34% and shopping-list views doubled. A new reservations agent took about a week to add, roughly 10x faster than the first domain agents.
  - Reason: no primary source. The only source is InfoQ (30 Oct 2026); the DoorDash Part 6 post returned 403.
  - What the secondary source supports: every element. InfoQ adds that requests needing more reasoning, such as finding cheaper alternatives, still go to the Grocery agent.
  - Source checked: https://www.infoq.com/news/2026/10/doordash-ai-grocery-reorder/

C59. In Moffatt v. Air Canada (2024 BCCRT 149, decided 14 February 2024), a British Columbia tribunal held Air Canada liable for negligent misrepresentation after its website chatbot wrongly said a bereavement fare could be claimed retroactively. The tribunal rejected Air Canada's argument that the chatbot was responsible for its own statements, found that a company is responsible for all information on its website, and ordered Air Canada to pay roughly C$650.88 in damages plus interest and fees.
  - Reason: the primary decision could not be opened. CanLII and both decisions.civilresolutionbc.ca URL forms returned HTTP 403; CBC and the ABA returned 403; the Guardian, Ars Technica and BBC could not be fetched.
  - What the tertiary source supports: Wikipedia's article on the case agrees on almost every point:
    - the citation, the date and the tribunal (member Christopher C. Rivers);
    - the chatbot's answer (buy at full price, then claim a bereavement refund within 90 days);
    - liability for negligent misrepresentation, because the chatbot is part of Air Canada's website;
    - the rejection of the "separate legal entity" argument, which the member called "remarkable".
  - The amount: Wikipedia gives the award as about C$812 including interest and costs. That fits C$650.88 in damages plus interest and fees, but Wikipedia doesn't state C$650.88 itself. That figure, and the exact interest and fee amounts, remain unconfirmed.
  - Recommendation: check the decision text before publishing. The core holding is not in doubt, but the exact figures should be read from the decision.
  - Sources checked: https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html (403); https://decisions.civilresolutionbc.ca/crt/crtd/en/item/525448/index.do (403); https://en.wikipedia.org/wiki/Moffatt_v._Air_Canada
