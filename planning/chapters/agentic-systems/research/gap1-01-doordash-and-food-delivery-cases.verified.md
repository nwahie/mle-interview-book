# Primary-source food-delivery support-agent case studies (DoorDash and peers)
Researched 16 November 2026. Fact-checked 16 November 2026.

*Method note (original research): the workflow's shared web-search budget was already used up when this run started, so every source below was reached by fetching known or linked URLs, company sitemaps, RSS feeds, listing pages and investor-relations data feeds. Every careersatdoordash.com URL still returned HTTP 403 (retried; doordash.engineering and careers.doordash.com redirect to the same host), and reading an archived copy was not permitted in this session. DoorDash claims that rest only on InfoQ or ZenML are tagged [secondary]. DoorDash-controlled sources that were read: the AWS case study, about.doordash.com, developer.doordash.com, five earnings documents (Q3 2025 to Q3 2026) and a DoorDash engineer's QCon talk abstract.*

*Verification note: every cited source was re-opened on 16 Nov 2026. The web-search budget was used up again for this run, so no searches could be made; extra primary sources were reached through links, listing pages, RSS feeds and documentation pages. careersatdoordash.com still returned HTTP 403 for every DoorDash engineering post and for its RSS feed (careers.doordash.com 301-redirects there). No archived copies were used. So the 11 claims that rest only on InfoQ or ZenML (C5–C9, C17–C20, C22, C23) moved to "Dropped or unverified claims"; their text was checked against those secondary pages and matches them except where noted. DoorDash's earnings PDFs and Delivery Hero's slides were read by extracting their text with macOS PDFKit. Claim numbers are unchanged. Additions are numbered V1–V8.*

## What a candidate must know

Food-delivery support is high-volume work that moves money. Nugget, Zomato's in-house support platform, reports about 11 million Zomato tickets a month; Swiggy Instamart checks 40,000+ photo-backed claims a day; DoorDash's voice assistant fields hundreds of thousands of Dasher (driver) calls a day (AWS-published). Designs that work share one shape: the LLM understands the customer, reads the evidence and writes the reply, while deterministic systems own policy and money. DoorDash's Q4 2025 shareholder letter gives a fraud detector and a refunds-and-credits engine as example components of its Support product, without saying how they are built. Swiggy's vision model returns only valid, invalid or ambiguous; a rules engine that also sees fraud scores approves, rejects or escalates, and Swiggy states that financial decisions stay deterministic. Uber's Cart Assistant enforces prices and deals and does quantity arithmetic in deterministic code. Grab runs each standard operating procedure (SOP) as a tree the agent walks step by step, with only that step's tools.

**Guardrails are layered by cost.** DoorDash's 2024 Dasher bot reportedly ran a cheap similarity check on every reply and an LLM evaluator only on flagged ones [secondary, unverified: C6]. Uber runs small, locally hosted policy models in parallel at action checkpoints and can deny an action that does not fit the user's request even when every permission is valid ("behavioral authorization"). Swiggy's evidence-first rule: a customer's story without a matching photo cannot validate a claim.

**Context engineering matters.** DoorDash reportedly cut hallucinations by replacing raw events and logs in the context with a structured "case state" [secondary, unverified: C9]. Swiggy's DE Dost stores knowledge as question-and-answer pairs and mixes lexical with semantic retrieval for in-house jargon. Grab's Jarvis Pro routes first, then loads only that route's context.

**Evaluation is what interviewers probe hardest.** The 2026 pattern:
- An LLM plays the customer against fixed or mocked tool responses (DoorDash's QCon abstract, for its ordering agents; VitaBench builds simulated users from de-identified platform data). That DoorDash seeds its support-bot simulator from historical transcripts is secondary (C8).
- An LLM judge is calibrated against human reviewers, and one standard scores offline runs and production sessions (DoorDash's QCon abstract).
- Each scenario runs several trials and reliability is pass^k (passed on all k tries); on Meituan's VitaBench (first release) the best models reached about 60% Pass@4 but close to 0% Pass^4.
- Criteria are binary (Instacart's LACE, Meituan's evaluation white paper), and recurring production failures are clustered, traced and fixed (DoorDash's QCon abstract).
- Suspect the evaluation too: Meituan's white paper says to check whether the evaluation misjudged a bad case before changing the agent. ZenML reports that a meaningful share of DoorDash's flagged failures were harness faults [secondary, unverified: C20].

**Escalation is designed in.**
- When a guardrail fails, regenerate or hand the case to a person (DoorDash 2024 [secondary, unverified: C6]); send genuinely ambiguous cases to people (Swiggy).
- Cap retries: Swiggy's return check lets the delivery executive retake photos up to two times, then sends the claim to manual review.
- When the model is unavailable, escalate rather than block the user (Swiggy).
- Give human agents a copilot with the customer profile, a diagnosis, a recommended resolution and a summary (Zomato, via Nugget).

**Latency has budgets.**
- Voice: 2.5 s or less (DoorDash with AWS). Nugget's vendor guidance adds tail latency (P95/P99), endpointing (deciding the caller has finished) and barge-in (the caller interrupting).
- Merge chains of small LLM calls (Swiggy's DE Dost pilot took about 15 s across five sequential calls), precompute (DoorDash's reorder flow reportedly went from about 16 s to 2 s [secondary, unverified: C23]), and skip the LLM for simple messages and edits (iFood's fast path for greetings).

**Use the right metric words.** An automation (containment) rate is not a resolution rate. Also track average handle time (AHT), first-contact resolution (FCR), CSAT, hallucination and compliance rates, false-reject rates (Swiggy's "False Not Match") and cost per contact, and ask for the class balance behind any accuracy figure.

**Trade-offs to discuss:**
- automatic refunds versus fraud and abuse
- guardrail latency versus safety
- routing to cheaper models: DoorDash says it built software that routes tokens to the most efficient model for the task, stated for its internal AI use; Swiggy found GPT-4o about 13x costlier per claim than Gemini 2.5 Flash
- one agent versus an orchestrator with domain agents (Ask DoorDash [secondary: C17]; Meituan's WOWService, whose main agent calls sub-agents as tools)

**Context for 2026.** Consolidation means multi-brand platforms. DoorDash closed its Deliveroo deal on 2 Oct 2025 and on 29 Oct 2026 agreed to buy Instacart, with closing expected at the end of 2027 or in the first half of 2028. Delivery Hero's slides show a tender-offer timeline with Uber as the other party (closing expected in the second half of 2027); that Uber is the bidder is an inference. External agents increasingly order through MCP (Model Context Protocol) servers and chat apps: DoorDash's MCP server and CLI beta, DoorDash in ChatGPT, Instacart's Claude, ChatGPT and Gemini partnerships. Model names in these case studies age fast: Claude 3 Haiku (DoorDash voice, 2024) is retired on Anthropic's API and past end of life on Bedrock's US regions; Gemini 2.5 Flash (Swiggy) is routed to Gemini 3.5 Flash-Lite from 1 Dec 2026; the dated GPT-4o snapshots shut down on 14 Jan 2027 (V1–V3).

## Claims

C1. DoorDash and the AWS Generative AI Innovation Center added a generative-AI voice self-service layer to Dasher phone support. It sits on DoorDash's existing AWS contact center, which the case study now calls "Connect Customer", and its Amazon Lex phone menu (IVR). It uses Claude 3 Haiku on Amazon Bedrock, plus Knowledge Bases for Amazon Bedrock for RAG (retrieval-augmented generation) over DoorDash's public help-center content.
  - Details: The response-latency target was 2.5 s or less, because Dashers usually call while driving. After rollout to all Dashers, it fields hundreds of thousands of Dasher support calls a day. DoorDash sends no personally identifiable information (PII) to the generative-AI components. Bedrock Knowledge Bases handles ingestion, retrieval and prompt augmentation, so DoorDash built no custom data integrations. The knowledge base is meant to grow. Verification: page read 16 Nov 2026. Figures are published by AWS, sourced from DoorDash, and not audited.
  - Source: DoorDash case study (Amazon Bedrock, Amazon Connect, Anthropic Claude), AWS, undated (page © 2026; first live test early 2024), https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the page as read on 16 Nov 2026 names the contact-center product "Connect Customer", not "Amazon Connect" (whether this is a rename was not checked); every other fact matches.

C2. The same project replaced a few manual test calls (agents pulled off queues ran them) with an automated test-and-evaluation framework on Amazon SageMaker. It runs thousands of tests an hour and scores answers semantically against ground-truth data.
  - Details: Testing capacity went up 50x. About 8 weeks of iteration ("about 2 months") produced a reference architecture ready for production A/B testing. AWS says Bedrock halved development time. The first successful live test was in early 2024, followed by rollout to all Dashers. Escalations to live agents fell by thousands per day. The stated next step is connecting DoorDash's event-driven logistics workflow service, so the assistant can take actions instead of only answering. Verification: primary page read. AWS-published, DoorDash-sourced.
  - Source: DoorDash case study, AWS, undated, https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. Before the framework, contact-center agents were pulled off help queues to run a small number of manual test cases per hour; the 8 weeks were design-and-implementation iteration, and the system was ready for live testing in about 2 months.

C3. On the same AWS page, the figures of 49% fewer agent transfers, 12% higher first-contact resolution and USD 3 million saved year over year belong to DoorDash's earlier Lex/Connect phone menu, not to the generative-AI assistant.
  - Details: The page credits the older phone menu with these figures. For the generative-AI layer it reports only thousands fewer escalations per day and the testing gains in C2. Citing 49% or USD 3M as a generative-AI result is a common error. Verification: primary page read.
  - Source: DoorDash case study, AWS, undated, https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the page credits them to the existing IVR self-service experience built on its contact center and Amazon Lex).

C4. Claude 3 Haiku (`claude-3-haiku-20240307`), the model in the 2024 voice case, was deprecated on Anthropic's own API on 19 Feb 2026 and retired on 20 Apr 2026. The recommended replacement is `claude-haiku-4-5-20251001`. Amazon Bedrock sets its own retirement dates.
  - Details: Treat the AWS architecture as a 2024 snapshot. It is not known which model DoorDash's voice bot uses today. Anthropic's current lineup lists Claude Haiku 5.5 for latency-sensitive work, priced from USD 0.10 per million input tokens and from USD 0.50 per million output tokens. Claude Sonnet 4.6 is still active at USD 3 / USD 15 per million tokens, with retirement not before 17 Feb 2027. Verification: Anthropic's deprecations and models pages read 16 Nov 2026.
  - Source: Model deprecations, Anthropic, undated (docs), https://platform.claude.com/docs/en/about-claude/model-deprecations [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (deprecations page and https://platform.claude.com/docs/en/about-claude/models/overview). Bedrock's own dates: Claude 3 Haiku reached end of life there on 10 Sep 2026 in the US regions (see V1).

C10. DoorDash announced Ask DoorDash on 11 Jun 2026, as conversational search behind an Ask button in the app's search bar. It can turn a cookbook photo, a recipe link or a photo of a shopping list into a grocery cart, prompting for pantry staples and allowing brand swaps and reorders; list nearby restaurants with a personalized reason for each, refined through follow-up requests; suggest a cart based on diet, budget, group size and past orders; and find and book restaurant reservations.
  - Details: It launched on iOS in selected US areas, with Reservations and more US users to follow in the coming weeks. The announcement names no model, no agent architecture, no memory feature and no customer-support function. Ask DoorDash is an ordering and discovery assistant, separate from the support chatbots in C5–C9. Verification: primary page read.
  - Source: Ask DoorDash (newsroom post), DoorDash, 11 Jun 2026, https://about.doordash.com/en-us/news/ask-doordash [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (Reservations was "coming soon" at launch; it uses past orders, but no memory system is described).

C11. DoorDash's 30 Sep 2026 announcement reports these company-reported Ask DoorDash results, with only loosely described baselines: more than 40,000 restaurants newly discovered through Ask in the three months after launch; nearly half of Ask restaurant orders going to restaurants the customer had never tried (June to August 2026); more than 30% of Ask grocery orders being routine restocks (mid-August to mid-September 2026); grocery baskets built 5x faster (Marketplace data, June 2026; baseline not stated); and nearly 50% higher basket value with about 60% more unique items than the same customers' traditional orders (August to early September 2026).
  - Details: These are different metrics and windows from the InfoQ-reported memory results in C22 (+24% checkout conversion, +17% basket size), so do not merge them. Verification: primary page read.
  - Source: Text DoorDash (newsroom post), DoorDash, 30 Sep 2026, https://about.doordash.com/en-us/news/text-doordash [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the post says "nearly 50%" higher basket value, not "about 50%"; every other figure, window and data note matches.

C12. Text DoorDash, in US beta through a waitlist from 30 Sep 2026, extends Ask DoorDash to text messages. The user texts a request. DoorDash searches nearby restaurants, suggests a cart and sends food photos from the store page. It applies preferences and modifiers learned from past orders, handles group orders, and can message the user proactively about usual orders. It checks out only after the user confirms in the thread.
  - Details: The channel is called only "text"; SMS, iMessage, RCS and WhatsApp are not named. Support, order tracking and refunds are not mentioned. Two in-app features launched with it: "Restock with a Tap" and "Suggested Swaps", which looks for cheaper equivalents before checkout. Explicit user confirmation before any write is the pattern to copy. Verification: primary page read.
  - Source: Text DoorDash (newsroom post), DoorDash, 30 Sep 2026, https://about.doordash.com/en-us/news/text-doordash [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. Proactive messages are opt-in (sent only if the user chooses); the waitlist link text reads doordash.com/text, while the hyperlink points to doordash.com/texts.

C13. On 30 Sep 2026, DoorDash opened a waitlist for a limited beta of its Corporate Ordering MCP server and widened beta access to its DoorDash CLI, together branded "agentic ordering". The MCP server is DoorDash-hosted; company-built agents can use it to find items, build a cart, place an order and track arrival; it is authorized per user via OAuth and works with corporate meal budgets. The CLI is for individual developers' personal agents; it uses the account's saved addresses and payment methods and is recommended for agents that run without a user interface.
  - Details: Access is granted to a company first. Each employee then signs in to their own DoorDash account and accepts the terms before connecting an agent. Five early beta partners are named (SpaceXAI, Vercel, Cognition, Tempo and Mercor). The waitlist is at developer.doordash.com/mcp. One CLI example (recurring routines) has the agent send suggested orders for the user to approve before checkout. The developer page lists no tool names, OAuth scopes, MCP spec version, rate limits, or cancellation and refund tools. Support actions are not exposed publicly. OAuth, meal budgets and headless use appear only on the developer page; the newsroom post mentions an eligible corporate meal benefit. Verification: both primary pages read.
  - Source: DoorDash ordering connector (newsroom post), DoorDash, 30 Sep 2026, https://about.doordash.com/en-us/news/doordash-ordering-connector [type: company-blog]; DoorDash Agentic Ordering (Limited Beta), DoorDash, undated (© 2026), https://developer.doordash.com/mcp [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the newsroom post says DoorDash is expanding existing beta access to the CLI, so 30 Sep 2026 opened the MCP beta's waitlist rather than a new two-product beta; all other details match.

C14. DoorDash's Q3 2026 results (29 Oct 2026) say it recently shipped "a series of AI agents": Ask DoorDash, Text DoorDash, and an MCP interface for external AI agents, including corporate ordering. The same text says DoorDash's strategy and spending focus on the physical delivery network, which it calls the "battle for atoms": warehousing, autonomous delivery and the Instacart deal.
  - Details: The release gives no support-automation numbers. Verification: text extracted from the PDF (Exhibit 99.1) with macOS PDFKit.
  - Source: DoorDash Releases Third Quarter 2026 Financial Results, DoorDash, 29 Oct 2026, https://s22.q4cdn.com/280253921/files/content_files/Q3-2026-Earnings-Press-Release.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (section "Atoms vs Bits").

C15. In its Q2 2026 results (5 Aug 2026), DoorDash said it had launched "Ask, the DoorDash AI assistant". In a separate paragraph on adopting AI tools internally across its business functions, it said it built internal software that routes tokens to the most efficient AI model, so that the cost spent matches the intelligence a task needs.
  - Details: No numbers are given. This is DoorDash's own statement that it uses a model-routing layer to control the cost of its internal AI use (the paragraph names engineering, marketing, communications, finance, tax, legal, accounting and HR); the release does not say the same router serves Ask or support agents. The release also says DoorDash expects its new global technology platform to be fully rolled out in the first half of 2027. Verification: PDF text extracted.
  - Source: DoorDash Releases Second Quarter 2026 Financial Results, DoorDash, 5 Aug 2026, https://s22.q4cdn.com/280253921/files/doc_financials/2026/q2/Q2-2026-Earnings-Press-Release.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the routing sentence belongs to the release's paragraph on internal AI-tool use, not to the customer-facing agents; the original claim and summary presented it as a general product-routing layer.

C16. DoorDash's Q4 2025 shareholder letter (February 2026) uses its Support product to illustrate that products are made of components: a fraud detector and a refunds-and-credits engine "might be" two of them. In its example of an out-of-stock item in a mixed order, the catalog's substitution builder, the refunds-and-credits engine, the ETA service and the promotions tool must keep the same state for the order change to be handled correctly. The letter also says LLMs need verifiable responses and can go wrong without the right context or links to the right workflows, and that AI agents or chatbots alone cannot solve a customer's whole problem.
  - Details: The letter notes DoorDash runs three tech platforms (DoorDash, Deliveroo, Wolt) and is building one new global platform. The Q1 2026 release (6 May 2026) says that platform's foundational infrastructure is in place across payments, fraud, support, subscriptions, merchant tooling and logistics, with live production traffic ramping across all three brands. Reading this as "refunds sit in a deterministic engine the agent should call, not in the model" is an inference: the letter does not say how the engine is built or that agents call it. Verification: PDF text extracted. The shareholder letter is Exhibit 99.2, signed February 2026; its PDF metadata date is 18 Feb 2026.
  - Source: Q4 2025 Shareholder Letter, DoorDash, 18 Feb 2026 (PDF date), https://s22.q4cdn.com/280253921/files/doc_financials/2025/q4/Q4-2025-Shareholder-Letter.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the letter's wording is illustrative and hedged ("might be two components") and never calls the engine deterministic; the Q1 2026 release says the infrastructure is "in place", not "live" (checked at https://s22.q4cdn.com/280253921/files/doc_financials/2026/q1/Q1-2026-Earnings-Press-Release.pdf).

C21. In a QCon AI New York 2026 talk abstract, a DoorDash engineer on the Agents team describes the evaluation loop for DoorDash's agentic ordering system. It has four parts: intent-aware rubrics that turn product-quality hypotheses into measurable criteria; a transcript builder that turns raw traces into the evidence each criterion needs; a conversation simulator with fixed tool responses, so offline runs are comparable; an LLM judge calibrated against human reviewers, which scores offline and production sessions with one standard.
  - Details: The harness mirrors the agent architecture and scores routing, guardrails and domain capabilities separately. The takeaways mention criterion-specific transcript views, eligibility-aware rubrics and controlled tool fixtures. Production signals feed a loop that clusters recurring problems, traces their causes and validates fixes before rollout. The talk is on 16 Dec 2026 at 5:00 pm EST, and the page reports no metrics. This is the first DoorDash-authored public text read in this research that confirms the components in C17 and C20, though not their numbers. Verification: conference page read 16 Nov 2026; the speaker's role is confirmed by InfoQ's 11 Nov 2026 program article.
  - Source: From Signal To Impact: The Eval Loop Behind Doordash's Agentic Ordering System, QCon AI New York (DoorDash speaker), published by 11 Nov 2026 for a 16 Dec 2026 talk, https://newyork.qcon.ai/presentation/newyork2026/signal-impact-eval-loop-behind-doordashs-agentic-ordering-system [type: talk]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The QCon page itself gives the role (Software Engineer, Agents team); InfoQ's program article was not re-checked.

C24. GEPA ("Genetic-Pareto"), the optimizer reportedly used to tune DoorDash's judges, is a reflective prompt-evolution method. It samples trajectories (reasoning, tool calls, tool outputs), diagnoses failures in natural language, and proposes and tests prompt edits. It keeps a Pareto frontier of candidates, meaning the set where no candidate beats another on every task.
  - Details: The paper reports GEPA beats GRPO (a reinforcement-learning method) by 6% on average across six tasks and by up to 20% on single tasks, while using up to 35x fewer rollouts. It beats the MIPROv2 prompt optimizer by more than 10%. The paper was first submitted 25 Jul 2025, revised 14 Feb 2026, and accepted as an ICLR 2026 oral. It is available in DSPy as `dspy.GEPA`, and the repository is MIT-licensed. Verification: arXiv abstract page and GitHub page read.
  - Source: GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning, arXiv 2507.19457, 25 Jul 2025 (v2 14 Feb 2026), https://arxiv.org/abs/2507.19457 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed for the GEPA facts (arXiv comments field: accepted to ICLR 2026 as an oral; the abstract also gives +12% on AIME-2025 over MIPROv2; latest PyPI release gepa 0.1.4, 15 Jul 2026). That DoorDash used it for its judges rests only on ZenML (C20, unverified).

C25. DoorDash's SafeChat+ (12 Mar 2024) uses AI to review in-app conversations between consumers and Dashers for verbal abuse and harassment. It reviews more than 1,400 messages a minute in dozens of languages.
  - Details: If a conversation is flagged, the Dasher can cancel the order without any hit to their ratings. If the order is already complete, further chat is ended. DoorDash's Trust & Safety team investigates every incident the tool flags. DoorDash says the tool analyses message content, not personal information, and names no model. It is a production example of a safety classifier running beside a support channel. Verification: primary page read.
  - Source: Launches new AI-powered feature (SafeChat+), DoorDash, 12 Mar 2024, https://about.doordash.com/en-us/news/launches-new-ai-powered-feature [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: niche.
  - Verified: confirmed (languages named include English, French, Spanish, Portuguese and Mandarin).

C26. On 17 Dec 2025, DoorDash launched a grocery app inside ChatGPT. It turns recipes into a shoppable list from local stores. The user enables DoorDash in ChatGPT's Apps settings and logs in, builds the cart in chat, then opens it in the DoorDash app to review, edit and pay.
  - Details: Payment and final confirmation stay in DoorDash's own app, not in the chat surface. It was live for some users at first, with expansion to all customers planned. Verification: primary page read.
  - Source: DoorDash grocery app in ChatGPT (newsroom post), DoorDash, 17 Dec 2025, https://about.doordash.com/en-us/news/openai [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (expansion to all customers was promised "in the coming weeks" across iOS, Android, desktop and mobile web).

C27. DoorDash closed its acquisition of Deliveroo on 2 Oct 2025, for an equity value of £2.8 billion. On 29 Oct 2026 it announced a definitive agreement to buy Instacart (Maplebear Inc.) for USD 65.00 a share, an equity value of about USD 17 billion, paid at least 75% in cash. That deal is subject to Instacart stockholder and regulatory approvals.
  - Details: Deliveroo and Wolt now belong to DoorDash. Instacart, whose support-chatbot evaluation is in C36–C37, will join if the deal closes. DoorDash says it will stop reporting results excluding Deliveroo from Q4 2026. Verification: DoorDash's Q3 2025 and Q3 2026 releases read (PDF text); Instacart's homepage also lists the 29 Oct 2026 release.
  - Source: DoorDash Releases Third Quarter 2025 Financial Results, DoorDash, 5 Nov 2025, https://s22.q4cdn.com/280253921/files/doc_financials/2025/q3/Q3-2025-Earnings-Press-Release.pdf ; DoorDash Releases Third Quarter 2026 Financial Results, DoorDash, 29 Oct 2026, https://s22.q4cdn.com/280253921/files/content_files/Q3-2026-Earnings-Press-Release.pdf [type: other]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed. The £2.8 billion includes about £690 million of acquired cash and short-term investments; the Instacart deal is expected to close at the end of 2027 or in the first half of 2028 (V6). Instacart's homepage was not re-checked.

C28. Nugget's Zomato case study (last updated 27 Jul 2026) says Zomato handles about 11 million support tickets a month through Nugget, and reports before-and-after results: outsourced human agents from 4,000+ to about 1,000; average handle time from 13 to 9 minutes; automation rate from about 60% (before generative AI) to 80%+; support cost from about USD 20M to about USD 9M; and CSAT up 25%.
  - Details: Zomato context given: 18.5 million monthly transacting users, about 750 million orders in 2024, 240,000+ restaurant partners and 400,000+ delivery partners. Before Nugget, support ran on 8–10 separate platforms (Zendesk, Freshdesk, Zoho, Salesforce and others). The USD 20M "before" figure is footnoted as scaled to current order numbers at the historical cost of resolution; the page does not say how the USD 9M was computed, and no annual period is stated. The headline says "85% automation achieved" while the table says 80%+. Nugget is Zomato's own product, so these are company-reported, unaudited marketing figures. No "May 2025 launch" or "X million interactions a month" figure appears on Nugget's pages. Verification: page read 16 Nov 2026.
  - Source: Zomato x Nugget case study, Nugget (by Zomato), updated 27 Jul 2026, https://www.nugget.com/resources/zomato-case-study/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: corrected: only the USD 20M baseline is footnoted as scaled; the original said both cost figures were. Headline figures on the page: AHT down 30%, cost down USD 10M+.

C29. Zomato's refund path, "Zia" in that case study, is a fixed pipeline: retrieve the order, analyse customer images (spills, tampered packaging), look up the policy, make the refund decision and write the reply. Nugget says image analysis automates up to 70% of refunds. The chat agent detects intent in real time and can trigger escalation, cancellation or a refund.
  - Details: Every AI chat is audited, with real-time analytics, and the patterns found feed new automation logic. Human agents get "Agent Co-Pilot": customer profile, issue diagnosis, a recommended resolution and auto-written summaries. Multi-model orchestration picks a text, vision or speech model per interaction to balance accuracy and cost. The page does not state refund limits, approval thresholds, guardrails or handoff rules. Verification: primary page read; company-reported.
  - Source: Zomato x Nugget case study, Nugget (by Zomato), updated 27 Jul 2026, https://www.nugget.com/resources/zomato-case-study/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: core.
  - Verified: confirmed (Zia stands for Zomato Interactive Assistant; the page says it runs several LLMs in parallel and balances accuracy and cost per ticket).

C30. Nugget's own timeline says Zomato used 8 external tools for customer interactions in 2020; Nugget was created inside Zomato in 2021 to unify customer-experience operations; production conversational AI followed in 2022; in 2023 it expanded to Hyperpure and Blinkit, with more than USD 10M in operational savings that year; in 2024 it became an "agentic ecosystem"; in 2025 it opened to outside enterprises; and in 2026 it serves BFSI (banking, financial services and insurance), logistics, retail, healthcare and D2C (direct-to-consumer) brands.
  - Details: Platform claims: 2.2 billion+ "interactions at scale" (no period given); 85% "automation coverage" (labelled efficiency across teams; not a resolution rate); 2,000+ apps built; a 99.9% uptime SLA (rolling 18-month average). Engineering claims: a "4-layer LLM fallback" with audit logging; per-tenant isolation; zero data retention; logos for AICPA SOC, ISO 42001, ISO 27001 and ISO 27701, with no scope or dates. The product includes an agent builder ("Builder"), pre-launch "Evals" across every path and edge case, and conversation "Insights". The pages do not name Eternal (Zomato's parent company). The reported May 2025 public launch is consistent with "2025: opened to enterprises" but its month could not be verified (no X/LinkedIn access). Verification: about and home pages read.
  - Source: About Nugget, Nugget (by Zomato), undated (© 2026), https://www.nugget.com/about/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: corrected: the 2.2 billion+ figure is labelled interactions, not conversations; the 2026 sector is BFSI, not just banking and finance; Builder, Evals and Insights were confirmed on https://www.nugget.com/.

C31. Nugget's voice-AI guidance argues for judging voice agents on tail latency (P95/P99) and time to the start of the reply, not on averages. It treats endpointing (deciding the caller has finished) and barge-in (stopping playback and re-planning when the caller interrupts) as first-class latency problems.
  - Details: It suggests a target band of roughly 500–1,200 ms for the gap between the caller finishing and the reply starting. Replies faster than about 500 ms can feel rushed, and gaps beyond about 1.5 s feel frozen. It gives an example of an overly cautious endpointer that waits 800 ms of silence, and suggests conversational fillers while backend calls run. This is vendor guidance with no Zomato or Blinkit production latency figures. Verification: page read.
  - Source: Voice AI Latency: Why the Industry Is Measuring the Wrong Metric, Nugget (by Zomato), 28 Sep 2026, https://www.nugget.com/resources/voice-ai-latency/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed (its illustrative tail example is in V7).

C32. Swiggy Instamart (Swiggy's quick-commerce grocery service) handles more than 40,000 customer claims a day. They fall into five categories: wrong item, expired item, bad quality, damaged item and packaging. They are checked by an Image Validation Model (IVM), a LangGraph StateGraph with four stages: ingestion, image download, deterministic category routing, and output aggregation.
  - Details: Within each category handler, a vision-language model compares customer photos with catalog images and the customer's comment, and returns valid, invalid or ambiguous. That verdict is only one input to a business rules engine that also sees fraud scores and confidence. The engine approves, rejects or escalates, and ambiguous cases go to human agents. Gemini 2.5 Flash handles four visual categories. For expiry claims, GPT-4o reads the photo while AWS Textract OCR plus a GPT-4o parsing call runs in parallel, and the OCR date wins. Multi-image rules run in code: any valid image validates the claim, unless no image is relevant, which overrides the result to invalid. Claims whose images all belong to another category are flagged as miscategorised. The system has run at 40K+ claims a day for more than six months. Verification: primary post read 16 Nov 2026.
  - Source: Building Production-Scale Visual AI for Claims and Returns at Swiggy Instamart, Swiggy Bytes (Swiggy engineering blog), 16 Jun 2026, https://medium.com/swiggy-bytes/building-production-scale-visual-ai-for-claims-and-returns-at-swiggy-instamart-a0918a0abf28 [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The customer's comment is context only, never proof; the post states the aim of sending only genuinely ambiguous claims to people but does not spell out the escalation rules. Gemini 2.5 Flash and the dated GPT-4o snapshots are now deprecated (V2, V3).

C33. Swiggy's Reverse Quality Check (RQC) runs after a return pickup. It compares the delivery executive's photos with the customer's claim photos and returns Match, Not Match or Ambiguous. A Not Match or Ambiguous result nudges the delivery executive to retry, up to two attempts, before manual review; if the model is unavailable, the claim escalates instead of blocking the delivery executive. Its False Not Match rate went from 60% at launch to 23% after prompt iteration and 17% after automated prompt optimization against a labelled set of human-verified production decisions.
  - Details: Reported results (company-reported, no time windows): 98.5% accuracy, with class balance not stated (a visible reader comment raises class imbalance); more than 5,000 tickets a day resolved without humans; CSAT up 6%; and 20,000 fewer image-validation tickets a week. Before RQC, 10–15% of returned orders were wrong or short. About 60% of early Not Match or Ambiguous results came from bad photos. It runs as an AWS Lambda function with Gemini 2.5 Flash, sending both image sets in one prompt. The post says every IVM and RQC decision is traced (which handler ran, cost per call), names MLflow tracing in its IVM deployment section, and alerts when error rates pass a threshold. The prompt-optimisation section links to dspy.ai but the text names no tool. Verification: primary post read.
  - Source: Building Production-Scale Visual AI for Claims and Returns at Swiggy Instamart, Swiggy Bytes, 16 Jun 2026, https://medium.com/swiggy-bytes/building-production-scale-visual-ai-for-claims-and-returns-at-swiggy-instamart-a0918a0abf28 [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: MLflow is named for IVM's deployment, and the per-decision tracing applies to both systems; the original placed MLflow under RQC alone. The labelled set's source (human-verified production Match/Not Match decisions) was added.

C34. Swiggy chose models per task from production and benchmark evidence. On a human-verified RQC evaluation set, Gemini 2.5 Flash had the best accuracy, cost and speed. GPT-4o was about 13x costlier with a P90 latency of 30.6 s, and Claude Sonnet 4 produced about 3x more false Not Match calls. Swiggy's stated principle is to keep logic and financial decisions deterministic and use the model only for visual judgment.
  - Details: Failures behind the design: a single generic prompt did poorly, so the system was split into category handlers. Early versions approved some claims on the customer's story alone, which led to a "visual evidence first" rule. Lighting caused most early false Not Match results. One misread digit can flip an expiry date, which led to the dual-path design. GPT-4o's content filters refused some categories, such as tobacco. Claude Sonnet 4 misidentified objects. Gemini overreacted to reflections. Manual prompt tuning hit diminishing returns. RQC applies 11 written principles, for example ignoring colour shifts caused by lighting. Verification: primary post read. The model versions are mid-2026 choices and will change.
  - Source: Building Production-Scale Visual AI for Claims and Returns at Swiggy Instamart, Swiggy Bytes, 16 Jun 2026, https://medium.com/swiggy-bytes/building-production-scale-visual-ai-for-claims-and-returns-at-swiggy-instamart-a0918a0abf28 [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (the IVM comparison used production error rates, shown only as a table image; the human-verified set was RQC's). All three compared models have since changed status: Gemini 2.5 Flash is deprecated (V2), the dated GPT-4o snapshots shut down 14 Jan 2027 (V3), and Claude Sonnet 4 is retired (V1).

C35. Swiggy's "DE Dost" is a generative-AI onboarding companion in the delivery-executive (rider) app. It answers questions about SOPs, earnings and payouts, app navigation, shifts and support channels in eight languages (English and seven Indian languages).
  - Details: **Routing:** a sentence-embedding encoder, not an LLM classifier, routes general knowledge-base questions apart from personal diagnostic ones (incentives, minimum guarantee). The stated reasons are latency, cost and misrouting risk. **Knowledge and retrieval:** the KB is written as tagged question-and-answer pairs, not chunked paragraphs. Retrieval mixes cosine similarity with containment and Jaccard lexical scores, weighted by a tunable β, to handle jargon such as "MG" and "COD". **Language:** queries are normalized to English internally, and domain terms are protected from translation. **Evaluation:** an LLM-as-judge scores correctness 0–5 against gold answers and follow-up relevance 0–3. About 200 questions × 2 fleet types × 2 payout types give about 800 test cases per language. Macro accuracy is trending at 90% or above. **Latency:** about 15 s in the pilot. Merging five sequential micro LLM calls into structured prompts set a P50 target of 4.5 s (under a 6 s goal); no measured final value is given. **Lesson:** follow-up suggestions the KB could not answer broke riders' trust, so grounding became a hard rule. The post says nine languages in one place and eight in another. Verification: primary post read.
  - Source: DE Dost: Teaching Machines to Be a Friend on the Last Mile, Swiggy Bytes, 17 Jul 2026, https://medium.com/swiggy-bytes/de-dost-teaching-machines-to-be-a-friend-on-the-last-mile-a4175e0f7066 [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The eight are English, Hindi, Kannada, Marathi, Malayalam, Telugu, Tamil and Gujarati; the five calls were intent classification, rephrasing, response generation, follow-up selection and translation. More router detail is in V8.

C36. Instacart's customer-support chatbot handles common order issues (missing items, delivery delays, refund questions, membership). Instacart scores it with LACE (LLM-Assisted Chatbot Evaluation) on five dimensions: Query Understanding, Answer Correctness, Chat Efficiency, Client Satisfaction and Compliance. Each criterion is a True/False check with a written rationale, and the criterion results are aggregated into a session score (the method is not stated).
  - Details: Three judge designs were compared: direct single-pass prompting; "agentic reflection", where the judge revises its own verdict; and "agentic debate", where a customer agent with a highly critical mindset and a support agent that defends the bot assess the chat independently and in parallel, and a judge agent decides after seeing both. Debate worked best: near-perfect on simple criteria and above 90% accuracy on context-dependent ones. No comparable figures are given for the other two designs. Human raters scored a selected set with the same criteria, and the criteria were reworded until they agreed. No kappa or agreement number is reported. LACE feeds dashboards with failed-chat drill-downs and topic-stratified sampling. In one example it caught the bot ignoring a "continue where we left off" request and repeating itself. Verification: primary post read.
  - Source: Turbocharging Customer Support Chatbot Development with LLM-Based Automated Evaluation, Instacart Tech, 11 Jun 2025, https://tech.instacart.com/turbocharging-customer-support-chatbot-development-with-llm-based-automated-evaluation-6a269aae56b2 [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the post says criterion scores are "aggregated" into a session total, not summed; the debate roles were stated more exactly.

C37. Instacart's LACE lessons: binary criteria were more consistent and closer to human judgment than a 1–10 scale; free-form reasoning should happen before, and apart from, strict JSON formatting, because forcing JSON hurt reasoning quality; subjective criteria such as conciseness are kept as rough checks rather than tuned endlessly; fixing the chatbot often pays back more than refining vague criteria; and judges tend to flag several criteria when only one is truly at fault, so the team tries to identify the primary issue.
  - Details: Markdown-structured prompts reduced output variability. For context-dependent criteria, the team is exploring retrieval-built prompts so the judge prompt is not overloaded. Verification: primary post read.
  - Source: Turbocharging Customer Support Chatbot Development with LLM-Based Automated Evaluation, Instacart Tech, 11 Jun 2025, https://tech.instacart.com/turbocharging-customer-support-chatbot-development-with-llm-based-automated-evaluation-6a269aae56b2 [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the post adds that LLMs often judge brevity more strictly than humans).

C38. Instacart launched Clementine on 9 Sep 2026, an AI shopping assistant that plans meals, builds carts from chat, photos or recipes, reorders "my usuals" and surfaces deals. It has partnerships with Anthropic, OpenAI and Google, so grocery conversations started in Claude, ChatGPT, Gemini or AI Mode in Google Search can be finished on Instacart. "Cart Assistant" is a white-label version for grocers' own sites.
  - Details: Clementine is available to most US and Canadian customers. Order changes, support and refunds are not mentioned, and no model is named. Instacart says Clementine orders contain more items than its typical basket and are above its USD 115 average basket (as of 30 Jun 2026; no method given). Scale as of 31 Dec 2025: more than 1.6 billion lifetime orders and a catalog of more than 2 billion items. The release also cites nearly 100,000 stores across more than 2,200 retail banners, with no as-of date. Verification: primary release read at company.instacart.com; the www.instacart.com/pressreleases URL returned 404.
  - Source: Meet Clementine: Instacart's AI Shopping Assistant..., Instacart, 9 Sep 2026, https://company.instacart.com/pressreleases/meet-clementine-instacart-s-ai-shopping-assistant-that-takes-what-s-for-dinner-off-your-plate [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: corrected: only the lifetime-orders and catalog figures are dated 31 Dec 2025; the store count is undated.

C39. Uber Eats' Cart Assistant (beta in 2026) turns a text prompt or an image into a draft grocery cart for the user to review. It is a multi-prompt state graph in which each LLM call has one narrow job with structured output. Deterministic components handle retrieval, price and deal enforcement, quantity arithmetic, validation and cart assembly. Guardrails run as stages inside the graph, not as a final moderation pass.
  - Details: LLM stages: cart-plan generation, rubric-based relevance judging, part of quantity selection, and shopper-facing text. Deterministic checks: schema, enum values, price limits, quantity math, eligibility and availability. LLM checks: whether the request is in scope, attempts to override the system, and whether the text is faithful to the chosen products. Evaluation uses deterministic verification plus a multimodal LLM judge calibrated with human input, on curated synthetic and anonymized production cases. No metrics are reported, and no framework is named. Verification: primary post read.
  - Source: Cart Assistant: Agentic Grocery Shopping on Uber Eats, Uber Engineering, 16 Jun 2026, https://www.uber.com/us/en/blog/uber-cart-assistant/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (price and deal enforcement uses constraint optimization; retrieval goes through search and catalog APIs).

C40. Uber's Secure AI framework (6 Nov 2026) governs agents in three layers: provisioning, runtime enforcement and continuous assurance. Its components are the AI Registry (each agent's identity, owner, persona, permitted intents, constraints and risk tier); Argus, which analyses code, prompts, configs, dependencies, tool paths and third-party MCP servers; AI Guard, the policy decision point, which uses small, locally hosted models; and Agent Guard hooks, which call AI Guard and enforce its verdict before an action proceeds.
  - Details: "Behavioral authorization" can deny an action even when the agent, the user and the tool all have valid permissions, if the action does not fit the user's request, the agent's intents or the session history. Prompt provenance links privileged actions back to what the user actually asked. Stated trade-offs: false blocks versus safety (calibrated per agent); latency and cost (guards run in parallel and use small models); onboarding friction (Argus pre-generates personas and intents). The most effective mitigation was restricting agents to explicit intents. There are no numbers and no customer-support example. Verification: primary post read.
  - Source: Securing AI Agents: Lessons From Real-World Deployment, Uber Engineering, 6 Nov 2026, https://www.uber.com/us/en/blog/securing-ai-agents/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. Extra detail from the post: the Registry also records dependencies; Argus scans the monorepo for unregistered agents and evaluates models before deployment; per-agent calibration uses shadow-mode deployment and traffic replay; enforcement points are the Agent Guard hooks together with LangFx or the AI Guard SDK.

C41. Uber's public engineering material does not describe its customer-support agent. A 16 Nov 2026 Michelangelo post says only that ML helps power "the customer service chatbot", without metrics. It describes Uber's GenAI Gateway as providing logging and auditing, cost guardrails with usage attribution, safety and policy guardrails, and PII detection and redaction before any request reaches external LLMs.
  - Details: Two listing pages of the Uber engineering blog (24 posts, Jun–Nov 2026) show no support-automation post. The earlier research round found only Cart Assistant and agent-security posts. Verification: post and listing pages read.
  - Source: From Predictive to Generative – How Michelangelo Accelerates Uber's AI Journey, Uber Engineering, 16 Nov 2026, https://www.uber.com/us/en/blog/from-predictive-to-generative-ai/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: niche.
  - Verified: confirmed. Listing page 1 (https://www.uber.com/us/en/blog/engineering/) covers 1 Oct–16 Nov 2026 and page 2 covers 25 Jun–22 Sep 2026, 12 posts each, none on support automation. Page 1 includes an MCP Gateway post (V5) and an internal legal redlining-agent post.

C42. Deliveroo (owned by DoorDash since Oct 2025) runs customer chat agents that must answer in a defined company tone (professional, empathetic, unbiased), and applies the same tone policy to its partner-facing and rider-facing agents. They run on an in-house AI Agent Platform (MCP integrations, workflow orchestration, several model providers, an evaluation SDK for offline and online pipelines, tracing built in). Its "Governance as Code" is partly in place and partly planned. In place: a standard model-versioning policy whose adherence shows on the AI Hub; an AI Inventory that updates automatically and holds per-model risk assessments; and an AI Hub for tracing, with retention set per team and sensitive traces behind access controls. Planned: enforcing versioning through MLOps, which would block non-conforming models from staging; versioned, reviewed policy datasets from legal and privacy teams; and a common dataset to benchmark every agent against the tone policy.
  - Details: No numbers and no named regulation. A separate Deliveroo post (16 Feb 2026, https://deliveroo.engineering/2026/02/16/demystifying-ai-agents.html) is a write-up of an external Go workshop that built a RAG application and an MCP client and server, not a production case. Verification: both posts read.
  - Source: Unlocking AI innovation through automated governance, Deliveroo Engineering, 27 Feb 2026, https://deliveroo.engineering/2026/02/27/unlocking-ai-innovation-through-automated-governance.html [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the original presented MLOps enforcement and the policy datasets (including a tone benchmark) as working; the post describes them as work in progress or proposals.

C43. Wolt (owned by DoorDash) has no public engineering post on a support agent. Its tech-blog listing on 16 Nov 2026 showed four 2026 posts on embeddings, data science, an internship and a storefront SDK.
  - Details: Negative finding. Only the first listing page was read, and older posts may exist.
  - Source: Wolt tech blog listing, Wolt, accessed 16 Nov 2026, https://careers.wolt.com/en/blog/tech [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: niche.
  - Verified: confirmed (the four posts are dated 20 Jan to 3 Feb 2026).

C44. Delivery Hero's Q3 2026 trading update (28 Oct 2026) lists "driving efficiencies leveraging AI" as a cash-flow lever but gives no numbers on customer service. It also shows a public tender offer timeline: announcement of intention to make the offer on 16 Jul 2026, offer document on 27 Aug 2026, acceptance period 27 Aug to 5 Nov 2026, additional acceptance period 11–24 Nov 2026, and expected closing in the second half of 2027.
  - Details: The slide says Delivery Hero and Uber "operate independently until closing" and refers to the "Bidder" without naming it. That the bidder is Uber is an inference from that line. Delivery Hero's tech blog and newsroom returned HTTP 403. Talabat's Medium tech blog has no post after 2022 in its feed, and Glovo's has none after 2024. No primary Delivery Hero or Talabat support-agent source was found. Verification: PDF text extracted with PDFKit.
  - Source: Delivery Hero Q3 2026 Trading Update, Delivery Hero SE, 28 Oct 2026, https://ir.deliveryhero.com/media/document/75a92c45-41dd-486c-8ffd-accde4e06ba0/assets/Delivery_Hero_Q3_2026_Trading_Update.pdf [type: other]
  - Confidence: medium. Volatile: yes. Relevance: niche.
  - Verified: confirmed. The slide also lists a joint reasoned statement (2 Sep 2026), an offer amendment in which the bidder waived Argentina merger-control clearance (21 Oct 2026) and a supplementary statement (27 Oct 2026). Feeds re-checked: Talabat's newest post is 27 Jun 2022 (https://medium.com/feed/talabat-tech); Glovo's is 2 Dec 2024 (https://medium.com/feed/glovo-engineering). The 403s were not re-checked.

C45. Grab's SOP-driven LLM agent framework (25 Apr 2025) stores each standard operating procedure as a tree of action and decision nodes, built in a visual editor and compiled into indented natural-language steps, with external calls marked as `@function_name` (for example `@get_order_detail`). A planner walks the tree depth-first and generates the prompt for each step; a worker agent decides each step from the latest data; a user agent handles multilingual chat and out-of-order user input; and a state stack lets execution pause and resume, for example for human intervention.
  - Details: Hallucination control comes from compressing context and strictly limiting which APIs each step can see. Examples given are a customer-support process and risk-operations investigations. Reported results (self-reported, few definitions): more than 99.8% accuracy in initial real-world evaluations; account-takeover investigations cut from 23 to 3 minutes, with 87% of cases automated and a "0 false rate"; fraud investigations with handling time down 45% and 300+ person-hours saved a month; and apps built up to 10x faster. Verification: primary post read.
  - Source: Introducing the SOP-driven LLM agent frameworks, Grab Engineering, 25 Apr 2025, https://engineering.grab.com/introducing-the-sop-drive-llm-agent-framework [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the planner also backtracks; the fraud use case also reports a "0 false rate").

C46. Grab's 2026 agent platform includes a FastAPI service template with a LangGraph ReAct loop and a 30 s default timeout per step; tools on remote MCP servers that agents discover at runtime (50+ servers registered); a single OpenAI-compatible GrabGPT gateway handling billions of tokens a month; OpenTelemetry tracing; and an evaluation endpoint with ROUGE, BLEU and LLM-as-judge scorers over golden cases.
  - Details: 500+ services run on the framework, and there are "a few hundred agents". Its worked example is an internal Tech Infra Support Bot that answers from docs, runbooks and Slack, and routes unresolved tickets to a human with the context attached. A separate account-manager assistant, Jarvis Pro (21 Aug 2026), routes before it answers: an LLM classifies each request against a routing guide, then loads only that route's context with capped tool calls. It routed 99.4% of 351 labelled prompts to the expected safe route, and raised average rubric scores from 78.5 to 91.0 on a 150-case subset of a 501-case suite (offline only). No Grab consumer-support LLM agent post was found in the blog's 2024–2026 listing. Verification: posts and listing read.
  - Source: Agent platform (Part 1): How we help Grab build and run AI agents at scale, Grab Engineering, 24 Jul 2026, https://engineering.grab.com/how-grab-builds-and-runs-ai-agents-at-scale [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed for both posts (Jarvis Pro: https://engineering.grab.com/jarvis-pro-route-firsr-answer-later). The rubric is 0–100, and Grab says these are offline launch-readiness results, not production impact; the graphs also use a retry policy. The listing check for consumer-support posts was not repeated.

C47. iFood's Ailo (Brazil) is a consumer discovery and ordering agent, not a support agent. The user chats, and Ailo shows a carousel of items based on order history and context, with checkout in the iFood app. It is on WhatsApp across Brazil and in the app in 5 cities.
  - Details: Reported results (company-reported, no windows or samples): Ailo users create about 2x more carts than users of the standard app; 80% of surveyed users find it useful when undecided (both 6 Nov 2025); and a 40% lift over the app's standard search among early users, metric and baseline undefined (19 Sep 2025). Latency was 16 s or more at first. Fixes were fast paths for simple messages (a greeting no longer triggers a deep search) and visible progress during long searches (6 Nov 2025). In a live demo for international investors, the agent showed a cookie when a user asked for a hamburger, which iFood blamed on a small catalog taxonomy classification error; iFood says it should have involved real users from day zero, and that the agent never overrides the user's decision without permission (19 Sep 2025). Verification: both primary posts read (Portuguese).
  - Source: Ailo: de experimento a produto com propósito, iFood Tech, 6 Nov 2025, https://medium.com/ifood-tech/ailo-de-experimento-a-produto-com-prop%C3%B3sito-f3341046bf29 ; IA do iFood: os bastidores da construção do produto, iFood Tech, 19 Sep 2025, https://medium.com/ifood-tech/ia-do-ifood-os-bastidores-da-constru%C3%A7%C3%A3o-do-produto-a35478a01f1f [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: corrected: the 40% figure, the failed demo, the day-zero lesson and the user-autonomy stance are in the 19 Sep 2025 post, not the cited 6 Nov 2025 one (URL added); latency was "16 seconds or more", not "above 16 s"; the demo item was a cookie offered for a hamburger request.

C48. Meituan's WOWService technical report describes a multi-agent LLM system deployed on the Meituan App, mainly in its intelligent customer-service system. A main agent controls the dialogue and calls specialized sub-agents as tools (for example outbound calling and multimodal understanding), and a "Handoff" mode passes the task and context between agents. Training runs continued pre-training, then SFT, then DPO, then RL; good online cases become positive samples, bad cases are analysed and rewritten into preference pairs, and business rule bases are mixed into training, with RL used to improve rule adherence.
  - Details: The abstract reports User Satisfaction Metric 1 down 27.53% and Metric 2 up 25.51%, without defining them. Meituan's blog says WOWService beat the base model on 11 business metrics, without values, and that a small model trained on 10% of the annotation data matched traditional methods. Escalation to humans is not described. Dates: arXiv v1 15 Oct 2025, v2 14 Jan 2026; blog 21 Nov 2025. Verification: arXiv abstract and blog read.
  - Source: Higher Satisfaction, Lower Cost: A Technical Report on How LLMs Revolutionize Meituan's Intelligent Interaction Systems, arXiv 2510.13291, 15 Oct 2025, https://arxiv.org/abs/2510.13291 [type: paper]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed. Blog: https://tech.meituan.com/2025/11/21/LongCat-Interaction-WOWService.html (it names the 11 metrics, RR, SER, QR, FSR, AVG_F1, RF, SR_Acc, UR, DS_Acc, USM1 and USM2, and says the system covers dozens of internal business scenarios; the abstract says it is deployed on the Meituan App). The training stages, agents-as-tools design and preference pairs were checked in the full paper (https://arxiv.org/html/2510.13291v2), which states a goal of fewer transfers to human agents but describes no escalation mechanism; its Handoff is agent-to-agent.

C49. Meituan's VitaBench is an interactive benchmark for agents built on food delivery, in-store dining and online travel. It has 66 tools written as Python functions in a dependency graph that encodes the domain rules, and 400 tasks (300 single-scenario, 100 cross-scenario). An LLM user simulator (GPT-4.1) plays personas built from de-identified platform data, and a rubric-based sliding-window evaluator (Claude-3.7-Sonnet) checks atomic rubric items across the whole trace with a strict all-or-nothing verdict; its agreement with human annotators is Cohen's κ 0.828.
  - Details: Best reported Avg@4: 30.0% cross-scenario and 48.3% single-scenario (o3, high reasoning effort). The README says the best model reaches 32.5% cross-scenario. Pass@4 reached about 60%, while Pass^4 was close to 0%. A realistic user simulator lowered scores 15–25 points compared with no user interaction. Errors were 61.8% reasoning, 21.1% tool and 7.9% interaction. It is an ICLR 2026 benchmark and MIT-licensed. Verification: Meituan blog (2 Nov 2025), GitHub README and arXiv abstract read (v1 30 Sep 2025, v2 17 Oct 2025; the abstract says the best models reach only 30% on cross-scenario tasks and under 50% on single-scenario ones).
  - Source: VitaBench (LongCat team announcement), Meituan Technology, 2 Nov 2025, https://tech.meituan.com/2025/11/02/LongCat-VitaBench-Agent.html (paper: https://arxiv.org/abs/2509.26490) [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The README's January 2026 news says an updated version shipped with rectified datasets and tools, upgraded evaluation models and updated metrics, and that the paper was accepted to ICLR 2026; treat the 2 Nov 2025 numbers and the Claude-3.7-Sonnet evaluator as the first release (that model is retired on Anthropic's API, V1).

C50. VitaBench 2.0 (29 Jun 2026) tests long-term personalization. Each simulated user's history averages a span of 1,580 days and about 2,093 interaction events, with more than 48 preference changes per user. It has 56 simulated users, 66 tools and 2,000+ dynamic preferences across food delivery, in-store and travel; compares "agentic" memory (the agent curates its own profile), RAG memory and full-history context; and includes tasks where the agent must ask clarifying questions before acting.
  - Details: Task count: the blog says 819 executable tasks; the README says 771 subtasks. Top result: Claude Opus 4.6 (thinking) at 0.503 Avg@4 with full context. On proactive tasks, the Claude family's average fell from 46.0 to 27.4. Agentic and RAG memory often did worse than simply giving the full history. Thinking mode did not reliably help personalization. Models rarely asked clarifying questions. Paper: arXiv 2605.27141; MIT licence. Verification: blog and README read.
  - Source: VitaBench 2.0 (LongCat team announcement), Meituan Technology, 29 Jun 2026, https://tech.meituan.com/2026/06/29/LongCat-VitaBench-2.0.html [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The blog gives the top score only as just above 0.5; the 0.503 figure is in the README table (https://github.com/meituan-longcat/vitabench-2.0), where DeepSeek-V4-Pro leads non-thinking models at 0.456. The 66-tools figure is in the blog only. arXiv v1 is dated 26 May 2026; its abstract gives no numbers.

C51. Meituan's Agent Evaluation White Paper (10 Sep 2026) organizes evaluation into four modules: offline evaluation as a pre-release regression gate (catches known problems), online evaluation and monitoring (A/B tests, shadow mode, patrol inspections; catches unknown ones), case mining and attribution, and observability. It runs two loops, one improving the agent and one recalibrating the evaluation itself, and splits evaluation sets into golden, must-pass, bad-case and challenge subsets, with binary rubrics and repeated trials per task.
  - Details: It recommends traces that can reproduce any bad case, regression gates in CI/CD with a veto for safety and data-accuracy checks, and checking whether the evaluation is wrong before changing the agent. It keeps random sampling to catch unanticipated failures. Online monitoring tracks tool success rates, token costs and the mix of task types; the challenge set must be refreshed to match live traffic. Process-level metrics (for example skill-call success or data-merge accuracy) show which step failed when an end-to-end rate drops. Its worked example is a merchant analytics agent, not customer service. Verification: blog read.
  - Source: Agent Evaluation White Paper Series 01: Agent Evaluation Overview, Meituan Technology, 10 Sep 2026, https://tech.meituan.com/2026/09/10/Agent-Evaluation-White-Paper-01.html [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (repeated trials are reported as Pass@k; a gate outside the pipeline is called advisory only).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified (16 Nov 2026) |
|---|---|---|---|---|---|---|---|
| VitaBench | https://github.com/meituan-longcat/vitabench | Interactive agent benchmark for food delivery, in-store and travel: 66 tools (27 write, 33 read, 6 general), 400 tasks, LLM user simulator, rubric sliding-window evaluator | no tagged releases; README news for 2026-01: updated version with rectified datasets and tools, upgraded evaluation models and updated metrics | MIT | ~184 (16 Nov 2026) | ICLR 2026 (README); arXiv 2509.26490 (v2 17 Oct 2025); run with `vita run --domain delivery` (or `[delivery,instore,ota]`) | confirmed; the January 2026 note was made more precise |
| VitaBench-2.0 | https://github.com/meituan-longcat/vitabench-2.0 | Long-term, multi-session personalization and memory benchmark (56 users, 771 subtasks) | no tagged releases; released 2026-06 (README); arXiv v1 26 May 2026 | MIT | ~84 (16 Nov 2026) | arXiv 2605.27141; built on VitaBench, which adapted part of tau2-bench; memory backends include full context, rewrite (agentic) and rag, plus null, groundtruth and rag_cache | confirmed |
| promptfoo | https://github.com/promptfoo/promptfoo | CLI and library for testing and red-teaming prompts, agents and RAG; CI integration | 0.125.1, marked Latest on the GitHub releases page, dated 25 Oct (year not shown; 2026 assumed) | MIT | ~27.3k (16 Nov 2026) | DoorDash's 2024 regression gate per ZenML [secondary, unverified: C7] | corrected: version filled in from https://github.com/promptfoo/promptfoo/releases (the npm page returned 403) |
| GEPA | https://github.com/gepa-ai/gepa | Reflective prompt optimizer; also `dspy.GEPA` | gepa 0.1.4 on PyPI, 15 Jul 2026; GitHub releases section empty; paper v2 14 Feb 2026 | MIT | ~7.5k (16 Nov 2026) | Reported for tuning DoorDash's judges [secondary, unverified: C20] | corrected: version filled in from https://pypi.org/project/gepa/ |
| Nugget (Zomato) | https://www.nugget.com/ | Support and customer-experience platform built at Zomato: chat and voice agents, Builder, Evals, Insights, agent copilot | SaaS; Zomato case updated 27 Jul 2026 | proprietary | n/a | Claims a "4-layer LLM fallback", 85% "automation coverage" and 2.2 billion+ interactions | confirmed |
| DoorDash Agentic Ordering (CLI + Corporate Ordering MCP) | https://developer.doordash.com/mcp | DoorDash-hosted MCP server plus CLI that let agents find items, build carts, order and track | limited beta; MCP waitlist opened and CLI beta widened on 30 Sep 2026 | proprietary | n/a | Per-user OAuth for the MCP server; no public tool list, scopes, MCP spec version or rate limits | corrected: the CLI beta was widened, not opened, on 30 Sep 2026 |
| AWS contact center ("Connect Customer") + Lex + Bedrock (Knowledge Bases) | https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ | Contact center, phone menu and managed RAG used for DoorDash's Dasher voice bot | managed services; versions not applicable | proprietary | n/a | Claude 3 Haiku retired on Anthropic's API 20 Apr 2026 and past end of life on Bedrock's US regions since 10 Sep 2026 (V1) | corrected: product name as the page now gives it; Bedrock end of life added |
| LangGraph | https://github.com/langchain-ai/langgraph | Low-level orchestration framework for building stateful agents | 1.2.22 on PyPI, 14 Nov 2026 | MIT | ~45.0k (16 Nov 2026) | Used by Swiggy's IVM (StateGraph) and Grab's agent template (ReAct loop) | corrected: version, licence and stars filled in (were "not checked"); https://pypi.org/project/langgraph/ |

## Case studies

**DoorDash: four public systems, and what the primary sources say about each**

1. Dasher support chat, 2024 [secondary throughout; C5–C7 are unverified]
   - What it does: answers Dasher questions in chat, replacing flow-based resolution paths.
   - Architecture: conversation summary, then similar resolved cases and their KB articles, then the prompt. Tools: API calls that must match the reply text. Guardrails: a two-tier guardrail (a similarity check on every reply, then an LLM evaluator on flagged replies). Human review: a failing reply is regenerated or handed to a person.
   - Evaluation: an LLM Judge over five aspects, calibrated by human sampling; Promptfoo regression gates.
   - Numbers (DoorDash, via ZenML): hallucinations -90%, potentially severe compliance issues -99%, "thousands of Dashers daily"; no baselines.
   - Lessons: most of the quality came from fixing the KB and retrieval. The guardrail's latency was accepted because failures are rare.
   - Date: 2024 (month unverified). URL: https://careersatdoordash.com/blog/large-language-modules-based-dasher-support-automation/ (403 again on 16 Nov 2026).

2. Dasher voice self-service, 2024 (verified, AWS-published)
   - What it does: answers routine Dasher calls by phone.
   - Architecture: AWS contact center (now named "Connect Customer" on the page) and Amazon Lex, Bedrock with Claude 3 Haiku, RAG over the help center through Bedrock Knowledge Bases; no PII to the generative-AI components.
   - Evaluation: a SageMaker test harness runs thousands of tests an hour (50x the old capacity), scoring answers semantically against ground truth.
   - Numbers: 2.5 s or less latency; hundreds of thousands of calls a day; thousands fewer escalations a day; 8 weeks of iteration, ready for live testing in about 2 months.
   - Next step stated: taking actions through the event-driven logistics workflow service.
   - Model status now: Claude 3 Haiku is retired on Anthropic's API (20 Apr 2026) and past end of life on Bedrock's US regions (10 Sep 2026; V1).
   - URL: https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/

3. Support-chatbot simulation and evaluation flywheel, early 2026 [secondary; C8–C9 are unverified]
   - Simulated customers are built from historical transcripts.
   - Order-lookup and refund APIs are mocked (named as examples).
   - Judges are calibrated to human judgment before they are used.
   - A binary hallucination metric is tracked.
   - A case-state layer replaced raw logs in the context.
   - About 90% fewer hallucinations before deployment.
   - InfoQ 13 Mar 2026 (re-read 16 Nov 2026); the DoorDash post returned 403.

4. Ask DoorDash, Text DoorDash and the MCP/CLI (consumer ordering agents, 2026)
   - Verified from DoorDash's own pages:
     - Ask DoorDash launched 11 Jun 2026 (iOS, select US areas).
     - On 30 Sep 2026 Text DoorDash entered US beta, the Corporate Ordering MCP server's limited-beta waitlist opened and CLI beta access widened. Text orders are confirmed in the thread; the MCP server is authorized per user with OAuth; the CLI's recurring-routine example sends suggested orders for approval before checkout.
     - The Q3 2026 release lists these as "a series of AI agents".
     - The Q2 2026 release mentions token routing, for DoorDash's internal AI use.
     - The QCon abstract (16 Dec 2026 talk) confirms specialized agents, routing, a simulator with fixed tool responses, a transcript builder, intent-aware and eligibility-aware rubrics, and a judge calibrated to human reviewers used offline and online.
   - Secondary only (unverified; see the Dropped section): the internal MCP tool layer, three memory types, the 35% latency migration (and its model names), the 50×8 harness, the GEPA judges, +24% and +17%, and 16 s to 2 s reorder.

DoorDash Task A status table (secondary claim → status after verification on 16 Nov 2026):

| Claim | Status |
|---|---|
| 2024 bot: RAG replaced flow-based paths; core-problem summary; similar cases + KB retrieval | Unverified (C5). ZenML re-read: matches. DoorDash post 403 |
| 2024 two-tier guardrail; fail → regenerate or human | Unverified (C6). ZenML matches |
| 2024 hallucinations -90%, compliance -99% | Unverified (C6). ZenML matches; no baselines |
| 2024 LLM Judge, five aspects | Unverified (C7). ZenML matches |
| 2024 Promptfoo regression gate | Unverified (C7). ZenML matches |
| 2024 exact publication date | Unverified; ZenML labels it 2024 and links the careers.doordash.com form of the URL, which 301-redirects to the blocked host |
| 2026 flywheel: simulated customers from historical transcripts | Unverified (C8; InfoQ). The DoorDash QCon abstract confirms a conversation simulator for the ordering agents, not for the support bots |
| 2026 flywheel: order-lookup and refund APIs mocked | Unverified (C8; InfoQ names both as examples). The QCon abstract confirms "fixed tool responses" for the ordering agents |
| 2026 flywheel: judge calibrated against humans | Unverified for the support bots (C8). Confirmed for the ordering agents (C21) |
| 2026 flywheel: about 90% fewer hallucinations before launch | Unverified (C8) |
| 2026 flywheel: case-state layer replaced raw events and logs | Unverified (C9) |
| Ask DoorDash: orchestrator routes to domain agents | Unverified (C17; ZenML, InfoQ). Substance partly confirmed by the QCon abstract (specialized agents, routing scored separately) |
| Ask DoorDash: shared MCP tool layer | Unverified (C17; InfoQ). DoorDash confirms only an external MCP server for corporate ordering (C13) |
| Ask DoorDash: three memory types | Unverified (C18) |
| Ask DoorDash: model migration -35% latency | Unverified (C19). InfoQ gives 35% without naming models; only ZenML names them; "Gemini 3.5 Flash" is not on Google's models page |
| Ask DoorDash harness numbers | Unverified (C20). InfoQ: regression testing from 6 hours to 20 minutes, more than 2,000 automated evaluations a day, +8 points. ZenML adds 50×8, about one employee feedback a day before, errors nearly halved, 11% less reasoning leakage, GEPA, OpenTelemetry and ClickHouse. Components (not numbers) confirmed by C21 |
| Ask DoorDash memory: +24% checkout conversion, +17% basket size | Unverified (C22). DoorDash's newsroom reports different metrics (nearly 50% higher basket value, about 60% more unique items, 5x faster baskets) |
| Grocery reorder 16 s → 2 s | Unverified (C23) |
| Google ADK or A2A | Not mentioned in any source read; InfoQ's Ask article names no framework or model; unsupported |
| Series dates | Launch 11 Jun 2026 (primary); Part 3 is "June 2026" per ZenML; InfoQ covered Parts 1–3 on 13 Jul and Part 6 on 30 Oct 2026; exact post dates unverified |

**Zomato / Eternal: Nugget**
- What it does: Zomato's in-house support and customer-experience platform since 2021, now sold to outside enterprises. It provides multilingual chat and voice agents, refunds and cancellations, a human-agent copilot, audits and analytics.
- Architecture:
  - Multi-model orchestration (text, vision or speech model per interaction, several LLMs in parallel).
  - The "Zia" refund flow: order lookup, then image analysis, then policy lookup, then decision, then reply.
  - A "4-layer LLM fallback".
  - Per-tenant isolation and zero data retention.
  - Guardrails and refund limits are not described.
- Evaluation: every AI chat is audited; "Evals" before launch across every path and edge case.
- Numbers (company-reported via Nugget, unaudited):
  - about 11M tickets a month
  - automation up from about 60% to 80%+ (the headline says 85%)
  - outsourced agents down from 4,000+ to about 1,000
  - average handle time down from 13 to 9 minutes
  - cost down from about USD 20M (scaled to current order numbers) to about USD 9M (basis not stated)
  - CSAT +25%
  - up to 70% of refunds automated by image analysis
  - platform-wide: 2.2 billion+ interactions; 85% "automation coverage"
- Lessons: one omnichannel workspace replaced 8–10 separate tools; image evidence drives refund automation.
- Dates: case updated 27 Jul 2026; Nugget born 2021; opened to enterprises in 2025.
- URLs: https://www.nugget.com/resources/zomato-case-study/ ; https://www.nugget.com/about/ ; https://www.nugget.com/

**Swiggy: Instamart claims and returns (IVM and RQC) and DE Dost**
- What it does: validates 40,000+ photo-backed claims a day and checks returns at pickup. DE Dost answers delivery executives' onboarding questions in eight languages.
- Architecture:
  - IVM: LangGraph StateGraph, deterministic category routing, Gemini 2.5 Flash for four visual categories, GPT-4o plus Textract for expiry. Its verdict goes to a rules engine with fraud scores, which approves, rejects or escalates.
  - RQC: an AWS Lambda function plus Gemini 2.5 Flash, 11 written principles, up to two photo retakes, then manual review; escalate if the model is down.
  - DE Dost: embedding router, question-and-answer KB, hybrid retrieval.
- Evaluation:
  - IVM: production error rates per category. RQC: a human-verified labelled set; automated prompt optimization that targets the false Not Match rate. Both: every decision traced (MLflow named for IVM), with error-rate alerts.
  - DE Dost: LLM-as-judge 0–5 and 0–3 scales over about 800 cases per language.
- Numbers (Swiggy-reported):
  - RQC accuracy 98.5% (class balance unstated)
  - more than 5,000 tickets a day resolved without humans
  - false Not Match rate 60% → 23% → 17%
  - CSAT +6%
  - 20,000 fewer tickets a week
  - DE Dost latency about 15 s in the pilot, with a P50 target of 4.5 s
- Lessons:
  - evidence first
  - deterministic money decisions
  - category-specific handlers
  - ground every suggestion in the KB
  - merge micro-calls
- Model status now: Gemini 2.5 Flash is deprecated and routed to Gemini 3.5 Flash-Lite from 1 Dec 2026 (V2); the dated GPT-4o snapshots shut down 14 Jan 2027 (V3); Claude Sonnet 4 is retired (V1).
- Dates and URLs: 16 Jun 2026 https://medium.com/swiggy-bytes/building-production-scale-visual-ai-for-claims-and-returns-at-swiggy-instamart-a0918a0abf28 ; 17 Jul 2026 https://medium.com/swiggy-bytes/de-dost-teaching-machines-to-be-a-friend-on-the-last-mile-a4175e0f7066

**Instacart: support-chatbot evaluation (LACE) and Clementine**
- What it does: the support bot handles missing items, delays, refund questions and membership. Clementine plans meals and builds carts.
- Architecture: not described for the support bot. Clementine has partnerships with Anthropic, OpenAI and Google for agentic commerce.
- Evaluation: LACE uses five dimensions, binary criteria with rationales aggregated into a session score, and agentic-debate judges (near-perfect on simple criteria, above 90% on context-dependent ones). It is aligned to human raters by iteration, with no kappa reported, and feeds dashboards.
- Numbers: none for support outcomes. Clementine baskets are above the USD 115 average (company-reported, as of 30 Jun 2026).
- Lessons: binary beats 1–10 scales; separate reasoning from JSON; fix the bot before polishing vague criteria.
- Dates: 11 Jun 2025; 9 Sep 2026. DoorDash agreed to acquire Instacart on 29 Oct 2026 (closing expected end-2027 or first half of 2028).
- URL: https://tech.instacart.com/turbocharging-customer-support-chatbot-development-with-llm-based-automated-evaluation-6a269aae56b2

**Uber / Uber Eats**
- What is public:
  - Cart Assistant (grocery cart building), not support.
  - A security framework for agents (AI Registry, Argus, AI Guard, behavioral authorization).
  - An MCP Gateway in front of 800+ MCP servers and 5,000+ tools, where newly discovered tools start disabled (V5).
  - A one-line mention that ML powers Uber's customer service chatbot.
  - The GenAI Gateway's PII redaction and cost guardrails.
- Evaluation (Cart Assistant): deterministic checks plus a multimodal judge calibrated with human input.
- Numbers: none published for support.
- Dates and URLs: 16 Jun 2026 https://www.uber.com/us/en/blog/uber-cart-assistant/ ; 1 Oct 2026 https://www.uber.com/us/en/blog/designing-mcp-gateway/ ; 6 Nov 2026 https://www.uber.com/us/en/blog/securing-ai-agents/ ; 16 Nov 2026 https://www.uber.com/us/en/blog/from-predictive-to-generative-ai/

**Deliveroo and Wolt (DoorDash group)**
- Deliveroo:
  - Agents: customer chat agents in a defined company tone, plus partner-facing and rider-facing agents, on an in-house AI Agent Platform (MCP integrations, orchestration, several model providers, evaluation SDK, tracing).
  - Governance in place: a model-versioning policy, the AI Inventory with risk assessments, AI Hub tracing with team-set retention and access controls, offline and online evals.
  - Governance planned: MLOps enforcement that would block non-conforming models from staging, legal and privacy policy datasets, and a shared tone benchmark.
  - No numbers.
  - 27 Feb 2026, https://deliveroo.engineering/2026/02/27/unlocking-ai-innovation-through-automated-governance.html
- Wolt: no public support-agent material found.

**Delivery Hero, Talabat and Glovo**
- No primary source on support agents could be read. The tech blog and newsroom returned 403 in the original research; Talabat's Medium feed has no posts after 27 Jun 2022 and Glovo's none after 2 Dec 2024.
- The Q3 2026 trading update lists only AI-driven efficiencies, plus a tender-offer timeline with Uber (expected closing in the second half of 2027).
- URL: https://ir.deliveryhero.com/media/document/75a92c45-41dd-486c-8ffd-accde4e06ba0/assets/Delivery_Hero_Q3_2026_Trading_Update.pdf

**Grab**
- What it does: SOP-driven agents for operations, with a customer-support process as a stated example and account-takeover and fraud investigations as production cases. Also an agent platform and the Jarvis Pro account-manager assistant.
- Architecture:
  - SOP tree with a depth-first planner, worker agent and user agent.
  - Limited tools per step.
  - State stack for pausing and resuming around humans.
  - Remote MCP servers (50+), a LangGraph template, a GrabGPT gateway and OpenTelemetry.
- Evaluation: golden cases with ROUGE, BLEU and LLM judges; Jarvis Pro routing at 99.4% of 351 prompts (offline).
- Numbers (Grab-reported): more than 99.8% accuracy (initial); account-takeover investigations 23 → 3 min with 87% automated; fraud handling time down 45%.
- No consumer-support agent post.
- URLs: https://engineering.grab.com/introducing-the-sop-drive-llm-agent-framework ; https://engineering.grab.com/how-grab-builds-and-runs-ai-agents-at-scale ; https://engineering.grab.com/jarvis-pro-route-firsr-answer-later

**iFood (Prosus group)**
- What it does: Ailo is a discovery and ordering agent on WhatsApp and in the app. It is not a support agent.
- Evaluation: user testing (WhatsApp groups of friends and community members), surveys and cart behaviour; no LLM judge described.
- Numbers (company-reported): about 2x carts; 80% find it useful when undecided; a 40% lift over standard search among early users (metric undefined); latency 16 s or more at first.
- Failure: a live investor demo showed a cookie for a hamburger request, blamed on a catalog taxonomy error.
- Dates and URLs: 19 Sep 2025, https://medium.com/ifood-tech/ia-do-ifood-os-bastidores-da-constru%C3%A7%C3%A3o-do-produto-a35478a01f1f ; 6 Nov 2025, https://medium.com/ifood-tech/ailo-de-experimento-a-produto-com-prop%C3%B3sito-f3341046bf29

**Meituan**
- What it does: WOWService is the LLM multi-agent system behind Meituan's intelligent customer service, deployed on the Meituan App.
- Architecture: a main agent with sub-agents called as tools, plus agent-to-agent handoff. Training runs continued pre-training, SFT, DPO and RL, with self-optimization from online cases.
- Evaluation: 11 named business metrics, human-machine evaluation, VitaBench and VitaBench 2.0 as public benchmarks, and an agent-evaluation white paper.
- Numbers: User Satisfaction Metric 1 -27.53%, Metric 2 +25.51% (undefined; the blog calls both improvements).
- Lessons from the benchmarks:
  - Reliability across trials is the gap (Pass^4 close to 0).
  - Realistic simulated users cut scores 15–25 points.
  - Memory add-ons often lose to full history.
- Dates and URLs: arXiv 15 Oct 2025, https://arxiv.org/abs/2510.13291 ; blog 21 Nov 2025, https://tech.meituan.com/2025/11/21/LongCat-Interaction-WOWService.html ; 2 Nov 2025, https://tech.meituan.com/2025/11/02/LongCat-VitaBench-Agent.html ; 29 Jun 2026, https://tech.meituan.com/2026/06/29/LongCat-VitaBench-2.0.html ; 10 Sep 2026, https://tech.meituan.com/2026/09/10/Agent-Evaluation-White-Paper-01.html

## Interview questions

1. **Design the refund path for a food-delivery support agent. Who decides the amount?** (medium)
   - The LLM gathers facts and evidence, classifies the issue and proposes an action.
   - A deterministic policy or refunds engine computes eligibility and the amount, combining caps, fraud score and order state. DoorDash's Q4 2025 letter gives a fraud detector and a refunds-and-credits engine as example Support components; Swiggy's rules engine, which also sees fraud scores, approves, rejects or escalates.
   - Ambiguous cases go to a person, and an audit log records every write.
   - The reply text must match what actually happened.
   - Confirm with the customer when the action is not a pure refund.
2. **How would you test a support agent before launch without exposing customers?** (medium)
   - An LLM customer simulator seeded from historical transcripts or de-identified platform data.
   - Mocked or fixed tool responses (order lookup, refunds).
   - Write a judge for each failure mode and calibrate it against human labels first.
   - Run scenarios × trials and report pass^k.
   - Gate CI on regressions, then use shadow mode or an A/B test.
   - References: DoorDash's QCon abstract (fixed tool responses, human-calibrated judge), VitaBench, Meituan white paper; DoorDash's support-bot simulator [secondary, unverified: C8].
3. **Your support bot misreads order fields and suggests invalid policies after you add more logs to its context. What do you do?** (medium)
   - Context overload is the likely cause.
   - Build a structured case state (a summarized tool history), not raw events.
   - Add a binary hallucination metric and replay failing scenarios in simulation.
   - Reference: DoorDash [secondary, unverified: C9].
4. **Why use a two-tier guardrail, and what does it cost?** (medium)
   - A cheap check (embedding similarity to the knowledge base) runs on every reply.
   - The LLM evaluator runs only on flagged replies, which controls latency and tokens.
   - On failure, regenerate or hand off.
   - Cost: extra latency on the flagged fraction, and false flags.
   - Reference: DoorDash 2024 [secondary, unverified: C6]. Contrast with Uber's small, local guard models that run in parallel, and behavioral authorization.
5. **What latency budget would you set for the voice channel, and how do you meet it?** (medium)
   - About 2.5 s or less end to end (DoorDash/AWS).
   - Measure P95 and P99, not the mean (an agent can average 1.4 s and still take 3.4 s on one call in twenty; V7).
   - Tune endpointing and support barge-in.
   - Use a fast small model, precompute, and run tool calls in parallel with fillers.
   - Keep PII out of the LLM.
   - Merge chained micro-calls (Swiggy's DE Dost chat pilot: about 15 s across five calls).
6. **How do you know your LLM judge is trustworthy?** (hard)
   - Use binary, criterion-specific rubrics with an eligibility step.
   - Report agreement with human labels: VitaBench reports Cohen's κ 0.828 for its first-release evaluator; Instacart reports none.
   - Optimize the judge's prompt against held-out human labels (DoorDash with GEPA [secondary, unverified: C20]).
   - Use the same judge offline and online.
   - Audit the harness and the evaluation for their own bugs (Meituan's white paper).
   - Watch for judges flagging several criteria when one is at fault.
   - Record the judge's model ID; judge models retire (V1).
7. **A claims model reports 98.5% accuracy. Should you ship it to auto-approve refunds?** (easy)
   - Ask for class balance, precision and recall, and the cost of each error type.
   - Track false rejects (Swiggy's false Not Match rate fell 60% → 17%) separately from false approvals.
   - Route ambiguous cases to humans.
   - Keep money decisions in rules that also see fraud signals.
8. **Single agent or orchestrator with domain agents for support plus ordering?** (hard)
   - Start with one agent and narrow tools.
   - Split once domains differ in tools, policies and owners.
   - Examples: Ask DoorDash's orchestrator with domain agents and a shared platform [secondary: C17; specialized agents and separately scored routing confirmed by DoorDash's QCon abstract]; Meituan's main agent calling sub-agents as tools; Grab's SOP trees.
   - Evaluate routing separately from domain skills.
9. **How should external AI agents (in ChatGPT, Claude or a company's Slack bot) place orders or get support?** (medium)
   - A hosted MCP server with per-user OAuth.
   - Company-level access plus individual consent.
   - Spend limits through corporate budgets.
   - Explicit user approval before checkout.
   - Behavioral authorization on actions.
   - A tool gateway where newly discovered tools start disabled, authorization is per tool and PII is redacted from responses (Uber's MCP Gateway, V5).
   - DoorDash's MCP and CLI list no refund or cancellation tools publicly, a sensible first scope.

## Common misconceptions

- **Mistake:** "DoorDash's 49% fewer transfers, 12% FCR gain and USD 3M savings came from its generative-AI voice bot."
  - **Correction:** AWS credits those to the earlier Lex/Connect phone menu. For the generative-AI layer it reports thousands fewer escalations a day and 50x testing capacity.
  - **Source:** AWS DoorDash case study (undated, © 2026).
- **Mistake:** "DoorDash's two ~90% hallucination reductions are the same result."
  - **Correction:** The 2024 Dasher bot's 90% cut is attributed to its guardrail and quality pipeline (with 99% fewer severe compliance issues). The 2026 figure of "about 90%" is attributed to context-engineering changes validated in the simulation flywheel. Both are secondary, unverified against DoorDash's own posts, and have no baselines.
  - **Source:** ZenML (2024 entry); InfoQ, 13 Mar 2026.
- **Mistake:** "Ask DoorDash is DoorDash's customer-support agent."
  - **Correction:** DoorDash describes Ask, Text DoorDash and the MCP server as ordering and discovery agents. Support chatbots are a separate line of work, and none of the 2026 announcements mention support.
  - **Source:** DoorDash newsroom 11 Jun and 30 Sep 2026; Q3 2026 release.
- **Mistake:** "An automation rate of 85% means 85% of issues are resolved by AI."
  - **Correction:** Nugget calls 85% "automation coverage" (efficiency across teams). Its Zomato table says 80%+ automation, against about 60% before generative AI. Neither is a resolution rate, and CSAT is reported separately.
  - **Source:** Nugget about page and Zomato case study (updated 27 Jul 2026).
- **Mistake:** "Let the LLM decide refunds."
  - **Correction:** The primary sources that describe money movement keep it out of the model. Swiggy says financial decisions stay deterministic and its rules engine decides. In Uber's Cart Assistant, prices, deals and quantities are handled in code. DoorDash's letter lists a refunds-and-credits engine as an example Support component, without describing how it decides. Nugget's Zia pipeline has a refund-decision step but does not say what makes the decision.
  - **Source:** Swiggy Bytes 16 Jun 2026; Uber Engineering 16 Jun 2026; DoorDash Q4 2025 letter; Nugget Zomato case study.
- **Mistake:** "pass@k shows reliability."
  - **Correction:** pass@k rewards one success in k tries. On VitaBench, Pass@4 reached about 60% while Pass^4 (all four succeed) was close to 0%. Report pass^k for actions customers depend on.
  - **Source:** Meituan VitaBench post, 2 Nov 2025.
- **Mistake:** "Adding a memory module always improves personalization."
  - **Correction:** In VitaBench 2.0, agentic and RAG memory often scored below simply supplying the full history, and models rarely asked clarifying questions.
  - **Source:** Meituan, 29 Jun 2026.
- **Mistake:** "Use an LLM classifier for every routing decision."
  - **Correction:** Swiggy's DE Dost routes with a sentence-embedding encoder to save about 800 ms and a per-query LLM cost and to avoid misrouting personal payout questions. Grab's Jarvis Pro does use an LLM router, but against an explicit routing guide.
  - **Source:** Swiggy Bytes 17 Jul 2026; Grab Engineering 21 Aug 2026.
- **Mistake:** "Judge accuracy is fine if the prompts look right."
  - **Correction:** Calibrate against human labels and report agreement. DoorDash's QCon talk calibrates against human reviewers, VitaBench reports κ 0.828, and Instacart reports none.
  - **Source:** QCon AI NY 2026 abstract; Meituan; Instacart Tech 11 Jun 2025.
- **Mistake (verifier-added):** "Set temperature to 0 to make the agent deterministic."
  - **Correction:** On Anthropic's API version 2026-10-21, sending `temperature`, `top_p` or `top_k` returns a 400 error, and earlier API versions already reject non-default values on Claude 4.7 and later models. Determinism has to come from deterministic code paths, fixtures and structured outputs (V4).
  - **Source:** Anthropic model deprecations page, accessed 16 Nov 2026.

## What changed recently

- **2024 baseline.**
  - DoorDash's Dasher chat bot used RAG with a two-tier guardrail [secondary, unverified].
  - Its Dasher voice bot was tested live in early 2024 on Claude 3 Haiku. That model was retired on Anthropic's API on 20 Apr 2026 and reached end of life on Bedrock's US regions on 10 Sep 2026.
  - SafeChat+ moderated consumer–Dasher chats (12 Mar 2024).
- **2025.**
  - Grab published SOP-tree agents (25 Apr 2025).
  - Instacart published LACE (11 Jun 2025).
  - GEPA appeared (25 Jul 2025).
  - Meituan released VitaBench (arXiv 30 Sep 2025; blog 2 Nov 2025) and the WOWService report (arXiv 15 Oct 2025; blog 21 Nov 2025).
  - iFood wrote up its Ailo agent (19 Sep and 6 Nov 2025).
  - DoorDash closed Deliveroo (2 Oct 2025) and launched a grocery app in ChatGPT (17 Dec 2025).
  - Nugget opened to outside enterprises.
- **Early 2026.**
  - VitaBench shipped an updated version (rectified data and tools, upgraded evaluation models, updated metrics) and was accepted to ICLR 2026 (Jan 2026).
  - DoorDash's Q4 2025 letter (Feb 2026) framed agents as components of stateful systems, with a refunds-and-credits engine as an example Support component.
  - Deliveroo described governance as code for its agents, partly as plans (27 Feb 2026).
  - InfoQ reported DoorDash's simulation flywheel and case-state fix (13 Mar 2026) [secondary].
  - Anthropic retired Claude 3 Haiku on its API (20 Apr 2026).
  - DoorDash's new global platform had support infrastructure in place (Q1 release, 6 May 2026).
- **Mid-2026.**
  - VitaBench 2.0 appeared on arXiv (26 May 2026), followed by Meituan's blog (29 Jun 2026).
  - Ask DoorDash launched (11 Jun 2026).
  - Anthropic retired Claude Sonnet 4 on its API (15 Jun 2026).
  - Swiggy published its claims system with VLMs and a rules engine (16 Jun 2026).
  - Uber published Cart Assistant (16 Jun 2026).
  - InfoQ covered the Ask DoorDash architecture (13 Jul 2026) [secondary].
  - Swiggy published DE Dost (17 Jul 2026).
  - Nugget updated its Zomato case (27 Jul 2026).
  - DoorDash disclosed token routing for its internal AI use (5 Aug 2026).
- **Autumn 2026.**
  - Instacart launched Clementine with Anthropic, OpenAI and Google partnerships (9 Sep 2026).
  - Claude 3 Haiku reached end of life on Bedrock's US regions (10 Sep 2026).
  - Meituan published its agent-evaluation white paper (10 Sep 2026).
  - DoorDash launched Text DoorDash, opened the Corporate Ordering MCP waitlist and widened CLI beta access (30 Sep 2026).
  - Uber published its MCP Gateway design (1 Oct 2026).
  - OpenAI gave notice that the dated GPT-4o snapshots shut down on 14 Jan 2027 (14 Oct 2026).
  - Claude Sonnet 4 reached end of life on Bedrock (14 Oct 2026).
  - Anthropic's API version 2026-10-21 removed the `temperature`, `top_p` and `top_k` parameters.
  - Delivery Hero's update showed a tender-offer timeline with Uber (28 Oct 2026).
  - DoorDash agreed to acquire Instacart (29 Oct 2026).
  - InfoQ covered the reorder precomputation (30 Oct 2026) [secondary].
  - Uber published its Secure AI framework (6 Nov 2026).
  - DoorDash's QCon talk on its eval loop was announced (by 11 Nov 2026, for 16 Dec 2026).
  - Next: from 1 Dec 2026 Google routes all `gemini-2.5-flash` API requests to `gemini-3.5-flash-lite`.
- **Net effect.** Material from 2023–24 built around one RAG bot is out of date. The 2026 pattern is:
  - orchestrated or SOP-structured agents
  - deterministic money engines
  - simulation with fixture-backed tools
  - calibrated judges used both offline and online
  - pass^k reliability
  - MCP and chat-app channels, behind tool gateways
  - routing across models for cost
  - planned model migrations, because named models retire within one to two years

## Open issues

- **DoorDash primary posts unreadable.** These all returned HTTP 403 again on 16 Nov 2026, as did careersatdoordash.com/feed/:
  - the 2024 Dasher post
  - the 2026 flywheel post
  - the Ask DoorDash overview
  - Part 2 (intelligence)
  - Part 3 (evaluation)
  - Part 6 (grocery reorder)

  careers.doordash.com 301-redirects to the same blocked host, and no archived copy was used. As a result:
  - C5–C9, C17–C20, C22 and C23 are unverified and sit in the Dropped section.
  - The 2024 post's title and date are unverified.
  - The flywheel post's date is unverified.
  - The dates of Parts 1–6 are unverified, and Parts 4 and 5 were not identified.
  - The 90%, 99%, 24%, 17%, 34%, 35%, 16 s → 2 s, 50×8 and GEPA claims remain secondary.
- **Ask DoorDash framework.** Google ADK or A2A use is unsupported: neither appears in InfoQ, ZenML, DoorDash's newsroom, its earnings releases or the QCon abstract. The model names (Claude Sonnet 4.6 → Gemini 3.5 Flash) appear only in ZenML, and "Gemini 3.5 Flash" is not on Google's models page on 16 Nov 2026.
- **Other DoorDash channels not reached.**
  - The co-founder's and authors' LinkedIn and X posts.
  - DoorDash earnings-call transcripts: only release PDFs were read; webcasts are video.
  - Any DoorDash arXiv paper on support automation: arXiv could not be searched because the search budget was used up in both rounds.
- **Zomato / Eternal.**
  - Eternal's shareholder letters could not be listed: the results page renders by JavaScript.
  - www.zomato.com/blog timed out twice.
  - The "launched May 2025" claim and any monthly interaction figure other than the case study's ~11M tickets a month are unverified.
  - The Zomato case study's inconsistency (85% headline vs 80%+ in the table) is unresolved, and the basis of the USD 9M "after" cost is not given.
- **Delivery Hero / Talabat / Glovo.** tech.deliveryhero.com and deliveryhero.com/newsroom returned 403 in the original research (not re-checked). Talabat's feed has nothing after 27 Jun 2022, Glovo's nothing after 2 Dec 2024. The annual report was not located.
- **iFood.** The main site returned 403 in the original research. Only Ailo (discovery) is documented; no iFood support-agent source was found.
- **Uber.** No primary post on the Uber or Uber Eats customer-support agent appears in the Jun–Nov 2026 listings, beyond a one-line mention (16 Nov 2026).
- **Wolt and Grab.** Wolt's tech blog showed no support-agent posts. Grab has no consumer-support LLM agent post in the original research's listing check (not repeated); only operations, internal and account-manager agents are public.
- **Swiggy.** The Swiggy Bytes sitemap failed in the original research, so older posts (2024–25) on consumer support could not be enumerated.
- **Unaudited or undefined metrics.** These are company-reported without baselines, class balance or definitions:
  - Swiggy RQC's 98.5% accuracy
  - Meituan's USM1 and USM2
  - Grab's "0 false rate"
  - Nugget's figures
  - InfoQ-reported DoorDash results
- **Model lifecycle.** The plain `gpt-4o` alias is not listed on OpenAI's deprecations page, so its own end date is unknown; the dated snapshots end 14 Jan 2027. Check any model named in the chapter against the provider's lifecycle page just before publication.
- **Tools.** promptfoo's release year is not shown on GitHub (npm returned 403).
- **Unreachable sources, at a glance:**
  - careersatdoordash.com (all paths, including the feed)
  - archived copies (not used)
  - LinkedIn and X
  - www.zomato.com/blog (timeout, original research)
  - eternal.com results documents (JavaScript)
  - tech.deliveryhero.com and deliveryhero.com/newsroom (403, original research)
  - www.ifood.com.br (403, original research)
  - www.instacart.com/pressreleases/... (404; the company.instacart.com path worked)
  - bytes.swiggy.com sitemap (failed, original research)
  - www.npmjs.com (403)
  - web search (budget used up in both rounds)

## Verifier's additions

V1. The Claude models named in these cases have reached end of life. On Amazon Bedrock, Claude 3 Haiku (`anthropic.claude-3-haiku-20240307-v1:0`), DoorDash's 2024 voice model, went Legacy on 10 Mar 2026, entered public extended access on 10 Jun 2026, and reached end of life on 10 Sep 2026 in the US regions (us-east-1, us-east-2, us-west-2), GovCloud, several EU regions, Tokyo and Sydney. Seoul, Mumbai, Singapore, Zurich and São Paulo followed on 13 Nov 2026, and ca-central-1 is due on 27 Nov 2026. On Anthropic's API, Claude Sonnet 4 (`claude-sonnet-4-20250514`, in Swiggy's comparison) was retired on 15 Jun 2026, and Claude 3.7 Sonnet (`claude-3-7-sonnet-20250219`, VitaBench's first-release evaluator) on 19 Feb 2026. Claude Sonnet 4 reached end of life on Bedrock on 14 Oct 2026.
  - Details: After end of life, Bedrock requests fail unless the customer has a private arrangement with the provider, and migration is not automatic. For models launched on Bedrock before 7 Sep 2026, a model stays Legacy for at least 6 months; new customers cannot adopt it, and existing customers can lose access after 15 days of inactivity. During public extended access the provider may charge more. Anthropic's dates cover the platforms it operates (Claude API, Claude Platform on AWS, Anthropic-managed Google Cloud, Microsoft Foundry); Bedrock and Google-managed Google Cloud set their own. Anthropic gives at least 60 days' notice before retiring a publicly released model. Design lesson: pin model IDs, watch each provider's lifecycle page and keep the evaluation suite ready for forced migrations.
  - Source: Model lifecycle (Legacy), Amazon Bedrock User Guide, AWS, accessed 16 Nov 2026, https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html [type: docs]; Model deprecations, Anthropic, accessed 16 Nov 2026, https://platform.claude.com/docs/en/about-claude/model-deprecations [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (both pages read 16 Nov 2026).

V2. Google has deprecated Gemini 2.5 Flash, the model behind four of Swiggy's IVM categories and its RQC check (C32–C34). It can no longer be selected in Google AI Studio, and from 1 Dec 2026 all API requests to `gemini-2.5-flash` are automatically routed to `gemini-3.5-flash-lite`. Requests to `gemini-2.5-pro` are routed to `gemini-3.8-flash` from the same date.
  - Details: Server-side re-routing means a production prompt can change models without a deploy, so a team should re-run its labelled evaluation set before the switch. Google's page lists Gemini 3.8 Flash, 3.6 Flash and 3.5 Flash-Lite as stable and has no "Gemini 3.5 Flash". Gemini 2.5 Flash-Lite is listed as served until further notice.
  - Source: Models, Google AI Studio docs, accessed 16 Nov 2026, https://aistudio.google.com/docs/models (redirected from https://ai.google.dev/gemini-api/docs/models) [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V3. OpenAI has scheduled the dated GPT-4o snapshots `gpt-4o-2024-08-06` and `gpt-4o-2024-11-20` for shutdown on 14 Jan 2027 (notice 14 Oct 2026; recommended replacement `gpt-6-luna`). The older `gpt-4o-2024-05-13` snapshot was shut down on 23 Oct 2026. Swiggy's expiry-date path and its model comparison used GPT-4o (C32, C34).
  - Details: The plain alias `gpt-4o` is not itself listed on the page. GPT-4o mini (`gpt-4o-mini-2024-07-18`) has the same shutdown date. Fine-tuned models follow their base model's schedule.
  - Source: Deprecations, OpenAI API docs, accessed 16 Nov 2026, https://developers.openai.com/api/docs/deprecations (redirected from https://platform.openai.com/docs/deprecations) [type: docs]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

V4. Anthropic's API version `2026-10-21` removed the `temperature`, `top_p` and `top_k` request parameters: requests that send them get a 400 error. On earlier API versions, Claude 4.7 and later models (and Claude Mythos Preview) already return that error for non-default values. Anthropic recommends omitting them and steering behaviour through the prompt.
  - Details: For agent design, "set temperature to 0" is not available as a determinism lever on current Claude models. The deterministic parts of a support agent (policy checks, refund amounts, tool-argument validation) have to live in code, fixtures and structured outputs, which is what the case studies above already do.
  - Source: Model deprecations (API parameter deprecations table), Anthropic, accessed 16 Nov 2026, https://platform.claude.com/docs/en/about-claude/model-deprecations [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V5. Uber's MCP Gateway (1 Oct 2026) sits between AI agents and both Uber's internal services and MCP servers. A control plane (the MCP Registry) handles discovery, ownership and enablement; a data plane (the Proxy Gateway) translates MCP calls into HTTP, gRPC or TChannel requests and converts the responses back. Discovered tools start disabled until the owning team reviews and enables them, authorization is set per tool, PII and sensitive data are redacted from tool responses, and tool-description changes need owner approval with rollback. It fronts more than 800 MCP servers and more than 5,000 tools.
  - Details: An AutoCrawler workflow registers tools from Uber's interface-definition (IDL) registry on a schedule. For third-party servers (Jira and Google are named), the gateway relays the caller's user token, which the third party exchanges for its own. To limit context bloat and cost, agents get incremental discovery through four meta-tools (discover_server, discover_tools, get_tool_schema, invoke_tool), can request only the response fields they need, and coding agents use a CLI-based "Code Mode" that is now Uber's default for them. The post adds cross-server tool search because MCP lacks it. No call-volume or latency figures are given. For a support agent, refund and order tools would sit behind this kind of gateway.
  - Source: Designing MCP Gateway: Uber's MCP Management Platform, Uber Engineering, 1 Oct 2026, https://www.uber.com/us/en/blog/designing-mcp-gateway/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

V6. DoorDash's agreement to buy Instacart (C27) is expected to close at the end of 2027 or in the first half of 2028. Closing needs Instacart stockholder approval, expiry of the US Hart-Scott-Rodino antitrust waiting period and other approvals, including in Canada and Israel. Holders of about 19% of Instacart's shares have agreed to vote for it, and DoorDash stock is capped at 25% of the total consideration.
  - Details: USD 65.00 a share is a 26% premium to Instacart's 22 Oct 2026 close. DoorDash has a 364-day bridge-loan commitment from JPMorgan and says the deal has no financing condition. DoorDash sees a multi-year path to USD 500 million or more of annual synergies, net of investments.
  - Source: DoorDash Releases Third Quarter 2026 Financial Results, DoorDash, 29 Oct 2026, https://s22.q4cdn.com/280253921/files/content_files/Q3-2026-Earnings-Press-Release.pdf [type: other]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed (PDF text extracted with PDFKit).

V7. Nugget's voice-latency article gives a concrete tail example: an agent can average 1.4 s yet take 3.4 s on one call in twenty, which is its P95. It also puts human turn-taking gaps at about 200–300 ms.
  - Details: The figures are illustrative, not measurements from Zomato or Blinkit. They show why a voice SLO should be set on P95/P99 time to first audio, not the mean.
  - Source: Voice AI Latency: Why the Industry Is Measuring the Wrong Metric, Nugget (by Zomato), 28 Sep 2026, https://www.nugget.com/resources/voice-ai-latency/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed.

V8. Swiggy's DE Dost chose an embedding router to avoid the roughly 800 ms and per-query cost that an LLM classifier call would add, and to avoid misrouting payout questions such as a Hindi "has my money arrived?". The general route is seeded with about 140 onboarding utterances plus greetings, and the router is retrained by editing seed utterances and re-embedding. Follow-up suggestions are chosen by a KL-divergence-based method with no extra LLM call.
  - Details: Personalization is set before the first LLM call by indexing the knowledge base at the fleet-type × payout-type level, so two riders can get different answers to the same question. Tests include paraphrased and adversarial inputs, and humans review results in daily stakeholder calls and weekly insight reports.
  - Source: DE Dost: Teaching Machines to Be a Friend on the Last Mile, Swiggy Bytes, 17 Jul 2026, https://medium.com/swiggy-bytes/de-dost-teaching-machines-to-be-a-friend-on-the-last-mile-a4175e0f7066 [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

## Dropped or unverified claims

None of the claims below was shown to be wrong. Each one rests only on a secondary source, because the DoorDash primary post returned HTTP 403 on 16 Nov 2026. Their text is kept so other files can cite the numbers, with the secondary source re-read and compared.

C5. In 2024, DoorDash's Dasher support chatbot reportedly replaced pre-built, flow-based resolution paths with RAG. It condenses the multi-message conversation into the Dasher's core issue. It then finds the top-N similar past cases that were resolved with specific knowledge-base (KB) articles, and prompts the LLM with those articles, the summary and the conversation.
  - Details: The bot can also call APIs, so its function calls must agree with what the reply says. Reported response times ranged from under a second to tens of seconds; larger prompts were slower. It is said to serve "thousands of Dashers daily". Reported quality work: KB article rewrites and a KB management portal; shorter retrieval queries and a better embedding model; split complex prompts, no negative phrasing and chain-of-thought prompting; and human agents acting as subject-matter experts.
  - Source: RAG-based Dasher Support Automation with LLM Guardrails and Quality Monitoring, ZenML LLMOps Database, undated (labelled 2024), https://www.zenml.io/llmops-database/rag-based-dasher-support-automation-with-llm-guardrails-and-quality-monitoring [type: other] [secondary]
  - Reason: unverified from a primary source. The DoorDash post (https://careersatdoordash.com/blog/large-language-modules-based-dasher-support-automation/; ZenML links the careers.doordash.com form, which 301-redirects there) and the site's RSS feed returned 403. ZenML, re-read 16 Nov 2026, matches the claim; it says the KB portal was planned and that embedding models were picked from the vector store's options.

C6. That 2024 bot's online "LLM Guardrail" reportedly has two tiers. The first is a cheap in-house check: a sliding window compares the reply's semantic similarity with KB article segments. The second is an LLM evaluator that sees the reply, the KB articles and the conversation history, and runs only on replies the first tier flags. A reply that fails is regenerated, or the conversation goes to a human agent.
  - Details: The reason given is that one sophisticated guardrail model was too slow and used too many tokens. DoorDash reportedly measured hallucinations down 90% and potentially severe compliance issues down 99%, with no baselines given. The extra latency of falling back to a human was judged acceptable because failing replies are rare.
  - Source: as C5 [secondary]
  - Reason: unverified from a primary source (DoorDash post 403). ZenML matches, including the -90% and -99% figures without baselines.

C7. For offline quality monitoring, DoorDash reportedly built an "LLM Judge" over five aspects of a reply, found by reviewing thousands of transcripts: retrieval correctness; response accuracy; grammar and language accuracy; coherence with the context; relevance to the Dasher's request. A human review team samples transcripts to calibrate it. Prompt changes run through a Promptfoo regression suite, and a failing prompt cannot be deployed.
  - Details: A prompted LLM or a regex rule monitors each aspect. Open-ended judge findings are summarized into recurring failure patterns, and frequent patterns become automated multiple-choice checks. Newly found issues are added to the regression suite.
  - Source: as C5 [secondary]
  - Reason: unverified from a primary source (DoorDash post 403). ZenML matches the five aspects, the human sampling, the Promptfoo gate and the practice of adding new production issues to the suite; the regex and multiple-choice details were not in the summary returned on 16 Nov 2026.

C8. In early 2026, DoorDash described a "simulation and evaluation flywheel" for its customer-support chatbots. An LLM plays the customer against the production bot. Its intents, conversation flows and behaviours come from historical support transcripts, and it reacts to the bot with clarification requests, frustration and repeated issues. Backend services are mocked. The only named examples are order lookup and refund workflows.
  - Details: Engineers first write an LLM-as-judge check for a failure mode and calibrate it against human judgment. Only then does the simulator generate conversations to exercise it. Hundreds of simulated conversations run in minutes. Outcomes are scored for compliance, hallucination rate, tone and task completion. Before deployment, guardrails (hallucination detection, tone assessment, issue classification) are validated against the full suite. Context-engineering changes validated this way reportedly cut hallucination rates about 90% before deployment, with no baseline or sample size given.
  - Source: DoorDash Builds LLM Conversation Simulator to Test Customer Support Chatbots at Scale, InfoQ, 13 Mar 2026, https://www.infoq.com/news/2026/03/doordash-llm-chatbot-simulator/ [type: news] [secondary]
  - Reason: unverified from a primary source. The DoorDash post (https://careersatdoordash.com/blog/doordash-simulation-evaluation-flywheel-to-develop-llm-chatbots-at-scale/) returned 403. InfoQ, re-read 16 Nov 2026, matches in full and gives no agreement metric for the judges and no date for the original post. DoorDash's QCon abstract (C21) confirms a simulator with fixed tool responses and a human-calibrated judge for its ordering agents, not for the support bots.

C9. In the same account, early launches showed that putting too many raw events and logs into the support bot's context caused misread fields and invalid policy suggestions. The team added a binary hallucination metric and test scenarios drawn from the observed failures. It then built a "case state" layer that gives the bot structured tool history instead of raw data.
  - Details: The simulator let the team compare several context configurations and prompt strategies quickly. This is the clearest public food-delivery example of context engineering: summarize the case state before the model reads it.
  - Source: as C8 [secondary]
  - Reason: unverified from a primary source (DoorDash post 403). InfoQ matches; it does not describe the case-state design in detail.

C17. InfoQ reports that Ask DoorDash runs on a shared "Assistant Runtime" that coordinates specialized agents and keeps orchestration apart from business capabilities. A shared MCP layer exposes catalog search, recommendations, carts, checkout, order history and consumer memory, through tools backed by existing DoorDash services.
  - Details: Some actions update versioned artifacts deterministically, without calling the LLM. Recommendations and generated carts need user confirmation. Domain teams build the agents, and platform teams own orchestration, MCP tooling, memory, evaluation and shared components. ZenML adds that an Orchestrator agent routes messages to domain agents (Restaurant Discovery, Grocery Shopping), which can hand control back for rerouting. Neither InfoQ nor ZenML mentions Google ADK, A2A or "pinning" follow-up turns to the last agent.
  - Source: How DoorDash Built an AI Shopping Assistant That Doesn't Rely on the LLM Alone, InfoQ, 13 Jul 2026, https://www.infoq.com/news/2026/07/doordash-ai-ask-assistant/ [type: news] [secondary]
  - Reason: unverified from a primary source. The overview post (https://careersatdoordash.com/blog/building-doordash-assistant-an-engineering-overview/) returned 403. InfoQ and ZenML (https://www.zenml.io/llmops-database/scalable-evaluation-harness-for-multi-agent-conversational-ai-system), re-read 16 Nov 2026, match. Primary corroboration is partial: DoorDash's QCon abstract (C21) confirms specialized agents and separately scored routing, and DoorDash confirms only an external MCP server (C13), not the internal tool layer. InfoQ's article names no model or framework other than MCP.

C18. Ask DoorDash reportedly keeps three kinds of memory: long-term memory, generated offline from past behaviour (cuisines, dietary restrictions); session memory for the current conversation; "agentic" memory for facts the customer states outright. Relevant memories are found by semantic vector search, ranked and added to the prompt, so memory management stays separate from model inference.
  - Source: as C17 [secondary]
  - Reason: unverified from a primary source. The Part 2 post (https://careersatdoordash.com/blog/building-ask-doordash-part-two-intelligence/) returned 403. InfoQ matches. DoorDash's newsroom says only that Text DoorDash learns preferences from past orders and that Ask uses past orders.

C19. DoorDash reportedly validated a model migration for Ask DoorDash that cut latency 35% with quality maintained. Only ZenML names the models: Claude Sonnet 4.6 to Gemini 3.5 Flash.
  - Details: ZenML says the first Flash runs scored much worse because of compatibility issues, not capability gaps: Flash formatted some tool parameters differently and read implicitly tuned prompt sections differently. The fixes were deterministic input coercion (for example JSON objects converted to plain strings) and more explicit prompt wording.
  - Source: Scalable evaluation harness for multi-agent conversational AI system, ZenML LLMOps Database, undated (says the post is from June 2026), https://www.zenml.io/llmops-database/scalable-evaluation-harness-for-multi-agent-conversational-ai-system [type: other] [secondary]
  - Reason: unverified from a primary source, and the target model name is doubtful. InfoQ (13 Jul 2026) reports the 35% latency cut with quality maintained but names no model. Google's models page on 16 Nov 2026 (https://aistudio.google.com/docs/models) lists Gemini 3.5 Flash-Lite, 3.6 Flash and 3.8 Flash and no "Gemini 3.5 Flash". Claude Sonnet 4.6 does exist on Anthropic's API (active, retirement not before 17 Feb 2027). The Part 3 post returned 403. Do not cite the model names.

C20. The Ask DoorDash evaluation harness reportedly runs a full sweep of about 50 scenarios × 8 trials (roughly 400 conversations) in about 20 minutes, instead of more than 6 hours by hand at about 1 minute per conversation. It reportedly auto-grades about 2,000 sessions a day (against about one employee feedback item a day before), raised quality scores 8 points before the nationwide launch, rebuilds OpenTelemetry traces stored in ClickHouse into judge-ready views with a transcript builder, and refines judge prompts with GEPA against held-out human labels.
  - Details: These ZenML-only items have lower confidence: the 50 × 8 design; error rates roughly halved; an 11% drop in reasoning leakage (offline); GEPA; OpenTelemetry and ClickHouse; and the remark that a meaningful share of flagged failures were harness faults. The score scale is not defined.
  - Source: as C19 [secondary]
  - Reason: unverified from a primary source. The Part 3 post (https://careersatdoordash.com/blog/building-ask-doordash-part-three-evaluation/) returned 403. The wording differs between the secondary sources: InfoQ says regression testing fell from 6 hours to 20 minutes, reports more than 2,000 automated evaluations a day (not "sessions") and +8 quality points, and mentions none of GEPA, OpenTelemetry or ClickHouse; ZenML gives "over 6 hours", "2,000 sessions per day", "before nationwide launch" and the rest. DoorDash's QCon abstract (C21) confirms the harness components but no numbers.

C22. InfoQ reports that DoorDash's computed consumer memory raised grocery checkout conversion about 24% and basket size 17%, and cut conversational turns 7%, in a seven-day evaluation of early production results. It also reports 15% better conversion for restaurant discovery on open-ended queries.
  - Details: The co-founder's "about 5x faster" cart building (cited by InfoQ from LinkedIn, which also says a single prompt completes a cart in under 2 minutes) matches DoorDash's own newsroom claim that baskets are built 5x faster (C11). The 24% and 17% figures appear in no DoorDash page that could be read.
  - Source: as C17 [secondary]
  - Reason: unverified from a primary source (Part 2 post 403). InfoQ matches; it gives no window for the 15% figure.

C23. InfoQ reports that DoorDash cut Ask DoorDash's grocery-reorder latency from about 16 s to about 2 s by precomputing. In the design, batch LLM inference over 90 days of purchase history plus profile signals predicts recurring purchases; deterministic checks validate the output before it is stored; at serving time each item is matched in order (the original store item, then the catalog product ID, then a search term); and simple edits, such as quantities and removals, skip the LLM. A customer's direct edit is authoritative, so the next agent turn starts from the edited list.
  - Details: Reported results: the reorder flow's order rate rose about 34% and shopping-list views doubled, with no baselines or windows given. A new Reservations agent took about a week to add, which DoorDash says is about 10x faster than the first domain agents, thanks to a shared agent platform (orchestration, memory, model access, tracing, evaluation, rollout controls).
  - Source: DoorDash Cuts Grocery Reorder Latency from 16 to 2 Seconds with AI Agents, InfoQ, 30 Oct 2026, https://www.infoq.com/news/2026/10/doordash-ai-grocery-reorder/ [type: news] [secondary]
  - Reason: unverified from a primary source. The Part 6 post (https://careersatdoordash.com/blog/building-ask-doordash-part-6-grocery-reorder-case-study/) returned 403. InfoQ, re-read 16 Nov 2026, matches in full; requests that need more reasoning (cheaper alternatives from prices, promotions, package sizes and inventory) still go to the Grocery agent.
