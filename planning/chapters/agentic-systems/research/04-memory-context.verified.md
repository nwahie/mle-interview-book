# Memory and context engineering
Researched 16 November 2026. Verified 16 November 2026.

Verification method: every numbered claim, the repositories and products tables, and the case studies were checked with WebFetch against the cited page or the primary source behind it. The verifier's shared web-search budget was used up before this pass began, so sources that could not be reached from a known or linked URL could not be found (see Open issues). Each claim carries a "Verified" line. Where a claim was corrected, the claim text has been edited and the change is described in that line.

## What a candidate must know

A model call is stateless. At every step the agent knows only the tokens the harness sends: system prompt, tool definitions, history, tool results, retrieved documents and memories. That set is the context, and the context window is the model's working memory. Context engineering means choosing, for every call, the smallest set of high-signal tokens that lets the model take the next step well. It matters for three reasons.

**Quality.** More tokens are not free. Accuracy drops as input grows ("context rot"). Facts in the middle of a long input get used less well than facts at either end ("lost in the middle"). Distractors, contradictions and long tool lists all hurt. In November 2026 a 1M-token window is standard on Claude, GPT-6 and Gemini 4 models, but window size is capacity, not effective use. Benchmarks such as RULER and NoLiMa find that models stop performing well far below their advertised lengths.

**Cost and latency.** Chat APIs re-send the whole history on every turn, so the total number of input tokens grows roughly with the square of the number of turns. Prompt caching reuses the computed attention state (the KV cache) for a prefix that is byte-for-byte identical to an earlier one, through provider APIs or, when self-hosting, vLLM prefix caching and SGLang RadixAttention. At Anthropic, OpenAI and Google a cache read costs 2.5% to 10% of base input (xAI's Grok 4.7: 25%), but writes can cost more than base: Anthropic charges 1.25x (5 minutes) or 2x (1 hour); OpenAI on GPT-5.6+ charges 1.25x (30 minutes) or 2.5x (12 hours). Because a hit needs an exact prefix, these rules follow:
- keep the system prompt and tool list byte-stable (no timestamps at the top, deterministic JSON);
- append to the history instead of editing it;
- mask tools instead of removing them;
- route each session to the same replica;
- check the usage fields that prove a hit.

**Long-horizon work.** The standard moves are write, select, compress and isolate:
- **Write** durable state outside the window: to-do files, memory files, progress logs, git.
- **Select** just in time: keep paths and IDs, fetch content with tools, and use progressive disclosure through skills and tool search.
- **Compress**: server-side compaction, summaries built from a structured template, or simply clearing old tool results (a 2025 study found clearing as effective as LLM summarization for coding agents).
- **Isolate**: sub-agents work in clean windows and return 1,000 to 2,000-token summaries. They cost many more tokens and can make conflicting assumptions.

**Long-term memory** is a separate system with its own design decisions:
- **Taxonomy.** CoALA splits memory into working, episodic, semantic and procedural.
- **Write policy.** What to extract and when: in the hot path or in the background. How to reconcile with what is already stored: add, update, delete or no-op.
- **Read policy.** Rank by relevance plus recency and importance, use hybrid search, and respect when a fact was valid.
- **Consolidation.** Run cleanup offline, for example sleep-time agents or Anthropic's "dreams".
- **Forgetting.** Decay, TTLs, and invalidating stale facts instead of deleting them.
- **Governance.** Scope memory per user and project; make deletion cover derived memories, versions and logs; defend against memory poisoning (an injected instruction that later sessions trust; OWASP lists it as ASI06, see A1).

Memory benchmarks are contested: in Mem0's own LoCoMo paper, full context beat Mem0 on accuracy; Mem0 won on latency and tokens.

**Vocabulary to know:** context rot, lost in the middle, effective context length, compaction, observation masking, just-in-time retrieval, progressive disclosure, recitation, KV-cache hit rate, cache breakpoint, TTL, prefix caching, RadixAttention, cache-aware routing, memory stream, reflection, virtual context management, bi-temporal knowledge graph, sleep-time compute, memory poisoning.

## Claims

**C1.** In November 2026 every model in Anthropic's current lineup (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5) has a 1M-token context window and up to 128K output tokens, as do the older 4.6-and-later models still offered. On Claude 4.6 and later the 1M window is the default at standard per-token prices, except Haiku 5.5, which charges more above 100,000 prompt tokens.
  - Details:
    - Lineup and prices (input/output per MTok): Claude Fable 5.2 $8/$40, Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Haiku 5.5 from $0.10/$0.50.
    - No beta header is needed for 1M. A 900K-token request is billed at the same per-token rate as a 9K-token one. Haiku 5.5 prompts over 100,000 tokens pay $0.50/$2.50.
    - Opus 4.5, Sonnet 4.5 (deprecated) and Haiku 4.5 keep 200K windows and 64K maximum output.
    - Tokenizer: Claude 4.7 and later (and Mythos Preview) produce about 30% more tokens for the same text. 1M tokens is about 555k words on the new tokenizer versus about 750k words on the old one.
    - Overflow: input alone above the window returns HTTP 400 ("prompt is too long"). On 4.5+ models, input plus `max_tokens` may exceed the window; generation then stops with `stop_reason: "model_context_window_exceeded"`.
    - Context awareness: Sonnet 5, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5 receive `<budget:token_budget>` in the system prompt and a `<system_warning>Token usage: used/total; remaining</system_warning>` note after each tool call. Opus 4.7+, Sonnet 5.5, the Fable and Mythos models and Haiku 5.5 do not; for those, use task budgets (beta).
  - Source: Models overview; Context windows; Pricing, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/about-claude/models/overview ; https://platform.claude.com/docs/en/build-with-claude/context-windows ; https://platform.claude.com/docs/en/about-claude/pricing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the original said "every current Claude model"; that holds for the four latest models and for Fable/Mythos 5.x, Opus 4.6 to 5 and Sonnet 4.6 to 5, but Opus 4.5, Sonnet 4.5 and Haiku 4.5, still listed, have 200K windows and 64K maximum output. Added the Mythos models to the context-awareness exclusion list. All prices, the no-beta-header rule, Haiku 5.5's long-prompt prices, tokenizer figures and overflow behaviour confirmed on the three cited pages.

**C2.** OpenAI's current API models (GPT-6 Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Luna) list a 1.05M-token window and 128K max output. Long prompts pay a surcharge, and OpenAI's own products default to a smaller window.
  - Details:
    - List prices per 1M tokens (input/output): Astra $10/$50, Sol $2/$10, Terra $1/$5, Luna $0.10/$0.50.
    - GPT-6.1 Sol: context 1,050,000 tokens, maximum input 922,000, maximum output 128,000. Cached input costs $0.10 and cache writes $2.50 (the 30-minute write rate, 1.25x input).
    - Surcharge: API prompts above 272K input tokens pay 2x for input and cache tokens and 1.5x for output, on the whole request (stated on the Sol and Terra model pages).
    - Codex and ChatGPT Work default to a 500K window; subscription usage carries no long-context surcharge (Sol model page).
    - The models page gives knowledge cutoffs (Sol 30 Apr 2026, Terra 1 Jun 2026), not release dates.
  - Source: Models; GPT-6.1 Sol model page, OpenAI, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/models ; https://developers.openai.com/api/docs/models/gpt-6.1-sol [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: sizes, prices, surcharge and the 500K default confirmed; specified that $2.50 is the 30-minute write rate; removed the launch dates (Sol 29 Sep 2026, Terra 26 Oct 2026), which had only secondary sources (see Dropped). Also checked https://developers.openai.com/api/docs/models/gpt-6.1-terra (same window, 272K surcharge; cached input $0.05; writes $1.25 for 30 minutes or $2.50 for 12 hours).

**C3.** Google's Gemini 4 models (Carbon, Argon, Hydrogen) each accept 1M input tokens. Gemini 3.1 Pro Preview and 2.5 Pro charge a higher tier for prompts above 200K tokens.
  - Details:
    - The models page lists "1M tokens" of input and "64K / 1M tokens" of output for `gemini-4-carbon`, `gemini-4-argon` and `gemini-4-hydrogen`. It does not say which output figure applies when.
    - Tiered input prices: Gemini 3.1 Pro Preview $2.00 up to 200K tokens and $4.00 above; Gemini 2.5 Pro $1.25 and $2.50.
    - Gemini 2.5 Pro and 2.5 Flash are deprecated. From 1 Dec 2026, requests to them route to `gemini-3.8-flash` and `gemini-3.5-flash-lite`.
  - Source: Models; Pricing, Google (Gemini API docs on AI Studio), undated (read 16 Nov 2026), https://aistudio.google.com/docs/models ; https://aistudio.google.com/docs/pricing [type: docs]
  - Confidence: high (input window); medium (output limits). Volatile: yes. Relevance: core.
  - Verified: confirmed.

**C4.** Outside the big three, current windows vary widely: xAI's Grok 4.x models list 500K to 1M tokens (its coding model grok-build-0.1 lists 256K), and Meta announced Llama 4 Scout with a 10M-token window.
  - Details:
    - xAI: `grok-4.7` has a 500k window and costs $2.00 input, $0.50 cached input and $6.00 output per MTok below 200k prompt tokens. At or above 200k prompt tokens every token in the request costs $4.00/$1.00/$12.00. Its cached-input discount is 75%, smaller than the 90% to 97.5% discounts at Anthropic, OpenAI and Google. `grok-4.6` and `grok-4.5` also list 500k; `grok-4.3` and the `grok-4.20` variants list 1M; `grok-build-0.1` lists 256k.
    - Meta: Llama 4 Scout was announced (5 Apr 2025) with a 10M-token window. It was pre- and post-trained at 256K and relies on iRoPE (interleaved attention layers without positional embeddings, plus inference-time temperature scaling of attention) to generalize to longer inputs.
  - Source: Models and pricing, xAI, undated (read 16 Nov 2026), https://docs.x.ai/docs/models [type: docs] ; The Llama 4 herd, Meta AI, 5 Apr 2025, https://ai.meta.com/blog/llama-4-multimodal-intelligence/ [type: company-blog]
  - Confidence: medium (xAI); high (Llama 4 claim as stated). Volatile: yes. Relevance: useful.
  - Verified: corrected: the original headline ("window sizes outside the big three range from 500K to 10M tokens") was too broad; xAI's own list includes a 256k model. All grok-4.7, grok-4.3/4.20 and Llama 4 figures confirmed.

**C5.** Language models use information at the start and end of a long input better than information in the middle, giving a U-shaped accuracy curve. In the worst position a model can do worse than with no documents at all.
  - Details:
    - Tasks: multi-document QA with 10, 20 and 30 documents, and key-value retrieval.
    - GPT-3.5-Turbo with 20 documents: 75.8% when the answer is in the first document, 53.8% when it is in the 10th. That is below its closed-book accuracy (no documents) of 56.1%.
    - Models tested: MPT-30B-Instruct, LongChat-13B (16K), GPT-3.5-Turbo, GPT-3.5-Turbo (16K), Claude-1.3, Claude-1.3 (100K), and GPT-4 (8K) on a subset of 500 examples.
    - Published in TACL, volume 12, pages 157 to 173 (2024).
  - Source: Lost in the Middle: How Language Models Use Long Contexts, Nelson F. Liu et al. (Stanford and others), v1 6 Jul 2023, v3 20 Nov 2023, https://arxiv.org/abs/2307.03172 (full text read via https://huggingface.co/papers/2307.03172.md) [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. Numbers checked in the full text at https://ar5iv.labs.arxiv.org/html/2307.03172 ; venue at https://aclanthology.org/2024.tacl-1.9/ (the arXiv comment says "accepted ... 2023"; the published volume is 2024).

**C6.** Chroma's "context rot" report found that all 18 models it tested became less reliable as input grew, even on simple retrieval and copying tasks. How information is presented mattered, not just whether it was present.
  - Details:
    - Models: 5 Anthropic, 7 OpenAI (including o3 and GPT-4.1), 3 Gemini (2.0 and 2.5) and 3 Qwen3. The study made 194,480 LLM calls.
    - Questions with low similarity to their "needle" (the planted fact) degraded faster as length grew.
    - One distractor reduced accuracy; four compounded the drop.
    - Haystacks with shuffled sentences beat coherent ones for all 18 models.
    - LongMemEval: focused prompts of about 300 tokens beat full prompts of about 113k tokens for every model.
    - Model families differed: Claude models abstained more often; GPT models hallucinated most when distractors were present.
    - Caveats: only two haystack topics, and no explanation of the mechanism.
  - Source: Context Rot: How Increasing Input Tokens Impacts LLM Performance, Kelly Hong, Anton Troynikov, Jeff Huber (Chroma), 14 Jul 2025, https://www.trychroma.com/research/context-rot [type: other (technical report)]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C7.** When the question and the relevant passage share few words, so literal matching cannot find the answer, long-context accuracy falls much earlier than standard needle-in-a-haystack tests suggest.
  - Details:
    - NoLiMa tested 13 LLMs that each claim at least 128K of context.
    - At 32K tokens, 11 of them fell below 50% of their own short-context score.
    - GPT-4o dropped from 99.3% to 69.7%.
    - Accepted at ICML 2025.
  - Source: NoLiMa: Long-Context Evaluation Beyond Literal Matching, Ali Modarressi et al., v1 7 Feb 2025, v3 9 Jul 2025, https://arxiv.org/abs/2502.05167 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C8.** A model's effective context length can be far shorter than its advertised window. In RULER, only half of 17 models that claim 32K or more tokens performed satisfactorily at 32K, although nearly all of them passed the plain needle-in-a-haystack test.
  - Details:
    - 13 tasks that extend needle-in-a-haystack retrieval with multi-hop tracing and aggregation.
    - Nearly all models dropped sharply as length grew.
    - Published at COLM 2024.
  - Source: RULER: What's the Real Context Size of Your Long-Context Language Models?, Cheng-Ping Hsieh et al., v1 9 Apr 2024, v3 6 Aug 2024, https://arxiv.org/abs/2404.06654 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

**C9.** Long contexts fail in four recognizable ways:
- **Poisoning:** an error enters the context and keeps being reused.
- **Distraction:** the model leans on its accumulated history instead of what it learned in training.
- **Confusion:** irrelevant content, such as tools the task does not need, steers the answer.
- **Clash:** parts of the context contradict each other.
  - Details: Examples the author cites, each now checked in the original study:
    - Gemini 2.5 playing Pokémon (Gemini 2.5 technical report): when the goals and summary sections were "poisoned" with misinformation about the game state, the agent fixated on impossible or irrelevant goals.
    - The same report: once the context grew well beyond 100k tokens, the agent tended to repeat actions from its history instead of making new plans.
    - Databricks (12 Aug 2024): Llama 3.1 405B's performance started to decrease after 32k tokens (GPT-4-0125-preview after 64k).
    - Less is More (Paramanayakam et al., 23 Nov 2024, on the GeoEngine benchmark): a quantized Llama 3.1 8B (q4_K_M) picked the wrong tool when given all 46 tools, although they fit its 16K window, and succeeded with 19.
    - Laban et al., "LLMs Get Lost in Multi-Turn Conversation" (9 May 2025; Microsoft and Salesforce per Breunig, since arXiv lists no affiliations): splitting a prompt across turns lowered performance by 39% on average across six generation tasks, 15 LLMs and over 200,000 simulated conversations. In its Table 1, o3 kept 98.1% of its fully specified single-turn score when the pieces were concatenated into one prompt, but only 64.1% when they arrived over several turns.
  - Source: How Long Contexts Fail, Drew Breunig, 22 Jun 2025, https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html [type: other (blog)]; studies: https://arxiv.org/html/2507.06261 ; https://www.databricks.com/blog/long-context-rag-performance-llms ; https://arxiv.org/html/2411.15399v1 ; https://arxiv.org/abs/2505.06120 ; https://arxiv.org/html/2505.06120v1 [type: paper; company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the o3 figures (98.1 and 64.1) are percentages of o3's fully specified single-turn score (concatenated versus sharded), not raw scores falling from one to the other. All other cited numbers confirmed in the primary studies, so the [secondary] tag was removed.

**C10.** Anthropic defines context engineering as curating the whole token set at every inference step (system prompt, tools, examples, history, external data) to find the smallest set of high-signal tokens. It treats attention as a finite budget that degrades gradually as context grows.
  - Details:
    - Why attention runs short: n tokens create n² pairwise attention relationships, and models see fewer long sequences in training.
    - System prompts should sit at the "right altitude": neither brittle if-else rules nor vague guidance.
    - Tools should be minimal, non-overlapping and token-efficient. A few canonical examples work better than long rule lists.
    - Just-in-time retrieval: the agent keeps lightweight references (file paths, queries, links) and loads content only when needed. Claude Code takes a hybrid approach: it loads CLAUDE.md up front and runs glob and grep at runtime.
    - Long-horizon techniques:
      - Compaction: Claude Code continues from the summary plus the five most recently accessed files.
      - Structured note-taking: to-do lists and a NOTES.md file. In the Pokémon example Claude keeps exact tallies across thousands of game steps; the post quotes a note of the form "for the last 1,234 steps I've been training…".
      - Sub-agents that return condensed summaries of 1,000 to 2,000 tokens.
  - Source: Effective context engineering for AI agents, Anthropic Applied AI team (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield), 29 Sep 2025, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: "1,234 steps" is a sample note quoted in the post, not a count of how long Claude tracked progress ("more than 1,234 steps"). Everything else confirmed.

**C11.** LangChain groups context-engineering techniques into four strategies:
- **Write:** save context outside the window.
- **Select:** pull in only what is relevant.
- **Compress:** keep only the tokens that are needed.
- **Isolate:** split context across sub-agents, sandboxes or separate fields of a state object.
  - Details: Examples given:
    - Write: scratchpads, and the long-term memories in ChatGPT, Cursor and Windsurf.
    - Select: rules files such as CLAUDE.md; RAG over tool descriptions, which the cited RAG-MCP paper (Gan and Sun, 6 May 2025) reports more than triples tool-selection accuracy: 43.13% versus a 13.62% baseline.
    - Compress: Claude Code auto-compacting past 95% of the window (mid-2025 behaviour; now configurable, see C23 and A4); trimming and pruning old messages.
    - Isolate: multi-agent splits, which Anthropic says use up to 15x more tokens; Hugging Face CodeAgent sandboxes; state schemas that keep fields out of the messages the LLM sees.
  - Source: Context Engineering for Agents, LangChain, 2 Jul 2025, https://www.langchain.com/blog/context-engineering-for-agents [type: company-blog]; RAG-MCP, https://arxiv.org/abs/2505.03275 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: traced the "3-fold" figure to its primary source (RAG-MCP abstract: 43.13% vs 13.62%) and removed the [secondary] tag; fixed the cross-reference (C22 → C23). The rest confirmed.

**C12.** Manus treats KV-cache hit rate as the most important metric for a production agent, because agent traffic is dominated by input tokens. It keeps the prefix stable and restricts tools by masking rather than by editing the tool list.
  - Details:
    - Average input-to-output token ratio is about 100:1. Cached Claude Sonnet input cost $0.30 per MTok versus $3.00 uncached at the time, a 10x gap.
    - Prefix rules: no per-second timestamp at the start of the system prompt; append-only history; deterministic serialization (JSON key order); explicit cache breakpoints, at least after the system prompt; for self-hosted models, vLLM prefix caching with routing by session ID.
    - Tool restriction: a state machine masks token logits through response prefill, using three function-calling modes: auto, required, and specified (pick from a subset). Tool-name prefixes such as `browser_` and `shell_` make whole groups easy to mask.
    - Why not remove tools: editing definitions mid-task invalidates the cache and confuses the model when earlier steps refer to tools that are gone.
  - Source: Context Engineering for AI Agents: Lessons from Building Manus, Yichao "Peak" Ji (Manus), 18 Jul 2025, https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus [type: company-blog]
  - Confidence: high. Volatile: no (the prices are). Relevance: core.
  - Verified: confirmed.

**C13.** Manus uses the sandbox file system as unlimited, persistent context, compresses only in ways it can undo, and keeps the goal in view by rewriting a to-do file at the end of the context.
  - Details:
    - Restorable compression: drop a web page's body but keep its URL; drop a document but keep its path.
    - A typical task takes about 50 tool calls. Updating `todo.md` as work proceeds keeps the goal in the most recent tokens.
    - Failed actions and stack traces stay in context so the model can update its beliefs.
    - Structured variation in serialization prevents few-shot ruts. Without it, reviewing 20 résumés drifted into repeated patterns and hallucinations.
    - The team rebuilt the framework four times.
  - Source: Context Engineering for AI Agents: Lessons from Building Manus, Yichao "Peak" Ji (Manus), 18 Jul 2025, https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C14.** Anthropic's Research feature isolates context with a lead agent and parallel sub-agents. It beat a single agent by a wide margin on Anthropic's internal eval, at a large token cost, and it relies on external memory for long runs.
  - Details: Company-reported figures:
    - A Claude Opus 4 lead with Sonnet 4 sub-agents beat single-agent Opus 4 by 90.2% on an internal research eval.
    - On BrowseComp, token usage alone explained 80% of the variance in performance; tokens, tool-call count and model choice together explained 95%.
    - Agents use about 4x the tokens of a chat, and multi-agent systems about 15x.
    - The lead agent saves its plan to memory, because context beyond 200,000 tokens gets truncated.
    - Sub-agents write outputs to external storage and pass back lightweight references, which avoids a "game of telephone" through the lead agent.
    - Parallel tool calls cut research time by up to 90%.
  - Source: How we built our multi-agent research system, Anthropic Engineering, 13 Jun 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high (as reported). Volatile: no. Relevance: core.
  - Verified: confirmed.

**C15.** Cognition argues the opposite for tightly coupled tasks: sub-agents that don't share the full trace make conflicting implicit decisions. It recommends a single-threaded agent, plus a dedicated history-compression model when the context gets long.
  - Details:
    - Two principles: share full agent traces, not just the messages passed between agents; every action carries implicit decisions.
    - Flappy Bird example: one sub-agent built a Mario-style background and another built a bird that didn't look or move like Flappy Bird.
    - Compression is done by a separate model that Cognition fine-tuned (a smaller model). It condenses history into key details, events and decisions.
  - Source: Don't Build Multi-Agents, Walden Yan (Cognition), 12 Jun 2025, https://cognition.com/blog/dont-build-multi-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C16.** Anthropic's context-editing API removes stale content on the server before the prompt reaches the model. By default it clears old tool results once input passes 100K tokens; it can also clear old thinking blocks on request.
  - Details:
    - Beta header `context-management-2025-06-27`; edits go in `context_management.edits`.
    - `clear_tool_uses_20250919` parameters:
      - `trigger`: `input_tokens` or `tool_uses`; default 100,000 input tokens.
      - `keep`: number of most recent tool uses to keep; default 3.
      - `clear_at_least`: minimum tokens to clear, so the cache rewrite is worth paying for.
      - `exclude_tools`: tools whose results are never cleared.
      - `clear_tool_inputs`: also clear the call parameters; default false.
    - Cleared results are replaced with placeholder text.
    - `clear_thinking_20251015` keeps 1 thinking turn by default and must be listed first when combined with other edits.
    - The response reports `context_management.applied_edits` (for example `cleared_tool_uses`, `cleared_input_tokens`).
    - The client keeps the full history. Clearing invalidates the cached prefix from the cleared point onward.
  - Source: Context editing, Anthropic, undated (beta; read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/context-editing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

**C17.** In Anthropic's internal agentic-search eval on Claude Sonnet 4.5, the memory tool plus context editing improved performance by 39% over baseline, and context editing alone by 29%. In a 100-turn web-search eval, context editing cut token use by 84%.
  - Details:
    - Company-reported, in the 29 Sep 2025 launch post for both features (public beta at the time).
    - Agents also finished workflows that otherwise failed from context exhaustion.
    - The eval tasks are not published.
  - Source: Managing context on the Claude Developer Platform, Anthropic, 29 Sep 2025, https://claude.com/blog/context-management [type: company-blog]
  - Confidence: medium (vendor eval without public details). Volatile: no. Relevance: useful.
  - Verified: confirmed.

**C18.** Anthropic's memory tool is a client-side file tool: Claude asks for file operations under a `/memories` prefix, and the application runs them against storage it controls. By November 2026 the tool was stable and needed no beta header.
  - Details:
    - Tool entry: `{"type": "memory_20250818", "name": "memory"}`.
    - Commands: `view` (optional `view_range`; directory listings go 2 levels deep), `create`, `str_replace`, `insert`, `delete`, `rename`.
    - When the tool is present, the API adds a system instruction: check the memory directory first, and assume the context may be reset at any moment.
    - The application's handler must:
      - block path traversal (for example `/memories/../../secrets.env`, including URL-encoded forms);
      - cap file sizes;
      - expire files that haven't been used in a long time;
      - strip sensitive data.
    - Works with context editing (Claude is warned to save to memory before results are cleared) and with compaction.
    - SDK helpers: `BetaAbstractMemoryTool` (Python, C#), `betaMemoryTool` (TypeScript), `BetaLocalFilesystemMemoryTool`.
  - Source: Memory tool, Anthropic, undated (status stable; read 16 Nov 2026), https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (the warning-before-clearing behaviour is stated on the context-editing page, https://platform.claude.com/docs/en/build-with-claude/context-editing).

**C19.** Anthropic's server-side compaction replaces older turns with a summary the model writes, either automatically at a token threshold or when the developer asks for it. The summarization is billed as an extra sampling step.
  - Details:
    - **Threshold compaction:**
      - Beta header `compact-2026-01-12`.
      - Edit `{"type": "compact_20260112", "trigger": {"type": "input_tokens", "value": 150000}}`. The default trigger is 150,000 tokens and the minimum is 50,000.
      - `pause_after_compaction` (default false) stops with `stop_reason: "compaction"`.
      - `instructions` replaces the default summarization prompt completely.
      - The response starts with a block of type `compaction`. On later requests the API ignores every block before it.
      - Usage: `usage.iterations` lists the compaction step and the message step. Top-level input and output token counts exclude compaction, so bill by summing the iterations.
      - Caching: put a breakpoint at the end of the system prompt so that only the summary is written as a new cache entry. `cache_control` can also go on the compaction block.
    - **On-demand compaction:** beta header `compact-2026-09-04` with a top-level `compaction` parameter. Anthropic recommends it where available. It can keep the most recent turns word for word and can run in the background.
    - Available on Claude 4.6 and later models; the threshold page's supported-model list also includes Claude Haiku 4.5 and Mythos Preview.
  - Source: Compaction overview; Compaction at a token threshold, Anthropic, undated (beta; read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/compaction ; https://platform.claude.com/docs/en/build-with-claude/compaction-threshold [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: added that threshold compaction also lists Haiku 4.5 (on-demand compaction lists only 4.6-and-later models, per https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand). All parameter names, defaults, stop reasons, billing and caching advice confirmed.

**C20.** OpenAI's Responses API compacts context either automatically, through a `compact_threshold` inside `context_management`, or through a stateless `/responses/compact` endpoint. Both return an encrypted, opaque compaction item, not a readable summary.
  - Details:
    - The `context_management` entry has `type: "compaction"`. The docs' examples use `compact_threshold: 200000`; no default is given.
    - Server-side compaction emits the item in the same response stream.
    - When chaining input arrays manually, you may drop items older than the latest compaction item. Don't prune when using `previous_response_id`, and don't prune the standalone endpoint's output.
    - Works with zero data retention (ZDR) when `store=false`.
    - OpenAI's caching guide warns that the first request after compaction may reuse less cache, because the prefix has changed.
  - Source: Compaction; Prompt caching, OpenAI, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/guides/compaction ; https://developers.openai.com/api/docs/guides/prompt-caching [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

**C21.** For coding agents, simply masking old tool observations matched LLM summarization's solve rate, at about half the cost of keeping the full history.
  - Details:
    - Setup: SWE-agent on SWE-bench Verified, across five model configurations.
    - Observation masking halved cost compared with the raw agent and matched or slightly beat summarization's solve rate.
    - A hybrid of the two cut cost by a further 7% versus masking alone and 11% versus summarization alone.
    - Early evidence suggests the result carries over to OpenHands.
    - Presented at the DL4C workshop at NeurIPS 2025.
  - Source: The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management, Tobias Lindenbauer et al., v1 29 Aug 2025, v3 27 Oct 2025, https://arxiv.org/abs/2508.21433 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C22.** Chat-style agents have two basic short-term-memory policies, and they fail in opposite ways: trimming keeps only the last N turns, while summarization keeps recent turns word for word and compresses the older ones.
  - Details:
    - Trimming is deterministic, needs no extra model calls and keeps recent tool results intact. But older constraints and IDs disappear abruptly.
    - Summarization keeps long-range decisions. But every refresh adds latency and cost, details can be dropped or misweighted, and a wrong fact in the summary compounds over later turns.
    - OpenAI's customer-support summary template has these sections:
      - product and environment;
      - reported issue;
      - steps tried and results, with exact error codes;
      - identifiers;
      - timeline milestones;
      - tool performance insights;
      - current status and blockers;
      - next recommended step.
    - Uncertain facts are marked UNVERIFIED.
    - Built on Agents SDK Session objects (custom `SessionABC` classes).
  - Source: Context Engineering: Short-Term Memory Management with Sessions from OpenAI Agents SDK, OpenAI Cookbook, undated, https://developers.openai.com/cookbook/examples/agents_sdk/session_memory [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C23.** Claude Code combines instruction files that people write, a memory index the agent writes, and compaction rules that re-inject durable context after summarizing.
  - Details:
    - **CLAUDE.md files:**
      - Scopes: managed policy, project (`./CLAUDE.md` or `./.claude/CLAUDE.md`), user, and local.
      - Files in ancestor directories load at launch; files in subdirectories load on demand.
      - `@path` imports may nest up to four hops. Aim for under 200 lines per file.
      - `AGENTS.md` is read when there is no CLAUDE.md.
    - **Auto memory:** one directory per repository, with a `MEMORY.md` index. The first 200 lines or 25KB load into every session. Notes are typed `user`, `feedback`, `project` or `reference`.
    - **After compaction:**
      - The project-root CLAUDE.md, auto memory and the current plan are re-injected.
      - Up to five of the most recently modified files are re-read; files over 5,000 tokens come back only as a path.
      - Bodies of skills already used are re-injected, capped at 5,000 tokens per skill and 25,000 in total.
    - **Sub-agents** run in their own windows and return only a summary plus metadata.
    - **Commands:** `/compact` accepts focus instructions; `/autocompact` sets the threshold (for example `500k`); `/context` shows what fills the window.
  - Source: How Claude remembers your project; Explore the context window, Anthropic (Claude Code docs), undated (read 16 Nov 2026), https://code.claude.com/docs/en/memory ; https://code.claude.com/docs/en/context-window [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**C24.** Anthropic recommends putting long documents above the instructions with the question at the end, which it says improved response quality by up to 30% in its tests. It also recommends asking the model to quote the relevant passages before answering.
  - Details:
    - The gain is largest on complex inputs with several documents. Company-reported.
    - For work that spans several context windows, the same guide says starting a fresh window can beat compaction: the new session rediscovers state from `progress.txt`, `tests.json` and git logs.
    - It also suggests keeping structured state in JSON and using git as a log of progress.
  - Source: Prompting best practices (long-context and state-management sections), Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices [type: docs]
  - Confidence: medium (vendor test without details). Volatile: no. Relevance: useful.
  - Verified: confirmed.

**C25.** Agent Skills apply progressive disclosure to procedural knowledge. Only each skill's name and description sit in the system prompt; the full `SKILL.md` loads when it is relevant; extra files load, and scripts run, only when needed.
  - Details:
    - A skill is a directory with a `SKILL.md` whose YAML front matter gives a name and a description.
    - Scripts can run without their code entering the context, so the material a skill bundles is effectively unbounded.
    - Published as an open standard on 18 Dec 2025.
    - Security: install skills only from trusted sources, and audit bundled files and any instruction that reaches out to the network.
  - Source: Equipping agents for the real world with Agent Skills, Barry Zhang, Keith Lazuka, Mahesh Murag (Anthropic), 16 Oct 2025 (a dated note on the page, 18 Dec 2025, announces the open standard), https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the post shows no revision date, so "updated 18 Dec 2025" was replaced; the 18 Dec 2025 open-standard date comes from a note on the same page. Content confirmed.

**C26.** Tool definitions alone can take tens of thousands of tokens. Deferring them behind a search tool, or running chains of tool calls in code, keeps both the definitions and the intermediate results out of the window.
  - Details: Company-reported figures:
    - 58 tools across five MCP servers take about 55K tokens (Jira alone about 17K). Anthropic saw definitions reach 134K tokens internally before optimizing.
    - **Tool Search Tool** (`defer_loading: true`):
      - Upfront tokens fell from about 77K to about 8.7K; Anthropic calls this an 85% cut.
      - MCP-eval accuracy rose from 49% to 74% on Opus 4 and from 79.5% to 88.1% on Opus 4.5.
      - It doesn't break prompt caching, because deferred tools never enter the initial prefix.
    - **Programmatic Tool Calling:** tools opt in with `allowed_callers`; Claude's code runs in a sandbox and only the final output returns. Average usage fell from 43,588 to 27,297 tokens (37%).
    - **Tool use examples** (`input_examples`): accuracy on complex parameters rose from 72% to 90%.
  - Source: Introducing advanced tool use on the Claude Developer Platform, Anthropic Engineering, 24 Nov 2025, https://www.anthropic.com/engineering/advanced-tool-use [type: company-blog]
  - Confidence: medium (vendor eval). Volatile: yes. Relevance: useful.
  - Verified: confirmed. Current status: the tool search tool is now stable (see A3).

**C27.** Tool outputs are the main source of context bloat, so tools should paginate, filter and truncate by default, and return fields a person can read.
  - Details:
    - Claude Code caps tool responses at 25,000 tokens by default.
    - A `response_format` enum (`concise` or `detailed`) cut a Slack example from 206 tokens to 72.
    - Replacing UUIDs with names improved retrieval precision and reduced hallucination.
    - Truncation messages should point the agent toward narrower queries.
  - Source: Writing effective tools for agents, with agents, Anthropic Engineering, 11 Sep 2025, https://www.anthropic.com/engineering/writing-tools-for-agents [type: company-blog]
  - Confidence: high. Volatile: yes (the 25K default). Relevance: useful.
  - Verified: confirmed; the 25,000-token default is still current in Nov 2026 for MCP tool responses (`MAX_MCP_OUTPUT_TOKENS`) and file reads, per https://code.claude.com/docs/en/env-vars (see A5).

**C28.** For agents that span many context windows, Anthropic found compaction alone insufficient. Its harness instead starts with an initializer session that writes durable state files, followed by sessions that each add one verified feature.
  - Details:
    - The initializer writes `init.sh`, `claude-progress.txt`, a JSON feature list (over 200 features, all marked failing at first) and an initial git commit.
    - Each later session reads the git log, the progress file and the feature list, runs a basic test, implements one feature, commits, and updates the notes.
    - The model was less likely to overwrite JSON inappropriately than Markdown.
    - Testing through browser automation (the Puppeteer MCP server) caught bugs that unit tests missed.
    - Model: Opus 4.5.
  - Source: Effective harnesses for long-running agents, Justin Young (Anthropic), 26 Nov 2025, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

**C29.** Anthropic's prompt cache matches an exact prefix in the order tools, then system, then messages. You enable it either with one top-level `cache_control` field, which follows the growing conversation, or with up to four explicit breakpoints.
  - Details:
    - **Setup:** `cache_control: {"type": "ephemeral"}`. Automatic caching uses one of the four breakpoint slots and isn't available on Bedrock's `bedrock-runtime` endpoint.
    - **Matching:**
      - Each breakpoint writes one entry covering the whole prefix up to that point.
      - On a miss, the system looks back at most 20 block positions per breakpoint. A run of consecutive `tool_use` blocks, or of `tool_result` blocks, counts as one position.
      - A hit needs a 100% identical prefix.
    - **What invalidates what:** changing tool definitions invalidates everything. Changing `tool_choice`, or adding or removing images, invalidates the messages. Thinking and effort settings are rendered into the prompt, so changing them invalidates the messages too.
    - **Minimum cacheable length** (shorter prompts are silently not cached):
      - 512 tokens: Fable and Mythos 5.x, Opus 5.5, Opus 5, Sonnet 5.5, Haiku 5.5.
      - 1,024 tokens: Opus 4.8, Sonnet 5, Sonnet 4.6 and 4.5, Opus 4.1 and 4, Sonnet 4.
      - 2,048 tokens: Opus 4.7, Mythos Preview.
      - 4,096 tokens: Opus 4.6, Opus 4.5, Haiku 4.5.
    - **Lifetime:**
      - An entry is usable only after the first response starts.
      - The TTL counts from the start of the request, and each hit refreshes it at no extra cost.
      - Caches are isolated per workspace (per organization on Bedrock and Google-managed Vertex).
      - Only in-memory KV representations and hashes are stored, never raw text at rest; caching is eligible for ZDR.
    - **Usage fields:** `input_tokens` (tokens after the last breakpoint) + `cache_creation_input_tokens` + `cache_read_input_tokens` = total input.
    - **Pre-warming:** send a request with `max_tokens: 0`.
  - Source: Prompt caching, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/prompt-caching [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

**C30.** Anthropic cache prices relative to base input: a 5-minute write costs 1.25x and a 1-hour write 2x. Reads cost 0.1x on most models, 0.05x on Opus 5.5 and Sonnet 5.5, and 0.025x on Fable 5.1, Fable 5.2, Mythos 5.1 and Mythos 5.2.
  - Details:
    - Break-even: a 5-minute entry pays off after one read, a 1-hour entry after two.
    - Prices per MTok (base / 5m write / 1h write / hit):

      | Model | Base | 5m write | 1h write | Hit |
      | --- | --- | --- | --- | --- |
      | Opus 5.5 | $4 | $5 | $8 | $0.20 |
      | Sonnet 5.5 | $2 | $2.50 | $4 | $0.10 |
      | Fable 5.2 | $8 | $10 | $16 | $0.20 |
      | Haiku 5.5 (prompt ≤100K) | $0.10 | $0.125 | $0.20 | $0.01 |
      | Sonnet 4.5 | $3 | $3.75 | $6 | $0.30 |

    - Fable 5 and Mythos 5 still read at 0.1x ($1/MTok).
    - The multipliers stack with the Batch API's 50% discount and the 1.1x multiplier for US-only inference (`inference_geo`, Claude 4.6 and later).
  - Source: Pricing, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/about-claude/pricing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

**C31.** Anthropic's cache diagnostics report where two consecutive requests diverged, so a silent cache miss comes with a named cause.
  - Details:
    - Send `diagnostics: {"previous_message_id": null}` on the first turn, then the previous response's id on each later turn.
    - The response's `diagnostics.cache_miss_reason.type` is one of:
      - `model_changed`, `system_changed`, `tools_changed` or `messages_changed`, each with an estimate in `cache_missed_input_tokens`;
      - `previous_message_not_found`;
      - `unavailable`, for example when `tool_choice`, `thinking` or `context_management` changed.
    - Only the earliest divergence is reported.
    - Claude API only; stable. Only hashes and token-count estimates are stored, briefly.
  - Source: Cache diagnostics, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**C32.** OpenAI caches prompts by default. On GPT-5.6 and later it works much like Anthropic's: implicit or explicit breakpoints, two lifetimes, a premium on writes, and reads at 0.1x (0.05x on GPT-6.1 Sol and Terra). Earlier models cache implicitly with no write charge.
  - Details:
    - **GPT-5.6 and later:**
      - `prompt_cache_options.mode` is `implicit` (OpenAI places a breakpoint at the end of the latest eligible message) or `explicit` (no breakpoints means no caching). The guide says caching is on by default and that OpenAI chooses breakpoints out of the box, which matches implicit mode, but it never labels either mode as the default.
      - Breakpoints are set with `prompt_cache_breakpoint`; each request has four write slots, and an implicit breakpoint uses one of them.
      - `prompt_cache_options.ttl` is `"30m"` (default) or `"12h"`.
      - Writes cost 1.25x (30m) or 2.5x (12h) of the uncached input price; these are total rates, not surcharges.
      - Minimum of 1,024 visible input tokens; a `prewarm` option exists.
      - Usage reports `cached_tokens` and `cache_write_tokens` under `usage.input_tokens_details`, with `ttl_30m_tokens`/`ttl_12h_tokens` under `cache_write_tokens_details`.
    - **Earlier models:**
      - Requests are routed by a hash of the first prompt tokens and an optional `prompt_cache_key`. Keep each key to about 15 requests per minute in total across all prefixes that use it; above that, overflow traffic goes to machines without the cache.
      - `prompt_cache_retention` is `in_memory` (typically 5 to 10 minutes of inactivity, up to 1 hour) or `24h` (typically about 30 minutes, up to 24 hours). Where both are supported, organizations without ZDR default to `24h` and ZDR organizations to `in_memory`.
      - `24h` is available on gpt-5.5 and gpt-5.5-pro (24h only), gpt-5.4, gpt-5.2, the gpt-5.1 family, gpt-5, gpt-5-codex and gpt-4.1.
    - **Privacy:** caches hold KV tensors, not text, and are not shared across organizations or regional processing boundaries. They are compatible with ZDR.
    - The guide says the discount reaches "up to 95%".
  - Source: Prompt caching, OpenAI, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/guides/prompt-caching [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: (1) the guide doesn't literally name `implicit` as the default mode; (2) the ~15 RPM guidance applies per key across all its prefixes, not per prefix-and-key pair; (3) the TTL counters sit under `cache_write_tokens_details`; (4) gpt-5.5-pro is also 24h-only; (5) added the ZDR-dependent retention default.

**C33.** Gemini applies implicit caching automatically on Gemini 2.5 and newer models, without guaranteeing a saving. Explicit caching (a cache object with a TTL) guarantees the discount but charges for storage time, and it isn't available on Gemini 4.
  - Details:
    - Minimum prompt for implicit caching: 4,096 tokens (Gemini 4 Carbon, Argon and Hydrogen, 3.8 Flash, 3.6 Flash, 3.1 Pro Preview); 2,048 tokens (2.5 Flash, 2.5 Pro).
    - Gemini 4 multi-turn: the previous request is cached in full only if the new request adds at least 2,050 tokens. Otherwise the last 2,050 tokens are re-processed at full price.
    - Explicit caching:
      - In `v1beta`, for Gemini 3 and 2.5 models only.
      - TTL defaults to 1 hour, with no minimum or maximum.
      - Billed for cached tokens at the reduced rate plus storage time.
      - Implicit caching does not apply to a request that uses an explicit cache.
    - To get more implicit hits: put large shared content first, and send requests with similar prefixes close together.
  - Source: Context caching, Google (Gemini API docs), undated (read 16 Nov 2026), https://aistudio.google.com/docs/caching ; https://aistudio.google.com/docs/caching?generate-content=true [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

**C34.** Gemini's cached-input price is 10% of the input price on Gemini 2.5 and 3.x models and 5% on Gemini 4 models. Explicit caches also pay an hourly storage fee.
  - Details: Prices per MTok:

    | Model | Input | Cached input | Storage per hour |
    | --- | --- | --- | --- |
    | Gemini 4 Carbon / Argon (until 30 Nov 2026) | $2.00 | $0.10 | not listed |
    | Gemini 4 Carbon / Argon (from 1 Dec 2026) | $4.00 | $0.20 | not listed |
    | Gemini 4 Hydrogen | $1.50 | $0.075 | not listed |
    | Gemini 3.8 Flash and 3.6 Flash (until 31 Dec 2026) | $0.75 | $0.075 | $0.50 |
    | Gemini 3.1 Pro Preview, prompt ≤200K | $2.00 | $0.20 | $4.50 |
    | Gemini 3.1 Pro Preview, prompt >200K | $4.00 | $0.40 | $4.50 |
    | Gemini 2.5 Pro (prompt ≤200K) | $1.25 | $0.125 | $4.50 |
    | Gemini 2.5 Flash | $0.30 | $0.03 | $1.00 |

  - Source: Pricing, Google (Gemini API docs), undated (read 16 Nov 2026), https://aistudio.google.com/docs/pricing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (3.8 and 3.6 Flash prices double from 1 Jan 2027; Gemini 4 lists no storage price, consistent with Gemini 4 having no explicit caching).

**C35.** vLLM's automatic prefix caching identifies each full KV block by a hash chained from its parent block, its tokens and some extra keys, so any request that shares a prefix reuses those blocks. The V1 engine turned it on by default.
  - Details:
    - Extra keys: LoRA ID, multimodal input hashes, and `cache_salt`. The salt is mixed into the first block, so only requests with the same salt share blocks; this defends against timing attacks.
    - Only full blocks are cached.
    - Free blocks sit in an LRU queue with reference counts. A finished request's blocks are queued in reverse order, so its last block, the least likely to be reused, is evicted first.
    - `--prefix-caching-hash-algo` options: `sha256` (default since v0.11), `sha256_cbor` (reproducible), `xxhash` and `xxhash_cbor` (faster, but collisions are a risk with multiple tenants).
    - Flags: `--enable-prefix-caching` / `--no-enable-prefix-caching`.
    - It speeds up prefill only, not decoding.
    - V1 (27 Jan 2025): on by default, losing under 1% of throughput even at a 0% hit rate.
  - Source: Automatic Prefix Caching (design doc and feature page), vLLM project, undated, https://docs.vllm.ai/en/latest/design/prefix_caching.html ; vLLM V1 alpha release blog, vLLM team, 27 Jan 2025, https://vllm.ai/blog/2025-01-27-v1-alpha-release [type: docs; company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed; prefill-only and flag details checked at https://docs.vllm.ai/en/latest/features/automatic_prefix_caching.html

**C36.** SGLang's RadixAttention keeps a radix tree from token sequences to cached KV tensors, so shared prefixes are reused automatically: system prompts, few-shot examples, chat history and tree-of-thought branches. It evicts least-recently-used leaves and schedules requests with the cache in mind.
  - Details:
    - The tree lives on the CPU; KV tensors are paged on the GPU, one token per page.
    - The January 2024 blog reported up to 5x higher throughput than vLLM 0.2.5, Guidance and TGI on Llama-7B and Mixtral-8x7B.
    - The paper reports up to 6.4x across agent control, reasoning, JSON decoding and multi-turn chat.
  - Source: Fast and Expressive LLM Inference with RadixAttention and SGLang, LMSYS, 17 Jan 2024, https://lmsys.org/blog/2024-01-17-sglang/ ; SGLang: Efficient Execution of Structured Language Model Programs, Lianmin Zheng et al., v2 6 Jun 2024, https://arxiv.org/abs/2312.07104 [type: company-blog; paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C37.** Across replicas, prefix caches pay off only if the router knows which replica holds each prefix. In llm-d's benchmark, prefix-cache-aware scheduling cut p90 time to first token from tens of seconds to about half a second.
  - Details:
    - How it works: vLLM pods emit KV events; the `llm-d-kv-cache` library builds a global index from block hashes to pods; a prefix-cache score is combined with load-aware scores.
    - Benchmark setup: 8 vLLM pods with 2 H100s each (16 GPUs), Qwen 32B, 150 tenants each with a 6,000-token shared prefix, 1,200-token queries, load rising from 3 to 60 QPS.
    - Results: p90 TTFT 0.542 s with precise scheduling, 31.083 s with approximate scheduling, 92.551 s with random routing. Output throughput 8,730, 6,944.4 and 4,428.7 tokens/s respectively.
    - Project-reported.
  - Source: KV-Cache Wins You Can See: From Prefix Caching in vLLM to Distributed Scheduling with llm-d, llm-d project, 24 Sep 2025, https://llm-d.ai/blog/kvcache-wins-you-can-see [type: company-blog]
  - Confidence: high (as reported). Volatile: no. Relevance: useful.
  - Verified: confirmed (the table also shows load-only scheduling at 94.865 s p90 TTFT).

**C38.** A shared prompt cache is a side channel: cached prompts return faster, so timing reveals whether someone sent a prefix before. An ICML 2025 audit used this to detect cache sharing across users at seven API providers, including OpenAI.
  - Details:
    - Risk: an attacker can test whether another user sent a given prefix.
    - Mitigations: isolate caches per organization or workspace (both Anthropic's and OpenAI's docs now state there is no sharing across organizations) and use per-tenant salts (vLLM `cache_salt`).
    - The audit also found evidence that OpenAI's embedding model is a decoder-only Transformer.
  - Source: Auditing Prompt Caching in Language Model APIs, Chenchen Gu, Xiang Lisa Li, Rohith Kuditipudi, Percy Liang, Tatsunori Hashimoto, v1 11 Feb 2025, v2 13 Jul 2025, https://arxiv.org/abs/2502.07776 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the mitigations are the researcher's synthesis from the vendor docs in C29, C32 and C35; the paper's abstract proposes none).

**C39.** Stateless chat APIs re-send the full history on every turn, so total input tokens grow quadratically with the number of turns. Caching lowers the price of the repeated part but not its token count; compaction or trimming is what bounds it.
  - Details: Derived (my arithmetic):
    - **Formula:** with a fixed prefix S and k new tokens per turn, turn t sends about S + k·t tokens. Over T turns that is S·T + k·T(T+1)/2.
    - **Worked example:** S = 6,000, k = 1,500, T = 30:
      - Total input: 180,000 + 697,500 = 877,500 tokens, although only 51,000 tokens of new content exist.
      - At $2/MTok base (Claude Sonnet 5.5 or GPT-6.1 Sol), with no caching: about $1.76.
      - With ideal caching (each turn writes its roughly 1,500 new tokens at $2.50/MTok and reads the rest at $0.10/MTok): 51,000 × $2.50 + 826,500 × $0.10 per MTok, about $0.13 + $0.08 = $0.21. That is about 88% less, but the read term is still quadratic.
    - Cached tokens still count toward the window.
    - A user who is idle longer than the TTL forces a full re-write.
    - Output tokens are priced separately.
  - Source: Context windows (each turn's input carries all prior history; cached prefixes still occupy the window), Anthropic, undated, https://platform.claude.com/docs/en/build-with-claude/context-windows ; prices from C30 and C2 [type: docs] (calculation derived)
  - Confidence: high (formula); medium (example assumptions). Volatile: no (formula); yes (prices). Relevance: core.
  - Verified: confirmed (arithmetic recomputed: 877,500 × $2 = $1.755; writes $0.1275 + reads $0.0827 ≈ $0.21; both doc statements checked on the cited page).

**C40.** CoALA divides agent memory into short-term working memory and three long-term stores:
- **Episodic:** past experiences.
- **Semantic:** facts about the world and about the agent itself.
- **Procedural:** skills, held implicitly in the model's weights and explicitly in the agent's code and prompts.
  - Details:
    - Internal actions:
      - Retrieval moves information from long-term memory into working memory.
      - Reasoning updates working memory.
      - Learning writes to long-term memory. It can update episodic, semantic or procedural memory; procedural updates mean fine-tuning or editing code or prompts, which the authors call risky.
    - Decision cycle: plan (propose, evaluate and select an action), then execute it, either as an external action or as a learning step.
    - v3 is the TMLR camera-ready version (15 Mar 2024).
  - Source: Cognitive Architectures for Language Agents, Theodore R. Sumers, Shunyu Yao, Karthik Narasimhan, Thomas L. Griffiths, v1 5 Sep 2023, v3 15 Mar 2024, https://arxiv.org/abs/2309.02427 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed; definitions checked in the full text at https://ar5iv.labs.arxiv.org/html/2309.02427

**C41.** Generative agents record every observation in a natural-language memory stream, retrieve memories by a weighted sum of recency, importance and relevance, and periodically write higher-level reflections.
  - Details:
    - Score = α_rec·recency + α_imp·importance + α_rel·relevance. Each term is min-max scaled to [0, 1], and all three weights are set to 1.
    - Recency: exponential decay with factor 0.995 per sandbox game hour since the memory was last retrieved.
    - Importance: an LLM rating from 1 to 10 assigned when the memory is written (cleaning a room scored 2, asking a crush out scored 8).
    - Relevance: cosine similarity between the memory's embedding and the query's.
    - Reflection runs when the summed importance of recent events exceeds 150, roughly two or three times per simulated day.
    - 25 agents; UIST '23.
  - Source: Generative Agents: Interactive Simulacra of Human Behavior, Joon Sung Park, Joseph C. O'Brien, Carrie J. Cai, Meredith Ringel Morris, Percy Liang, Michael S. Bernstein, v1 7 Apr 2023, v2 6 Aug 2023, https://arxiv.org/abs/2304.03442 (text read via https://ar5iv.labs.arxiv.org/html/2304.03442) [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (UIST '23 appears in the paper's header; the arXiv page lists no venue).

**C42.** MemGPT introduced "virtual context management": like an operating system's memory hierarchy, the LLM pages information between its limited context and external storage through function calls, with interrupts handling control flow.
  - Details:
    - Evaluated on analysing documents larger than the window and on multi-session chat.
    - v1 Oct 2023, v2 Feb 2024; authors include Ion Stoica and Joseph E. Gonzalez.
  - Source: MemGPT: Towards LLMs as Operating Systems, Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, Joseph E. Gonzalez, v1 12 Oct 2023, v2 12 Feb 2024, https://arxiv.org/abs/2310.08560 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed; the "function calls" mechanism is stated in Section 2.3 of the full text (https://ar5iv.labs.arxiv.org/html/2310.08560), not in the abstract. See A9 for the tiers.

**C43.** Letta (formerly MemGPT) organizes memory into four parts: editable in-context memory blocks, a message buffer, searchable recall memory (the full history on disk), and archival memory (indexed external knowledge). Sleep-time agents maintain memory asynchronously.
  - Details:
    - A memory block has a label, a description, a value and a character limit. Agents rewrite blocks with tools.
    - When the window fills, Letta evicts part of the messages (its example: 70%) and folds them into recursive summaries.
    - Letta treats RAG as a tool used by memory, not as memory itself.
    - 2026 changes, as of 16 Nov 2026:
      - The `letta` repository moved its V1 API server to an archive branch, and development moved to Letta Code.
      - Letta Code tracks memory in a git-backed "MemFS".
      - It renamed sleep-time compute "dreaming", with the commands `/sleeptime`, `/dream` and `/reflect`.
  - Source: Agent Memory: How to Build Agents that Learn and Remember, Letta, 7 Jul 2025, https://www.letta.com/blog/agent-memory ; letta-ai/letta and letta-ai/letta-code READMEs, read 16 Nov 2026, https://github.com/letta-ai/letta ; https://github.com/letta-ai/letta-code [type: company-blog; repo]
  - Confidence: high (concepts); medium (2026 restructuring). Volatile: yes. Relevance: core.
  - Verified: confirmed.

**C44.** Mem0 extracts candidate facts from each exchange, then has an LLM reconcile each one against similar stored memories with one of four operations: ADD, UPDATE, DELETE or NOOP. Its graph variant, Mem0g, stores entity-relation triplets and marks contradicted relations invalid instead of deleting them.
  - Details:
    - Extraction sees a running conversation summary plus the last m = 10 messages.
    - For each candidate fact, s = 10 similar memories are retrieved, and the LLM picks the operation through a tool call.
    - GPT-4o-mini performs the memory operations; Mem0g uses Neo4j.
  - Source: Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory, Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, Deshraj Yadav (Mem0), 28 Apr 2025, https://arxiv.org/abs/2504.19413 (HTML v1 read) [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C45.** In the Mem0 paper's own LoCoMo evaluation, putting the full conversation in context scored highest. Mem0's advantage was latency and tokens, not accuracy, though it beat OpenAI memory, LangMem, Zep and RAG as the authors configured them.
  - Details: Vendor-authored.
    - LLM-as-a-Judge (J) scores: full context 72.90%, Mem0g 68.44%, Mem0 66.88%, Zep 65.99%, best RAG (k=2, 256-token chunks) 60.97%, LangMem 58.10%, OpenAI 52.90%, A-Mem 48.38%.
    - Total latency p50/p95: Mem0 0.708/1.440 s, Mem0g 1.091/2.590 s, full context 9.870/17.117 s.
    - Memory tokens per conversation: Mem0 about 7k, Mem0g about 14k, Zep over 600k, full context about 26k.
    - Abstract headlines: 26% relative J gain over OpenAI, 91% lower p95 latency and over 90% token savings versus full context. (The paper's Section 4.3 gives 92% for the p95 reduction.)
  - Source: Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory, Prateek Chhikara et al. (Mem0), 28 Apr 2025, https://arxiv.org/html/2504.19413v1 [type: paper]
  - Confidence: high (as reported). Volatile: no. Relevance: core.
  - Verified: confirmed.

**C46.** Zep disputes Mem0's numbers. It says Mem0 misconfigured Zep, that a correct setup scores 75.14% J on LoCoMo (above full context), and that LoCoMo is too short to test memory.
  - Details: Vendor-reported; I found no independent replication.
    - Alleged setup errors: both speakers given the user role; timestamps appended to message text instead of set in the `created_at` field; searches run one after another instead of in parallel.
    - Corrected search p95 latency: 0.632 s (Mem0 base: 0.200 s; Mem0 graph: 0.657 s).
    - Benchmark critique: conversations of about 16k to 26k tokens fit in modern windows; there are no knowledge-update questions; category 5 has no ground truth; some image questions can't be answered.
  - Source: Lies, Damn Lies, & Statistics: Is Mem0 Really SOTA in Agent Memory?, Daniel Chalef and Preston Rasmussen (Zep), 6 May 2025 (modified 3 Jun 2026), https://www.getzep.com/blog/lies-damn-lies-statistics-is-mem0-really-sota-in-agent-memory/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed.

**C47.** In April 2026 Mem0 announced a new memory algorithm with much higher benchmark scores, but the scores apply only to its managed platform.
  - Details: Company-reported README table (old → new score, tokens, p50 latency):

    | Benchmark | Old | New | Tokens | p50 latency |
    | --- | --- | --- | --- | --- |
    | LoCoMo | 71.4 | 92.5 | 7.0K | 0.88 s |
    | LongMemEval | 67.8 | 94.4 | 6.8K | 1.09 s |
    | BEAM (1M) | n/a | 64.1 | 6.7K | 1.00 s |
    | BEAM (10M) | n/a | 48.6 | 6.9K | 1.05 s |

    The README tells open-source users to expect gains that are directionally similar but not identical.
  - Source: mem0ai/mem0 README, Mem0, read 16 Nov 2026, https://github.com/mem0ai/mem0 [type: repo]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**C48.** Zep's engine, Graphiti, stores memory as a temporal knowledge graph with three tiers and edges that carry two timelines. A contradicted fact gets an end date instead of being overwritten, and Zep reported beating the full-context baseline on LongMemEval with a fraction of the tokens.
  - Details: Vendor-authored.
    - **Tiers:**
      - Episode subgraph: raw messages, stored losslessly.
      - Semantic entity subgraph: entities, with facts as edges.
      - Community subgraph: clusters of entities with summaries, found by label propagation.
    - **Two timelines:** each edge has `t_valid` and `t_invalid` on the event timeline, and `t'_created` and `t'_expired` on the ingestion timeline. An LLM compares new edges with related ones and sets `t_invalid` on contradicted edges.
    - **Retrieval:** cosine similarity, BM25 and breadth-first graph search, reranked by RRF, MMR, episode mentions, node distance or a cross-encoder.
    - **LongMemEval with gpt-4o:**
      - Accuracy 71.2% versus 60.2% for the full ~115k-token context. The paper states an 18.5% gain; the table's ratio is about 18.3%.
      - Latency 2.58 s versus 28.9 s, with about 1.6k context tokens.
      - Regressions: single-session-assistant questions fell 17.7% (gpt-4o) and 9.06% (gpt-4o-mini).
    - **DMR benchmark:** 94.8%, versus 93.4% for MemGPT.
  - Source: Zep: A Temporal Knowledge Graph Architecture for Agent Memory, Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, Daniel Chalef (Zep), 20 Jan 2025, https://arxiv.org/abs/2501.13956 (HTML v1 read) [type: paper]
  - Confidence: high (as reported). Volatile: no. Relevance: core.
  - Verified: confirmed (DMR figures are with gpt-4-turbo; checked at https://arxiv.org/html/2501.13956v1).

**C49.** LangMem (from LangChain) covers three memory types:
- **Semantic:** either a collection of records or a single profile document.
- **Episodic:** saved successful interactions.
- **Procedural:** prompt optimization.

Memories can be formed in the hot path or in the background.
  - Details:
    - Hot-path writes take effect immediately but add latency. Background writes add no latency and recall more, but arrive later.
    - Collections risk extracting too much or too little; profiles are easy to edit but hold only what the schema defines, updated in place.
    - API: `create_memory_manager`, `create_memory_store_manager`, `create_manage_memory_tool`, `create_prompt_optimizer`.
    - Storage: LangGraph `BaseStore`, with templated namespaces (for example, one per user).
    - Latest release: 0.0.30 on PyPI, 27 Oct 2025.
  - Source: LangMem conceptual guide, LangChain, undated (read 16 Nov 2026), https://langchain-ai.github.io/langmem/concepts/conceptual_guide/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the guide's stated profile drawback is that profiles keep only what the schema defines; "keep no history" was the researcher's inference and was replaced. Version and date confirmed at https://pypi.org/project/langmem/ (MIT).

**C50.** LongMemEval tests five long-term-memory abilities with 500 questions: information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention. Commercial assistants and long-context LLMs lost about 30% accuracy over sustained interactions.
  - Details:
    - The paper splits memory design into indexing, retrieval and reading.
    - Proposed fixes:
      - Session decomposition, to set the granularity of stored values.
      - Fact-augmented key expansion, for indexing.
      - Time-aware query expansion, to narrow the search to the right time range.
    - ICLR 2025.
  - Source: LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory, Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, Dong Yu, v1 14 Oct 2024, v2 4 Mar 2025, https://arxiv.org/abs/2410.10813 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C51.** Agentic Context Engineering (ACE) treats an agent's context as a playbook that grows through small incremental updates from generation, reflection and curation steps. The goal is to avoid two failure modes of repeated rewriting:
- **"Brevity bias":** concise summaries drop domain knowledge.
- **"Context collapse":** detail erodes with each rewrite.
  - Details:
    - +10.6% on agent tasks and +8.6% on finance tasks over strong baselines, without labeled supervision.
    - Matched the top-ranked production agent on the AppWorld leaderboard's overall average, using a smaller open-source model.
    - ICLR 2026.
  - Source: Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models, Qizheng Zhang et al., v1 6 Oct 2025, v3 29 Mar 2026, https://arxiv.org/abs/2510.04618 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the abstract adds that ACE surpassed that agent on the harder test-challenge split).

**C52.** ChatGPT memory has two mechanisms: explicit saved memories, and implicit reference to past chats. Deleting a chat does not delete the saved memories that came from it.
  - Details:
    - Timeline: test announced 13 Feb 2024; broad rollout 5 Sep 2024; reference to all past chats from 10 Apr 2025 (Plus and Pro); a lightweight version for Free users from 3 Jun 2025.
    - Controls: switch either mechanism off; delete or clear saved memories. Temporary chats never create or update memories; since 27 Aug 2026 the user chooses before starting whether one uses existing memories, custom instructions and plugins ("Unpersonalized" turns them off). Memory can be limited to one project ("project-only memory"; existing unshared projects can switch between default and project-only since 14 Aug 2026).
    - Retention: logs of deleted saved memories may be kept for up to 30 days. Turning off chat-history reference schedules deletion within 30 days.
    - In ChatGPT for Healthcare and ChatGPT Enterprise with Regulated Workspace, improved memory is off by default and is not covered by the Business Associate Agreement (BAA, the US health-privacy contract), so protected health information shouldn't go into it.
  - Source: Memory and new controls for ChatGPT, OpenAI, 13 Feb 2024 (updated through 3 Jun 2025), https://openai.com/index/memory-and-new-controls-for-chatgpt/ ; Memory FAQ, OpenAI Help Center, undated (read 16 Nov 2026), https://help.openai.com/en/articles/8590148-memory-faq [type: company-blog; docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: "temporary chats neither use nor create memory" is out of date (they can now use existing memory but still never create it); the project-only and BAA statements are now framed in the FAQ's section on regulated workspaces, so their scope was made explicit. Timeline and 30-day retention confirmed. Also checked https://help.openai.com/en/articles/6825453-chatgpt-release-notes (entries of 14 and 27 Aug 2026).

**C53.** Claude's app memory is scoped per project (each project has its own memory, which users can view and edit), and incognito chats are not saved to memory or chat history.
  - Details:
    - Launched 11 Sep 2025 for Team and Enterprise (admins can turn it off); rolled out to Pro and Max from 23 Oct 2025.
    - Users can import memories from other assistants and export their own.
    - Anthropic reports testing on wellbeing topics, over-accommodation and attempts to bypass safeguards before the wider rollout.
    - As of Nov 2026 the Help Center describes a newer experience: memory is on by default on Free, Pro, Max and Ultra; it is saved as individual topics during chats rather than as summaries written after a chat ends; sensitive topics such as health or politics are not saved unless the user opts in; memory can be switched off for a single chat; inside a project Claude uses that project's memory plus memory from non-project chats, unless "Use account memory" is turned off for the project.
  - Source: Claude memory announcement, Anthropic, 11 Sep 2025 (updated 23 Oct 2025), https://claude.com/blog/memory [type: company-blog]; Using Claude's chat search and memory, Claude Help Center, undated (read 16 Nov 2026), https://support.claude.com/en/articles/11817273-using-claude-s-chat-search-and-memory-to-build-on-previous-context [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: (1) "incognito chats neither read nor write memory": both sources say only that incognito chats aren't saved to memory, so "read" was removed; (2) added the current Help Center behaviour, which replaces the 2025 per-project summary model. Launch dates, import/export and safety testing confirmed on the blog.

**C54.** Anthropic's Managed Agents memory stores mount persistent, versioned memory into an agent's sandbox as files. They support read-only mounts and redaction for compliance.
  - Details:
    - Beta header `agent-memory-2026-07-22`.
    - A store is a workspace-scoped set of text documents, mounted under `/mnt/memory/<slug>/`.
    - Access is `read_write` (the default) or `read_only`, enforced at the filesystem level.
    - Limits: up to 8 stores per session; each memory at most 100 kB (about 25k tokens); at most 10,000 memories per store; per-attachment instructions up to 4,096 characters.
    - Versions:
      - Every change creates an immutable version (`memver_...`), kept for 30 days; recent versions of a live memory are always kept.
      - Redaction scrubs the content of a past version but keeps the audit trail, for example to remove leaked PII or honour a deletion request.
      - The current head version can't be redacted.
    - The docs warn that a prompt injection in untrusted input can write malicious memories that later sessions will trust.
    - Not eligible for ZDR.
  - Source: Using agent memory (Managed Agents), Anthropic, undated (beta; read 16 Nov 2026), https://platform.claude.com/docs/en/managed-agents/memory [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (ZDR exception: self-hosted Managed Agents; sending `managed-agents-2026-04-01` together with `agent-memory-2026-07-22` on a memory-store call returns a 400).

**C55.** Anthropic "dreams" are offline consolidation jobs. Claude reads a memory store plus 1 to 100 past session transcripts and writes a new store: duplicates merged, stale or contradicted entries replaced, new insights added. The input store is left untouched so a person can review the result.
  - Details:
    - Research preview; beta headers `managed-agents-2026-04-01` and `dreaming-2026-04-21`.
    - Optional `instructions` steer what gets synthesized (focus areas); they are not line-by-line edits.
    - A dream takes minutes to hours. Its output store can be attached to future sessions or discarded.
    - Billed at standard token rates; cost grows roughly linearly with the number and length of sessions.
  - Source: Dreams, Anthropic, undated (research preview; read 16 Nov 2026), https://platform.claude.com/docs/en/managed-agents/dreams [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**C56.** Memory turns a one-time prompt injection into a persistent compromise. In a 2024 exploit, instructions hidden in a web page were saved into ChatGPT's memory, after which every later chat was leaked to an attacker.
  - Details:
    - Named "SpAIware" (20 Sep 2024); it targeted the ChatGPT macOS app.
    - Data left through rendered image URLs with the data in the query string.
    - OpenAI closed the exfiltration path in version 1.2024.247, but untrusted content could still trigger the memory tool.
    - Advice: review saved memories, turn memory off, or use temporary chats.
  - Source: Spyware Injection Into Your ChatGPT's Long-Term Memory (SpAIware), Johann Rehberger (Embrace The Red), 20 Sep 2024, https://embracethered.com/blog/posts/2024/chatgpt-macos-app-persistent-data-exfiltration/ [type: other (security research blog)]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C57.** An attacker can poison an agent's memory without write access. MINJA plants malicious records through ordinary queries: bridging reasoning steps link future victim queries to the attacker's steps, and an "indication prompt" that seeds them is shortened step by step until it disappears. The records are then retrieved for real victims' queries.
  - Details:
    - Threat model: the attacker can only send queries and see outputs.
    - Averaged across the paper's settings (EHRAgent, the RAP web-shopping agent and a QA agent, on GPT-4 and GPT-4o): 98.2% injection success rate and 76.8% attack success rate. Per-setting attack success ranged from 57.0% (EHRAgent on MIMIC-III) to 98.9% (RAP with GPT-4o).
    - v5 revised 12 Feb 2026.
  - Source: Memory Injection Attacks on LLM Agents via Query-Only Interaction (MINJA), Shen Dong et al., v1 5 Mar 2025, v5 12 Feb 2026, https://arxiv.org/abs/2503.03704 ; full text https://arxiv.org/html/2503.03704v5 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the original said no success rates could be verified; the paper's introduction and Table 1 give them (added above). Mechanism and dates confirmed.

**C58.** AgentPoison showed that a handful of poisoned entries in an agent's memory or RAG store, tied to an optimized trigger phrase, can hijack its behaviour while leaving normal behaviour almost unchanged.
  - Details:
    - Average attack success above 80%; benign performance affected by less than 1%; poison rate below 0.1%.
    - Tested on a RAG-based autonomous-driving agent, a knowledge-intensive QA agent and EHRAgent (healthcare).
    - No model training or fine-tuning needed.
  - Source: AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases, Zhaorun Chen, Zhen Xiang, Chaowei Xiao, Dawn Song, Bo Li, 17 Jul 2024, https://arxiv.org/abs/2407.12784 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

**C59.** Memory can leak context into places the user didn't intend. After ChatGPT started referencing all past chats, it added the user's location, remembered from earlier chats, to an unrelated image, which led him to call for memory scoped to a single project.
  - Details:
    - Asked for a picture of his dog in a pelican costume, ChatGPT added a "Half Moon Bay" sign.
    - The user extracted ChatGPT's stored "dossier" summary of his chat history by asking for it as JSON.
    - He later noted that OpenAI released "Project-only memory" on 22 Aug 2025.
  - Source: Weblog post on ChatGPT's new chat-history memory ("dossier"), Simon Willison, 21 May 2025, https://simonwillison.net/2025/May/21/chatgpt-new-memory/ [type: other (blog)]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: "home town" changed to his location (the post's example is a Half Moon Bay sign), and the project-only memory date made exact (22 Aug 2025, per his update note).

**C60.** Forgetting can be modelled explicitly. MemoryBank weakens or reinforces each memory according to time elapsed and its significance, following the Ebbinghaus forgetting curve.
  - Details:
    - Demonstrated in SiliconFriend, a long-term companion chatbot.
    - May 2023; the arXiv page lists no venue.
  - Source: MemoryBank: Enhancing Large Language Models with Long-Term Memory, Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, Yanlin Wang, v1 17 May 2023, https://arxiv.org/abs/2305.10250 [type: paper]
  - Confidence: high. Volatile: no. Relevance: niche.
  - Verified: confirmed (v3 21 May 2023; an attempt to confirm an AAAI 2024 listing was blocked by the publisher's bot check, so no venue is claimed).

## Repositories and products

All repository star counts and versions were seen on 16 November 2026, and each row was rechecked on that date (GitHub repository page, plus PyPI or the GitHub releases page for versions).

**Repositories**

| Name | URL | What it is | Latest version and date | License | Stars (approx.) | Notes | Verified |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vLLM | https://github.com/vllm-project/vllm | High-throughput inference engine with automatic prefix caching (hashed KV blocks) | 0.34.0, 16 Nov 2026 (PyPI) | Apache-2.0 | ~97.1k | Prefix caching on by default since V1 (Jan 2025); `cache_salt` isolates tenants. v0.33.0 (2 Nov) kept prefix-cache hits working with EAGLE/MTP speculative decoding (lookahead block hashes, on by default); v0.34.0 adds opt-in cache-aware admission ordering. | confirmed (https://pypi.org/project/vllm/ ; https://github.com/vllm-project/vllm/releases) |
| SGLang | https://github.com/sgl-project/sglang | Inference engine with RadixAttention prefix reuse and HiCache tiered KV storage | 0.5.23 (PyPI 30 Oct 2026; GitHub release 2 Nov 2026) | Apache-2.0 | ~39.0k | README now pitches agentic workloads and RL rollouts. 0.5.23 lets MLA models with decode context parallelism keep their prefix cache in HiCache file-based L3 storage. | confirmed (https://pypi.org/project/sglang/ ; https://github.com/sgl-project/sglang/releases) |
| LMCache | https://github.com/LMCache/LMCache | KV-cache layer that offloads KV from GPU memory to CPU RAM, local disk, Redis/Valkey, Mooncake, InfiniStore, S3-compatible storage, NIXL and GDS | none shown on GitHub | Apache-2.0 | ~12.4k | Reuses cached KV outside prefix positions via CacheBlend; runs as a standalone daemon that survives engine crashes; integrates with vLLM. | corrected: backend list replaced with the README's (GPU is the source tier, not a listed backend) |
| llm-d | https://github.com/llm-d/llm-d | Kubernetes distributed-inference stack with prefix-cache-aware and load-aware routing | v1.0 (October 2026, per README news) | Apache-2.0 | ~5.3k | CNCF Sandbox project (joined March 2026). README claims 3x output throughput and 2x faster TTFT versus round-robin routing on Llama 3.1 70B with 4x MI300X (reported in a linked partner blog). | confirmed |
| Letta | https://github.com/letta-ai/letta | Stateful-agent platform, formerly MemGPT | no release shown; the V1 API server was retired to an `archive` branch | Apache-2.0 | ~25.5k | Active development moved to Letta Code. | confirmed |
| Letta Code | https://github.com/letta-ai/letta-code | Agent harness with self-editing memory blocks, git-tracked MemFS, skills and "dreaming" | v0.34.63, 15 Nov 2026 (GitHub releases; year inferred) | Apache-2.0 | ~3.9k | npm package `@letta-ai/letta-code`; `/memory-repository set` syncs memory to a GitHub repo. | confirmed (https://github.com/letta-ai/letta-code/releases) |
| Mem0 | https://github.com/mem0ai/mem0 | Memory layer: extract facts, reconcile (ADD/UPDATE/DELETE/NOOP), retrieve; optional graph memory | mem0ai 2.2.1, 25 Sep 2026 (PyPI); Node SDK ts-v3.3.1 the same day | Apache-2.0 | ~69.1k | The April 2026 algorithm scores apply to the managed platform only (C47). | confirmed (https://pypi.org/project/mem0ai/ ; https://github.com/mem0ai/mem0/releases) |
| Graphiti | https://github.com/getzep/graphiti | Temporal knowledge-graph ("context graph") engine behind Zep | graphiti-core 0.31.2, 20 Oct 2026 (PyPI) | Apache-2.0 | ~32.9k | Backends: Neo4j 5.26, FalkorDB 1.1.2, Amazon Neptune. Reference MCP server has no authentication. README contrasts incremental updates and sub-second queries with GraphRAG's batch builds. | confirmed (https://pypi.org/project/graphiti-core/) |
| LangMem | https://github.com/langchain-ai/langmem | LangChain memory library (extraction, memory tools, prompt optimization) on LangGraph stores | 0.0.30, 27 Oct 2025 (PyPI) | MIT | ~1.8k | No GitHub releases; no PyPI release since Oct 2025 (commit activity not checked). | corrected: "little activity since Oct 2025" narrowed to what was checked |

**Products and hosted APIs**

| Name | URL | What it is | Latest version and date | License | Stars | Notes | Verified |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude API context management | https://platform.claude.com/docs/en/build-with-claude/context-windows | Memory tool, context editing, compaction, prompt caching, cache diagnostics, tool search | Memory tool `memory_20250818` stable; context editing beta (`context-management-2025-06-27`); compaction beta (`compact-2026-01-12`, `compact-2026-09-04`); tool search stable; all as of Nov 2026 | proprietary | n/a | Cache reads 0.05x on Opus 5.5 and Sonnet 5.5; 0.025x on Fable 5.1/5.2 and Mythos 5.1/5.2. | confirmed (tool search status added, see A3) |
| Claude Managed Agents memory stores and Dreams | https://platform.claude.com/docs/en/managed-agents/memory | Hosted, versioned, file-mounted agent memory, plus offline consolidation ("dreams") | Memory stores beta `agent-memory-2026-07-22`; Dreams research preview `dreaming-2026-04-21` | proprietary | n/a | Not ZDR-eligible (except self-hosted); 30-day version retention; redaction supported. | confirmed |
| OpenAI Responses API compaction and caching | https://developers.openai.com/api/docs/guides/compaction | Server-side or standalone compaction (encrypted item); implicit and explicit prompt caching | GPT-5.6+ caching scheme (30m/12h TTLs, paid writes) as of Nov 2026 | proprietary | n/a | `compact_threshold`; `/responses/compact`; `prompt_cache_options`. | confirmed |
| Gemini API context caching | https://aistudio.google.com/docs/caching | Implicit caching on by default; explicit cache objects with TTL and storage fees | Explicit caching in `v1beta` (Gemini 3 and 2.5 only) | proprietary | n/a | Gemini 4 supports implicit caching only. | confirmed |
| ChatGPT memory | https://help.openai.com/en/articles/8590148-memory-faq | Saved memories plus reference to chat history; project-only memory | Reference to all chats since 10 Apr 2025; temporary chats may use (never create) memory since 27 Aug 2026 | proprietary | n/a | Logs of deleted memories may be kept up to 30 days. | corrected: added the Aug 2026 temporary-chat change |
| Claude app memory | https://claude.com/blog/memory | Project-scoped, editable memory; incognito chats | Pro/Max since 23 Oct 2025; by Nov 2026 on by default for Free, Pro, Max and Ultra, saved as topics during chats | proprietary | n/a | Import and export of memories supported; sensitive topics not saved by default. | corrected: current behaviour from the Claude Help Center (see C53) |

## Case studies

**1. Manus (general-purpose autonomous agent)**
- **What it does:** runs multi-step tasks in a sandboxed computer with a browser, shell and file system.
- **Architecture:** context is designed around the KV cache:
  - a stable system prompt with no timestamp;
  - append-only history with deterministic serialization and explicit cache breakpoints;
  - a fixed tool list, restricted per state by logit masking through response prefill (modes auto, required, specified; groups such as `browser_` and `shell_`);
  - the file system as external memory, with restorable compression (keep the URL or path, drop the body);
  - a `todo.md` file the agent rewrites to keep goals in recent tokens ("recitation");
  - errors kept in context, and deliberate variation in formatting to avoid copying patterns.
- **Evaluation:** not published. The team optimizes KV-cache hit rate as its main cost and latency metric.
- **Numbers (company-reported):** input-to-output ratio about 100:1; typical task about 50 tool calls; cached versus uncached Claude Sonnet input $0.30 vs $3.00 per MTok at the time.
- **Lessons and failures:** loading tools dynamically broke the cache and confused the model. Repetitive context made the agent drift while reviewing 20 résumés. The framework was rebuilt four times.
- **Date:** 18 Jul 2025. https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus
- **Verified:** confirmed.

**2. Anthropic Research (multi-agent research in Claude)**
- **What it does:** open-ended research across web and workspace sources.
- **Architecture:**
  - orchestrator and workers: a Claude Opus 4 lead and parallel Claude Sonnet 4 sub-agents, each with its own clean context and parallel tool calls;
  - the lead saves its plan to memory before context passes 200K tokens;
  - sub-agents write results to external storage and return lightweight references;
  - when context limits approach, fresh sub-agents start with careful handoffs.
- **Evaluation:** an internal research eval, plus analysis on BrowseComp.
- **Numbers (company-reported):** +90.2% over single-agent Opus 4; token usage explains 80% of BrowseComp variance (95% with tool calls and model choice); about 15x the tokens of a chat; up to 90% less research time from parallel tool calls.
- **Lessons:** the approach pays off only for valuable, parallelizable tasks, because the token cost is large. Passing results through the lead agent degrades them ("game of telephone").
- **Date:** 13 Jun 2025. https://www.anthropic.com/engineering/multi-agent-research-system
- **Verified:** confirmed.

**3. Claude Code (coding agent)**
- **What it does:** works in a developer's repository from the terminal or IDE.
- **Architecture:**
  - CLAUDE.md hierarchy (managed, project, user, local) loaded at start, with `@` imports and rules scoped to file paths;
  - an auto-memory index (`MEMORY.md`, first 200 lines or 25KB loaded);
  - skill descriptions up front and skill bodies on demand;
  - just-in-time file access with grep and glob, and tool responses capped at 25,000 tokens;
  - sub-agents for large reads, returning a summary only;
  - auto-compaction with rules for what gets re-injected afterwards (project CLAUDE.md, memory, plan, up to five recent files, skill bodies up to 5K tokens each and 25K in total); `/compact` with a focus, `/autocompact`, `/context`.
- **Evaluation:** none described in these docs.
- **Lessons:** instructions given only in conversation are lost at compaction, so durable rules belong in CLAUDE.md.
- **Date:** docs read 16 Nov 2026. https://code.claude.com/docs/en/memory ; https://code.claude.com/docs/en/context-window
- **Verified:** confirmed; the 25,000-token cap is still the default for MCP tool responses and file reads, and 1M-window models auto-compact at about 967K tokens by default (A4, A5).

**4. ChatGPT memory (consumer assistant)**
- **What it does:** personalizes answers across conversations.
- **Architecture:** saved memories (explicit) plus reference to chat history (a continually updated summary of past chats), with options for project-only memory, temporary chats and unpersonalized chats.
- **Evaluation:** none published in the sources read.
- **Failures:**
  - 2024 "SpAIware": a prompt injection planted instructions in memory that leaked all later chats.
  - 2025: chat-history memory put a remembered location into an unrelated image.
- **Data handling:** deleting a chat does not delete its derived memories; logs of deleted memories may be kept up to 30 days. Temporary chats never create memories, though since Aug 2026 they can be set to use existing ones.
- **Dates:** Feb 2024 to Aug 2026. https://openai.com/index/memory-and-new-controls-for-chatgpt/ ; https://help.openai.com/en/articles/8590148-memory-faq ; https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- **Verified:** corrected: added the 2026 temporary-chat and project-memory changes (A8); the rest confirmed. The description of chat-history reference as "a continually updated summary" is not documented by OpenAI (see Open issues).

**5. Cognition (Devin coding agent)**
- **What it does:** autonomous software engineering.
- **Architecture:** a single-threaded, linear agent with continuous context. For long tasks, a separate fine-tuned smaller model compresses the history into key details, events and decisions.
- **Evaluation:** not published in the post.
- **Lessons:** sub-agents without the shared trace make conflicting implicit decisions (the Flappy Bird example).
- **Date:** 12 Jun 2025. https://cognition.com/blog/dont-build-multi-agents
- **Verified:** confirmed.

**6. Anthropic long-running coding harness (internal experiment)**
- **What it does:** builds a full web app (a claude.ai clone) across many context windows.
- **Architecture:** an initializer agent writes `init.sh`, `claude-progress.txt`, a JSON feature list (over 200 features, all initially failing) and the first git commit. Each later session does one feature, tests it end to end in a browser through the Puppeteer MCP server, commits, and updates progress notes.
- **Evaluation:** qualitative.
- **Failures and fixes:** declaring the project done too early was fixed by the feature list; features marked done without testing were fixed by browser testing; the agent can't see browser-native alert dialogs.
- **Model:** Opus 4.5.
- **Date:** 26 Nov 2025. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- **Verified:** confirmed.

**7. llm-d (serving infrastructure)**
- **What it does:** distributed vLLM serving on Kubernetes.
- **Architecture:** vLLM pods stream KV-block events to a global index; the router scores pods on prefix-cache affinity and load.
- **Evaluation:** benchmark with 150 tenants sharing 6,000-token prefixes, load ramping from 3 to 60 QPS, on 16 H100s.
- **Numbers (project-reported):** p90 TTFT 0.542 s versus 31.083 s (approximate scheduling) versus 92.551 s (random routing); 8,730 output tokens/s.
- **Lesson:** a cache-blind load balancer wastes prefix caching.
- **Date:** 24 Sep 2025 (v1.0 in Oct 2026). https://llm-d.ai/blog/kvcache-wins-you-can-see
- **Verified:** confirmed.

**8. Zep (memory service built on Graphiti)**
- **What it does:** hosted long-term memory for agents.
- **Architecture:** a temporal knowledge graph (episodes, entities and facts, communities) with two timelines per edge; contradicted facts are invalidated rather than deleted. Retrieval combines cosine similarity, BM25 and graph search, followed by reranking.
- **Evaluation:** DMR and LongMemEval (gpt-4o, gpt-4o-mini).
- **Numbers (vendor-reported):** LongMemEval 71.2% versus 60.2% for full context, with about 1.6k versus 115k context tokens and 2.58 s versus 28.9 s latency. Zep also reports 75.14% J on LoCoMo after correcting Mem0's setup.
- **Lessons and failures:** single-session-assistant questions regressed by 17.7%; Zep and Mem0 publicly dispute each other's benchmark numbers.
- **Dates:** Jan 2025 (paper), May 2025 (rebuttal). https://arxiv.org/abs/2501.13956 ; https://www.getzep.com/blog/lies-damn-lies-statistics-is-mem0-really-sota-in-agent-memory/
- **Verified:** confirmed.

**9. Mem0 (memory layer and platform)**
- **What it does:** a drop-in memory service for agents and apps.
- **Architecture:** an LLM extracts facts and reconciles them (ADD/UPDATE/DELETE/NOOP) against the 10 most similar stored memories; an optional graph store (Mem0g on Neo4j) invalidates conflicting relations.
- **Evaluation:** LoCoMo (2025 paper); LoCoMo, LongMemEval and BEAM (2026 README).
- **Numbers (company-reported):** 2025 paper J 66.88% (Mem0) and 68.44% (Mem0g) versus 72.90% for full context; p95 latency 1.44 s versus 17.12 s. The April 2026 algorithm reports LoCoMo 92.5 and LongMemEval 94.4 at about 7K tokens, on the managed platform only.
- **Lesson:** memory layers buy latency and cost; the accuracy claims depend heavily on benchmark and setup.
- **Dates:** Apr 2025; Apr 2026. https://arxiv.org/abs/2504.19413 ; https://github.com/mem0ai/mem0
- **Verified:** confirmed.

## Interview questions

**1. "Our food-delivery support agent costs about 5x more per conversation on long chats than on short ones. Why, and what would you change?"**

*Difficulty: medium.* Outline:
- **Diagnose.** Every turn re-sends the system prompt, tools and full history, so input grows as S·T + k·T(T+1)/2 (C39). Confirm with the usage fields: `cache_read_input_tokens` / `cached_tokens`.
- **Fix caching.** Make the prefix byte-stable and put the breakpoint after the static policy and tool block. On Anthropic, choose a 1-hour TTL (2x write) if customers pause for more than 5 minutes.
- **Shrink tool results.** Paginate and filter them, clear old order-lookup JSON once it is no longer needed (context editing or observation masking), and compact long chats with a structured support summary (C22).
- **Size the win.** At $2/MTok base, ideal caching cuts a 30-turn chat from about $1.76 to about $0.21.

**2. "The model has a 1M-token window. Why not put the customer's whole order history and every policy document in every prompt?"**

*Difficulty: easy.* Outline:
- **Quality.** Context rot (C6), lost in the middle (C5) and effective-length benchmarks (C7, C8) show accuracy falls well before 1M. Irrelevant or contradictory policies cause confusion and clash (C9).
- **Cost, latency and privacy.** Every token is paid and processed on every turn, and sending customer data the task doesn't need breaks data minimization.
- **Better approach.** Retrieve just in time with order-lookup tools, keep a small cached policy prefix, and put the question last (C24).

**3. "After a deploy, the cache hit rate fell from 80% to nearly zero. How do you debug it?"**

*Difficulty: medium.* Outline:
- **Confirm in the usage fields.** Then diff consecutive requests; Anthropic's cache diagnostics names the first divergence (C31).
- **Usual culprits:**
  - a timestamp or request ID in the system prompt;
  - non-deterministic JSON key order;
  - tools reordered or filtered per request;
  - a router or A/B test switching models;
  - changed `tool_choice`, thinking or effort settings;
  - history truncated or edited instead of appended;
  - a prompt below the minimum cacheable length;
  - entries expiring through idle time;
  - traffic spread across replicas or `prompt_cache_key` values, or one key carrying more than about 15 requests per minute (C32);
  - on self-hosted stacks, a router that ignores the cache (C37).

**4. "Compare compaction, tool-result clearing and sub-agents for keeping context small. When would you use each?"**

*Difficulty: medium.* Outline:
- **Compaction** summarizes everything. It is lossy, adds a model call and resets the cache, and suits long dialogues (C19, C20).
- **Clearing old tool results** is cheap and deterministic, and often as good as summarizing for tool-heavy agents (C21).
- **Sub-agents** isolate exploration and return 1,000 to 2,000-token summaries (C10, C14), but cost many more tokens and risk conflicting decisions (C15).
- **Durable state** goes in memory files or progress logs in all three cases (C18, C28).
- **Combine them:** clear tool results first, compact near the limit, and delegate only parallelizable research.

**5. "Design long-term memory for the food-delivery support agent."**

*Difficulty: hard.* Outline:
- **Map the CoALA types (C40):**
  - Working memory: the current order, verified identity, open ticket.
  - Episodic: past tickets and their outcomes.
  - Semantic: a small profile of stable preferences (for example, prefers a refund to app credit), with sensitive categories excluded.
  - Procedural: refund and escalation rules as versioned skills or read-only stores, never learned from chats.
- **Write policy:** extract in the background after the session ends, into a fixed schema. Reconcile with ADD/UPDATE/DELETE/NOOP (C44). Record where each fact came from and when.
- **Never store:** payment data, or free text from restaurants and couriers treated as instructions.
- **Read policy:** load the small profile at session start; fetch past episodes by order ID or time range; respect when facts were valid, for example address changes (C48).
- **Forgetting and governance:** TTLs and decay (C41, C60); a namespace per user; check data-handling eligibility (ZDR, HIPAA) of each memory feature you use (A10).
- **Evaluate:** knowledge-update, temporal and abstention questions (C50), plus planted contradictions.

**6. "How can an agent's memory be attacked, and how would you defend it?"**

*Difficulty: hard.* Outline:
- **Attacks** (OWASP's ASI06, A1):
  - indirect prompt injection that writes to memory (C56);
  - injection through ordinary queries alone (C57);
  - poisoned retrieval or memory entries keyed to a trigger (C58).
  - All of them persist across sessions.
- **Defences:**
  - treat memories as data, never as instructions;
  - gate writes with a schema, allow-listed fields and a classifier or human review for anything that affects policy;
  - give memories provenance and trust levels;
  - keep policy in read-only stores (C54) and separate stores per user;
  - version memories with audit and rollback;
  - have people review consolidation output, such as dreams (C55), before use;
  - apply least privilege, so no memory can authorize a refund.

**7. "How does prefix caching work inside vLLM or SGLang, and how do you keep it effective across many replicas?"**

*Difficulty: hard.* Outline:
- **Inside one engine:** vLLM caches full KV blocks keyed by chained hashes with LRU eviction, and only prefill benefits (C35). SGLang keeps a radix tree with LRU leaf eviction (C36).
- **Across replicas:** cache locality needs routing that knows about the cache: session affinity, prefix hashing, or llm-d's global KV-event index balanced against load (C37).
- **Capacity:** offload KV to CPU or SSD with LMCache or HiCache.
- **Isolation:** use `cache_salt` to stop timing attacks between tenants (C38).

**8. "A customer asks you to delete all their data. What has to happen in the agent's memory system?"**

*Difficulty: medium.* Outline:
- **Inventory everything that holds their data:**
  - transcripts;
  - extracted memories: profile, episodes, embeddings, and graph nodes and edges (Graphiti invalidates facts rather than deleting them, so a hard delete is needed);
  - memory versions (Anthropic keeps them 30 days and offers redaction, C54);
  - provider logs (OpenAI may keep logs of deleted memories for 30 days, C52);
  - prompt caches (they expire on their own within minutes to 24 hours, C29, C32);
  - backups and derived summaries.
- **Remember that deleting a chat is not deleting its memories (C52).** Verify the deletion and keep an audit record of it.

**9. "Should the agent see all 40 tools at every step?"**

*Difficulty: medium.* Outline:
- **Costs:** definitions take tokens (58 tools take about 55K, C26), and more tools confuse the model (46 versus 19 tools, C9; Anthropic's docs say selection degrades past 30 to 50 tools, A3).
- **Options:**
  - tool search with `defer_loading`, which keeps the cache intact (C26, A3);
  - masking with a state machine instead of adding or removing definitions, because removal invalidates the cache and leaves dangling references (C12);
  - name prefixes for groups of tools;
  - programmatic tool calling for chains of calls.

**10. "Mem0 reports beating OpenAI memory by 26%, and Zep reports beating Mem0. How do you choose a memory layer?"**

*Difficulty: hard.* Outline:
- **Treat the numbers as vendor claims.** The benchmarks are run by the vendors themselves (C45, C46, C47). LoCoMo conversations fit in the window, and full context beat Mem0 in Mem0's own paper. Setup mistakes changed the results.
- **Build your own eval** from real traffic, with knowledge updates, temporal questions and abstention.
- **Measure** accuracy, p95 latency, tokens and cost.
- **Compare** the data model (profile, collection or temporal graph), deletion and redaction support, self-hosting versus managed service, and license.

## Common misconceptions

- **Mistake: "A 1M-token window means I can put everything in."** Correction: accuracy degrades with length, with position, and with distractors, well before the limit. Advertised windows exceed effective ones. Source: Chroma context rot (C6), NoLiMa (C7), RULER (C8), Lost in the Middle (C5).
- **Mistake: "Prompt caching shrinks the context."** Correction: caching changes only what you pay and how fast prefill runs. Cached tokens still count toward the window and still cause context rot. Source: Anthropic Context windows docs (C39).
- **Mistake: "Caching is free and automatic everywhere."** Correction: it isn't.
  - Anthropic charges 1.25x or 2x for writes (C30).
  - OpenAI charges 1.25x or 2.5x for writes on GPT-5.6 and later (C32).
  - Gemini's explicit caching charges hourly storage, and its implicit caching guarantees no saving (C33, C34).
  - Prompts below a minimum length (512 to 4,096 tokens) are never cached, and entries expire after their TTL.
- **Mistake: "Removing tools that aren't relevant mid-task is good hygiene."** Correction: it invalidates the cache and confuses the model about earlier calls. Mask the tools, or defer them behind tool search. Source: Manus (C12); Anthropic advanced tool use (C26).
- **Mistake: "Summarizing history is always better than dropping old tool output."** Correction: for coding agents, masking old observations matched summarization's solve rate at about half the cost. Summaries can also drift and compound errors. Source: The Complexity Trap (C21); OpenAI Cookbook (C22).
- **Mistake: "A memory layer is more accurate than keeping the full conversation."** Correction: on LoCoMo, full context scored 72.90% against Mem0's 66.88% in Mem0's own paper. Memory layers mainly win on latency and tokens, and vendor benchmarks are disputed. Source: Mem0 paper (C45); Zep rebuttal (C46).
- **Mistake: "Deleting a chat deletes what the assistant remembers."** Correction: saved memories are separate from chats, and logs of deleted memories may be kept up to 30 days. Anthropic's memory stores keep versions for 30 days unless redacted. Source: OpenAI Memory FAQ (C52); Anthropic memory stores (C54).
- **Mistake: "More agents means more context, so multi-agent is always better for long tasks."** Correction: sub-agents cost about 15x the tokens of a chat and can make conflicting decisions. They help on parallel, separable research, not on tightly coupled edits. Source: Anthropic multi-agent research system (C14); Cognition (C15).
- **Mistake: "Memory is just RAG over past chats."** Correction: memory also needs a write policy (extraction and reconciliation), consolidation, temporal validity and forgetting. RAG is one tool memory uses. Source: Letta (C43); Mem0 (C44); Zep (C48).
- **Mistake: "Lost in the middle was a 2023 problem that newer models solved."** Correction: 2025 studies still find degradation by length and position in frontier models, and Anthropic still recommends putting long documents first and the query last. Source: NoLiMa (C7); Chroma (C6); Anthropic prompting best practices (C24).

## What changed recently

- **"Context engineering" became the standard term in mid-2025.** Key sources: LangChain (2 Jul 2025), Chroma's "context rot" report (14 Jul 2025), Manus (18 Jul 2025) and Anthropic (29 Sep 2025). Material that talks only about "prompt engineering" or a "context-stuffing" approach to RAG is dated.
- **Windows of 1M tokens became the norm.** Claude 4.6 and later include 1M at standard pricing with no beta header. OpenAI's GPT-6 family lists 1.05M, with a surcharge above 272K input tokens. Gemini 4 lists 1M. Material citing 128K to 200K limits for frontier APIs is out of date. The Claude 4.7 tokenizer produces about 30% more tokens per text, so older token budgets don't transfer.
- **Context management moved into provider APIs:**
  - Anthropic: context editing (beta, Sep 2025); the memory tool (beta in Sep 2025, stable by Nov 2026); threshold compaction (`compact-2026-01-12`); on-demand compaction (`compact-2026-09-04`); the tool search tool (Nov 2025, stable by Nov 2026).
  - OpenAI: compaction in the Responses API (`compact_threshold`, `/responses/compact`).
  - Claude Code: auto-compaction now has configurable thresholds (`/autocompact`, default about 967K tokens on 1M-window models) and explicit rules for what gets re-injected, replacing the fixed "95%" behaviour described in mid-2025 posts.
- **Caching economics changed.**
  - Anthropic reads fell from 0.1x (since the Aug 2024 launch) to 0.05x on Opus 5.5 and Sonnet 5.5 and 0.025x on Fable 5.1/5.2. The minimum cacheable prompt fell to 512 tokens on the newest models. Automatic (single-field) caching and cache diagnostics arrived.
  - OpenAI moved from a 50% discount with free writes (1 Oct 2024) to explicit breakpoints, paid writes (1.25x or 2.5x) and 30-minute or 12-hour TTLs on GPT-5.6 and later, with discounts up to 95%.
  - Gemini 2.5 and newer cache implicitly by default; Gemini 4 supports no explicit caches.
- **Hosted memory infrastructure arrived:**
  - Anthropic Managed Agents memory stores (`agent-memory-2026-07-22`) with versions, redaction and read-only mounts; "dreams" for offline consolidation (`dreaming-2026-04-21`).
  - Letta moved to Letta Code, with a git-backed MemFS and "dreaming".
  - Mem0 shipped a new memory algorithm (April 2026) with LoCoMo 92.5 and LongMemEval 94.4 on its managed platform.
  - Consumer memory spread: ChatGPT references all past chats (Apr 2025), offers project-only memory (Aug 2025) and, from Aug 2026, lets temporary chats use but not create memory; Claude app memory launched (Sep and Oct 2025) and by Nov 2026 is on by default for Free and paid individual plans, saving topics during chats.
- **Progressive disclosure became standard:** Agent Skills became an open standard (18 Dec 2025); tool search with `defer_loading` and programmatic tool calling (24 Nov 2025); Claude Code reads AGENTS.md.
- **New research:** observation masking about as good as summarization (2025); ACE playbooks (ICLR 2026); NoLiMa (ICML 2025); prompt-cache timing audits (ICML 2025); MINJA memory injection (revised Feb 2026).
- **Security frameworks now name memory poisoning as an agent risk:** OWASP Top 10 for Agentic Applications (9 Dec 2025) lists it as ASI06 "Memory & Context Poisoning" (A1).
- **Serving:** vLLM V1 turned prefix caching on by default (Jan 2025), and the latest release is 0.34.0 (16 Nov 2026). llm-d reached v1.0 (Oct 2026). SGLang 0.5.23 added HiCache L3 file storage for some prefix caches.

## Open issues

- **Search budget.** The shared web-search budget was exhausted for both the researcher and the verifier. The verifier worked from direct fetches of cited or linked primary URLs, so these remain unverified:
  - launch dates for GPT-6.1 Sol and Terra (dropped; see below);
  - release dates of Claude Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.2, and of the Gemini 4 models (the docs give retirement dates and knowledge cutoffs, not release dates);
  - when each Anthropic compaction beta first launched (the header names `compact-2026-01-12` and `compact-2026-09-04` suggest January and September 2026, but that is an inference).
- **Resolved by the verifier:** the OWASP item (ASI06, A1); MINJA's success rates (C57); all studies cited in Drew Breunig's post (C9); the paper behind LangChain's "3-fold" figure (C11); Claude Code's default auto-compaction threshold (A4).
- **Still unverified numbers:**
  - The BEAM benchmark cited in Mem0's README: its paper was not read, and Mem0's 2026 scores are company-reported and platform-only.
  - Zep's corrected LoCoMo score (75.14%): no independent replication found.
- **Unclear vendor details:**
  - Gemini 4's output limit ("64K / 1M tokens") is ambiguous. No storage price is listed for Gemini 4 caches, consistent with Gemini 4 not supporting explicit caching. Gemini 3.1 Pro's window isn't stated on the models page.
  - vLLM's default KV block size isn't stated on the design page.
  - Anthropic's prompt-caching launch post (now at https://claude.com/blog/prompt-caching) shows 14 Aug 2025 as its article date, but it launched in public beta for Claude 3.5 Sonnet, Claude 3 Opus and Claude 3 Haiku and carries a 17 Dec 2024 GA note, so August 2024 is consistent; the 2025 date looks like a republication.
  - OpenAI doesn't document how ChatGPT's chat-history reference works (retrieval, summary, or both). Public descriptions come from outside reverse engineering.
  - Claude app: neither the blog nor the Help Center says whether incognito chats can read existing memory.
  - Letta's self-hosted server status after the V1 API server was retired is unclear. LangMem's maintenance status is uncertain (last release Oct 2025).
- **Missing case study.** No customer-support deployment with public, memory-specific metrics (for example, how memory affected resolution rate) was found. The book's food-delivery case will have to rely on the general patterns above.
- **Affiliations.** For several papers the arXiv page lists no affiliations (NoLiMa, RULER, The Complexity Trap, LLMs Get Lost in Multi-Turn Conversation), so they are left out instead of guessed.

## Verifier's additions

**A1.** OWASP's Top 10 for Agentic Applications, published 9 Dec 2025, names memory poisoning as its own risk: ASI06 "Memory & Context Poisoning".
  - Details:
    - The ten items: ASI01 Agent Goal Hijack; ASI02 Tool Misuse; ASI03 Identity & Privilege Abuse; ASI04 Agentic Supply Chain Vulnerabilities; ASI05 Unexpected Code Execution; ASI06 Memory & Context Poisoning; ASI07 Insecure Inter-Agent Communication; ASI08 Cascading Failures; ASI09 Human-Agent Trust Exploitation; ASI10 Rogue Agents.
    - The resource page shows only a cover and download link; the list comes from OWASP's announcement post. The PDF itself was not opened, so the item's full definition is not summarized here.
  - Source: OWASP Top 10 for Agentic Applications announcement, OWASP GenAI Security Project, 9 Dec 2025, https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/ ; resource page https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ [type: other (standards body)]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**A2.** On newer Claude models, earlier thinking blocks stay in the conversation by default and count toward the context window, so reasoning-heavy agents fill their window faster.
  - Details:
    - Kept by default on Opus 4.5 and later Opus models, Sonnet 4.6 and later Sonnet models, Haiku 5.5, and the Fable and Mythos models; on later requests they are billed as input like the rest of the history.
    - Earlier Opus and Sonnet models, and Haiku models through 4.5, strip previous thinking blocks automatically when they are passed back.
    - `clear_thinking_20251015` (C16) overrides the default in either direction. Thinking tokens are part of `max_tokens` and billed as output when generated.
  - Source: Context windows, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/context-windows [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

**A3.** Anthropic's tool search tool is stable as of Nov 2026 and has concrete limits worth knowing.
  - Details:
    - Two variants: `tool_search_tool_regex_20251119` (Claude writes Python regex patterns, at most 200 characters) and `tool_search_tool_bm25_20251119` (natural-language queries, at most 500 characters).
    - Up to 10,000 tools with `defer_loading: true` per request; each search returns up to 5 tools by default (Claude may set a `limit` from 1 to 10,000); at least one tool must stay non-deferred.
    - The docs say tool-selection accuracy degrades beyond 30 to 50 tools, and recommend keeping the 3 to 5 most-used tools non-deferred and namespacing tool names by service.
    - Deferred tools are excluded from the system-prompt prefix, which is why caching survives; a deferred tool can't carry `cache_control`. MCP servers set deferral per server through the `mcp_toolset` configuration.
  - Source: Tool search tool, Anthropic, undated (status stable; read 16 Nov 2026), https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**A4.** Claude Code's default auto-compaction point is now near the top of the window: on models with a native 1M window it compacts at about 967K tokens.
  - Details:
    - Native-1M models: Fable models, Sonnet 5 and later, Haiku 5.5, Opus 4.7 and later. Opus 4.6 and Sonnet 4.6 without extended context compact at the 200K boundary; cloud sessions compact as they approach the limit.
    - Overrides: `/autocompact` (100K to 1M, saved per model), the `autoCompactWindow` setting, the `--autocompact` flag, and the `CLAUDE_CODE_AUTO_COMPACT_WINDOW` environment variable, which takes precedence. `DISABLE_AUTO_COMPACT` turns off automatic and idle compaction; `DISABLE_COMPACT` also disables `/compact`.
  - Source: Model configuration; Environment variables, Anthropic (Claude Code docs), undated (read 16 Nov 2026), https://code.claude.com/docs/en/model-config ; https://code.claude.com/docs/en/env-vars [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**A5.** Claude Code enforces explicit tool-output budgets, a concrete example of the "truncate by default" rule in C27.
  - Details:
    - MCP tool responses: at most 25,000 tokens by default (`MAX_MCP_OUTPUT_TOKENS`), with a warning above 10,000; a text result over 50,000 characters from a tool without a size annotation is saved to a file instead.
    - File reads: 25,000 tokens by default (`CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS`).
    - Bash output: 30,000 characters read back by default, at most 150,000 (`BASH_MAX_OUTPUT_LENGTH`).
  - Source: Environment variables, Anthropic (Claude Code docs), undated (read 16 Nov 2026), https://code.claude.com/docs/en/env-vars [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**A6.** Anthropic's on-demand compaction returns a readable, signed summary that replaces the summarized messages; OpenAI's compaction item (C20) is encrypted and opaque.
  - Details:
    - A request with the top-level `compaction` parameter (beta `compact-2026-09-04`) returns a single `compaction` block and no reply. The block holds the summary as readable text plus a signature, goes first in `messages` in place of the messages it summarizes, and must be sent back exactly as received.
    - Supported on Opus 4.6 to 5.5, Sonnet 4.6 to 5.5, Haiku 5.5 and the Fable and Mythos models.
    - Threshold compaction (C19) is ZDR-eligible: results are round-tripped statelessly through the API response.
  - Source: Compaction on demand; Compaction at a token threshold, Anthropic, undated (beta; read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand ; https://platform.claude.com/docs/en/build-with-claude/compaction-threshold [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**A7.** OpenAI's prompt caching started as a free-write 50% discount and still defaults retention by data-retention policy.
  - Details:
    - Launch, 1 Oct 2024: 50% off cached input, for prompts longer than 1,024 tokens, cached in 128-token increments, typically cleared after 5 to 10 minutes of inactivity and always within an hour; no write charge.
    - Today: caching is on by default for supported models; models before GPT-5.6 still charge nothing for writes; where a model supports both retentions, organizations without ZDR default to `24h` and ZDR organizations to `in_memory`.
    - KV tensors may be held as encrypted application state in GPU-local storage for at most 24 hours.
  - Source: Prompt Caching in the API, OpenAI, 1 Oct 2024, https://openai.com/index/api-prompt-caching/ [type: company-blog]; Prompt caching, OpenAI, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/guides/prompt-caching [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

**A8.** ChatGPT's memory controls kept changing in 2026.
  - Details:
    - 12 Jun 2026: users can delete memories from the memory summary page and turn memory off without deleting past chats.
    - 14 Aug 2026: existing unshared projects can switch between default and project-only memory.
    - 27 Aug 2026: temporary chats can optionally use memory, custom instructions and plugins, but never create new memories.
  - Source: ChatGPT release notes, OpenAI Help Center, undated (read 16 Nov 2026), https://help.openai.com/en/articles/6825453-chatgpt-release-notes [type: docs]
  - Confidence: medium (read through a page summary; only the first part of a very long page was scanned, so other 2026 memory entries may exist). Volatile: yes. Relevance: useful.
  - Verified: confirmed (the temporary-chat behaviour is also stated in the Memory FAQ).

**A9.** MemGPT's hierarchy has named tiers that interviewers often ask about.
  - Details:
    - Main context (the prompt): read-only system instructions; a working context, a fixed-size block of text the model can change only through function calls; and a FIFO queue holding the rolling message history, including function inputs and outputs.
    - External context: recall storage (a database of the full message history) and archival storage (a read/write store for text of any length). Data must be moved into main context before the model can use it.
    - The LLM generates the function calls that move data between tiers (Section 2.3).
  - Source: MemGPT: Towards LLMs as Operating Systems, Charles Packer et al., v2 12 Feb 2024, https://ar5iv.labs.arxiv.org/html/2310.08560 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**A10.** On the Claude platform, data-handling eligibility differs by memory feature, which matters for regulated deployments such as a support agent handling customer PII.
  - Details:
    - Memory tool: ZDR-eligible (except covered models) and HIPAA-eligible, because the application stores the memory itself.
    - Context editing: ZDR-eligible; not HIPAA-eligible.
    - Cache diagnostics: ZDR-eligible (qualified); not HIPAA-eligible.
    - Managed Agents memory stores and dreams: not ZDR-eligible (except self-hosted Managed Agents) and not HIPAA-eligible; session transcripts persist until deleted.
  - Source: Memory tool; Context editing; Cache diagnostics; Using agent memory; Dreams, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool ; https://platform.claude.com/docs/en/build-with-claude/context-editing ; https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics ; https://platform.claude.com/docs/en/managed-agents/memory ; https://platform.claude.com/docs/en/managed-agents/dreams [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

## Dropped or unverified claims

- **C2 (detail only): launch dates for GPT-6.1 Sol (29 Sep 2026) and GPT-6.1 Terra (26 Oct 2026).** Reason: the researcher had only secondary sources. OpenAI's models page and both model pages give knowledge cutoffs (Sol 30 Apr 2026, Terra 1 Jun 2026) but no release dates, and the verifier's web-search budget was exhausted, so no OpenAI announcement could be found. The rest of C2 is kept.
- No whole claim was dropped: every numbered claim matched its primary source, as written or after the corrections noted in its Verified line.
