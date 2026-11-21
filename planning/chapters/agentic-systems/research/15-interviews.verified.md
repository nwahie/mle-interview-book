# What interviews ask about agentic systems
Researched 16 November 2026. Fact-checked 16 November 2026 by a second agent: every cited source was reopened directly by URL and read against the claim. The shared web-search budget was already used up, so no new searches ran; newer primary sources were reached through links on primary pages (for example the A2A blog, the τ-bench CHANGELOG and the PDF's embedded metadata).

## What a candidate must know

Agent questions now appear in three kinds of interview rounds. In generative-AI system design rounds, 2026 prep guides list prompts such as architecting an agent around its loop, tools, memory and safety, a meeting-scheduling agent, a customer-service agent, and an insurance-claims agent under a token budget; the company attributions (Salesforce, Sierra, Scale AI) come from candidate reports. In ML or AI engineering deep dives, interviewers probe the concepts below. In coding rounds you may implement an agent loop, a tool registry or an async retry wrapper with backoff and timeouts, and at a growing number of companies you are expected to code with an AI assistant. Policies differ, so ask: OpenAI says some formats allow AI tools, while Anthropic bans them in live interviews unless told otherwise.

Core vocabulary. A workflow runs model calls along code paths you wrote; an agent lets the model pick the next action in a loop until an exit condition: a reply with no tool call, a final-output tool, an error, or a turn cap. ReAct interleaves reasoning with actions and observations. In function calling the application, not the model, executes tools: you send JSON-schema tool definitions (rendered into the prompt and billed as input tokens), the model emits a structured call in a format it was trained on (in gpt-oss, a commentary-channel message addressed to functions.NAME that ends with a special call token), your code validates and runs it, and you send back the result tied to the call's id. The API keeps no conversation state, so you resend the history. Strict mode and structured outputs use constrained decoding, so arguments match the schema, but valid JSON can still carry wrong values. MCP is not a replacement for function calling: it is a JSON-RPC protocol through which an application discovers and calls tools hosted by servers, and since the 2026-07-28 revision it is stateless. A2A covers agent-to-agent delegation.

What gets probed. Evaluation: tasks, trials, graders (code, model, human), transcripts and outcomes; grade the final state (was the refund written for the right amount?) rather than the exact path; report pass^k, the chance that all k trials succeed, for customer-facing reliability, not pass@k; start with 20 to 50 tasks drawn from real failures; calibrate LLM judges against people. Safety: prompt injection cannot be prompted away, so break the lethal trifecta (private data, untrusted content, an outbound channel) or follow Meta's Rule of Two, keep authorization and money arithmetic in code, make write tools idempotent, and require human approval for irreversible or high-value actions. Context and memory: context rot, compaction, clearing old tool results, note files, and thread-scoped state versus a long-term store (semantic, episodic, procedural). Architecture and cost: start with one agent and split only for tangled branching or overlapping tools; Anthropic's multi-agent research system used about 15 times the tokens of a chat; 58 tool definitions took about 55K tokens before any conversation, so consolidate tools or load them on demand; cache stable prefixes and route easy turns to smaller models.

Signals interviewers look for: turning a vague prompt into measurable goals; drawing the line between model judgment and deterministic code; an evaluation and monitoring plan (coaches call weak eval answers the biggest gap); named failure modes with graceful degradation such as escalation to a person; back-of-envelope cost and latency; and real mechanics behind every buzzword, because interviewers probe words like agentic.

[Verifier note: every number in this summary matches its source (see the claims). Two nuances: the "biggest gap" line in the AI-engineer guide is the article's own sentence after a coach's points (C4), and OpenAI's 2024 rule that strict schemas exclude parallel calls now applies only to fine-tuned models (C25). For MCP-based tools, interviewers can also probe OAuth audience checks and token passthrough (V2, V3).]

## Claims

C1. In 2026 interview-prep material, agent design sits next to chatbot and RAG design as a standard generative-AI system design prompt; one widely read guide lists an agent-architecture prompt (agent loop, tools, memory, safety), a meeting-scheduling agent that works through calendar and email APIs, and a conversational product recommender that combines chat, retrieval and databases.
  - Details: The same list includes Design ChatGPT, an AI chatbot and LLM-powered enterprise search (attributed to OpenAI), Design the Claude chat service (Anthropic) and the agent-architecture prompt (Salesforce). Attributions come from candidate reports (Glassdoor, Reddit). Guide first published 15 Jan 2026, last updated 30 Apr 2026.
  - Source: Generative AI system design interview, IGotAnOffer, 30 April 2026 (last update), https://igotanoffer.com/en/advice/generative-ai-system-design-interview [type: other] [secondary]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: confirmed. Page read 16 Nov 2026: visible "Last updated: April 30, 2026"; structured data datePublished 2026-01-15. The Salesforce attribution sits in the company-specific list (architect an AI agent system including the agent loop, tool interfaces, memory, orchestration and safety). The meeting-scheduling agent and the product recommender appear in the body without a company (a similar recommender appears in a Reddit recruiter list). The page says its company examples come from candidate reports on Glassdoor and Reddit, so the company attributions stay [secondary].

C2. The same guide recommends a five-part answer with time boxes and lists the eight skills its coach says these rounds assess, plus the mistakes its coaches see.
  - Details: Framing 5-10 min (users, use cases, success criteria, constraints such as latency, cost, privacy and regions; quality, guardrail and reliability requirements); high-level architecture 10-15 min (client, API gateway, auth, orchestration service, retrieval, tools, models, storage, analytics; the data path from prompt in, context build, model call and post-processing to logs/telemetry); deep dive 20-30 min (RAG, tool use and agents, memory, latency and cost tactics, evaluation, safety); trade-offs 10-15 min (what breaks, how you detect it, how the system degrades gracefully); a conclusion with no time box (summary, risks, next iteration). Skills assessed (attributed to a coach described as an Amazon senior PM): problem decomposition (measurable goals from a vague prompt); LLM-aware architecture (knowing where deterministic systems should take over); data and context strategy (a justified choice among RAG, fine-tuning, tools and memory); reliability (rate limits, retries, timeouts, fallbacks, dependence on third-party model providers); evaluation and monitoring (quality and regressions over time, including safety); security, privacy and ethics (sensitive data, prompt injection, bias); cost and latency (routing, caching, prompt compression, token budgets); communication and trade-offs. Least-privilege access with scoped credentials and human-in-the-loop controls for sensitive actions appear in the guide's topic sections 2.3-2.4, not in the skills list. Mistakes: treating the LLM as a source of truth, no evaluation or monitoring plan, fine-tuning before considering prompting/retrieval/tools, ignoring prompt injection and unsafe tool execution (and data leakage), missing token budgets, caching or routing, not discussing graceful degradation.
  - Source: Generative AI system design interview, IGotAnOffer, 30 April 2026 (last update), https://igotanoffer.com/en/advice/generative-ai-system-design-interview [type: other]
  - Confidence: high (as a statement of what the guide advises). Volatile: yes. Relevance: core.
  - Verified: corrected: the original listed least-privilege credentials and human approval as interview signals; on the page they are topic-section advice (2.3-2.4), and the signals list is eight named skills. Step 2 says "analytics" and logs/telemetry rather than "logging", and step 1 also covers regions and reliability requirements. Time boxes and mistakes confirmed.

C3. Aced (the company formerly called Exponent) lists agent prompts reported at agent-focused companies, including building a customer-service agent at Sierra and an insurance-claims agent under a token budget at Scale AI, plus a Sierra coding task on async retries.
  - Details: Reported prompts: build a customer-service agent for an outdoors company; design support agents for Spotify and a streaming service; design an AI system that integrates a third party's data (Sierra); design an insurance-claims agent using RAG while controlling token cost (Scale AI); describe an end-to-end agentic system you built (Glean); add async retries with backoff and timeouts to a Python codebase (Sierra); investigate a model that is confidently wrong in high-risk contexts (Anthropic). The guide's stated signals: named latency, throughput and cost knobs; guardrails and human fallback designed in from the start; token budgets treated as constraints; retrieval and generation evaluated separately; explaining code you did not write. The page header reads Aced (formerly Exponent), and tryexponent.com redirected there (HTTP 301) on 16 Nov 2026.
  - Source: AI engineer interview questions (2026 guide), Aced (formerly Exponent), undated (page says updated about two months before 16 Nov 2026), https://www.aced.io/blog/ai-engineer-interview-questions [type: other] [secondary]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: confirmed. Title "45+ AI Engineer Interview Questions & Answers (2026 Guide)"; byline "Last updated 2 months ago"; header badge "formerly Exponent"; https://www.tryexponent.com/ returned 301 to https://www.aced.io/ on 16 Nov 2026. The page calls the prompts candidate-reported, not company-confirmed, and describes the Scale AI insurance prompt two ways (token cost in one place, infrastructure and storage choices in another).

C4. An AI-engineer interview guide updated in October 2026 says evaluation is candidates' biggest skill gap, and its tips describe what interviewers want.
  - Details: Published 9 Apr 2026, updated 15 Oct 2026. Tips (section 3): lead with user value and business metrics (task success, retention, latency, cost); think end to end from input through retrieval, generation, verification and feedback; call out failure modes and mitigations (it suggests a top-5 list); explain trade-offs (quality vs latency vs cost, internal model vs external API, retrieval depth vs hallucination risk); show evaluation rigor (offline evals, online A/B tests, human in the loop); show pragmatic judgment, such as saying an LLM is overkill. "Don't" advice: jumping to a model or technique before product impact, static designs, avoiding failure modes, acting like someone who only calls an LLM API, adding complexity that does not move metrics. Notes that Meta, Microsoft, Google and Canva may use AI-assisted coding formats.
  - Source: AI engineer interview, IGotAnOffer, 15 October 2026 (last update), https://igotanoffer.com/en/advice/ai-engineer-interview [type: other]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: corrected: the "biggest skill gap" sentence is the article's own wording placed after points attributed to a coach, not a direct coach statement; the signals and mistakes are not presented as lists but come from the section 3 tips and their "don't" lines. Dates confirmed (structured data datePublished 2026-04-09, dateModified 2026-10-15).

C5. Candidate-reported system design prompts at the two best-known model labs focus on LLM serving and chat products rather than on agents.
  - Details: Anthropic (SWE roles; pages updated 19 and 20 Oct 2026): design the Claude chat service; a batched inference system where 100 requests take about as long as 1; a system that lets an LLM handle several questions in one thread; secure model-access APIs; a prompt caching and retrieval system; a model evaluation and monitoring system; system design sessions of 50-55 min in a guide focused on senior and staff SWE roles; a coach (an ex-FAANG interviewer) warns against using words like agentic without being able to explain the APIs, data flow and scaling math. OpenAI (first published 30 Dec 2025, updated 21 Sep 2026): Design ChatGPT, an AI chatbot, LLM enterprise search, an LLM training system under compute and data limits; 45-60 min; Excalidraw; interviewers probe assumptions and expect you to adapt as new information is introduced. My inference: at these labs, agent depth is probed through tool-use, safety and evaluation follow-ups inside such prompts.
  - Source: Anthropic system design interview / Anthropic interview questions / OpenAI system design interview, IGotAnOffer, 19 October 2026 / 20 October 2026 / 21 September 2026, https://igotanoffer.com/en/advice/anthropic-system-design-interview ; https://igotanoffer.com/en/advice/anthropic-interview-questions ; https://igotanoffer.com/en/advice/openai-system-design-interview [type: other] [secondary]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed, with two clarifications: the prompt caching/retrieval and evaluation/monitoring prompts come from the interview-questions page (20 Oct 2026), not the system design page (19 Oct 2026); the 50-55 minutes is the system design session length, not a separate senior/staff figure. Neither Anthropic page nor the OpenAI page mentions agents, which supports the claim; the final sentence remains inference.

C6. OpenAI's own interview guide says whether AI tools are allowed depends on the interview format, and that candidates learn the rule from their preparation materials.
  - Details: Stages: application review (about a week), introductory calls, a skills-based assessment (pair coding, take-home or technical tests), final interviews of usually 4-6 hours with 4-6 people over 1-2 days (virtual by default), and a decision within about a week. Engineering candidates are judged on well-designed solutions, code quality, performance and test coverage. No system design or ML-specific round is described.
  - Source: Interview guide, OpenAI, undated (footer 2015-2026), https://openai.com/interview-guide/ [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (page read 16 Nov 2026; it also says to ask the recruiter if unsure, and that onsite final interviews in San Francisco are an option).

C7. Anthropic's candidate guidance bars AI assistance in live interviews and in take-home assessments unless explicitly allowed, while encouraging Claude for interview preparation.
  - Details: Last updated 10 July 2025. Allowed: polishing your own first draft of application answers, researching the company, practicing answers. Not allowed: AI-invented experience, AI-written code in an assessment unless permitted. Anthropic says Claude does not make its hiring decisions.
  - Source: Guidance on candidates' AI usage, Anthropic, 10 July 2025 (last update), https://www.anthropic.com/candidate-ai-guidance [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C8. Canva replaced its computer-science-fundamentals screen for backend and frontend roles with an AI-assisted coding interview, in which candidates are expected to use AI tools on larger, ambiguous problems.
  - Details: Published 11 June 2025 (pilot). Backend, ML and frontend candidates use their preferred tools (Copilot, Cursor and Claude are named). Illustrative problem offered by the post: a control system for take-offs and landings at a busy airport instead of Conway's Game of Life. Assessed: when and how to use AI, decomposing ambiguous requirements, sound technical decisions, finding and fixing defects in AI-generated code, meeting production standards. Company-reported: almost half of Canva's frontend and backend engineers use an AI coding tool daily.
  - Source: Yes, You Can Use AI in Our Interviews. In fact, we insist, Canva Engineering (Simon Newton), 11 June 2025, https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. Nuance: the airport problem is offered as an example of the new style, not stated to be a real interview question; the post says fundamentals are still assessed within the new process.

C9. Candidate-report write-ups say Meta began an AI-enabled coding round in October 2025 and that Shopify runs AI-allowed coding rounds; none of the format details come from the companies' own documents.
  - Details: Meta (Hello Interview, 16 Feb 2026): used in SWE and EM onsite loops "all the way up to" E7 and M2 (the author's candidate sources ranged from E5 to E7 and M2); replaces one of the two coding rounds; about 60 min including 5-6 min of orientation; three phases (bug fixing, core implementation, optimization) on an unfamiliar multi-file codebase in CoderPad; the AI chat can read project files but not edit them; models listed include GPT-4o mini, GPT-5, Claude Haiku 3.5/4.5, Claude Sonnet 4/4.5, Claude Opus 4, Gemini 2.5 Pro and Llama 4 Maverick; graded on problem solving, code quality, verification and communication, not prompting skill. Shopify (Hello Interview, listed 19 Feb 2026 on the blog index): one screening and one loop round, your own IDE, any AI tool (Cursor, Claude Code, ChatGPT, Copilot), open-ended low-level-design problems that grow with follow-ups; graded on workflow, design, cleaning up AI code, testing and handling bad AI output. Hello Interview also lists a LinkedIn AI-enabled coding post (19 Feb 2026; its index summary says an onsite round in CoderPad), not read in full.
  - Source: Meta's AI-Enabled Coding Interview: How to Prepare / Shopify's AI Coding Interview: How to Prepare, Hello Interview, 16 February 2026 / 19 February 2026, https://www.hellointerview.com/blog/meta-ai-enabled-coding ; https://www.hellointerview.com/blog/shopify-ai-enabled-coding [type: other] [secondary]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: corrected: "at E5-E7 and M2" became "up to E7 and M2"; the article only says its candidate reports span E5-E7 and M2. The Shopify post page shows no date; 19 Feb 2026 comes from the blog index (https://www.hellointerview.com/blog). Other details confirmed; the article's only official Meta material is a quoted internal message.

C10. A 2024 hiring-manager guide for ML/AI engineers treats evals as an empirical discipline and comfort with stochastic, opaque models (plus the guardrails they need) as core signals, and suggests eval-focused behavioral questions.
  - Details: Published 7 July 2024. Example questions: how you measured performance over time as the model was retrained; how you responded when metrics crossed thresholds; how you collected the first eval data and built the harness; what unexpected or biased output you saw and which guardrails you added. Loop: about five one-hour interviews; each interviewer writes independent feedback and a vote before the debrief. No agent-specific questions.
  - Source: How to Interview and Hire ML/AI Engineers, Eugene Yan and Jason Liu, 7 July 2024, https://eugeneyan.com/writing/how-to-interview/ [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the loop also has a 30-minute pre-brief and debrief; each interviewer spends 15-30 minutes writing feedback; the hiring manager owns the decision).

C11. ByteByteGo's Generative AI System Design Interview has no agent chapter: its 11 chapters cover an introduction, Gmail Smart Compose, Google Translate, a ChatGPT-style personal assistant, image captioning, RAG, and five image or video generation systems.
  - Details: Chapters 7-11: realistic face generation, high-resolution image synthesis, text-to-image, personalized headshots, text-to-video. The site's course list (seen 16 Nov 2026) has no agent course; an AI Engineer live-course banner names no syllabus.
  - Source: Generative AI System Design Interview (course page), ByteByteGo, undated, https://bytebytego.com/courses/genai-system-design-interview [type: book]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The homepage (https://bytebytego.com/) lists eight courses with no agent course, and its banner reads "Become an AI Engineer" with an "Explore Live Courses" link and no syllabus.

C12. Hello Interview's early-access ML system design guide grades five areas and, on its introduction page, lists no LLM or agent problem breakdowns.
  - Details: Areas: problem navigation, data/features/labels, model design, integration and evaluation, communication. Breakdowns listed: harmful content, bot detection, video recommendations.
  - Source: ML System Design in a Hurry: Introduction, Hello Interview, undated (footer 2026), https://www.hellointerview.com/learn/ml-system-design/in-a-hurry/introduction [type: other]
  - Confidence: medium (introduction page only). Volatile: yes. Relevance: niche.
  - Verified: confirmed (the page says the guide is in early access; footer © 2026 Optick Labs Inc.).

C13. Chip Huyen's AI Engineering (O'Reilly, 2025) covers agents inside chapter 6, RAG and Agents, with subsections on agent overview, tools, planning, and agent failure modes and evaluation, followed by a section on memory.
  - Details: Other chapters include evaluation methodology (3), evaluating AI systems (4), prompt engineering (5), finetuning (7), inference optimization (9) and architecture and user feedback (10).
  - Source: AI Engineering book repository, table of contents, Chip Huyen, 2025, https://github.com/chiphuyen/aie-book/blob/main/ToC.md [type: book]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (chapter 8 is dataset engineering).

C14. Anthropic defines workflows as LLMs and tools orchestrated through predefined code paths and agents as systems in which the LLM directs its own process and tool use, and it advises using the simplest solution that works.
  - Details: Published 19 Dec 2024. Workflow patterns: prompt chaining, routing (for example easy questions to a smaller model; the page now names Claude Haiku 4.5 for easy and Sonnet 4.5 for hard questions), parallelization (sectioning and voting), orchestrator-workers, evaluator-optimizer. Agents suit open-ended problems whose step count cannot be predicted; they trade latency and cost for flexibility and need sandboxed testing and guardrails. Principles: simplicity, transparency (show the planning steps), a carefully designed agent-computer interface (ACI). Tool advice: write descriptions like a good docstring, make mistakes hard (poka-yoke); in Anthropic's SWE-bench agent, requiring absolute file paths removed errors with relative paths, and the team spent more effort on tools than on the prompt. As of Nov 2026 a banner says much of the tooling landscape the post describes has changed since December 2024 and links to Anthropic's engineering post on how Claude Managed Agents was built and to the Managed Agents docs.
  - Source: Building effective agents, Anthropic, 19 December 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected (wording): the banner says the tooling landscape has changed since December 2024; it does not say the guidance is "outdated". It links to https://www.anthropic.com/engineering/managed-agents and https://platform.claude.com/docs/en/managed-agents/overview. Everything else confirmed.

C15. OpenAI's agent guide frames every agent as a run loop that continues until an exit condition, and groups tools into data, action and orchestration tools.
  - Details: Exit conditions: a final-output tool call or a specific structured output, a reply with no tool calls, an error, or a maximum number of turns (Agents SDK Runner.run). Build an agent only for complex judgment calls, rules that are hard to maintain, or heavy use of unstructured data; otherwise deterministic code may be enough. Components: model, tools, instructions (derived from existing procedures). Handle variation with one prompt template plus policy variables before adding agents. The PDF's embedded metadata gives a creation date of 7 Apr 2025; the web page shows 15 Jan 2026 under the byline, which is a later (re)publication date.
  - Source: A practical guide to building agents, OpenAI, PDF created 7 April 2025 (embedded metadata; web page dated 15 January 2026), https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/ (PDF: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected (date): content confirmed on PDF pp. 5, 7-8, 14-15; the PDF metadata (CreationDate and ModDate 2025-04-07) shows the guide existed in April 2025, so 15 Jan 2026 is not its original date. Cite it as "OpenAI, April 2025". The web page has no PDF link; the PDF is at the CDN URL above.

C16. The same guide says to get the most out of a single agent before splitting, to split only for branching logic that prompt templates cannot handle or for overlapping tools, and to prototype with the most capable model before trying smaller ones.
  - Details: Some deployments manage more than 15 well-defined, distinct tools while others struggle with fewer than 10 overlapping ones; improve names, parameters and descriptions first. Multi-agent patterns: manager (specialist agents called as tools; the manager keeps control and synthesizes) and decentralized (one-way handoffs, implemented as a tool call that transfers execution). Model choice: set an eval baseline with the strongest model, then swap in smaller, faster models task by task (simple retrieval or intent classification on a small model, deciding whether to approve a refund on a stronger one).
  - Source: A practical guide to building agents, OpenAI, April 2025 (see C15), https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (PDF pp. 8, 16-18).

C17. OpenAI recommends layered guardrails, a risk rating for each tool, and handing control to a person when failure thresholds are exceeded or when an action is high-risk, naming cancelling orders, authorizing large refunds and making payments as examples.
  - Details: Guardrail types: relevance classifier, safety classifier (jailbreaks, prompt injection), PII filter, moderation, tool safeguards (low/medium/high based on read-only vs write access, reversibility, required permissions and financial impact), rules-based protections (blocklists, input-length limits, regex), output validation. In the Agents SDK guardrails run concurrently with the agent (optimistic execution) and raise a tripwire exception when a constraint is breached. Human intervention triggers: repeated failure (for example not understanding intent after several attempts) and sensitive, irreversible or high-stakes actions until reliability is established.
  - Source: A practical guide to building agents, OpenAI, April 2025 (see C15), https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (PDF pp. 26-27, 31).

C18. ReAct prompts a model to interleave reasoning traces with actions and observations; with one or two in-context examples it beat imitation-learning and RL baselines by 34 and 10 absolute points of success rate on ALFWorld and WebShop.
  - Details: arXiv 6 Oct 2022; ICLR camera-ready version 10 Mar 2023. On HotpotQA and FEVER, calling a simple Wikipedia API reduced the hallucination and error propagation seen with chain-of-thought alone.
  - Source: ReAct: Synergizing Reasoning and Acting in Language Models, Yao et al., 6 October 2022, https://arxiv.org/abs/2210.03629 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (v3 of 10 Mar 2023 is labelled the ICLR camera-ready version).

C19. Errors compound across agent steps: at 95% per-step accuracy a 10-step task succeeds about 60% of the time and a 100-step task about 0.6% of the time.
  - Details: 0.95^10 ≈ 0.599 and 0.95^100 ≈ 0.0059 (independent steps). Huyen also notes that write actions raise the stakes of each failure, which is why agents need stronger models.
  - Source: Agents, Chip Huyen, 7 January 2025, https://huyenchip.com/2025/01/07/agents.html [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the post gives compound mistakes and higher stakes as the two reasons agents typically need more powerful models).

C20. Huyen's agent failure taxonomy separates planning failures (calling a tool that does not exist, a valid tool with invalid parameters, a valid tool with wrong parameter values, goal failure, missed time constraints, wrong self-assessment in reflection) from tool failures and efficiency failures, and pairs them with measurable eval metrics.
  - Details: Build a set of (task, tool inventory) pairs and generate K plans per task; measure the share of valid plans, how many plans it takes to get a valid one, the share of valid tool calls, and how often invalid tools, invalid parameters and wrong values occur; efficiency = average steps, cost and time per task and per action against a baseline such as a human operator. Function calling needs a tool inventory plus a per-query setting for whether the model must (required), must not (none) or may (auto) call tools; log the parameter values used. Inventory sizes cited: Toolformer 5 tools, Chameleon 13, Gorilla 1,645 APIs.
  - Source: Agents, Chip Huyen, 7 January 2025, https://huyenchip.com/2025/01/07/agents.html [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C21. In OpenAI's API, function calling is a five-step round trip in which your application, not the model, executes the function, and the function definitions are injected into the system message, count against the context window and are billed as input tokens.
  - Details: Steps: request with tools, receive a tool call, execute it, send the output, receive a final answer or more calls. Definition fields: type "function", name, description, parameters (JSON Schema), strict. Responses API items: function_call (call_id, name, JSON-encoded arguments) and function_call_output tied to the same call_id. tool_choice: auto (default), required, one named function, allowed_tools (restrict to a subset), none. parallel_tool_calls: false limits a turn to zero or one call. Strict mode requires additionalProperties false on every object and every property listed in required (optional fields add a null type); Responses requests are normalized to strict where possible, Chat Completions defaults to non-strict. Soft guideline: fewer than 20 functions available at the start of a turn. Tool search with deferred loading (defer_loading, namespaces) requires gpt-5.4 or later. Custom tools take free text that can be constrained by a Lark context-free grammar or a one-line regex.
  - Source: Function calling, OpenAI API documentation, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/guides/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (also: tool search adds tool_search_call and tool_search_output items; Lark grammars are sampled with LLGuidance; the regex syntax is Rust's, without lookarounds or lazy modifiers).

C22. In Anthropic's Messages API, a client tool call ends the response with stop_reason tool_use and one or more tool_use blocks; the application answers with tool_result blocks keyed by tool_use_id, and the API adds a hidden tool-use system prompt whose size depends on the model and on tool_choice.
  - Details: Client tools (your own, plus Anthropic-schema tools such as bash, text_editor and memory) run in your application; server tools (web_search, web_fetch, code_execution, tool_search) run on Anthropic's side. tool_choice: auto, any, tool, none; disable_parallel_tool_use: true gives at most one call per turn; errors go back with is_error: true. Extra system-prompt tokens listed on 16 Nov 2026: Claude Opus 5.5 286 (auto/none); Claude Sonnet 4.6 497 (auto/none) and 589 (any/tool); Claude Haiku 4.5 496 and 588; Claude Opus 4.7 675 and 804. Tool definitions, tool_use and tool_result blocks are billed as ordinary tokens on top.
  - Source: Tool use with Claude, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The same table also lists Claude Opus 5 286/406, Opus 4.8 290/410, Sonnet 5 354/474 and Haiku 5.5 286/406, with the any/tool cell empty for Opus 5.5 and Sonnet 5.5; with no tools passed, tool_choice none adds 0 tokens. is_error: true is shown in https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool.

C23. Anthropic's newest models (Claude Opus 5.5, Sonnet 5.5 and the Fable and Mythos 5.1-5.2 models) reject forced tool use (tool_choice any or a named tool) with a 400 error, and Claude 4.6 and later reject a prefilled assistant message, so older tricks for forcing a tool or forcing JSON no longer work on them.
  - Details: tool_choice auto and none are accepted. Recommended replacements: strict tool use (strict: true) and structured outputs (output_config.format). The tool-overhead table on the tool-use overview leaves the any/tool column empty for Opus 5.5 and Sonnet 5.5.
  - Source: Claude API errors, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/api/errors [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The forced-tool-use list is Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1 and Mythos 5.1, and the rejection also applies on the token-counting endpoint; Claude Haiku 5.5 is not on the list. The prefill rejection covers Claude 4.6 and later models plus Claude Mythos Preview.

C24. Inside an open-weight model a tool call is generated text in a trained format: in OpenAI's harmony format for gpt-oss, tools are declared as TypeScript-like function types in the developer message, and the model writes a commentary-channel message addressed to functions.NAME, marks the arguments as JSON, writes them and stops with a dedicated call token.
  - Details: Message layout: <|start|>header<|message|>content<|end|>. Special tokens: <|start|> 200006, <|end|> 200007, <|message|> 200008, <|channel|> 200005, <|constrain|> 200003, <|return|> 200002 (final answer done), <|call|> 200012 (tool call requested). Channels: analysis (chain of thought, not for end users), commentary (tool calls and preambles), final (the user-facing answer). The runtime appends the result as a message from functions.NAME to the assistant on the commentary channel and runs inference again. Instruction priority: system > developer > user > assistant > tool.
  - Source: OpenAI Harmony Response Format, OpenAI Cookbook, undated, https://developers.openai.com/cookbook/articles/openai-harmony [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (functions sit in a namespace functions block under a Tools section of the developer message; built-in browser and python tools are declared in the system message).

C25. OpenAI's Structured Outputs guarantees schema-valid output with constrained decoding: the JSON Schema is converted into a context-free grammar and, after each generated token, tokens that would break the grammar are masked out.
  - Details: Announced 6 Aug 2024. Company-reported eval on complex schemas: gpt-4o-2024-08-06 with Structured Outputs scored 100% versus under 40% for gpt-4-0613. Enabled with strict: true in a function definition or response_format of type json_schema. The first request with a new schema is slower (typically under 10 s, up to a minute for complex schemas). Limits at launch: a subset of JSON Schema; output cut off by max_tokens can break the schema; values can still be wrong; parallel function calls were not compatible with strict schemas (set parallel_tool_calls false). As of 16 Nov 2026 the function-calling guide no longer states that general limit: it says only that when a fine-tuned model calls several functions in one turn, strict mode is disabled for those calls.
  - Source: Introducing Structured Outputs in the API, OpenAI, 6 August 2024, https://openai.com/index/introducing-structured-outputs-in-the-api/ [type: company-blog]
  - Confidence: high. Volatile: yes (the parallel-call limit has narrowed since launch). Relevance: core.
  - Verified: corrected (currency): launch facts confirmed; the parallel-call limit is now documented only for fine-tuned models (checked https://developers.openai.com/api/docs/guides/function-calling, 16 Nov 2026).

C26. Anthropic's structured outputs, listed as stable in Nov 2026, also use constrained decoding with compiled grammars, through output_config.format for JSON responses and strict: true for tool inputs, but they accept only a subset of JSON Schema.
  - Details: Compiled grammars are cached for 24 h after last use; changing the schema structure (or the tool set) recompiles; objects need additionalProperties false; unsupported: recursive schemas, minimum/maximum/multipleOf, minLength/maxLength, complex types inside enums, external $ref, minItems other than 0 or 1; using an unsupported feature returns 400. SDK helpers can move unsupported constraints into descriptions and validate them locally.
  - Source: Structured outputs, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/structured-outputs [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. Extra details from the page: enums may hold only strings, numbers, booleans or nulls; changing only a tool's name or description does not recompile; changing output_config.format invalidates the prompt cache for that thread; some regex features (backreferences, lookarounds) are unsupported.

C27. The Berkeley Function Calling Leaderboard tests hallucinated tool use directly with relevance-detection cases, in which no supplied function fits and the correct behavior is to call none; it grades calls by abstract-syntax-tree matching and by executing them.
  - Details: Original categories (blog last updated 19 Aug 2024): simple, multiple (choose 1 of 2-4 functions), parallel, parallel multiple, relevance detection. V3 added multi-turn; V4 (leaderboard last updated 12 Apr 2026) adds holistic agentic evaluation; the overall score is an unweighted mean of sub-categories.
  - Source: Berkeley Function Calling Leaderboard (blog and leaderboard), UC Berkeley Gorilla project, 19 August 2024 / 12 April 2026, https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html ; https://gorilla.cs.berkeley.edu/leaderboard.html [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (multi-call categories are graded all-or-nothing; executable checks allow numeric results within 20% for real-time answers).

C28. When a user leaves out a required argument, Anthropic's docs say Claude Opus is much more likely to ask for it, while Claude Sonnet may ask (especially when prompted to think before a tool call) but may also infer a plausible value, such as a guessed city.
  - Details: Example: get_weather requires location; asked about the weather with no place given, a model may call it with a guessed location ("New York, NY") and unit ("fahrenheit"). The docs say the behavior is not guaranteed, especially for ambiguous prompts and less capable models. Treating such guesses as hallucinated arguments to test for is this file's inference, not the docs' wording.
  - Source: Tool use with Claude, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: removed "which is a common source of hallucinated arguments", which the docs do not say; the rest is confirmed.

C29. MCP separates protocol errors (unknown tool, malformed request, server error), returned as JSON-RPC errors, from tool execution errors (API failures, bad input values, business-rule violations), returned as a normal result with isError: true, and tells clients to pass execution errors to the model so it can correct itself.
  - Details: Example execution error: a departure date in the past, explained in plain text. An unknown tool returns code -32602. Clients may forward protocol errors too, but recovery is less likely.
  - Source: Tools, Model Context Protocol specification 2026-07-28, 28 July 2026, https://modelcontextprotocol.io/specification/2026-07-28/server/tools [type: spec]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (clients SHOULD pass execution errors to the model and MAY pass protocol errors).

C30. MCP is a JSON-RPC 2.0 protocol between hosts (LLM applications), clients (connectors inside the host) and servers (which offer resources, prompts and tools); the spec says tool descriptions and annotations from untrusted servers are untrusted and that hosts must get user consent before invoking tools.
  - Details: Server features: resources (context and data), prompts (templated messages and workflows), tools (functions the model can run); client feature in 2026-07-28: elicitation. Tools are model-controlled, but there should always be a human who can deny an invocation, with visible indicators and confirmation prompts. Servers must validate inputs, enforce access control, rate-limit calls and sanitize outputs; clients should confirm sensitive operations, show inputs before calling, validate results, time out calls and log usage. Tool names should be 1-128 characters; clients that aggregate servers should prefix names to avoid collisions.
  - Source: Specification and Tools, Model Context Protocol, 28 July 2026 (revision 2026-07-28), https://modelcontextprotocol.io/specification/2026-07-28 [type: spec]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (spec overview and https://modelcontextprotocol.io/specification/2026-07-28/server/tools). The consent principles are stated as key principles that MCP itself cannot enforce at the protocol level; tool names SHOULD use only A-Z, a-z, 0-9, underscore, hyphen and dot. https://modelcontextprotocol.io/specification/versioning lists 2026-07-28 as the current revision on 16 Nov 2026.

C31. MCP revision 2026-07-28 made the protocol stateless: it removed the initialize handshake and protocol-level sessions, so every request carries its protocol version and client capabilities, and servers that need state across calls return explicit handles that the model passes back as tool arguments.
  - Details: Major changes versus 2025-11-25: Mcp-Session-Id header removed from Streamable HTTP (SEP-2567); version and capabilities in each request's _meta plus a required server/discover RPC (SEP-2575); subscriptions/listen replaces the GET stream and resources/subscribe; ping and logging/setLevel removed; tasks moved into an official extension that polls with tasks/get and takes input with tasks/update (SEP-2663); Multi Round-Trip Requests, where a server returns resultType input_required with inputRequests and the client retries with inputResponses (SEP-2322); SSE resumability removed. Minor: tools/list should come back in a deterministic order (helps client caching and prompt-cache hits); ttlMs and cacheScope on list results; OpenTelemetry traceparent in _meta. Deprecated: Roots, Sampling and Logging; the HTTP+SSE transport; Dynamic Client Registration (in favor of Client ID Metadata Documents). Handle guidance: opaque IDs (for example basket_id), authorization re-checked on every call, stated lifetimes, expiry reported as a tool execution error.
  - Source: Key Changes (2026-07-28) and Tools, Model Context Protocol, 28 July 2026, https://modelcontextprotocol.io/specification/2026-07-28/changelog [type: spec]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. Extra details: every result now carries a required resultType ("complete" or "input_required"); ttlMs and cacheScope are required on list results and resources/read (SEP-2549); traceparent conventions are SEP-414; Roots/Sampling/Logging deprecation is SEP-2577; list results must not vary per connection but may vary by the authorization presented on each request. The versioning page (https://modelcontextprotocol.io/specification/versioning) describes backward compatibility with handshake-based revisions (2025-11-25 and earlier), so older servers and clients still use initialize.

C32. On 9 December 2025 Anthropic donated MCP to the Agentic AI Foundation, a directed fund under the Linux Foundation co-founded by Anthropic, Block and OpenAI, with goose and AGENTS.md as the other founding projects.
  - Details: Company-reported adoption: more than 10,000 active public MCP servers; 97M+ monthly SDK downloads across Python and TypeScript; used by ChatGPT, Cursor, Gemini, Microsoft Copilot and VS Code; 75+ MCP-based connectors in Claude's directory. Supporters named: Google, Microsoft, AWS, Cloudflare, Bloomberg. Governance model said to stay the same.
  - Source: Donating the Model Context Protocol and establishing the Agentic AI Foundation, Anthropic, 9 December 2025, https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C33. Agent2Agent (A2A) is the agent-to-agent counterpart of MCP: version 1.0 (released 12 March 2026) defines Agent Cards for discovery and stateful Tasks with a fixed lifecycle, carried over JSON-RPC, gRPC or HTTP+JSON bindings, and in August 2026 A2A joined the Agentic AI Foundation.
  - Details: Agent Card = identity, skills, endpoint and auth requirements; Task states: submitted, working, input-required, auth-required, completed, failed, canceled, rejected (terminal: completed, failed, canceled, rejected; interrupted: input-required, auth-required); Message (role user or agent) made of Parts (text, raw bytes, a url file reference, structured data); Artifact = task output made of Parts. Streaming updates and webhook push notifications for long tasks; agents stay opaque (no sharing of internal memory or tools). The A2A blog post of 27 Aug 2026 says A2A was accepted as a Growth Stage project of the foundation; the A2A blog dates the v1.0 release post to 12 Mar 2026.
  - Source: Agent2Agent (A2A) Protocol Specification, A2A Project, version 1.0.0, https://a2a-protocol.org/latest/specification/ ; A New Chapter for A2A: Joining the Agentic AI Foundation, A2A Project, 27 August 2026, https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ ; A2A Protocol Ships v1.0, A2A Project, 12 March 2026 (listed at https://a2a-protocol.org/latest/blog/page/2/) [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: "is joining the foundation (date only from a URL)" became "joined as a Growth Stage project, announced 27 Aug 2026" (the post itself says accepted); added the v1.0 release date (12 Mar 2026, from the A2A blog listing; the post body was not read); Part types updated to the spec's text, raw, url and data.

C34. Tool definitions cost context and accuracy: Anthropic reports that 58 tools across five MCP servers take about 55K tokens before a conversation starts, and that on-demand tool search cut definition overhead by 85% while raising tool-selection accuracy.
  - Details: Published 24 Nov 2025; company-reported. Overhead of up to 134K tokens seen before optimization; tool search took one setup from about 77K to about 8.7K tokens; MCP-eval accuracy rose from 49% to 74% (Opus 4) and from 79.5% to 88.1% (Opus 4.5). Programmatic tool calling (the model writes code that calls tools in a sandbox, keeping intermediate results out of context) cut average tokens from 43,588 to 27,297 (37%) on complex research tasks. Tool-use examples raised complex-parameter accuracy from 72% to 90%. Use tool search when definitions exceed about 10K tokens or there are 10+ tools; deferred tools are marked defer_loading: true, which also keeps the system prompt cacheable.
  - Source: Introducing advanced tool use on the Claude Developer Platform, Anthropic, 24 November 2025, https://www.anthropic.com/engineering/advanced-tool-use [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the five servers are GitHub 35 tools, Slack 11, Sentry 5, Grafana 5, Splunk 2; programmatic tool calling also raised internal knowledge retrieval from 25.6% to 28.5% and GIA from 46.5% to 51.2%, company-reported).

C35. Anthropic's tool-design guidance favors a few workflow-shaped tools over thin wrappers of every API endpoint, readable identifiers over UUIDs, token-efficient responses, and error messages that say how to fix the call.
  - Details: Published 11 Sep 2025. Example: one schedule_event tool instead of list_users, list_events and create_event. Namespacing by service and resource (asana_search, jira_search); a response_format parameter with concise and detailed options (72 vs 206 tokens in their example); pagination, filtering and truncation with sensible defaults (Claude Code caps tool responses at 25,000 tokens by default); unambiguous parameter names (user_id rather than user). Tool eval metrics: accuracy, runtime, number of calls, token use, tool errors; keep a held-out test set.
  - Source: Writing effective tools for agents — with agents, Anthropic (Ken Aizawa), 11 September 2025, https://www.anthropic.com/engineering/writing-tools-for-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (resource-level examples asana_projects_search and asana_users_search; prefix vs suffix naming changed eval results).

C36. Anthropic describes context engineering as curating the smallest set of high-signal tokens at each step, because recall falls as the context fills (context rot), and names compaction, tool-result clearing, structured note-taking and sub-agents as the main techniques for long tasks.
  - Details: Published 29 Sep 2025. Just-in-time retrieval: keep light identifiers (file paths, links) and load content through tools, or mix with some upfront context (Claude Code loads CLAUDE.md, then uses glob and grep). Sub-agents work in clean contexts and return condensed summaries, often 1,000-2,000 tokens. System prompts at the right altitude, a minimal non-overlapping tool set, a few canonical examples.
  - Source: Effective context engineering for AI agents, Anthropic, 29 September 2025, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (tool-result clearing is described as one of the lightest-touch forms of compaction).

C37. LangGraph separates thread-scoped short-term memory (agent state saved by a checkpointer) from cross-thread long-term memory (a store organized by namespaces), and classifies long-term memory as semantic, episodic or procedural.
  - Details: Semantic = facts and preferences, kept either as one profile (easy to read, error-prone as it grows) or as a collection of small documents (better recall, harder updates and deletes). Episodic = past experiences, often reused as few-shot examples. Procedural = rules and instructions such as the system prompt, refined through reflection. Writing memories in the hot path makes them available immediately but adds latency; background writes add no latency but can leave other threads without recent facts.
  - Source: Memory overview, LangChain (LangGraph documentation), undated (read 16 Nov 2026), https://docs.langchain.com/oss/python/langgraph/memory [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (long-term memories are stored as JSON documents; procedural memory also includes model weights and code).

C38. Anthropic's memory tool is client-side: the model issues file commands against a /memories directory that your application maps onto its own storage, so retention, size limits and path-traversal checks are your job.
  - Details: Tool type memory_20250818; commands view, create, str_replace, insert, delete, rename; errors returned with is_error: true. The API adds an instruction to check memory first and to assume the context can be reset at any time. Pairs with context editing (clearing old tool results on the client) and server-side compaction. Security: reject paths outside /memories (including ../ and URL-encoded forms), strip sensitive data, expire stale files.
  - Source: Memory tool, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (status stable, no beta header; available on Claude 4 and later models; ZDR-eligible because storage is client-side).

C39. Anthropic's agent-evaluation guide defines the vocabulary interviewers increasingly use (task, trial, grader, transcript, outcome, evaluation harness, agent harness) and contrasts pass@k, the chance that at least one of k trials succeeds, with pass^k, the chance that all k succeed.
  - Details: Published 9 Jan 2026. Example: 75% per-trial success gives pass^3 = 0.75^3 ≈ 42%; the two metrics are equal at k = 1, and as k grows pass@k approaches 100% while pass^k falls toward 0. Outcome = the final environment state (a reservation exists in the database), not what the agent says. Graders: code-based (fast, objective, brittle), model-based (flexible, needs human calibration), human (gold standard, slow). Practice: start with 20-50 tasks drawn from real failures; grade what the agent produced, not the path; give partial credit; capability evals start at a low pass rate, regression evals sit near 100%, and mastered capability tasks graduate into the regression suite; read transcripts. Cautionary examples: Opus 4.5 failed a τ2-bench task as written by finding a policy loophole that helped the user; Opus 4.5's CORE-Bench score went from 42% to 95% after grading bugs were fixed; 0% across many trials usually signals a broken task.
  - Source: Demystifying evals for AI agents, Anthropic, 9 January 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the CORE-Bench jump also involved a less constrained scaffold; the 0% signal is stated as 0% pass@100 with frontier models).

C40. τ-bench evaluates customer-service agents against an LLM-simulated user, domain policy documents and database-backed tools, judges success by comparing the final database with a ground-truth state, and introduced the pass^k reliability metric.
  - Details: arXiv 17 Jun 2024 (Sierra). Estimator: pass^k = average over tasks of C(c,k)/C(n,k) for n trials with c successes; pass@k = 1 - average of C(n-c,k)/C(n,k). Reward r = r_action × r_output (database match times required information, such as dollar amounts, in the replies). τ-retail: 500 users, 50 products, 1,000 orders, 115 tasks; τ-airline: 500 users, 300 flights, 2,000 reservations, 50 tasks. User simulator gpt-4-0613 at temperature 1.0; agent at 0.0. gpt-4o function-calling agent: pass^1 61.2 (retail) and 35.2 (airline); retail pass^8 below 25%. The authors note r = 1 is necessary but not sufficient (an agent could act without explicit user confirmation). Sierra's blog (20 Jun 2024): all 12 tested agents struggled; common failures were policy violations, weak long-horizon planning and confusion between conflicting facts.
  - Source: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, Yao, Shinn, Razavi and Narasimhan (Sierra), 17 June 2024, https://arxiv.org/abs/2406.12045 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed against the full text (https://arxiv.org/html/2406.12045) and Sierra's post by Karthik Narasimhan (https://sierra.ai/blog/benchmarking-ai-agents). The main results use at least 3 trials per task; the arXiv page lists no affiliations, so "(Sierra)" rests on Sierra's blog.

C41. τ²-bench (June 2025) adds dual control: the simulated user also has tools and must act in a shared environment (a telecom troubleshooting domain), and agents perform markedly worse than when they act alone.
  - Details: arXiv 9 Jun 2025; telecom domain modeled as a Dec-POMDP; a compositional task generator; a user simulator constrained by the environment's tools and observable state; ablations separate reasoning errors from communication and coordination errors. The abstract page gives no headline scores.
  - Source: τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment, Barres et al., 9 June 2025, https://arxiv.org/abs/2506.07982 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the abstract reports significant drops from no-user to dual-control mode without numbers).

C42. The τ-bench repository now ships τ³-bench (full-duplex voice and a banking knowledge-retrieval domain) and τ-bench 2.0 (six languages, frozen task sets), and its maintainers say 2.0 scores are not comparable with the 1.x leaderboard.
  - Details: Domains: airline, retail, telecom, banking_knowledge, plus mock and intake (τ-Entity). τ³-bench v1.0 added 75+ task fixes and a banking_knowledge domain of 97 tasks over 698 documents; v1.0.1 (15 Jul 2026) fixed banking_knowledge grading. τ-bench 2.0.0 (19 Oct 2026, per CHANGELOG) adds multilingual text and voice packs in English, Spanish, Portuguese, Hindi, Chinese and Korean, voice-only banking_knowledge and intake benchmarks and a judge suite; communication checks are LLM-judged by default; the NL-assertion judge and voice user simulator use gpt-5.4-mini; English retail and telecom each use 50 replacement tasks. Leaderboard at taubench.com. MIT license; about 2.5k stars on 16 Nov 2026.
  - Source: sierra-research/tau2-bench README and CHANGELOG, Sierra Research, read 16 Nov 2026, https://github.com/sierra-research/tau2-bench ; https://github.com/sierra-research/tau2-bench/blob/main/CHANGELOG.md [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the 2.0 date was "not shown"; the CHANGELOG dates 2.0.0 to 19 Oct 2026 and v1.0.1 to 15 Jul 2026 (the 1.0.0 heading carries a placeholder date). Added the 2.0.0 changes and the banking_knowledge size. Confidence raised from medium to high.

C43. Anthropic's multi-agent Research system (Claude Opus 4 lead, Claude Sonnet 4 sub-agents) beat a single Opus 4 agent by 90.2% on an internal research eval, but multi-agent runs used about 15 times the tokens of a chat, against about 4 times for a single agent.
  - Details: Published 13 Jun 2025; company-reported. Orchestrator-worker pattern; the lead saves its plan to memory because context can be truncated past 200,000 tokens; a citation agent attaches sources. On BrowseComp, token usage alone explained about 80% of performance variance (three factors, token usage, number of tool calls and model choice, explained 95%). Parallel tool calls cut research time by up to 90% on complex queries. Eval: started with about 20 queries; one LLM-judge prompt scored factual accuracy, citation accuracy, completeness, source quality and tool efficiency (0.0-1.0 plus pass/fail); human testers noticed that the agents preferred SEO content farms. Operations: resume from checkpoints, full tracing, rainbow deployments. Weaker fits: tasks that need shared context or have many dependencies between agents; the post adds that most coding tasks have fewer truly parallelizable subtasks than research.
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected (minor): the post does not call coding a poor fit outright; it says most coding tasks offer less parallelism than research. Added the three-factor 95% figure. Numbers confirmed.

C44. Cognition argues that the default should be a single-threaded linear agent, because sub-agents that lack the full context make conflicting implicit decisions.
  - Details: Published 12 Jun 2025. Principles: share full agent traces, not just individual messages; actions carry implicit decisions. Example: two sub-agents building parts of a Flappy Bird clone produced mismatched visual styles. For long tasks, add a model that compresses history into key decisions (Cognition fine-tuned smaller models for this). As of June 2025, Claude Code's sub-agents answered narrow questions and did not run in parallel with the main agent.
  - Source: Don't Build Multi-Agents, Walden Yan (Cognition), 12 June 2025, https://cognition.com/blog/dont-build-multi-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C45. OWASP ranks prompt injection first (LLM01:2025), distinguishes direct from indirect injection, and says it is unclear whether any fool-proof prevention exists.
  - Details: Mitigations: constrain behavior in the system prompt; define output formats and check them with deterministic code; filter inputs and outputs; least privilege, with privileged functions handled in code rather than by the model; human approval for high-risk actions; mark and separate external content; adversarial testing that treats the model as an untrusted user.
  - Source: LLM01:2025 Prompt Injection, OWASP GenAI Security Project, 2025, https://genai.owasp.org/llmrisk/llm01-prompt-injection/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the page shows no publication date; the filtering mitigation mentions the RAG Triad).

C46. The lethal trifecta: an agent that combines access to private data, exposure to untrusted content and a way to communicate externally can be steered by injected instructions into leaking data, and filters that stop most attacks are not enough.
  - Details: Published 16 Jun 2025. Mixing MCP tools from different sources easily completes the trifecta. A guardrail that blocks 95% of attacks would be a failing grade by web-security standards. Mitigation: never give one agent setup all three.
  - Source: The lethal trifecta for AI agents: private data, untrusted content, and external communication, Simon Willison, 16 June 2025, https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the post notes a single MCP tool can provide all three, citing the GitHub MCP exploit).

C47. Meta's Agents Rule of Two says that within one session an agent should have at most two of three properties: processing untrustworthy input, access to sensitive systems or private data, and the ability to change state or communicate externally; an agent that needs all three should not run autonomously.
  - Details: Published 31 Oct 2025; inspired by Chromium's rule of 2 and the lethal trifecta. With all three: split work across sessions with fresh context, or add at least supervision, such as human-in-the-loop approval or another reliable validation method. Examples: a travel assistant with untrusted web input and private data needs human confirmation before actions such as reservations or deposits and limits web requests to URLs from trusted sources rather than URLs it builds; an email bot breaks the chain by reading only trusted senders, running without sensitive data, or sending only to trusted recipients or after a person approves the draft.
  - Source: Agents Rule of Two: A Practical Approach to AI Agent Security, Meta AI, 31 October 2025, https://ai.meta.com/blog/practical-ai-agent-security/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected (minor): "reservations or payments" became "reservations or deposits"; added that web requests are limited to trusted-source URLs rather than agent-constructed ones, and Chromium's rule of 2 as the other inspiration. The fresh-session route is implied by the page's "without starting a new session" wording rather than spelled out.

C48. A 2025 paper by authors from Invariant Labs, IBM, EPFL, ETH Zurich, Swisscom, Google, Microsoft and other groups gives six design patterns that make agents resistant to prompt injection by ensuring untrusted input cannot trigger consequential actions.
  - Details: Patterns: action-selector (map requests to fixed actions; results never fed back), plan-then-execute (commit to a plan before reading untrusted data), LLM map-reduce (isolated sub-LLMs per untrusted item, constrained outputs aggregated), dual LLM (a privileged planner never sees untrusted data; a quarantined LLM without tools processes it), code-then-execute (the program is fixed before untrusted data is handled), context-minimization (remove the user's prompt from context once it has been used). Ten case studies include a customer-service chatbot, a SQL agent, an email and calendar assistant, a booking assistant and a software-engineering agent. arXiv v1 10 Jun 2025, v2 11 Jun 2025, v3 27 Jun 2025; 14 authors.
  - Source: Design Patterns for Securing LLM Agents against Prompt Injections, Beurer-Kellner et al., 10 June 2025, https://arxiv.org/abs/2506.08837 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the affiliation list was incomplete. The paper (https://arxiv.org/html/2506.08837) lists Invariant Labs, IBM, EPFL, ETH Zurich, Swisscom, Google, ETH AI Center, appliedAI Institute for Europe, Microsoft and Kyutai (work done at Lakera). Patterns and the ten case studies confirmed.

C49. CaMeL wraps the LLM in a system that extracts control and data flow from the trusted user query so that untrusted data can never change the program's flow, and it enforces capability-based policies on tool calls; on AgentDojo it completed 77% of tasks with provable security, against 84% for an undefended system.
  - Details: arXiv 24 Mar 2025, v2 24 Jun 2025; code published under the google-research GitHub organization. Capabilities block exfiltration of private data through unauthorized data flows.
  - Source: Defeating Prompt Injections by Design, Debenedetti et al., 24 March 2025, https://arxiv.org/abs/2503.18813 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (code at github.com/google-research/camel-prompt-injection; 10 authors).

C50. LangGraph implements human approval with interrupt(), which pauses the graph, saves state through a checkpointer under a thread_id and resumes with Command(resume=...); on resume the interrupted node re-runs from its beginning, so side effects placed before the interrupt must be idempotent.
  - Details: Patterns: approve or reject before a critical step, review and edit state, review a tool call and edit its arguments, validation loops. Caveats: do not wrap interrupt() in a bare try/except; keep the order of interrupts deterministic (resume values are matched by index); payloads must be JSON-serializable; typed resume schemas since langgraph 1.2.12; production needs a database-backed checkpointer.
  - Source: Interrupts, LangChain (LangGraph documentation), undated (read 16 Nov 2026), https://docs.langchain.com/oss/python/langgraph/interrupts [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (typed resume uses interrupt's response_schema argument; only Pydantic-based types are validated; parallel interrupts are resumed with a map of interrupt IDs to values; static breakpoints are for debugging only).

C51. Retries need jitter: AWS's analysis shows that under contention the total work grows roughly with the square of the number of competing clients, and that randomized exponential backoff sharply cuts client work and server load, with Full Jitter doing the least work.
  - Details: Published 4 Mar 2015 (updated May 2023). Variants: capped exponential backoff; Full Jitter (sleep drawn at random across the whole backoff range); Equal Jitter (keep part of the backoff, randomize the rest; more work and slower); Decorrelated Jitter (the range grows from the previous random sleep; finishes slightly faster than Full Jitter with a little more work). Backoff and jitter reduce but do not remove the N-squared growth.
  - Source: Exponential Backoff And Jitter, Marc Brooker (AWS Architecture Blog), 4 March 2015, https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the May 2023 note says most AWS SDKs now support backoff with jitter in their standard or adaptive retry modes; with 100 contending clients, jitter cut calls by more than half).

C52. Anthropic's API docs say to retry 500 errors with exponential backoff, note that the official SDKs already retry connection errors, 429s and 5xx errors twice by default while honoring retry-after, and warn that a 429 caused by a tier spend cap has no retry-after and keeps failing.
  - Details: Error types: 400 invalid_request_error, 401 authentication_error, 402 billing_error, 403 permission_error, 404 not_found_error, 409 conflict_error, 413 request_too_large, 429 rate_limit_error, 500 api_error, 504 timeout_error, 529 overloaded_error. The retry count is set with max_retries. Every response has a request-id header. Use streaming or the Message Batches API for long requests (over 10 minutes); errors mid-stream arrive as SSE error events after a 200 response.
  - Source: Claude API errors, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/api/errors [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. Extra details: a spend limit you set yourself returns 400 invalid_request_error, not 429; the tier spend-cap 429 carries error_code enforced_spend_limit_reached and a ramp-limit 429 carries ramp_limit_exceeded (https://platform.claude.com/docs/en/api/rate-limits); request size limits are 128 MB for Messages and 256 MB for Batches.

C53. Safe retries of money-moving calls depend on idempotency keys: Stripe stores the result of the first request made with a key and returns it to retries, rejects reuse of a key with different parameters, and lets v1 keys be pruned once they are 24 hours old.
  - Details: Idempotency-Key header on POST requests (GET and DELETE are idempotent by definition); keys up to 255 characters; V4 UUIDs suggested; no personal data in keys; results are saved only once endpoint execution begins, so validation failures and concurrency conflicts can be retried. In API v2, retries drive failed or partly failed work to completion where possible.
  - Source: Idempotent requests (API reference), Stripe, undated (read 16 Nov 2026), https://docs.stripe.com/api/idempotent_requests [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (v1 replays the saved response, including 500 errors; a key reused after pruning creates a new request).

C54. Prompt caching rewards stable prefixes: on Anthropic's API a cache write costs 1.25 times the base input price (5-minute lifetime) or 2 times (1-hour lifetime) and a cache read 0.1 times by default, and the cached prefix is ordered tools, then system, then messages, so changing a tool definition invalidates everything after it.
  - Details: Default lifetime 5 min, refreshed at no extra cost on each use and measured from the start of the request that reads or writes the entry; minimum cacheable length 512-4,096 tokens depending on model (512 for the 5.x models, 4,096 for Opus 4.6, Opus 4.5 and Haiku 4.5); read price 0.05x on Opus 5.5 and Sonnet 5.5 and 0.025x on Fable 5.2, Mythos 5.2, Fable 5.1 and Mythos 5.1 (Fable 5 and Mythos 5 stay at 0.1x); changing tool_choice invalidates only the message level; cached reads do not count toward input-tokens-per-minute limits (cache writes do); output is identical to an uncached call. MCP 2026-07-28 asks servers to return tools/list in a deterministic order partly to improve prompt-cache hit rates.
  - Source: Prompt caching, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/prompt-caching [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: "changing tool_choice invalidates the system and message levels" was wrong; the invalidation table keeps tools and system cached and invalidates only messages. The rate-limit point is confirmed on https://platform.claude.com/docs/en/api/rate-limits (cache-aware ITPM). Prices confirmed, for example Opus 5.5 at $4 base input, $5 and $8 cache writes, $0.20 cache hits per million tokens.

C55. A working code-editing agent fits in under 400 lines: Amp's tutorial builds one in Go with three tools (read_file, list_files, edit_file) and a loop that sends the conversation, runs any requested tools and appends their results.
  - Details: Published 15 Apr 2025; uses the Anthropic Go SDK. Lessons: tool use is a simple contract (describe tools, run what the model asks for, return results); the API is stateless, so the client resends the whole conversation each turn; the model decides on its own when a tool helps.
  - Source: How to Build an Agent, Thorsten Ball (Amp), 15 April 2025, https://ampcode.com/how-to-build-an-agent [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (running totals of about 90, 190 and 300 lines; the post says most of the code is boilerplate).

C56. mini-swe-agent shows how small a competitive coding agent can be: an agent class of about 100 lines of Python with bash as its only tool, no tool-calling API, a linear history and each command run independently via subprocess.run; the project reports over 74% on SWE-bench Verified.
  - Details: From the SWE-agent team; MIT; about 9.7k stars on 16 Nov 2026; labelled v2 (no release number shown). The score is project-reported and depends on the model used.
  - Source: mini-swe-agent README, SWE-agent team, undated (read 16 Nov 2026), https://github.com/SWE-agent/mini-swe-agent [type: repo]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the README does not name the model behind the >74% figure).

C57. The 12-factor agents guide argues that most production agents are mostly deterministic code with LLM steps at key points, and gives twelve principles such as owning your prompts, context window and control flow, contacting humans through tool calls, and making the agent a stateless reducer.
  - Details: Factors: natural language to tool calls; own your prompts; own your context window; tools are just structured outputs; unify execution state and business state; launch/pause/resume with simple APIs; contact humans with tool calls; own your control flow; compact errors into the context window; small, focused agents; trigger from anywhere; make your agent a stateless reducer. Code Apache-2.0, content CC BY-SA 4.0; about 27.2k stars on 16 Nov 2026.
  - Source: 12-Factor Agents, HumanLayer, undated (read 16 Nov 2026), https://github.com/humanlayer/12-factor-agents [type: repo]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C58. SWE-bench Verified is a 500-task, human-validated subset of SWE-bench built because some original tasks had underspecified issues, overly specific tests or unreliable environments; GPT-4o resolved 33.2% of it with the Agentless scaffold versus 16% on the original set.
  - Details: Announced 13 Aug 2024, updated 24 Feb 2025 (OpenAI). Anthropic's January 2026 eval guide says Verified scores have climbed past 80%, close to saturation.
  - Source: Introducing SWE-bench Verified, OpenAI, 13 August 2024, https://openai.com/index/introducing-swe-bench-verified/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (93 developers labeled 1,699 samples, three annotators each; 68.3% were filtered out; environment problems were handled with a new Docker-based harness rather than by annotation; single-seed result). The 80% statement is confirmed in C39's source.

C59. Huyen's list of common generative-AI pitfalls includes using generative AI where simpler methods work, starting with agent frameworks and other complexity before trying direct API calls and prompting, and dropping human evaluation in favor of AI judges.
  - Details: Published 16 Jan 2025. Other pitfalls: confusing a bad product with bad AI, over-indexing on early demos, crowdsourcing use cases instead of choosing them strategically.
  - Source: Common pitfalls when building generative AI applications, Chip Huyen, 16 January 2025, https://huyenchip.com/2025/01/16/ai-engineering-pitfalls.html [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the "start too complex" examples are an agentic framework when direct API calls work, a vector database when term-based retrieval works, fine-tuning when prompting is enough, and semantic caching).

C60. Hosted agent harnesses are now a build-versus-buy option in design answers: Claude Managed Agents (beta header managed-agents-2026-04-01) runs the agent loop, sandbox, tool execution, caching and compaction for you, organized as agents, environments, sessions and events.
  - Details: Built-in tools: bash, file operations, web search and fetch (with domain allow or block lists), MCP servers; Anthropic-managed or self-hosted sandboxes; stateful sessions with stored history; scheduled runs; not eligible for zero data retention except when self-hosted. Anthropic's 2024 Building effective agents page now points readers here.
  - Source: Claude Managed Agents overview, Anthropic, undated (beta; read 16 Nov 2026), https://platform.claude.com/docs/en/managed-agents/overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. Extra details: also not HIPAA-eligible; endpoints /v1/agents, /v1/sessions and /v1/environments; Managed Agents endpoints are limited to 300 create and 1,200 read requests per minute per organization (rate-limits page); MCP tunnels are in a narrower research preview.

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified (16 Nov 2026) |
|---|---|---|---|---|---|---|---|
| τ-bench family (sierra-research/tau2-bench) | https://github.com/sierra-research/tau2-bench | Benchmark for tool-agent-user interaction with simulated users and policy documents; airline, retail, telecom, banking_knowledge; text and voice | τ-bench 2.0.0, 19 Oct 2026 (CHANGELOG); τ³-bench v1.0.1, 15 Jul 2026 | MIT | ~2.5k (16 Nov 2026) | Origin of pass^k; 2.0 scores not comparable with 1.x | corrected: 2.0.0 date found in CHANGELOG.md |
| OpenAI Agents SDK (openai-agents-python) | https://github.com/openai/openai-agents-python | Lightweight multi-agent framework: agents, handoffs, guardrails, sessions, tracing, human in the loop | 0.24.0, 15 Oct 2026 (PyPI) | MIT | ~30.7k (16 Nov 2026) | Provider-agnostic; a JS/TS version exists (openai/openai-agents-js); README now also lists sandbox, realtime and voice agents | confirmed (PyPI, GitHub) |
| LangGraph | https://pypi.org/project/langgraph/ | Graph-based agent orchestration with checkpointers, interrupts and a long-term memory store | 1.2.22, 14 Nov 2026 (PyPI) | MIT | not checked | Typed resume input since 1.2.12 | confirmed (PyPI) |
| mini-swe-agent | https://github.com/SWE-agent/mini-swe-agent | About 100-line, bash-only coding agent | v2 (no release number shown) | MIT | ~9.7k (16 Nov 2026) | Reports >74% on SWE-bench Verified; good model for an agent-loop coding exercise | confirmed |
| 12-factor-agents | https://github.com/humanlayer/12-factor-agents | Principles for production LLM agents | no tagged releases (273 commits) | Apache-2.0 (code), CC BY-SA 4.0 (content) | ~27.2k (16 Nov 2026) | Arguments for owning control flow and context | confirmed |
| Model Context Protocol specification | https://modelcontextprotocol.io/specification/2026-07-28 | Protocol for hosts, clients and servers to share tools, resources and prompts | 2026-07-28 (listed as current on the versioning page) | MIT (README of github.com/modelcontextprotocol/modelcontextprotocol) | ~9.7k for the spec repo (16 Nov 2026) | Stateless since 2026-07-28; under the Agentic AI Foundation since Dec 2025 | corrected: license and stars filled in |
| A2A protocol | https://a2a-protocol.org/latest/specification/ | Agent-to-agent protocol (Agent Cards, Tasks, Messages, Artifacts) | 1.0.0, released 12 Mar 2026 (A2A blog) | Apache-2.0 (github.com/a2aproject/A2A) | ~26.6k (16 Nov 2026) | Linux Foundation project contributed by Google; joined the Agentic AI Foundation as a Growth Stage project (27 Aug 2026) | corrected: date, license, stars and foundation status |
| Berkeley Function Calling Leaderboard | https://gorilla.cs.berkeley.edu/leaderboard.html | Function-calling benchmark incl. relevance (no-call) detection, multi-turn and agentic tests | V4, last updated 12 Apr 2026 | not checked | not checked | Reference for hallucinated-call questions | confirmed |
| Claude Managed Agents (product) | https://platform.claude.com/docs/en/managed-agents/overview | Hosted agent harness with sandboxes, sessions and built-in tools | beta (header managed-agents-2026-04-01) | proprietary | n/a | Not eligible for zero data retention unless self-hosted | confirmed |

## Case studies

**Klarna AI assistant (customer service)**
- What it does: handles customer-service chats about refunds, returns, payment issues, cancellations, disputes and invoice errors in 23 markets and more than 35 languages; customers can still reach live agents.
- Architecture: powered by OpenAI; the announcement gives no model, tool, guardrail or review details.
- Evaluation: only business metrics are reported.
- Reported numbers (company-reported, first month): 2.3 million conversations, about two-thirds of customer-service chats; work equal to about 700 full-time agents; customer satisfaction on par with human agents; 25% fewer repeat inquiries; resolution time down from 11 minutes to under 2; an estimated $40 million USD profit improvement in 2024.
- Lessons and failures: a common opener for support-agent prompts, but the figures are first-month and company-reported with no published method; later reports about Klarna rebalancing toward human staff were not verified here.
- Date: 27 February 2024. URL: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/
- Verified: confirmed (press release read 16 Nov 2026; available 24/7; also covers balance and payment-schedule questions).

**Uber QueryGPT (text-to-SQL)**
- What it does: turns plain-English questions into SQL over Uber's data platform.
- Architecture: version 1 was RAG with k-nearest-neighbor search over table schemas and SQL samples used as few-shot examples (3 tables and 7 samples retrieved from 7 Tier 1 tables and 20 queries), and accuracy fell as tables were added; some Tier 1 schemas with 200+ columns took 40-60K tokens when the largest model then allowed 32K. The current design uses workspaces (curated tables and SQL samples per business domain; 12 system workspaces), an intent agent that maps the question to workspaces, a table agent whose table picks the user can confirm or edit, and a column-prune agent that drops irrelevant columns to cut tokens, cost and latency. The Learnings section says a prompt enhancer was needed for vague questions; it is not listed as a current component.
- Evaluation: a hand-verified golden set of real questions with intent, required tables and reference SQL; per-question metrics: intent accuracy, table overlap (0-1), whether the query runs, whether it returns rows, and an LLM-judged similarity to the golden SQL (0-1); about 5% run-to-run variation is ignored in favor of trends.
- Reported numbers (company-reported): about 1.2 million interactive queries per month on the platform (Operations about 36%); writing a query takes about 10 minutes versus an estimated 3 with QueryGPT; a limited release reached about 300 daily active users, about 78% of whom said it saved time.
- Lessons and failures: LLMs work best as narrow classifiers (intent, table, column); hallucinated tables and columns remained unsolved and a validation agent was being explored; users expect very high accuracy, so pick the target persona carefully.
- Date: 19 September 2024. URL: https://www.uber.com/blog/query-gpt/
- Verified: corrected: the prompt enhancer moved from "current design" to "stated need"; the 40-60K-token figure is tied to version 1's Tier 1 schemas. Other numbers confirmed (byline Jeffrey Johnson, Callie Busch, Abhi Khune).

**LinkedIn SQL Bot (text-to-SQL, multi-agent)**
- What it does: an assistant inside LinkedIn's DARWIN data platform that finds tables, writes and fixes SQL and respects data-access permissions.
- Architecture: multi-agent system on LangChain and LangGraph; embedding retrieval over certified table descriptions, narrowed by access popularity and personalized by org chart and access-history groups; a knowledge graph built from DataHub schemas, query-log statistics and certified notebooks; LLM re-rankers (top 20 tables down to 7, then fields); a planner told to minimize steps; validators that check tables and fields exist and run EXPLAIN, followed by a self-correction agent; intent classification that picks the response type (table discovery, dataset Q&A, query writing); a guided mode where the user reviews tables and steps; permission-aware suggestions.
- Evaluation: a benchmark of more than 130 questions across 10 product areas; table and field recall, hallucination rate, syntax correctness and latency; query accuracy scored by human experts and an LLM judge; about 60% of questions have several valid answers, and ignoring that under-reported recall by 10-15%; the judge landed within 1 point of the human score about 75% of the time, with expert review every three months.
- Reported numbers (company-reported): about 95% of surveyed users rated query accuracy Passes or better and about 40% Very Good or Excellent; the Fix with AI button for failed queries accounts for about 80% of sessions; embedding the bot in DARWIN raised adoption 5-10x over the standalone prototype.
- Lessons: good table descriptions and example queries drive table recall; personalization narrows ambiguous questions; living inside the user's workflow matters more than a separate chatbot; benchmarks need multiple accepted answers.
- Date: 9 December 2024. URL: https://www.linkedin.com/blog/engineering/ai/practical-text-to-sql-for-data-analytics
- Verified: confirmed (lead author Albert Chen with 17 co-authors; the access-history grouping uses Independent Component Analysis, and group membership is also used to suggest code with a group's credentials when the user has access through a group).

**Shopify Sidekick (merchant assistant agent)**
- What it does: lets merchants run their stores through natural language (customer segments, product forms, admin navigation).
- Architecture: an agentic loop; Shopify found tool counts of 0-20 easy to debug, 20-50 blurry at the boundaries and 50+ hard to reason about; a growing system prompt caused instruction bloat, fixed with just-in-time instructions returned alongside tool data only when relevant (localized guidance, prompt-cache efficiency, modularity by beta flag, model or page).
- Evaluation: moved from curated golden sets to ground-truth sets sampled from production conversations, labeled by at least three product experts with agreement measured by Cohen's kappa, Kendall tau and Pearson correlation; LLM judges are tuned until they approach human agreement (one judge's kappa went from 0.02 to 0.61 against a human baseline of 0.69); an LLM merchant simulator replays conversation goals against candidate systems before release.
- Training: GRPO with gated rewards that combine procedural checks (syntax, schema) with judge scores; observed reward hacking: refusing hard tasks, using customer tags as a catch-all filter, schema violations such as hallucinated IDs and wrong enum values; after fixes, syntax validation went from about 93% to 99% and average judge correlation from 0.66 to 0.75 (company-reported).
- Lessons: add tools only with clear boundaries, build modularly, avoid multi-agent designs early, use several specialized judges validated against humans, plan for reward hacking, invest in user simulators.
- Date: 26 August 2025. URL: https://shopify.engineering/building-production-ready-agentic-systems
- Verified: confirmed (author Andrew McNamara, based on an ICML 2025 talk; after the fixes, end-to-end conversation quality matched the supervised fine-tuning baseline).

**Anthropic Research (multi-agent deep research)**
- What it does: Claude's research feature, which plans searches, runs them in parallel and writes a cited report.
- Architecture: orchestrator-worker; Claude Opus 4 lead agent plans and spawns Claude Sonnet 4 sub-agents that search in parallel; the lead saves its plan to memory to survive context truncation past 200,000 tokens; a citation agent attaches sources to claims.
- Evaluation: started with about 20 representative queries; a single LLM-judge prompt with a rubric (factual accuracy, citation accuracy, completeness, source quality, tool efficiency); human testers caught failures automation missed, such as the agents favoring SEO content farms.
- Reported numbers (company-reported): 90.2% better than single-agent Opus 4 on an internal research eval; token use explained about 80% of BrowseComp variance; agents use about 4x the tokens of chat and multi-agent systems about 15x; parallel tool calling cut research time by up to 90% on complex queries.
- Lessons and failures: errors compound in stateful agents, so resume from checkpoints; trace everything in production; deploy with rainbow deployments so running agents are not broken; synchronous sub-agents create bottlenecks; weaker fit for tightly coupled tasks, and most coding tasks offer less parallelism than research.
- Date: 13 June 2025. URL: https://www.anthropic.com/engineering/multi-agent-research-system
- Verified: corrected (minor): see C43; the coding point is softened to match the post.

**OpenAI deep research**
- What it does: an agentic ChatGPT capability that runs multi-step web research and produces a cited report, taking 5 to 30 minutes per task.
- Architecture: a version of o3 optimized for web browsing and data analysis, trained end to end with reinforcement learning on hard browsing and reasoning tasks (the same RL methods as o1); the announcement gives no orchestration or memory details beyond browsing and analysis tools.
- Evaluation and numbers (company-reported): 26.6% on Humanity's Last Exam (o3-mini high: 13.0%); GAIA average 72.57 (cons@64) versus a previous best of 63.64.
- Lessons and failures: can hallucinate facts or draw wrong inferences (less often than earlier ChatGPT models, per internal evals); struggles to separate authoritative information from rumor; weak confidence calibration.
- Date: 2 February 2025 (page updated through 10 February 2026). URL: https://openai.com/index/introducing-deep-research/
- Verified: confirmed. The 10 Feb 2026 update added connections to any MCP server or app, restricting searches to trusted sites, real-time progress and mid-run interruption; GAIA pass@1 average was 67.36; a lighter o4-mini-based version arrived 24 Apr 2025.

## Interview questions

The topic scope asked for 25 or more questions, so this section holds 31, grouped as design prompts, concept questions and coding exercises. Claim numbers in brackets point to the evidence. Verifier notes are marked [Verifier: ...].

**System design prompts**

1. Design a customer-support agent for a food-delivery app that can look up orders, issue refunds within policy and escalate to people. Difficulty: hard.
   - Clarify: channels (chat, voice), peak load (dinner rush), languages, the refund policy and caps, cases that must reach a person (food-safety or allergy incidents, courier safety, fraud flags), per-turn latency budget, PII and payment constraints.
   - Metrics: correct-resolution rate without a human, refund accuracy (dollars refunded in error), policy-violation rate, escalation precision and recall, CSAT, p95 turn latency, cost per resolved conversation; offline pass^k on simulated tasks [C39, C40].
   - Shape: deterministic workflows for common intents (where is my order, cancel before pickup); an agent loop only for open-ended cases, with a turn cap that escalates [C14, C15].
   - Tools (few, non-overlapping [C16, C35]): get_order scoped server-side to the authenticated customer; policy lookup over the refund policy; check_refund_eligibility written in code and returning the maximum allowed amount; issue_refund that re-checks eligibility, enforces a cap and carries an idempotency key [C53]; handoff_to_human with a summary and priority.
   - Safety: identity comes from the session, never from the model; tool risk tiers and human approval above an amount threshold or at low confidence [C17]; classifiers for off-topic and injection attempts, PII filtering on outputs [C17, C45]; Rule of Two check: the agent has all three properties (untrusted customer text and courier notes, private order data, the power to issue refunds), so it must not act unsupervised; every refund passes deterministic server-side eligibility checks and caps, and amounts above a threshold need a person's approval [C47].
   - Memory: session state (order in focus, steps done) plus a small customer profile; hand a summary to the human on escalation [C36, C37].
   - Evaluation and rollout: a τ-bench-style simulator whose graders check database state (refund row exists, right amount) [C40]; an LLM judge for tone calibrated against human labels; a regression suite built from production failures [C39]; shadow mode, then canary, then A/B.
   - Operations: tracing per tool call, cost dashboards, backoff with jitter on model 429/5xx/529 [C51, C52], fall back to the human queue if the model provider is down. [Verifier: do not retry a spend-cap 429, which has no retry-after (C52); keep the session as a durable event log so a crashed worker can resume (V1); a stable cached prefix also raises effective rate-limit headroom on Anthropic's API (V5).]
   - Likely follow-ups: a customer pastes text claiming the courier promised a full refund (injection through conversation); a duplicate refund after a network retry; partial refunds for missing items; abusive users.

2. Design a coding assistant that resolves a GitHub issue end to end. Difficulty: hard.
   - Tools shaped for the agent: search, read, exact-match edit, run tests, all with absolute paths [C14, C55]; sandboxed execution; destructive commands and pushes need approval.
   - Context: just-in-time retrieval with grep/glob plus a project memory file [C36]; one main agent, with read-only sub-agents for investigation [C44].
   - Verification: run the tests in the loop; evaluate on SWE-bench Verified-style tasks plus internal repositories; track resolved rate, pass^k, cost and time [C56, C58]. [Verifier: for multi-session work, a progress file plus a feature list that is marked passing only after end-to-end tests is Anthropic's documented pattern (V8).]

3. Design a travel-booking agent. Difficulty: hard.
   - Policy-bound domain like τ-airline [C40]; search tools are read-only, booking and payment tools write.
   - Confirm itinerary and price with the user before booking; untrusted web content plus private data means bookings and deposits need human confirmation and URLs are allow-listed [C47].
   - Partial failure (flight booked, hotel failed): compensating actions and idempotent booking calls [C53]; re-check prices between search and booking.
   - Evaluate with simulated users and database-state graders; report pass^k.

4. Design a deep-research agent. Difficulty: hard.
   - Orchestrator with parallel sub-agents, plan saved to memory, a citation pass [C43]; or a single RL-trained agent (OpenAI deep research, 5-30 minutes per task; see Case studies).
   - Budget: multi-agent runs about 15x chat tokens [C43]; cap breadth and depth per query.
   - Evaluation: start with about 20 queries and a rubric judge (factual accuracy, citation accuracy, completeness, source quality, tool efficiency), plus human review of source quality [C43].
   - Risks: rumor versus authority, weak calibration, checkpoint and resume for long runs.

5. Design a text-to-SQL or data-analysis agent for internal analysts. Difficulty: medium.
   - Route the question to a domain, retrieve candidate tables, re-rank, prune columns to save tokens, plan, then validate (tables exist, EXPLAIN passes) and self-correct (Uber, LinkedIn in Case studies).
   - Read-only database role, row limits, timeouts, permission checks; let users confirm tables.
   - Golden set with multiple valid answers; metrics: table recall, hallucinated tables, runs, returns rows, judged similarity.
   - Data values can carry injected text; see the SQL-agent case in the design-patterns paper [C48].

6. Design an email or support-ticket triage agent. Difficulty: medium.
   - Mostly a workflow: classify with structured output (enum labels), route, draft a reply; no autonomous sending [C14, C25, C26].
   - Email text is untrusted, so it must never trigger outbound actions; use quarantined or map-reduce processing [C47, C48].
   - Confidence thresholds send uncertain cases to a person; metrics: per-queue precision and recall, misroute rate, time to first response; eval set from historical tickets.

7. Design a multi-agent workflow (for example research, write, review), and argue whether you need it. Difficulty: hard.
   - Start with one agent; split only for branching logic or overlapping tools [C16]; manager versus handoffs [C16].
   - Share full traces or careful summaries [C36, C44]; account for token cost [C43]; checkpoint so one failure does not restart everything.
   - Evaluate each agent and the whole pipeline.

8. Design an insurance-claims agent that uses RAG while controlling token cost (reported at Scale AI [C3], secondary). Difficulty: hard.
   - Per-claim token budget, tight top-k, caching, routing easy steps to smaller models [C54, C16].
   - Humans decide high-stakes or low-confidence claims; evaluate retrieval and decisions separately; log citations for appeals [C3]; handle PII.

**Concept questions**

9. What is the difference between an agent and a workflow, and when would you not build an agent? Difficulty: easy. Outline: predefined code paths versus model-directed loops [C14, C15]; agents for open-ended tasks only; compounding error [C19]; simpler methods first [C59].

10. Explain ReAct. How does it differ from chain-of-thought and from plan-then-execute? Difficulty: medium. Outline: interleaved thought, action, observation grounded by tools [C18]; chain-of-thought has no grounding; plan-then-execute fixes the plan before untrusted data arrives, which is safer but less adaptive [C48]; reflection adds latency and cost [C20].

11. Walk through a function call end to end, inside the model and over the API. Difficulty: medium. Outline: schemas rendered into the system or developer message and billed [C21, C22]; the model was trained to emit calls in a special format (harmony: commentary channel, recipient functions.NAME, call stop token) [C24]; the API returns function_call or tool_use with an id; your code validates and executes; you return the result under the same id; the model continues; the API is stateless, so history is resent [C55]; tool_choice and parallel calls [C21, C22]. [Verifier: with Claude thinking on, the assistant turn's thinking blocks must be resent unchanged alongside the tool results (V6).]

12. What do strict mode and structured outputs guarantee, and what don't they? Difficulty: medium. Outline: constrained decoding gives schema validity [C25, C26]; not correct values; only a schema subset; first-call compile latency; truncation at max_tokens; business rules still checked in code.

13. How do you evaluate an agent? Difficulty: medium. Outline: tasks, trials, graders, transcripts, outcomes [C39]; database-state graders as in τ-bench [C40]; code, model and human graders; capability and regression suites; 20-50 tasks from real failures; pass^k, cost, latency and turns; read transcripts; online metrics after launch.

14. An agent succeeds on 90% of trials. What are pass@3 and pass^3, and which matters for a refund bot? What is end-to-end success for a 10-step task at 95% per step? Difficulty: easy. Outline: with independent trials at the same success rate, pass@3 = 1 - 0.1^3 = 0.999 and pass^3 = 0.9^3 = 0.729; a refund bot needs pass^k because every customer must get the right outcome [C39, C40]; 0.95^10 ≈ 0.60 [C19]; on real data use the per-task estimator C(c,k)/C(n,k) [C40]. [Verifier: arithmetic checked.]

15. How do you detect and reduce hallucinated tool calls and arguments? Difficulty: medium. Outline: failure categories [C20]; relevance-detection tests where the right answer is no call [C27]; strict schemas and enums [C21, C25]; check arguments against session facts and ask for missing ones [C28]; return actionable isError messages so the model can fix the call [C29]; fewer, clearer tools and tool search for large inventories [C34, C35]; readable IDs [C35]; monitor the invalid-call rate.

16. How do you defend an agent against prompt injection? Difficulty: hard. Outline: direct versus indirect injection; no fool-proof prevention [C45]; break the trifecta or apply the Rule of Two [C46, C47]; design patterns such as plan-then-execute and dual LLM [C48], CaMeL [C49]; least privilege, authorization in code, allow-listed outbound destinations, human approval for high-risk actions, separation of untrusted content, red-teaming [C45]; treat MCP tool descriptions from unknown servers as untrusted [C30]. [Verifier: for MCP integrations add token-audience checks, no token passthrough, and handles that are never treated as authentication (V2, V3).]

17. Design memory for an assistant that serves returning customers. Difficulty: medium. Outline: thread state with a checkpointer; a long-term store with semantic (profile), episodic (past resolutions) and procedural (rules) memory; hot-path versus background writes [C37]; just-in-time recall [C36]; what never to store, expiry and user deletion; memory as an attack surface (path traversal, injected memories) [C38]; measure whether memory improves resolution.

18. MCP versus plain function calling, and where does A2A fit? Difficulty: medium. Outline: function calling is the model and API mechanism; MCP standardizes discovery (tools/list) and invocation (tools/call) across processes and vendors over JSON-RPC [C30]; stateless since 2026-07-28 [C31]; MCP adds context cost and trust questions [C34, C46]; A2A is for delegating tasks to other agents [C33]; a few in-process tools need only function calling, while many external integrations or tools shared across apps justify MCP. [Verifier: servers and clients on 2025-11-25 or earlier still use the initialize handshake; the 2026-07-28 spec documents backward compatibility (C31).]

19. When would you use several agents instead of one? Difficulty: medium. Outline: parallel, breadth-first work with little shared state (research) versus tightly coupled work (most coding) [C43, C44]; split triggers [C16]; cost about 15x chat tokens [C43]; context isolation as a benefit; harder evaluation.

20. Your agent is too slow and too expensive. What do you change? Difficulty: medium. Outline: measure tokens per step first; cache stable prefixes [C54]; clear old tool results and compact [C36]; consolidate or defer-load tools [C34, C35]; route easy turns to smaller models [C14, C16]; parallel tool calls [C43]; programmatic tool calling [C34]; workflows for common intents; turn caps; streaming; batch offline work.

21. What guardrails do you put around a refund tool? Difficulty: medium. Outline: risk tier, amount cap and eligibility in code, idempotency key, approval threshold, per-user rate limit, audit log, output validation, input classifiers [C17, C45, C53]; measure the false-block rate as well as misses.

22. Where do people belong in the loop, and how do you implement approvals without executing a side effect twice? Difficulty: medium. Outline: triggers are repeated failure and high-risk actions [C17]; pause with interrupt, a checkpointer and a thread id, then resume [C50]; the node re-runs on resume, so side effects before the pause must be idempotent or moved after it [C50]; show the exact arguments for approval [C30]; time out pending approvals; contacting a person can itself be a tool call [C57].

23. What is context engineering, and how do you keep a long-running agent's context healthy? Difficulty: medium. Outline: context rot; compaction; tool-result clearing; notes and memory files; sub-agents returning 1,000-2,000-token summaries [C36, C38]; tool lists cost tokens [C34]. [Verifier: Anthropic's hosted harness keeps the full history in an external session log and chooses what enters the window instead of compacting irreversibly (V1); skills load instructions on demand (V7).]

24. How would you design tools for an agent rather than exposing your REST API as it is? Difficulty: medium. Outline: workflow-shaped tools, namespaces, readable IDs, concise responses, truncation defaults [C35]; poka-yoke parameters such as absolute paths [C14]; enums and no arguments your code already knows [C21]; actionable error messages [C29]; explicit handles for state [C31].

25. How do you know your LLM judge can be trusted? Difficulty: medium. Outline: calibrate against human labels with agreement statistics (Shopify's kappa 0.02 to 0.61 versus a human 0.69; LinkedIn's judge within 1 point of humans about 75% of the time, see Case studies); several narrow judges; periodic expert re-review; model graders need human calibration [C39]; do not drop human evaluation [C59].

26. Offline scores rose after a model or prompt change, but production complaints went up. What happened, and what do you do? Difficulty: hard. Outline: grader bugs or loopholes [C39]; saturation [C39, C58]; judge drift; reward hacking (Shopify, Case studies); eval data that no longer matches production (Shopify moved to sets sampled from production); path-based grading; read transcripts, rebuild the regression suite from fresh failures, segment by intent, gate releases with canaries and A/B tests.

**Coding exercises**

27. Implement a minimal agent loop with tool calls, a turn cap and error handling. Difficulty: medium.
   - Outline: keep the message list; call the model with tool schemas; if the reply has no tool calls, return its text; otherwise validate and run each call with a timeout, turn exceptions into error results the model can read, append the assistant turn and the results, and loop; stop at the turn cap and escalate [C15, C22, C29, C55]. Test with a fake model that returns scripted tool calls.
   - Sketch (illustrative):
     ```python
     def run_agent(messages, registry, call_model, max_turns=8):
         for _ in range(max_turns):
             reply = call_model(messages, tools=registry.schemas())
             messages.append(reply.as_message())
             if not reply.tool_calls:
                 return reply.text
             results = []
             for call in reply.tool_calls:
                 try:
                     args = registry.validate(call.name, call.arguments)
                     results.append(tool_result(call.id, registry.run(call.name, args)))
                 except Exception as err:  # unknown tool, bad args, timeout, tool failure
                     results.append(tool_result(call.id, f"{type(err).__name__}: {err}", is_error=True))
             messages.append(user_message(results))
         return escalate_to_human(messages)
     ```

28. Implement a tool router (registry) that validates arguments and enforces per-agent allow-lists and risk levels. Difficulty: medium. Outline: a map from name to schema, function, risk tier and timeout; an allow-list per agent or intent (compare OpenAI's allowed_tools) [C21]; JSON Schema validation before execution; unknown tools return an error result rather than crashing [C29]; high-risk calls go to an approval queue [C17]; namespaced names and a stable order for prompt caching [C31, C54]; log every call.

29. Write an async retry wrapper with exponential backoff, jitter, timeouts and idempotency. Difficulty: medium (reported as a Sierra coding task [C3], secondary).
   - Outline: retry only transient failures (connection errors, timeouts, 429 with retry-after, 5xx, 529) and never validation, auth or spend-cap errors [C52]; full jitter, meaning a random sleep between zero and the capped exponential delay [C51]; honor retry-after; a per-attempt timeout and an overall deadline; reuse the same idempotency key on every retry of a write [C53]; log each attempt.
   - Sketch (illustrative):
     ```python
     async def with_retries(op, *, attempts=5, base=0.5, cap=20.0, deadline_s=60.0):
         start = time.monotonic()
         for attempt in range(attempts):
             try:
                 return await asyncio.wait_for(op(), timeout=10.0)  # op reuses one idempotency key
             except (TransientError, asyncio.TimeoutError) as err:
                 delay = getattr(err, "retry_after", None) or random.uniform(0, min(cap, base * 2 ** attempt))
                 if attempt == attempts - 1 or time.monotonic() - start + delay > deadline_s:
                     raise
                 await asyncio.sleep(delay)
     ```

30. Implement the pass^k and pass@k estimators from n trials with c successes per task. Difficulty: easy. Outline: pass^k = C(c,k)/C(n,k) and pass@k = 1 - C(n-c,k)/C(n,k), each averaged over tasks [C40]; with Python's math.comb, comb(c, k) is 0 when c < k, which gives pass^k = 0 as it should; require n ≥ k.

31. Execute independent tool calls in parallel with per-call timeouts and partial-failure handling. Difficulty: medium. Outline: run calls concurrently with a per-call timeout and collect exceptions instead of failing the turn; map results back by call id; cap concurrency with a semaphore; parallelize only read-only or independent calls; turn parallel calls off when strict schemas or ordering matter [C21, C22, C25]; parallel tool calls cut research time by up to 90% in Anthropic's system [C43]. [Verifier: on OpenAI's current API the strict-schema reason applies only to fine-tuned models (C25); ordering and side effects remain the real reasons to serialize.]

## Common misconceptions

- Mistake: calling every LLM feature an agent and reaching for an agent first. Correction: start with deterministic code or a workflow; use an agent only when the steps cannot be predicted. Source: Anthropic, Building effective agents [C14]; OpenAI, A practical guide to building agents [C15]; Huyen, pitfalls [C59].
- Mistake: assuming more agents means better results. Correction: get the most out of one agent first; multi-agent runs cost about 15x chat tokens and fail when context is not shared. Source: OpenAI guide [C16]; Anthropic multi-agent research [C43]; Cognition [C44].
- Mistake: quoting pass@k as reliability. Correction: pass@k rewards one lucky success; customer-facing agents need pass^k, which falls as k grows. Source: τ-bench [C40]; Anthropic, Demystifying evals [C39].
- Mistake: saying the model runs the tool. Correction: the model emits a structured request; your application validates and executes client tools and returns the result. Source: OpenAI function calling docs [C21]; Anthropic tool use docs [C22].
- Mistake: assuming the API remembers the conversation. Correction: the Messages-style API is stateless; the client resends history on every turn. Source: Ball, How to Build an Agent [C55].
- Mistake: assuming strict mode makes tool calls correct. Correction: it guarantees schema-valid arguments, not correct values. Source: OpenAI Structured Outputs announcement [C25]; Huyen failure taxonomy [C20].
- Mistake: believing a firm system prompt or an injection classifier stops prompt injection. Correction: no fool-proof prevention is known; constrain the architecture (trifecta, Rule of Two, design patterns) and keep privileged actions in code. Source: OWASP LLM01:2025 [C45]; Willison [C46]; Meta [C47]; design-patterns paper [C48].
- Mistake: letting the model decide refund amounts or who is authorized. Correction: eligibility, caps and identity live in code and server-side checks; the model only proposes. Source: OWASP LLM01:2025 [C45]; OpenAI guide [C17].
- Mistake: describing MCP as a model feature that replaces function calling, or describing its sessions and initialize handshake. Correction: MCP is a JSON-RPC protocol for tool discovery and calls; the model still sees tools through function calling; since 2026-07-28 there is no initialize handshake or protocol session. Source: MCP specification [C30, C31]. [Verifier: deployments on 2025-11-25 or earlier still use the handshake, so say which revision you mean.]
- Mistake: grading the exact sequence of tool calls. Correction: grade outcomes such as database state and allow different valid paths, with partial credit. Source: Anthropic evals [C39]; τ-bench [C40].
- Mistake: waiting for hundreds of eval cases before measuring anything. Correction: 20-50 tasks drawn from real failures is a good start. Source: Anthropic evals [C39].
- Mistake: treating an LLM judge as ground truth. Correction: calibrate it against human labels and keep human review. Source: Anthropic evals [C39]; Huyen pitfalls [C59]; Shopify Sidekick (Case studies).
- Mistake: exposing every API endpoint as a tool. Correction: tool definitions cost context and accuracy; consolidate workflow-shaped tools or load them on demand. Source: Anthropic, advanced tool use [C34]; Anthropic, writing tools [C35].
- Mistake: retrying every failure immediately. Correction: retry only transient errors, with exponential backoff and jitter, and use idempotency keys on writes. Source: AWS [C51]; Anthropic API errors [C52]; Stripe [C53].
- Mistake: forcing a tool with tool_choice any or prefilling the assistant turn to force JSON. Correction: the newest Claude models reject both; use strict tool use or structured outputs. Source: Anthropic API errors [C23]. [Verifier: forced tool use is rejected on Opus 5.5, Sonnet 5.5 and Fable/Mythos 5.1-5.2 (not Haiku 5.5); prefill is rejected on Claude 4.6 and later and Mythos Preview.]
- Mistake (round behavior): name-dropping agentic, RAG or distributed without mechanics, skipping the evaluation and monitoring plan, jumping to fine-tuning, ignoring failure modes, over-engineering. Correction: tie each component to a metric and be ready to explain APIs, data flow and cost math. Source: IGotAnOffer guides [C2, C4, C5].
- Mistake (AI-assisted coding rounds): accepting AI output without review, making large unreviewed multi-file changes, vague prompts, being unable to explain the final code. Correction: plan first, use AI for well-defined subtasks, review and test everything, and keep ownership of the design. Source: Canva [C8]; Hello Interview [C9]; Using AI in Meta's AI-assisted coding interview, interviewing.io, undated, https://interviewing.io/blog/how-to-use-ai-in-meta-s-ai-assisted-coding-interview-with-real-prompts-and-examples [secondary; not re-checked by the verifier].
- Mistake: assuming AI use in interviews is either always cheating or always allowed. Correction: it depends on the company and the round; ask the recruiter. Source: OpenAI interview guide [C6]; Anthropic candidate guidance [C7]; Canva [C8].

## What changed recently

- MCP 2026-07-28 (28 Jul 2026) made the protocol stateless: no initialize handshake, no Mcp-Session-Id, per-request version and capabilities, server/discover, multi round-trip requests for elicitation, tasks as an extension, and deprecation of Roots, Sampling and Logging. Answers that describe MCP sessions, SSE resumability or sampling are now out of date [C31]. [Verifier: confirmed; the versioning page lists 2026-07-28 as current on 16 Nov 2026; legacy revisions keep the handshake.]
- MCP moved to the Agentic AI Foundation under the Linux Foundation (9 Dec 2025), and A2A, whose v1.0 shipped on 12 Mar 2026, joined it as a Growth Stage project (announced 27 Aug 2026) [C32, C33, V9].
- Agent evaluation vocabulary settled: Anthropic's January 2026 guide (tasks, trials, graders, outcomes, pass@k versus pass^k); τ²-bench added dual control (June 2025); τ³-bench (v1.0.1 on 15 Jul 2026) and τ-bench 2.0.0 (19 Oct 2026) added voice, knowledge retrieval and six languages [C39, C41, C42].
- Prompt-injection thinking moved from filters to architecture in 2025: CaMeL (March), the design-patterns paper and the lethal trifecta (June), Meta's Rule of Two (October); OWASP released a Top 10 for agentic applications for 2026 on 9 Dec 2025 (https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/; date confirmed, but the page shows only a download, so its list was still not retrieved) [C46-C49].
- Context engineering replaced prompt engineering as the frame for agents (September 2025), alongside tool-design guidance and on-demand tool loading: Anthropic's tool search and programmatic tool calling (November 2025), Agent Skills with progressive disclosure (October 2025, open standard December 2025) and OpenAI tool search for gpt-5.4 and later [C21, C34-C36, V7].
- Provider APIs changed in 2026: the newest Claude models reject forced tool use and assistant prefill, thinking is adaptive-only on Claude 4.7 and later, and structured outputs and strict tool use are stable; OpenAI offers allowed_tools and grammar-constrained custom tools [C21-C23, C26, V6].
- The June 2025 multi-agent debate (Cognition against multi-agent, Anthropic for it in research) is now standard interview material [C43, C44].
- Hosted harnesses arrived: Claude Managed Agents (beta) handles the loop, sandbox and state, Anthropic described its brain/hands/session-log architecture in April 2026, and the 2024 Building effective agents page now carries a banner saying the tooling landscape has changed [C14, C60, V1].
- MCP security and authorization matured: token passthrough is forbidden, state handles must not count as authentication, and OAuth clients must send resource indicators and validate the issuer [V2, V3].
- Interview formats changed: Canva's AI-assisted coding interview (June 2025), reported AI-enabled rounds at Meta (from October 2025), Shopify and LinkedIn (reports from February 2026), OpenAI saying some formats allow AI, Anthropic forbidding AI in live interviews unless stated [C6-C9].
- Generative-AI system design became its own prep category: IGotAnOffer's guide (January 2026, updated through April 2026), its AI-engineer guide (April 2026, updated October 2026), and Aced (formerly Exponent) listing agent prompts at Sierra, Scale AI and Glean; ByteByteGo's GenAI book still has no agent chapter [C1-C4, C11].
- Frameworks matured: LangGraph 1.2.x (1.2.22 on 14 Nov 2026) and the OpenAI Agents SDK 0.24.0 (15 Oct 2026) (Repositories table).
- SWE-bench Verified is near saturation (scores past 80%), so coding-agent answers should not lean on it alone [C39, C58].

## Open issues

- The web-search budget was exhausted for both the researcher and the verifier, so no searches ran; sources were read directly by URL. Candidate write-ups on Reddit, Blind and personal blogs from 2025-2026, interviewing.io's AI interview guides and any newer Hello Interview AI system design content were not discovered this way. (The Hello Interview blog index on 16 Nov 2026 shows no AI system design or agent post.)
- Company attributions of interview questions (Salesforce, Sierra, Scale AI, Glean, Anthropic, OpenAI) come from aggregator sites drawing on Glassdoor and candidate reports, and could not be confirmed with the companies.
- The Meta, Shopify and LinkedIn AI-enabled coding formats are known only from secondary write-ups; no official prep page from those companies was found. The LinkedIn post was seen only as a one-line summary on the blog index.
- DoorDash's 2024 Dasher-support LLM post (careersatdoordash.com), the closest food-delivery case, returned HTTP 403 again on 16 Nov 2026; its guardrail and judge numbers remain unverified and should not be used without a check.
- The OWASP Top 10 for Agentic Applications for 2026 (9 Dec 2025, date confirmed) page still does not show the ten risk names; the downloadable list was not read.
- Resolved by the verifier: the OpenAI practical guide's PDF carries embedded creation and modification dates of 7 April 2025, so the guide dates from April 2025; the web page's 15 January 2026 is a later date (C15).
- When Exponent became Aced is not stated on the page.
- Chip Huyen's chapter 6 text was not read (O'Reilly returned 403); claims rely on her January 2025 blog adaptation and the book's table of contents.
- Resolved by the verifier: OpenAI's 2024 note that parallel function calls are incompatible with strict schemas was re-checked; current docs keep the limit only for fine-tuned models (C25).
- BFCL V4's category list and scores were not visible in the leaderboard text.
- A2A's relationship-to-MCP appendix was not read. Resolved by the verifier: the foundation date is now confirmed by the A2A blog post itself (27 Aug 2026), and v1.0's date (12 Mar 2026) comes from the blog listing; the v1.0 post body was not read.
- Sierra's blog index shows a Personal Agent Protocol 1.0 release (13 Nov 2026) and other 2026 posts; only titles were seen, so their content is unverified.
- No source states how often interviewers actually ask about pass^k or MCP; their inclusion as likely questions is inferred from the 2026 guides and from how central they are in vendor documentation.
- Later reports about Klarna adjusting its AI-first support strategy were not verified.

## Verifier's additions

V1. Anthropic's hosted agent harness splits an agent into a session (an append-only event log kept outside the context window), a stateless harness (the loop that calls the model and routes tool calls) and sandboxes (where code runs), so any piece can crash and be replaced without losing the run.
  - Details: Published 8 Apr 2026 (Lance Martin, Gabe Cemaj, Michael Cohen). Sandboxes and tools are interchangeable "hands" behind one interface that takes a tool name and input and returns a string; a failed container comes back to the model as a tool-call error and a fresh one is provisioned. After a crash the harness is woken with the session ID, reads the event log and resumes from the last event. Because the full history stays in the log, the harness chooses which slices enter the context window rather than compacting irreversibly. Credentials never enter the sandbox: a git token is used only to set up the remote, and MCP calls go through a proxy that fetches credentials from a vault with a session-scoped token. Containers are created only when a session needs one. Company-reported: p50 time-to-first-token fell about 60% and p95 by more than 90%. Lesson stated in the post: re-test harness assumptions as models improve (context resets that helped Sonnet 4.5 became unnecessary with Opus 4.5).
  - Source: Anthropic Engineering post on how Claude Managed Agents was built, Anthropic, 8 April 2026, https://www.anthropic.com/engineering/managed-agents [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (read 16 Nov 2026; linked from the Building effective agents banner).

V2. The MCP 2026-07-28 security best practices name concrete agent-integration attacks with MUST-level fixes: servers must not accept tokens that were not issued for them (token passthrough is forbidden), OAuth proxy servers must collect per-client consent (confused deputy), and servers must not treat possession of a state handle as authentication.
  - Details: Confused deputy arises when a proxy uses a static client ID with a third-party authorization server, allows dynamic client registration, and the third party sets a consent cookie; the fix is a server-owned consent page per client_id with exact redirect-URI matching and single-use state values (for example a 10-minute expiry). State-handle hijacking: use unguessable random handles and bind them server-side to the user taken from the verified token (for example a key of user_id plus handle). SSRF: clients should block private, loopback and link-local ranges (including 169.254.169.254) when following OAuth discovery URLs, preferably through an egress proxy. Local servers: before one-click install, clients must show the exact command and get explicit approval, and should sandbox the process. Scopes: start minimal and step up through WWW-Authenticate challenges; avoid wildcard scopes.
  - Source: Security Best Practices, Model Context Protocol specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices [type: spec]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (read 16 Nov 2026).

V3. MCP authorization (2026-07-28) is an optional OAuth 2.1-based layer for HTTP transports: the MCP server acts as an OAuth resource server that must publish Protected Resource Metadata (RFC 9728), clients must send a resource indicator (RFC 8707) naming the server in both authorization and token requests, and servers must check that each token was issued for them; stdio servers should read credentials from the environment instead.
  - Details: Client IDs come from Client ID Metadata Documents (SHOULD), pre-registration, or Dynamic Client Registration (deprecated); clients must record the authorization server's issuer and validate the iss parameter (RFC 9207) before redeeming a code; tokens travel only in the Authorization header, never in a query string, on every HTTP request; invalid tokens get 401, insufficient scope gets 403 with error="insufficient_scope" and the required scopes, and clients step up by requesting the union of old and new scopes. The Tools page adds that tools/list must not vary per connection but may vary by the authorization presented on each request.
  - Source: Authorization, Model Context Protocol specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization ; Tools, https://modelcontextprotocol.io/specification/2026-07-28/server/tools [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (read 16 Nov 2026).

V4. MCP 2026-07-28 moves optional functionality into opt-in extensions negotiated through capabilities: Tasks (asynchronous long-running operations with polling, mid-flight input and durable handles), Skills over MCP (structured agent-workflow instructions served over MCP) and MCP Apps (interactive UI such as charts and forms rendered inline in a conversation).
  - Details: Clients declare extensions on each request and servers declare theirs in the server/discover result; the core now lists elicitation as the only client feature, and the base protocol is described as stateless, self-contained requests with per-request capability negotiation.
  - Source: Specification overview, Model Context Protocol 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28 [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (read 16 Nov 2026).

V5. On Anthropic's API, cached input does not count toward input-tokens-per-minute (ITPM) limits: only uncached input and cache writes do, so with a 2,000,000 ITPM limit and an 80% cache hit rate an application can process about 10,000,000 input tokens per minute.
  - Details: Limits are RPM, ITPM and OTPM per model class, enforced with a token bucket; max_tokens does not count toward OTPM. Start-tier example: Claude Opus 5.5 at 4,000 RPM, 2,000,000 ITPM and 400,000 OTPM. Ramp limits can return 429 (error_code ramp_limit_exceeded) after a sharp traffic increase even under the rate limit; cached reads do not count toward ramp limits either. A tier spend-cap 429 (error_code enforced_spend_limit_reached) has no retry-after, and a spend limit you set returns 400.
  - Source: Rate limits, Anthropic docs, read 16 Nov 2026, https://platform.claude.com/docs/en/api/rate-limits [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V6. In a Claude agent loop with thinking on, every thinking and redacted_thinking block of the assistant turn must be sent back exactly as received together with the tool results; blocks that do not match what the API returned can fail with a 400. Thinking settings also changed: Claude 4.7 and later reject thinking type "enabled" with a token budget (use adaptive thinking plus output_config.effort), and thinking cannot be turned off on Opus 5.5 or the Fable and Mythos 5.x models.
  - Details: Claude Sonnet 5.5 uses thinking type "between_tools" as its lowest setting (no up-front thinking); models that support only extended thinking (Claude 4.5 and earlier) reject adaptive; a separate prefix check binds thinking blocks to their conversation, and a beta header (thinking-binding-controls-2026-08-01) lets a client drop a mismatched block instead of failing. Keeping history append-only avoids these errors.
  - Source: Claude API errors, Anthropic docs, read 16 Nov 2026, https://platform.claude.com/docs/en/api/errors [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V7. Agent Skills package task knowledge as folders the agent loads progressively: each skill's name and description (YAML frontmatter of SKILL.md) are preloaded into the system prompt, the full SKILL.md is read only when the agent judges the skill relevant, and bundled files or scripts are opened or run only when needed.
  - Details: Published 16 Oct 2025 (Barry Zhang, Keith Lazuka, Mahesh Murag); published as an open standard on 18 Dec 2025. Scripts let the agent do deterministic work (the example extracts PDF form fields) without loading the script or the file into context. Security: install skills only from trusted sources and audit bundled code, dependencies and any instructions to contact external networks, since a malicious skill could exfiltrate data.
  - Source: Equipping agents for the real world with Agent Skills, Anthropic, 16 October 2025, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (read 16 Nov 2026).

V8. For agents that work across many context windows, Anthropic's documented harness uses an initializer session that sets up a startup script, a progress log, an initial git commit and a JSON feature list with every feature marked failing, then has each later session read the log and git history, pick one feature, test it end to end and only then mark it passing and commit.
  - Details: Published 26 Nov 2025. Failure modes it targets: trying to one-shot the whole app and running out of context mid-feature, and later sessions declaring victory early or marking features done without proper testing. The example feature list had more than 200 features. End-to-end checks used browser automation through a Puppeteer MCP server, because unit tests and curl alone missed failures. The memory-tool docs describe the same multi-session pattern.
  - Source: Effective harnesses for long-running agents, Anthropic (Justin Young), 26 November 2025, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents ; Memory tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (read 16 Nov 2026).

V9. A2A reached a stable v1.0 on 12 March 2026 and was accepted into the Agentic AI Foundation as a Growth Stage project in August 2026, joining MCP under the same Linux Foundation umbrella.
  - Details: Project-reported: backed by more than 150 organizations, with native support in Google Cloud, AWS Bedrock AgentCore Runtime and Microsoft Azure AI Foundry, use by ServiceNow, Salesforce, Atlassian and SAP, and framework support in LangGraph, CrewAI, Pydantic AI, AG2 and IBM BeeAI. An official A2A command-line client followed on 1 Oct 2026. The a2aproject/A2A repository describes a Linux Foundation project contributed by Google, licensed Apache-2.0, about 26.6k stars on 16 Nov 2026.
  - Source: A New Chapter for A2A: Joining the Agentic AI Foundation, A2A Project, 27 August 2026, https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ ; A2A blog listings, https://a2a-protocol.org/latest/blog/ and https://a2a-protocol.org/latest/blog/page/2/ ; https://github.com/a2aproject/A2A [type: company-blog]
  - Confidence: high (adoption figures are project-reported). Volatile: yes. Relevance: useful.
  - Verified: confirmed (the v1.0 date comes from the blog listing card; the v1.0 post body was not read).

## Dropped or unverified claims

No whole claim was dropped: every numbered claim was traced to its cited page, and 13 were corrected in place (C2, C4, C9, C14, C15, C25, C28, C33, C42, C43, C47, C48, C54). These parts were removed or remain unverified:

- C28, removed phrase: "which is a common source of hallucinated arguments". Reason: not in the source; the docs only describe Sonnet sometimes guessing a value.
- C54, removed: "changing tool_choice invalidates the system and message levels". Reason: wrong; the invalidation table shows only the message level is invalidated.
- C15, removed as the publication date: "15 January 2026". Reason: the PDF's embedded metadata shows 7 April 2025; the web-page date is later.
- C33, removed: "A2A is joining the Agentic AI Foundation (date only from a URL)". Reason: superseded; the 27 Aug 2026 post says A2A was accepted as a Growth Stage project.
- C25, removed as current behavior: "parallel function calls are not compatible with strict schemas". Reason: outdated; current docs keep the restriction only for fine-tuned models. It stays as a 2024 launch limit.
- C9, removed: "at E5-E7". Reason: the article says "up to E7 and M2"; E5-E7 describes only the author's candidate sources.
- C48, removed: the five-organization affiliation list. Reason: incomplete; the paper lists ten affiliations.
- C42, removed: "the 2.0 release date is not shown". Reason: superseded; the CHANGELOG dates 2.0.0 to 19 Oct 2026.
- C1, C3, C5 (unverifiable): the company attributions (Salesforce, Sierra, Scale AI, Glean, Anthropic, OpenAI). Reason: candidate-reported on aggregator sites; they cannot be confirmed with the companies. The claims stay only as statements of what the guides say, tagged [secondary].
- OWASP Top 10 for Agentic Applications 2026 (unverified): the risk list. Reason: the resource page shows only a download, so the list was not read. The 9 Dec 2025 date is confirmed.
- DoorDash Dasher support automation (unverified): its guardrail and judge figures. Reason: the page returned HTTP 403 again on 16 Nov 2026.
- Klarna (unverified): later rebalancing toward human agents. Reason: no primary source read, and no searches were possible.
- interviewing.io Meta AI-assisted coding guide (unverified): cited in Common misconceptions. Reason: not re-read by the verifier.
