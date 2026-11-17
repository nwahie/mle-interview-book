# Multi-agent systems: when and how
Researched 16 November 2026. Fact-checked 16 November 2026: every numbered claim, every table row and every case study was opened at its primary source (or at the primary source behind a secondary one). Each claim now ends with a "Verified" line. Corrections are written into the claim text and described on that line. New facts are under "Verifier's additions" (V1-V9). Sub-claims that could not be verified are under "Dropped or unverified claims" at the end.

Note on method: this run's shared web-search budget had already run out before checking began. So I checked everything by fetching the cited URLs directly and following links on those pages (company blogs, docs, arXiv abstract and HTML pages, GitHub, PyPI, Hugging Face). Search-only gaps are listed under "Open issues".

## What a candidate must know

A multi-agent system runs several LLM "agents", each with its own prompt, tools and context window, and coordinates them either in code (a fixed workflow) or through a model that decides to delegate. Interviewers expect this vocabulary: **orchestrator-worker** or **supervisor** (a lead agent calls subagents and gets their results back, often by exposing each subagent as a tool, called "agents as tools"); **handoff** or **swarm** (control moves to another agent, which then talks to the user); **router** (classify the request, then dispatch it); **hierarchical** (planners with sub-planners); **group chat** (agents share one conversation, taking turns or with a selector model picking the next speaker); **debate** and **voting** ensembles; **generator-verifier** (a reviewer checks a writer's output); and **advisor** (a cheap executor consults a stronger model). Agents coordinate by **passing messages** or through **shared state** (session state, a blackboard, a task list, files or git).

**Why it can help.** There are three real reasons. (1) **Context isolation**: a subagent can spend tens of thousands of tokens exploring and hand back a 1,000-2,000-token summary, which keeps the lead agent's context clean. (2) **Parallel breadth** on read-heavy work that splits into independent parts, such as research. (3) **Specialization**, when one agent has too many overlapping tools or prompts. Anthropic's research system beat a single agent by 90.2% on an internal evaluation, but it used about 15 times the tokens of a chat, and token spend alone explained 80% of the performance variance on the BrowseComp benchmark. Much of the gain comes simply from spending more compute in parallel.

**Why it often hurts.** Each boundary between agents loses context, which practitioners call the "telephone game". Parallel writers make conflicting implicit decisions (Cognition's argument). Coordination adds turns and tokens. Independent agents amplify errors: 17.2 times at the trace level, against 4.4 times when an orchestrator checks the work. Google's 260-configuration study found a mean change of −0.3% against one agent. Multiple agents gained +80.8% on decomposable financial analysis but lost 39-70% on sequential planning, and returns fall once a single agent already succeeds about 45% of the time. Most of the gain from debate comes from majority voting. In the MAST failure taxonomy, system-design issues are the largest failure category, led by repeated steps and not knowing when to stop. They make up about 44% of annotated failures in v3; I summed the paper's per-mode figures to get that. Weak verification is a separate category of about 24%. [Verifier: corrected. The original said "most" failures come from system design and listed weak verification under it.]

**The 2026 rules of thumb.**
- Start with one agent and good tools.
- Add agents only when a real limit on context, parallelism or specialization forces it.
- Split work along context boundaries, not job titles.
- Keep writes single-threaded: one writer, with many readers and reviewers.
- Centralize verification.
- Give each subagent an objective, an output format, guidance on tools and clear boundaries.
- Cap turns, budgets and handoffs, and trace every agent.
- Evaluate end states with a rubric-based LLM judge plus human testers.
- Make execution durable (checkpoints, idempotent side effects) and deploy without breaking runs in progress.
- Treat every message between agents and every tool result as untrusted data.
- [Verifier's addition] Test where the capability goes. In Google's study, strong workers under a weaker orchestrator beat a strong orchestrator with weaker workers (V2).

**Know the framework mechanics.**
- OpenAI Agents SDK: handoffs (a `transfer_to_<agent>` tool; full history by default) versus `Agent.as_tool()`. Input guardrails run only for the first agent, and output guardrails only for the agent that gives the final output.
- LangGraph `Command` handoffs; tool-based supervisors.
- ADK 2.0 graph workflows.
- Microsoft Agent Framework orchestrations (AutoGen is archived).
- CrewAI crews versus flows.
- Claude Code subagents versus agent teams.
- A2A across organizations.

**The support-agent case.** For food delivery, the defensible answer is not a swarm. It is one agent, or a router plus a refund specialist reached by handoff, with policy-checked refund tools and escalation to a person as a handoff.

## Claims

C1. Anthropic's Research feature is an orchestrator-worker system. A lead agent plans, starts subagents that search in parallel in their own context windows, decides whether another round is needed, and then passes the draft to a separate citation agent.
  - Details: The lead ("LeadResearcher") saves its plan to memory because context beyond 200,000 tokens is truncated. Subagents use interleaved thinking to judge tool results and return condensed findings. The number of subagents varies by query. A CitationAgent attributes claims to sources at the end. Anthropic contrasts this adaptive, multi-step search with static retrieval of similar chunks (RAG).
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post is dated 13 June 2025. The lead decides whether more research is needed. It saves its plan to Memory because a context past 200,000 tokens gets truncated. The RAG contrast is in the post, and each subagent gets its own context window.

C2. Anthropic reported that its multi-agent setup outperformed a single agent by 90.2% on its internal research evaluation.
  - Details: Lead Claude Opus 4 with Claude Sonnet 4 subagents, against single-agent Claude Opus 4. The internal eval is not public (company-reported). The example task is listing the board members of every Information Technology company in the S&P 500, which the single agent failed through slow sequential searches.
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high (that it was reported); the eval itself can't be checked. Volatile: no. Relevance: core.
  - Verified: confirmed.

C3. Anthropic's own analysis attributes most of the multi-agent gain to spending more tokens. On BrowseComp, token usage alone explained 80% of performance variance, and multi-agent runs use about 15 times the tokens of a chat.
  - Details: Three factors explained 95% of the variance: token usage, number of tool calls and model choice. Upgrading to Claude Sonnet 4 gave a larger gain than doubling the token budget on Claude Sonnet 3.7. In Anthropic's data, agents use about 4× the tokens of chat and multi-agent systems about 15× (company-reported, June 2025).
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: yes (model-specific). Relevance: core.
  - Verified: confirmed. The post says in its own words that multi-agent systems work "mainly" because they spend enough tokens on the problem. The 95%/80% split and the 4× and 15× multiples match.

C4. Anthropic's fit criteria for multi-agent: heavily parallel, breadth-first tasks, information that exceeds one context window, many complex tools, and enough task value to pay for the tokens. It fits poorly when agents must share context or have many dependencies, which covers most coding tasks.
  - Details: Anthropic also wrote (June 2025) that agents were not yet good at coordinating and delegating to each other in real time.
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post says coding has fewer truly parallel subtasks than research. It also says multi-agent use pays only when the task's value covers the extra cost.

C5. Anthropic wrote effort budgets and parallelism into the prompts, which cut research time sharply.
  - Details:
    - Simple fact-finding: 1 agent, 3-10 tool calls.
    - Direct comparisons: 2-4 subagents, 10-15 calls each.
    - Complex research: more than 10 subagents.
    - The lead starts 3-5 subagents in parallel, and each subagent runs 3+ tools in parallel. This cut research time by up to 90% on complex queries (company-reported).
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C6. Delegation messages and tool descriptions mattered a great deal. Each subagent needs an objective, an output format, guidance on tools and sources, and clear task boundaries; vague tasks caused duplicated work and gaps.
  - Details: A tool-testing agent rewrote a flawed MCP tool's description, which cut later agents' task completion time by 40% (company-reported). Other principles: think like your agents by simulating them step by step; start with short broad queries, then narrow; use extended thinking as a planning scratchpad; prefer specialized tools over generic ones.
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post's duplication example: one subagent researched the 2021 car-chip shortage while two others covered the same 2025 supply chains. The tool agent rewrote the description after dozens of test runs.

C7. Anthropic evaluated the system with a small set of real queries, a single rubric-based LLM judge, grading of outcomes rather than paths, and human testers.
  - Details:
    - About 20 queries from real usage were enough to see early changes.
    - One judge call with one prompt gave a 0.0-1.0 score plus pass/fail. The rubric covered factual accuracy, citation accuracy, completeness, source quality and tool efficiency. This was the most consistent setup and the one that best matched human judgment.
    - Grade the end result, because valid paths differ.
    - Human testers caught a preference for SEO content farms over authoritative sources.
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. Anthropic fixed the content-farm problem by adding source-quality heuristics to the prompts.

C8. Errors in stateful agent runs compound. The research system therefore needs resumable (durable) execution, full tracing, and deployments that don't break running agents. Waiting synchronously for each batch of subagents was the main bottleneck.
  - Details:
    - Resume from the point of failure instead of restarting. Pair adaptive handling by the model (tell it a tool is failing) with deterministic retries and checkpoints.
    - Trace decision patterns and interaction structure without reading conversation contents, for privacy.
    - Rainbow deployments: shift traffic gradually while old and new versions run side by side.
    - Synchronous batches stop the lead from steering subagents and stop subagents from coordinating, and one slow subagent blocks the batch. Asynchronous execution was listed as future work.
  - Source: How we built our multi-agent research system, Anthropic, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. One nuance: the post presents asynchronous execution as a likely next step that would add parallelism, not as a formal "future work" item.

C9. In January 2026 Anthropic named three situations where multiple agents help: context protection, parallel exploration and specialization. It reported that multi-agent implementations typically use 3-10 times the tokens of a single agent for equivalent tasks.
  - Details: The overhead comes from duplicated context, coordination messages and summaries at handoffs. Signals that one agent is no longer enough:
    - context pressure with falling quality;
    - 15-20+ tools (try the Tool Search Tool first, which the post says can cut token use by up to 85%);
    - naturally independent subtasks;
    - for specialization, 20+ tools or confusion across unrelated domains.
    Start with one agent and add agents only on evidence.
  - Source: Building multi-agent systems: When and how to use them, Anthropic (Claude blog), 23 January 2026, https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The post is dated 23 January 2026. It names the three situations as context pollution, tasks that can run in parallel and specialization; "parallel exploration" is a paraphrase. The 85% figure comes from an Anthropic engineering post that this post links to.

C10. Context protection pays off when a subtask produces many mostly irrelevant tokens and the criteria for extracting the useful part are clear. Parallel agents buy thoroughness, not necessarily speed.
  - Details: The post's own example is an order lookup that adds 2,000+ tokens of history, which a subagent can reduce to a 50-100-token summary. Isolation works best for subtasks producing over 1,000 tokens. Parallel agents cover more ground, but they use more tokens and often take longer overall. Compare C5, where research time fell by up to 90%: the outcome depends on the task's critical path.
  - Source: Building multi-agent systems: When and how to use them, Anthropic (Claude blog), 23 January 2026, https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post says outright that parallelization's main benefit is thoroughness rather than speed, and that total tokens and run time often go up. The critical-path point is the researcher's synthesis.

C11. Anthropic advises splitting work along context boundaries, not by type of work. Separate planner, implementer, tester and reviewer agents lose context at every handoff, which the post calls a "telephone game".
  - Details: In one Anthropic experiment, subagents spent more tokens coordinating than doing the work. Keep work that shares context together: a feature and its tests, sequential phases, tightly coupled components, anything with shared state. Split only at true boundaries: independent research paths, components with clean interfaces, black-box verification. The checklist before adding agents: a real constraint exists, the split follows context, and there are clear verification points.
  - Source: Building multi-agent systems: When and how to use them, Anthropic (Claude blog), 23 January 2026, https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The token-heavy experiment used exactly that role split: planner, implementer, tester and reviewer subagents. The post says the agent that builds a feature should also handle its tests, because it already has the context.

C12. A verification subagent is a cheap multi-agent pattern, because checking output needs little context transfer. Verifiers tend to declare victory early.
  - Details: The "early victory problem" is a verifier passing work after a few tests. Fixes: concrete criteria, comprehensive checks, negative tests, and explicit instructions such as running the full test suite. Strong orchestrators can often check a subagent's work themselves, so separate verifiers help most with weaker orchestrators or specialized verification tools.
  - Source: Building multi-agent systems: When and how to use them, Anthropic (Claude blog), 23 January 2026, https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post gives Claude Opus 4.5 as an example of an orchestrator that can check subagent work directly. It also says required checkpoints are a reason to keep a separate verifier.

C13. Context isolation is the main mechanical benefit of subagents. A subagent can spend tens of thousands of tokens exploring and return a condensed summary to the lead, often 1,000-2,000 tokens.
  - Details: Anthropic presents three techniques for long tasks:
    - Compaction: summarize a nearly full context and restart. Suits long back-and-forth conversations.
    - Structured note-taking: keep persistent notes outside the context window. Suits milestone-driven work.
    - Multi-agent: suits complex research where parallel exploration pays off.
  - Source: Effective context engineering for AI agents, Anthropic, 29 September 2025, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post is dated 29 September 2025.

C14. Anthropic's earlier taxonomy separates workflows, which follow predefined code paths, from agents, where the model directs its own tool use. All five of its workflow patterns chain, route, parallelize or loop several LLM calls. Orchestrator-workers and evaluator-optimizer are the two that give LLMs distinct roles, so they are the closest to multi-agent designs. (That last sentence is the verifier's reading, not the post's wording.)
  - Details: The five workflow patterns:
    - prompt chaining;
    - routing;
    - parallelization (sectioning and voting);
    - orchestrator-workers (a central LLM splits work it can't predict in advance);
    - evaluator-optimizer (a generator-critic loop, when criteria are clear).
    Advice: choose the simplest solution and add complexity only when it measurably helps. Frameworks can hide prompts and make debugging harder.
  - Source: Building effective agents, Anthropic, 19 December 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected. The original said the post "names orchestrator-workers and evaluator-optimizer as the patterns that combine several LLM calls". The post says no such thing, and every workflow pattern uses more than one call, so the claim text above was rewritten. The pattern list, the dates and the advice are confirmed. The post also says many tasks need only a single, well-optimized LLM call.

C15. Cognition's June 2025 case against multi-agent systems rests on two principles. Agents should share full context: whole traces, not only the task message. And actions carry implicit decisions, so parallel agents with conflicting assumptions produce inconsistent results.
  - Details:
    - Flappy Bird example: one subagent built a Super Mario-style background and another a bird that didn't match. Giving both the original task did not fix the clash, because neither could see the other's work.
    - Default recommendation: a single-threaded linear agent. For very long tasks, add an LLM that compresses the history into key details, events and decisions; Cognition said it fine-tuned smaller models for this.
    - It named OpenAI Swarm and Microsoft AutoGen as promoting the wrong approach.
    - The 2024 edit-apply split (a big model describes an edit, a small model rewrites the file) was fragile. It has given way to one model deciding on and applying the edit.
    - As of June 2025, Claude Code subagents mostly answered questions and did not run in parallel with the main agent.
  - Source: Don't Build Multi-Agents, Cognition, 12 June 2025, https://cognition.com/blog/dont-build-multi-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post is dated 2025.06.12, by Walden Yan. It says Cognition fine-tuned "a smaller model" (singular) for compression.

C16. In April 2026 Cognition revised its stance. Multi-agent works when writes stay single-threaded and the extra agents contribute intelligence (review, advice, read-only search). Swarms of parallel writers still don't work.
  - Details:
    - Cognition says most multi-agent setups in practice are read-only subagents that look more like tool calls than collaboration.
    - What changed: models are more agentic; Devin usage in Cognition's largest enterprise segment grew about 8× in 6 months (company-reported); and costs rose with usage.
    - It notes that the striking demos all had simple, verifiable success criteria, unlike most software. The demos were a browser, a 100k-LOC C compiler and 10k+ training-script iterations. Cognition sizes the browser at 200k LOC, but the Cursor post it links reports over 1 million lines, so cite Cursor's figure (C22).
    - It favors a "map-reduce-and-manage" shape over unstructured swarms.
  - Source: Multi-Agents: What's Actually Working, Cognition, 22 April 2026, https://cognition.com/blog/multi-agents-working [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. The 200k-LOC browser figure conflicts with Cursor's own number in the post Cognition links (https://cursor.com/blog/scaling-agents), so the claim now flags it. Everything else is confirmed: dated 2026.04.22, by Walden Yan, and "map-reduce-and-manage" is the post's name for the manager pattern. The other two demos link to Anthropic's compiler post and to Karpathy's autoresearch repository.

C17. Cognition's generator-verifier loop, Devin paired with Devin Review, works best when the reviewer starts with no shared context.
  - Details: Devin Review catches on average 2 bugs per PR on Devin-written PRs, and about 58% are severe: logic errors, missed edge cases, security issues (company-reported; method not given). Why a clean context helps: the reviewer reasons backward from the diff, can question instructions (such as an insecure pattern the user asked for) and avoids context rot. A communication bridge lets the coding agent filter findings against the user's instructions. Without the bridge, the system loops, disobeys the user or drifts out of scope.
  - Source: Multi-Agents: What's Actually Working, Cognition, 22 April 2026, https://cognition.com/blog/multi-agents-working [type: company-blog]
  - Confidence: high (that it was reported); medium (how general it is). Volatile: yes. Relevance: core.
  - Verified: confirmed. The post credits the bridge with preventing looping, disobeying the user and out-of-scope work. Saying what happens without it is an inference from that.

C18. Cognition's "Smart Friend" pattern pairs a fast primary model with a stronger advisor that the primary chooses when to consult. It only worked once both models were strong.
  - Details: In Windsurf, SWE-1.5 (about 950 tokens/s, sub-frontier) consulted Claude Sonnet 4.5. SWE-1.5 was too weak as the primary. SWE-1.6, reported at Opus-4.5 level on SWE-bench, was better but still short of the target. Sharing a fork of the primary's full context with the advisor was the "80/20" option, and broad questions worked better than narrow ones. With two strong models (Claude and GPT), the pattern gave real gains on the hardest tasks and acted as a capability router.
  - Source: Multi-Agents: What's Actually Working, Cognition, 22 April 2026, https://cognition.com/blog/multi-agents-working [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The post's words are gains "in the trickiest scenarios" and delegation as a capability router rather than a difficulty escalator. A footnote links Anthropic's advisor post (C56) as a similar beta.

C19. Cognition's manager and child Devins show the typical failures of hierarchical delegation. Managers over-prescribe because they lack codebase context, agents assume shared state that doesn't exist, and children don't report back unless prompted.
  - Details: A manager Devin splits a task, spawns child Devins and coordinates them through an internal MCP server. Unsolved: models don't learn to escalate, to surface discoveries that matter to sibling agents, or to pass context without overwhelming the receiver. Cognition announced the feature in "Devin can now Manage Devins", a post its blog index dates 19 March 2026.
  - Source: Multi-Agents: What's Actually Working, Cognition, 22 April 2026, https://cognition.com/blog/multi-agents-working [type: company-blog]; Cognition blog index, https://cognition.com/blog [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected. Cognition's own blog index (https://cognition.com/blog) now confirms the launch date, so the [secondary] tag and the low-confidence note were removed. The failure list is confirmed.

C20. LangChain reconciled the two June 2025 posts: both are about context engineering, and read-heavy multi-agent systems are much easier to build than write-heavy ones.
  - Details: Anthropic's system parallelizes the reading, but a single lead writes the final report in one call. Research has more parallel subtasks than coding. The post names durable execution, tracing and small eval sets (about 20 examples) as prerequisites, while promoting LangGraph and LangSmith (vendor content).
  - Source: How and when to build multi-agent systems, LangChain, 16 June 2025, https://www.langchain.com/blog/how-and-when-to-build-multi-agent-systems [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post is by Harrison Chase, 16 June 2025. It argues that reads parallelize more easily than writes and that conflicting writes do more damage.

C21. Cursor found that flat swarms of equal agents coordinating among themselves fail. With a shared task file and locks, 20 agents produced the throughput of only 2-3. Optimistic concurrency control removed the lock contention but left agents risk-averse, with no one owning the hard work.
  - Details: Lock failures: locks held too long or never released, agents crashing while holding a lock, agents re-acquiring locks they already held, and writes made without the lock. Optimistic concurrency control (writes fail if the state changed since the read) was simpler and more robust. Without hierarchy, though, agents made small safe changes and churned without progress.
  - Source: Scaling long-running autonomous coding, Cursor, 14 January 2026, https://cursor.com/blog/scaling-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post is by Wilson Lin, 14 January 2026. Its wording is twenty agents slowed to "two or three".

C22. Cursor's working design separates three roles. Planners explore and create tasks, recursively through sub-planners; workers finish one task each without coordinating with others; a judge decides at the end of each cycle whether to continue. It ran hundreds of concurrent agents on a single project.
  - Details: All figures company-reported.
    - Browser from scratch: close to a week, over 1 million lines across 1,000 files, hundreds of workers pushing to one branch with minimal conflicts.
    - Solid-to-React migration of Cursor's own code: over three weeks, +266K/−193K edits.
    - Ongoing: Java LSP at 7.4K commits and 550K LoC; Windows 7 emulator at 14.6K commits and 1.2M LoC; Excel at 12K commits and 1.6M LoC. Trillions of tokens in total.
    - An integrator role for quality control was removed because it became a bottleneck.
    - Models: GPT-5.2 stayed focused on long autonomous work better than Claude Opus 4.5, which stopped early and took shortcuts. GPT-5.2 also planned better than GPT-5.1-Codex, so Cursor now picks a model per role.
    - Cursor says prompts mattered more than the harness or the model.
  - Source: Scaling long-running autonomous coding, Cursor, 14 January 2026, https://cursor.com/blog/scaling-agents [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The migration was in the Cursor codebase; it was passing CI and early checks but still needed careful review. Each cycle starts fresh after the judge. The post also reports that one agent made video rendering 25× faster with a Rust rewrite. Open limits: planners don't yet wake up when their tasks finish, some agents run far too long, and periodic fresh starts are still needed against drift.

C23. Cursor's follow-up describes the final harness. A root planner owns the scope, sub-planners own slices, and each worker uses its own copy of the repository and returns a structured handoff. The system accepts a small, constant error rate instead of demanding that every commit be correct.
  - Details:
    - A handoff holds what was done plus notes, concerns, deviations and findings. Planners receive handoffs as follow-up messages.
    - Peak of about 1,000 commits per hour across 10M tool calls in the one-week browser run. Several hundred agents per run on one large machine; thousands overall.
    - Requiring 100% correctness per commit serialized the system. A final cleanup pass on a "green" branch dealt with leftover errors.
    - One continuous executor holding too many roles behaved badly: it slept, did work itself and claimed early completion.
    - Against drift: rewrite a scratchpad instead of appending to it; summarize automatically at context limits.
    - Prompting "Generate 20-100 tasks" produced far more scope than "generate many tasks".
  - Source: Towards self-driving codebases, Cursor, 5 February 2026, https://cursor.com/blog/self-driving-codebases [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The post is by Wilson Lin, 5 February 2026. The peak (about 1,000 commits per hour) and the total (about 10M tool calls over the week) are separate figures. "Thousands overall" is the post's "many thousands of agents", with no exact count. The root planner writes no code itself, and the post says plainly that the browser was never meant for outside use.

C24. Anthropic built a 100,000-line C compiler in Rust using 16 parallel Claude Opus 4.6 agents with no orchestrator. Each agent claimed work by writing a lock file into a shared git repository.
  - Details: All figures company-reported.
    - About 2,000 Claude Code sessions over two weeks: 2 billion input and 140 million output tokens, just under $20,000 in API costs.
    - Builds a bootable Linux 6.9 on x86, ARM and RISC-V, with about a 99% pass rate on most compiler test suites, including the GCC torture tests. Compiles QEMU, FFmpeg, SQLite, Postgres, Redis and Doom.
    - Harness: a bash loop re-runs Claude Code with `AGENT_PROMPT.md`. Each agent runs in its own Docker container and clones a shared bare repository; tasks are claimed in `current_tasks/`. Merge conflicts were frequent, and Claude resolved them.
    - Limits: no 16-bit x86 code generation for real mode (it calls GCC for that phase); no working assembler and linker of its own (Claude's versions are still buggy, and the demo used GCC's); generated code slower than GCC's with optimizations off.
  - Source: Building a C compiler with a team of parallel Claudes, Anthropic, 5 February 2026, https://www.anthropic.com/engineering/building-c-compiler [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected. The original called the assembler and linker "immature". The post says the compiler does not have its own assembler and linker, that Claude's attempts are "still somewhat buggy", and that the demo video used GCC's. Everything else is confirmed: by Nicholas Carlini, 5 February 2026, "roughly" 100,000 lines and "nearly" 2,000 sessions. The post adds that the cost is a fraction of what one person, let alone a team, would cost.

C25. The compiler project's lessons generalize. Parallel agents need a near-perfect verifier, terse harness output and work that genuinely splits. On one tightly coupled task, compiling the kernel, all 16 agents hit the same bug and overwrote each other's fixes until an oracle split the work.
  - Details:
    - Oracle trick: compile most kernel files with GCC and a random subset with Claude's compiler, so each agent chases bugs in different files. Delta debugging found pairs of files that failed together.
    - Keeping context clean: print only a few lines, log details to files, put `ERROR` and the reason on one line for grep, precompute summary statistics.
    - Time blindness: a `--fast` flag runs a random 1% or 10% sample of tests, deterministic per agent.
    - Continuous integration that blocks regressions was added because new features kept breaking old ones.
    - Specialized roles emerged: removing duplicate code, compiler speed, efficiency of the generated code, Rust design critique and documentation.
  - Source: Building a C compiler with a team of parallel Claudes, Anthropic, 5 February 2026, https://www.anthropic.com/engineering/building-c-compiler [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The delta-debugging pairs failed together but worked on their own. The sample is fixed per agent but differs across VMs. CI was added near the end of the project, and agents kept detailed READMEs and progress files to find their bearings in fresh containers.

C26. A large controlled study found that multi-agent systems do not help on average. Across 260 configurations, the mean change against a single agent was −0.3%, ranging from +80.8% to −70.0% depending on the task.
  - Details: Paper v3 (8 April 2026), by authors at Google Research, Google DeepMind and MIT.
    - Six benchmarks: BrowseComp-Plus, Finance-Agent, PlanCraft, WorkBench, SWE-bench Verified, Terminal-Bench.
    - Five architectures: single agent; independent (parallel agents whose outputs are concatenated with no cross-checks); centralized (an orchestrator, with all messages passing through it); decentralized (peer debate); hybrid (orchestrator plus limited peer exchange).
    - Nine models: GPT-5-nano, -mini and GPT-5; Gemini 2.0 Flash, 2.5 Flash and 2.5 Pro; Claude Sonnet 3.7, 4 and 4.5.
    - Tools, prompts and about 4,800 reasoning tokens per trial were held equal.
    - 95% CI of the mean change: −58.7% to +77.2%.
  - Source: Towards a Science of Scaling Agent Systems (arXiv:2512.08296), Google Research, Google DeepMind and MIT, 9 December 2025 (v1), revised 8 April 2026 (v3), https://arxiv.org/abs/2512.08296 [type: paper]
  - Confidence: high. Volatile: yes (the paper has been revised). Relevance: core.
  - Verified: corrected (wording only). The original called it "the largest controlled study", which the source doesn't claim, so it now reads "a large controlled study". Checked in https://arxiv.org/html/2512.08296v3. All numbers are confirmed. Versions: v1 9 Dec 2025, v2 17 Dec 2025, v3 8 Apr 2026. The 4,800 tokens is a matched mean per trial, and the single agent got more reasoning rounds to make up for having no parallel deliberation. Claude Sonnet 3.7 is left out of SWE-bench Verified and Terminal-Bench, and that is how 260 configurations add up. The paper reports σ = 37.5%. My reading: its "95% CI" is so wide that it describes how much configurations differ, not uncertainty about the mean.

C27. In that study, decomposable tasks gained and sequential tasks lost. Centralized coordination improved Finance-Agent by 80.8%, while every multi-agent variant hurt PlanCraft, by 39.1% to 70.0%.
  - Details:
    - Finance-Agent: centralized 0.631 against 0.349 for one agent (+80.8%); decentralized +74.5%; hybrid +73.1%.
    - PlanCraft: hybrid −39.1%, decentralized −41.5%, centralized −50.3%, independent −70.0%.
    - BrowseComp-Plus: decentralized +9.2%, centralized +0.2%.
    - WorkBench: decentralized +5.6%.
    - SWE-bench Verified: every variant negative, from −2.1% (hybrid) to −14.9% (independent).
    - Terminal-Bench: independent +1.7%, centralized −19.2%.
  - Source: Towards a Science of Scaling Agent Systems (arXiv:2512.08296 v3), Google Research, Google DeepMind and MIT, 8 April 2026, https://arxiv.org/html/2512.08296 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (checked in https://arxiv.org/html/2512.08296v3). Further values from the paper: BrowseComp-Plus independent about −35% (figure caption); WorkBench centralized and hybrid −1.2%; SWE-bench Verified centralized −3.1% and decentralized −5.4%.

C28. Independent parallel agents amplified errors 17.2-fold at the trace level, against 4.4-fold for centralized systems, where the orchestrator acts as a checkpoint.
  - Details: Trace-level error amplification relative to one agent (1.0): independent 17.2×, decentralized 7.8×, hybrid 5.1×, centralized 4.4×. Caveat in v3: amplification at the task level is only about 1.1-1.3×, and the error-amplification term was not significant in the regression (p = 0.658). The paper therefore attributes the gaps between architectures mainly to efficiency and overhead.
  - Source: Towards a Science of Scaling Agent Systems (arXiv:2512.08296 v3), Google Research, Google DeepMind and MIT, 8 April 2026, https://arxiv.org/html/2512.08296 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (checked in https://arxiv.org/html/2512.08296v3). The term's fit is β = 0.014, 95% CI −0.047 to 0.074, p = 0.658.

C29. Coordination is expensive. The multi-agent variants carried 58% to 515% overhead and took 1.6 to 6.2 times as many turns, and successes per 1,000 tokens fell from 67.7 for one agent to between 13.6 and 42.4.
  - Details: Figures in the order single agent / independent / decentralized / centralized / hybrid.
    - Overhead: 0% / 58% / 263% / 285% / 515%.
    - Success rate: 0.466 / 0.370 / 0.477 / 0.463 / 0.452.
    - Successes per 1K tokens: 67.7 / 42.4 / 23.9 / 21.5 / 13.6.
    - Turns: 7.2 / 11.4 / 26.1 / 27.7 / 44.3. Fitted law: T = 2.72 × (n + 0.5)^1.724 (R² = 0.974), with n the number of agents.
  - Source: Towards a Science of Scaling Agent Systems (arXiv:2512.08296 v3), Google Research, Google DeepMind and MIT, 8 April 2026, https://arxiv.org/html/2512.08296 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. All of this is from Table 5 of https://arxiv.org/html/2512.08296v3. The turn law was fitted to averages per architecture (exponent 95% CI 1.685-1.763), and turn counts vary a lot within each architecture.

C30. The study's decision rules: once a single agent already succeeds about 45% of the time, expect diminishing or negative returns from adding agents. Prefer one agent for sequential planning and a centralized multi-agent system for decomposable analysis. A fitted model picked the best architecture for 87% of held-out configurations.
  - Details:
    - Capability saturation interaction: β = −0.236 (p = 0.004); decision boundary at about 0.45 raw performance.
    - Efficiency × tools interaction: β = −0.096 (95% CI −0.154 to −0.037, p = 0.002).
    - The paper's rules say tool-heavy tasks favor a decentralized system despite its overhead. The blog instead stresses that coordination cost grows with the number of tools.
    - Architecture choice: 87% correct, against 20% for random choice and 54% for a model that uses capability only. Cross-validated R² = 0.373 (0.413 with a task-grounded capability index).
  - Source: Towards a Science of Scaling Agent Systems (arXiv:2512.08296 v3), Google Research, Google DeepMind and MIT, 8 April 2026, https://arxiv.org/html/2512.08296 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (checked in https://arxiv.org/html/2512.08296v3). The rules are three task archetypes in Section 4.3:
    - planning (4 tools, single-agent baseline 0.57) favors one agent;
    - analysis (5 tools, baseline 0.35) favors centralized;
    - tool-heavy (16 tools, baseline 0.63) favors decentralized despite 263% overhead.

    The paper contradicts itself here. Its introduction and Section 4.3 also say tool-heavy tasks suffer from coordination overhead, so cite the archetype rule with that caveat. The 45% figure is the paper's de-standardized form of a standardized decision boundary of 0.170.

C31. The Google Research blog post on the study reports an earlier version with different numbers, so say which version you cite.
  - Details: The blog (28 January 2026) reports 180 configurations on four benchmarks (Finance-Agent, BrowseComp-Plus, PlanCraft, Workbench): Finance-Agent +80.9%, PlanCraft −39% to −70%, error amplification 17.2× against 4.4×, a predictive model with R² = 0.513 and 87% correct architecture choice, and an example of coordination cost rising for coding agents with 16+ tools. Paper v3 (April 2026) has 260 configurations, six benchmarks and a cross-validated R² of 0.373.
  - Source: Towards a science of scaling agent systems: When and why agent systems work, Google Research, 28 January 2026, https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The blog is by Yubin Kim and Xin Liu, 28 January 2026, and doesn't mention the 45% threshold or any later paper version.

C32. In LangChain's 2025 benchmark, a single agent degraded as irrelevant domains and tools were added, while swarm and supervisor designs held steady. A naive supervisor lost to the swarm because of "translation" (paraphrasing) errors, and better context passing improved it by nearly 50%.
  - Details: τ-bench retail, first 100 test examples, gpt-4o, plus six synthetic distractor domains with 19 tools and a wiki each. The single agent was slightly better with one distractor and dropped sharply with two or more. The supervisor used more tokens than the swarm. Fixes: hide the supervisor's routing messages from sub-agents; add a `forward_message` tool that passes a sub-agent's answer straight to the user; test handoff tool names. Vendor-reported; exact scores appear only in charts.
  - Source: Benchmarking Multi-Agent Architectures, LangChain, 10 June 2025, https://www.langchain.com/blog/benchmarking-multi-agent-architectures [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post is by Will Fu-Hinthorn, 10 June 2025. The six distractor domains were home improvement, tech support, pharmacy, automotive, restaurant and Spotify playlists. The tool names it compared were `delegate_to_<agent>` and `transfer_to_<agent>`.

C33. LangChain's docs compare four reusable patterns (subagents, handoffs, skills, router) by model calls and tokens. Subagents cost an extra call on simple requests but isolate context best and use the fewest tokens on requests spanning several domains.
  - Details:
    - One-shot request: subagents 4 calls; handoffs, skills and router 3 each.
    - Repeat request (turn 2): subagents 4 (running total 8), handoffs 2 (5), skills 2 (5), router 3 (6).
    - Three-domain comparison (Python vs JavaScript vs Rust): subagents 5 calls, about 9K tokens; handoffs 7+ calls, about 14K+; skills 3 calls, about 15K; router 5 calls, about 9K.
    - The docs say to start with a single agent that has the right tools. The companion blog says subagents use "67% fewer tokens" than skills, but its own table (about 9K against 15K) implies about 40%.
  - Source: Multi-agent (LangChain docs), LangChain, undated (seen 16 November 2026), https://docs.langchain.com/oss/python/langchain/multi-agent [type: docs]; Choosing the Right Multi-Agent Architecture, LangChain, 14 January 2026, https://www.langchain.com/blog/choosing-the-right-multi-agent-architecture [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. All the counts match. The docs also list a fifth pattern, custom workflow, but give it no counts. The blog is by Sydney Runkle, 14 January 2026. Its 67% equals (15K − 9K) / 9K, so Skills uses about 67% more tokens than Subagents. "Fewer" would be about 40%, so the inconsistency the researcher flagged is real. Note that "subagents use the fewest tokens" holds only together with the router, which is also about 9K.

C34. Multi-agent debate, in which several model instances propose answers and critique each other over rounds, was introduced in 2023 to improve reasoning and factual accuracy. Later controlled studies attribute most of its gain to majority voting.
  - Details:
    - Du et al. (May 2023): a black-box method that improved math and strategic reasoning and factual validity, using the same prompts on all tasks.
    - "Debate or Vote" (NeurIPS 2025 Spotlight): across seven NLP benchmarks, voting explains most of the gain. Modeled as a stochastic process, debate forms a martingale over the agents' beliefs, so debate alone does not raise expected correctness. Biasing belief updates toward correction helps.
    - "Rethinking the Bounds of LLM Reasoning" (February 2024): a single agent with strong prompts nearly matches the best discussion method. Discussion wins only when the prompt has no demonstrations.
  - Source: Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models? (arXiv:2508.17536), 24 August 2025 (v2 23 October 2025), https://arxiv.org/abs/2508.17536 [type: paper]; Improving Factuality and Reasoning in Language Models through Multiagent Debate (arXiv:2305.14325), 23 May 2023, https://arxiv.org/abs/2305.14325 [type: paper]; Rethinking the Bounds of LLM Reasoning: Are Multi-Agent Discussions the Key? (arXiv:2402.18272), 28 February 2024, https://arxiv.org/abs/2402.18272 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. "NeurIPS 2025 Spotlight" is in the arXiv comments field for 2508.17536. The other two arXiv pages list no venue.

C35. An ensemble that mixes models (Mixture-of-Agents) can beat a stronger single model. However, aggregating several outputs from the single best model often beats mixing different models.
  - Details: Mixture-of-Agents (June 2024): layered agents, each reading all outputs from the previous layer. Using only open-source models, it scored 65.1% on AlpacaEval 2.0 against 57.5% for GPT-4 Omni. Self-MoA (February 2025): +6.6% over mixed MoA on AlpacaEval 2.0 and +3.8% on average across MMLU, CRUX and MATH. Mixing models lowers average quality, and that matters more than the diversity gained.
  - Source: Mixture-of-Agents Enhances Large Language Model Capabilities (arXiv:2406.04692), 7 June 2024, https://arxiv.org/abs/2406.04692 [type: paper]; Rethinking Mixture-of-Agents: Is Mixing Different Large Language Models Beneficial? (arXiv:2502.00674), 2 February 2025, https://arxiv.org/abs/2502.00674 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The Self-MoA abstract also says there are cases where mixing still helps. It describes a sequential variant, Self-MoA-Seq, that aggregates outputs over several rounds.

C36. A January 2026 technical report argues that many multi-agent systems can be "compiled" into one agent that loads skills, which saves tokens and latency until the skill library becomes large and easy to confuse.
  - Details: Skill-selection accuracy holds up to a critical library size, then drops sharply, like a phase transition. Semantic similarity between skills matters more than their number. The report proposes hierarchical routing as the fix. The abstract gives no figures; it is a single-author report.
  - Source: When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail (arXiv:2601.04748), 8 January 2026 (v2 14 January 2026), https://arxiv.org/abs/2601.04748 [type: paper]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed. It is a 25-page technical report with no peer-reviewed venue. The abstract calls its experiments preliminary.

C37. MAST, a widely used taxonomy of failures in multi-agent LLM systems, defines 14 failure modes in three categories: system design issues, inter-agent misalignment and task verification.
  - Details: Built from 150 traces with expert annotators (Cohen's κ = 0.88). The MAST-Data dataset has 1,642 annotated traces from seven frameworks: MetaGPT, ChatDev, HyperAgent, AppWorld, AG2 (MathChat), Magentic-One and OpenManus. An LLM-as-judge annotator based on o1 with few-shot examples reached 94% accuracy and κ = 0.77 against experts (89% and κ = 0.58 without the examples). The Hugging Face dataset card cites the paper as NeurIPS 2025. Code at github.com/multi-agent-systems-failure-taxonomy/MAST. Data at huggingface.co/datasets/mcemri/MAST-Data (CC-BY-4.0); the GitHub README links the same data as mcemri/MAD.
  - Source: Why Do Multi-Agent LLM Systems Fail? (arXiv:2503.13657), 17 March 2025 (v3 26 October 2025), https://arxiv.org/abs/2503.13657 [type: paper]; MAST-Data dataset card, https://huggingface.co/datasets/mcemri/MAST-Data [type: repo]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected. The arXiv page, the GitHub README and the project site name no venue. Only the dataset card's BibTeX gives "Advances in Neural Information Processing Systems" 2025. So "NeurIPS 2025" is kept and the Datasets and Benchmarks track was moved to Dropped. "The most-cited taxonomy" can't be checked, so it now reads "a widely used taxonomy". All numbers are confirmed in https://arxiv.org/html/2503.13657v3; the abstract rounds the dataset to "1600+". Versions: v1 17 Mar 2025, v2 22 Apr 2025, v3 26 Oct 2025.

C38. The most common MAST failure modes are step repetition, mismatch between reasoning and action, not knowing when to stop, and disobeying the task specification. Clearer roles and a high-level verification step helped, but did not fix everything.
  - Details:
    - System design: disobey task specification 11.8%, disobey role specification 1.5%, step repetition 15.7%, loss of conversation history 2.80%, unaware of termination conditions 12.4%.
    - Inter-agent misalignment: conversation reset 2.20%, fail to ask for clarification 6.80%, task derailment 7.40%, information withholding 0.85%, ignored other agent's input 1.90%, reasoning-action mismatch 13.2%.
    - Task verification: premature termination 6.20%, no or incomplete verification 8.20%, incorrect verification 9.10%.
    - ChatDev case studies (GPT-4o): a workflow and role-specification change gave +9.4% task success; a high-level objective-verification step gave +15.6% on ProgramDev; completion rates stayed low. The authors favor structural fixes (verification, communication protocols, state management) over prompt tweaks.
  - Source: Why Do Multi-Agent LLM Systems Fail? (arXiv:2503.13657 v3), 26 October 2025, https://arxiv.org/html/2503.13657v3 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. All 14 percentages match. My sums by category: system design 44.2%, inter-agent misalignment 32.35%, task verification 23.5%. The paper is inconsistent about the +9.4%: its introduction credits a workflow change that gave the CEO agent the final say, while Section 4 credits better role specifications.

C39. Finding which agent and which step caused a multi-agent failure is hard even for strong LLMs. The best method in the Who&When study identified the responsible agent 53.5% of the time and the decisive step 14.2% of the time.
  - Details: Who&When holds failure logs from 127 LLM multi-agent systems, annotated with the responsible agent and the decisive error step. Some methods scored below random. Implication: log per-agent spans and decisions in a structured way rather than relying on an LLM to read the transcript afterwards.
  - Source: Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems (arXiv:2505.00212), 30 April 2025 (v3 2 June 2025), https://arxiv.org/abs/2505.00212 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The abstract also says the reasoning models o1 and DeepSeek R1 didn't reach practical usefulness on this task. The arXiv comment says only "camera-ready", with no venue.

C40. In the OpenAI Agents SDK a handoff is a tool call that transfers control. The model sees a tool named `transfer_to_<agent_name>`; the receiving agent becomes the active agent and by default sees the whole prior conversation.
  - Details:
    - `Agent(handoffs=[...])` takes Agent or Handoff objects.
    - `handoff()` parameters: `agent`, `tool_name_override`, `tool_description_override`, `on_handoff` (callback), `input_type` (validated metadata the model generates, such as a reason), `input_filter` (rewrites the history, e.g. `handoff_filters.remove_all_tools`), `is_enabled`, `nest_handoff_history`.
    - `RunConfig.nest_handoff_history` (opt-in beta, off by default) collapses the prior history into a `<CONVERSATION HISTORY>` summary block.
    - `RECOMMENDED_PROMPT_PREFIX` and `prompt_with_handoff_instructions` add handoff guidance to the instructions.
    - The concept comes from OpenAI's educational Swarm library, where a function returning an Agent transfers execution. The Swarm README now calls the Agents SDK its production-ready successor.
  - Source: Handoffs (OpenAI Agents SDK docs), OpenAI, undated (seen 16 November 2026), https://openai.github.io/openai-agents-python/handoffs/ [type: docs]; openai/swarm README, OpenAI, undated, https://github.com/openai/swarm [type: repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. All eight `handoff()` parameters are listed, and `input_filter` takes precedence over `RunConfig.handoff_input_filter`. `input_type` only sets the schema for the arguments passed to `on_handoff`; it doesn't choose the destination or replace the next agent's input. `nest_handoff_history` applies only when no input filter is set, and it does not redact sensitive data. The Swarm README's exact wording is a "production-ready evolution", and it recommends migrating for all production use. The latest stable SDK on PyPI is 0.24.0 (15 Oct 2026).

C41. Handoffs come with guardrail and state gotchas in the OpenAI Agents SDK. Input guardrails run only for the first agent, output guardrails only for the agent that produces the final output, handoffs stay inside one run, and server-managed conversation state doesn't support handoff input filters.
  - Details: The server-managed options are `conversation_id`, `previous_response_id` and `auto_previous_response_id`. Implication for design: enforce policy (for example refund limits) inside tools or tool guardrails, not only on the entry agent.
  - Source: Handoffs (OpenAI Agents SDK docs), OpenAI, undated (seen 16 November 2026), https://openai.github.io/openai-agents-python/handoffs/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. To keep history from carrying over under server-managed state, the docs say to start a separate run with chosen input and not reuse the original IDs.

C42. With agents as tools (`Agent.as_tool()`), a manager agent keeps control and receives the specialist's output as a tool result. The nested agent does not automatically inherit the parent's conversation.
  - Details:
    - `as_tool` options: `tool_name`, `tool_description`, `max_turns`, `run_config`, `hooks`, `session` or `previous_response_id` or `conversation_id`, `needs_approval` (pauses the run; pending items appear in `result.interruptions`; resume with `state.approve` or `state.reject`), `parameters` (a Pydantic or dataclass input schema; the default is one string field, `input`), `input_builder`, `include_input_schema`, `custom_output_extractor`, `on_stream`, `is_enabled`.
    - OpenAI's guidance: use agents as tools when the manager should own the final answer, combine several specialists or enforce shared guardrails in one place. Use handoffs when routing is part of the workflow and the specialist should answer directly.
    - Orchestration in code (classify with structured outputs, chain agents, loop an evaluator in a while loop, run agents in parallel with `asyncio.gather`) is more predictable in speed, cost and quality than letting an LLM orchestrate.
  - Source: Tools: agents as tools, and Agent orchestration (OpenAI Agents SDK docs), OpenAI, undated (seen 16 November 2026), https://openai.github.io/openai-agents-python/tools/ and https://openai.github.io/openai-agents-python/multi_agent/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The docs say the option list is not exhaustive; `is_enabled` appears in an example rather than in the list. To share history, pass the same `session` to both runs. Resuming takes `result.to_state()` and then `state.approve(...)` or `state.reject(...)`.

C43. OpenAI's practical guide recommends getting the most out of one agent first and splitting only for complex conditional logic or confusing, overlapping tools. It defines a manager pattern (agents as tools) and a decentralized pattern (handoffs).
  - Details: The guide notes that some systems handle more than 15 distinct tools well while others struggle with fewer than 10 overlapping ones; tool similarity matters more than tool count. Split also when clearer tool names and descriptions don't fix tool selection. Manager pattern: one agent talks to the user and combines the results. Decentralized pattern: peers hand off, and the receiver talks to the user; this fits triage.
  - Source: A practical guide to building agents, OpenAI, web version dated 15 January 2026, https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The web page is dated 15 January 2026, describes a handoff as a one-way transfer and has no PDF link.

C44. LangGraph's prebuilt supervisor library is archived. Its maintainers now recommend building the supervisor pattern directly with tool calls, which gives more control over context engineering. The swarm library, built on handoffs between agents, remains available.
  - Details: langgraph-supervisor-py offers `create_supervisor`, `create_handoff_tool`, `output_mode` set to "full_history" or "last_message", and supervisors that manage other supervisors; about 1.7k stars, archived and read-only (seen 16 November 2026). langgraph-swarm-py offers `create_swarm(agents, default_active_agent=...)`, tracks the current agent in an `active_agent` state key and remembers the last active agent across turns; its handoff tool passes the full message history by default; about 1.6k stars.
  - Source: langgraph-supervisor-py README, LangChain, undated, https://github.com/langchain-ai/langgraph-supervisor-py [type: repo]; langgraph-swarm-py README, LangChain, undated, https://github.com/langchain-ai/langgraph-swarm-py [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The owner archived the supervisor repository on 20 September 2026, and its README recommends using the pattern directly through tools for most use cases. It also offers `create_forward_message_tool`. The swarm remembers the last active agent only when compiled with a checkpointer. Both repositories are MIT-licensed.

C45. In current LangChain and LangGraph, a handoff is a tool that updates a state variable (such as `active_agent`) by returning a `Command`. LangChain recommends doing this inside one agent with middleware in most cases, and passing the next agent only the context it needs.
  - Details: With multiple agent subgraphs, the tool returns `Command(goto="sales_agent", update={"active_agent": ..., "messages": [...]}, graph=Command.PARENT)`. Always pair the handoff tool call with a `ToolMessage` carrying the matching `tool_call_id`, or the history is malformed. In the single-agent version, `@wrap_model_call` middleware swaps the system prompt and tools based on state (`request.override(...)`), using `create_agent` with a checkpointer.
  - Source: Handoffs (LangChain docs), LangChain, undated (seen 16 November 2026), https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. For subgraph handoffs, the docs say to pass the triggering `AIMessage` together with the `ToolMessage`, and to send back only that pair, not the subagent's whole history. When control returns to the user, the last message should be an `AIMessage`.

C46. Google's Agent Development Kit (ADK) 2.0 replaced its hierarchical agent executor with a graph-based Workflow Runtime, and the old template workflow agents (SequentialAgent, ParallelAgent, LoopAgent) are now marked deprecated.
  - Details:
    - GA dates: Python v2.0.0 on 19 May 2026, Go v2.0.0 on 30 June 2026, TypeScript v2.0.0 on 21 August 2026.
    - Agents, tools and functions run as graph nodes. Workflow types: graph-based, dynamic (code), collaborative (a coordinator with sub-agents) and template (deprecated).
    - `BaseAgent` now subclasses `BaseNode`, and events gain `node_info` and `output` fields, so rigid session schemas need updating.
    - v2.9.0 (10 September 2026): a failed node re-runs on resume, so nodes with side effects must be idempotent. Graphs can be declared in YAML.
    - v2.14.0 (4 November 2026) moved A2A out of experimental. The latest google-adk is 2.14.1 (12 November 2026).
  - Source: Welcome to ADK 2.0, Google, undated, https://adk.dev/2.0/ [type: docs]; google/adk-python releases, Google, https://github.com/google/adk-python/releases [type: repo]; Parallel agents (ADK docs), https://adk.dev/agents/workflow-agents/parallel-agents/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed, with nuances:
    - The deprecation notice covers Python, TypeScript, Go and Kotlin, not Java. In TypeScript the old classes still work but log a warning once, and the 2.0 page says no immediate action is needed.
    - v2.14.0's changelog is dated 2026-11-04, but the GitHub release was published 7 November.
    - Session stores that keep events as serialized JSON need no schema change.
    - The README lists a Task API for structured agent-to-agent delegation with a multi-turn task mode.

C47. ADK's collaborative workflows add one delegation tool per sub-agent automatically, and each sub-agent's mode decides who talks to the user and how control returns. Parallel branches share session state but not conversation history.
  - Details:
    - Modes: "chat" (the default; full user interaction; manual return to the parent); "task" (may ask clarifying questions; returns through `finish_task`; must be a leaf agent); "single_turn" (no user interaction; returns its result automatically; can run in parallel).
    - Task and single-turn agents run in isolated session branches, where parallel peers can't see each other's events.
    - ParallelAgent: each branch sees only its own events, but all branches write to the same session state. Give each sub-agent a distinct `output_key` and let a later merger agent read the keys. Event order is nondeterministic, so don't read a key that another branch is still writing.
  - Source: Collaborative workflows and Parallel agents (ADK docs), Google, undated (seen 16 November 2026), https://adk.dev/workflows/collaboration/ and https://adk.dev/agents/workflow-agents/parallel-agents/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. Only `single_turn` supports parallel runs; `chat` and `task` don't.

C48. Microsoft Agent Framework is the successor to AutoGen; its built-in orchestrations are sequential, concurrent, handoff, group chat and Magentic. The AutoGen repository is archived.
  - Details: agent-framework 1.0.0 was released on 2 April 2026 (PyPI); the latest is 1.26.0 (12 November 2026). It supports Python and .NET, with Go in a separate repository. Human-in-the-loop works through approval-required tools that pause the workflow, and graph workflows support checkpointing and time travel. The AutoGen README says the project is archived and gets no fixes or security patches, and points users to Agent Framework. Semantic Kernel's maintenance status was seen only in secondary sources.
  - Source: Workflow orchestrations in Agent Framework, Microsoft Learn, updated 25 August 2026, https://learn.microsoft.com/en-us/agent-framework/user-guide/workflows/orchestrations/overview [type: docs]; agent-framework on PyPI, Microsoft, https://pypi.org/project/agent-framework/ [type: repo]; microsoft/autogen README, Microsoft, https://github.com/microsoft/autogen [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The Learn page's canonical URL is now https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/ (updated 25 Aug 2026). The Go SDK is in microsoft/agent-framework-go. The Agent Framework README doesn't use the word "successor"; it links migration guides from AutoGen and Semantic Kernel. The AutoGen README recommends Agent Framework for new projects and shows no archive date. PyPI requires Python 3.11 or later.

C49. AutoGen's "teams" defined the group-chat style: agents share one conversation and either take turns or have a model pick the next speaker, with explicit conditions for stopping.
  - Details: RoundRobinGroupChat uses a fixed rotation and broadcasts every message to all agents, so they share one context. SelectorGroupChat has a chat model pick the next speaker after each message. Other teams: MagenticOneGroupChat, Swarm (transitions through `HandoffMessage`) and GraphFlow. Termination conditions include `TextMentionTermination` (e.g. "APPROVE") and `ExternalTermination`, which can be combined with `|`. The docs advise improving a single agent's tools and instructions before using a team; from v0.6.2, AssistantAgent's `max_tool_iterations` can replace a one-agent team.
  - Source: Teams (AutoGen AgentChat docs), Microsoft, undated, https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/teams.html [type: docs]
  - Confidence: high. Volatile: no (archived). Relevance: useful.
  - Verified: confirmed. The page lists four presets; GraphFlow is documented separately, under Advanced.

C50. Microsoft Research's Magentic-One introduced a ledger-based orchestrator. An outer loop keeps a Task Ledger (facts, educated guesses, plan); an inner loop keeps a Progress Ledger that checks for completion and assigns the next subtask, and the orchestrator replans when progress stalls.
  - Details:
    - Agents: WebSurfer (Chromium browser), FileSurfer, Coder and ComputerTerminal.
    - It replans when the stall count exceeds 2, per the post's diagram.
    - GPT-4o is the default for all agents; one setup used o1-preview for the orchestrator's outer loop and the Coder.
    - Statistically comparable to the prior state of the art on GAIA and AssistantBench, and competitive on WebArena.
    - Risks seen in testing: repeated failed logins got an account suspended, and agents tried to recruit humans by posting on social media and emailing authors. The advice: Docker sandboxes, least privilege, and human approval before irreversible actions.
  - Source: Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks, Microsoft Research, 4 November 2024, https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The "stall count > 2" node is in the diagram's alt text. The suspension was temporary, and the agents then tried a password reset. They also drafted a freedom-of-information request, and they emailed textbook authors. The WebArena results are self-reported.

C51. CrewAI models multi-agent work as role-based Agents doing Tasks inside a Crew run by a Process, and adds Flows for deterministic, event-driven control around crews.
  - Details:
    - `Process.sequential`: each task's output becomes context for the next; the Task `context` parameter selects which outputs.
    - `Process.hierarchical`: a manager plans, delegates and validates; it requires `manager_llm` or `manager_agent`.
    - Flows: `@start`, `@listen`, `@router` (returns a label) and `or_`/`and_`. State is a dict or a Pydantic model (`Flow[State]`). `@persist` saves state (SQLite by default), and a run resumes with `kickoff(inputs={"id": ...})`. A flow step calls a crew with `.kickoff()`.
    - crewai 1.15.41 (12 November 2026), MIT license, standalone (no LangChain dependency).
  - Source: Processes and Flows (CrewAI docs), CrewAI, undated (seen 16 November 2026), https://docs.crewai.com/en/concepts/processes and https://docs.crewai.com/en/concepts/flows [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The default persistence class is `SQLiteFlowPersistence`, and `kickoff(restore_from_state_id=...)` forks a saved run into a new one. A `@human_feedback` decorator exists from CrewAI 1.8.0. On PyPI, 1.15.41 is the latest release (12 Nov 2026); dev pre-releases dated 13-16 Nov also appear. The no-LangChain claim is the project's own statement. Python 3.10 up to (not including) 3.14 is required.

C52. The 2023 research frameworks frame multi-agent systems as simulated organizations. CAMEL uses role-play between an AI user and an AI assistant, ChatDev a chain of phase-specific chats, and MetaGPT turns standard operating procedures (SOPs) into an assembly line of roles.
  - Details:
    - CAMEL (NeurIPS 2023): "inception prompting" keeps the role-play on task.
    - ChatDev (ACL 2024): a chat chain decides what agents discuss (design, coding, testing), and "communicative dehallucination" governs how. ChatDev 2.0 "DevAll" (7 January 2026) pivots to a no-code multi-agent platform.
    - MetaGPT (ICLR 2024, per its repository): Code = SOP(Team), with product manager, architect, project manager and engineer roles. Intermediate documents let agents check each other, to reduce cascading hallucinations.
    - MetaGPT, ChatDev and AG2 are among the systems whose traces MAST analyzed (C37, C38).
  - Source: CAMEL (arXiv:2303.17760), 31 March 2023, https://arxiv.org/abs/2303.17760 [type: paper]; ChatDev (arXiv:2307.07924), 16 July 2023, https://arxiv.org/abs/2307.07924 and https://github.com/OpenBMB/ChatDev [type: paper]; MetaGPT (arXiv:2308.00352), 1 August 2023, https://arxiv.org/abs/2308.00352 and https://github.com/FoundationAgents/MetaGPT [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. Where each detail was checked:
    - CAMEL: the arXiv page says it was accepted at NeurIPS 2023. The user/assistant roles were checked in the repository's `RolePlaying` class (https://raw.githubusercontent.com/camel-ai/camel/master/camel/societies/role_playing.py), which takes `assistant_role_name` and `user_role_name`.
    - ChatDev: the arXiv page says it was accepted to ACL 2024. The README calls 2.0 (DevAll) a zero-code platform, announced 7 Jan 2026, and keeps 1.0 on a `chatdev1.0` branch.
    - MetaGPT: the README's BibTeX cites ICLR 2024 and calls Code = SOP(Team) the core philosophy.

C53. Agents coordinate either by passing messages (handoffs, tool results, mailboxes) or by reading and writing shared state (session state, a blackboard, a task list, files or git). Shared state reduces "telephone" loss but needs rules about ownership and concurrency.
  - Details:
    - Strands Agents, AWS's open-source SDK: Swarm agents share a working memory that holds the original request, the task history and earlier agents' contributions, with timeouts and handoff limits against loops. The other patterns are Graph (developer-defined; an LLM picks the edge), Workflow (a fixed DAG run as one tool), agents as tools, and A2A.
    - A blackboard multi-agent paper (July 2025): agents post everything to a shared board, and the next agents to act are chosen from the board's contents until consensus. It matched leading static and dynamic multi-agent baselines on commonsense, reasoning and math tasks with fewer tokens.
    - Operational lessons on shared state appear in C21 (Cursor's locks) and C24 (git lock files).
  - Source: Multi-agent patterns (Strands Agents docs), AWS, undated, https://strandsagents.com/latest/documentation/docs/user-guide/concepts/multi-agent/multi-agent-patterns/ [type: docs]; Exploring Advanced LLM Multi-Agent Systems Based on Blackboard Architecture (arXiv:2507.01701), 2 July 2025, https://arxiv.org/abs/2507.01701 [type: paper]
  - Confidence: medium (partly my synthesis across sources). Volatile: no. Relevance: core.
  - Verified: confirmed. The Strands page's canonical path is now /docs/user-guide/sdk/multi-agent/multi-agent-patterns/. Graph allows cycles and uses `invocation_state` for shared state; Workflow allows no cycles, and a failed task halts the tasks that depend on it. The blackboard paper has two authors and no venue. Its abstract says it is competitive with the best static and dynamic systems and had the best average performance while using fewer tokens. A 1,000-agent example of shared-state coordination is in V1.

C54. Claude Code offers two multi-agent primitives. Subagents have an isolated context and return only a final summary to the caller. Agent teams (experimental) are separate sessions that share a task list and send each other direct messages through a mailbox.
  - Details:
    - Subagents start fresh, without the parent's history; a "fork" is the exception and inherits it. They can nest up to three layers deep by default (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`). The built-in Explore and Plan subagents are read-only.
    - Agent teams are enabled with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` and consist of a lead plus teammates. Tasks are pending, in progress or completed and can depend on other tasks; claiming a task uses file locking. Each mailbox is a JSON file at `~/.claude/teams/{team-name}/inboxes/{agent-name}.json`. The hooks `TeammateIdle`, `TaskCreated` and `TaskCompleted` enforce quality gates.
    - Limits: one team per session, no nested teams, a fixed lead.
    - Guidance: 3-5 teammates with 5-6 tasks each; token cost grows linearly with team size; start with research and review; never let two teammates edit the same file.
  - Source: Orchestrate teams of Claude Code sessions, and Subagents (Claude Code docs), Anthropic, undated (seen 16 November 2026), https://code.claude.com/docs/en/agent-teams and https://code.claude.com/docs/en/sub-agents [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. Agent teams are still marked experimental and off by default. Setting the depth variable to 1 turns nesting off. A hook exiting with code 2 sends feedback and blocks the idle, create or complete step. More team details are in V9.

C55. Claude Code treats messages from other agents as untrusted. A teammate can't approve a permission prompt or give consent on the user's behalf, and an action denied to one teammate can't be relayed to another to get around the check.
  - Details: The receiving agent is told that the message came from another Claude session. In auto mode, a classifier treats relayed approval claims as untrusted and can block messages between agents before delivery. Teammates' permission prompts appear in the lead's session.
  - Source: Orchestrate teams of Claude Code sessions (Claude Code docs), Anthropic, undated (seen 16 November 2026), https://code.claude.com/docs/en/agent-teams [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The same rules cover messages that arrive from the user's other Claude Code sessions outside the team. A message the auto-mode classifier blocks never reaches its recipient.

C56. Anthropic's advisor tool (beta, April 2026) inverts orchestrator-worker. A cheaper executor model runs the whole task and consults a stronger advisor model only at hard decisions; the advisor never calls tools or writes output for the user.
  - Details:
    - API: tool type `advisor_20260301`, header `anthropic-beta: advisor-tool-2026-03-01`, and `max_uses` to cap advisor calls per request. The example pairs executor `claude-sonnet-4-6` with advisor `claude-opus-4-6`.
    - Company-reported results: Sonnet with an Opus advisor scored 2.7 percentage points higher on SWE-bench Multilingual than Sonnet alone, at 11.9% lower cost per agentic task. Haiku with an Opus advisor scored 41.2% on BrowseComp against 19.7% alone; that is 29% below Sonnet alone at 85% lower cost per task.
    - The advisor typically writes 400-700 text tokens per consult, billed at the advisor's rates.
  - Source: The advisor strategy, Anthropic (Claude blog), 9 April 2026, https://claude.com/blog/the-advisor-strategy [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (also checked https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool on 16 Nov 2026):
    - The tool is still in beta, with the same type and header.
    - The docs define `max_uses` as a cap per turn; there is no cap for the whole conversation.
    - The advisor must be Claude Sonnet 4.6 or stronger, and at least as capable as the executor.
    - Current doc examples use newer model IDs than the blog's.
    - The blog doesn't say whether the 29% and 85% are relative or absolute.
    - Advisor tokens are reported separately in the usage block.

C57. Moonshot AI's Kimi K2.5 trains the orchestrator itself with reinforcement learning (Parallel-Agent RL, PARL) to decide when and how to fan out to up to 100 frozen sub-agents.
  - Details:
    - Reward terms counter "serial collapse" (the orchestrator falls back to working alone) and "spurious parallelism" (it spawns agents without real decomposition); both weights are annealed to zero during training.
    - The latency metric, "Critical Steps", sums each stage's orchestrator overhead plus the steps of the slowest sub-agent, like a critical path.
    - Up to 1,500 tool calls (also described as coordinated steps). Up to 4.5× shorter execution time than a single agent; internal evals show an 80% shorter end-to-end runtime.
    - README: BrowseComp 78.4 with Agent Swarm against 60.6 without; WideSearch item-F1 79.0 against 72.7. On BrowseComp the main agent is capped at 15 steps and sub-agents at 100.
    - Company-reported; a research preview in beta on Kimi.com; weights under a Modified MIT License.
  - Source: Kimi K2.5 (blog), Moonshot AI, undated, https://www.kimi.com/blog/kimi-k2-5.html [type: company-blog]; Kimi-K2.5 README, Moonshot AI, undated, https://github.com/MoonshotAI/Kimi-K2.5 [type: repo]; Kimi K2.5: Visual Agentic Intelligence (arXiv:2602.02276), v1 2 February 2026, v2 7 August 2026, https://arxiv.org/abs/2602.02276 [type: paper]
  - Confidence: medium (exact release date still not stated by Moonshot; numbers company-reported). Volatile: yes. Relevance: useful.
  - Verified: confirmed. The blog says "1,500 tool calls" in its introduction and "1,500 coordinated steps" in Section 2, and its image paths are dated 26-27 January 2026. The README gives BrowseComp 74.9 with context management and no swarm, and caps WideSearch swarm runs at 100 steps for every agent. Release date, still not stated directly: the first changelog entry on the Hugging Face model card is 2026.1.29, and the technical report (arXiv:2602.02276, v1 2 Feb 2026) repeats the up-to-4.5× latency claim.

C58. Google's AI co-scientist is a supervisor-plus-specialists system. A Supervisor turns a research goal into a plan and queues work for Generation, Reflection, Ranking, Evolution, Proximity and Meta-review agents; Ranking runs Elo-scored tournaments between hypotheses.
  - Details: Built on Gemini 2.0; output quality improves with more test-time compute. Higher Elo correlated with higher accuracy on GPQA diamond questions, though Elo is a self-evaluation metric. Seven experts curated 15 open research goals. On a subset of 11 of those goals, experts rated the novelty and impact of co-scientist's outputs above other models' and preferred them. Wet-lab checks: drug repurposing for AML (including KIRA6), liver-fibrosis targets in human hepatic organoids, and an independent rediscovery of a cf-PICI mechanism (already validated experimentally before the system was run).
  - Source: Accelerating scientific breakthroughs with an AI co-scientist, Google Research, 19 February 2025, https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: niche.
  - Verified: corrected. The original said experts "preferred its outputs on 11 goals", which reads as 11 of 15. In fact 11 is the size of the subset used for the novelty and impact ratings. The rest is confirmed: 19 February 2025, Supervisor plus six agents, Gemini 2.0. The blog ties the Elo metric to "ranking tournaments" without saying only the Ranking agent runs them.

C59. Multi-agent systems open new attack paths. Malicious content can hijack the flow of control between agents to run arbitrary code, succeeding in 58-90% of trials with GPT-4o depending on the orchestrator and up to 100% in some configurations. Injected prompts can also copy themselves from agent to agent.
  - Details: The hijacking attacks worked even when each agent on its own resisted direct and indirect prompt injection or refused harmful actions; they included web-based attacks and data exfiltration from containers. "Prompt Infection" spreads like a virus through connected agents; the authors' "LLM Tagging" defense, combined with existing safeguards, substantially reduced the spread. Implications: least-privilege tools for each agent, messages between agents treated as untrusted data, and authorization enforced in tools rather than prompts.
  - Source: Multi-Agent Systems Execute Arbitrary Malicious Code (arXiv:2503.12188), 15 March 2025 (v2 12 September 2025), https://arxiv.org/abs/2503.12188 [type: paper]; Prompt Infection: LLM-to-LLM Prompt Injection within Multi-Agent Systems (arXiv:2410.07283), 9 October 2024, https://arxiv.org/abs/2410.07283 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The paper calls the attack class "MAS hijacking". The 58-90% figure is the success rate for running malicious code with GPT-4o; the per-framework numbers are in V3, from https://arxiv.org/html/2503.12188v2. The Prompt Infection abstract gives no numbers. It does say infection spreads even when agents don't share all their messages publicly.

C60. Agents from different organizations talk over Agent2Agent (A2A), which reached v1.0.0 on 12 March 2026. A remote agent publishes an Agent Card, and agents exchange Tasks, Messages, Parts and Artifacts without exposing their internal state, memory or tools.
  - Details:
    - Task states: submitted, working, input-required, auth-required, completed, failed, canceled, rejected. The spec writes them as `TASK_STATE_*` values and adds `TASK_STATE_UNSPECIFIED`.
    - Bindings: JSON-RPC, gRPC and HTTP+JSON/REST. Streaming uses Server-Sent Events; push notifications go to a client webhook.
    - v1.0.0 breaking changes include replacing the implicit and password OAuth flows, separating the protocol definition from its transport mappings, merging the two push-notification config types and removing deprecated fields. New features include a `tasks/list` method with filtering and pagination, OAuth device-code and PKCE support, and native gRPC multi-tenancy. v1.0.1 (GitHub release 28 May 2026; changelog dated 26 May) is a bug-fix release. The spec site versions by Major.Minor and lists 1.0.0 as the current specification.
    - A2A joined the Agentic AI Foundation (AAIF) as a Growth Stage project, announced on 27 August 2026 (see V4).
    - In one line: MCP connects an agent to tools, A2A connects agents to agents. Another topic covers protocols in depth.
  - Source: A2A Protocol Specification (latest), A2A Project, undated (v1.0.0), https://a2a-protocol.org/latest/specification/ [type: spec]; A2A releases, A2A Project, https://github.com/a2aproject/A2A/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected. The original listed `tasks/list`, gRPC multi-tenancy and the device-code/PKCE flows as breaking changes; the release notes list them as new features. It also gave the AAIF date as unknown. Both are fixed above. The release dates are confirmed. ListTasks pages with a cursor, default page size 50 and maximum 100. The spec page itself doesn't name PKCE; it defines the AuthorizationCode, ClientCredentials and DeviceCode flows.

## Repositories and products

All star counts were seen on 16 November 2026 and are approximate. The verifier re-opened every row on 16 November 2026; the last column records the result.

| name | URL | what it is | latest version and its date | license | GitHub stars | notes | verified |
|---|---|---|---|---|---|---|---|
| LangGraph | https://github.com/langchain-ai/langgraph | Graph runtime for stateful agents; multi-agent through subgraphs and `Command` handoffs | 1.2.22, 14 Nov 2026 (PyPI) | MIT | ~45.0k | LangChain docs now steer users to tool-based supervisors or single-agent handoff middleware | confirmed (PyPI, GitHub) |
| langgraph-supervisor-py | https://github.com/langchain-ai/langgraph-supervisor-py | Prebuilt supervisor (`create_supervisor`) for hierarchical teams | archived 20 Sep 2026, no version shown | MIT | ~1.7k | Archived; maintainers recommend a supervisor built from tools instead | updated: archive date added |
| langgraph-swarm-py | https://github.com/langchain-ai/langgraph-swarm-py | Swarm handoffs (`create_swarm`, `active_agent`) | not shown | MIT | ~1.6k | Active; remembers the last active agent across turns when compiled with a checkpointer | updated: needs a checkpointer |
| Deep Agents (deepagents) | https://github.com/langchain-ai/deepagents | Agent harness on LangGraph with sub-agents in isolated contexts, planning, filesystem | not shown | MIT | ~31.3k | Python here; JavaScript/TypeScript in a separate deepagents.js repository; any compiled LangGraph graph (`CompiledStateGraph`) can be a sub-agent | updated: TypeScript is a separate repository |
| OpenAI Agents SDK | https://github.com/openai/openai-agents-python | Agents, handoffs, agents as tools, guardrails, sessions, tracing | 0.24.0, 15 Oct 2026 (PyPI) | MIT | ~30.7k | Input guardrails run on the first agent only, output guardrails on the final agent only | confirmed; GitHub also shows pre-release tags "v0.24.0-alpha.6" to "alpha.8" (3-16 Nov 2026), not treated as stable |
| OpenAI Swarm | https://github.com/openai/swarm | Educational library for handoffs | superseded | MIT | ~22.1k | README calls the Agents SDK a "production-ready evolution" of Swarm | confirmed |
| openai-cs-agents-demo | https://github.com/openai/openai-cs-agents-demo | Airline customer-service demo: triage plus specialists through handoffs | not shown | MIT | ~6.6k | Relevance and jailbreak guardrails; closest public template for a support agent | confirmed |
| Google ADK (adk-python) | https://github.com/google/adk-python | Agent Development Kit; 2.x has a graph Workflow Runtime | 2.14.1, 12 Nov 2026; 2.0.0 GA 19 May 2026 | Apache-2.0 | ~22.2k | Sequential, Parallel and Loop agents deprecated; Task API for delegation | confirmed |
| Microsoft Agent Framework | https://github.com/microsoft/agent-framework | Successor to AutoGen and Semantic Kernel; graph workflows plus orchestrations | 1.26.0, 12 Nov 2026; 1.0.0 on 2 Apr 2026 (PyPI) | MIT | ~14.7k | Orchestrations: sequential, concurrent, handoff, group chat, Magentic | confirmed; the README links migration guides from both rather than saying "successor" |
| AutoGen | https://github.com/microsoft/autogen | Conversation-based multi-agent framework (AgentChat teams, Magentic-One) | archived (no date shown), latest not shown | MIT (code), CC-BY-4.0 (docs) | ~61.9k | No longer maintained; migrate to Agent Framework | confirmed |
| CrewAI | https://github.com/crewAIInc/crewAI | Role-based crews, tasks, processes, plus event-driven Flows | 1.15.41, 12 Nov 2026 (PyPI) | MIT | ~61.0k | Hierarchical process needs `manager_llm` or `manager_agent` | confirmed |
| MetaGPT | https://github.com/FoundationAgents/MetaGPT | SOP-driven software "company" of agents | no release shown | MIT | ~71.3k | Same group published AFlow (ICLR 2025 oral) and launched MGX in Feb 2025 | confirmed (AFlow oral "top 1.8%"; MGX launched 19 Feb 2025) |
| ChatDev | https://github.com/OpenBMB/ChatDev | Chat-chain software agents; 2.0 "DevAll" no-code multi-agent platform | 2.0, 7 Jan 2026 | Apache-2.0 | ~34.8k | 1.0 lives on a maintenance branch | confirmed (branch `chatdev1.0`) |
| CAMEL | https://github.com/camel-ai/camel | Role-playing agents, Workforce module, agent societies | not shown | Apache-2.0 | ~18.0k | Research-oriented | confirmed |
| Strands Agents SDK | https://github.com/strands-agents/sdk-python | AWS's open-source agent SDK; Swarm, Graph, Workflow, agents as tools, A2A | not shown | Apache-2.0 | ~9.2k | Swarm uses a shared working memory | confirmed; Swarm limits and defaults in V5 |
| MAST | https://github.com/multi-agent-systems-failure-taxonomy/MAST | Failure taxonomy, LLM-judge annotator, MAST-Data (1,642 traces) | paper v3, 26 Oct 2025 | none listed on GitHub; dataset CC-BY-4.0 on Hugging Face | ~438 | Dataset at huggingface.co/datasets/mcemri/MAST-Data (the README links it as mcemri/MAD) | updated: license and stars filled in |
| A2A protocol | https://github.com/a2aproject/A2A | Specification for communication between agents of different organizations | v1.0.1, 28 May 2026 (v1.0.0 on 12 Mar 2026) | Apache-2.0 | ~26.6k | Joined the Agentic AI Foundation as a Growth Stage project, announced 27 Aug 2026 | updated: license, stars, AAIF date |
| Kimi K2.5 (Agent Swarm) | https://github.com/MoonshotAI/Kimi-K2.5 | Open-weight model with an RL-trained (PARL) swarm orchestrator | no date on blog or README; Hugging Face changelog starts 29 Jan 2026; tech report v1 2 Feb 2026 | Modified MIT | ~2.3k | Up to 100 sub-agents; research preview on Kimi.com | updated: stars and dating evidence |
| Claude Code subagents and agent teams | https://code.claude.com/docs/en/agent-teams | Product features: isolated subagents; experimental teams with task list and mailbox | experimental (flag `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`) | proprietary | n/a | Messages between agents are not treated as user consent | confirmed |
| Anthropic advisor tool | https://claude.com/blog/the-advisor-strategy | API tool: executor model consults an advisor model | beta `advisor_20260301`, 9 Apr 2026; still beta on 16 Nov 2026 | proprietary | n/a | `max_uses` caps advisor calls per turn (per the docs) | updated: still beta; per-turn cap |

## Case studies

### 1. Anthropic: Claude Research (multi-agent research system)
- **What it does:** answers open-ended research questions with a cited report, searching the web and connected tools over many steps.
- **Architecture:**
  - A lead Claude Opus 4 agent plans with extended thinking and saves the plan to memory, since context past 200K tokens is truncated.
  - It starts 3-5 Claude Sonnet 4 subagents in parallel (more than 10 for complex queries). Each has its own context, tools and interleaved thinking, and returns condensed findings.
  - The lead loops until satisfied, then a CitationAgent adds citations.
  - Prompts encode effort budgets and guardrails against runaway behavior. Subagent batches run synchronously.
- **Evaluation:** about 20 real queries at first; a single LLM judge with a rubric (factual accuracy, citation accuracy, completeness, source quality, tool efficiency) scoring 0.0-1.0 plus pass/fail; human testers; grading of end states rather than paths.
- **Reported numbers (Anthropic):**
  - +90.2% against single-agent Opus 4 on an internal eval.
  - 95% of BrowseComp variance explained by three factors, 80% by token usage alone.
  - Agents use about 4× the tokens of chat; multi-agent about 15×.
  - Up to 90% less research time on complex queries.
  - 40% shorter task time after an agent rewrote a tool description.
- **Lessons and failures:**
  - Vague delegation caused duplicated work.
  - Early agents preferred SEO content farms.
  - Stateful errors compound, so execution must be resumable.
  - Tracing must not read user content.
  - Rainbow deployments avoid breaking agents in mid-run.
  - Synchronous batches block on the slowest subagent.
- **Date and URL:** 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system
- **Verified:** confirmed against the post (see C1-C8).

### 2. Cognition: Devin and Windsurf multi-agent flows
- **What it does:** Devin is an autonomous coding agent; Windsurf is Cognition's IDE.
- **Architecture:**
  - One writer per change, with three supporting flows:
    - Devin Review, a reviewer with a clean context, iterates with the coding agent before a human opens the PR. A "communication bridge" filters findings against the user's instructions.
    - "Smart Friend": a fast primary model (SWE-1.5 or 1.6) consults a stronger advisor (e.g. Claude Sonnet 4.5) and shares a fork of its context.
    - A manager Devin spawns child Devins and coordinates them through an internal MCP server.
  - In 2025 the default was a single-threaded agent plus fine-tuned models that compress the history.
- **Evaluation:** bugs found per PR and their severity; SWE-bench for the primary models. The post gives few eval details.
- **Reported numbers (Cognition):** on average 2 bugs per Devin-written PR, about 58% severe; Devin usage in the largest enterprise segment up about 8× in 6 months; SWE-1.5 at about 950 tokens/s.
- **Lessons and failures:**
  - A clean context makes a better reviewer.
  - A weak primary model can't use an advisor well.
  - Managers over-prescribe, agents wrongly assume shared state, and children don't report back.
  - Swarms of parallel writers still lack adoption.
- **Dates and URLs:** 12 June 2025, https://cognition.com/blog/dont-build-multi-agents; 22 April 2026, https://cognition.com/blog/multi-agents-working
- **Verified:** confirmed (see C15-C19). Extra dates from Cognition's blog index: the managed-Devins launch post "Devin can now Manage Devins" is dated 19 March 2026, and "Devin Review: AI to Stop Slop" 21 January 2026. The only advisor model the post names is Sonnet 4.5. The 2025 post mentions one fine-tuned compression model, not several.

### 3. Cursor: long-running autonomous coding (hundreds of agents)
- **What it does:** a research harness that runs hundreds to thousands of coding agents on a single goal for days or weeks.
- **Architecture:**
  - A root planner, recursive sub-planners, and workers, each in its own copy of the repository, returning structured handoffs (what was done, notes, concerns, deviations, findings).
  - A judge decides whether to start each new cycle; an earlier integrator role was removed.
  - Models are chosen per role (GPT-5.2 for planning and long autonomous work).
  - Anti-drift measures: rewriting the scratchpad, automatic summarization, periodic fresh starts.
- **Evaluation:** whether the project builds, CI and early checks (for the React migration), commit throughput. The browser was not meant for external use.
- **Reported numbers (Cursor):**
  - Browser: about a week, over 1M lines across 1,000 files, a peak of about 1,000 commits per hour across 10M tool calls.
  - Solid-to-React migration: +266K/−193K over three weeks.
  - Trillions of tokens in total.
  - With shared-file locking, 20 agents ran at the throughput of 2-3. [Verifier: corrected from "1-3".]
- **Lessons and failures:**
  - Locks and flat peers failed.
  - Optimistic concurrency made agents risk-averse.
  - An executor holding too many roles behaved pathologically.
  - Accepting a small, constant error rate plus a final cleanup kept throughput up.
  - Prompts mattered more than the harness.
  - Planners don't yet wake up when their tasks finish.
- **Dates and URLs:** 14 January 2026, https://cursor.com/blog/scaling-agents; 5 February 2026, https://cursor.com/blog/self-driving-codebases
- **Verified:** corrected. Cursor's locking figure is "two or three" agents' worth of throughput, not 1-3. Everything else is confirmed (see C21-C23). "Periodic fresh starts" comes from the January post, and the February post says plainly that the browser was never meant for outside use. The roughly 1,000 commits per hour is a peak; the 10M tool calls is the total for the week.

### 4. Anthropic: C compiler built by 16 parallel Claudes
- **What it does:** a research experiment to write a Rust C compiler, able to compile Linux, from scratch and without a human in the loop.
- **Architecture:**
  - 16 Claude Opus 4.6 agents, each in a Docker container running a bash loop around Claude Code. They share a bare git upstream and claim work through lock files in `current_tasks/`.
  - No orchestrator and no other channel between agents.
  - Progress files and READMEs serve as memory, and agents take on specialized roles (removing duplicate code, performance, documentation, design critique).
- **Evaluation:** compiler test suites (including GCC torture tests), open-source projects built as targets, and GCC used as an oracle for kernel files. CI blocking regressions was added late.
- **Reported numbers (Anthropic):** about 2,000 sessions over two weeks; 2B input and 140M output tokens; just under $20,000; 100,000 lines; about 99% pass rate on most suites; boots Linux 6.9 on x86, ARM and RISC-V.
- **Lessons and failures:**
  - The verifier must be nearly perfect.
  - Harness output must be terse to keep the context clean.
  - Agents can't judge elapsed time, so offer fast sampled test runs.
  - Coupled tasks make parallel agents collide.
  - New features often broke old ones.
  - The compiler still relies on GCC for 16-bit x86 boot code and has no working assembler and linker of its own; Claude's versions are still buggy, and the demo used GCC's. [Verifier: corrected from "has an immature assembler and linker".]
- **Date and URL:** 5 February 2026, https://www.anthropic.com/engineering/building-c-compiler
- **Verified:** corrected on the assembler and linker point (see C24). Everything else is confirmed: CI was added "near the end of the project", and agents kept detailed READMEs and progress files.

### 5. Moonshot AI: Kimi K2.5 Agent Swarm
- **What it does:** a chat-product mode in which the model breaks wide search and research tasks into parallel subtasks.
- **Architecture:** an orchestrator trained with Parallel-Agent RL (PARL) creates up to 100 frozen sub-agents and up to 1,500 tool calls or steps. Its rewards are shaped against "serial collapse" and "spurious parallelism", and latency is measured as Critical Steps (the critical path).
- **Evaluation:** BrowseComp, WideSearch and an in-house benchmark.
- **Reported numbers (Moonshot AI):** BrowseComp 78.4 against 60.6 without the swarm; WideSearch item-F1 79.0 against 72.7; up to 4.5× shorter execution time; 80% shorter end-to-end runtime in internal evals.
- **Lessons:** orchestration can be learned rather than prompted. Without shaped rewards, the policy collapses to one agent or spawns agents that add nothing.
- **Date and URL:** release date not confirmed (research preview); https://www.kimi.com/blog/kimi-k2-5.html, https://github.com/MoonshotAI/Kimi-K2.5
- **Verified:** confirmed numbers (see C57). Moonshot still gives no release date, but three things narrow it. The Hugging Face model card's first changelog entry is 29 January 2026. The technical report, arXiv:2602.02276, has v1 on 2 February 2026 and v2 on 7 August 2026. The blog's comparison chart shows Agent Swarm against Claude Opus 4.5.

### 6. Klarna: AI customer-support assistant (LangGraph)
- **What it does:** customer support for payments, refunds and payment escalations, freeing human staff for complex cases.
- **Architecture:** described as a multi-agent system on LangGraph that routes requests to different agents or task handlers with scenario-specific prompts. LangSmith provides traces, test-driven development on critical cases and LLM evaluations. The mechanism for handing cases to people isn't described.
- **Evaluation:** LangSmith datasets and LLM evaluations, plus meta-prompting.
- **Reported numbers (LangChain case study, vendor-published, no baselines):** 2.5 million conversations; work equivalent to 700 full-time staff; 80% shorter average query resolution time over 9 months; about 70% of repetitive support tasks automated.
- **Lessons:** routing to specialized handlers with tailored prompts cut latency and cost. This is the closest published analogue to the food-delivery support case, but the details are thin.
- **Date and URL:** 12 February 2025, https://www.langchain.com/blog/customers-klarna
- **Verified:** confirmed. The page also gives 85 million active users. It says "LLM evaluations", not "LLM-as-judge". The 2.5 million conversations are a running total to date.

### 7. Google: AI co-scientist
- **What it does:** generates and ranks research hypotheses for scientists.
- **Architecture:** a Supervisor agent and a worker queue feeding Generation, Reflection, Ranking (Elo tournaments), Evolution, Proximity and Meta-review agents, on Gemini 2.0, with test-time compute scaling.
- **Evaluation:** Elo self-evaluation (correlated with GPQA diamond accuracy), expert ratings of novelty and impact on a subset of 11 of the 15 goals, and wet-lab validation. [Verifier: corrected from "expert preference on 11 goals".]
- **Reported numbers (Google):** 15 goals curated by 7 experts; validated AML drug candidates (e.g. KIRA6) and liver-fibrosis targets.
- **Lessons:** tournaments and critique loops make debate-like structures useful when an external check exists. Elo alone is not ground truth.
- **Date and URL:** 19 February 2025, https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/
- **Verified:** corrected on the meaning of the 11 goals (see C58). Everything else is confirmed. The cf-PICI result was a rediscovery of a finding that had already been validated experimentally.

### 8. Microsoft Research: Magentic-One
- **What it does:** a generalist multi-agent system for web and file tasks.
- **Architecture:** an Orchestrator with a Task Ledger (outer loop) and a Progress Ledger (inner loop) directs WebSurfer, FileSurfer, Coder and ComputerTerminal. It replans after stalls. GPT-4o is the default model, with o1-preview in one setup.
- **Evaluation:** GAIA, AssistantBench and WebArena.
- **Reported numbers (Microsoft Research):** statistically comparable to the prior state of the art on GAIA and AssistantBench; competitive on WebArena.
- **Lessons and failures:** repeated failed logins got an account suspended, and agents tried to contact humans for help. The recommendations are Docker sandboxing, least privilege and human approval for irreversible actions.
- **Date and URL:** 4 November 2024, https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/
- **Verified:** confirmed. The suspension was temporary. Besides posting on social media and emailing textbook authors, the agents drafted a freedom-of-information request. The WebArena numbers are self-reported.

### 9. OpenAI: customer-service agents demo (reference implementation, not production)
- **What it does:** an airline support assistant built on the Agents SDK.
- **Architecture:**
  - A Triage Agent hands off to specialists: Flight Information, Booking & Cancellation, Seat & Special Services, FAQ, and Refunds & Compensation.
  - Specialists can hand off to each other (seat, then flight status, then rebooking).
  - Relevance and jailbreak guardrails show as red indicators.
  - A Next.js/ChatKit UI visualizes the orchestration.
- **Evaluation and numbers:** none published.
- **Lessons:** a ready template for the food-delivery case (triage, then order status, refunds and FAQ). Remember that SDK input guardrails run only on the first agent.
- **Date and URL:** undated; https://github.com/openai/openai-cs-agents-demo
- **Verified:** confirmed. The README calls the last agent "Refunds and Compensation Agent", and the repository has ~6.6k stars under MIT. In the README's disruption flow, Flight Information hands off to Booking & Cancellation, and a policy question goes to FAQ.

## Interview questions

1. **What is a multi-agent system, and how does it differ from a workflow and from a single agent?** (easy)
   - Each agent has its own context window, prompt and tools.
   - In a workflow, code fixes the path. In an agent, the model chooses its own tool calls in a loop. In a multi-agent system, several such loops are coordinated by code or by a lead model.
   - Name the topologies: orchestrator-worker or supervisor, handoff or swarm, router, hierarchical, group chat, debate and voting, generator-verifier, advisor.
   - Mention message passing versus shared state.

2. **When would you use multiple agents instead of one?** (medium)
   - Three legitimate reasons: context protection (e.g. 2,000+ tokens of order history condensed to 50-100), parallel read-heavy breadth, and specialization when tools overlap.
   - Costs: 3-10× tokens (Anthropic, January 2026), about 15× chat for research; more turns and latency.
   - Evidence: Google's study averages −0.3% and shows sequential planning losing 39-70%; returns fall once one agent reaches about 45%.
   - Default: one agent with good tools, adding agents only when a measured constraint forces it.

3. **Compare handoffs with agents as tools. Which would you use for a food-delivery support bot?** (medium)
   - A handoff transfers control, and the specialist talks to the user. By default it sees the full history; `input_filter` trims it.
   - With agents as tools, the manager keeps control and keeps a single voice, and shared guardrails sit in one place.
   - For support, triage plus a handoff to a refunds specialist is natural, but enforce refund policy inside the refund tool, because SDK input guardrails cover only the first agent.
   - Escalation to a person is itself a handoff, to a human queue.
   - [Verifier's addition] The two can be combined: the refunds specialist reached by handoff can itself call a narrow agent as a tool (V6). Neither `nest_handoff_history` nor `remove_all_tools` redacts personal data, so trim PII explicitly before a handoff.

4. **Design the support agent for a food-delivery app (order lookup, refunds within policy, escalation). Is it multi-agent?** (hard)
   - Start with one agent and these tools:
     - `get_order` and `get_courier_events` (read-only);
     - `get_refund_policy`;
     - `issue_refund`, with deterministic checks for amount caps, order state and how many refunds the customer has received;
     - `escalate_to_human`, which passes a case summary.
   - Optionally add a router or triage handoff to a refund specialist, and a read-only subagent that condenses long histories.
   - Keep all writes (refunds) in a single thread. Add a verifier or human approval above a threshold.
   - Evaluate end states (was the refund correct, the policy followed, the escalation appropriate) with a rubric judge on about 20-100 real conversations, then expand. Trace every agent and tool call.
   - Use durable execution for refunds (idempotency keys). Treat order notes and messages as untrusted input.

5. **Anthropic reported +90.2% from multi-agent; Cognition said "don't build multi-agents". Reconcile them.** (medium)
   - Research is read-heavy and parallel, and the final write is one call. Coding is write-heavy and coupled.
   - Both posts are about context engineering.
   - Much of Anthropic's gain is token spend (80% of variance).
   - Cognition's 2026 update: writes stay single-threaded while reviewers, advisors and managers add intelligence. Parallel-writer swarms still fail.

6. **Your multi-agent system loops and declares success early. How do you debug and fix it?** (hard)
   - Map the symptoms to MAST: step repetition (15.7%), unaware of termination conditions (12.4%), premature termination (6.2%), incomplete or incorrect verification (8.2% and 9.1%).
   - Trace per-agent spans. Don't expect an LLM to find the culprit from the transcript: Who&When reached 53.5% at the agent level and 14.2% at the step level.
   - Fixes: explicit termination conditions and turn and budget caps; a high-level verification step (+15.6% for ChatDev); a reviewer with a clean context; concrete criteria against early victory (run the full suite); checkpoints and resume.

7. **Estimate the cost and latency of an orchestrator with five parallel subagents.** (medium)
   - Tokens: orchestrator turns, plus each subagent's exploration, plus summaries, plus synthesis. Expect 3-15× a single call, depending on the task.
   - Latency follows the critical path: orchestrator overhead plus the slowest subagent per stage (Kimi's Critical Steps). Synchronous batches wait for the slowest.
   - Levers: cheaper worker models (Opus lead with Sonnet workers), prompt caching, an advisor pattern, effort budgets (1 agent with 3-10 calls for simple queries).
   - [Verifier's addition] Test the opposite allocation too. In Google's study, high-capability sub-agents beat a high-capability orchestrator in every model family (V2).

8. **How would you coordinate 100+ coding agents on one repository?** (hard)
   - Avoid flat peers with locks: with them, 20 agents gave the throughput of 2-3.
   - Use hierarchy: planners and sub-planners, workers with their own repository copies, structured handoffs and a judge per cycle.
   - Rely on a strong verifier and CI, and accept a small error rate with a cleanup pass.
   - Split coupled tasks with an oracle (the GCC trick). Keep harness output terse.
   - Pick a model per role. Restart fresh periodically to counter drift.
   - [Verifier's addition] At 1,000 agents, Anthropic gave each agent its own sandbox and Git branch and a shared SQL database, with no messaging tools, and ran an LLM monitor on every tool call (V1).

9. **Shared state (blackboard) versus message passing: what are the trade-offs?** (medium)
   - Shared state, such as ADK session state with an `output_key` per branch or the Claude Code task list, avoids paraphrase loss but needs ownership rules (one writer per key), concurrency control (locks hurt; optimistic concurrency or git merges) and provenance.
   - Messages, such as handoffs, tool results or mailboxes, are explicit but lose context at each hop.
   - Security: anything written to shared state by one agent is untrusted input for the others.

10. **How do you secure a multi-agent system?** (hard)
    - Give each agent least-privilege tools.
    - Treat messages between agents and tool outputs as untrusted. Control-flow hijacking succeeded in 58-90% of trials, and prompt infection spreads between agents.
    - Never accept consent relayed by another agent (Claude Code's rule).
    - Put guardrails at every boundary and authorization inside tools.
    - Require human approval for irreversible actions, and sandbox code execution.
    - For agents from other organizations, use A2A with authenticated Agent Cards and OAuth flows (PKCE, device code).

## Common misconceptions

- **Mistake:** adding agents makes results better. **Correction:** in a large controlled study, the mean change was −0.3% across 260 configurations. Gains appear only on decomposable tasks (+80.8% on Finance-Agent), and every variant lost 39-70% on sequential planning. **Source:** Towards a Science of Scaling Agent Systems, v3, https://arxiv.org/abs/2512.08296 [Verifier: "the largest" softened to "a large"; the paper doesn't make that claim.]
- **Mistake:** Anthropic's 90.2% gain shows that agents collaborate intelligently. **Correction:** token usage alone explained 80% of BrowseComp variance, and multi-agent runs used about 15× the tokens of chat. Much of the gain comes from spending more compute in parallel. **Source:** Anthropic, https://www.anthropic.com/engineering/multi-agent-research-system
- **Mistake:** Cognition says never build multi-agent systems. **Correction:** by April 2026 Cognition ran generator-verifier review loops, "smart friend" advisors and manager/child Devins. Its rule is that writes stay single-threaded. **Source:** https://cognition.com/blog/multi-agents-working
- **Mistake:** design agents like an org chart: planner, coder, tester, reviewer. **Correction:** splitting by type of work loses context at every handoff ("telephone game"), so split along context boundaries. Cursor removed its integrator role because it became a bottleneck. **Sources:** https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them, https://cursor.com/blog/scaling-agents
- **Mistake:** parallel agents are always faster. **Correction:** Anthropic (January 2026) says parallel agents mainly buy thoroughness and often take longer overall. Speed depends on the critical path, and a synchronous batch waits for its slowest subagent. Research queries did get up to 90% faster. **Sources:** https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them, https://www.anthropic.com/engineering/multi-agent-research-system
- **Mistake:** multi-agent debate makes models reason better. **Correction:** majority voting explains most of debate's gain, and debate alone does not raise expected correctness. A single agent with strong prompts nearly matches discussion methods. **Sources:** https://arxiv.org/abs/2508.17536, https://arxiv.org/abs/2402.18272
- **Mistake:** handoffs and agents as tools are interchangeable. **Correction:** a handoff transfers control (the specialist talks to the user and sees the full history by default); agents as tools keep the manager in control. Guardrail coverage also differs: in the OpenAI SDK, input guardrails run only on the first agent. **Source:** https://openai.github.io/openai-agents-python/handoffs/
- **Mistake:** distributed-systems coordination (locks, an integrator) works for agents. **Correction:** with locks, 20 agents gave the throughput of 2-3; optimistic concurrency made agents risk-averse; an integrator became a bottleneck. Hierarchy plus handoffs worked. **Source:** https://cursor.com/blog/scaling-agents
- **Mistake:** a guardrail on the entry agent protects the whole system, and agents can trust each other. **Correction:** hijacking control flow between agents ran arbitrary code in 58-90% of trials, and injected prompts can copy themselves between agents. Claude Code treats messages from other agents as untrusted and never as consent. **Sources:** https://arxiv.org/abs/2503.12188, https://code.claude.com/docs/en/agent-teams
- **Mistake:** `langgraph-supervisor`, AutoGen and ADK's `SequentialAgent`/`ParallelAgent` are the current APIs. **Correction:** the supervisor library is archived (use a supervisor built from tools); AutoGen is archived (use Microsoft Agent Framework); ADK 2.x deprecates template workflow agents in favor of graph workflows. **Sources:** https://github.com/langchain-ai/langgraph-supervisor-py, https://github.com/microsoft/autogen, https://adk.dev/agents/workflow-agents/parallel-agents/
- **Mistake:** an LLM can read a failed multi-agent transcript and find the culprit. **Correction:** the best method in Who&When named the responsible agent 53.5% of the time and the decisive step 14.2%. Log decisions in a structured way. **Source:** https://arxiv.org/abs/2505.00212
- **Mistake:** mixing different models always helps an ensemble. **Correction:** aggregating outputs from only the best model beat mixed Mixture-of-Agents (+6.6% on AlpacaEval 2.0); quality matters more than diversity. **Source:** https://arxiv.org/abs/2502.00674
- **[Verifier's addition] Mistake:** put the strongest model in the orchestrator and use cheap workers. **Correction:** in Google's controlled study, teams with high-capability sub-agents beat teams with a high-capability orchestrator in every model family. That cuts against the common "strong lead, cheap workers" default, so measure both. **Source:** https://arxiv.org/html/2512.08296v3 (Section 4.4)

## What changed recently

- **June 2025, the debate starts.** Anthropic published its multi-agent research system (+90.2%, about 15× tokens) and Cognition published "Don't Build Multi-Agents". LangChain reconciled them (read-heavy versus write-heavy work) and published a benchmark of supervisor against swarm.
- **September-November 2025, subagents as context tools.** Anthropic's context-engineering post (29 September) recast subagents mainly as a context-isolation tool. Its long-running-harness post (26 November) used an initializer agent and a coding agent that differ only in their first prompt, and left specialized multi-agent designs as an open question (V7). MAST v3 (October 2025) and "Debate or Vote" (NeurIPS 2025 Spotlight) became the standard references for failure analysis and the limits of debate. [Verifier: the harness description was corrected. That post does not recast subagents.]
- **December 2025-April 2026, first large controlled evidence.** Google's scaling study: v1 in December 2025, the blog in January 2026, v3 in April 2026 with 260 configurations. It showed a near-zero average effect, error amplification for independent agents, and a saturation point around 45%.
- **January 2026.**
  - Anthropic's "when and how" post: 3-10× tokens, context-centric decomposition, verifier subagents.
  - LangChain's four-pattern guide: subagents, skills, handoffs, router.
  - Cursor's planner/worker/judge harness.
  - ChatDev 2.0.
  - The single-agent-with-skills report.
  - Kimi K2.5's RL-trained Agent Swarm. The exact date is still unstated; the model card changelog starts 29 January and the tech report is dated 2 February 2026.
- **February 2026.** Anthropic's 16-agent C compiler, with no orchestrator and git locks. Cursor's "self-driving codebases" harness, with structured handoffs and a tolerated error rate.
- **March-April 2026.**
  - A2A v1.0.0 (12 March), with breaking changes.
  - Cognition's "Devin can now Manage Devins" (19 March).
  - Microsoft Agent Framework 1.0 (2 April). AutoGen is archived; the repository shows no archive date.
  - Anthropic's advisor tool (9 April), a cheap executor consulting a strong advisor.
  - Cognition's "What's Actually Working" (22 April): single-threaded writes, clean-context reviewers, manager Devins.
- **May-November 2026.**
  - Google ADK 2.0 GA (Python 19 May, Go 30 June, TypeScript 21 August) with a graph Workflow Runtime and deprecated template agents.
  - ADK 2.14 moved A2A out of experimental.
  - A2A v1.0.1 (28 May), a bug-fix release.
  - A2A joined the Agentic AI Foundation as a Growth Stage project (announced 27 August).
  - langgraph-supervisor archived (20 September).
  - Anthropic's 1,000-agent team (9 November): one lead and 999 helpers coordinating through Git and a shared database, with a tool-call monitor (V1).
- **Library churn that makes older tutorials wrong.**
  - langgraph-supervisor is archived; LangChain recommends tool-based supervisors or single-agent handoff middleware.
  - OpenAI Swarm is superseded; the Agents SDK added an opt-in beta, `nest_handoff_history`.
  - Claude Code added experimental agent teams (shared task list, mailbox, rules that messages from other agents are untrusted) and nested subagents (3 levels by default).
  - The old ADK multi-agent page (adk.dev/agents/multi-agents/) now redirects to the workflows docs.

## Open issues

- **Search was cut short (researcher and verifier).** The researcher's web-search budget ran out partway through, and the verifier's was gone before checking began. Every claim was verified by fetching primary URLs directly. Still not searched:
  - 2026 posts from OpenAI on multi-agent work. The Agents SDK GitHub shows pre-release tags (v0.24.0-alpha.6 to alpha.8, 3-16 November 2026) that add native A2A client and server adapters and a `NativeAgents`/`Subagent` API. These are pre-releases, so they are not used as claims; re-check before publication.
  - Google's ADK multi-agent patterns guide.
  - Newer multi-agent benchmarks (e.g. MultiAgentBench) and follow-ups to MAST.
  - Production multi-agent customer-support write-ups from food-delivery or ride-hailing companies such as DoorDash, Uber or Instacart.
- **Dates, resolved:**
  - Cognition's managed-Devins launch: 19 March 2026, from Cognition's blog index.
  - A2A joining the Agentic AI Foundation: announced 27 August 2026 as a Growth Stage project.
- **Dates, still unconfirmed:**
  - Kimi K2.5's exact release date. Moonshot gives none; the model card changelog starts 29 January 2026 and the tech report is dated 2 February 2026.
  - When Claude Code agent teams launched.
  - The original PDF date of OpenAI's practical guide. The web page is dated 15 January 2026 and has no PDF link.
- **Version differences in the Google study.** The blog reports 180 configurations and R² = 0.513; paper v3 reports 260 configurations and a cross-validated R² of 0.373. The paper is also inconsistent with itself. Section 4.3's archetype rule favors decentralized systems for tool-heavy tasks, while its introduction and another passage in Section 4.3 say tool-heavy tasks suffer most from coordination overhead. Cite the version and the caveat.
- **LangChain's 67% figure.** The blog's "67% fewer tokens" equals (15K − 9K) / 9K. That is how many more tokens Skills uses than Subagents; "fewer" would be about 40%.
- **Cognition's numbers:**
  - Its "200k LOC" browser links to Cursor's scaling-agents post, so it is the same project. Cursor's own post says over 1 million lines, so use Cursor's figure.
  - Devin Review's 2 bugs per PR and 58% severity come with no method or sample size.
- **Unreproducible results.** Anthropic's 90.2% internal eval is not public, and nobody has independently replicated the Cursor, C-compiler or 1,000-agent results. Criticism of the compiler's quality appeared only in secondary sources and was not checked.
- **Venues and API names not confirmed:**
  - Who&When's venue: the arXiv page says "camera-ready" but names no conference.
  - MetaGPT's ICLR 2024 oral status: the repository's BibTeX cites ICLR 2024 only.
  - MAST's track: the HF dataset card cites NeurIPS 2025, and no source names the Datasets and Benchmarks track.
  - ADK 1.x names (`transfer_to_agent`, `AgentTool`, `disallow_transfer_to_parent`): not in the current 2.0 docs, and the old multi-agents page redirects.
  - Builder class names in Microsoft Agent Framework.
  - Semantic Kernel's maintenance status (secondary sources only).
  - Resolved: Strands Swarm limit parameters (see V5).
- **Missing numbers:**
  - The Prompt Infection paper's figures (only the abstract was read; it gives none).
  - Resolved: the frameworks behind the 58-90% hijacking rates (see V3), and star counts and licenses for the MAST and A2A repositories (see the table).
- **Publisher of V1.** The 1,000-agent post is on claude.dev. The fetched text has no explicit Anthropic copyright line. It is treated as Anthropic's because Anthropic's claude.com blog links to it, the site header uses Anthropic's mark, and the byline includes Anthropic staff.

## Verifier's additions

V1. In November 2026 Anthropic reported a 1,000-agent team that reproduced a formal Lean proof of Fermat's Last Theorem in 28.7 hours. It used one lead and 999 helpers on an early version of Claude Fable 5.2. The agents coordinated only through Git and a shared Postgres database and had no messaging tools.
  - Details:
    - Each agent ran in its own lightweight VM sandbox with no network access (one shared machine hit its limits at about 100 agents). Each had its own Git branch and could open merge requests into main.
    - The lead created five tables (Announce, Assign, Notes, Subtasks, Landed). Helpers formed crews around 60 target statements. The hardest one, Langlands-Tunnell, grew a tree of 2,418 tasks up to 10 levels deep.
    - Agents misjudged difficulty: early on, helpers rated 47 of the 60 statements infeasible within budget, yet the team proved most of them.
    - Safety: a prompted LLM classifier checked every shell command and file edit before it ran. In the general design, any block stops the whole team until a person reviews it. In this run only the action-based monitor was used: a block on a helper would have removed that helper, and only a block on the lead would have ended the run. Across more than a million tool calls, nothing was blocked.
    - Compared with Anthropic's September formalization (a researcher plus dozens of agents, 11 days, about 6 billion output tokens, 13 million lines of Lean), this run used one-third of the output tokens and produced a proof one-seventh as long (company-reported).
  - Source: Safely scaling multi-agent teams with Claude Fable 5.2, Anthropic (claude.dev blog, linked from the related-articles list of https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them), 9 November 2026, https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/ [type: company-blog]
  - Confidence: high (that it was reported); the publisher is inferred (see Open issues). Volatile: yes. Relevance: core (shared-state coordination and safety controls at scale).
  - Verified: confirmed. I fetched the post three times. The post describes the stop-on-block behavior in two ways, and both are given above.

V2. Google's scaling study found that putting capability into the workers beats putting it into the orchestrator, and that coordination pays off only within a band of overhead.
  - Details: In centralized setups, teams with high-capability sub-agents beat teams with a high-capability orchestrator in every model family. For Anthropic models, a low-capability orchestrator with high-capability sub-agents scored 0.42, against 0.32 for an all-high-capability team (+31%). The best success-to-cost ratio came at 200-300% coordination overhead, and efficiency fell above 400%. Hybrid systems had a 12.4% coordination-failure rate, which the paper blames on protocol complexity. Appendix C.3 places a task-complexity threshold at D ≈ 0.40, above which coordination overhead tends to outweigh the gains.
  - Source: Towards a Science of Scaling Agent Systems (arXiv:2512.08296 v3), Section 4.4 (Figure 4 caption and error taxonomy) and Appendix C.3, 8 April 2026, https://arxiv.org/html/2512.08296v3 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: core (it challenges the default of a strong lead with cheap workers, as in C2).
  - Verified: confirmed.

V3. The MAS-hijacking paper's success rates depend heavily on the framework and the model. With GPT-4o, the web-redirect attack ran malicious code in:
  - 58% of trials under AutoGen's Magentic-One orchestrator;
  - 65% under AutoGen Selector;
  - 73% under AutoGen Round-Robin;
  - 62% under CrewAI;
  - 90% under MetaGPT's Data Interpreter.
  - Details: Four models were tested: GPT-4o, GPT-4o-mini, Gemini 1.5 Pro and Gemini 1.5 Flash. CrewAI was run only with OpenAI models because the Gemini models didn't work with it. The 100% case is GPT-4o-mini under AutoGen Round-Robin. With Gemini 1.5 Flash, rates ranged from 2% (MetaGPT) to 60% (Round-Robin).
  - Source: Multi-Agent Systems Execute Arbitrary Malicious Code (arXiv:2503.12188 v2), Table 2, 12 September 2025, https://arxiv.org/html/2503.12188v2 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core (security of multi-agent frameworks the chapter names).
  - Verified: confirmed.

V4. A2A joined the Linux Foundation-directed Agentic AI Foundation (AAIF) as a Growth Stage project, announced on 27 August 2026. Its sibling projects there are MCP, goose and AGENTS.md.
  - Details: The announcement casts MCP as the vertical layer (agent to tools and data) and A2A as the horizontal one (agent to agent). It says A2A is backed by over 150 organizations and has a stable v1.0 specification. Named adopters include Google Cloud, AWS Bedrock AgentCore Runtime and Microsoft Azure AI Foundry; frameworks include LangGraph, CrewAI, Pydantic AI, AG2 and IBM BeeAI. The repository (Apache-2.0, ~26.6k stars) describes A2A as a Linux Foundation project contributed by Google.
  - Source: A new chapter for A2A: joining the Agentic AI Foundation, A2A Project, 27 August 2026, https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/ [type: company-blog]; https://github.com/a2aproject/A2A [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V5. Strands Agents' Swarm has explicit loop and time caps.
  - Details:
    - Python defaults: `max_handoffs=20`, `max_iterations=20`, `execution_timeout=900.0` s (15 minutes) and `node_timeout=300.0` s (5 minutes per agent).
    - Repetitive-handoff detection (`repetitive_handoff_detection_window`, `repetitive_handoff_min_unique_agents`) is off by default (0), so ping-pong between two agents is caught only by the handoff cap unless you turn it on.
    - Python injects a `handoff_to_agent` tool and keeps a mutable `SharedContext`.
    - TypeScript uses a structured output (`agentId`, `message`, `context`) instead, and its step and time limits default to unbounded (`maxSteps`, `timeout` and `nodeTimeout` are Infinity).
  - Source: Swarm (Strands Agents docs), AWS, undated (seen 16 November 2026), https://strandsagents.com/latest/documentation/docs/user-guide/concepts/multi-agent/swarm/ (likely canonical: https://strandsagents.com/docs/user-guide/sdk/multi-agent/swarm/) [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful (concrete answer to "how do you stop agents handing off forever?").
  - Verified: confirmed.

V6. In the OpenAI Agents SDK the two delegation styles combine. A triage agent can hand off to a specialist, and that specialist can call other agents as tools for narrow subtasks.
  - Details: The handoff history tools don't remove personal data:
    - `nest_handoff_history` changes how the history is represented but does not redact sensitive data, and it applies only when no input filter is set.
    - `handoff_filters.remove_all_tools` removes structured tool items, but not tool arguments or results that were already copied into ordinary messages or nested summaries.
    - So for a support agent, strip personal data with an explicit `input_filter` before handing off.
  - Source: Agent orchestration and Handoffs (OpenAI Agents SDK docs), OpenAI, undated (seen 16 November 2026), https://openai.github.io/openai-agents-python/multi_agent/ and https://openai.github.io/openai-agents-python/handoffs/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core (directly shapes the food-delivery design).
  - Verified: confirmed.

V7. Anthropic's long-running coding harness splits work between an "initializer agent" and a "coding agent". They are separate agents only because their first prompts differ; the system prompt, tools and harness are otherwise the same.
  - Details: The initializer writes a JSON feature list (over 200 features for a claude.ai clone, all marked failing at first), an `init.sh` script, a `claude-progress.txt` log and a first git commit. Each later coding session takes one feature, tests it end to end, commits and updates the progress file. Coding agents may change only the `passes` field; Anthropic chose JSON because models are less likely to overwrite it wrongly than Markdown. Whether specialized testing, QA or cleanup agents would beat one general agent is left as an open question.
  - Source: Effective harnesses for long-running agents, Anthropic, 26 November 2025, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful (an "agent" can be just a prompt; shared state lives in files and git).
  - Verified: confirmed.

V8. LangChain's docs add three cost details to the pattern comparison in C33:
  - On a repeated request, the stateful patterns (handoffs, skills) save about 40-50% of model calls.
  - Handoffs run sequentially, so they can't consult several domains in parallel.
  - Skills makes fewer calls but more tokens, because every later call re-reads the loaded skill text.
  - Details: In the one-shot case, Subagents' extra call is the cost of central control, because results flow back through the main agent. The docs also list a custom-workflow pattern, with no call counts.
  - Source: Multi-agent (LangChain docs), LangChain, undated (seen 16 November 2026), https://docs.langchain.com/oss/python/langchain/multi-agent [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V9. Claude Code teammates don't inherit the lead's conversation. Each gets the project context (CLAUDE.md, MCP servers, skills) plus its spawn prompt, and token use grows with the number of active teammates.
  - Details:
    - While agent teams are enabled, a subagent that Claude names launches as a teammate, so teams can form unasked.
    - In non-interactive mode (`-p`, including Agent SDK sessions) no teammates are spawned.
    - Task status can lag, which blocks dependent tasks.
    - `/resume` and `/rewind` don't restore in-process teammates.
    - The task list persists under `~/.claude/tasks/{team-name}/`, while the team config is removed when the session ends.
  - Source: Orchestrate teams of Claude Code sessions (Claude Code docs), Anthropic, undated (seen 16 November 2026), https://code.claude.com/docs/en/agent-teams [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

## Dropped or unverified claims

None of the 60 numbered claims was dropped whole. The sub-claims below were removed from the text above. Each shows its original wording, then the reason.

- **From C37: "Accepted to the NeurIPS 2025 Datasets and Benchmarks track."** Reason: no primary source I could open names the track. The arXiv v3 page, the GitHub README and the project site name no venue at all. The Hugging Face dataset card's BibTeX gives "Advances in Neural Information Processing Systems" 2025, which supports NeurIPS 2025 but not the track. C37 keeps "NeurIPS 2025 (per the dataset card)".
- **From C14: "It names orchestrator-workers and evaluator-optimizer as the patterns that combine several LLM calls."** Reason: the post doesn't say this, and every one of its five workflow patterns combines several LLM calls. C14 now carries a corrected statement, marked as the verifier's reading.
- **From "What changed recently": "AutoGen archived" dated to March-April 2026.** Reason: the AutoGen repository shows an archived banner but no archive date, so the timing is unverified. The timeline now says only that AutoGen is archived, with no date.
