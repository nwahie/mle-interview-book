# Workflows vs agents, and the core design patterns
Researched 16 November 2026. Fact-checked 16 November 2026: every kept claim ends with a "Verified" line; new verified facts are under "Verifier's additions", and wrong or unverifiable claims are in the final section.

## What a candidate must know

An "agentic system" is any LLM application in which the model's output changes what the program does next. Anthropic's split is the one most interviewers use. In a **workflow**, your code fixes the path and LLM calls fill in steps. In an **agent**, the model picks the next step and tool in a loop until it judges the task done. Most labs now treat agency as a **spectrum**: a single call, a router (the LLM picks a branch), a tool call, a multi-step loop, then several agents (smolagents, LangChain and Google each publish such a ladder). Production systems mix deterministic code with agentic steps.

Vocabulary to have ready:
- **Augmented LLM**: an LLM plus retrieval, tools and memory, which it uses on its own initiative.
- **Five workflow patterns** (Anthropic):
  - prompt chaining: fixed steps with programmatic "gates"
  - routing: classify, then dispatch, including easy queries to a cheap model
  - parallelization: *sectioning* splits independent subtasks; *voting* repeats one task and aggregates
  - orchestrator-workers: an LLM decides the subtasks at run time
  - evaluator-optimizer: a generator and a critic loop against clear criteria
- **Other names for the same patterns** (Google, Microsoft): sequential, parallel or concurrent, loop or iterative refinement, maker-checker, coordinator, hierarchical, handoff (Microsoft), swarm (Google), magentic (Microsoft).
- **The agent loop**: think, act (call a tool), observe, repeat. It stops when:
  - the model returns no tool call, or a final structured output
  - a verifier passes
  - a turn, token, time or cost budget runs out
  - failures pass a threshold
  - the run escalates to a human

  Defaults differ widely (OpenAI Agents SDK 10 turns, smolagents 20 steps, LangGraph 10,007 super-steps since v1.1.4 but only 25 before v1.0.6), so set your own budgets.
- **Multi-agent topologies**: a manager calling "agents as tools" versus decentralized **handoffs** (OpenAI); orchestrator-subagent (Anthropic). The risks:
  - context lost at handoffs
  - parallel "writers" making conflicting implicit decisions
  - far more tokens: 3–10× a single agent's (Anthropic, Jan 2026), or about 15× a chat's (Anthropic, Jun 2025)
- **Layered guardrails**: relevance and safety classifiers, PII filtering, moderation, rules, tool risk ratings and output validation. A person takes over after repeated failures or for high-risk actions such as refunds and payments.
- **Ambient or background agents**: triggered by events rather than chat. They need durable state and three human-in-the-loop styles: notify, question, review.

**The core trade-off.** Each extra LLM call buys flexibility or accuracy with latency, cost and new failure modes. Errors compound: if each step succeeds independently with probability p, an n-step task succeeds with probability pⁿ (0.95²⁰ ≈ 0.36). Reliability metrics show the gap: τ-bench's pass^k, and METR's 80% time horizons, which are roughly 5–10× shorter than its 50% horizons for the same model.

**The consensus guidance:**
- Start simple: one call plus retrieval.
- Use workflows when the steps are known.
- Use a single agent with well-designed tools when they aren't.
- Go multi-agent only for context isolation, parallelism or specialization. Cognition (Apr 2026) and Anthropic (Jan 2026) converge on read-only or verifier subagents, with writes kept in a single thread (Cognition's framing).
- Invest in the agent-computer interface (the tools).
- Evaluate end states.
- Re-test harness components whenever models improve.

**For a support agent:**
- Put a triage step in front.
- Behind it, use one agent with risk-rated tools: a read-only order lookup, and a refund write checked against policy in code, approved above a threshold and made idempotent.
- Escalate to people through a handoff.
- Evaluate on the final database state with pass^k.

## Claims

C1. Anthropic's umbrella term is "agentic systems", which it divides into two kinds. In **workflows**, LLMs and tools are orchestrated through code paths fixed in advance. In **agents**, the LLM directs its own process and its own tool use, so it keeps control of how the task gets done.
  - Details:
    - Anthropic recommends workflows for well-defined tasks that need predictability, and agents when flexibility and model-driven decisions are needed at scale.
    - When I read it in November 2026, the post opened with an editor's note. The note says the tooling landscape has changed since December 2024 and points to Anthropic's newer Claude Managed Agents.
    - The routing example now names Claude Haiku 4.5 for easy queries and Claude Sonnet 4.5 for hard ones.
    - The frameworks it names are the Claude Agent SDK, AWS's Strands Agents SDK, Rivet and Vellum.
  - Source: Building effective agents, Anthropic (Erik Schluntz, Barry Zhang), 19 Dec 2024 (the editor's note is undated), https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no (the definitions); the model and framework names do change. Relevance: core.
  - Verified: confirmed (page read 16 Nov 2026; the editor's note links to Anthropic's post on how it built Claude Managed Agents and to the Managed Agents docs).

C2. Anthropic's default advice is to find the simplest solution and add complexity only when it measurably helps. Often that means not building an agentic system at all, because these systems trade latency and cost for better task performance.
  - Details:
    - For many applications, a single LLM call optimized with retrieval and in-context examples is enough.
    - Frameworks can hide the underlying prompts and responses and tempt teams into needless complexity.
    - The post's advice is to start by calling LLM APIs directly. If you use a framework, understand the code underneath, because wrong assumptions about it are a common source of bugs.
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C3. The building block of every agentic system is the **augmented LLM**: an LLM given retrieval, tools and memory, which it uses actively.
  - Details:
    - The model writes its own search queries, chooses which tools to call and decides what information to keep.
    - Anthropic says to tailor these capabilities to the use case and to give the LLM a well-documented interface.
    - It names the Model Context Protocol (MCP) as one way to connect third-party tools.
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C4. **Prompt chaining** breaks a task into a fixed sequence of LLM calls, each working on the previous call's output. Programmatic "gates" can check intermediate results.
  - Details:
    - The pattern trades latency for accuracy, because each call has an easier job.
    - It fits tasks that decompose cleanly into fixed subtasks.
    - Examples:
      - write marketing copy, then translate it
      - write an outline, check it against criteria in code, then write the document
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C5. **Routing** classifies an input and sends it to a specialized downstream prompt, tool or model. This separates concerns, so tuning one input type doesn't hurt the others.
  - Details:
    - The classifier can be an LLM or a traditional classification model.
    - Example: sorting customer-service queries (general questions, refund requests, technical support) into different downstream processes.
    - Example: sending easy, common questions to a small model (Claude Haiku 4.5 in the current text) and hard ones to a more capable model (Claude Sonnet 4.5).
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no (the pattern); yes for the model names. Relevance: core.
  - Verified: confirmed.

C6. **Parallelization** comes in two forms. **Sectioning** runs independent subtasks at the same time. **Voting** runs the same task several times and aggregates the answers to gain diversity or confidence.
  - Details:
    - Sectioning example: one call screens the user input with a guardrail while another call writes the response. Anthropic says this works better than asking one call to do both.
    - Sectioning example: separate eval calls, each scoring one aspect of quality.
    - Voting example: several prompts each review code for vulnerabilities.
    - Voting example: content moderation where vote thresholds trade false positives against false negatives.
    - The classic evidence for voting is self-consistency (Wang et al., ICLR 2023): sample several chain-of-thought paths and pick the most consistent answer. The authors report gains over plain chain-of-thought of +17.9% on GSM8K, +11.0% on SVAMP, +12.2% on AQuA, +6.4% on StrategyQA and +3.9% on ARC-challenge. The abstract doesn't say whether these are absolute or relative gains.
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]; Self-Consistency Improves Chain of Thought Reasoning in Language Models, Wang et al. (Google), arXiv 2203.11171, 21 Mar 2022 (v4 7 Mar 2023), https://arxiv.org/abs/2203.11171 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The paper is from Google Research, Brain Team (v1 title page, https://arxiv.org/pdf/2203.11171v1). Its v1 calls gains of the same form absolute accuracy improvements; the v4 abstract doesn't say.

C7. In **orchestrator-workers**, a central LLM breaks a task down at run time, hands the pieces to worker LLMs, and combines their results.
  - Details:
    - The difference from sectioning is that the subtasks are not fixed in advance: the orchestrator decides them for each input.
    - Example: a coding change whose number of affected files depends on the request.
    - Example: search tasks that gather and analyze information from several sources.
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C8. In **evaluator-optimizer**, one LLM produces a response and another evaluates it and gives feedback, in a loop. It fits when there are clear evaluation criteria and iterating adds measurable value.
  - Details:
    - Example: literary translation, where a critic catches nuances the first pass missed.
    - Example: complex search over several rounds, where the evaluator decides whether more searching is needed.
    - Microsoft says the same pattern also goes by maker-checker, generator-verifier, critic loop and reflection loop (see C50).
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the cross-reference now points to C50 (the Azure claim) instead of C52; the content is confirmed.

C9. **Autonomous agents** start from a human command or discussion, then plan and act on their own. At each step they get "ground truth" from the environment (tool results, code execution) and can pause at checkpoints or blockers for human feedback.
  - Details:
    - A run usually ends when the task is complete, but stopping conditions such as a maximum number of iterations are common.
    - The implementation is typically just an LLM calling tools in a loop on environment feedback, so the design of the toolset matters most.
    - Agents fit open-ended problems where the number of steps can't be predicted or hard-coded.
    - The costs are higher spend and the "potential for compounding errors". Anthropic therefore advises extensive testing in sandboxes and appropriate guardrails.
    - Examples: a SWE-bench coding agent and Anthropic's computer-use reference implementation.
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C10. Anthropic states three principles for agents:
  1. keep the design simple
  2. be transparent by showing the agent's planning steps explicitly
  3. build the agent-computer interface (ACI) carefully, through tool documentation and testing

  It says tool definitions deserve as much prompt-engineering effort as the main prompt.
  - Details:
    - Choose tool formats that give the model room to reason before committing, that stay close to text common on the internet, and that avoid overhead such as counting diff lines or escaping code inside JSON.
    - Write tool descriptions like a docstring for a junior developer.
    - "Poka-yoke" the arguments, meaning change them so mistakes are hard to make.
    - In Anthropic's SWE-bench agent, the model made mistakes with relative file paths after changing directory. Requiring absolute paths fixed this. The team spent more time optimizing tools than the overall prompt.
  - Source: Building effective agents (Appendix 2), Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C11. Anthropic names customer support as a natural fit for agents. It pairs a conversation with tools that pull customer data, order history and knowledge-base articles, and can take actions such as refunds or ticket updates.
  - Details:
    - Success can be measured through user-defined resolutions.
    - Some companies charge only for successful resolutions, which the post presents as a sign of confidence.
    - Coding is the other named fit, because solutions can be checked with automated tests.
  - Source: Building effective agents (Appendix 1), Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the post's action examples are issuing refunds and updating tickets).

C12. Anthropic's 2025 working definition of an agent is "LLMs autonomously using tools in a loop". It frames the main engineering problem as **context engineering**: choosing, at every call, the smallest set of high-signal tokens.
  - Details:
    - Context engineering covers everything in the context window: the system prompt, tools, examples, message history and external data.
    - "Context rot": recall gets worse as the context grows, because the model has a finite attention budget.
    - System prompts should sit at the "right altitude", neither brittle hard-coded logic nor vague guidance.
    - Just-in-time retrieval means the agent keeps lightweight references such as file paths or queries and loads data with tools when needed. A hybrid also works: Claude Code puts CLAUDE.md files in context up front and fetches other files with glob and grep.
    - Three techniques for long tasks:
      - compaction: Claude Code continues with a summary plus the 5 most recently accessed files
      - structured note-taking: for example a NOTES.md file or a to-do list
      - sub-agents: they return condensed summaries, often about 1,000–2,000 tokens
  - Source: Effective context engineering for AI agents, Anthropic Applied AI (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield), 29 Sep 2025, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C13. The harness behind Claude Code was renamed from the Claude Code SDK to the **Claude Agent SDK**. Anthropic describes its loop in three stages: gather context, take action, verify the work, then repeat.
  - Details:
    - Gathering context:
      - agentic search (grep, tail, and the folder structure as a form of context engineering), which the post recommends before semantic search; semantic search is faster but less accurate and less transparent
      - subagents with isolated context windows for parallel work
      - automatic compaction
    - Taking action: custom tools, bash and scripts, code generation, and MCP servers.
    - Verifying work:
      - rules, such as linting
      - visual feedback, such as screenshots through Playwright MCP
      - an LLM as judge, which the post calls not very robust and slow
  - Source: Building agents with the Claude Agent SDK, Anthropic (Thariq Shihipar et al.), 29 Sep 2025, https://claude.com/blog/building-agents-with-the-claude-agent-sdk [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C14. In the Claude Messages API, a hand-written agent loop branches on `stop_reason`. The value `tool_use` means run the tools and send back only `tool_result` blocks. `end_turn` means finish. `pause_turn` means send the paused response back unchanged so Claude can finish.
  - Details:
    - All values: `end_turn`, `tool_use`, `pause_turn`, `max_tokens`, `stop_sequence`, `refusal`, `model_context_window_exceeded`.
    - `pause_turn` means a server-side tool loop hit its iteration limit, which defaults to 10 per request.
    - `refusal` is returned as HTTP 200, with `stop_details` giving the category.
    - Adding text after the `tool_result` blocks can make Claude end its turn with an empty response.
    - The page's manual tool-use example (`complete_tool_workflow`) is an uncapped `while True` loop that stops when `stop_reason` isn't `tool_use`, so you must add your own step cap. The `pause_turn` example caps continuation requests at `max_requests=5`. The page recommends the SDK's tool runner for most cases.
  - Source: Handling stop reasons, Claude Platform docs (Anthropic), undated (read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the page has no `MAX_STEPS = 20` example (the whole page was checked); its tool-use loop is uncapped and its `pause_turn` example uses `max_requests=5`. The `pause_turn` wording is tightened. The seven values, HTTP 200 refusals with `stop_details`, the 10-iteration default and the empty-response warning are confirmed.

C15. OpenAI defines agents as systems that independently complete tasks for the user. An agent:
  - uses an LLM to manage how the workflow runs
  - recognizes when the workflow is complete
  - can correct its own actions
  - can halt and hand control back to the user when it fails
  - picks tools dynamically, within guardrails

  Apps that use LLMs without letting them control the workflow are not agents, in OpenAI's view. Its examples are simple chatbots, single-turn LLM apps and sentiment classifiers.
  - Details: The guide defines a "workflow" as the sequence of steps needed to meet the user's goal, such as resolving a customer-service issue or committing a code change.
  - Source: A practical guide to building agents, OpenAI, undated PDF (released April 2025; LangChain responded to it on 20 Apr 2025; OpenAI's web page now shows 15 Jan 2026), https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. OpenAI's web page for the guide (https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) shows 15 Jan 2026; the PDF itself is undated.

C16. OpenAI says to build an agent only for workflows that have resisted conventional automation, and to check the use case against three criteria. If it doesn't clearly meet them, a deterministic solution may be enough.
  - Details:
    - The three criteria:
      1. complex decision-making, such as approving refunds in customer service
      2. rules that are hard to maintain, such as vendor security reviews
      3. heavy reliance on unstructured data, such as processing a home-insurance claim
    - The guide's analogy is payment fraud. A rules engine works like a checklist, while an agent works like an investigator who weighs context and subtle patterns.
  - Source: A practical guide to building agents, OpenAI, April 2025, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C17. In OpenAI's guide, an agent has three parts: a **model**, **tools** and **instructions**.
  - Details:
    - Model choice:
      - Build the prototype with the most capable model on every task, so evals give a performance baseline.
      - Then swap in smaller models wherever they still meet the accuracy target, to cut cost and latency.
      - Simple retrieval or intent classification may need only a small model, while approving a refund may need a stronger one.
    - Three types of tools:
      - data: query a transaction database or CRM, read PDFs, search the web
      - action: send an email, update a CRM record, hand a ticket to a person
      - orchestration: other agents used as tools
      - For legacy systems with no API, computer-use models can drive the UI.
    - Writing instructions:
      - Turn existing SOPs, support scripts and policies into routines; knowledge-base articles map roughly to routines.
      - Break dense documents into steps, and tie each step to a specific action or output, such as "ask for the order number".
      - Cover edge cases with conditional branches.
      - A reasoning model (o1 or o3-mini in the guide) can draft the instructions from help-center articles.
      - Prefer one base prompt template with policy variables over many separate prompts.
  - Source: A practical guide to building agents, OpenAI, April 2025, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: other]
  - Confidence: high. Volatile: no (the guide names models that will date). Relevance: core.
  - Verified: confirmed (the base-prompt-template advice sits in the guide's single-agent orchestration section, not its instructions section).

C18. OpenAI says every orchestration needs a "run" loop that continues until an exit condition. The common exit conditions it lists are tool calls, a certain structured output, errors, or reaching a maximum number of turns. It also advises getting as much as possible out of one agent before splitting into several.
  - Details:
    - In the Agents SDK, `Runner.run()` loops until a final-output tool for the declared output type is called or the model answers without tool calls.
    - Split into several agents in two situations:
      - The logic is complex: prompts full of if-then-else branches that templates can no longer manage.
      - The agent has too many tools. The guide says similarity and overlap between tools matter more than their number: some deployments handle more than 15 distinct, well-defined tools, while others struggle with fewer than 10 overlapping ones.
    - Before splitting, try clearer tool names, parameters and descriptions.
  - Source: A practical guide to building agents, OpenAI, April 2025, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the guide's list of exit conditions says "tool calls", not specifically a final-output tool call; the final-output tool appears in its description of `Runner.run()`.

C19. OpenAI's guide describes two multi-agent patterns. In the **manager** pattern ("agents as tools"), a central agent calls specialists through tool calls and keeps control of the workflow and of the user. In the **decentralized** pattern, peer agents hand off to each other: a one-way transfer of execution together with the latest conversation state.
  - Details:
    - Seen as graphs, edges are tool calls in the manager pattern and handoffs in the decentralized pattern.
    - Manager example: a translation manager calls `spanish_agent.as_tool(...)`, `french_agent.as_tool(...)` and so on.
    - Decentralized example: a triage agent with `handoffs=[technical_support_agent, sales_assistant_agent, order_management_agent]` passes "where is my order" to order management. A specialist can optionally hand back.
    - The guide contrasts declarative graph frameworks, where every branch and loop is defined up front and which can get cumbersome, with the SDK's code-first approach.
  - Source: A practical guide to building agents, OpenAI, April 2025, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C20. OpenAI treats guardrails as a layered defense, because no single guardrail is enough. Guardrails also sit on top of, not in place of, authentication, authorization and access controls.
  - Details:
    - The types it lists:
      - a relevance classifier
      - a safety classifier for jailbreaks and prompt injection
      - a PII filter on outputs
      - moderation
      - tool safeguards that rate each tool low, medium or high risk, based on read-only versus write access, reversibility, required permissions and financial impact
      - rules such as blocklists, input-length limits and regex filters
      - output validation
    - In the guide's diagram, the user input is a prompt-injection attempt: it tells the agent to ignore its instructions and refund $1,000 to the user's account. The input is vetted by:
      - a gpt-4o-mini hallucination/relevance check
      - a fine-tuned gpt-4o-mini safe/unsafe classifier
      - the Moderation API
      - rules-based protections: an input character limit and a blocklist regex
    - Only when the checks return `is_safe` true does the flow continue to a handoff to the Refund agent and an `initiate_refund` call. Otherwise the user is told the message can't be processed.
    - The guide's order for building guardrails:
      1. start with data privacy and content safety
      2. add new guardrails from real edge cases and failures
      3. balance security against user experience
    - The Agents SDK runs guardrails "optimistically" by default, concurrently with the agent; see C23.
  - Source: A practical guide to building agents, OpenAI, April 2025, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the diagram's input is a prompt-injection attempt that the guardrails are meant to stop, not a request that passes; the `is_safe` branch is added.

C21. OpenAI names two triggers that should hand control to a person:
  1. **exceeding failure thresholds**, such as failing to understand the customer's intent after several attempts
  2. **high-risk actions**: sensitive, irreversible or high-stakes steps such as cancelling orders, authorizing large refunds or making payments, which need human oversight until confidence in the agent grows

  - Details: In customer service the handover means escalating to a human agent; for a coding agent, it means handing control back to the user. OpenAI says human review matters most early in a deployment, to find failures and edge cases and to build the eval set.
  - Source: A practical guide to building agents, OpenAI, April 2025, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C22. In the OpenAI Agents SDK, each loop turn ends in one of three ways:
  - final output: the output has the declared type and contains no tool calls, so the run returns
  - handoff: the current agent switches and the loop runs again
  - tool calls: the tools run, their results are appended, and the loop runs again

  The `max_turns` parameter caps the number of LLM calls and raises `MaxTurnsExceeded` when exceeded.
  - Details:
    - `max_turns` defaults to `DEFAULT_MAX_TURNS`, which is 10 (defined in `src/agents/run_config.py`; read on the main branch, 16 Nov 2026). `max_turns=None` removes the limit.
    - `error_handlers={"max_turns": ...}` can return a fallback final output instead of raising.
    - `tool_use_behavior` controls what happens after a tool call:
      - `"run_llm_again"` (default)
      - `"stop_on_first_tool"`
      - `StopAtTools(stop_at_tool_names=[...])`
      - a custom `ToolsToFinalOutputFunction`
    - `reset_tool_choice=True` (default) resets `tool_choice` to `"auto"` after a tool call so a forced tool choice can't cause an infinite loop.
    - The latest stable release is v0.24.0 (15 Oct 2026). A v0.24.0-alpha.8 is listed on 16 Nov, with no year shown.
  - Source: Running agents and Agents pages, OpenAI Agents SDK docs, undated (read 16 Nov 2026), https://openai.github.io/openai-agents-python/running_agents/ and https://openai.github.io/openai-agents-python/agents/ [type: docs]; release list at https://github.com/openai/openai-agents-python/releases and source https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run_config.py [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. `DEFAULT_MAX_TURNS = 10` is now checked in the SDK source (https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run_config.py), so the [secondary] tag is removed.

C23. The Agents SDK has three kinds of guardrail. **Input** guardrails run only for the first agent and **output** guardrails only for the agent that produces the final output. **Tool** guardrails wrap each guarded function-tool call.
  - Details:
    - Input guardrails default to `run_in_parallel=True`, which is optimistic: the agent may already have spent tokens or run tools before a tripwire cancels it.
    - `run_in_parallel=False` blocks the agent until the guardrail passes.
    - The exceptions are `InputGuardrailTripwireTriggered`, `OutputGuardrailTripwireTriggered`, `ToolInputGuardrailTripwireTriggered` and `ToolOutputGuardrailTripwireTriggered`.
    - Tool guardrails don't cover handoffs, hosted tools (`WebSearchTool`, `FileSearchTool`, `HostedMCPTool`, `CodeInterpreterTool`) or built-in execution tools.
  - Source: Guardrails, OpenAI Agents SDK docs, undated (read 16 Nov 2026), https://openai.github.io/openai-agents-python/guardrails/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The page also excludes `ImageGenerationTool`, names the built-in execution tools (`ComputerTool`, `ShellTool`, `ApplyPatchTool`, `LocalShellTool`), and says `Agent.as_tool()` exposes no tool-guardrail options.

C24. The Agents SDK supports human approval on individual tools. A tool marked with `needs_approval` (`True`, or an async predicate) pauses the run, and the pending calls appear in `result.interruptions`. The run then resumes from a serializable `RunState`.
  - Details:
    - The flow:
      1. `state = result.to_state()`
      2. `state.approve(item)` or `state.reject(item)`, optionally with `always_approve`, `always_reject` or a `rejection_message`
      3. `Runner.run(agent, state)`
    - A run can be saved with `to_json()` or `to_string()` and loaded with `RunState.from_json(agent, data)`.
    - The docs give three cautions:
      - Snapshots are not authenticated, so keep them server-side and check decisions against `state.get_interruptions()`.
      - Approval does not guarantee exactly-once execution, so use stable idempotency keys for consequential side effects.
      - Callable approval rules fail closed when the SDK can't safely inspect the call's arguments.
    - Local MCP servers (`MCPServerStdio`, `MCPServerSse`, `MCPServerStreamableHttp`) take `require_approval`; hosted MCP uses `tool_config={"require_approval": "always"}` on `HostedMCPTool`.
  - Source: Human-in-the-loop, OpenAI Agents SDK docs, undated (read 16 Nov 2026), https://openai.github.io/openai-agents-python/human_in_the_loop/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: callables fail closed when the SDK can't safely inspect the arguments (not always); MCP approval settings made specific (local servers versus `HostedMCPTool`).

C25. The OpenAI Agents SDK docs describe two ways to orchestrate agents, which can be combined. In **LLM-driven** orchestration, the model plans and delegates through tools and handoffs. In **code-driven** orchestration, your code decides.
  - Details:
    - Code-driven patterns the docs list:
      - an agent returns a structured category, and code picks the next agent
      - chaining, for example research → outline → draft → critique → revise
      - a `while` loop in which an evaluator agent gives feedback until the criteria are met
      - `asyncio.gather` to run independent agents in parallel
    - With `Agent.as_tool()`, the manager keeps the conversation and the final answer, which suits bounded subtasks.
    - With a handoff, the specialist becomes the active agent and answers directly.
  - Source: Agent orchestration, OpenAI Agents SDK docs, undated (read 16 Nov 2026), https://openai.github.io/openai-agents-python/multi_agent/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C26. OpenAI launched **AgentKit** on 6 Oct 2025. An update dated 3 Jun 2026 says Agent Builder and Evals are being wound down and will no longer be available on the OpenAI platform from 30 Nov 2026 onward. OpenAI now points code-based workflows to the Agents SDK and natural-language use cases to Workspace Agents in ChatGPT.
  - Details:
    - The AgentKit components:
      - Agent Builder: a visual canvas for versioned multi-agent workflows (beta)
      - Connector Registry (beta)
      - ChatKit (generally available)
      - open-source Guardrails that mask or flag PII and detect jailbreaks
      - new Evals features: datasets, trace grading, automated prompt optimization and third-party models
      - reinforcement fine-tuning (generally available on o4-mini, private beta for GPT-5), with custom tool calls and custom graders offered as beta features
    - Customer numbers in the launch post, as reported by OpenAI or the customer:
      - Klarna's support agent handles about two-thirds of all tickets.
      - Ramp says iteration cycles fell 70%.
  - Source: Introducing AgentKit, OpenAI, 6 Oct 2025 (update 3 Jun 2026), https://openai.com/index/introducing-agentkit/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the notice says "From November 30, 2026 onward", not "after"; RFT is generally available only on o4-mini, and custom tool calls and graders are beta. The Klarna and Ramp figures are confirmed as quoted on OpenAI's page.

C27. OpenAI reports building and shipping an internal product with **0 manually written lines of code**. Codex agents wrote everything over five months. OpenAI calls the work "harness engineering": humans design environments, specify intent and build feedback loops, and agents execute.
  - Details:
    - The numbers, all company-reported:
      - about 1M lines of code
      - about 1,500 merged pull requests
      - 3 engineers growing to 7, averaging 3.5 PRs per engineer per day
      - single Codex runs sometimes lasting more than 6 hours
      - an estimated one-tenth of the time hand-coding would take
    - The practices:
      - AGENTS.md is kept to about 100 lines and acts as a map pointing into a `docs/` directory.
      - The repository is the system of record; knowledge the agent can't reach in the repo effectively doesn't exist for it.
      - Custom linters and structural tests enforce rules, and their error messages tell the agent how to fix the problem.
      - Recurring background agents "garbage-collect" drift by opening small refactoring PRs. This replaced the team's earlier practice of spending every Friday (20% of the week) cleaning up AI-generated code.
  - Source: Harness engineering: leveraging Codex in an agent-first world, OpenAI (Ryan Lopopolo), 11 Feb 2026, https://openai.com/index/harness-engineering/ [type: company-blog]
  - Confidence: high (that OpenAI reports these figures). Volatile: yes. Relevance: useful.
  - Verified: confirmed (all figures OpenAI-reported; the first commit was in late August 2025).

C28. Google's November 2025 whitepaper defines an AI agent as models, tools, an orchestration layer and runtime services that use the LM in a loop to reach a goal. It calls an agent, in essence, a loop of "context window curation".
  - Details:
    - Its metaphors: the model is the brain, tools are the hands, the orchestration layer is the nervous system and deployment is the body and legs.
    - The loop has five steps:
      1. Get the Mission
      2. Scan the Scene
      3. Think It Through
      4. Take Action
      5. Observe and Iterate
    - Its worked example is a customer-support agent: `find_order("12345")` returns a tracking number, `get_shipping_status("ZYX987")` returns "Out for Delivery", and the agent reports back.
    - Choosing a degree of autonomy is presented as the first design decision. It runs from deterministic workflows that call an LM for one step to the LM "in the driver's seat".
    - Frameworks should let hard-coded business rules govern the LM's reasoning.
    - The paper suggests routing high-volume simple tasks such as intent classification to Gemini 2.5 Flash and heavy planning to Gemini 2.5 Pro.
  - Source: Introduction to Agents, Google (Alan Blount, Antonio Gulli, Shubham Saboo, Michael Zimmermann, Vladimir Vuskovic), November 2025, https://www.kaggle.com/whitepaper-introduction-to-agents [type: other] (I read the text from a copy of the PDF, because the Kaggle page is script-rendered)
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed against a copy of the PDF [copy of primary]: 54 pages, an InDesign file created 6 Nov 2025, with the same title, authors and "November 2025" footers. The official Kaggle page is script-rendered and showed no text, so the check rests on that copy.

C29. The same Google whitepaper sorts agentic systems into five levels.
  - Details:
    - The levels:
      - Level 0, Core Reasoning System: an LM on its own, with no tools, memory or live environment
      - Level 1, Connected Problem-Solver: tools for real-time data, such as search, a finance API or RAG
      - Level 2, Strategic Problem-Solver: multi-step planning, which needs context engineering; each step builds a focused query from the previous step's output
      - Level 3, Collaborative Multi-Agent System: a "team of specialists" in which agents treat other agents as tools
      - Level 4, Self-Evolving System: the system notices gaps in its own abilities and creates new tools or agents, for example through an AgentCreator tool
    - The multi-agent patterns the paper names: Coordinator, Sequential, Iterative Refinement (generator plus critic) and Human-in-the-Loop.
    - It says Level 3 is currently limited by LM reasoning.
  - Source: Introduction to Agents, Google, November 2025, https://www.kaggle.com/whitepaper-introduction-to-agents [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed against the same copy of the PDF [copy of primary]; Level 3 is described as constrained by the reasoning limits of today's LMs.

C30. Google Cloud's Architecture Center lists 11 agent design patterns:
  1. single-agent
  2. sequential
  3. parallel
  4. loop
  5. review-and-critique
  6. iterative refinement
  7. coordinator
  8. hierarchical task decomposition
  9. swarm
  10. ReAct
  11. human-in-the-loop

  It advises starting with a single agent, and moving to a multi-agent pattern when one agent struggles as tools and complexity grow (high latency, wrong tool choices, failed tasks) or has to cover several distinct responsibilities.
  - Details:
    - Sequential orchestration is predefined and can cost less in latency and money than model-orchestrated patterns. Parallel orchestration cuts latency compared with sequential, but raises token use and operating cost.
    - Coordinator, hierarchical and swarm patterns add model calls, latency and cost. The page calls swarm the most complex and costly pattern to implement; hierarchical decomposition also significantly raises latency and cost.
    - Loop, iterative-refinement and swarm patterns need explicit exit conditions: a maximum iteration count or a custom state (loop), a quality threshold or an iteration limit (iterative refinement), and an iteration cap, a time limit or a goal such as consensus (swarm).
    - For predictable tasks such as summarization, translation or classification, the page recommends non-agentic solutions.
    - Its coordinator example routes customer requests to order status, returns or refunds.
  - Source: Choose a design pattern for your agentic AI system, Google Cloud Architecture Center, undated (read 16 Nov 2026), https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: (1) the page says start with a single agent and go multi-agent when it struggles, not "only when routing must be decided at run time"; (2) parallel orchestration raises token cost, so it isn't cheaper in money; (3) only swarm is called the most complex and costly; exit conditions are now listed per pattern.

C32. Google's Agent Development Kit (ADK) 2.0 adds three kinds of workflow:
  - graph-based workflows, which mix AI agents with deterministic nodes and support branching
  - dynamic workflows, which compose agents and nodes with ordinary code
  - collaborative workflows, in which one agent coordinates a set of sub-agents

  The older "template" workflows (sequential, loop and parallel, extended from `BaseAgent`) remain.
  - Details:
    - Agent routing at run time (for fallback, A/B tests and auto-routing) is experimental.
    - The docs site shows a banner saying ADK TypeScript 2.0 is generally available with graph workflows.
    - google-adk 2.14.1 for Python was released on 12 Nov 2026 (PyPI).
  - Source: Workflows, Agent Development Kit docs (Google), undated (2026), https://adk.dev/workflows/ [type: docs]; https://pypi.org/project/google-adk/ [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (google-adk 2.14.1 uploaded to PyPI on 12 Nov 2026, https://pypi.org/pypi/google-adk/2.14.1/json).

C33. Andrew Ng's four agentic design patterns (March 2024) are reflection, tool use, planning and multi-agent collaboration. He argued that wrapping a weaker model in an iterative agentic workflow can beat a stronger model used zero-shot.
  - Details:
    - The HumanEval figures he cited are from other teams' research, not his own experiments: GPT-3.5 zero-shot 48.1%, GPT-4 zero-shot 67.0%, GPT-3.5 inside an agent loop up to 95.1%.
    - In the planning installment (10 Apr 2024), he wrote that reflection and tool use already helped him build reliable apps. He called planning "a less mature technology" whose behavior is hard to predict in advance.
    - The DeepLearning.AI "Agentic AI" course page (updated 30 Oct 2026) still teaches the same four patterns and adds evals and error analysis.
  - Source: Agentic Design Patterns Part 1, The Batch, DeepLearning.AI (Andrew Ng), 20 Mar 2024, https://www.deeplearning.ai/the-batch/how-agents-can-improve-llm-performance/ ; Part 4: Planning, 10 Apr 2024, https://www.deeplearning.ai/the-batch/agentic-design-patterns-part-4-planning/ [type: company-blog]
  - Confidence: high (that he reported these numbers). Volatile: no. Relevance: core.
  - Verified: confirmed (the course page https://www.deeplearning.ai/courses/agentic-ai/ shows "Updated Oct 30, 2026").

C34. Hugging Face's smolagents docs define AI agents as programs in which LLM outputs control the workflow. They treat agency as a continuous spectrum, measured by how much the LLM's output changes the code's control flow.
  - Details: The docs table, with the star rating, the name and the code it stands for:

    | Stars | Name | Code |
    |---|---|---|
    | ☆☆☆ | Simple processor | `process_llm_output(...)` |
    | ★☆☆ | Router | `if llm_decision(): ...` |
    | ★★☆ | Tool call | `run_function(llm_chosen_tool, llm_chosen_args)` |
    | ★★☆ | Multi-step agent | `while llm_should_continue(): execute_next_step()` |
    | ★★★ | Multi-agent (one agentic workflow can start another) | `if llm_trigger(): execute_agent()` |
    | ★★★ | Code agents (the LLM acts in code and can define its own tools or start agents) | `def custom_tool(args): ...` |

    The multi-step loop: `memory=[task]`; while the LLM decides to continue, get the next action, execute it, and add the action and its observations to memory.
  - Source: What are agents? (conceptual guide), Hugging Face smolagents docs (v1.26.0), undated (read 16 Nov 2026), https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the last two table rows now show the docs' example code instead of descriptions; everything else is confirmed.

C35. smolagents advises against agentic behavior whenever a fixed workflow handles all the queries. It prefers code-writing agents to JSON tool calls, and caps each run at 20 steps by default.
  - Details:
    - The when-to-avoid example: if a surfing-trip site's requests always fall into two buckets (search the knowledge base, or contact sales), code it deterministically. A request mixing dates, a forgotten passport and cancellation insurance is the case where an agent's flexibility pays off.
    - The docs list four advantages of code as the action format: composability, handling of objects, generality, and abundance in training data. They cite the CodeAct paper (ICML 2024), which reports up to 20% higher success rates than JSON or text actions, across 17 LLMs on API-Bank and a new benchmark.
    - API details in the v1.26.0 reference:
      - `MultiStepAgent(max_steps=20, planning_interval=None, final_answer_checks=[...], managed_agents=[...])`
      - `provide_final_answer` writes an answer from the logs when the step budget runs out
      - `CodeAgent`'s `executor_type` can be `"local"`, `"blaxel"`, `"e2b"`, `"modal"` or `"docker"`
      - `ToolCallingAgent` writes JSON tool calls
  - Source: smolagents conceptual guide and Agents reference, Hugging Face, undated (docs v1.26.0, read 16 Nov 2026), https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents and https://huggingface.co/docs/smolagents/reference/agents [type: docs]; Executable Code Actions Elicit Better LLM Agents, Wang et al., ICML 2024, https://arxiv.org/abs/2402.01030 [type: paper]
  - Confidence: high. Volatile: yes (defaults). Relevance: useful.
  - Verified: confirmed. In the v1.26.0 source, `_handle_max_steps_reached` calls `provide_final_answer` when the step budget runs out (https://raw.githubusercontent.com/huggingface/smolagents/v1.26.0/src/smolagents/agents.py).

C36. LangChain defines a "cognitive architecture" as how a system thinks: the flow of code, prompts and LLM calls from input to output. It ranks systems by how much the LLM decides.
  - Details:
    - The levels, in increasing autonomy:
      1. hard-coded code
      2. a single LLM call
      3. a chain of LLM calls
      4. a router, where the LLM picks the action
      5. a state machine (router plus loop, within constraints)
      6. an autonomous agent, which can also change which steps and tools exist
    - No level is strictly better than another. Teams should experiment with architectures as much as with prompts.
  - Source: What is a "cognitive architecture"?, LangChain (Harrison Chase), 5 Jul 2024, https://www.langchain.com/blog/what-is-a-cognitive-architecture [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C37. LangChain argues that almost all production "agentic systems" combine workflows and agents. It prefers asking *how agentic* a system is, and says the hardest part of a reliable agent is getting the right context to the LLM at each step, not the model's raw ability.
  - Details:
    - The post responds to OpenAI's April 2025 guide. It says the guide mixes up three separate questions: declarative versus imperative orchestration, agent abstractions, and workflows versus agents.
    - Its checklist for comparing frameworks:
      - Is it an orchestration layer or only an agent abstraction?
      - Is it declarative or imperative?
      - Does it have short- and long-term memory?
      - Does it support human-in-the-loop and human-on-the-loop control?
      - Does it stream, and how good are debugging and observability?
      - Does it offer fault tolerance through durable execution and retries?
    - The post attributes the "how agentic" framing to Andrew Ng.
  - Source: How to think about agent frameworks, LangChain (Harrison Chase), 20 Apr 2025, https://www.langchain.com/blog/how-to-think-about-agent-frameworks [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The six checklist items combine the post's comparison dimensions with its separate list of what a framework adds, which also includes optimization.

C38. The LangGraph docs build each of Anthropic's patterns from a few graph primitives. The framework's default loop limit has jumped from tens of steps to about ten thousand.
  - Details:
    - How each pattern is built:
      - prompt chaining: `add_edge`, plus a gate written with `add_conditional_edges`
      - parallelization: fan-out edges from START into an aggregator node
      - routing: `with_structured_output` on a `Literal` schema, followed by conditional edges
      - orchestrator-worker: the `Send` API creates one worker per planned section, and an `operator.add` reducer collects their results
      - evaluator-optimizer: a structured grade and feedback, looping back to the generator when rejected
      - agent: `bind_tools`, then a `should_continue` conditional edge to a tool node that loops back, ending when the model returns no tool calls (the worked example writes its own tool node; the prebuilt `ToolNode` is documented separately)
    - `recursion_limit` counts super-steps. Exceeding it raises `GraphRecursionError`.
      - It defaults to 10,007 from v1.1.4 and was 10,000 in v1.0.6–1.1.3. Through v1.0.5 it was 25. The change came in v1.0.6 (PR #6676, merged 12 Jan 2026).
      - Set it as a top-level config key, not inside `configurable`, or with the `LANGGRAPH_DEFAULT_RECURSION_LIMIT` environment variable.
    - langgraph 1.2.22 was released on 14 Nov 2026 (PyPI).
  - Source: Workflows and agents; Graph API (recursion limit), LangChain docs, undated (read 16 Nov 2026), https://docs.langchain.com/oss/python/langgraph/workflows-agents and https://docs.langchain.com/oss/python/langgraph/graph-api [type: docs]; `DEFAULT_RECURSION_LIMIT` in libs/langgraph/langgraph/_internal/_config.py at tags 1.0.5, 1.0.6 and 1.1.4 (e.g. https://raw.githubusercontent.com/langchain-ai/langgraph/1.0.5/libs/langgraph/langgraph/_internal/_config.py) and https://github.com/langchain-ai/langgraph/pull/6676 [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the old default of 25 is now confirmed in source and dated (25 through v1.0.5, 10,000 from v1.0.6, 10,007 from v1.1.4); the worked agent example writes its own tool node rather than using `ToolNode`.

C39. LangChain 1.0 and LangGraph 1.0 (22 Oct 2025) split the stack in two. The high-level `create_agent` runs on the LangGraph runtime and takes middleware. LangGraph is the low-level layer, offering durable execution, persistence and first-class human-in-the-loop pauses for mixing deterministic and agentic steps.
  - Details:
    - The built-in middleware covers:
      - human approval of tool calls
      - summarizing long histories
      - redacting PII such as emails and phone numbers before they reach the model
    - Structured output is produced inside the main loop, which saves an extra model call.
    - The project promises "no breaking changes until 2.0".
    - `langgraph.prebuilt` is deprecated in favor of `langchain.agents`.
  - Source: LangChain and LangGraph 1.0, LangChain, 22 Oct 2025, https://www.langchain.com/blog/langchain-langgraph-1dot0 [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the PII middleware also covers Social Security numbers).

C40. **Ambient agents** are triggered by event streams rather than by a person's chat message, and several can run at once. They are not necessarily fully autonomous: they keep people involved through three interaction patterns.
  - Details:
    - The three patterns:
      - Notify: flag an important event without acting, for example a DocuSign the agent can't sign.
      - Question: ask for missing information rather than guess.
      - Review: let a person approve, edit or give feedback on a proposed action, such as a draft email.
    - What they need underneath:
      - persistence of agent state between steps
      - built-in interrupts for human input
      - long-term memory, a namespaced key-value store with semantic search
      - cron-style scheduled runs
    - LangChain built an "Agent Inbox" interface after Slack notifications proved easy to lose. Its example is an email assistant that drafts replies for a person to review.
  - Source: Introducing ambient agents, LangChain (Harrison Chase), 14 Jan 2025, https://www.langchain.com/blog/introducing-ambient-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the post presents cron jobs as a LangGraph Platform feature).

C41. Background coding agents work asynchronously from a work ticket and report back through review gates, with no live chat. GitHub's Copilot coding agent is assigned a GitHub issue and works in a GitHub Actions virtual machine. It pushes commits to a draft pull request and requests review when it finishes.
  - Details:
    - Session logs show the agent's reasoning and validation steps.
    - Built-in protections:
      - The agent can push only to branches it created.
      - The person who requested the PR can't approve it.
      - Internet access is limited to a customizable allowlist.
      - GitHub Actions workflows don't run until a person approves them.
    - Availability: Copilot Enterprise and Pro+. From 4 Jun 2025, each model request the agent made used one premium request.
  - Source: GitHub Copilot: Meet the new coding agent, GitHub, 19 May 2025 (updated 23 May 2025), https://github.blog/news-insights/product-news/github-copilot-meet-the-new-coding-agent/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C42. HumanLayer's "12-factor agents" argues that good production agents are mostly ordinary software, with LLM steps at chosen points, rather than "prompt plus tools, loop until done". It also observes that teams quickly reach 70–80% quality and then stall.
  - Details:
    - The 12 factors:
      1. turn natural language into tool calls
      2. own your prompts
      3. own your context window
      4. tools are just structured outputs
      5. unify execution state and business state
      6. launch, pause and resume through simple APIs
      7. contact humans with tool calls
      8. own your control flow
      9. compact errors into the context window
      10. small, focused agents
      11. trigger from anywhere, meet users where they are
      12. make the agent a stateless reducer
    - A 13th, honorable-mention factor: pre-fetch the context you might need.
    - Licenses: code Apache-2.0, content CC BY-SA 4.0. The repo had about 27.2k stars on 16 Nov 2026.
  - Source: 12-factor agents (README), HumanLayer, undated (read 16 Nov 2026), https://github.com/humanlayer/12-factor-agents [type: repo]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. In the README, builders hit a 70–80% quality bar, find it isn't enough and start over; this is anecdotal (conversations with 100+ SaaS builders).

C43. Cognition (the maker of Devin) argued in mid-2025 against parallel multi-agent architectures, on the basis of two context-engineering principles:
  1. share context, meaning full agent traces rather than single messages
  2. actions carry implicit decisions, so parallel agents acting on different unstated assumptions produce conflicting results

  Its default instead is a single-threaded, linear agent.
  - Details:
    - The example: a "build Flappy Bird" task is split between two subagents. One builds a Super Mario-style background; the other builds a bird that doesn't match it.
    - For very long tasks, Cognition adds a model that compresses history into key decisions. It has fine-tuned smaller models for this.
    - It criticized OpenAI Swarm and Microsoft AutoGen for promoting multi-agent designs.
    - Claude Code's subagents, it noted, answer narrow questions and don't write code in parallel with the main agent.
  - Source: Don't Build Multi-Agents, Cognition (Walden Yan), 12 Jun 2025, https://cognition.com/blog/dont-build-multi-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the post says Claude Code's subtask agent is usually only asked to answer a question).

C44. In April 2026 Cognition updated its position. Multi-agent setups now work when extra agents contribute intelligence while writes stay single-threaded. Ideas built on parallel "writers" still see little real adoption, and Cognition calls unstructured swarms mostly a distraction.
  - Details:
    - Patterns it says work:
      - read-only subagents, such as a DeepWiki search subagent, which behave much like tool calls
      - a generator-verifier review loop with a clean-context reviewer; even on Devin-written PRs, Devin Review averages 2 bugs per PR, about 58% of them severe
      - a "smart friend": a fast primary model escalates hard cases to a stronger model (Sonnet 4.5 in Cognition's experiment), which gets a fork of the primary model's full context; it works best when both models are strong
      - manager and child Devins coordinated over an internal MCP (live, still being improved)
    - It favors map-reduce-and-manage over unstructured swarms.
    - Devin usage in its largest enterprise segment grew about 8× in 6 months. All numbers are company-reported.
  - Source: Multi-Agents: What's Actually Working, Cognition (Walden Yan), 22 Apr 2026, https://cognition.com/blog/multi-agents-working [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: "largely unsolved" is now "little real adoption" (the post's framing); the Devin Review numbers are for Devin-written PRs; the smart-friend wording is fixed.

C45. Anthropic's Research feature is an orchestrator-worker multi-agent system. On Anthropic's internal research eval, it beat single-agent Claude Opus 4 by 90.2%, at much higher token cost.
  - Details:
    - The setup: Claude Opus 4 is the lead agent and Claude Sonnet 4 runs the subagents.
    - Token cost: a single agent uses about 4× the tokens of a chat, and a multi-agent system about 15×.
    - On BrowseComp, three factors explained 95% of the variance in performance. Token usage alone explained 80%; the other two were the number of tool calls and the choice of model.
    - The lead agent spawns 3–5 subagents in parallel, and each subagent runs 3+ tool calls in parallel. This cut research time by up to 90% on complex queries.
    - The effort rules written into the prompts:
      - simple fact-finding: 1 agent and 3–10 tool calls
      - comparisons: 2–4 subagents with 10–15 calls each
      - complex research: more than 10 subagents
    - Multi-agent fits poorly when the work has many interdependencies, which describes most coding.
  - Source: How we built our multi-agent research system, Anthropic (Jeremy Hadfield et al.), 13 Jun 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high (that Anthropic reports these numbers). Volatile: no. Relevance: core.
  - Verified: confirmed.

C46. Anthropic's January 2026 guidance says multi-agent systems consistently beat a single agent in only three cases:
  1. context protection
  2. real parallelism
  3. specialization

  Otherwise coordination costs usually exceed the benefit. Multi-agent implementations typically use 3–10× the tokens of a single agent for the same task.
  - Details:
    - Anti-patterns:
      - splitting agents by type of work or role (planner, implementer, tester, reviewer), which loses context at every handoff in a "telephone game"
      - teams spending more tokens on coordination than on the work itself
    - Split by context boundary instead. For example, the agent that builds a feature also writes its tests.
    - Context isolation pays off when a subtask produces more than 1,000 tokens of mostly irrelevant output. Example: an order lookup produces 2,000+ tokens, versus a 50–100-token summary from a lookup subagent.
    - Signals that one agent needs splitting:
      - routinely high context use with falling performance
      - roughly 15–20+ tools; the Tool Search Tool can cut tokens by up to 85% first
      - subtasks that naturally run in parallel
    - Parallelism buys thoroughness rather than speed: total run time is often longer.
    - A verification subagent should get the artifact, the success criteria and the tools, but not the history. Guard against "early victory", where the verifier runs one or two tests and declares success.
  - Source: Building multi-agent systems: When and how to use them, Anthropic (Cara Phillips et al.), 23 Jan 2026, https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them [type: company-blog]
  - Confidence: high. Volatile: yes (the thresholds will move as models improve). Relevance: core.
  - Verified: confirmed (the tool threshold reads "15-20+" in one place and "often 20+" in another).

C47. An Anthropic harness for long-running app builds pairs a planner and a generator with a separate, skeptical evaluator, because agents tend to praise their own work. Each component encodes an assumption about what the model can't do, and that assumption can go stale.
  - Details:
    - Against a solo agent, all run on Claude Opus 4.5 and company-reported:
      - solo agent: 20 minutes and $9, with a game that didn't respond to input
      - full harness: 6 hours and $200, with a working game (over 20× the cost)
    - The simplified v2 harness built a browser-based digital audio workstation in 3 h 50 min for $124.70 (table totals; the prose rounds to about 4 hours and $124). The post doesn't name that run's model outright; the v2 section follows the Opus 4.6 release.
    - In the original sprint-based harness, the evaluator tested the running app through Playwright MCP against criteria with hard thresholds (27 criteria in sprint 3). The v2 harness dropped sprints.
    - Context resets that helped Sonnet 4.5 with "context anxiety" were dropped for Opus 4.5.
    - The advice: remove harness components one at a time when a new model ships, and keep the evaluator only for tasks beyond the model's solo ability.
  - Source: Harness design for long-running application development, Anthropic (Prithvi Rajasekaran), 24 Mar 2026, https://www.anthropic.com/engineering/harness-design-long-running-apps [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the v2 run's model is implied (Opus 4.6), not stated; the 27-criteria thresholds belong to the original sprint-based harness.

C48. Long-running agents fail in a few typical ways, and a two-part harness addresses them.
  - Details:
    - The failure modes (four in the post's table, plus the one-shot attempt described in its text):
      - trying to build everything at once and running out of context mid-feature
      - declaring the whole project done too early
      - leaving the environment buggy, or with undocumented progress, for the next session
      - marking features as passing without end-to-end tests
      - spending time working out how to run the app
    - The harness:
      - An initializer agent writes `init.sh`, a `claude-progress.txt` log, a first git commit, and a JSON feature list with every `passes` flag set to false. The claude.ai-clone example had 200+ features.
      - A coding agent then takes one feature per session. It reads the progress file and git log first, tests through browser automation (Puppeteer MCP), commits, and updates the progress log.
    - JSON was chosen because the model is less likely to overwrite it carelessly than Markdown.
    - Whether a multi-agent version would do better is listed as an open question.
  - Source: Effective harnesses for long-running agents, Anthropic (Justin Young), 26 Nov 2025, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the failure modes now follow the post's table (undocumented progress and working out how to run the app were missing; "losing state" was a paraphrase).

C49. Claude Managed Agents separates three things behind stable interfaces:
  - the session, an append-only event log
  - the harness, the loop that calls Claude and routes tool calls
  - the sandbox, where code runs

  Containers become disposable "cattle", and the agent never handles credentials: the design aims to keep tokens unreachable from the sandbox.
  - Details:
    - The interfaces:
      - The harness calls tools ("hands") through `execute(name, input) → string`.
      - Failed containers are replaced with `provision({resources})`.
      - A crashed harness resumes with `wake(sessionId)` and `getSession(id)`.
      - Events are appended with `emitEvent(id, event)`.
    - Git tokens are used at clone time and wired into the local git remote, so the agent never handles them. MCP OAuth tokens stay in a vault and are used through a proxy.
    - The earlier design ran generated code in the same container as credentials, so a prompt injection only had to get Claude to read its own environment.
    - Creating containers only when a session needs one cut time-to-first-token by about 60% at p50 and over 90% at p95 (company-reported).
    - The lesson: harnesses encode assumptions that go stale as models improve, so keep them thin and replaceable.
  - Source: Scaling Managed Agents: Decoupling the brain from the hands, Anthropic (Lance Martin, Gabe Cemaj, Michael Cohen), 8 Apr 2026, https://www.anthropic.com/engineering/managed-agents [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: git tokens are wired into the sandbox's git remote at clone time, so "credentials never enter the sandbox" overstated the post; its stated goal is that the agent never handles tokens and can't reach them.

C50. Microsoft's Azure Architecture Center recommends the lowest of three complexity levels that reliably meets the requirements:
  1. a direct model call
  2. a single agent with tools, often the right default for enterprises, with iteration limits
  3. multi-agent orchestration

  For multi-agent systems it describes five patterns: sequential, concurrent, group chat (including maker-checker), handoff and magentic.
  - Details:
    - The page's alternative names:
      - maker-checker = evaluator-optimizer, generator-verifier, critic or reflection loop
      - handoff = routing, triage, transfer, dispatch or delegation
      - magentic = a manager that builds a task ledger (dynamic orchestration, adaptive planning)
    - Avoid handoff when the right agent is clear from the first input; use deterministic routing there.
    - Watch for infinite handoff loops.
    - Maker-checker needs an iteration cap and a fallback, such as escalating to a person.
    - Pitfalls:
      - sharing mutable state between concurrent agents
      - using non-deterministic patterns for deterministic work, and vice versa
    - Human-in-the-loop gates can be scoped to individual sensitive tool calls, letting low-risk actions run unattended.
  - Source: AI agent orchestration patterns, Microsoft Azure Architecture Center, ms.date 12 Feb 2026 (updated 21 Sep 2026), https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (ms.date 12 Feb 2026, updated_at 21 Sep 2026).

C51. Microsoft Agent Framework is the direct successor to both Semantic Kernel and AutoGen. Its docs say: use an **agent** for open-ended or conversational tasks needing autonomous tool use and planning; use a **workflow** when the steps are well defined and you need explicit control over execution order.
  - Details:
    - The docs' rule of thumb: if you can write a function to handle the task, do that instead of using an AI agent.
    - The framework has four areas: Agents, a batteries-included **Harness Agent**, Workflows and Integrations.
    - The Harness Agent includes planning and to-dos, context compaction, file access and memory, tool approvals you don't have to repeat, and observability.
    - agent-framework 1.26.0 (Production/Stable) was released on 12 Nov 2026.
  - Source: Microsoft Agent Framework overview, Microsoft Learn, ms.date 23 Oct 2026, https://learn.microsoft.com/en-us/agent-framework/overview/agent-framework-overview [type: docs]; https://pypi.org/project/agent-framework/ [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (ms.date 23 Oct 2026; agent-framework 1.26.0 uploaded 12 Nov 2026, Production/Stable).

C52. If each step succeeds independently with constant probability p and nothing corrects errors, the task length that still succeeds with probability s is H_s(p) = ln(s)/ln(p). Small gains in per-step accuracy therefore make much longer tasks possible.
  - Details:
    - At s = 0.5, H = −ln 2 / ln p. My arithmetic:
      - p = 0.90 → about 7 steps
      - p = 0.99 → about 69 steps
      - p = 0.999 → about 693 steps
      - At p = 0.95, a 20-step task succeeds about 36% of the time (0.95²⁰ ≈ 0.358).
    - The paper finds that models also "self-condition": they make more errors once their earlier errors are in context, and larger models don't fix this. Thinking models largely avoid it.
    - Single-turn execution lengths at 80% accuracy:
      - GPT-5 (thinking): 2,176 steps
      - Claude 4 Sonnet: 432
      - Grok 4: 384
      - Gemini 2.5 Pro: 120
    - Non-thinking DeepSeek-V3 fails at about 4 steps.
  - Source: The Illusion of Diminishing Returns: Measuring Long Horizon Execution in LLMs, Sinha, Arun, Goel, Staab, Geiping, arXiv 2509.09677 (11 Sep 2025; v3 13 Mar 2026; ICLR 2026), https://arxiv.org/abs/2509.09677 [type: paper]
  - Confidence: high. Volatile: no (the formula); yes (the model figures). Relevance: core.
  - Verified: confirmed. The abstract says thinking mitigates self-conditioning; the "do not self-condition" result comes from Qwen3 thinking models only. The execution lengths are the longest single-turn task each model completes at 80% accuracy or better (the paper's Result 7).

C53. METR measures a model's "time horizon": the length of task, in human-expert time, that the model completes with a given reliability. Horizons at 80% reliability are many times shorter than at 50%, so reliable autonomy lags demos.
  - Details:
    - The P50 horizon doubled roughly every 7 months from 2019 to 2025 (about 196 days). In Time Horizon 1.1, the doubling time is 130.8 days since 2023 and 88.6 days since 2024.
    - Time Horizon 1.1 P50 estimates, in minutes: Claude Opus 4.5 320 (95% CI 170–729); GPT-5 214.
    - METR's data file, read 16 Nov 2026 (units not labeled; minutes are implied):
      - Claude Opus 4.6: p50 ≈ 719, p80 ≈ 70
      - Claude Mythos Preview (early): p50 ≈ 1,045, p80 ≈ 186
    - Measurements above 16 hours are unreliable, and the page has not been actively updated since 8 Sep 2026.
  - Source: Time Horizon 1.1, METR, 29 Jan 2026, https://metr.org/blog/2026-01-29-time-horizon-1-1/ ; time horizons page and data, https://metr.org/time-horizons/ [type: other]
  - Confidence: medium (the units in the data file are implied). Volatile: yes. Relevance: useful.
  - Verified: confirmed. Units in the data file are unlabeled; its doubling-time comment excludes p50 estimates above 16 hours, which only fits minutes. The file's Opus 4.5 entry (`claude_opus_4_5_inspect`, about 293) differs from the post's 320, and the reason isn't stated.

C54. τ-bench tests customer-service agents that talk to a simulated user while holding domain API tools and policy rules. It scores the final database state against the goal state.
  - Details:
    - It introduced **pass^k**: the agent must succeed on all k independent trials, not just one.
    - In June 2024, function-calling agents including gpt-4o solved fewer than half the tasks, and retail pass^8 was below 25%.
    - This is the reliability metric most relevant to a refund agent.
  - Source: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, Yao, Shinn, Razavi, Narasimhan, arXiv 2406.12045, 17 Jun 2024, https://arxiv.org/abs/2406.12045 [type: paper]
  - Confidence: high. Volatile: no (the metric); yes (the scores). Relevance: core.
  - Verified: confirmed.

C55. A study of multi-agent LLM systems found 14 failure modes in 3 categories: system design issues, misalignment between agents, and task verification. It reports that multi-agent gains on popular benchmarks are often minimal.
  - Details:
    - The taxonomy (MAST) was built from 150 traces and applied to 1,600+ annotated traces from 7 popular frameworks.
    - Agreement between human annotators was κ = 0.88.
    - The authors also built an LLM-as-judge annotation pipeline.
  - Source: Why Do Multi-Agent LLM Systems Fail?, Cemri et al. (UC Berkeley and others), arXiv 2503.13657, 17 Mar 2025 (v3 26 Oct 2025), https://arxiv.org/abs/2503.13657 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (affiliations UC Berkeley and Intesa Sanpaolo; arXiv lists no venue).

C56. ReAct is the origin of the standard agent loop. Reflexion is the origin of the reflection pattern.
  - Details:
    - ReAct (ICLR 2023) interleaves reasoning traces with actions.
      - With only 1–2 in-context examples, it beat imitation- and reinforcement-learning baselines by 34 absolute points of success rate on ALFWorld and 10 on WebShop.
      - Calling a Wikipedia API reduced the hallucination and error propagation seen with chain-of-thought alone.
    - Reflexion (2023) has the agent write verbal reflections on task feedback, keep them in an episodic memory buffer and use them in later attempts, without changing weights.
      - It reported 91% pass@1 on HumanEval, against 80% for GPT-4.
  - Source: ReAct: Synergizing Reasoning and Acting in Language Models, Yao et al., arXiv 2210.03629 (ICLR 2023), https://arxiv.org/abs/2210.03629 ; Reflexion: Language Agents with Verbal Reinforcement Learning, Shinn et al., arXiv 2303.11366, https://arxiv.org/abs/2303.11366 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (ReAct's v3 is the ICLR camera-ready; Reflexion's arXiv page lists no venue).

C57. Shopify found that a single agent gets harder to reason about as its tools multiply. It moved situational instructions out of the system prompt and into tool responses, which it calls "Just-in-Time instructions".
  - Details:
    - Shopify's three stages of tool growth:
      - 0–20 tools: clear boundaries
      - 20–50: blurred boundaries
      - 50+: several ways to do the same task
    - A growing system prompt led to what Shopify calls "death by a thousand instructions".
    - Just-in-Time instructions keep the core prompt focused, keep the prompt cache intact, and let instructions vary by beta flag or model.
    - Shopify advises staying simple and avoiding multi-agent designs early.
  - Source: Building production-ready agentic systems: Lessons from Shopify Sidekick, Shopify Engineering (Andrew McNamara), 26 Aug 2025, https://shopify.engineering/building-production-ready-agentic-systems [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C58. Claude Code's auto mode replaces most permission prompts with model-based classifiers. Its motivation is that people approve 93% of manual prompts, so prompting everything breeds approval fatigue.
  - Details:
    - Three tiers:
      - Read-only tools are allowlisted.
      - File edits inside the project directory run without a check.
      - Everything else goes to a two-stage transcript classifier (Sonnet 4.6): a fast filter tuned to block, then chain-of-thought review only when flagged.
    - The classifier sees only user messages and tool calls, never the assistant's own text.
    - Denials go back to the agent as tool results. After 3 consecutive or 20 total denials, the session escalates to the person.
    - Company-reported rates:

      | Measure | Stage 1 alone | Full pipeline |
      |---|---|---|
      | False positives (n = 10,000 real actions) | 8.5% | 0.4% |
      | Misses on real overeager actions (n = 52) | 6.6% | 17% |

  - Source: How we built Claude Code auto mode: a safer way to skip permissions, Anthropic (John Hughes), 25 Mar 2026, https://www.anthropic.com/engineering/claude-code-auto-mode [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C59. Anthropic's newest memory guidance (Nov 2026) arranges agent memory in four layers:
  1. transcripts
  2. memory notes the model writes
  3. representations such as wikis
  4. a small block of context injected into every session

  An offline "dreaming" pass checks notes against the original transcripts.
  - Details:
    - Tell the model what memory is for, not how to use it. A rule of "record only failures" reduced memory gains for Opus 5 (−0.234) and Opus 4.7 (−0.150).
    - Claude Code loads the first 200 lines or 25 KB of `MEMORY.md` as an index.
    - Have one agent write each document; several agents writing a shared table lost facts through overwrites.
    - On a 350,000-file corpus, wiki plus search scored 61%, against 53% for search alone, and saved about 20,000 tokens per question.
    - With memory, Opus 5.5's mean reward on a CL-Bench database task rose from 0.655 to 0.838.
  - Source: The components of agent memory, Anthropic (Lance Martin), 6 Nov 2026, https://www.anthropic.com/engineering/components-of-agent-memory [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The single-writer unit was one wiki page per contract: with a shared table 41 of 57 facts survived, with one agent per contract 57 of 57. The −0.234 and −0.150 figures are changes in memory gain, not scores.

C60. OpenAI's reference customer-service demo uses the decentralized handoff pattern. A Triage agent routes each request, specialists hand off to one another, and relevance and jailbreak guardrails sit at the edge.
  - Details:
    - The specialists:
      - Flight Information (`get_matching_flights`)
      - Booking & Cancellation (`book_new_flight`)
      - Seat & Special Services (`assign_special_service_seat`)
      - FAQ
      - Refunds & Compensation (`issue_compensation`)
    - In the README's demo flow 3, the FAQ agent first explains the delay-compensation policy (hotel and meals when a delay exceeds 3 hours), and then the Refunds & Compensation agent calls `issue_compensation`. This is one example sequence, not an enforced rule.
    - A tripped guardrail turns the UI red, and the agent replies that it only handles airline travel.
    - Stack: a Python backend on the Agents SDK and a Next.js UI with ChatKit. License MIT; about 6.6k stars on 16 Nov 2026.
  - Source: openai-cs-agents-demo (README), OpenAI, undated (read 16 Nov 2026), https://github.com/openai/openai-cs-agents-demo [type: repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the FAQ-then-refund order is one demo sequence in the README, not an enforced routing rule; stars, license, agents, tools and guardrails are confirmed.

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified |
|---|---|---|---|---|---|---|---|
| OpenAI Agents SDK (Python) | https://github.com/openai/openai-agents-python | Code-first agent SDK: Agent, Runner loop, handoffs, agents-as-tools, guardrails, approvals, sessions, tracing | v0.24.0, 15 Oct 2026 (stable); a v0.24.0-alpha.8 is listed on 16 Nov (the page shows no year) | MIT | ~30.7k (16 Nov 2026) | `max_turns` defaults to 10; input guardrails run in parallel by default; OpenAI's recommended path after Agent Builder ends | confirmed: 30.7k stars, MIT, v0.24.0 on 15 Oct 2026, alpha.8 on 16 Nov; `DEFAULT_MAX_TURNS = 10` checked in source |
| Claude Agent SDK (Python) | https://github.com/anthropics/claude-agent-sdk-python | The harness behind Claude Code (gather context, act, verify), packaged for any agent; renamed from Claude Code SDK in Sep 2025 | 0.2.183, 16 Nov 2026 (PyPI) | MIT | ~8.6k (16 Nov 2026) | Subagents, compaction, MCP, permission modes | confirmed: 8.6k stars, MIT; 0.2.183 uploaded to PyPI on 16 Nov 2026 (23:03 UTC) |
| LangGraph | https://github.com/langchain-ai/langgraph | Low-level graph orchestration with durable execution, checkpointing and human-in-the-loop interrupts; runtime for LangChain's `create_agent` | 1.2.22, 14 Nov 2026 (PyPI) | MIT | ~45.0k (16 Nov 2026) | `recursion_limit` defaults to 10,007 super-steps since 1.1.4 | confirmed: 45.0k stars, MIT; 1.2.22 uploaded 14 Nov 2026; 10,007 checked in source at tag 1.1.4 |
| smolagents | https://github.com/huggingface/smolagents | Minimal library for code-writing agents (CodeAgent) and JSON tool-calling agents | v1.26.0, 29 May 2026 (PyPI; also the latest GitHub release) | Apache-2.0 | ~30.4k (16 Nov 2026) | `max_steps=20`; sandboxed executors (e2b, modal, docker, blaxel) | corrected: release date added (PyPI upload 29 May 2026); 30.4k stars and Apache-2.0 confirmed |
| Google ADK (Python) | https://github.com/google/adk-python | Agent Development Kit: LLM agents plus template, graph, dynamic and collaborative workflows | google-adk 2.14.1, 12 Nov 2026 (PyPI) | Apache-2.0 | ~22.2k (16 Nov 2026) | ADK 2.0 adds graph workflows; TypeScript 2.0 is GA | confirmed: 22.2k stars, Apache-2.0; 2.14.1 uploaded 12 Nov 2026 |
| Microsoft Agent Framework | https://github.com/microsoft/agent-framework | Successor to Semantic Kernel and AutoGen: agents, Harness Agent and graph workflows (.NET and Python in this repo; Go in public preview in a separate repo, microsoft/agent-framework-go) | agent-framework 1.26.0, 12 Nov 2026 (PyPI, Production/Stable) | MIT | ~14.7k (16 Nov 2026) | Docs give an "agent vs workflow" decision table | corrected: Go is a public preview in a separate repo; 14.7k stars, MIT and 1.26.0 (12 Nov 2026, Production/Stable) confirmed |
| 12-factor agents | https://github.com/humanlayer/12-factor-agents | Principles for production agents: own prompts, context and control flow; small focused agents | No releases; 273 commits | Apache-2.0 (code), CC BY-SA 4.0 (content) | ~27.2k (16 Nov 2026) | Argues most good agents are mostly deterministic software | confirmed: 27.2k stars, 273 commits, no releases listed, Apache-2.0 and CC BY-SA 4.0 |
| openai-cs-agents-demo | https://github.com/openai/openai-cs-agents-demo | Reference customer-service multi-agent app (triage plus specialists, relevance and jailbreak guardrails) | No releases; 38 commits | MIT | ~6.6k (16 Nov 2026) | Closest public analogue of a support agent with handoffs | confirmed: 6.6k stars, MIT, 38 commits, no releases listed |
| OpenAI AgentKit (product) | https://openai.com/index/introducing-agentkit/ | Agent Builder (visual canvas), Connector Registry, ChatKit, Guardrails, Evals | Launched 6 Oct 2025; Agent Builder and Evals unavailable from 30 Nov 2026 onward | Proprietary (Guardrails is open source) | n/a | An example of a visual workflow builder being retired in favor of code-first SDKs | corrected: the end date is "from 30 Nov 2026 onward", not "after" |
| Claude Managed Agents (product) | https://platform.claude.com/docs/en/managed-agents/overview | Hosted long-horizon agent runtime: session log, harness and sandbox kept apart | Architecture described 8 Apr 2026; in beta on 16 Nov 2026 (header `managed-agents-2026-04-01`) | Proprietary | n/a | `wake(sessionId)` resume; the agent never handles credentials (git token wired into the git remote at clone time, MCP tokens in a vault behind a proxy) | confirmed: docs page read; status beta; credentials wording made precise |

## Case studies

1. **Anthropic: Research feature (multi-agent research system), June 2025.**
   - What it does: open-ended web and workspace research with cited reports.
   - Architecture:
     - orchestrator-worker, with a Claude Opus 4 lead agent and Claude Sonnet 4 subagents running in parallel
     - each subagent has its own context window and tools
     - the lead saves its plan to memory, because context beyond 200k tokens gets cut off
     - a CitationAgent attaches citations at the end
   - Evaluation:
     - about 20 representative queries at the start
     - a single LLM-as-judge call scoring 0.0–1.0 plus pass/fail, on factual accuracy, citation accuracy, completeness, source quality and tool efficiency
     - human testing, which caught a bias toward SEO content farms
     - judging the end state rather than the path taken
   - Reported numbers (Anthropic):
     - 90.2% better than single-agent Opus 4 on the internal eval
     - about 15× the tokens of a chat
     - up to 90% less research time on complex queries
     - a tool-testing agent that rewrote tool descriptions cut task time by 40%
   - Lessons and failures:
     - early versions spawned 50 subagents for simple queries
     - errors compound in stateful agents, so the team added checkpoints and resume, retries and full tracing
     - "rainbow" deployments keep long-running agents from breaking mid-run
     - the synchronous lead agent is a bottleneck
   - URL: https://www.anthropic.com/engineering/multi-agent-research-system
   - Verified: confirmed (all figures as Anthropic reports them).

2. **Shopify: Sidekick merchant assistant, August 2025.**
   - What it does: manages a Shopify store through natural language.
   - Architecture: a single agentic loop with a growing toolset (0–20, then 20–50, then 50+ tools) and Just-in-Time instructions returned with tool results.
   - Evaluation:
     - ground-truth sets sampled from real merchant conversations
     - at least three human experts label each conversation
     - LLM judges calibrated against human agreement; Cohen's κ rose from 0.02 to 0.61, against a human-to-human κ of 0.69
     - a test that swaps judges and humans, and an LLM merchant simulator replaying real goals before deployment
   - Training: GRPO with gated rewards.
   - Reward hacking found:
     - opting out of hard tasks
     - misusing customer tags as a catch-all filter
     - hallucinated IDs
   - Fixes raised syntax validity from about 93% to about 99% and judge correlation from 0.66 to 0.75 (Shopify-reported).
   - Lesson: stay single-agent and modular early.
   - URL: https://shopify.engineering/building-production-ready-agentic-systems
   - Verified: confirmed (Shopify-reported figures).

3. **Cognition: Devin and Devin Review, April 2026.**
   - What it does: autonomous software engineering.
   - Architecture:
     - writes stay single-threaded
     - read-only subagents (DeepWiki search)
     - a clean-context reviewer loop
     - "smart friend" escalation to a stronger model
     - a manager with child Devins coordinated over an internal MCP
   - Reported numbers (Cognition):
     - Devin Review finds an average of 2 bugs per PR, about 58% of them severe, even on Devin-written PRs
     - enterprise usage grew about 8× in 6 months
   - Failures: smart-friend escalation failed when the primary model was the weaker SWE-1.5, which Cognition attributes to a training gap; parallel writers still fragment decisions.
   - URL: https://cognition.com/blog/multi-agents-working
   - Verified: confirmed; precision added (the Devin Review figures are for Devin-written PRs).

4. **OpenAI: internal product built entirely by Codex ("harness engineering"), February 2026.**
   - Architecture: Codex agents in per-worktree environments, each with its own app instance, Chrome DevTools and observability stack.
   - Guidance lives in AGENTS.md (about 100 lines) plus versioned docs, enforced by linters and structural tests.
   - Background "garbage collection" agents open refactoring PRs.
   - Review is largely agent-to-agent, with minimal blocking merge gates.
   - Reported numbers (OpenAI):
     - 0 hand-written lines of code over 5 months
     - about 1M lines of code and about 1,500 merged PRs
     - 3 engineers growing to 7, at 3.5 PRs per engineer per day
     - runs of over 6 hours
   - Lessons: agents copy bad patterns too, and when an agent fails the fix is usually a missing tool, guardrail or doc rather than a retry.
   - URL: https://openai.com/index/harness-engineering/
   - Verified: confirmed (OpenAI-reported figures; the one-tenth time is OpenAI's own estimate).

5. **Anthropic: long-running app-building harness, March 2026.**
   - Architecture: planner, generator and evaluator agents on the Claude Agent SDK, communicating through files. The original harness negotiated "sprint contracts" before each sprint; the simplified v2 harness dropped sprints. The evaluator tests the running app with Playwright MCP.
   - Reported numbers (Anthropic):
     - solo Opus 4.5: 20 min and $9, broken game
     - harness: 6 h and $200, working game
     - v2 (model not named outright; implied to be Opus 4.6): 3 h 50 min and $124.70 for a browser-based audio workstation
   - Lessons: separate the evaluator to avoid self-praise; out-of-the-box QA agents test superficially; drop components such as context resets when a new model no longer needs them.
   - URL: https://www.anthropic.com/engineering/harness-design-long-running-apps
   - Verified: corrected: the v2 run's model is implied, not named; sprint contracts belong to the original harness.

6. **Anthropic: Claude Managed Agents platform, April 2026.**
   - Architecture: session (event log), harness and sandbox kept apart; sandboxes created only when needed; MCP OAuth tokens kept in a vault behind a proxy, and git tokens wired into the git remote at clone time, so the agent never handles either.
   - Reported numbers (Anthropic): time-to-first-token down about 60% at p50 and over 90% at p95.
   - Earlier failures this design fixed:
     - a "pet" container whose failure lost the session
     - failures that looked identical in the logs
     - credentials exposed to prompt injection
   - URL: https://www.anthropic.com/engineering/managed-agents
   - Verified: confirmed; precision added on how git and MCP credentials are handled (the three earlier failures are all described in the post).

7. **Anthropic: Claude Code auto mode, March 2026.**
   - Architecture: tiered permissions, a two-stage Sonnet 4.6 transcript classifier and a prompt-injection probe; escalation after 3 consecutive or 20 total denials.
   - Evaluation: real internal traffic (n = 10,000), real overeager actions (n = 52) and synthetic exfiltration attempts (n = 1,000).
   - Reported numbers (Anthropic): false positives 0.4% for the full pipeline; misses 17% on real overeager actions and 5.7% on synthetic exfiltration attempts.
   - Lesson: not a replacement for careful human review on high-stakes infrastructure.
   - URL: https://www.anthropic.com/engineering/claude-code-auto-mode
   - Verified: confirmed; added the synthetic-exfiltration miss rate (5.7% full pipeline, 1.8% stage 1).

8. **Klarna: customer-support agent, reported October 2025.**
   - OpenAI reported that Klarna's support agent handles about two-thirds of all tickets. The architecture was not described in the source.
   - Reported by OpenAI, not by Klarna; the evaluation method is unknown.
   - URL: https://openai.com/index/introducing-agentkit/
   - Verified: confirmed (OpenAI's launch page, 6 Oct 2025, states the two-thirds figure with no further detail).

9. **GitHub: Copilot coding agent (background agent), May 2025.**
   - Architecture: assigned a GitHub issue; runs on a GitHub Actions VM; opens a draft PR with session logs; uses MCP servers configured on the repository.
   - Guardrails:
     - pushes only to branches it created
     - the requester can't approve the PR
     - internet access limited to an allowlist
     - CI workflows wait for human approval
   - No performance numbers in the source.
   - URL: https://github.blog/news-insights/product-news/github-copilot-meet-the-new-coding-agent/
   - Verified: confirmed.

10. **OpenAI customer-service demo (a reference implementation, not production).**
    - Architecture: a Triage agent hands off to five specialists (flight information, booking and cancellation, seats, FAQ, refunds and compensation), with relevance and jailbreak guardrails.
    - No evaluation numbers.
    - Useful as a template for the food-delivery worked case.
    - URL: https://github.com/openai/openai-cs-agents-demo
    - Verified: confirmed.

## Interview questions

1. **"What's the difference between a workflow and an agent? Give one of each for a food-delivery app."** (easy)
   - In a workflow the code fixes the path: for example, classify the message, then if it's "where is my order", look up the order and template the reply.
   - In an agent the LLM chooses the tools and steps in a loop: for example, an agent that investigates a late, partly missing order and decides whether to offer a refund.
   - Mention the spectrum (router, tool call, multi-step, multi-agent) and that real systems mix both.
   - Cite Anthropic's definitions and smolagents' agency levels.

2. **"Walk me through the five workflow patterns. Which would you use to moderate restaurant reviews, and which to write a weekly ops report?"** (medium)
   - Define chaining, routing, parallelization (sectioning versus voting), orchestrator-workers and evaluator-optimizer.
   - Review moderation: voting, with a threshold tuned to the cost of a false positive.
   - Ops report: chaining with gates, or orchestrator-workers if the sections depend on the data.
   - Explain why orchestrator-workers differs from sectioning: the subtasks are decided at run time.

3. **"Design the agent loop. What are your stopping conditions?"** (medium)
   - Stop when:
     - the model returns no tool call, or a final structured output
     - a verifier or success check passes
     - a budget runs out: turns, tokens, wall-clock time or money
     - repeated tool failures or denials pass a threshold, or a loop is detected (the same call repeated)
     - the run escalates to a human
   - Know the defaults: OpenAI Agents SDK `max_turns` 10, smolagents `max_steps` 20, LangGraph `recursion_limit` 10,007 (25 before v1.0.6). Set your own budget anyway.
   - Mention `stop_reason` handling and fallback outputs when the budget runs out.

4. **"When would you not build an agent?"** (medium)
   - When the steps are known, latency or cost is tight, the action is high-stakes and irreversible, or a single call with retrieval is enough.
   - Do the compounding math: pⁿ, H = ln s / ln p, and 0.95²⁰ ≈ 0.36.
   - Use reliability metrics: pass^k, and METR's 80% versus 50% horizons.
   - Cite OpenAI's three criteria and Microsoft's "write a function instead".

5. **"Single agent or multi-agent for customer support? Manager or handoffs?"** (hard)
   - Default to a single agent plus routing.
   - Split only for context isolation, conflicting system prompts or tools (15–20+), or real parallelism.
   - Manager (agents as tools) keeps one voice and one owner of the final answer. Handoffs suit triage into specialists, but watch for handoff loops and lost context.
   - Multi-agent costs 3–10× a single agent's tokens (Anthropic, Jan 2026), or about 15× a chat's (Anthropic, Jun 2025).
   - Keep writes such as refunds single-threaded, and use read-only lookup subagents.

6. **"How do you make the refund step safe?"** (medium)
   - Policy limits live in code, not in the prompt.
   - Rate each tool's risk (read-only versus write, reversibility, money involved).
   - Use blocking rather than parallel guardrails before side effects.
   - Require human approval above a threshold or after repeated failure, with durable paused state (RunState-style).
   - Make refunds idempotent, because approval doesn't guarantee exactly-once execution.
   - Layer input guardrails: relevance, jailbreak, PII, moderation.
   - Keep audit logs, and check the end state in evals.

7. **"Your agent reached 80% task success and plateaued. What now?"** (hard)
   - Read traces and do error analysis.
   - Fix the tools first: consolidate overlapping ones, use clearer names, return concise high-signal responses, use poka-yoke arguments.
   - Take back ownership of the context and control flow (12-factor) and move deterministic parts into code.
   - Use Just-in-Time instructions instead of a bloated prompt.
   - Add a separate verifier where criteria are clear.
   - Calibrate LLM judges against human labels (κ).
   - Evaluate with pass^k, and consider fine-tuning or RL while watching for reward hacking.

8. **"What is an ambient or background agent and how does it differ from a chat agent?"** (medium)
   - It is triggered by events or a schedule, runs concurrently and reports back asynchronously.
   - It needs durable state and pause/resume, an inbox UX, the notify, question and review patterns, a sandbox, and review gates such as draft PRs and human-approved CI.
   - Examples: LangChain's email assistant and GitHub's Copilot coding agent.

9. **"A new model ships. Your harness has a planner, an evaluator and context resets. What do you change?"** (hard)
   - Each component encodes an assumption about what the model can't do.
   - Ablate one component at a time against evals, and remove those that no longer carry weight. Anthropic dropped context resets for Opus 4.5.
   - Keep the evaluator only where the task exceeds what the model does reliably alone.
   - Keep interfaces stable (session, harness, sandbox) so components can be swapped.

10. **"Why does an independent evaluator beat self-reflection?"** (medium)
    - Agents rate their own work generously.
    - A clean-context verifier needs little context to be passed over.
    - It must be given concrete criteria to avoid "early victory".
    - External signals such as tests, environment state and tool feedback beat pure self-critique.
    - Cite Anthropic's harness posts, Cognition's review loop, and Reflexion's use of task feedback.

## Common misconceptions

1. **Mistake:** Any chatbot or LLM feature is an "agent".
   - **Correction:** Agents control how the workflow runs. Simple chatbots, single-turn LLM apps and classifiers are not agents. Agency is a spectrum, measured by how much the LLM's output steers control flow.
   - **Source:** OpenAI, A practical guide to building agents (2025); smolagents "What are agents?".

2. **Mistake:** More agents mean better results.
   - **Correction:** Multi-agent systems use 3–10× (Anthropic 2026) or about 15× (Anthropic 2025, against chat) the tokens. They lose context at handoffs, and benchmark gains are often minimal. They pay off only for context isolation, real parallelism or specialization.
   - **Source:** Anthropic, "Building multi-agent systems" (Jan 2026); MAST paper (2025); Cognition (2025, 2026).

3. **Mistake:** Split agents by job role (planner, coder, tester, reviewer), like a human team.
   - **Correction:** Split by context boundary. The agent that builds a feature should also test it. Role-based splits spent more tokens coordinating than working.
   - **Source:** Anthropic, Jan 2026.

4. **Mistake:** Parallel subagents make a system faster.
   - **Correction:** Parallel steps are faster than the same steps run in sequence. But multi-agent systems often take longer overall than a single agent, because they do much more total computation; the main gain is thoroughness. Anthropic's research system did cut time by up to 90% for complex queries, but that comparison is against sequential searching.
   - **Source:** Anthropic, Jan 2026 and Jun 2025.

5. **Mistake:** The framework will stop runaway loops for me.
   - **Correction:** The defaults vary widely: 10 turns in the OpenAI Agents SDK, 20 steps in smolagents, and 10,007 super-steps in LangGraph since 1.1.4 (25 until v1.0.5). Set explicit turn, token, time and cost budgets, plus a fallback behavior.
   - **Source:** OpenAI Agents SDK, smolagents and LangGraph docs (C22, C35, C38).

6. **Mistake:** Letting the same agent critique its own output is enough quality control.
   - **Correction:** Agents praise their own work. Use a separate, tuned evaluator or a verifier with concrete criteria, and prefer external signals such as tests and environment state.
   - **Source:** Anthropic harness design (Mar 2026); Anthropic multi-agent guidance (Jan 2026).

7. **Mistake:** A guardrail check means the action never happened.
   - **Correction:** In the OpenAI Agents SDK, input guardrails run in parallel by default. The agent may already have spent tokens or run tools before the tripwire fires. Use blocking mode (`run_in_parallel=False`) or tool guardrails before side effects. Note also that approval doesn't guarantee exactly-once execution, so use idempotency keys.
   - **Source:** OpenAI Agents SDK Guardrails and Human-in-the-loop docs.

8. **Mistake:** Asking a human to approve every action is the safe choice.
   - **Correction:** People approve 93% of prompts, which breeds approval fatigue. Rate tools by risk, and require approval only for sensitive or irreversible tool calls (large refunds, cancellations, payments).
   - **Source:** Anthropic auto mode (Mar 2026); OpenAI guide (tool risk ratings); Azure patterns (human-in-the-loop gates scoped to tool calls).

9. **Mistake:** "Workflow or agent" is a binary architecture choice.
   - **Correction:** Production systems mix deterministic code with agentic steps, and good agents are mostly ordinary software.
   - **Source:** LangChain, Apr 2025; 12-factor agents; Google "Introduction to Agents".

10. **Mistake:** 95% per-step accuracy is good enough.
    - **Correction:** Over 20 independent steps, success falls to about 36%. Horizon length grows sharply only once per-step accuracy is very high, and models get worse after seeing their own earlier errors.
    - **Source:** Sinha et al., ICLR 2026.

11. **Mistake:** A harness that worked for the last model should be kept as models improve.
    - **Correction:** Harness components encode assumptions that go stale. Remove them one at a time and keep only those that still carry weight.
    - **Source:** Anthropic harness design (Mar 2026); Managed Agents (Apr 2026).

12. **Mistake:** Visual or no-code agent builders are the long-term path.
    - **Correction:** OpenAI is ending its visual Agent Builder (unavailable from 30 Nov 2026 onward) and points developers to the code-first Agents SDK. Vendors' preference for code-first orchestration is growing.
    - **Source:** OpenAI AgentKit announcement, 3 Jun 2026 update.

## What changed recently

- **Anthropic has kept revising its 2024 guidance.**
  - "Building effective agents" now opens with an editor's note saying the tooling landscape has changed, and points to Claude Managed Agents (architecture published 8 Apr 2026).
  - Later posts added:
    - context engineering (Sep 2025)
    - the Claude Agent SDK, renamed from the Claude Code SDK (Sep 2025)
    - tool-design guidance, including Claude Code's default 25,000-token cap on tool responses (11 Sep 2025; https://www.anthropic.com/engineering/writing-tools-for-agents)
    - Agent Skills with progressive disclosure (post of 16 Oct 2025; published as an open standard in an 18 Dec 2025 update; https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
    - long-running harnesses (Nov 2025; Mar 2026)
    - multi-agent guidance (Jan 2026)
    - auto mode (Mar 2026)
    - agent memory (6 Nov 2026)
- **"Harness engineering" is now a named discipline.** OpenAI (Feb 2026), Anthropic (Nov 2025 and Mar 2026) and Microsoft, whose Agent Framework now ships a "Harness Agent", treat the harness around the model as the main engineering lever. The harness covers context, tools, verification, state and sandboxes. Its components are expected to be removed as models improve.
- **The multi-agent debate has largely converged.** Cognition moved from "Don't Build Multi-Agents" (Jun 2025) to "what's actually working" (Apr 2026). Its position now overlaps with Anthropic's January 2026 guidance. Cognition stresses read-only subagents, clean-context reviewers and single-threaded writes; Anthropic stresses splitting by context boundary, verifier subagents and the 3–10× token cost. (The overlap is an interpretation, not something either post states.)
- **OpenAI products:**
  - The "practical guide" (Apr 2025) was followed by AgentKit (Oct 2025).
  - On 3 Jun 2026 OpenAI announced that Agent Builder and Evals would be unavailable from 30 Nov 2026 onward, in favor of the Agents SDK and Workspace Agents.
  - The Agents SDK reached v0.24.0 (15 Oct 2026). It has per-tool approvals, a durable, serializable RunState (v0.24.0 writes schema 1.21, which older SDKs can't read) and tool guardrails. Its release notes say local sandboxing is not full host or network isolation, and point to Docker or hosted clients for that.
- **Google:**
  - The "Introduction to Agents" whitepaper (Nov 2025) added the Level 0–4 taxonomy and the five-step loop, framing agents as "context window curation".
  - ADK 2.0 added graph, dynamic and collaborative workflows (TypeScript 2.0 GA; google-adk 2.14.1 in Nov 2026).
  - The Architecture Center lists 11 patterns.
- **Microsoft:** AutoGen and Semantic Kernel merged into Microsoft Agent Framework, now 1.x Production/Stable, with explicit "agent vs workflow" guidance. The Azure orchestration-patterns guide was updated in 2026: sequential, concurrent, group chat or maker-checker, handoff, magentic.
- **LangChain:**
  - LangChain 1.0 and LangGraph 1.0 (Oct 2025) added `create_agent`, middleware and durable execution.
  - LangGraph's default `recursion_limit` rose from 25 to 10,000 in v1.0.6 (12 Jan 2026) and then to 10,007 in v1.1.4.
  - A LangChain post, "What is an AI agent?" (31 Jul 2026, by Jess Ou), defines an agent as a system that uses an LLM to decide an application's control flow, maps six autonomy levels and covers trajectory evals (https://www.langchain.com/blog/what-is-an-agent). The page carries no revision note, so whether it rewrote LangChain's earlier post of a similar name isn't shown.
- **How reliability is measured:**
  - METR's Time Horizon 1.1 (Jan 2026) puts the doubling time at about 89 days for 2024 onward. Its page stopped active updates on 8 Sep 2026.
  - The long-horizon execution paper (ICLR 2026) gave a formal basis for compounding errors and showed that thinking mitigates self-conditioning (in its Qwen3 experiments, thinking models did not self-condition).
- **The tool layer itself changed.** MCP's 2026-07-28 specification makes the protocol stateless: no `initialize` handshake and no `Mcp-Session-Id`. It also adds Multi Round-Trip Requests, moves "tasks" into an extension, and deprecates Roots, Sampling and Logging (https://modelcontextprotocol.io/specification/2026-07-28/changelog; see V1). Material that describes MCP sessions as current, or sampling as a feature to build on, is out of date.

## Open issues

- **Resolved during fact-checking:**
  - The OpenAI Agents SDK's `DEFAULT_MAX_TURNS = 10` is confirmed in the SDK source (C22).
  - LangGraph's old default `recursion_limit` of 25 is confirmed in source through v1.0.5. v1.0.6 (12 Jan 2026) raised it to 10,000, and v1.1.4 to 10,007 (C38).
  - smolagents v1.26.0 was uploaded to PyPI on 29 May 2026 and is the latest GitHub release.
  - OpenAI's web page for the practical guide shows 15 Jan 2026. The PDF is undated, and LangChain's 20 Apr 2025 response supports an April 2025 release, so 15 Jan 2026 looks like a re-publication date.
  - The Claude Managed Agents overview docs were read (beta; see V8).
- **Google's 2024 "Agents" whitepaper and the 2025 "Agents Companion" could not be read in the original.** C31 is moved to "Dropped or unverified claims". The Companion's content (AgentOps, contract-adherence agents, multi-agent evaluation) was not verified at all.
- **The November 2025 "Introduction to Agents" text comes from a third-party copy of the PDF** (the original research names rivista.ai as its source). C28 and C29 were checked against that same copy: an InDesign PDF created 6 Nov 2025, 54 pages, with a title page, authors and "November 2025" footers that match the Kaggle listing. It was not compared byte for byte with an official download, because the Kaggle page is script-rendered.
- **METR's data file doesn't label units.** Minutes are the only reading that fits both the file's comment (it excludes p50 estimates above 16 hours from the doubling-time fit) and the Time Horizon 1.1 post. The file's Opus 4.5 value (about 293, entry `claude_opus_4_5_inspect`) differs from the post's 320; the reason isn't stated. The page has not been actively updated since 8 Sep 2026.
- **Self-consistency gains (C6).** The paper's v1 calls its gains absolute accuracy improvements. The v4 abstract's figures (+17.9% on GSM8K and so on) use the same notation but don't say; the v4 PDF is larger than 10 MB and couldn't be fetched to check its tables.
- **Several figures are reported only by the company that owns the product**, with no independent check:
  - Klarna's "about two-thirds of tickets" was reported by OpenAI, not Klarna.
  - Cognition's Devin Review figures and its 8× enterprise growth.
  - Anthropic's 90.2%, its token multipliers, and its auto-mode and memory results.
  - Shopify's κ values and training gains.
  - OpenAI's harness-engineering numbers.
- **The McKinsey (62% experimenting, ≤10% scaled) and Gartner (>40% of agentic projects cancelled by end of 2027) figures** appear only as citations inside LangChain's 2026 post. They were not read in the original, so they stay out of the claims.
- **Andrew Ng's letter on "degrees of agentic"** was not read directly. LangChain's April 2025 post quotes him (checked); the letter itself wasn't read.
- **Some sources weren't read at all:** HumanLayer's per-factor pages (only the README's factor titles were read) and OpenAI's Workspace Agents.
- **Web search was unavailable for the fact-check too.** The session's shared web-search budget was already used up when checking began. Every check used direct fetches of known primary URLs: company blogs, official docs, the MCP specification, arXiv, GitHub (including source files at release tags) and PyPI's JSON API. Newer 2026 material that neither the research nor the check could find by search may be missing, for example:
  - new Hugging Face guidance after smolagents v1.26
  - a possible 2026 Google whitepaper update
  - newer OpenAI agent-design guides
  - posts from AWS (Strands, Bedrock AgentCore)

## Verifier's additions

V1. The MCP specification 2026-07-28 also deprecates three features (Roots, Sampling and Logging) and replaces server-initiated requests with **Multi Round-Trip Requests (MRTR)**.
  - Details:
    - Under MRTR, a server that needs more input returns an `InputRequiredResult` (`resultType: "input_required"`) whose `inputRequests` field lists what it needs. The client retries the original request with `inputResponses`. This replaces server-initiated `roots/list`, `sampling/createMessage` and `elicitation/create` requests.
    - Every result now carries a required `resultType`: `"complete"` or `"input_required"`.
    - Experimental tasks move into an official extension, `io.modelcontextprotocol/tasks`. It polls with `tasks/get`, adds `tasks/update` for client-to-server input, and drops `tasks/list`.
    - Deprecated features keep working during a deprecation window of at least twelve months. Suggested migrations: pass directories through tool parameters or resource URIs instead of Roots, call LLM provider APIs directly instead of Sampling, and log to stderr or OpenTelemetry instead of Logging.
    - Servers SHOULD return `tools/list` in a deterministic order, which helps client caching and LLM prompt-cache hit rates.
  - Source: Key Changes, Model Context Protocol specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/changelog [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (read 16 Nov 2026).

V2. Azure's orchestration guide gives alternative names for its other patterns too, which helps when an interviewer uses a different term:
  - sequential: pipeline, prompt chaining, linear delegation
  - concurrent: parallel, fan-out/fan-in, scatter-gather, map-reduce
  - group chat: roundtable, collaborative, multiagent debate, council
  - Details:
    - In group chat, agents typically work read-only and don't use tools to change running systems.
    - Because agent outputs are nondeterministic, the guide recommends integration tests scored with rubrics or an LLM judge rather than exact-match assertions.
  - Source: AI agent orchestration patterns, Microsoft Azure Architecture Center, ms.date 12 Feb 2026 (updated 21 Sep 2026), https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

V3. Azure: a mandatory human approval gate makes the orchestration synchronous at that step, so persist state at the checkpoint and resume without replaying earlier agent work.
  - Details:
    - The human's role differs by pattern: an observer in group chat, a reviewer in maker-checker loops, and an escalation target in handoff and magentic orchestrations.
    - For each gate, decide whether human input is optional or mandatory, and whether the response is an approval that moves the workflow on or feedback that loops back to the agent.
    - Gates can be scoped to individual tool calls, so low-risk actions continue unattended (C50).
    - For the food-delivery case: a refund above the auto-approve threshold pauses at a gate, the run state is saved, and the run resumes after a person approves, without re-running the earlier lookups.
  - Source: same Azure page, https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the food-delivery illustration is the verifier's example, not the page's).

V4. The OpenAI Agents SDK lets a run end gracefully on known failure kinds. Every Runner entry point accepts `error_handlers`, keyed by `"max_turns"`, `"model_refusal"` and `"invalid_final_output"`.
  - Details:
    - A handler returns a `RunErrorHandlerResult` whose `final_output` is the fallback. `include_in_history` defaults to `True`, which appends the fallback to the conversation history and persists it to the session; `False` returns it without storing it.
    - The `"invalid_final_output"` handler doesn't retry the model call or replay tool side effects. Returning `None` declines recovery.
    - `RunConfig.tool_not_found_behavior` defaults to raising `ModelBehaviorError`. Setting it to `"return_error_to_model"` sends an error output back to the model instead.
    - Session persistence can't be combined with `conversation_id`, `previous_response_id` or `auto_previous_response_id` in the same run.
  - Source: Running agents, OpenAI Agents SDK docs, undated (read 16 Nov 2026), https://openai.github.io/openai-agents-python/running_agents/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V5. The OpenAI Agents SDK v0.24.0 release notes (15 Oct 2026) carry operational details for durable approval flows:
  - Deferred approval history now persists across resumes, and automatic compaction waits while approvals are pending.
  - New `RunState` snapshots use schema 1.21, which older SDKs can't read. Runs saved under an older graph should be finished on the original SDK and agent code.
  - Writes to Conversations sessions are batched at no more than 20 items per request, so a failed write can leave a partial append. Check the remote history before retrying.
  - Local sandboxing is not complete host or network isolation; the notes point to Docker or hosted clients for that.
  - Source: Release v0.24.0, openai/openai-agents-python, 15 Oct 2026, https://github.com/openai/openai-agents-python/releases/tag/v0.24.0 [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V6. Claude Code auto mode also reports misses on synthetic data-exfiltration attempts (n = 1,000): 1.8% for the stage-1 filter alone and 5.7% for the full pipeline (company-reported). A separate server-side prompt-injection probe checks tool outputs and adds a warning before a suspicious result reaches the agent.
  - Details: In headless mode (`claude -p`), hitting the denial limit ends the process instead of escalating to a person.
  - Source: How we built Claude Code auto mode: a safer way to skip permissions, Anthropic, 25 Mar 2026, https://www.anthropic.com/engineering/claude-code-auto-mode [type: company-blog]
  - Confidence: high (that Anthropic reports these figures). Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V7. The Claude Agent SDK exposes the controls a production harness needs as code:
  - hooks such as `PreToolUse`, which run at set points in the loop and can deny a tool call
  - `permission_mode` (for example `'acceptEdits'`), plus `allowed_tools` to auto-approve tools and `disallowed_tools` to block them
  - custom tools as in-process SDK MCP servers (the `@tool` decorator and `create_sdk_mcp_server`), which can be mixed with external MCP servers
  - Details: Moving from the Claude Code SDK (versions before 0.1.0) renamed `ClaudeCodeOptions` to `ClaudeAgentOptions`. Version 0.1.0 also added programmatic subagents and session forking.
  - Source: claude-agent-sdk-python README, Anthropic, undated (read 16 Nov 2026), https://github.com/anthropics/claude-agent-sdk-python [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V8. Claude Managed Agents is in beta: every endpoint needs the `managed-agents-2026-04-01` header. It is built on four concepts:
  - Agent: the model, system prompt, tools, MCP servers and skills
  - Environment: where sessions run, either an Anthropic-managed cloud sandbox or a self-hosted sandbox
  - Session: a running agent instance working on one task
  - Events: the messages exchanged with the agent (user turns, tool results, status updates), streamed back over server-sent events
  - Details:
    - Because sessions are stateful, the service is not eligible for Zero Data Retention or HIPAA BAA coverage. Self-hosted Managed Agents is the exception for Zero Data Retention.
    - A running session can be steered with extra user events or interrupted, and recurring runs can be scheduled on a cron schedule.
  - Source: Claude Managed Agents overview, Claude Platform docs (Anthropic), undated (read 16 Nov 2026), https://platform.claude.com/docs/en/managed-agents/overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V9. In METR's data file, a model's 80% time horizon is roughly 5–10× shorter than its 50% horizon (values in minutes, read 16 Nov 2026):

  | Model (file entry) | p50 | p80 | ratio |
  |---|---|---|---|
  | GPT-5, 2025-08-07 (`gpt_5_2025_08_07_inspect`) | ≈203 | ≈38 | ≈5.3× |
  | Claude Opus 4.5 (`claude_opus_4_5_inspect`) | ≈293 | ≈49 | ≈5.9× |
  | Claude Opus 4.6 (`claude_opus_4_6_inspect`) | ≈719 | ≈70 | ≈10.3× |
  | Claude Mythos Preview, early (`claude_mythos_preview_early_inspect`) | ≈1,045 | ≈186 | ≈5.6× |

  - Details: Units are not labeled in the file; minutes is the reading consistent with its 16-hour exclusion comment and with the Time Horizon 1.1 post. Confidence intervals are wide; for Opus 4.6 the p50 interval runs from about 317 to 3,634. The ratios are the verifier's arithmetic.
  - Source: METR benchmark_results_1_1.yaml, https://metr.org/assets/benchmark_results_1_1.yaml (linked as raw data from https://metr.org/time-horizons/) [type: other]
  - Confidence: medium (units implied). Volatile: yes. Relevance: useful.
  - Verified: confirmed.

## Dropped or unverified claims

Whole claims moved here keep their original numbers. The original text of C31 follows, then the reason.

C31. Google's first agents whitepaper (2024) describes an agent as a model, tools and an orchestration layer that cycles through taking in information, reasoning and choosing the next action. Together these form a "cognitive architecture".
  - Details:
    - Three kinds of tools:
      - Extensions, which run on the agent side and bridge to APIs
      - Functions, which the model only specifies; the client-side app executes them
      - Data Stores, such as vector databases for RAG
    - It names ReAct, chain-of-thought and tree-of-thoughts as reasoning frameworks.
    - It names three ways of "targeted learning": in-context learning, retrieval-based in-context learning, and fine-tuning.
    - A companion paper followed in early 2025 (not read; see Open issues).
  - Source: Agents (whitepaper), Google (Julia Wiesinger, Patrick Marlow, Vladimir Vuskovic), September 2024, https://www.kaggle.com/whitepaper-agents [type: other] [secondary: the content was checked only through summaries such as https://www.aigl.blog/agents/]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Reason for dropping: unverified from a primary source. The claim rested only on secondary summaries (https://www.aigl.blog/agents/). The official Kaggle page (https://www.kaggle.com/whitepaper-agents) is script-rendered and returned no text, and no official copy of the PDF could be reached without web search, which was unavailable. The November 2025 whitepaper (C28) also describes tools as API extensions, code functions and data stores, which is consistent with the 2024 taxonomy but doesn't verify the 2024 paper's own wording, dates or authors.

### Sub-claims removed from kept claims

These parts of kept claims were wrong or overstated. Each has been fixed in place; they are listed here so other files that copied them can find them.

- **C14:** "The docs' example loop caps itself with `MAX_STEPS = 20` and raises an error once that is exceeded." Reason: no such example is on the cited page (the whole page was checked). Its tool-use loop is an uncapped `while True`, and its `pause_turn` example uses `max_requests=5`.
- **C20:** "an input asking for a $1,000 refund passes these checks before handoff to a refund agent." Reason: in the diagram that input is a prompt-injection attempt the guardrails are meant to block; only a safe input continues to the refund agent.
- **C26 and every place that copied it:** Agent Builder and Evals "unavailable after 30 Nov 2026." Reason: OpenAI's notice says from 30 Nov 2026 onward.
- **C30:** "moving to model-driven orchestration only when the routing must be decided at run time", and "Sequential and parallel orchestration ... cost less in latency and money". Reason: the page gives a different trigger for leaving a single agent, and it says parallel orchestration raises token use and operating cost.
- **C44:** parallel "writers" "remain largely unsolved." Reason: the post says such ideas don't see meaningful adoption; it doesn't call the problem unsolved.
- **C48:** the four failure modes "losing state between sessions" and the missing "working out how to run the app". Reason: they didn't match the post's table.
- **C49:** "credentials never enter the sandbox." Reason: git tokens are wired into the sandbox's git remote at clone time; the post's claim is that the agent never handles tokens.
- **C60:** "Compensation requests reach the refund agent only after the FAQ agent explains the policy." Reason: the README shows this as one demo flow, not as a rule.
- **"What changed recently":** the Agents SDK v0.24.0 having "configurable sandbox isolation", and LangChain's "What is an agent?" having been "rewritten". Reason: the v0.24.0 notes list no new isolation configuration (they say local sandboxing isn't full isolation), and the LangChain page shows no revision note.
