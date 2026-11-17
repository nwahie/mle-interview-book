# Agent frameworks, SDKs, managed platforms and durable execution
Researched 16 November 2026. Fact-checked 16 November 2026.

Verification note: every claim with a number, date, version, API or parameter name, score, company metric or attribution, and every "Relevance: core" claim, was checked against the cited primary source, or against a better primary source named in its "Verified" line. The shared web-search budget ran out early in verification, so most checks used direct reads of known primary URLs (docs, GitHub pages, raw source files, release notes and company posts). No claim below rests on a search snippet. Corrections are applied in the claim text, and each "Verified" line says what changed.

## What a candidate must know

Every LLM agent runs the same loop: call the model, run the tool calls it asks for, append the results, and repeat until it answers, hits a turn or token budget, or stops for a human. Frameworks differ in how much of that loop they hide and which production problems they take on. A useful mental map has five layers:

1. **Raw model APIs** (OpenAI Responses API, Anthropic Messages API, Gemini API). You write the loop. Full control, no lock-in.
2. **Agent SDKs** (OpenAI Agents SDK, Claude Agent SDK, Google ADK, AWS Strands, Pydantic AI, smolagents, Vercel AI SDK, Mastra, Agno, CrewAI). They give you agents, tools, handoffs, guardrails, sessions and tracing.
3. **Graph or workflow orchestrators** (LangGraph, ADK 2.0 workflows, Microsoft Agent Framework workflows, LlamaIndex Workflows, CrewAI Flows, Haystack pipelines). Code owns the routing; the model fills in chosen nodes.
4. **Durable-execution engines** (Temporal, Restate, DBOS, Inngest, Dapr, Cloudflare Durable Objects). They record every model and tool call, so a crash, a deploy or a three-day wait for approval resumes the run instead of restarting it.
5. **Managed platforms** (Amazon Bedrock AgentCore, Google's Agent Runtime, Microsoft Foundry Agent Service, Claude Managed Agents). They host the loop, plus identity, memory, a tool gateway, policy and evaluation. [Verifier: per-session isolation is documented for AgentCore Runtime (one microVM per session) and Foundry hosted agents (one VM-isolated sandbox per session); Claude Managed Agents runs sessions in an environment's cloud or self-hosted sandbox. I found no primary statement on per-session isolation for Google's Agent Runtime.]

**Vocabulary interviewers expect.** State and *reducers* (functions that merge parallel updates to one key). *Checkpoints* saved at each *super-step* (one tick in which all scheduled nodes run). *Threads* or *sessions*. *Interrupts* (pause for human input, resume with a value). *Time travel* (replay or fork from an old checkpoint). *Handoff* (transfer control) versus *agent-as-tool* (call and get control back). *Guardrails* and *tripwires*. *Durable execution*: replay from a journal or event history, with Workflows (deterministic orchestration) and Activities (side effects). *Idempotency keys*. *Sandboxes*. A *harness* (the loop plus built-in tools, compaction, memory and permissions). *Permission policies* (allow, ask, or let a server-side classifier decide). MCP for tools, A2A for agent-to-agent calls.

**Trade-offs to argue.**
- **Own loop or framework.** Anthropic advises starting with direct API calls and adding framework layers only when they measurably help; the "12-factor agents" guide says to own your prompts, context and control flow. A framework pays off for persistence, human-in-the-loop, tracing and deployment.
- **Workflow or free agent.** In Google's illustrative refund example, a graph workflow used about 50% fewer tokens and was about 20% faster than a free-running agent. (Verifier: "about 50%" is Google's label; its own figures, 5,152 and 2,265 tokens, work out to about 56% fewer.) For a refund bot, put policy checks in code and let the model handle language.
- **A checkpoint does not make a call exactly-once.** LangGraph re-runs an interrupted node from its first line. OpenAI warns that a resumed approval can repeat a tool action if the process crashed before state was saved. Side-effecting tools need idempotency keys. Durable engines also want a single retry owner, so turn off the framework's or provider's own retries (A5).
- **Managed or self-hosted.** Managed platforms give isolation, identity and evaluations, but impose limits:
  - Session length: AgentCore microVM sessions end after 8 hours or 15 idle minutes; its Runtime Instances allow 14 days, Google's Agent Runtime 7. Foundry hosted agents release compute after a configurable idle timeout (2 to 240 minutes, default 15) and delete a session after 30 days of inactivity (A2).
  - Data retention: Claude Managed Agents is not eligible for zero data retention (except when self-hosted) or for HIPAA coverage.
  - Retirement: OpenAI shut the Assistants API on 26 August 2026, and Agent Builder closes on 30 November 2026.
- **Cost.** Tokens dominate. Anthropic measured agents at about 4× a chat's tokens, and multi-agent systems at about 15×.

**State of play in late 2026.** Microsoft merged AutoGen and Semantic Kernel into Agent Framework 1.0. Google rebuilt ADK on a graph runtime and folded Vertex AI into Gemini Enterprise Agent Platform. OpenAI moved developers to the Responses and Conversations APIs plus the Agents SDK. Nearly every vendor now ships a "harness" with sandboxes, and durable-execution vendors ship plugins for the major SDKs.

## Claims

C1. LangGraph is LangChain's MIT-licensed, low-level orchestration library for stateful agents. Its core Python package was at version 1.2.22 on 14 November 2026.
  - Details:
    - Releases on 14 Nov 2026: langgraph 1.2.22, langgraph-checkpoint 4.3.2, langgraph-checkpoint-postgres 3.2.1 and langgraph-prebuilt 1.1.2. Earlier in November: langgraph-cli 0.4.43 (12 Nov) and langgraph-sdk 0.4.14 (6 Nov).
    - The repo showed about 45.0k stars and 7.8k forks on 16 Nov 2026.
    - The README lists durable execution, human-in-the-loop, short- and long-term memory and LangSmith debugging. It names Klarna, Replit and Elastic as users.
  - Source: Releases and README, langchain-ai/langgraph, LangChain, latest release 14 Nov 2026, https://github.com/langchain-ai/langgraph/releases and https://github.com/langchain-ai/langgraph [type: repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (release list and README read 16 Nov 2026; the README also says LangGraph can be used without LangChain).

C2. LangChain 1.0 and LangGraph 1.0 shipped together on 22 October 2025. Both promised no breaking changes to the open-source libraries until 2.0.
  - Details:
    - LangChain 1.0 added `create_agent`, which runs the model-and-tools loop on the LangGraph runtime, and added middleware.
    - Structured output now happens inside the main loop, with no extra LLM call.
    - Standard content blocks arrived in langchain-core through `.content_blocks`. Legacy APIs moved to `langchain-classic`.
    - LangGraph 1.0 emphasised durable state, built-in persistence and human-in-the-loop. It deprecated `langgraph.prebuilt` in favour of `langchain.agents`.
    - Named users: Rippling, Uber, LinkedIn, Klarna, JP Morgan, BlackRock and Cisco.
  - Source: LangChain and LangGraph 1.0 announcement, LangChain, 22 Oct 2025, https://www.langchain.com/blog/langchain-langgraph-1dot0 [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The post names Uber, LinkedIn and Klarna as LangGraph adopters, and Uber, JP Morgan, BlackRock and Cisco as running production apps on the two libraries; Rippling appears as a quote. It also says LangChain 1.0 requires Python 3.10 or later.

C3. In LangGraph's Graph API, a state key is overwritten on each update unless a reducer is attached. Execution runs in Pregel-style super-steps, and the default recursion limit is now 10,007 super-steps.
  - Details:
    - Reducers are attached with `Annotated`. `operator.add` appends to lists. `add_messages` appends messages and updates existing ones by ID; the prebuilt `MessagesState` uses it. `Overwrite` bypasses a reducer.
    - Nodes that run in parallel share a super-step. The graph is built with `add_edge`, `add_conditional_edges`, `START` and `END`.
    - A conditional edge can return `Send(node, input)` objects for dynamic fan-out (map-reduce or orchestrator-worker).
    - `Command` combines a state update with routing, through the fields `update`, `goto`, `graph=Command.PARENT` and `resume`.
    - The default recursion limit is 10,007 from v1.1.4, and was 10,000 in v1.0.6 to 1.1.3 (25 before that). Override it with the `LANGGRAPH_DEFAULT_RECURSION_LIMIT` environment variable or the `recursion_limit` config key, set at the top level of the config rather than under `configurable`. Exceeding it raises `GraphRecursionError`.
    - The docs recommend TypedDict or dataclass state for performance, and Pydantic models when you need validation. `create_agent` requires TypedDict.
  - Source: Graph API overview, LangChain docs, undated (read 16 Nov 2026), https://docs.langchain.com/oss/python/langgraph/graph-api [type: docs]
  - Confidence: high. Volatile: yes (the default limit has changed twice in 2026). Relevance: core.
  - Verified: confirmed, and checked in the source code. The default string is "10000" at tag 1.0.6 and "10007" at tag 1.2.22, and PR #6676 ("change default recursion limit", merged 12 Jan 2026, shipped in 1.0.6) replaced the old default of "25". URLs: https://raw.githubusercontent.com/langchain-ai/langgraph/1.0.6/libs/langgraph/langgraph/_internal/_config.py , https://raw.githubusercontent.com/langchain-ai/langgraph/1.2.22/libs/langgraph/langgraph/_internal/_config.py , https://github.com/langchain-ai/langgraph/pull/6676

C4. LangGraph persists two kinds of state. Checkpointers save a thread's graph snapshot at every super-step boundary (short-term, thread-scoped memory). Stores hold application-defined data shared across threads (long-term memory).
  - Details:
    - Compile with `checkpointer=` and/or `store=`, then pass `{"configurable": {"thread_id": ...}}` on each call.
    - Checkpointer implementations:

      | Class | Package | Use |
      |---|---|---|
      | `InMemorySaver` | langgraph-checkpoint | Experiments; lost on restart |
      | `SqliteSaver` / `AsyncSqliteSaver` | langgraph-checkpoint-sqlite | Local work |
      | `PostgresSaver` / `AsyncPostgresSaver` | langgraph-checkpoint-postgres | Production; the docs' examples call `setup()` to create tables |
      | `MongoDBSaver` / `AsyncMongoDBSaver` | langgraph-checkpoint-mongodb | Production |
      | `CosmosDBSaverSync` / `CosmosDBSaver` | langchain-azure-cosmosdb | Production on Azure; supports Entra ID auth |

    - `StateSnapshot` has the fields `values`, `next`, `config` (holding `thread_id`, `checkpoint_ns` and `checkpoint_id`), `metadata` (holding `source`, `writes` and `step`), `created_at`, `parent_config` and `tasks`. Interrupts sit inside each task, not at the top level.
    - The default serializer is `JsonPlusSerializer` (ormsgpack plus JSON), with an optional `pickle_fallback=True`. For encryption, `EncryptedSerializer.from_pycryptodome_aes()` reads its key from `LANGGRAPH_AES_KEY` (or takes a `key` argument).
    - With the Postgres savers, keep `thread_id` under 255 characters.
    - Pruning: there is no user-facing pruning setting. The persistence page tells you to prune old checkpoints or set a retention policy, for example a cron job that deletes checkpoints older than N days. A checkpointer may implement an optional `aprune` method for thread-history pruning, which Agent Server detects automatically. With `DeltaChannel`, pruning must not delete write rows that surviving checkpoints still depend on.
  - Source: Checkpointers; Persistence, LangChain docs, undated, https://docs.langchain.com/oss/python/langgraph/checkpointers.md and https://docs.langchain.com/oss/python/langgraph/persistence [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected. (1) The file said the docs name no pruning API; the checkpointers page documents the optional `aprune` method and the `DeltaChannel` caveat, so the last detail was rewritten. (2) The Azure classes are `CosmosDBSaverSync` and `CosmosDBSaver`. (3) `setup()` appears in the Postgres examples but is not stated as a requirement. (4) The 255-character `thread_id` advice is on the persistence page, not the checkpointers page.

C5. LangGraph offers three durability modes that trade checkpoint-write latency for crash safety. It also saves each finished node's output as a "pending write", so successful nodes in a super-step are not re-run when a sibling node fails.
  - Details:
    - `durability="exit"` writes checkpoints only when the run ends, whether by success, error or interrupt. It is the fastest mode, but a crash mid-run leaves nothing to resume.
    - `"async"` writes checkpoints in the background while the next step runs. A crash can lose checkpoints that were not yet written. On a new thread, the first user node can even run before any checkpoint is committed.
    - `"sync"` writes each checkpoint before the next step starts, starting with the input and step-0 checkpoints. It is the most durable mode, at some cost in speed.
    - Recovery uses full checkpoints at super-step boundaries. Pending writes are task-level records, not snapshots.
  - Source: Checkpointers, LangChain docs, undated, https://docs.langchain.com/oss/python/langgraph/checkpointers.md [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the new-thread detail for "async" and "sync" was added from the same page).

C6. Calling `interrupt()` in LangGraph pauses a node and saves its state. Resuming with `Command(resume=value)` re-runs that node from its first line, so any side effect before the `interrupt()` call must be safe to repeat.
  - Details:
    - Resuming needs a checkpointer and the same `thread_id`. The payload must be JSON-serialisable. It appears in `result["__interrupt__"]` when you call `invoke()`, or on `stream.interrupts` (with `stream.interrupted` set) when you stream with `stream_events(..., version="v3")`.
    - Rules:
      - Don't wrap `interrupt()` in a bare try/except, because that catches the pause. Catching specific exception types is fine.
      - Interrupts are matched by call order, so keep that order deterministic and don't skip calls conditionally.
      - Interrupts raised in parallel branches are resumed together with `Command(resume={id: value})`.
    - Calling `interrupt()` inside a tool gives per-call approval and lets the reviewer edit arguments.
    - The compile-time `interrupt_before` and `interrupt_after` options are for debugging, not human-in-the-loop.
    - Additions in 2026:
      - `response_schema=` (langgraph 1.2.12 or later) describes the expected resume input. Pydantic models, TypedDicts and dataclasses are validated, and bad input raises `pydantic.ValidationError`; a raw JSON Schema dict is exposed to clients but not validated.
      - In 1.2.20 (5 Nov 2026), each `interrupt()` call in a task gets its own id, and a "strict resume" mode rejects stale answers.
      - langgraph-sdk 0.4.14 exposes `strict_resume` on `runs.create`, `stream` and `wait`.
  - Source: Interrupts, LangChain docs, undated, https://docs.langchain.com/oss/python/langgraph/interrupts ; Releases, langchain-ai/langgraph, Nov 2026, https://github.com/langchain-ai/langgraph/releases [type: docs, repo]
  - Confidence: high for the core semantics; medium for strict resume, which I read only in release notes. Volatile: yes. Relevance: core.
  - Verified: corrected. `response_schema=` validates only typed schemas, not raw JSON Schema dicts, and streamed interrupts are tied to `stream_events(..., version="v3")`. Strict resume and per-call ids were confirmed in the 1.2.20 notes (5 Nov) and `strict_resume` in the langgraph-sdk 0.4.14 notes (6 Nov).

C7. LangGraph "time travel" works in two ways. Replay re-runs from a past checkpoint, re-executing everything after it, including LLM calls. Fork writes changed state at that checkpoint to start a new branch.
  - Details:
    - `get_state_history(config)` lists a thread's checkpoints newest first. Take the id from `state.config["configurable"]["checkpoint_id"]`.
    - `invoke(None, checkpoint_config)` replays from that checkpoint. Replaying from the final checkpoint does nothing.
    - `update_state(checkpoint_config, values=..., as_node=...)` creates a fork without rolling back the thread. Continue it with `invoke(None, fork_config)`. Set `as_node` explicitly for parallel branches, fresh threads or skipped nodes.
    - Interrupts fire again during a replay.
    - To the parent graph, a subgraph is a single super-step, unless the subgraph is compiled with `checkpointer=True`. Inspect it with `get_state(config, subgraphs=True)`.
  - Source: Use time travel, LangChain docs, undated, https://docs.langchain.com/oss/python/langgraph/use-time-travel [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C8. LangChain's managed runtime for LangGraph agents is now called LangSmith Agent Server. It exposes assistants, threads, runs, cron jobs and a store, and runs at most one run per thread at a time.
  - Details:
    - A task queue uses Redis for signalling, cancellation and streaming. Redis holds only short-lived data; run data and the store live in PostgreSQL. "Double-texting" policies decide what happens when new input arrives for a busy thread.
    - Deployment options:
      - LangSmith Cloud: the control plane provisions Postgres and Redis for you.
      - Hybrid and other standalone servers: you supply the `DATABASE_URI` and `REDIS_URI`.
      - Self-hosted: with a control plane, it creates both, or you bring your own.
    - The docs say "LangSmith Deployment" was renamed Agent Server. The older "LangGraph Platform" name does not appear on that page.
  - Source: Agent Server, LangChain (LangSmith docs), undated, https://docs.langchain.com/langsmith/agent-server [type: docs]
  - Confidence: medium (the naming history is incomplete). Volatile: yes. Relevance: useful.
  - Verified: confirmed. The Redis and Postgres split and the self-hosted control-plane detail were added from the same page. The double-texting options are on a separate guide I did not read.

C9. The `langchain` package was at version 1.5.0 on 11 November 2026. LangChain 1.x agents are built from `create_agent` plus middleware you can compose.
  - Details:
    - Version 1.5.0 added `ModelRouterMiddleware` (beta) and an "auto mode" middleware (`AutoModeMiddleware`, beta).
    - It dropped Python 3.10: it now needs Python 3.11 or later and langchain-core 1.8.0 or later. Python 3.10 users keep resolving langchain 1.4.x.
    - langchain-core 1.8.1 came out on 15 Nov 2026.
    - The langchain repo showed about 149.7k stars on 16 Nov 2026. License: MIT.
  - Source: Releases and README, langchain-ai/langchain, 11–15 Nov 2026, https://github.com/langchain-ai/langchain/releases and https://github.com/langchain-ai/langchain [type: repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (the class name `AutoModeMiddleware` comes from the built-in middleware page, https://docs.langchain.com/oss/python/langchain/middleware/built-in.md).

C10. LangChain middleware hooks come in two styles. Node-style hooks run at fixed points in the loop; wrap-style hooks wrap each model call or tool call.
  - Details:
    - Node-style hooks: `before_agent`, `before_model`, `after_model`, `after_agent`.
    - Wrap-style hooks: `wrap_model_call`, `wrap_tool_call`.
    - Each hook has a decorator of the same name, plus `@dynamic_prompt`. For the class form, subclass `AgentMiddleware`; async versions take an `a` prefix (for example `abefore_model`).
    - A hook can exit early by returning `jump_to` with `'end'`, `'tools'` or `'model'`, if it declared those targets with `can_jump_to` (in the decorator, or with `@hook_config(can_jump_to=[...])` in the class form).
    - Built-in middleware, by class name:
      - `HumanInTheLoopMiddleware`, configured like `interrupt_on={"send_email": True}`.
      - `SummarizationMiddleware`.
      - `ModelCallLimitMiddleware`, `ToolCallLimitMiddleware`, `ModelFallbackMiddleware`, `ToolRetryMiddleware`, `ModelRetryMiddleware`, `LLMToolSelectorMiddleware` and `PIIMiddleware`.
      - Also `TodoListMiddleware`, `ContextEditingMiddleware`, `ShellToolMiddleware`, `FilesystemFileSearchMiddleware`, `LLMToolEmulator`, `ToolErrorMiddleware`, `ModelRefusalMiddleware` and `ProviderToolSearchMiddleware`, plus `ModelRouterMiddleware` and `AutoModeMiddleware` in beta.
  - Source: Middleware; Custom middleware; Built-in middleware, LangChain docs, undated, https://docs.langchain.com/oss/python/langchain/middleware , https://docs.langchain.com/oss/python/langchain/middleware/custom and https://docs.langchain.com/oss/python/langchain/middleware/built-in.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The exact built-in class names were taken from the built-in middleware page, which raises the confidence for them from medium to high.

C11. The OpenAI Agents SDK (Python and TypeScript, MIT) is built from a few primitives: agents, tools, handoffs and agents-as-tools, guardrails, sessions, human-in-the-loop and tracing. It is not tied to OpenAI models.
  - Details:
    - Stars on 16 Nov 2026: about 30.7k for the Python repo and about 4.0k for the JS repo.
    - It also offers sandbox agents (a container workspace for long tasks), realtime voice agents on `gpt-realtime-2.1`, and voice pipelines (speech-to-text, then the agent, then text-to-speech).
    - It works with the Responses API (the default for OpenAI models) and the Chat Completions API. Optional LiteLLM or any-llm adapters add "100+ other LLMs". The Python package needs Python 3.10 or later.
    - Stated design principles: enough features to be worth using but few enough primitives to learn quickly, and sensible defaults that you can customise. "Python-first" (orchestrating agents with ordinary language features instead of new abstractions) is listed as a main feature.
  - Source: openai-agents-python README, OpenAI, undated, https://github.com/openai/openai-agents-python ; openai-agents-js README, https://github.com/openai/openai-agents-js ; Agents SDK docs, https://openai.github.io/openai-agents-python/ [type: repo, docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. The file gave "a small number of primitives, Python first" as the design goal. The docs state the two principles above and list Python-first as a feature, not a principle.

C12. In the OpenAI Agents SDK, a handoff appears to the model as a tool, named `transfer_to_<agent_name>` by default. It passes control, and by default the full conversation, to the receiving agent. `Agent.as_tool` instead keeps the calling agent in control.
  - Details:
    - `handoff()` takes these parameters:
      - `agent`: the target.
      - `tool_name_override` and `tool_description_override`.
      - `on_handoff`: a callback.
      - `input_type`: schema-validated metadata, such as a reason or a priority; it does not choose the destination.
      - `input_filter`: receives `HandoffInputData` (`input_history`, `pre_handoff_items`, `new_items`, `input_items`, `run_context`) and can trim the history the next agent sees.
      - `is_enabled`: runs before the model returns handoff arguments, so it cannot authorise based on argument values.
      - `nest_handoff_history`: an opt-in beta, off by default.
    - Input filters don't work with server-managed conversations (`conversation_id`, `previous_response_id`, `auto_previous_response_id`). To keep history from the receiving agent there, start a separate run with chosen input.
    - `Agent.as_tool(parameters=...)` is the preferred way to give a specialist structured input without moving the conversation to it.
  - Source: Handoffs, Agents SDK docs, undated, https://openai.github.io/openai-agents-python/handoffs/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The `HandoffInputData` fields, the `is_enabled` timing and `auto_previous_response_id` were added from the same page.

C13. Agents SDK guardrails come in three kinds. Input guardrails check only the first agent, output guardrails check only the final agent, and tool guardrails wrap individual tool calls. Input guardrails run in parallel with the agent by default, so a guardrail can trip after tokens were spent or tools ran.
  - Details:
    - A guardrail returns `GuardrailFunctionOutput`. If `tripwire_triggered=True`, the run raises one of `InputGuardrailTripwireTriggered`, `OutputGuardrailTripwireTriggered`, `ToolInputGuardrailTripwireTriggered` or `ToolOutputGuardrailTripwireTriggered`.
    - Input guardrails default to `run_in_parallel=True`. Set it to False for blocking mode, where the agent never starts if the check trips. Output guardrails always run after the agent finishes and have no parallel option.
    - Tool guardrails attach through `tool_input_guardrails` and `tool_output_guardrails` on tools made with `tool` or `function_tool`, or on a local MCP server (applying to all its tools). They do not cover handoffs, hosted tools or built-in execution tools (A4).
  - Source: Guardrails, Agents SDK docs, undated, https://openai.github.io/openai-agents-python/guardrails/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The output-guardrail timing and the tool-guardrail scope were added from the same page.

C14. Agents SDK sessions load the conversation history before each run and save the new items after it. Many storage backends sit behind one `Session` protocol.
  - Details:
    - Built-in sessions:
      - `SQLiteSession`, `AsyncSQLiteSession`, `RedisSession`, `SQLAlchemySession`, `MongoDBSession` and `DaprSession`.
      - `OpenAIConversationsSession`: keeps history in the Conversations API.
      - `OpenAIResponsesCompactionSession`: wraps another session and compacts long histories through the Responses API.
      - `AdvancedSQLiteSession`: adds branching and usage analytics.
      - `EncryptedSession`: wraps another session and adds encryption and a TTL.
    - The protocol needs `get_items(limit)`, `add_items(items)`, `pop_item()` and `clear_session()`, plus `session_id` and `session_settings`. It does not require inheriting from `SessionABC`.
  - Source: Sessions, Agents SDK docs, undated, https://openai.github.io/openai-agents-python/sessions/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (the page also mentions further session types without naming them).

C15. In the Agents SDK, human approval works like this: a run pauses on any tool marked `needs_approval`, you save a `RunState`, and you resume later. OpenAI warns that this is not exactly-once.
  - Details:
    - The flow:
      - `needs_approval` is True or an async callable that decides per call. It exists on `function_tool`, `Agent.as_tool`, `ShellTool` and `ApplyPatchTool`.
      - `result.interruptions` holds `ToolApprovalItem` entries.
      - `result.to_state()` returns a `RunState`. Save it with `to_json()` or `to_string()`, and reload it with `RunState.from_json(agent, ...)` or `RunState.from_string(...)`.
      - Decide with `state.approve(item, always_approve=False)` or `state.reject(item, rejection_message=...)`.
      - Resume with `Runner.run(agent, state)`, passing the original top-level agent.
    - Caveats in the docs:
      - `from_json` does not check who created the snapshot.
      - Consume each pending approval atomically, so the same snapshot can't be resumed twice.
      - If the process crashes after a tool acts but before state is saved, resuming can repeat the action. Use idempotency keys.
      - Store a version marker with long-lived approvals.
  - Source: Human-in-the-loop, Agents SDK docs, undated, https://openai.github.io/openai-agents-python/human_in_the_loop/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the callable form, the four tool types and `from_string` were added from the same page).

C16. On 15 April 2026 OpenAI added a "model-native harness" and native sandbox execution to the Agents SDK. Python got them first (openai-agents 0.14.0 or later), generally available at standard API pricing.
  - Details:
    - Harness features: configurable memory, sandbox-aware orchestration, Codex-like filesystem tools, MCP, skills, AGENTS.md, a shell tool and an apply-patch tool.
    - APIs shown in the example: `SandboxAgent`, `Manifest`, `LocalDir`, `UnixLocalSandboxClient` and `SandboxRunConfig`.
    - Built-in sandbox providers: Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop and Vercel, or your own. A `Manifest` can mount S3, Google Cloud Storage, Azure Blob or R2.
    - Snapshot and rehydration let a run continue in a fresh container. The harness runs apart from the compute, so credentials stay out of the place where model-written code runs.
    - Early testers: Oscar Health, Actively, LexisNexis, FurtherAI, Thomson Reuters, Zoom and Tomoro AI.
    - TypeScript support, code mode and subagents were "planned" at launch. The TS README now lists Sandbox Agents.
  - Source: The next evolution of the Agents SDK, OpenAI, 15 Apr 2026, https://openai.com/index/the-next-evolution-of-the-agents-sdk/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (post read 16 Nov 2026; the TS README check is from https://github.com/openai/openai-agents-js).

C17. The latest stable Agents SDK releases are Python v0.24.0 (15 October 2026) and TypeScript `@openai/agents` 0.22.0 (12 November 2026). November 2026 preview builds add a native runtime and keep the old runtime as "classic".
  - Details:
    - Python v0.24.0-alpha.6, alpha.7 and alpha.8 (3, 8 and 16 Nov 2026):
      - The alpha.6 notes say the preview ships through GitHub Releases, not PyPI. Its wheels include the native runtime (`agents._native`). From alpha.7 the retained v0 runtime is imported through `agents.classic`; Realtime paths changed between alphas (alpha.8 keeps classic Realtime under `agents.realtime` and puts native Realtime under `agents.realtime.native`).
      - Features across the alphas: tool-call approval, bring-your-own model clients, realtime voice inside a Session, checkpoint and resume with usage budgets (`RunBudget`), `CustomStorage` and `LocalStorage`, `ScriptedResponses` for tests, and child-agent approvals.
    - TypeScript v0.22.0-alpha.3 (16 Nov):
      - Adds typed Decisions through `agent.decide()`, `ctx.decide()` and `OpenAIDecisions`.
      - Lets tool callbacks overlap by default when the catalog has only automatic tools; set `maxFunctionConcurrency: 1` on `agent.run()` or `agent.session()` for one at a time.
      - Alpha.2 (8 Nov) added A2A 1.0 support through `@openai/agents/a2a`.
    - On GitHub, the "Latest" badge sits on `@openai/agents-extensions@0.22.0`; `@openai/agents@0.22.0` (12 Nov) is a normal, non-preview release.
  - Source: Releases, openai/openai-agents-python and openai/openai-agents-js, OpenAI, Oct–Nov 2026, https://github.com/openai/openai-agents-python/releases and https://github.com/openai/openai-agents-js/releases [type: repo]
  - Confidence: medium (pre-releases; what "native" means is not documented). Volatile: yes. Relevance: useful.
  - Verified: corrected. (1) Only the alpha.6 notes say "GitHub Releases, not PyPI"; alpha.7 and alpha.8 attach assets without saying so. (2) The Realtime import paths differ between alphas. (3) Concurrent tool callbacks are the default only for catalogs with only automatic tools, and the option goes on `agent.run()` or `agent.session()`. (4) The note on the "Latest" badge was added.

C18. OpenAI launched AgentKit at DevDay on 6 October 2025.
  - Details:
    - Components at launch:
      - Agent Builder: a visual canvas for agent workflows (beta).
      - Connector Registry (beta, rolling out to selected customers).
      - ChatKit: an embeddable chat UI (generally available).
      - New Evals features (generally available).
      - Guardrails: an open-source library for Python and JavaScript covering PII masking and jailbreak detection.
      - Wider reinforcement fine-tuning: GA on o4-mini, private beta on GPT-5.
    - Results reported by OpenAI:
      - Ramp cut iteration cycles by 70% with Agent Builder.
      - LY Corporation built a multi-agent assistant in under two hours.
      - Canva saved more than two weeks of work and integrated ChatKit in under an hour.
      - Carlyle cut development time for multi-agent due diligence by more than 50% and raised accuracy by 30%.
  - Source: Introducing AgentKit, OpenAI, 6 Oct 2025 (page updated 3 Jun 2026), https://openai.com/index/introducing-agentkit/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (post and its 3 Jun 2026 status note read 16 Nov 2026).

C19. On 3 June 2026 OpenAI announced the shutdown of three things, all ending on 30 November 2026: Agent Builder; the Evals dashboard, API and graders; and reusable prompt objects (`/v1/prompts`). ChatKit stays.
  - Details:
    - Status labels on the deprecations page: Agent Builder and reusable prompts are "Deprecated". The Evals dashboard, API and graders are "Read-only" until shutdown; fine-tuning graders follow a separate timeline.
    - Replacements:
      - For Agent Builder: the Agents SDK, for code, or ChatGPT Workspace Agents, built in natural language and shared with a team.
      - For Evals: migrate to Promptfoo.
      - For stored prompts: move the prompt text into application code.
    - Neither Chat Completions nor the Responses API is deprecated.
  - Source: Deprecations, OpenAI, notice dated 3 Jun 2026, https://developers.openai.com/api/docs/deprecations ; Introducing AgentKit (status note), https://openai.com/index/introducing-agentkit/ [type: docs, company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. The file called all three "deprecated"; the page labels Evals "Read-only", not "Deprecated", and says fine-tuning graders follow their own timeline. Dates and replacements are confirmed.

C20. OpenAI announced the Assistants API deprecation on 26 August 2025 and shut the API down on 26 August 2026. The replacement is the Responses API plus the Conversations API.
  - Details:
    - How the old concepts map:

      | Assistants API | Replacement |
      |---|---|
      | Assistants | Prompts |
      | Threads | Conversations (which store items, not just messages) |
      | Runs | Responses (your code now drives the tool loop) |
      | Run steps | Items |

    - Pass `conversation="conv_..."` to `responses.create`. `conversations.create` accepts `items` and `metadata`.
    - The migration guide says your application now handles orchestration: history pruning, the tool loop and retries.
    - Reusable prompt objects are themselves deprecated (C19), so prompts now belong in code.
  - Source: Deprecations, OpenAI, https://developers.openai.com/api/docs/deprecations ; Assistants migration guide, OpenAI, undated, https://developers.openai.com/api/docs/assistants/migration [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The deprecations table gives 26 Aug 2025 as the notice date; a historical anchor on the page is dated 20 Aug.

C21. The Responses API offers three ways to carry conversation state: resend the history yourself, chain `previous_response_id`, or attach a durable Conversation. It also offers server-side compaction, and background mode for long tasks.
  - Details:
    - Responses are stored for 30 days by default; `store=false` turns this off. Conversation objects and their items are not subject to the 30-day limit.
    - Chaining `previous_response_id` saves no money: every earlier input token is billed again.
    - Compaction: set `context_management` with `compact_threshold` on `/responses`, or call the `/responses/compact` endpoint.
    - Background mode:
      - Set `background: true`, then poll while the status is `queued` or `in_progress`. Cancelling is idempotent.
      - With `stream=true`, you can resume from a `sequence_number` using `starting_after`.
      - A background request whose `store` is omitted or false keeps its response for about 10 minutes so you can poll, then deletes it. Zero-data-retention projects run background requests with `store=false`, and the data is still written to disk for those roughly 10 minutes.
  - Source: Conversation state; Background mode, OpenAI docs, undated, https://developers.openai.com/api/docs/guides/conversation-state and https://developers.openai.com/api/docs/guides/background [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. The docs tie the 10-minute window to background requests with `store` omitted or false, and say ZDR projects still have data written to disk for about 10 minutes. Everything else is confirmed.

C22. OpenAI now offers a generally available Decisions API (`POST /v1/decisions`) that returns typed probabilities, choices or rubric scores. Several agent frameworks added "decision model" hooks in late 2026.
  - Details:
    - Question types:
      - `predicate`: a probability from 0 to 1.
      - `choice`: one option, with per-option probabilities and a confidence.
      - `score`: a probability-weighted level on a scale of 2 to 10 levels.
    - Each request takes 1 to 400 questions (200 during the public beta). The only supported model is `gpt-6-luna`.
    - Pricing in the docs: $0.10 per million uncached input tokens; output tokens are not charged. OpenAI says it is about 10× faster than the Responses API (company-reported).
    - Framework hooks in release notes:
      - ADK v2.14.0: an `OpenAIDecisionsClassifier` for workflow and tool-gating questions.
      - Pydantic AI v2.68.0: `GoogleDecisionsModel`, for the Gemini Decisions API.
      - Strands TypeScript v1.25.0: `SageMakerDecisionModel`, for "System One" models on SageMaker AI endpoints.
      - OpenAI Agents JS alpha: `agent.decide()`.
      - DSPy 3.4.0 added experimental decision types.
    - Fits routing and escalation classifiers inside an agent.
  - Source: Decisions, OpenAI docs, undated, https://developers.openai.com/api/docs/guides/decisions ; Releases of google/adk-python, pydantic/pydantic-ai, strands-agents/harness-sdk and openai/openai-agents-js (URLs in C28, C44, C48, C17) [type: docs, repo]
  - Confidence: medium (no launch date given). Volatile: yes. Relevance: niche.
  - Verified: confirmed. The docs say the API is GA after a public beta and give no launch date. Pricing, the speed claim, the beta limit and the exact hook names were added from the cited pages.

C23. Anthropic renamed the Claude Code SDK to the Claude Agent SDK on 29 September 2025, because the harness behind Claude Code was being used for many agents that don't write code.
  - Details:
    - The loop: gather context, take action, verify the work, repeat.
    - Advice from the post:
      - Start with agentic search (grep or tail over files) before semantic search.
      - Use subagents for parallel work, each with its own context.
      - Rely on compaction near the context limit.
      - Verify with rules such as linting, with visual feedback such as screenshots, or with an LLM judge (less robust and slower).
    - The SDK comes in Python and TypeScript. It includes built-in tools, hooks, subagents, MCP, permissions, sessions (resume or fork), skills, commands, memory (CLAUDE.md) and plugins.
  - Source: Building agents with the Claude Agent SDK, Anthropic, 29 Sep 2025, https://claude.com/blog/building-agents-with-the-claude-agent-sdk ; Agent SDK overview, Anthropic docs, undated, https://code.claude.com/docs/en/agent-sdk.md [type: company-blog, docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C24. The Claude Agent SDK offers `query()` for one-shot streaming runs and `ClaudeSDKClient` for interactive sessions. Custom tools run as in-process MCP servers. The Python SDK was at v0.2.183 on 16 November 2026.
  - Details:
    - `ClaudeAgentOptions` takes `system_prompt`, `allowed_tools`, `disallowed_tools`, `permission_mode`, `mcp_servers`, `hooks`, `cwd` and `max_turns`.
    - `@tool` with `create_sdk_mcp_server` exposes Python functions as tools (named `mcp__<server>__<tool>`, such as `mcp__tools__greet`), with no subprocess or IPC.
    - A `PreToolUse` hook can deny a call. v0.2.177 (3 Nov 2026) added `HookMatcher(on_failure=...)`: "block" blocks the action when a hook raises or returns an unusable value; the default is "continue".
    - `ClaudeCodeOptions` became `ClaudeAgentOptions` at 0.1.0.
    - The SDK bundles the Claude Code CLI binary, pinned to the SDK package version, so updating the SDK updates the CLI.
    - Licensing: the code is MIT, but use is governed by Anthropic's Commercial Terms. Third-party products may not offer claude.ai login without prior approval.
    - Stars: about 8.6k for Python and about 1.9k for TypeScript (`@anthropic-ai/claude-agent-sdk`).
  - Source: claude-agent-sdk-python README and Releases, Anthropic, Nov 2026, https://github.com/anthropics/claude-agent-sdk-python ; claude-agent-sdk-typescript README, https://github.com/anthropics/claude-agent-sdk-typescript ; Agent SDK overview, https://code.claude.com/docs/en/agent-sdk.md [type: repo, docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. v0.2.183 is dated 16 Nov on https://github.com/anthropics/claude-agent-sdk-python/releases. "Pinned to the SDK package version" is from https://code.claude.com/docs/en/agent-sdk/hosting.md.

C25. The Claude Agent SDK checks each tool call in a fixed order: hooks, deny rules, ask rules, permission mode, allow rules, then the `canUseTool` callback. A call approved at an earlier step never reaches `canUseTool`.
  - Details:
    - Permission modes:

      | Mode | Behaviour |
      |---|---|
      | `default` | Calls needing approval go to allow rules, then `canUseTool` |
      | `dontAsk` | Anything that would prompt is denied (for headless agents) |
      | `acceptEdits` | File edits in the working directories are auto-approved |
      | `bypassPermissions` | Almost everything is auto-approved |
      | `plan` | Claude explores and plans; edits go to your callback |
      | `auto` | A classifier model reviews actions |

    - Deny rules apply even in `bypassPermissions`. `allowed_tools` pre-approves the tools it lists but does not restrict `bypassPermissions`.
    - A hook that returns `allow` does not skip the deny and ask rules. Ask rules, and tools that need user interaction, still reach `canUseTool` even in `bypassPermissions`.
    - `disallowed_tools=["Bash"]` removes the tool; `"Bash(rm *)"` denies only matching calls.
    - For a locked-down agent, combine `allowedTools` with `permissionMode: "dontAsk"`. Checks that must also cover auto-approved calls belong in a `PreToolUse` hook.
    - The mode can change mid-session with `set_permission_mode()`.
  - Source: Configure permissions, Anthropic docs, undated, https://code.claude.com/docs/en/agent-sdk/permissions.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (page read 16 Nov 2026). The page also says an allow rule never approves recognised critical-path `rm` removals or reads from network paths. The TypeScript SDK warns (`CLAUDE_SDK_CAN_USE_TOOL_SHADOWED`) when `bypassPermissions` or a bare-name `allowedTools` entry would stop `canUseTool` from running.

C26. Self-hosting the Claude Agent SDK means running one long-lived `claude` CLI subprocess per session. Its transcripts live on local disk unless you add a `SessionStore`.
  - Details:
    - Hosting patterns:
      - Ephemeral: one container per task.
      - Long-running.
      - Hybrid: ephemeral containers load from a `SessionStore` on start; the store is required here.
      - Multi-agent container.
    - Sizing: start at 1 GiB RAM, 5 GiB disk and 1 CPU per agent. Agents per host = (host RAM − overhead) / per-session RAM ceiling.
    - Pin each session to one container with consistent hashing on `sessionId`.
    - Token cost usually dominates; a minimal container costs about $0.05 an hour.
    - Multi-tenant isolation:
      - `setting_sources=[]`.
      - `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.
      - A separate `CLAUDE_CONFIG_DIR` and `cwd` per tenant.
      - Per-tenant egress rules.
    - There is no top-level session timeout, so bound runs with `max_turns`.
    - `SessionStore` mirrors transcripts only (not CLAUDE.md files or working-directory artifacts). Its writes are best-effort; failures show up as `mirror_error` messages.
    - OpenTelemetry export is enabled with `CLAUDE_CODE_ENABLE_TELEMETRY=1` and the standard `OTEL_*` variables; trace export also needs `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`.
    - Runtime: Python 3.10+ or Node.js 18.14+.
  - Source: Hosting the Agent SDK, Anthropic docs, undated, https://code.claude.com/docs/en/agent-sdk/hosting.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. Traces need the extra `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` flag (metrics and logs do not), and the SessionStore covers transcripts only. The rest is confirmed.

C27. Claude Managed Agents, in public beta since 8 April 2026, is Anthropic's hosted agent harness. It is built on four objects (agent, environment, session and events) and costs standard token rates plus $0.08 per session-hour of active runtime.
  - Details:
    - API: the beta header is `managed-agents-2026-04-01`, and the endpoints are `/v1/agents`, `/v1/sessions` and `/v1/environments`.
    - Events stream over server-sent events (SSE). You can steer or interrupt a session while it runs.
    - Environments: an Anthropic-managed cloud sandbox or a self-hosted sandbox. The whole service can also be self-hosted.
    - Built-in tools: Bash, file operations (read, write, edit, glob, grep), web search and fetch with domain allow and block lists, and MCP servers. Scheduled deployments run agents on a cron schedule.
    - It is not eligible for zero data retention (except when self-hosted) or for a HIPAA BAA, because sessions are stored server-side.
    - It is in beta on the Claude API, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed).
    - Research previews:
      - As of 16 Nov 2026, the overview lists only MCP tunnels and "dreaming" as a narrower research preview within the beta, with access by request.
      - At launch (8 Apr 2026), multi-agent coordination and "outcomes" were also research previews. With outcomes, agents score themselves against success criteria; Anthropic reports up to +10 percentage points of task success on structured file generation in internal tests. The current overview no longer labels either one a research preview.
    - Customers named: Notion, Rakuten, Asana, Vibecode, Sentry, Atlassian, General Legal and Blockit.
  - Source: Claude Managed Agents overview, Anthropic docs, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/managed-agents/overview ; Claude Managed Agents: get to production 10x faster, Anthropic, 8 Apr 2026, https://claude.com/blog/claude-managed-agents [type: docs, company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. The research-preview list was out of date: today's docs name only MCP tunnels and dreaming. The $0.08 per session-hour price is from the launch post. Permission policies and tool configuration are in A1 and A8.

C28. Google's Agent Development Kit (ADK) is an Apache-2.0, code-first toolkit with versions for Python, Java, Go, TypeScript and Kotlin. The Python package was at v2.14.1 on 12 November 2026.
  - Details:
    - adk-python had about 22.2k stars on 16 Nov 2026. It needs Python 3.11 or later.
    - Recent releases:
      - v2.14.1 (12 Nov): a bug fix only.
      - v2.14.0 (7 Nov): execution environments, A2A and evaluation became stable; multi-run evaluation (`adk eval --num_runs`) was added.
      - v2.13.0 (23 Oct): telemetry now defaults to OpenTelemetry GenAI v2, which drops the `call_llm` span (a breaking change); added experimental MongoDB session and memory services.
      - v2.12.0 (13 Oct): time to first model request in long sessions fell by 40%; added `require_confirmation` on workflow nodes.
      - v2.11.0 (2 Oct): added a SQLite memory service and `abort_signal` cancellation.
    - Deploy with `adk deploy cloud_run`, or to Agent Runtime (formerly Vertex AI Agent Engine).
    - ADK Java is still on 1.x (v1.14.0, 2 Nov 2026). Its v1.12.0 marked the new workflow types experimental and made `BaseAgent` extend `BaseNode`.
  - Source: google/adk-python README and Releases, Google, Nov 2026, https://github.com/google/adk-python ; google/adk-java Releases, https://github.com/google/adk-java/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The v2.14.1, v2.11.0 and experimental-status details were added from the same release pages. The v1.14.0 notes add workflow features without an experimental label.

C29. ADK 2.0 replaced the hierarchical agent executor with a graph-based workflow runtime, in which agents, tools and functions are nodes. It became generally available for Python on 19 May 2026, Go on 30 June 2026 and TypeScript on 21 August 2026.
  - Details:
    - In Python and TS, `BaseAgent` subclasses `BaseNode`. `RetryConfig` controls retries on tool exceptions. Lifecycle callbacks include `BeforeAgentCallback` and `AfterAgentCallback`.
    - Breaking changes from 1.x:
      - Custom session stores with a rigid schema must store new event fields.
      - Overriding `_run_async_impl()` is ignored.
      - Nodes must yield events instead of appending to the session.
      - A broad `except Exception` hides failures from retries, and catching `BaseException` traps `NodeInterruptedError` and breaks human-in-the-loop pauses.
      - The Go import path is now `google.golang.org/adk/v2`.
    - The old sequential, parallel and loop "template workflows" (`SequentialAgent`, `ParallelAgent`, `LoopAgent`) are deprecated in favour of graph and dynamic workflows in Python, TS, Go and Kotlin, but not Java.
    - Google's illustrative refund benchmark (gemini-3.5-flash with mock APIs), against a free-running LLM agent:
      - Tokens: 5,152 down to 2,265. Google calls this about 50% fewer; the figures give about 56%.
      - Latency: 7.2 s down to 5.7 s, about 20% faster.
      - Company-reported, not production traffic.
  - Source: Welcome to ADK 2.0, Google, undated, https://adk.dev/2.0/index.md ; Workflow agents, https://adk.dev/agents/workflow-agents/ ; Why we built ADK 2.0, Google Developers Blog, 1 Jul 2026, https://developers.googleblog.com/en/why-we-built-adk-20/ [type: docs, company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected. Only the arithmetic note on the token saving was added; Google's "~50%" label and raw figures are confirmed. The GA dates come from the ADK 2.0 docs page; the blog itself gives none (it says the Python version had been available since March). The workflow-agents page names the deprecated templates by type, not by class name.

C30. ADK session state is a key–value map, and each key's prefix sets its scope.
  - Details:
    - Prefixes:

      | Prefix | Scope | Persistence |
      |---|---|---|
      | none | This session | Only with a persistent SessionService |
      | `user:` | All sessions of one user in an app | Persistent with Database or Vertex AI services |
      | `app:` | All users of the app | Persistent with Database or Vertex AI services |
      | `temp:` | One invocation | Never persisted |

    - Update state with an `LlmAgent`'s `output_key`, with `EventActions.state_delta` on an appended Event, or through `CallbackContext.state` or `ToolContext.state`.
    - Don't edit a session object fetched straight from the SessionService; those changes skip event tracking.
    - Inject state into instructions with `{key}`, or `{key?}` for an optional key.
    - Services:
      - `InMemorySessionService`: not persistent and not thread-safe.
      - `DatabaseSessionService`: takes a per-session lock on `append_event`.
      - `VertexAiSessionService`: persistent, but `get_user_state()` is not implemented (it raises `NotImplementedError` in Python).
  - Source: State, ADK docs, undated, https://adk.dev/sessions/state/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C31. ADK has built-in evaluation of both the tool-call trajectory and the final response. The defaults are 1.0 for `tool_trajectory_avg_score` (an exact match) and 0.8 for `response_match_score` (ROUGE-1).
  - Details:
    - Test formats: `.test.json` files hold one session for unit-style checks; `.evalset.json` files hold many sessions for integration tests.
    - Other criteria:
      - `final_response_match_v2` (LLM judge).
      - `rubric_based_final_response_quality_v1`, `rubric_based_tool_use_quality_v1` and `rubric_based_multi_turn_trajectory_quality_v1`.
      - `hallucinations_v1` and `safety_v1`.
      - `multi_turn_task_success_v1`, `multi_turn_trajectory_quality_v1`, `multi_turn_tool_use_quality_v1` and `per_turn_user_simulator_quality_v1`.
    - Efficiency metrics (`tool_call_count_v1`, `inference_call_count_v1`, `token_usage_v1`, `invocation_duration_v1`) are reported but never pass or fail a test.
    - Three ways to run: the Eval tab in `adk web`, pytest with `AgentEvaluator.evaluate`, or the `adk eval` command.
    - User simulation generates prompts on the fly. Criteria that need expected tool use or responses (`tool_trajectory_avg_score`, `response_match_score`, `final_response_match_v2`) are not supported with it.
  - Source: Evaluate, ADK docs, undated, https://adk.dev/evaluate/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. Two more multi-turn criteria, and `final_response_match_v2` in the list of criteria unsupported under user simulation, were added from the same page.

C32. On 22 April 2026 Google folded Vertex AI into the new Gemini Enterprise Agent Platform for developers, and renamed Vertex AI Agent Engine to Agent Runtime. The employee-facing Gemini Enterprise app is a separate product.
  - Details:
    - The platform's four pillars:
      - Build: Agent Studio (a low-code visual interface), ADK and Agent Garden templates. (The original file said Agent Studio exports to ADK; the post I read doesn't say so, so that wording was removed.)
      - Scale: Agent Runtime, Memory Bank with Memory Profiles, Sessions with custom IDs, and Agent Sandbox.
      - Govern: Agent Identity, Agent Registry, and Agent Gateway with Model Armor, plus Agent Anomaly Detection, Agent Threat Detection and an Agent Security dashboard built on Security Command Center.
      - Optimize: Agent Simulation, Agent Evaluation (multi-turn autoraters), Observability and Agent Optimizer.
    - Model Garden lists more than 200 models, including Claude.
    - Google says more than six trillion tokens a month go through ADK on Gemini models (company-reported).
    - Vertex AI features now ship only through Agent Platform.
    - The Gemini Enterprise app adds Agent Designer (no-code), an Inbox for long-running agents, Projects and Canvas. Agents built on Agent Platform can be published into it.
  - Source: Introducing Gemini Enterprise Agent Platform, Google Cloud, 22 Apr 2026, https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform ; The new Gemini Enterprise: one platform for agent development, Google Cloud, 22 Apr 2026, https://cloud.google.com/blog/products/ai-machine-learning/the-new-gemini-enterprise-one-platform-for-agent-development ; Gemini Enterprise Agent Platform release notes, 22 Apr 2026 entry, https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes [type: company-blog, docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected (source). Both renames, Vertex AI to Agent Platform and Agent Engine to Agent Runtime, are stated in the 22 Apr 2026 release notes, which now appear under Source. The launch post describes only a "revamped Agent Runtime". The Govern pillar was filled out from the post, and the unsupported "exportable to ADK" wording for Agent Studio was removed.

C33. Google's Agent Runtime supports long-running operations of up to 7 days and sub-second cold starts. Its governance services reached general availability during 2026.
  - Details:
    - 22 Apr 2026:
      - Agent Engine renamed Agent Runtime.
      - Long-running operations of up to 7 days.
      - Sub-second cold starts, and provisioning in under 1 minute.
      - Agent Identity GA.
      - Agent Gateway in private preview (GA on 18 Jun 2026).
      - Memory Bank gained continuous event streaming and an immutable revision history.
    - 18 Jun 2026: Agent Registry GA, with A2A 1.0 transport bindings alongside the 0.3 schema; Agent Gateway GA; Agent Observability GA (A7).
    - 24 Jun 2026: Model Armor for Agent Gateway GA.
    - 15 Jul 2026: Memory Profiles GA.
    - 1 Sep 2026: compute for sessions and Memory Bank is metered under the Agent Platform compute SKU.
    - 9 Sep 2026: Computer Use and Shell sandboxes GA.
    - Nov 2026: Agent Gateway for other clouds (CNCF-conformant Kubernetes outside Google Cloud) in limited preview on 11 Nov, and for GKE in preview on 12 Nov.
  - Source: Gemini Enterprise Agent Platform release notes, Google Cloud, 22 Apr–16 Nov 2026, https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The newest entry is now 16 Nov 2026, not 12 Nov. The 24 Jun Model Armor entry and the exact November days were added.

C34. Amazon Bedrock AgentCore became generally available on 13 October 2025. It is a set of modular services for running agents, usable with any framework or model.
  - Details:
    - The GA release added VPC and PrivateLink support, CloudFormation, resource tagging and A2A in Runtime, in nine regions.
    - Services listed in the Nov 2026 docs:
      - Harness: a managed agent loop behind a single API call, with one microVM per session.
      - Runtime.
      - Memory: short- and long-term, including episodic (announced 2 Dec 2025).
      - Gateway: turns APIs and Lambda functions into MCP tools, and connects existing MCP servers.
      - Identity: works with Cognito, Okta, Entra ID and Auth0; outbound calls can act for the user ("user-delegated") or as the agent itself ("autonomous").
      - Code Interpreter and Browser.
      - Observability, using OpenTelemetry.
      - Payments: the x402 and Machine Payments protocols, with Coinbase CDP and Stripe (Privy) wallets.
      - Evaluations, Optimization (recommendations and A/B tests), Policy and Registry.
    - Frameworks named: CrewAI, LangGraph, LlamaIndex, Google ADK, OpenAI Agents SDK and Strands.
  - Source: Amazon Bedrock AgentCore is now generally available, AWS, 13 Oct 2025, https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available ; What is Amazon Bedrock AgentCore?, AWS docs, undated, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html [type: company-blog, docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The GA post names five frameworks, without Strands; the docs add Strands. The user-delegated and autonomous modes are from https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html. Episodic memory is from the 2 Dec 2025 post cited in C37.

C35. Each AgentCore Runtime session runs in its own microVM with isolated CPU, memory and filesystem. A session ends after 15 minutes idle or 8 hours in total; the microVM is then destroyed and its memory wiped, so session state is not durable.
  - Details:
    - Sessions are keyed by `runtimeSessionId` (Runtime assigns one if you leave it empty) and move through the states Active, Idle and Terminated. Reusing an ID after termination gets a fresh environment.
    - Use AgentCore Memory for anything that must survive.
    - Runtimes are versioned; V1 is created automatically. You call them through endpoints: `DEFAULT` tracks the latest version, and custom endpoints serve dev, test and prod and allow rollback.
    - Protocols: HTTP, MCP, A2A and WebSocket bidirectional streaming (`InvokeAgentRuntimeWithWebSocketStream`).
    - Inbound auth: IAM SigV4 or OAuth 2.0, configured with an OIDC discovery URL and allowed audiences and clients.
  - Source: How it works (microVMs), AWS docs, undated, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C36. AgentCore Runtime added two compute options in 2026: platform version V2 (microVMs restored from a snapshot) and Runtime Instances (EC2-backed, with sessions of up to 14 days).
  - Details:
    - V2:
      - Restores a prepared snapshot, so cold starts stay consistent. Creating or updating a V2 runtime takes several minutes, against seconds on V1.
      - Allows container images up to 10 GB compressed (V1 allows 2 GB).
      - The container must report healthy on `/ping` within 120 s.
      - Default allocation is 2 vCPU and 8 GB per session, billed per second for what is actually used, with no burst above that.
      - Alternatively, set a committed baseline (`minimumMemoryInMiB` from 1024 to 8192, with 1 vCPU per 4 GB) that can burst to 4×, up to 8 vCPU and 32 GB.
      - Several of these V2 options (10 GB images, committed baselines, a build warmup hook) appear in the November 2026 release notes.
    - Runtime Instances (6 Aug 2026):
      - Persistent EC2 hosts where several agents share a session filesystem for up to 14 days.
      - Support GPUs and OS access (Linux on ARM64 and x86_64 at launch).
      - Cost EC2 pricing plus a management fee.
      - Launched in nine regions; the November 2026 release notes add six more (US West N. California, London, Paris, Stockholm, Seoul and Canada Central).
  - Source: How it works (microVMs), AWS docs, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html ; Runtime instances: persistent compute for production AI agents on Amazon Bedrock AgentCore, AWS News Blog, 6 Aug 2026, https://aws.amazon.com/blogs/aws/runtime-instances-persistent-compute-for-production-ai-agents-on-amazon-bedrock-agentcore/ ; AgentCore release notes, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html [type: docs, company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected. The file said Runtime Instances are "available in nine regions". That was true at launch, but November 2026 added six more. The V2 timing and release-note details were added.

C37. AgentCore Policy enforces deterministic rules on every tool call at the Gateway, and AgentCore Evaluations scores live agent behaviour. Both entered preview on 2 December 2025 and became generally available in March 2026.
  - Details:
    - Policy: rules written in natural language are converted to Cedar. The current docs say rules can be written in natural language or in Dogwood, a policy language compatible with Cedar.
    - Evaluations:
      - 13 built-in evaluators (for example helpfulness, tool selection and accuracy) plus custom model-based scoring.
      - Results appear in CloudWatch.
      - It reads Strands and LangGraph traces through OpenTelemetry or OpenInference.
    - Other 2026 additions in the release notes:

      | Month | Change |
      |---|---|
      | Apr | Harness public preview; Registry preview |
      | May | Payments preview |
      | Jun | Harness GA; Batch Evaluations, A/B testing and Recommendations GA; default quota of 5,000 active session workloads in us-east-1 and us-west-2 (2,500 elsewhere) |
      | Aug | AWS Agent Registry GA; Runtime Instances compute type |
      | Oct | AgentCore CLI v1.0 |

  - Source: Amazon Bedrock AgentCore now includes Policy (preview), Evaluations (preview) and more, AWS, 2 Dec 2025, https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-bedrock-agentcore-policy-evaluations-preview ; AgentCore release notes, AWS docs, Mar–Nov 2026, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html ; What is Amazon Bedrock AgentCore? (Dogwood), https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html [type: company-blog, docs]
  - Confidence: high (the release notes give months, not days). Volatile: yes. Relevance: useful.
  - Verified: confirmed. The 2 Dec 2025 post also announced episodic memory, bidirectional streaming in Runtime and custom claims in Identity. The Evaluations preview opened in us-east-1, us-west-2, Sydney and Frankfurt.

C38. Microsoft Agent Framework (MAF) is the open-source (MIT) successor to both Semantic Kernel and AutoGen. Microsoft announced it on 1 October 2025; it reached Release Candidate on 19 February 2026 and 1.0 GA for .NET and Python on 3 April 2026.
  - Details:
    - Packages: `agent-framework` on PyPI and `Microsoft.Agents.AI` on NuGet.
    - Stable at 1.0:
      - Agents, with connectors for Foundry, Azure OpenAI, OpenAI, Claude, Bedrock, Gemini and Ollama.
      - Middleware.
      - Memory and context providers: Foundry Agent Service, Mem0, Redis and Neo4j.
      - Graph workflows with checkpointing and hydration.
      - Orchestration patterns: sequential, concurrent, handoff, group chat and Magentic-One.
      - Declarative YAML agents and workflows, MCP, and migration assistants for Semantic Kernel and AutoGen.
      - A2A was listed, with A2A 1.0 support "coming soon".
    - In preview at 1.0: DevUI, Foundry hosted agents, AG-UI (with CopilotKit and ChatKit adapters), skills, the Copilot SDK and Claude Code SDK as harnesses, and the Agent Harness.
    - At Build 2026 (2 Jun), the harness, the Copilot SDK and Claude Agent SDK integrations, and the multi-agent patterns including Magentic-One were listed as stable.
    - Latest releases: python-1.26.0 (13 Nov 2026) and dotnet-1.28.0 (6 Nov 2026). Python 3.11 or later has been required since python-1.25.0 (7 Nov 2026).
    - The repo has about 14.7k stars.
    - Date discrepancy: InfoQ dates 1.0 to 2 April; Microsoft's own post says 3 April.
  - Source: Introducing Microsoft Agent Framework, Microsoft Foundry Blog, 1 Oct 2025, https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/ ; Microsoft Agent Framework reaches Release Candidate, 19 Feb 2026, https://devblogs.microsoft.com/foundry/microsoft-agent-framework-reaches-release-candidate/ ; Microsoft Agent Framework version 1.0, 3 Apr 2026, https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/ ; What's new in Microsoft Foundry (Build 2026), 2 Jun 2026, https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-build-2026/ ; Releases, https://github.com/microsoft/agent-framework/releases [type: company-blog, repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. Microsoft's own posts overlap on one point: the 1.0 post already lists Magentic-One as stable, and the Build post lists it again among the stable patterns. The 1 Oct 2025 post says Semantic Kernel and AutoGen stay supported and names no licence; the repo shows MIT. The repo README links migration guides but doesn't itself use the word "successor"; the AutoGen and Semantic Kernel READMEs do (C40).

C39. At Build 2026 (2 June 2026) Microsoft listed MAF's agent harness (with skills, memory and middleware), its integrations with the GitHub Copilot SDK and the Claude Agent SDK, and its multi-agent orchestration patterns as stable. File-system tools, memory tools and a deep-research agent stayed in preview.
  - Details:
    - The integrations let MAF orchestrations hand work to the Copilot SDK's and the Claude Agent SDK's own loops.
    - In Python the harness is created with `create_harness_agent()`. python-1.26.0 (13 Nov 2026) added a `loop_return_final_only` option to it, and made the Hyperlight integration apply a 30-second execution budget by default.
    - InfoQ (3 Aug 2026) reports a detailed GA feature list, saying which capabilities are on by default and which are opt-in, and a runaway-loop comparison with the Copilot SDK. I found no Microsoft page with those details, so they are under "Dropped or unverified claims".
  - Source: What's new in Microsoft Foundry (Build 2026), Microsoft Foundry Blog, 2 Jun 2026, https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-build-2026/ [type: company-blog] ; Releases, microsoft/agent-framework, 13 Nov 2026, https://github.com/microsoft/agent-framework/releases [type: repo] ; Microsoft Agent Framework harness GA, InfoQ, 3 Aug 2026, https://infoq.com/news/2026/08/agent-framework-harness-ga [type: news] [secondary]
  - Confidence: high for the stable status (Microsoft); low for the InfoQ-only details. Volatile: yes. Relevance: useful.
  - Verified: corrected. The claim was narrowed to what Microsoft itself states. The default-on and opt-in feature lists, the "GA alongside Foundry Hosted Agents" wording and the 40-versus-300 round-trip comparison come only from InfoQ, and moved to Dropped. Microsoft's Foundry blog index, read 16 Nov 2026, has no harness GA post.

C40. AutoGen's GitHub repository is archived and no longer maintained. Semantic Kernel's README now sends users to Microsoft Agent Framework.
  - Details:
    - AutoGen: the banner says there are no bug fixes, security fixes, new features or support, and warns that vulnerabilities may stay unfixed. New users should start with MAF, which the page calls AutoGen's enterprise-ready successor, and a migration guide is linked. About 61.9k stars; code under MIT, docs under CC-BY-4.0.
    - Semantic Kernel: the README says it is now Microsoft Agent Framework, calls MAF its successor, and says MAF 1.0 has stable APIs and a long-term support commitment. About 28.8k stars; MIT.
    - Neither page gives an end-of-support date.
  - Source: microsoft/autogen README, Microsoft, undated (viewed 16 Nov 2026), https://github.com/microsoft/autogen ; microsoft/semantic-kernel README, https://github.com/microsoft/semantic-kernel [type: repo]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C41. Microsoft Foundry Agent Service runs "hosted agents": your own container (built with MAF, LangGraph or LangChain, Semantic Kernel or custom code) in a per-session, VM-isolated sandbox whose `$HOME` and `/files` persist. Compute is released after an idle timeout and restored when the session resumes. Microsoft's Build 2026 post said hosted agents were expected to reach general availability by early July 2026. I found no Microsoft GA announcement; only InfoQ reports GA [secondary].
  - Details:
    - Hosting (Microsoft Learn, page updated 11 Nov 2026):
      - Each deployed agent gets its own Microsoft Entra ID agent identity and a dedicated endpoint. When a user invokes it through a Microsoft 365 channel, it can call downstream services on the user's behalf with OAuth On-Behalf-Of.
      - The idle timeout is configurable from 2 to 240 minutes (default 15). After it, compute is released and session state is kept; a session is deleted after 30 days of inactivity.
      - Sandbox sizes: 0.5 vCPU with 1 GiB, 1 vCPU with 2 GiB, or 2 vCPU with 4 GiB. Billing is for CPU and memory used during active sessions.
      - Private networking through a customer virtual network. The page listed 31 regions on 16 Nov 2026. Python and C# are supported.
      - Agent versions are immutable, and an endpoint serves one version with no traffic splitting.
    - Protocols: Responses (OpenAI-compatible, with platform-managed history), Invocations (any JSON), and Invocations over WebSocket for voice. Activity is used for Teams and Microsoft 365 and is bridged from Responses automatically. A2A v1.0 is GA and v0.3 is in preview.
    - In public preview at Build 2026 (2 Jun):
      - Memory: procedural, user and session memory. Procedural memory showed early Tau-bench gains of 7–14% absolute success at near-baseline cost (company-reported).
      - Routines: agents run on a schedule.
      - Toolboxes: one managed MCP endpoint for tools, skills and MCP clients.
      - Skills, tool search, and tracing and evaluations across frameworks.
    - The Build post said publishing agents to Teams and Microsoft 365 Copilot was planned to reach GA in June 2026; I did not confirm that it did.
  - Source: Hosted agents in Foundry Agent Service, Microsoft Learn, updated 11 Nov 2026, https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents [type: docs] ; What's new in Microsoft Foundry (Build 2026), Microsoft Foundry Blog, 2 Jun 2026, https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-build-2026/ [type: company-blog] ; InfoQ, 3 Aug 2026, https://infoq.com/news/2026/08/agent-framework-harness-ga [type: news] [secondary]
  - Confidence: high for the hosting details (Microsoft Learn); low for the GA date. Volatile: yes. Relevance: useful.
  - Verified: corrected (substantially). (1) "Suspended between turns" was wrong: compute is released only after the idle timeout. (2) The isolation, identity, region, sizing and protocol details now come from the Learn page. (3) "Azure Developer Compute", "pre-built snapshots start sessions in under 100 ms", "about 20 regions", "GA in June 2026" and "Teams and Microsoft 365 publishing GA in June 2026" were not found on any Microsoft page and moved to Dropped. The page actually lists 31 regions.

C42. CrewAI is a standalone Python framework with its own primitives for agents, tasks, crews, flows and tools. Its two main abstractions are Crews (agents with roles working on tasks together) and Flows (event-driven, stateful workflows). It was at 1.15.41 on 12 November 2026.
  - Details:
    - Crews run in a sequential process or a hierarchical one, where an automatically assigned manager plans, delegates and checks work.
    - Recent releases: 1.15.38 (8 Nov 2026) made `gpt-6-luna` the default model and tagged evaluation spans. 1.15.41 keeps earlier step outputs when resuming after human feedback.
    - The commercial CrewAI AMP suite adds deployment, tracing and governance.
    - About 61.0k stars; MIT; needs Python 3.10 or later, below 3.14.
    - CrewAI claims more than 100,000 developers certified through its courses (vendor claim).
  - Source: crewAIInc/crewAI README and Releases, CrewAI, Nov 2026, https://github.com/crewAIInc/crewAI and https://github.com/crewAIInc/crewAI/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected (wording). The current README calls CrewAI standalone, with its own primitives, but doesn't mention LangChain at all, so "not built on LangChain" was replaced with the README's own description. Versions, dates and the other figures are confirmed.

C43. LlamaIndex spun Workflows out as a standalone, event-driven orchestration library on 30 June 2025. It has since refocused the main LlamaIndex project on document parsing and extraction.
  - Details:
    - Packages: `llama-index-workflows` (Python) and `@llamaindex/workflow-core` (TS).
    - Design: async, event-driven steps. You subclass `Workflow`; `@step` functions consume and emit events, from `StartEvent` to `StopEvent`.
    - It has typed state, resource injection, and OpenTelemetry through `llama-index-instrumentation`. The old `llama_index` import paths still re-export it.
    - The Python repo now lives at run-llama/llama-agents (about 467 stars). Durability is pluggable: runs can be saved to and resumed from a file or a database. `llamactl` deploys to LlamaParse, AWS Bedrock AgentCore or your own infrastructure.
    - The `llama_index` README (52.9k stars, MIT) calls LlamaIndex "the document processing platform for AI".
  - Source: Announcing Workflows 1.0, LlamaIndex, 30 Jun 2025, https://www.llamaindex.ai/blog/announcing-workflows-1-0-a-lightweight-framework-for-agentic-systems [type: company-blog] ; run-llama/llama-agents README, https://github.com/run-llama/workflows-py ; run-llama/llama_index README, https://github.com/run-llama/llama_index [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The class and decorator names come from the llama-agents README example (`class HelloWorkflow(Workflow)`, `@step`, `StartEvent` to `StopEvent`), not from the 1.0 post, which doesn't show them.

C44. Pydantic AI (MIT) reached v1.0.0 on 4 September 2025 and v2.0.0 on 23 June 2026. The latest release is v2.69.0 (dated 16 November 2026), and the v1 line still receives security backports.
  - Details:
    - Features:
      - Typed agents, dependency injection through `RunContext`, and validated structured output.
      - Pydantic Graph for typed graph control flow.
      - OpenTelemetry instrumentation, with Logfire as a backend.
      - Pydantic Evals, which grades outputs and tool trajectories.
      - Built-in tool approval.
      - Durable execution with nine engines: Temporal, DBOS, Prefect, Restate, AWS Lambda, Airflow, Absurd, pgtask and Azure Durable Task.
    - Breaking changes in v2:
      - The default `end_strategy` changed from `'early'` to `'graceful'`.
      - The bare `openai:` prefix now uses the Responses API.
      - `builtin_tools` was renamed `native_tools`, and `OpenAIModel` was renamed `OpenAIChatModel`.
      - Provider extras such as bedrock, groq and mistral are no longer in a bare install.
      - `pydantic_graph.persistence` was removed.
    - v2.68.0 (11 Nov 2026) added `GoogleDecisionsModel`, `RequestInput` for in-run approvals, and durable sub-agent delegation as Temporal and DBOS child workflows.
    - v1.107.10 (4 Nov 2026) shipped the same security fixes as v2.66.0.
    - About 21.2k stars.
  - Source: Pydantic AI changelog, Pydantic, https://pydantic.dev/docs/ai/project/changelog/ ; pydantic/pydantic-ai README and Releases, https://github.com/pydantic/pydantic-ai and https://github.com/pydantic/pydantic-ai/releases [type: docs, repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected. The latest release is now v2.69.0, which GitHub marks Latest, not v2.68.0. The nine engines are named, and the v2.68.0 contents were added. The changelog page on pydantic.dev lags GitHub (its newest entry is v2.60.0), so the release facts come from the GitHub releases page.

C45. DBOS provides durable execution as a library. Workflows and steps are ordinary decorated Python functions, checkpointed in Postgres (SQLite works for local examples), and DBOS has first-party integrations for the OpenAI Agents SDK and Pydantic AI.
  - Details:
    - Core features:
      - Decorators `@DBOS.workflow()` and `@DBOS.step()`.
      - Durable queues with concurrency and rate limits.
      - Forking a workflow from a chosen step (`DBOS.fork_workflow()`).
      - Exactly-once event processing (using the workflow ID as an idempotency key), durable sleep and notifications.
    - OpenAI Agents SDK: install with `pip install dbos dbos-openai-agents`. `DBOSRunner.run` and `run_sync` replace `Runner.run` and `Runner.run_sync`. Tools and guardrails become durable steps when you decorate them with `@DBOS.step` (or `@DBOS.workflow()` for sub-workflows). Define workflows and agents before `DBOS.launch()`.
    - Pydantic AI: attach `DBOSDurability()` through `capabilities`, then call `agent.run()` inside your own `@DBOS.workflow`. Model requests and MCP calls become steps. The older `DBOSAgent` wrapper is deprecated and will be removed in v3.
    - Limitations (from Pydantic AI's DBOS page):
      - Streaming is buffered, not live.
      - Set the provider's `max_retries=0` and turn off transport retries, so the engine owns retries.
      - Pickled payloads should stay under about 2 MB.
      - Agent names and toolset IDs must be stable.
      - Changing the workflow's structure changes the DBOS application version.
    - dbos-transact-py has about 1.7k stars; MIT.
  - Source: dbos-inc/dbos-transact-py README, DBOS, https://github.com/dbos-inc/dbos-transact-py ; OpenAI Agents integration, DBOS docs, https://docs.dbos.dev/integrations/openai-agents ; DBOS durable execution, Pydantic docs, https://pydantic.dev/docs/ai/capabilities/durable_execution/dbos/ [type: repo, docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected. (1) In the OpenAI integration, tools and guardrails become steps only when you decorate them. (2) The limitations list comes from the Pydantic AI DBOS page, not the OpenAI integration page. (3) SQLite appears in the OpenAI integration example, and Postgres is recommended for production; the README itself mentions only Postgres.

C46. Hugging Face smolagents has two agent types: a CodeAgent writes each action as a Python snippet, and a ToolCallingAgent emits JSON tool calls. The project says code actions take about 30% fewer steps.
  - Details:
    - The README's "30% fewer steps (and LLM calls)" claim cites the CodeAct paper (arXiv 2402.01030, ICML 2024). The paper's introduction says CodeAct needed up to 30% fewer actions on its M3ToolEval benchmark, and its abstract reports up to 20% higher success rates across 17 LLMs.
    - Sandboxes: E2B, Blaxel and Modal (managed) and Docker (self-hosted). The built-in `LocalPythonExecutor` is explicitly not a security sandbox.
    - Recent releases:
      - v1.25.0 (14 May) fixed a high-impact vulnerability in the remote executors, set `allow_pickle` to False by default in internal calls, and removed legacy no-prefix pickle support.
      - v1.26.0 (29 May) removed the remote WasmExecutor. The page shows no year, but the release order (v1.23.0 on 17 Nov, v1.24.0 on 16 Jan, v1.25.0 on 14 May, v1.26.0 on 29 May) places it in 2026.
    - Works with many model sources: transformers, Ollama, Hugging Face inference providers, LiteLLM, OpenAI-compatible servers, Azure and Bedrock. Tools and agents can be shared on the Hub.
    - About 30.4k stars; Apache-2.0.
  - Source: huggingface/smolagents README and Releases, Hugging Face, https://github.com/huggingface/smolagents ; Executable Code Actions Elicit Better LLM Agents, arXiv 2402.01030v4, https://arxiv.org/html/2402.01030v4 [type: repo, paper]
  - Confidence: high for the concepts; high for the 2026 year (inferred from release order). Volatile: yes. Relevance: useful.
  - Verified: corrected. (1) v1.25.0 did not turn pickle off everywhere: the notes say `allow_pickle` now defaults to False "in internal calls". (2) The CodeAct paper was read; its "up to 30% fewer actions" is specific to M3ToolEval. (3) The release order supports the 2026 date.

C47. DSPy (MIT) treats LM pipelines, agent loops included, as programs whose prompts and weights are tuned against a metric. DSPy 3.5.0 (10 November 2026) changed enough defaults that already-optimised programs should be re-evaluated.
  - Details:
    - 3.5.0:
      - `dspy.RLM`, `dspy.Flex` and `dspy.GEPA` are no longer experimental.
      - ReActV2 becomes `dspy.ReAct`; the old name stays as a deprecated alias until 3.6.
      - LiteLLM and the OpenAI library become optional, replaced by the native lm15 engine.
      - XMLAdapter becomes the default adapter, which changes prompts even when signatures don't change.
    - 3.4.0 (25 Sep) added experimental decision types (a Boolean type, `Choice`, `Score`) and `dspy.LocalInterpreter`, for trusted code only (not a security sandbox).
    - About 39.1k stars.
  - Source: stanfordnlp/dspy README and Releases, Stanford NLP, Sep–Nov 2026, https://github.com/stanfordnlp/dspy/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

C48. AWS's Strands Agents is "model-driven": the model plans and picks tools inside a minimal loop. It is now a Python and TypeScript monorepo (strands-agents/harness-sdk), at python/v1.65.0 and typescript/v1.25.0 on 13 November 2026.
  - Details:
    - Strands 1.0 (15 Jul 2025) added:
      - Agents-as-tools, and handoffs to a human through the `handoff_to_user` tool.
      - Swarms that share memory, and graphs with conditional routing.
      - A2A, with agent cards generated automatically.
      - `SessionManager`, which saves conversations to files or S3.
      - Async streaming through `stream_async`.
    - Amazon Q Developer and AWS Glue used it in production before its public release. At 1.0, AWS reported more than 2,000 stars and more than 150K PyPI downloads.
    - The current README lists:
      - Lifecycle controls: turn limits, token budgets, cancellation and stop reasons.
      - Guardrails, hooks, steering handlers and evals.
      - Providers: Bedrock, Anthropic, OpenAI, Gemini and Ollama.
      - `create_harness()` (Python) and `createHarness()` (TypeScript).
    - About 9.2k stars; Apache-2.0.
  - Source: Introducing Strands Agents 1.0, AWS Open Source Blog, 15 Jul 2025, https://aws.amazon.com/blogs/opensource/introducing-strands-agents-1-0-production-ready-multi-agent-orchestration-made-simple/ [type: company-blog] ; strands-agents/harness-sdk README and Releases, https://github.com/strands-agents/harness-sdk [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (on the releases page python/v1.65.0 is marked Latest, and typescript/v1.25.0 adds `SageMakerDecisionModel`).

C49. Mastra is a TypeScript agent framework from a team that previously worked together at Gatsby. It reached 1.0 on 20 January 2026.
  - Details:
    - 1.0 added:
      - Server adapters for Express, Hono, Fastify and Koa.
      - Composite storage, with a separate backend per domain.
      - Support for AI SDK v6, including `LanguageModelV3` and `ToolLoopAgent`.
      - A codemod for migration: `npx @mastra/codemod@latest v1`.
    - Numbers Mastra reported at 1.0: more than 300k weekly npm downloads, about 19.8k stars and more than 300 contributors.
    - Production users named: Replit (Agent 3), PayPal, Sanity, Marsh McLennan, Range and Counsel Health.
    - Workflows chain with `.then()`, `.branch()` and `.parallel()`, and can suspend and resume for human input. It also has memory (including "Observational Memory"), RAG, evals and MCP server support.
    - License: Apache-2.0 for the core, with the Mastra Enterprise License for code in `ee/` directories (free for development and testing, licensed for production).
    - About 29.6k stars on 16 Nov 2026; Y Combinator W25.
  - Source: Announcing Mastra 1.0, Mastra, 20 Jan 2026, https://mastra.ai/blog/announcing-mastra-1 [type: company-blog] ; mastra-ai/mastra README, https://github.com/mastra-ai/mastra [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The Gatsby history is from the 1.0 post; the README doesn't mention it.

C50. Agno (Apache-2.0) pairs agents, teams and workflows with AgentOS, a runtime that serves them as durable services. v3.2.0 (12 November 2026) moved its A2A support to the v1.0 protocol.
  - Details:
    - AgentOS includes a built-in API and MCP server, authentication and roles, resume and replay, scheduling, durable execution and human approval. Its template uses PostgreSQL for conversations, memory and platform activity.
    - v3.2.0:
      - A2A v1.0 (on the official `a2a-sdk` 1.x) is a breaking change: upgrade server and client together, and the `/v1/message:*` and `/v1/tasks:*` routes are gone. Standard v0.3 clients still work through a compatibility layer by default.
      - The default `OSManager.tool_call_limit` rose from 8 to 24, and `num_history_runs` fell from 7 to 5.
      - `ClaudeAgent` and `CodexAgent` harness agents can now be saved as components.
    - About 43.2k stars.
  - Source: agno-agi/agno README and Releases, Agno, Oct–Nov 2026, https://github.com/agno-agi/agno and https://github.com/agno-agi/agno/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed (the v0.3 compatibility note and the removed routes were added from the release notes).

C51. Letta (formerly MemGPT, Apache-2.0) builds stateful agents whose memory persists and is edited by the agent itself. In 2026 it retired its V1 API server and moved active work to Letta Code, a "stateful agent harness".
  - Details:
    - letta-ai/letta: the retired V1 server sits on an archive branch. About 25.5k stars.
    - letta-code:
      - Memory blocks carry what the agent learns into its system prompt, which the agent can rewrite.
      - MemFS tracks all context in git.
      - Skills load from global, project and agent-scoped locations.
      - Background subagents: general, forked and recall.
      - Sleep-time compute, now called "dreaming".
      - Hooks, permissions and cron schedules.
      - Letta Cloud stores memory and identity.
      - AgentFile (`.af`) export was removed.
      - About 3.9k stars.
  - Source: letta-ai/letta README, Letta, https://github.com/letta-ai/letta ; letta-ai/letta-code README, https://github.com/letta-ai/letta-code [type: repo]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

C52. Vercel's AI SDK 7 (25 June 2026) added durable, resumable agents (`WorkflowAgent` in `@ai-sdk/workflow`) on top of the `ToolLoopAgent` abstraction. It also added per-tool approval rules, with an optional HMAC-signed mode that blocks forged approvals.
  - Details:
    - Other additions:
      - `HarnessAgent` (experimental) drives harnesses such as Claude Code, Codex and Pi behind one API.
      - MCP Apps separate model-visible tools from app-only tools and render app UIs in sandboxed iframes.
      - Experimental realtime voice that works across providers (OpenAI, Google and xAI).
      - One `registerTelemetry` call covers all SDK functions, through OpenTelemetry and the `ai:telemetry` channel.
      - When a run is replayed, tool inputs and policies are validated again.
    - Migrate with `npx @ai-sdk/codemod v7`.
    - Vercel reports more than 16M weekly downloads.
    - `ToolLoopAgent` already existed in AI SDK 6; Mastra's January 2026 post shows this.
    - About 28.0k stars; Apache-2.0.
  - Source: AI SDK 7, Vercel, 25 Jun 2026, https://vercel.com/blog/ai-sdk-7 [type: company-blog] ; vercel/ai README and LICENSE, https://github.com/vercel/ai and https://github.com/vercel/ai/blob/main/LICENSE [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The LICENSE file is Apache License 2.0 (Vercel, Inc.). The December 2025 date for AI SDK 6, which rested on a secondary source, moved to Dropped.

C53. Haystack (from deepset, Apache-2.0) builds agents from components inside pipelines. v3.5.0 (10 November 2026) added a `StructuredOutputHook`, which re-prompts the model when its output fails the schema, and a `StepBudgetReminderHook`.
  - Details:
    - The Agent component has hooks `before_llm`, `before_tool` and `on_exit`. It tracks `step_count` and `token_usage`, and can run tool calls concurrently. `SkillToolset` reveals skills progressively.
    - Hayhooks serves pipelines and agents as REST or MCP endpoints.
    - `StructuredOutputHook` retries up to `max_retries` times (default 2), stores the result under `structured_output`, and stores None if every retry fails. `StepBudgetReminderHook` is experimental. `max_agent_steps` is now a reserved state key.
    - A 2.x line still gets patches (v2.31.1, a security release on 3 Nov).
    - About 27.0k stars. The README lists Apple, Meta, Databricks, NVIDIA, Airbus and Netflix among users.
  - Source: deepset-ai/haystack README and Releases, deepset, Nov 2026, https://github.com/deepset-ai/haystack [type: repo]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

C54. Temporal makes agents durable by running the agent loop in a deterministic Workflow and each model or tool call as an Activity. Each Activity's result is recorded in the event history, so after a crash the Workflow replays without calling the model again.
  - Details:
    - OpenAI Agents SDK integration: public preview on 30 Jul 2025, GA for Python on 23 Mar 2026.
    - How the integration works:
      - Package `temporalio-openai-agents`. Its 1.0.0 release moved imports from `temporalio.contrib.openai_agents` to `temporalio.openai_agents`.
      - Register `OpenAIAgentsPlugin` on the Client. `Runner.run` is then redirected so each model call runs as an Activity, configured with `ModelActivityParameters` (default `start_to_close_timeout` 60 s).
      - Use `activity_as_tool()` for tools that do I/O. `@function_tool` runs inside the Workflow, so it must be deterministic.
      - Use Continue-as-New for long conversations.
      - The MCP servers themselves are not made durable; each MCP operation runs as an Activity through a proxy.
      - Needs Python 3.10 or later and Temporal Python SDK 1.33.0 or later. Sandbox support is pre-release and streaming is experimental.
    - On 30 Oct 2026, Temporal listed GA integrations in the temporalio/ai-integrations repo:

      | Framework | Languages |
      |---|---|
      | Google ADK | Python, Go, TypeScript |
      | OpenAI Agents SDK | Python, TypeScript |
      | AWS Strands | Python, TypeScript |
      | LangGraph | Python |
      | LangSmith | Python, TypeScript |
      | AI SDK by Vercel | TypeScript |
      | Gemini SDK | Python |

    - Pydantic AI, Mastra and Braintrust have partner-built integrations.
    - Temporal server v1.32.2 came out on 2 Nov 2026. About 24.4k stars; MIT.
  - Source: Production-ready agents with the OpenAI Agents SDK + Temporal, Temporal, 30 Jul 2025 (GA update 23 Mar 2026), https://temporal.io/blog/announcing-openai-agents-sdk-integration ; OpenAI Agents SDK integration, Temporal docs, https://docs.temporal.io/develop/python/openai-agents ; You don't need to build a new reliability system for every AI framework, Temporal, 30 Oct 2026, https://temporal.io/blog/ai-framework-integrations ; temporalio/temporal README and Releases, https://github.com/temporalio/temporal [type: company-blog, docs, repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The replay-without-re-calling statement is from the 30 Oct 2026 post, which says recorded results are reused on replay; the 2025 post says only that Activity results are stored.

C55. Restate makes agents durable by journaling each step's result and replaying the journal after a failure, and ships thin adapters for the main agent SDKs. Its server is source-available under BSL 1.1, not open source.
  - Details:
    - Wrap LLM calls and tool side effects in `ctx.run` (TypeScript) or `ctx.run_typed` (Python).
    - Adapters:

      | Framework | Adapter |
      |---|---|
      | Vercel AI SDK | `durableCalls` middleware from `@restatedev/vercel-ai-middleware`, applied with `wrapLanguageModel` |
      | OpenAI Agents SDK | `DurableRunner.run` plus `@durable_function_tool` |
      | Google ADK | `RestatePlugin` |
      | Pydantic AI | `RestateAgent` |
      | LangChain | `RestateMiddleware` for `create_agent`; tool calls are not journaled automatically |

    - SDKs exist in TypeScript, Java/Kotlin, Python, Go and Rust. Restate also offers exactly-once messaging, durable timers and promises, and per-key state.
    - BSL 1.1 terms: each release converts to Apache-2.0 four years after it ships. Production use is allowed, except running a public Restate platform service for others.
    - About 4.7k stars.
  - Source: Durable agents, Restate docs, undated, https://docs.restate.dev/ai/patterns/durable-agents.md ; restatedev/restate README and LICENSE, https://github.com/restatedev/restate and https://github.com/restatedev/restate/blob/main/LICENSE [type: docs, repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The LICENSE file was read: BSL 1.1, change licence Apache 2.0 four years after release. Its additional use grant also allows internal platforms, and public workflow products whose users don't call Restate's APIs directly.

C56. Inngest builds durable agents from its step primitives. Each model or tool call wrapped in `step.run` is checkpointed and its result reused on replay; `step.waitForEvent` pauses for human approval; and `step.invoke` runs a sub-agent.
  - Details:
    - Only the failed step is retried. On resume, completed steps return their saved results, so keep random values, the current time and API calls inside steps.
    - Human-in-the-loop: `step.waitForEvent(event, if, timeout)`. Handle all three outcomes: approved, rejected and timed out.
    - Sub-agents: `step.invoke()` waits for the result; `step.sendEvent()` starts one and carries on.
    - Other primitives: `step.sandbox.create()` (beta; a Linux VM that you must clean up yourself) for model-written code; `step.score()` and `group.experiment()` for evaluation; `NonRetriableError`; idempotency keys for writes, sends and payments.
    - Limits:
      - 4 MiB per step result.
      - 32 MiB of run state.
      - Durable Endpoints are meant for short agent calls that answer within 60 s. The page gives this as a fit, not a stated hard limit.
    - Licence: the server and CLI are under SSPL, with delayed conversion to Apache-2.0. The SDKs (TS/JS, Python, Go, Kotlin/Java) are Apache-2.0.
    - About 6.0k stars.
  - Source: Durable agents, Inngest docs, undated, https://www.inngest.com/docs/learn/durable-agents ; inngest/inngest README, https://github.com/inngest/inngest [type: docs, repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected. The 60-second figure is guidance for when Durable Endpoints fit, not a documented limit. `step.sendEvent()` and the sandbox clean-up duty were added.

C57. Cloudflare's Agents SDK (npm `agents`, MIT) makes every agent instance a Durable Object. A Durable Object is a stateful compute unit addressable by name from anywhere, with its own strongly consistent SQLite-backed storage, alarms and WebSockets that can hibernate.
  - Details:
    - Features (README feature table and docs):
      - Persistent state, and callable (typed remote) methods.
      - Scheduling.
      - AI chat, with channels including voice, email, Slack and webhooks.
      - MCP server and client.
      - Sub-agents and workflows, plus human-in-the-loop approvals in chat.
      - Code Mode (the LLM writes TypeScript), sandboxed execution, a browser tool and x402 payments.
    - The 2026 docs describe a Lifecycle inside the object, with capabilities you add with `.use()` (WebSockets, State, Scheduler, `MCPClientManager`). The "harness" is the capability that runs the agent loop. The Pi harness runs the Pi agent loop durably, and its Pi Durable package is experimental (its API may change in minor releases).
    - SQLite-backed storage for Durable Objects is GA, including on the Workers Free plan within limits.
    - About 6.0k stars.
  - Source: Agents, Cloudflare docs, undated, https://developers.cloudflare.com/agents/ ; Durable Objects, Cloudflare docs, https://developers.cloudflare.com/durable-objects/ ; cloudflare/agents README, https://github.com/cloudflare/agents [type: docs, repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected. (1) The docs label the Pi Durable package experimental, not the harness capability as a whole. (2) "Through the Lifecycle job queue" is not in the docs and moved to Dropped. (3) The feature list was regrouped to match the README and docs. The Durable Object properties are confirmed on the Durable Objects page.

C58. Dapr Agents v1.0 became generally available on 23 March 2026 at KubeCon + CloudNativeCon Europe (Amsterdam). It is a Python framework built on Dapr whose workflow engine runs agent tasks durably.
  - Details:
    - The README says the workflow engine makes each agent task run to completion; a failed task is retried and recovers its state. `DurableAgent` appears in the README's code samples.
    - State persists in more than 30 databases (CNCF's figure). Agents collaborate over a shared message bus.
    - It provides SPIFFE-based identity and built-in observability, and lets you switch LLM providers without code changes.
    - It was developed over a year with NVIDIA and the Dapr community.
    - ZEISS Vision Care was scheduled to present, at KubeCon, a real-world implementation that extracts optical parameters from unstructured documents. CNCF says it drives critical business processes.
    - dapr/dapr-agents has about 776 stars; Apache-2.0.
    - The OpenAI Agents SDK has a `DaprSession` backend (C14).
  - Source: General availability of Dapr Agents delivers production reliability for enterprise AI, CNCF, 23 Mar 2026, https://www.cncf.io/announcements/2026/03/23/general-availability-of-dapr-agents-delivers-production-reliability-for-enterprise-ai/ [type: other] ; dapr/dapr-agents README, https://github.com/dapr/dapr-agents [type: repo]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: corrected. (1) The CNCF release doesn't name `DurableAgent` or say that each invocation runs as a Dapr workflow; the README speaks of agent tasks, so the wording was aligned to it. (2) ZEISS was announced as presenting at KubeCon, not as a confirmed production deployment. Date, event and figures are confirmed.

C59. Anthropic and the "12-factor agents" project give the same advice: start with direct model calls and your own control flow, and adopt a framework only for concrete benefits whose workings you understand.
  - Details:
    - Anthropic (19 Dec 2024):
      - Distinguish workflows (predefined code paths) from agents (the model directs its own steps).
      - Start with direct API calls. Framework abstractions can hide prompts and responses and invite unneeded complexity.
      - Five workflow patterns: prompt chaining, routing, parallelisation (sectioning and voting), orchestrator-workers, and evaluator-optimiser.
    - 12-factor agents (Dex Horthy, HumanLayer):
      - Own your prompts, context window and control flow.
      - Treat tools as structured outputs, and keep execution state and business state together.
      - Launch, pause and resume agents through simple APIs, and reach humans through tool calls.
      - Build small, focused agents, and treat the agent as a stateless reducer.
      - It argues that teams on frameworks often stall at 70–80% quality and then rewrite. This is the author's observation from talking with more than 100 SaaS builders, not a measured study.
    - The 12-factor repo has about 27.2k stars (code Apache-2.0, content CC BY-SA 4.0).
  - Source: Building effective agents, Anthropic, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents [type: company-blog] ; humanlayer/12-factor-agents, https://github.com/humanlayer/12-factor-agents [type: repo]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C60. Anthropic's lessons from running its multi-agent Research feature in production: long-running agents need resume-from-checkpoint, gradual "rainbow" deployments and full tracing, and they use far more tokens than chat.
  - Details:
    - Agents used about 4× the tokens of a chat, and multi-agent systems about 15×.
    - On BrowseComp, token usage alone explained 80% of the variance in performance, and three factors together explained 95% (the other two were the number of tool calls and the choice of model).
    - An Opus 4 lead with Sonnet 4 subagents beat a single Opus 4 agent by 90.2% on an internal research eval.
    - The lead agent waited for each batch of subagents to finish. This was simpler but became a bottleneck.
  - Source: How we built our multi-agent research system, Anthropic, 13 Jun 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

## Repositories and products

Star counts were read from GitHub repository pages on 16 November 2026 and are rounded as GitHub shows them. The researcher's figures were re-read on the same day. The last column gives the verifier's result for each row.

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified |
|---|---|---|---|---|---|---|---|
| LangGraph | https://github.com/langchain-ai/langgraph | Low-level graph runtime for stateful agents (Python) | langgraph 1.2.22, 14 Nov 2026 | MIT | ~45.0k (16 Nov 2026) | 1.0 on 22 Oct 2025; checkpointers, interrupts, time travel | confirmed |
| LangChain | https://github.com/langchain-ai/langchain | `create_agent` plus middleware on the LangGraph runtime | langchain 1.5.0, 11 Nov 2026 (langchain-core 1.8.1, 15 Nov 2026) | MIT | ~149.7k (16 Nov 2026) | Legacy APIs in `langchain-classic` | confirmed |
| LangSmith Agent Server | https://docs.langchain.com/langsmith/agent-server | Managed or self-hosted runtime for LangGraph agents | service; langgraph-cli 0.4.43, 12 Nov 2026 | proprietary | n/a | Formerly "LangSmith Deployment" | confirmed (licence label not checked) |
| OpenAI Agents SDK (Python) | https://github.com/openai/openai-agents-python | Lightweight multi-agent SDK | v0.24.0, 15 Oct 2026 (pre-release v0.24.0-alpha.8, 16 Nov 2026) | MIT | ~30.7k (16 Nov 2026) | Sandbox agents since 15 Apr 2026; native runtime in preview | confirmed |
| OpenAI Agents SDK (TypeScript) | https://github.com/openai/openai-agents-js | Same SDK for TS, with realtime voice | @openai/agents 0.22.0, 12 Nov 2026 | MIT | ~4.0k (16 Nov 2026) | alpha.3 adds `agent.decide()` | confirmed (GitHub's "Latest" badge is on `@openai/agents-extensions@0.22.0`) |
| OpenAI Responses + Conversations APIs | https://developers.openai.com/api/docs/guides/conversation-state | Stateful model API with durable conversations | service | proprietary | n/a | Assistants API shut down 26 Aug 2026 | confirmed |
| OpenAI AgentKit (Agent Builder, ChatKit, Connector Registry) | https://openai.com/index/introducing-agentkit/ | Visual builder, chat UI kit, connectors | launched 6 Oct 2025 | proprietary (Guardrails library open source) | n/a | Agent Builder and Evals shut down 30 Nov 2026; ChatKit remains | confirmed |
| Claude Agent SDK (Python) | https://github.com/anthropics/claude-agent-sdk-python | Claude Code's harness as a library | v0.2.183, 16 Nov 2026 | MIT code; use under Anthropic Commercial Terms | ~8.6k (16 Nov 2026) | Bundles a pinned Claude Code CLI | confirmed |
| Claude Agent SDK (TypeScript) | https://github.com/anthropics/claude-agent-sdk-typescript | Same SDK for TS (`@anthropic-ai/claude-agent-sdk`) | not shown on page | LICENSE.md plus Commercial Terms | ~1.9k (16 Nov 2026) | | confirmed (LICENSE.md contents not read) |
| Claude Managed Agents | https://platform.claude.com/docs/en/managed-agents/overview | Hosted agent harness (agent, environment, session, events) | public beta since 8 Apr 2026 (header `managed-agents-2026-04-01`) | proprietary | n/a | Tokens plus $0.08 per session-hour; MCP tunnels and dreaming in research preview | confirmed (research-preview note added) |
| Google ADK (Python) | https://github.com/google/adk-python | Code-first agent toolkit with graph workflows | v2.14.1, 12 Nov 2026 | Apache-2.0 | ~22.2k (16 Nov 2026) | 2.0 GA 19 May 2026; Go and TS 2.0 GA later | confirmed |
| Google ADK (Java) | https://github.com/google/adk-java | Java version of ADK | v1.14.0, 2 Nov 2026 | not checked | not checked | Workflow nodes (marked experimental in v1.12.0); no 2.0 on the first releases page | confirmed (only page 1 of 3 of the releases was read) |
| Gemini Enterprise Agent Platform: Agent Runtime | https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes | Managed platform (successor to Vertex AI; Agent Runtime was Agent Engine) | renamed 22 Apr 2026; latest release note 16 Nov 2026 | proprietary | n/a | Operations up to 7 days; Memory Bank; Agent Gateway GA 18 Jun 2026 | corrected: newest release note is 16 Nov 2026, not 12 Nov |
| Amazon Bedrock AgentCore | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html | Modular managed agent services | GA 13 Oct 2025; AgentCore CLI v1.0, Oct 2026 | proprietary | n/a | microVM sessions up to 8 h; Runtime Instances up to 14 days (15 regions after the Nov 2026 expansion) | confirmed (region note added) |
| Microsoft Agent Framework | https://github.com/microsoft/agent-framework | Successor to SK and AutoGen (.NET, Python) | python-1.26.0, 13 Nov 2026; dotnet-1.28.0, 6 Nov 2026 | MIT | ~14.7k (16 Nov 2026) | 1.0 GA 3 Apr 2026 | confirmed |
| Microsoft Foundry Agent Service | https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents | Managed hosting for prompt and hosted agents | hosted agents: GA expected by early July 2026 (Microsoft, 2 Jun); GA reported by InfoQ only | proprietary | n/a | One VM-isolated sandbox per session; Responses, Invocations (HTTP and WebSocket), Activity and A2A protocols | corrected: GA date not confirmed by Microsoft; isolation and protocols from the Learn page |
| AutoGen | https://github.com/microsoft/autogen | Microsoft Research multi-agent framework | archived; no release shown | MIT code, CC-BY-4.0 docs | ~61.9k (16 Nov 2026) | No fixes; points to MAF | confirmed |
| Semantic Kernel | https://github.com/microsoft/semantic-kernel | Microsoft's earlier LLM SDK | not shown on page | MIT | ~28.8k (16 Nov 2026) | README says it is now MAF | confirmed |
| CrewAI | https://github.com/crewAIInc/crewAI | Role-based Crews plus event-driven Flows | 1.15.41, 12 Nov 2026 | MIT | ~61.0k (16 Nov 2026) | Commercial AMP suite | confirmed |
| LlamaIndex | https://github.com/run-llama/llama_index | Data framework, now focused on document processing | not shown on page | MIT | ~52.9k (16 Nov 2026) | | confirmed |
| LlamaIndex Workflows (llama-agents) | https://github.com/run-llama/workflows-py | Event-driven, async workflow engine | 1.0 milestone 30 Jun 2025; current version not shown | MIT | ~467 (16 Nov 2026) | Repo now named run-llama/llama-agents; `llamactl` deploy | confirmed |
| Pydantic AI | https://github.com/pydantic/pydantic-ai | Typed Python agent framework | v2.69.0, 16 Nov 2026 (v2.68.0, 11 Nov 2026) | MIT | ~21.2k (16 Nov 2026) | v2.0.0 23 Jun 2026; nine durable engines | corrected: latest is v2.69.0 |
| smolagents | https://github.com/huggingface/smolagents | Code-writing agents (CodeAgent) | v1.26.0, 29 May 2026 (year from release order) | Apache-2.0 | ~30.4k (16 Nov 2026) | LocalPythonExecutor is not a sandbox | confirmed |
| DSPy | https://github.com/stanfordnlp/dspy | Programming and optimising LM programs | 3.5.0, 10 Nov 2026 | MIT | ~39.1k (16 Nov 2026) | GEPA no longer experimental | confirmed |
| Strands Agents (harness-sdk) | https://github.com/strands-agents/harness-sdk | AWS model-driven agent SDK (Python and TS) | python/v1.65.0 and typescript/v1.25.0, 13 Nov 2026 | Apache-2.0 | ~9.2k (16 Nov 2026) | 1.0 on 15 Jul 2025 | confirmed |
| Mastra | https://github.com/mastra-ai/mastra | TypeScript agent framework | 1.0 on 20 Jan 2026; current version not shown | Apache-2.0 core; Mastra Enterprise License for `ee/` | ~29.6k (16 Nov 2026) | Users include Replit, PayPal | confirmed |
| Agno | https://github.com/agno-agi/agno | Agents, teams, workflows plus the AgentOS runtime | v3.2.0, 12 Nov 2026 | Apache-2.0 | ~43.2k (16 Nov 2026) | A2A v1.0 | confirmed |
| Letta | https://github.com/letta-ai/letta | Stateful-agent platform (formerly MemGPT) | V1 server retired; version not shown | Apache-2.0 | ~25.5k (16 Nov 2026) | Work moved to letta-code | confirmed |
| Letta Code | https://github.com/letta-ai/letta-code | Stateful agent harness | not shown | Apache-2.0 | ~3.9k (16 Nov 2026) | MemFS, "dreaming" | confirmed |
| Vercel AI SDK | https://github.com/vercel/ai | TypeScript AI toolkit (ToolLoopAgent, WorkflowAgent) | AI SDK 7, 25 Jun 2026 (7.x) | Apache-2.0 | ~28.0k (16 Nov 2026) | More than 16M weekly downloads (Vercel) | confirmed (licence read from the LICENSE file) |
| Haystack | https://github.com/deepset-ai/haystack | Pipelines plus an Agent component | v3.5.0, 10 Nov 2026 | Apache-2.0 | ~27.0k (16 Nov 2026) | Hayhooks serves pipelines over REST or MCP | confirmed |
| Temporal | https://github.com/temporalio/temporal | Durable-execution server | v1.32.2, 2 Nov 2026 | MIT | ~24.4k (16 Nov 2026) | OpenAI Agents SDK integration GA 23 Mar 2026 | confirmed |
| Restate | https://github.com/restatedev/restate | Journal-based durable-execution server | not shown | BSL 1.1 (becomes Apache-2.0 after 4 years) | ~4.7k (16 Nov 2026) | Adapters for 5 agent SDKs | confirmed (LICENSE read) |
| DBOS Transact (Python) | https://github.com/dbos-inc/dbos-transact-py | Postgres-backed durable workflows library | not shown | MIT | ~1.7k (16 Nov 2026) | `dbos-openai-agents` | confirmed |
| Inngest | https://github.com/inngest/inngest | Durable step-function platform | not shown | SSPL with delayed Apache-2.0 (server); Apache-2.0 (SDKs) | ~6.0k (16 Nov 2026) | 4 MiB step and 32 MiB run limits | confirmed |
| Cloudflare Agents | https://github.com/cloudflare/agents | Agents SDK on Durable Objects | not shown | MIT | ~6.0k (16 Nov 2026) | SQLite per agent instance | confirmed |
| Dapr Agents | https://github.com/dapr/dapr-agents | Durable agents on the Dapr runtime | 1.0 GA 23 Mar 2026; current version not shown | Apache-2.0 | ~776 (16 Nov 2026) | CNCF project | confirmed |
| 12-factor agents | https://github.com/humanlayer/12-factor-agents | Design principles for production agents (reference) | n/a | Apache-2.0 code, CC BY-SA 4.0 content | ~27.2k (16 Nov 2026) | Guide to "own your loop" | confirmed |

## Case studies

1. **Klarna: AI customer-support assistant.**
   - What it does: handles payments, refunds and escalations for a fintech company with more than 85M active users.
   - Architecture: a LangGraph system that grew into several agents. A controllable router sends each request to a task-specific agent, and prompts are tailored to each scenario to cut tokens and latency.
   - Evaluation: test-driven development in LangSmith; step-by-step traces to find where things broke; LLM-based evaluations; prompt optimisation through "meta-prompting".
   - Numbers (reported by LangChain, the vendor, over 9 months):
     - 2.5M conversations.
     - The work of about 700 full-time staff.
     - Average resolution time down about 80%.
     - About 70% of repetitive support tasks automated.
   - Lessons: routing to narrow agents beat one large agent on latency, reliability and cost. How the figures were measured is not described.
   - Date and source: 12 Feb 2025, https://www.langchain.com/blog/customers-klarna
   - Verified: confirmed. The page says "LLM evaluations" without specifying LLM-as-judge, and also cites 2.5M daily transactions. All figures are vendor-reported.

2. **DoorDash: phone self-service for Dashers (couriers).**
   - What it does: adds a generative-AI layer to the existing Amazon Connect and Lex voice line, answering couriers' common questions.
   - Architecture:
     - Claude 3 Haiku on Amazon Bedrock, chosen for speed and accuracy.
     - Knowledge Bases for Amazon Bedrock retrieves from the public help centre (RAG).
     - A test and evaluation framework hosted on SageMaker.
     - Answers only for now; taking actions through DoorDash's logistics workflow service is planned.
   - Latency target: 2.5 s or less, because couriers call while driving.
   - Evaluation: A/B tests, plus an automated suite that runs thousands of tests an hour and compares answers semantically with ground truth.
   - Numbers (reported by AWS):
     - Hundreds of thousands of calls a day.
     - Thousands fewer escalations to live agents each day.
     - 50× more testing capacity.
     - 50% less development time.
   - Date and source: tested in early 2024; page undated; https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/
   - Verified: confirmed. The page adds that the solution was built in about 8 weeks and then rolled out to all Dashers.

3. **Comcast: Xfinity Assistant.**
   - Rebuilt with ADK and deployed as a multi-agent system on Agent Runtime for customer support.
   - Google says this increased digital containment, but gave no numbers or further architecture detail.
   - Date and source: 22 Apr 2026, https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform
   - Verified: confirmed.

4. **Payhawk: Financial Controller Agent on Google's Agent Platform.**
   - Uses Memory Bank for long-term context, and is reported to have cut expense-submission time by more than 50% (Google-reported).
   - Date and source: 22 Apr 2026, same URL as case 3.
   - The same post says the Gurunavi "UMAME!" restaurant app uses Memory Bank and *expects* user satisfaction to rise by 30% or more. That is a projection, not a measurement.
   - Verified: confirmed.

5. **Ramp: buyer agent built with OpenAI Agent Builder.**
   - Built from a blank canvas in a few hours, with iteration cycles reported 70% shorter (OpenAI-reported).
   - Lesson for interviews: Agent Builder shuts down on 30 Nov 2026, so workflows like this one must be rebuilt on the Agents SDK or ChatGPT Workspace Agents. That is platform risk to weigh when choosing a no-code builder.
   - Date and source: 6 Oct 2025, https://openai.com/index/introducing-agentkit/
   - Verified: confirmed.

6. **Canva and HubSpot: support agents on ChatKit.**
   - Canva built a developer-support agent and reports saving more than two weeks of work, with ChatKit integrated in under an hour. HubSpot uses ChatKit for its customer-support agent; no figures given.
   - ChatKit is not part of OpenAI's 2026 wind-down.
   - Date and source: 6 Oct 2025, https://openai.com/index/introducing-agentkit/
   - Verified: confirmed (the deprecations page says ChatKit remains available).

7. **Early adopters of Claude Managed Agents.**
   - Rakuten deploys each specialist agent within a week.
   - Sentry's integration shipped in weeks instead of months; Atlassian says the same of its developer agents.
   - General Legal reports development time cut by 10×, and Vibecode says its users set up infrastructure at least 10× faster.
   - Blockit built its meeting-prep agent 3× faster.
   - Notion and Asana are named as users, and Anthropic's own sales team runs its inbound process on the platform.
   - All figures are Anthropic-reported.
   - Date and source: 8 Apr 2026, https://claude.com/blog/claude-managed-agents
   - Verified: confirmed (the Vibecode and Atlassian lines were added from the same post).

8. **Anthropic: the multi-agent Research feature.**
   - Architecture: orchestrator-worker. An Opus 4 lead agent runs Sonnet 4 subagents in parallel, each with its own context, and waits for each batch before continuing.
   - Operations:
     - Resume from where the agent was when an error hit, rather than restarting.
     - Tell the agent when a tool is failing so it can adapt.
     - "Rainbow" deployments run old and new versions side by side while traffic shifts.
     - Full tracing, while monitoring patterns without reading conversation contents.
   - Evaluation: internal research evals and BrowseComp.
   - Numbers (Anthropic-reported):
     - Beat a single Opus 4 agent by 90.2% on the internal eval.
     - Agents use about 4× the tokens of a chat; multi-agent systems about 15×.
     - Token usage explained 80% of performance variance.
   - Lesson: the synchronous fan-out was simple but became a bottleneck.
   - Date and source: 13 Jun 2025, https://www.anthropic.com/engineering/multi-agent-research-system
   - Verified: confirmed.

9. **Amazon Q Developer and AWS Glue on Strands Agents.**
   - Both used Strands in production before its public release (AWS-reported).
   - No architecture detail or numbers were given.
   - Date and source: 15 Jul 2025, https://aws.amazon.com/blogs/opensource/introducing-strands-agents-1-0-production-ready-multi-agent-orchestration-made-simple/
   - Verified: confirmed.

10. **ZEISS Vision Care on Dapr Agents.**
    - Was scheduled to present at KubeCon Europe 2026 a real-world system that uses Dapr Agents to extract optical parameters from highly variable, unstructured documents. CNCF says it drives critical business processes (CNCF-reported).
    - No numbers were given.
    - Date and source: 23 Mar 2026, https://www.cncf.io/announcements/2026/03/23/general-availability-of-dapr-agents-delivers-production-reliability-for-enterprise-ai/
    - Verified: corrected. The announcement describes a presentation to be given at KubeCon, not a confirmed production rollout.

## Interview questions

1. **For the food-delivery support agent (order lookup, refunds within policy, escalation to a person), would you write your own agent loop or adopt a framework? Which one, and why?** (medium)
   - Start with the simplest thing: a single agent with three or four tools, behind a deterministic policy layer (C59, C29).
   - You need a framework or runtime once you need these:
     - Persistence across turns and devices: sessions or checkpointers (C4, C14).
     - Pausing a refund for human approval: interrupts, `needs_approval`, or an `always_ask` permission policy (C6, C15, A1).
     - Tracing and evaluations (C31).
     - Deployment with per-session isolation (C35, C41).
   - Choose by stack fit: LangGraph for explicit graphs, the OpenAI or Claude SDK for a vendor-native harness, ADK or MAF on Google or Microsoft clouds. Name the lock-in and deprecation risk (C19, C20, A6).

2. **A refund tool was called twice after a pod restart. Walk through the causes and fixes.** (hard)
   - Possible causes:
     - A LangGraph node that ran `issue_refund()` *before* `interrupt()` is re-executed on resume (C6).
     - With the `"exit"` or `"async"` durability mode, checkpoints were lost (C5).
     - With OpenAI `RunState`, the crash happened after the tool acted but before state was saved (C15).
     - The framework's own retries and the durable engine's retries both fired (A5).
   - Fixes:
     - Put side effects after the approval point or in their own node.
     - Add an idempotency key, such as `refund:{order_id}:{reason}`, enforced by the payments service.
     - Use the `"sync"` durability mode for steps with side effects.
     - Or run tools as Temporal Activities, Restate `ctx.run` steps or DBOS steps, so their results are journaled and replayed instead of re-run (C54–C56), with a single retry owner (A5).

3. **Explain LangGraph's execution model: state, reducers, super-steps, checkpoints and threads. What happens when two parallel nodes write the same key?** (medium)
   - Without a reducer the last write overwrites; with `add_messages` or `operator.add` the writes merge (C3).
   - Checkpoints are saved per super-step and grouped by `thread_id`. Pending writes keep successful siblings from re-running (C4, C5).
   - Time travel lets you fork from any checkpoint (C7).

4. **Handoff or agent-as-tool for routing between "order status" and "refunds" specialists?** (easy)
   - A handoff transfers control and the conversation history; it fits when the specialist should own the rest of the chat.
   - `as_tool` keeps the triage agent in charge and passes structured input; it fits bounded sub-tasks (C12).
   - Mention history filtering for privacy (`input_filter`), and that server-managed conversations don't support input filters (C12). `is_enabled` cannot authorise based on the handoff arguments (A4).

5. **How does Temporal make an agent durable? What must stay deterministic, and what is not covered?** (hard)
   - The Workflow holds the loop and must be deterministic. Activities do the model calls and I/O and are retried with timeouts (C54).
   - On a crash, the Workflow replays its event history and reuses recorded Activity results.
   - `@function_tool` code runs inside the Workflow, so it must be deterministic. Use Continue-as-New for long chats. MCP servers themselves are not durable (C54).
   - Turn off framework-level retries so Temporal owns them, and check whether an upgrade needs Worker Versioning (A5).

6. **Compare AgentCore, Google Agent Runtime, Foundry hosted agents and Claude Managed Agents for hosting the support agent.** (medium)
   - Isolation: AgentCore runs one microVM per session (C35), Foundry one VM-isolated sandbox per session (C41), and Managed Agents runs sessions in a cloud or self-hosted sandbox (C27). [Verifier: I found no primary statement on per-session isolation for Google's Agent Runtime.]
   - Session limits differ: AgentCore 8 h max and 15 min idle (Runtime Instances up to 14 days), Agent Runtime up to 7 days, Foundry idle timeout 2–240 min (default 15) with persisted state (C33, C35, C36, C41).
   - Identity and policy: AgentCore Identity and Policy with Cedar or Dogwood (C34, C37); Google's Agent Identity and Gateway with Model Armor (C32, C33); a per-agent Entra ID on Foundry (C41); permission policies on Managed Agents (A1).
   - Protocols: Responses, Invocations, Activity and A2A on Foundry (C41).
   - Pricing and compliance: Claude Managed Agents charges $0.08 per session-hour plus tokens and is not ZDR- or HIPAA-eligible unless self-hosted (ZDR only) (C27).
   - Framework support: AgentCore and Foundry accept LangGraph, ADK and others (C34, C41).

7. **Where do guardrails run in the OpenAI Agents SDK? What is the cost of running them in parallel?** (medium)
   - Input guardrails check the first agent, output guardrails the final agent, and tool guardrails each function-tool call (C13). Handoffs, hosted tools and built-in execution tools are not covered by tool guardrails (A4).
   - Parallel mode lowers latency but may spend tokens or run tools before the tripwire fires. Use blocking mode in front of a refund tool.

8. **How would you evaluate the support agent before launch and after?** (medium)
   - Trajectory metrics check that the right tools were called with the right arguments, for example `tool_trajectory_avg_score`. Response metrics check the answer: semantic match, a rubric, groundedness and safety (C31).
   - Run multi-turn user simulation, and track efficiency metrics (tokens, calls, latency) (C31).
   - Online: managed evaluators such as AgentCore Evaluations' 13 built-ins (C37) or Agent Platform autoraters (C32), with A/B tests (C37).

9. **You have an app on the OpenAI Assistants API. What do you migrate to, and what moves into your own code?** (easy)
   - The API shut down on 26 Aug 2026. Threads become Conversations, Runs become Responses, and Run steps become Items. Your code now drives the tool loop (C20).
   - Reusable prompts and Evals shut down on 30 Nov 2026, so prompts move into code and evals into Promptfoo or similar (C19).
   - Watch costs: `previous_response_id` still bills all earlier input tokens (C21).

10. **How do you run the Claude Agent SDK for many tenants safely?** (hard)
    - Run one subprocess per session in a sandboxed container, and pin sessions to containers by `sessionId`.
    - Persist transcripts in a `SessionStore` (C26).
    - Isolate tenants with `setting_sources=[]`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, and a separate config directory, `cwd` and egress proxy per tenant (C26).
    - Use the `dontAsk` mode with explicit allow rules, put critical checks in `PreToolUse` hooks, and never rely on `allowed_tools` with `bypassPermissions` (C25).
    - Bound each run with `max_turns`, because there is no session timeout (C26).

## Common misconceptions

1. **"Build on the OpenAI Assistants API (threads and runs)."**
   - Correction: it shut down on 26 Aug 2026. Use the Responses and Conversations APIs, or the Agents SDK.
   - Source: OpenAI Deprecations; Assistants migration guide (C20).
   - Verified: confirmed.

2. **"OpenAI Agent Builder is the no-code way to ship agents."**
   - Correction: Agent Builder, Evals and reusable prompts shut down on 30 Nov 2026. ChatKit stays.
   - Source: OpenAI Deprecations, 3 Jun 2026 notice (C19).
   - Verified: confirmed.

3. **"AutoGen and Semantic Kernel are Microsoft's agent frameworks."**
   - Correction: Microsoft Agent Framework 1.0 (3 Apr 2026) replaces both. The AutoGen repo is archived, and the Semantic Kernel README points to MAF.
   - Source: Microsoft devblogs; GitHub READMEs (C38, C40).
   - Verified: confirmed.

4. **"Deploy ADK agents to Vertex AI Agent Engine."**
   - Correction: since 22 Apr 2026, Vertex AI is part of Gemini Enterprise Agent Platform, and Agent Engine is called Agent Runtime.
   - Source: Google Cloud blog and release notes (C32, C33).
   - Verified: confirmed (the rename itself is in the release notes).

5. **"Checkpointing makes tool calls exactly-once."**
   - Correction: LangGraph re-runs an interrupted node from its first line, and `"exit"` or `"async"` durability can lose checkpoints. OpenAI says a resumed approval can repeat an action after a crash. Use idempotency keys or journaled steps.
   - Source: LangGraph Interrupts and Checkpointers docs; OpenAI HITL docs (C5, C6, C15).
   - Verified: confirmed.

6. **"Chaining with `previous_response_id` saves tokens."**
   - Correction: it saves you resending the history, but every earlier input token is still billed.
   - Source: OpenAI Conversation state guide (C21).
   - Verified: confirmed.

7. **"`allowed_tools` limits which tools a Claude agent can use."**
   - Correction: it pre-approves the tools it lists. Other tools stay available, and it does not constrain `bypassPermissions`. Use `disallowed_tools` and the `dontAsk` mode to lock an agent down.
   - Source: Claude Agent SDK permissions docs; Python SDK README (C24, C25).
   - Verified: confirmed.

8. **"smolagents' local executor sandboxes the generated code."**
   - Correction: `LocalPythonExecutor` is explicitly not a security sandbox. Use E2B, Modal, Blaxel or Docker.
   - Source: smolagents README and v1.25.0 notes (C46).
   - Verified: confirmed.

9. **"LangGraph's default recursion limit is small (25), so long agents need it raised."**
   - Correction: the default is 10,007 super-steps from v1.1.4 (10,000 in v1.0.6–1.1.3).
   - The old figure of 25 is real: it was the default until PR #6676 (merged 12 Jan 2026, shipped in v1.0.6) replaced it.
   - Source: LangGraph Graph API docs (C3); https://github.com/langchain-ai/langgraph/pull/6676
   - Verified: confirmed. The original file had not checked the 25; the PR diff and the source at tags 1.0.6 and 1.2.22 confirm the history.

10. **"AgentCore Runtime keeps my agent's state."**
    - Correction: a session's microVM is destroyed, and its memory wiped, after 15 minutes idle or 8 hours in total. Durable context belongs in AgentCore Memory or your own store.
    - Source: AgentCore Runtime docs (C35).
    - Verified: confirmed.

11. **"A durable-execution engine makes the whole agent durable, MCP servers included."**
    - Correction: Temporal's docs say MCP servers run outside the Workflow and are not durable; only the calls to them run as Activities.
    - Source: Temporal OpenAI Agents SDK integration docs (C54).
    - Verified: confirmed.

12. **"Graph workflows and template agents (SequentialAgent and friends) are the same thing in ADK."**
    - Correction: in ADK 2.0 the template workflow agents are deprecated in favour of graph and dynamic workflows, in every language except Java.
    - Source: ADK Workflow agents docs (C29).
    - Verified: confirmed.

## What changed recently

- **OpenAI retired its stateful and no-code layers.**
  - Assistants API: deprecation notice 26 Aug 2025, shutdown 26 Aug 2026.
  - Agent Builder, Evals and `/v1/prompts`: notice 3 Jun 2026, shutdown 30 Nov 2026.
  - New work goes to the Responses and Conversations APIs plus the Agents SDK (C19–C21).
  - Older realtime and audio models (`gpt-realtime`, `gpt-4o-realtime`, `gpt-audio`) shut down on 20 Jan 2027 (A6).
- **The OpenAI Agents SDK gained a harness and sandboxes** (15 Apr 2026). November 2026 preview builds add a native runtime and keep the old one as `agents.classic` (C16, C17).
- **Anthropic launched Claude Managed Agents** (public beta 8 Apr 2026). The Claude Code SDK had already been renamed the Claude Agent SDK (29 Sep 2025). As of 16 Nov 2026 only MCP tunnels and dreaming remain in the narrower research preview (C23, C27).
- **Microsoft consolidated.**
  - Agent Framework: announced 1 Oct 2025, RC 19 Feb 2026, 1.0 on 3 Apr 2026.
  - The harness and the Copilot SDK and Claude Agent SDK integrations became stable at Build 2026 (C39).
  - AutoGen is archived (C38–C40).
  - Foundry hosted agents: Microsoft expected GA by early July 2026; only InfoQ reports that GA happened (C41).
- **Google rebuilt and renamed.**
  - ADK 2.0's graph runtime: Python GA 19 May, Go 30 Jun, TypeScript 21 Aug 2026; template workflow agents deprecated.
  - Vertex AI became Gemini Enterprise Agent Platform, and Agent Engine became Agent Runtime (22 Apr 2026), with operations of up to 7 days (C29, C32, C33).
  - June 2026: Agent Registry, Agent Gateway and Agent Observability GA, then Model Armor for Agent Gateway GA (C33, A7).
- **AWS expanded AgentCore.**
  - Policy and Evaluations GA in March 2026.
  - Harness GA in June 2026.
  - Runtime Instances with 14-day sessions in August 2026, expanded to six more regions in November.
  - Also new: Registry, Payments (x402 and MPP), Runtime V2 snapshots and, in November, support for MCP 2026-07-28 (C36, C37, A3).
- **LangChain and LangGraph 1.0** (22 Oct 2025) changed the agent API to `create_agent` plus middleware and deprecated `langgraph.prebuilt`. In 2026, LangGraph raised the default recursion limit from 25 to 10,000 (Jan) and then 10,007, and added validated interrupt responses and strict resume (C2, C3, C6, C9).
- **Major version bumps.**

  | Framework | Release | Date | Ref |
  |---|---|---|---|
  | Pydantic AI | v2.0.0 (latest v2.69.0, 16 Nov 2026) | 23 Jun 2026 | C44 |
  | Vercel AI SDK | 7 (durable WorkflowAgent) | 25 Jun 2026 | C52 |
  | Mastra | 1.0 | 20 Jan 2026 | C49 |
  | Agno | 3.x | 2026 | C50 |
  | Haystack | 3.x | 2026 | C53 |
  | DSPy | 3.5 | 10 Nov 2026 | C47 |

- **Durable execution became a plug-in layer.**
  - Temporal's OpenAI Agents SDK integration went GA on 23 Mar 2026; broader GA integrations followed on 30 Oct 2026.
  - Restate, DBOS and Inngest ship adapters or primitives for the major SDKs.
  - Dapr Agents 1.0 went GA on 23 Mar 2026 (C54–C56, C58).
- **Some projects changed shape.**
  - LlamaIndex now calls itself a document-processing platform (C43).
  - Letta retired its V1 server for Letta Code (C51).
  - Strands moved into a Python and TS "harness-sdk" monorepo (C48).
- **Two protocols showed up in releases.**
  - A2A 1.0 support: OpenAI Agents JS, Agno 3.2.0, Google Agent Registry, and Foundry hosted agents (A2A v1.0 GA); MAF called it "coming soon" at 1.0 (C17, C33, C38, C41, C50).
  - Typed "Decisions" APIs and model hooks: OpenAI `/v1/decisions`, plus hooks in ADK, Pydantic AI, Strands and DSPy (C22, C47).
- **Synthesis (my inference, not a single source's claim): the "harness" is now the unit of competition.** By late 2026, these vendors all package the loop with built-in tools, compaction, memory, permissions and sandboxes:
  - OpenAI: model-native harness.
  - Anthropic: Claude Agent SDK and Managed Agents.
  - AWS: AgentCore harness and Strands `create_harness`.
  - Microsoft: Agent Harness.
  - Vercel: `HarnessAgent`.
  - Cloudflare: harness capability.
  - Letta: Letta Code.

  Several frameworks now also wrap *other* vendors' harnesses: MAF runs the Copilot SDK and Claude Agent SDK, Vercel runs Claude Code and Codex, and Agno runs `ClaudeAgent` and `CodexAgent` (C16, C24, C27, C34, C39, C48, C50, C51, C52, C57).

## Open issues

- **Search budget.** The shared web-search budget (200 searches per turn, across all agents) ran out partway through this research, and was still exhausted during verification. All verification used direct page reads of known primary URLs, with no new searches. Some items below would need more searching.
- **Release dates I could not find:**
  - CrewAI 1.0, Agno 2.0 and 3.0, and Haystack 3.0.
  - The stable release date of Vercel AI SDK 6; December 2025 comes only from a secondary source (moved to Dropped).
  - Resolved by the verifier: smolagents v1.26.0 is 29 May 2026, from the release order.
- **Unverified naming history:**
  - LangGraph Platform to LangSmith Deployment to LangSmith Agent Server: only the last rename is confirmed.
  - The rename from "Azure AI Foundry" to "Microsoft Foundry": current pages use the new name, but I did not verify a date.
- **Conflicting GA dates:**
  - Foundry hosted agents: Microsoft's Build post expected GA by early July 2026. A third-party mirror of an Azure update and InfoQ say GA happened. Microsoft's Foundry blog index (read 16 Nov 2026) has no GA post, and the Learn page (updated 11 Nov 2026) shows no preview label but no GA date either.
  - MAF 1.0: InfoQ says 2 April 2026, Microsoft says 3 April.
- **MAF Agent Harness:** the detailed GA feature list comes from InfoQ. No Microsoft page listing its GA features was found (verifier checked the Foundry blog index and the agent-framework releases).
- **Prices not checked:** AgentCore, Agent Runtime and Foundry Agent Service price tables. Only Claude Managed Agents' $0.08 per session-hour, and the Decisions API's input price, came from primary sources.
- **OpenAI Agents SDK native runtime:** its semantics and its relation to "agents.classic" are not documented beyond pre-release notes.
- **Not researched:** ChatGPT Workspace Agents, the replacement OpenAI names for Agent Builder.
- **Unclear framework status:**
  - Whether ADK Java will get a 2.0. Page 1 of its releases ends at v1.14.0; pages 2 and 3 were not read.
  - Current version numbers for Mastra, Letta, Restate, DBOS, Inngest, Cloudflare Agents and Dapr Agents. Their GitHub pages showed no release information.
  - Per-session isolation on Google's Agent Runtime: no primary statement found.
- **Sources I could not use:**
  - OpenAI's "A practical guide to building agents" PDF could not be read through the fetch tool.
  - Resolved by the verifier: the CodeAct paper (arXiv 2402.01030) was read; its "up to 30% fewer actions" refers to M3ToolEval.
- **Point-in-time data:** star counts are rounded snapshots from 16 Nov 2026.
- **Ignored as unverified:** some secondary sources described 2026 events, such as an "OpenAI Agents API public beta" in September 2026. No primary source corroborated them.
- **Thin case studies:** apart from Klarna, DoorDash and Anthropic Research, the case studies give little architecture or evaluation detail. None is independently verified; every figure is vendor-reported.

## Verifier's additions

A1. Claude Managed Agents controls server-run tools with three permission policies: `always_allow`, `always_ask` and `auto`. The agent toolset defaults to `always_allow` and MCP toolsets default to `always_ask`. Custom tools, which your application runs itself, are outside these policies.
  - Details:
    - `always_ask` pauses the session until you send a `user.tool_confirmation` event whose `result` is "allow" or "deny" (with an optional `deny_message`), quoting the blocking event's ID in `tool_use_id`.
    - `auto` lets the server judge each call. It runs the call, denies it as high-risk, or pauses for your approval when it can't decide (`reason_code` "indeterminate"). A denied call returns an error tool result to the agent, and your client cannot override it. No toolset uses `auto` by default.
    - Set a policy for a whole toolset with `default_config.permission_policy`, or for one tool in `configs`. Running sessions keep the configuration they started with.
    - Prompt-injection detail: under `auto`, the server reads your intent only from `user.message` events, never from tool results, fetched pages, MCP responses or messages between session threads. Untrusted end-user text that you relay in `user.message` counts as your intent, so the docs advise `always_ask` on any tool you wouldn't let that user run unreviewed. A refund tool is an example.
  - Source: Permission policies, Anthropic docs, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/managed-agents/permission-policies [type: docs]
  - Confidence: high. Volatile: yes (beta). Relevance: core.
  - Verified: confirmed.

A2. Foundry hosted agents keep three kinds of state. A session holds the persisted `$HOME` and `/files`; its compute is released after an idle timeout of 2–240 minutes (default 15), and the session is deleted after 30 days of inactivity. A conversation is the durable message and tool-call history stored in Foundry. A state store is a durable key-value store for application state, such as framework checkpoints.
  - Details:
    - With the Responses protocol the conversation ID is primary and the platform manages history. With Invocations the session ID is primary and you manage history yourself.
    - State-store items expire after an idle window (default 30 days, renewed on each write; can be set never to expire), can be partitioned per end user, and survive container crashes and idle eviction. The docs suggest using it to hold LangGraph or MAF checkpoints.
    - Background mode lets work continue after the request returns. A separate "resilient execution" option preserves in-progress work across process interruptions.
    - Security guidance: keep secrets out of images and environment variables (use managed identities and Key Vault connections), and keep upload-writable paths apart from trusted code and configuration.
  - Source: Hosted agents in Foundry Agent Service, Microsoft Learn, updated 11 Nov 2026, https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

A3. In November 2026 AgentCore Runtime added support for MCP protocol version 2026-07-28, and the AgentCore Harness moved to Strands-powered managed defaults and built-in tools.
  - Details:
    - Other November 2026 entries:
      - The Harness supports IAM authentication with remote MCP servers.
      - V2 runtimes allow 250 concurrent connections per session at the default 2 vCPU, and report a new `OverheadLatency` metric.
      - A Web Search `InvokeWebSearch` API, with the first 5,000 queries a month free per AWS account.
      - A Gateway `domainOverride` for gateways behind a proxy.
      - Runtime Instances in six more regions (C36).
    - The release notes give months, not days.
  - Source: AgentCore release notes, AWS docs, Nov 2026, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

A4. In the OpenAI Agents SDK, tool guardrails cover function tools, and local MCP tools when set on the server, but not handoffs, hosted tools or built-in execution tools. A handoff's `is_enabled` check runs before the model supplies the handoff arguments, so it cannot authorise based on their values.
  - Details:
    - Output guardrails always run after the agent finishes and have no parallel mode (C13).
    - The human-in-the-loop page lists `needs_approval` on `ShellTool` and `ApplyPatchTool` as well as function tools and `Agent.as_tool` (C15). My inference: approvals, not tool guardrails, are the documented control for the built-in shell and patch tools.
    - Handoff input filters don't work with `conversation_id`, `previous_response_id` or `auto_previous_response_id` (C12).
  - Source: Guardrails; Handoffs; Human-in-the-loop, Agents SDK docs, undated (read 16 Nov 2026), https://openai.github.io/openai-agents-python/guardrails/ , https://openai.github.io/openai-agents-python/handoffs/ , https://openai.github.io/openai-agents-python/human_in_the_loop/ [type: docs]
  - Confidence: high (the approvals point is my inference). Volatile: no. Relevance: core.
  - Verified: confirmed.

A5. Durable-execution integrations expect a single retry owner. Temporal's AI integrations turn off framework-level retries so that Temporal manages retries and timeouts. Pydantic AI's DBOS guide says to set the model's `max_retries` to 0 and avoid transport retries.
  - Details:
    - Temporal (30 Oct 2026):
      - Model calls run as Activities, and recorded results are reused on replay.
      - Token streaming through "Workflow Streams" is in public preview for Python and TypeScript.
      - Check release notes before upgrading running Workflows, because some changes need Worker Versioning.
      - Each integration is its own package, for example `temporalio-openai-agents`, `@temporalio/openai-agents` and `go.temporal.io/googleadk`.
    - Pydantic AI with DBOS: concurrent runs each need their own workflow to replay correctly, and renaming an agent or a toolset ID counts as a version change.
    - Restate's LangChain middleware journals LLM calls but not tool calls, so wrap side effects yourself (C55).
    - My inference: two retry layers can multiply side-effecting calls, which is why both vendors insist on one owner.
  - Source: You don't need to build a new reliability system for every AI framework, Temporal, 30 Oct 2026, https://temporal.io/blog/ai-framework-integrations ; DBOS durable execution, Pydantic docs, https://pydantic.dev/docs/ai/capabilities/durable_execution/dbos/ [type: company-blog, docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

A6. OpenAI's deprecations page (notice dated 20 July 2026) shuts down `gpt-realtime`, `gpt-realtime-2025-08-28` and `gpt-4o-realtime` on 20 January 2027, with `gpt-realtime-2.1` as the replacement. `gpt-audio`, `gpt-audio-2025-08-28` and `gpt-4o-audio` shut down the same day, replaced by `gpt-audio-1.5`.
  - Details:
    - The Agents SDK docs name `gpt-realtime-2.1` for realtime voice agents (C11).
    - Also on the page: `gpt-5.3-codex`, notice 1 Oct 2026, shutdown 1 Apr 2027, replacement `gpt-6-sol`.
    - My inference for interviews: model retirements, not just API retirements, are platform risk. Pin model IDs and watch deprecation notices.
  - Source: Deprecations, OpenAI docs, read 16 Nov 2026, https://developers.openai.com/api/docs/deprecations [type: docs]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

A7. On 18 June 2026 Google made Agent Observability generally available on Agent Platform, with OpenTelemetry tracing on by default for new ADK agents. On 24 June 2026 it made Model Armor for Agent Gateway generally available.
  - Details:
    - Also on 18 Jun 2026: Agent Registry GA (v1 API, A2A 1.0 alongside the 0.3 schema, Terraform support), Agent Gateway GA, and a new Agent Identity API in preview that replaces the legacy IAM Connectors API.
    - 17 Jun 2026: multi-regional and global endpoints for Memory Bank and Sessions GA (CMEK is not supported on the global endpoints).
    - 19 May 2026: agent revisions and traffic splitting in preview, useful for canary rollouts, plus a Skill Registry and a Managed Agents API in preview.
  - Source: Gemini Enterprise Agent Platform release notes, Google Cloud, read 16 Nov 2026, https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

A8. Claude Managed Agents turns on its built-in tools through one toolset type, `agent_toolset_20260401`, which covers bash, read, write, edit, glob, grep, web_fetch and web_search. All are on by default; you switch tools off, or start from all-off, with `default_config` and per-tool `configs`.
  - Details:
    - Tool output longer than 100,000 characters (about 25,000 tokens) is written to a file in the sandbox, and the model gets a truncated preview with the file path.
    - Custom tools: Claude emits a structured call, your code runs it, and you return the result to the session. New custom tool names may not start with `mcp__` or `ant__`, or reuse a built-in tool's name.
    - MCP servers attach through the MCP connector. Permission policies (A1) cover the agent toolset and MCP toolsets, not custom tools.
    - The docs' tool-design advice: detailed descriptions of about three to four sentences, related operations combined behind an `action` parameter, namespaced tool names, and responses that return only high-signal fields.
  - Source: Tools, Anthropic docs, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/managed-agents/tools [type: docs]
  - Confidence: high. Volatile: yes (beta). Relevance: useful.
  - Verified: confirmed.

## Dropped or unverified claims

- **C4 (part): "You prune old checkpoints yourself; the docs name no built-in pruning API."**
  - Reason: wrong. The checkpointers page documents an optional `aprune` checkpointer method for thread-history pruning, which Agent Server detects automatically, and warns about pruning with `DeltaChannel`. Replaced in C4.
- **C39 (part): the MAF Agent Harness GA feature list and loop comparison.**
  - These details rest only on InfoQ (3 Aug 2026) [secondary]:
    - Capabilities on by default, each removable: function invocation, history persistence, context compaction, planning and execution modes, file memory, skills, web search, tool approval and OpenTelemetry.
    - Opt-in capabilities that warn when enabled: shell access, file access, background sub-agents and automatic looping.
    - "Now generally available alongside Foundry Hosted Agents."
    - An early comparison in which MAF stopped its own loop after 40 round-trips, while the Copilot SDK, with host-side stops turned off, ran to 300.
  - Reason: no primary source. Microsoft's Foundry blog index (read 16 Nov 2026) has no harness GA post, and the Build post says only that the harness is stable.
- **C41 (part): Foundry hosted-agent details from the original file.**
  - "Runs on Azure Developer Compute" and "pre-built snapshots start sessions in under 100 ms": not in the Build post or the Learn page. The original file's only other source was a third-party mirror of an Azure update [secondary].
  - "Data residency in about 20 regions": wrong as of 16 Nov 2026; the Learn page lists 31 regions.
  - "Microsoft announced hosted agents as generally available in June 2026": unverified. Microsoft's Build post (2 Jun 2026) said GA was expected by early July 2026, I found no Microsoft GA announcement, and only InfoQ and the mirror report GA.
  - "Publishing agents to Teams and Microsoft 365 Copilot reached GA in June 2026": unverified. The Build post said only that GA was planned for June 2026.
  - "A microVM sandbox per session that is suspended between turns": the "suspended between turns" part is wrong. Compute is released only after the configurable idle timeout, and session state is kept.
- **C52 (part): "the stable v6 date of December 2025".**
  - Reason: only a secondary source; no primary source checked.
- **C57 (part): the harness runs the Pi agent loop "through the Lifecycle job queue".**
  - Reason: Cloudflare's Agents docs and the cloudflare/agents README don't mention a job queue. The docs say only that the Pi harness runs the Pi loop durably and that Pi Durable is experimental.
