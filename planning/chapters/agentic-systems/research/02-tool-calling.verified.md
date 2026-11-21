# Tool use and function calling: the mechanics
Researched 16 November 2026. Verified 16 November 2026.

Verification note: every numbered claim, every repository row and every case study was checked against the primary page named in its source line (or a better primary page, named in its Verified line). The shared web-search budget for this run was used up early in the verification pass, so all checks were done by reading the primary pages directly; nothing below relies on search-result snippets. Counts: 60 claims (46 confirmed, 14 corrected), 11 repository rows (all confirmed, several with added metadata), 6 case studies (5 confirmed, 1 corrected), 2 sub-claims dropped, 10 verifier additions.

## What a candidate must know

Tool calling (function calling) is a protocol between an application and a model; the model never runs anything itself. You describe each tool with a name, a description and a JSON Schema for its arguments, and the provider renders these into the prompt in a format the model was trained on. When the model needs a tool, it emits a structured call (name, arguments, call id) and stops. Your code validates and runs it, then returns the result tagged with the same id, and the loop repeats until the model answers in text. The exception is "server tools" (hosted web search, code execution, tool search), which the provider runs itself.

Interviewers expect the vocabulary of the main APIs:
- **OpenAI Responses API**: `function_call` output items with `call_id` and `arguments` as a JSON string, answered by `function_call_output` items. Reasoning items must be passed back. The newest GPT-6 family models require this API for tool calling.
- **OpenAI Chat Completions**: an assistant `tool_calls` array, `role: "tool"` messages with `tool_call_id`, and `finish_reason: "tool_calls"`.
- **Anthropic Messages API**: `tool_use` and `tool_result` content blocks, `stop_reason: "tool_use"` or `"pause_turn"`, `is_error`, and `tool_choice` set to `auto`, `any`, `tool` or `none`, with `disable_parallel_tool_use` inside it.
- **Google Gemini**: `functionCall` and `functionResponse` parts, the calling modes AUTO, ANY, NONE and VALIDATED, and thought signatures, which Gemini 3 requires you to return.

**Cost.** Tool definitions are input tokens on every request. On top of that comes a hidden tool system prompt: Anthropic publishes 286 to 675 tokens depending on the model when `tool_choice` is `auto` or `none` (up to 804 tokens when forcing a tool on Opus 4.7). Definitions sit at the very front of the cached prompt prefix, so changing them invalidates the whole prompt cache. Choosing the right tool gets harder as the catalog grows. Anthropic says accuracy degrades beyond 30 to 50 tools, OpenAI suggests (as a soft target) fewer than 20 functions available at the start of a turn, and Google advises keeping the active set to 10 to 20 tools at most. This is why tool search with deferred loading now exists on both Anthropic and OpenAI.

**Reliability.** Unconstrained models produce wrong types, missing fields, invalid JSON and invented values. Strict mode compiles the schema into a grammar and, at every decoding step, masks the tokens that would break it (constrained decoding). That guarantees schema-valid arguments. It does not guarantee the right tool or the right values. Know three things about it:
- the JSON Schema subsets each vendor supports, for example OpenAI requires `additionalProperties: false` and every field listed in `required`;
- the latency of compiling a new grammar on first use;
- the open-source engines: XGrammar, llguidance and Outlines.

**Open-weight models.** Here tool calling is a chat-template convention. Llama 3.1 uses `<|python_tag|>` and `<|eom_id|>`, Hermes-style models wrap calls in `<tool_call>` tags, and gpt-oss uses the harmony "commentary" channel ending in `<|call|>`. The serving engine needs a matching parser (vLLM `--tool-call-parser`, SGLang `--tool-call-parser`). Mismatches cause real failures. Moonshot measured schema accuracy for the same model ranging from 100% to about 72% across inference providers.

**Newer patterns.**
- Programmatic tool calling: the model writes code that calls tools in a sandbox, so intermediate results never enter its context.
- Tool-use examples (`input_examples`).
- Hosted tools for web search, code execution and computer use.
- MCP (Model Context Protocol), the cross-vendor way to package tools. Its 2026-07-28 revision removed protocol-level sessions.
- Asynchronous tool calls (OpenAI GPT-6, 2026): a tool marked `async: true` can return its result later while the model keeps working (see V3).

**Design and failure handling.** Prefer fewer, higher-level, namespaced tools with concise, paginated outputs, actionable error messages and descriptions written for a new hire. Return failures as tool results (`is_error` / `isError`) so the model can self-correct, cap retries, and handle zero, one or many calls and `max_tokens` cutoffs. Measure with BFCL (Berkeley Function Calling Leaderboard), τ-bench-style simulations with a pass^k reliability metric (see V4), and your own traces.

## Claims

C1. In every major API the model only requests a tool call; the application runs client tools and returns results, while provider-hosted "server tools" run inside the provider's API call.
  - Details: Anthropic splits tools into client tools (user-defined tools, plus Anthropic-schema tools such as `bash` and `text_editor`) and server tools (`web_search`, `web_fetch`, `code_execution`, `tool_search`). For client tools the response ends with `stop_reason: "tool_use"` and carries `tool_use` blocks; you answer with `tool_result` blocks. Server tools run on Anthropic infrastructure and normally return results in the same response; the exception is when Claude calls a server tool in the same parallel group as one of your client tools, in which case the server tool runs on the next request, after you return the client results (see C22). The Hugging Face transformers docs say the same for open models: the model cannot call the tool itself, so the developer runs it and appends both the call and the result to the chat.
  - Source: Tool use with Claude, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview [type: docs]; Tool use (chat templating), Hugging Face, undated, https://huggingface.co/docs/transformers/main/en/chat_extras [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: added the exception for a server tool called in the same parallel group as a client tool (overview page and https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons); the rest confirmed on both cited pages.

C2. An Anthropic custom tool is a `name`, a `description` and an `input_schema` (JSON Schema), plus optional properties that control loading, callers, validation and streaming.
  - Details: `name` must match `^[a-zA-Z0-9_-]{1,128}$`. The optional per-tool properties are `cache_control`, `strict`, `defer_loading`, `allowed_callers`, `input_examples` and `eager_input_streaming`. Two combinations are disallowed: a tool with `defer_loading: true` cannot also carry `cache_control`, and a `strict: true` user tool cannot list a code-execution caller in `allowed_callers`. Anthropic-schema tools are declared by a date-versioned `type` instead of a schema. The computer use and browser use tools are "toolsets": one entry with no `name` declares a fixed set of member tools.
  - Source: Define tools, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools [type: docs]; Tool reference, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C3. OpenAI uses the same three ingredients in two different envelopes: a flat function tool in the Responses API and a nested one in Chat Completions.
  - Details:
    - Responses API: `{"type":"function","name":...,"description":...,"parameters":{JSON Schema},"strict":bool}`.
    - Chat Completions: `{"type":"function","function":{"name","description","parameters","strict"}}`. `name` may use letters, digits, underscores and dashes, up to 64 characters. `parameters` is optional (leaving it out means a function with no arguments). `function.strict` defaults to `false`.
    - The legacy `functions` (up to 128) and `function_call` parameters are deprecated in favour of `tools` and `tool_choice`.
    - Both APIs also accept custom tools: `{"type":"custom",...}`.
  - Source: Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]; Create chat completion (API reference), OpenAI, undated, https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C4. On Anthropic, tools cost tokens twice: the definitions themselves, plus a hidden tool-use system prompt whose size Anthropic publishes for each model and `tool_choice` setting.
  - Details: When `tools` is present, the API builds a system prompt from formatting instructions, the tool definitions in JSON Schema, the user's system prompt and the tool configuration. Billed input includes the `tools` parameter, `tool_use` blocks and `tool_result` blocks. Hidden-prompt overhead, in tokens, for `tool_choice` auto/none versus any/tool:

    | Model | auto/none | any/tool |
    |---|---|---|
    | Opus 5.5, Sonnet 5.5 | 286 | not listed (forcing not supported) |
    | Haiku 5.5, Opus 5 | 286 | 406 |
    | Sonnet 5 | 354 | 474 |
    | Opus 4.8 | 290 | 410 |
    | Opus 4.7 | 675 | 804 |
    | Opus 4.6, Sonnet 4.6 | 497 | 589 |
    | Opus 4.5, Sonnet 4.5, Haiku 4.5 | 496 | 588 |
    | Opus 4, Opus 4.1, Sonnet 4 | 313 | 315 |

    With no tools and `tool_choice: none` the overhead is 0. Server tools add usage-based fees on top, for example per web search. The page marks Opus 4, Opus 4.1 and Sonnet 4 as retired on the Claude API (still available on some cloud platforms).
  - Source: Tool use with Claude (Pricing section), Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview [type: docs]; Define tools, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (every cell matches; the any/tool cells for Opus 5.5 and Sonnet 5.5 are blank on the page, consistent with forced tool use being unsupported there; retirement note added).

C5. OpenAI says function definitions are injected into the system message in a syntax the model was trained on, count against the context window and are billed as input tokens; it recommends fewer than 20 functions available at the start of a turn.
  - Details: The suggested ways to cut the cost are loading fewer functions up front, shortening descriptions, using tool search, or fine-tuning. OpenAI calls the under-20 figure a soft suggestion. OpenAI does not publish a per-model token overhead for tools; I did not find one.
  - Source: Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (the guide labels the 20-function figure a soft suggestion; no per-model overhead figure on the page).

C6. For its open-weight gpt-oss models, OpenAI documents the exact rendering: the harmony format writes function tools into the developer message as a TypeScript-like namespace, and the model calls them on a dedicated channel that ends with a special stop token.
  - Details:
    - Tool definitions: functions go under `# Tools` / `## functions` inside `namespace functions { ... }`. A function with arguments is written as `type name = (_: {...}) => any;`, with a comment above each field; a function with no arguments is written as `type name = () => any;`.
    - A call: `<|start|>assistant<|channel|>commentary to=functions.get_current_weather <|constrain|>json<|message|>{...}<|call|>`.
    - A result: a message whose author is the tool, for example `<|start|>functions.get_current_weather to=assistant<|channel|>commentary<|message|>{...}<|end|>`.
    - Token ids: `<|call|>` 200012, `<|return|>` 200002, `<|start|>` 200006, `<|end|>` 200007, `<|message|>` 200008, `<|channel|>` 200005, `<|constrain|>` 200003.
    - Channels: `analysis` (chain of thought, not safe to show users), `commentary` (function calls, and occasionally preambles), `final`.
    - Role order: system > developer > user > assistant > tool.
    - Built-in `browser` and `python` tools are declared in the system message and called on the analysis channel.
    - Previous chain of thought is kept while tool calling and dropped after a final answer.
  - Source: OpenAI harmony response format, OpenAI, undated, https://developers.openai.com/cookbook/articles/openai-harmony [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: added the no-argument form `() => any`, the `<|start|>assistant` prefix of the call example and the exact result-message example; the researcher's unverified inference about OpenAI's hosted models moved to "Dropped or unverified claims".

C7. The Responses API loop is built from items: the model returns `function_call` items, and you append `function_call_output` items that carry the matching `call_id`.
  - Details:
    - `function_call` fields: `id` (`fc_...`), `call_id` (`call_...`), `name`, and `arguments`, a JSON-encoded string you must parse.
    - `function_call_output` fields: `call_id` and `output`, usually a string; arrays of image or file objects are also allowed.
    - A response can contain zero, one or many calls.
    - To continue, send `previous_response_id` or resend the items.
    - Streaming events arrive in this order: `response.output_item.added`, `response.function_call_arguments.delta`, `response.function_call_arguments.done`, `response.output_item.done`.
  - Source: Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (`previous_response_id` appears only in some code samples on this page; the programmatic tool calling guide, https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling.md, describes it explicitly).

C8. Chat Completions puts tool calls in an assistant message's `tool_calls` array and results in `role: "tool"` messages keyed by `tool_call_id`; a turn that calls tools ends with `finish_reason: "tool_calls"`.
  - Details: A function item looks like `{id, type:"function", function:{name, arguments}}`, with `arguments` a JSON string. A custom item looks like `{id, type:"custom", custom:{name, input}}`. A tool message has `role:"tool"`, `tool_call_id` and `content` (a string or text parts). `finish_reason` can be `stop`, `length`, `tool_calls`, `content_filter`, or the deprecated `function_call`. The reference warns that the model does not always produce valid JSON, so arguments must be validated before use.
  - Source: Create chat completion (API reference), OpenAI, undated, https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the reference also documents a named custom-tool form of `tool_choice`, `{type:"custom", custom:{name}}`).

C9. OpenAI's `tool_choice` and `parallel_tool_calls` settings control whether, which and how many tools are called.
  - Details:
    - `tool_choice` values:
      - `"auto"`: the default when tools are present (`"none"` when none are).
      - `"required"`: one or more calls.
      - `"none"`.
      - A forced function: `{"type":"function","name":...}` in the Responses API, `{"type":"function","function":{"name":...}}` in Chat Completions.
      - `allowed_tools` (mode `auto` or `required`) limits the model to a subset of tools without editing the `tools` list, which keeps the prompt cache.
    - `parallel_tool_calls` defaults to `true`. Setting it to `false` gives zero or one call.
    - From GPT-5 on, functions can be called in parallel when built-in tools are also present, but built-in tools cannot be part of a parallel batch.
    - The guide still says the snapshot `gpt-4.1-nano-2025-04-14` can produce duplicate calls and suggests disabling parallel calls for it; that snapshot was shut down on 23 Oct 2026, so the note is now historical.
    - For fine-tuned models, strict mode is turned off when several functions are called in one turn.
  - Source: Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]; Create chat completion, OpenAI, undated, https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: currency note added (gpt-4.1-nano and its 2025-04-14 snapshot shut down 23 Oct 2026, replacement gpt-5.6-luna, per https://developers.openai.com/api/docs/deprecations); the `parallel_tool_calls` default and the `allowed_tools` modes are stated in the API reference, not the guide.

C10. With OpenAI reasoning models, the reasoning items returned alongside tool calls must be sent back together with the tool outputs.
  - Details: The function calling guide names GPT-5 and o4-mini as examples. With `store: false` you replay every output item in order, reasoning items included; with stored responses you use `previous_response_id` and send only the new outputs. That replay rule is spelled out in the programmatic tool calling guide; the function calling guide refers readers to a separate reasoning guide. Currency: `o4-mini` was shut down on 23 Oct 2026 and the `gpt-5` snapshot is scheduled to shut down on 11 Dec 2026, but the rule applies to current reasoning models.
  - Source: Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]; Programmatic Tool Calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the `store: false` replay rule comes from the programmatic tool calling guide, not the function calling guide; currency dates added from https://developers.openai.com/api/docs/deprecations.

C11. OpenAI strict mode has fixed schema requirements, and its defaults differ between the two APIs.
  - Details: `strict: true` requires `additionalProperties: false` on every object and every property listed in `required`. An optional field is written as a union with null, for example `"type": ["string","null"]`. A schema that breaks these rules is rejected. When `strict` is omitted, the Responses API tries to normalize the schema into strict mode and otherwise falls back to non-strict (the tool then shows `strict: false`). Chat Completions stays non-strict by default. OpenAI's guide recommends always enabling strict mode.
  - Source: Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C12. OpenAI's Structured Outputs (strict function calling and `json_schema` response formats) supports only a subset of JSON Schema, within published size limits.
  - Details:
    - Supported types: string, number, boolean, integer, object, array, enum, anyOf.
    - Strings support `pattern` and `format` (date-time, time, date, duration, email, hostname, ipv4, ipv6, uuid).
    - Numbers support `multipleOf`, `maximum`, `exclusiveMaximum`, `minimum`, `exclusiveMinimum`. Arrays support `minItems` and `maxItems`.
    - The root must be an object and cannot be an `anyOf`.
    - Not supported: `allOf`, `not`, `dependentRequired`, `dependentSchemas`, `if`/`then`/`else`.
    - Recursion is supported through `$defs` plus `$ref`, and `"#"` refers to the root.
    - Limits: 5,000 object properties in total; 10 levels of nesting; 120,000 characters in total for property names, definition names, enum values and const values; 1,000 enum values in total; a single string enum with more than 250 values must stay within 15,000 characters.
    - Output keys follow the order of the schema.
    - Fine-tuned models lack several of the string, number and array constraints (strings: minLength, maxLength, pattern, format; numbers: minimum, maximum, multipleOf; objects: patternProperties; arrays: minItems, maxItems).
  - Source: Structured Outputs, OpenAI, undated, https://developers.openai.com/api/docs/guides/structured-outputs [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (read both halves of the page; added the fine-tuned exclusion list).

C13. OpenAI introduced Structured Outputs on 6 August 2024. It converts each JSON Schema into a context-free grammar and masks invalid tokens during sampling; the older JSON mode guarantees only valid JSON, not a schema.
  - Details:
    - Reported results (company-reported): `gpt-4o-2024-08-06` with Structured Outputs scored 100% on OpenAI's complex-schema eval, against under 40% for `gpt-4-0613`. The newly trained model, without constrained decoding, scored 93% on OpenAI's benchmark.
    - A context-free grammar was chosen over a finite-state machine because FSMs cannot express recursive schemas.
    - Compile latency: under 10 s on the first request for typical schemas, up to a minute for complex ones.
    - Launch limitations: not compatible with parallel function calls (OpenAI advised `parallel_tool_calls: false`); schemas not eligible for Zero Data Retention; refusals reported in a `refusal` field; a `max_tokens` cutoff can break conformance; wrong values are still possible.
    - JSON mode (`{"type":"json_object"}`) requires the word "JSON" somewhere in the context or the request errors. Without an instruction to produce JSON, the model may emit whitespace until the token limit.
  - Source: Introducing Structured Outputs in the API, OpenAI, 6 Aug 2024, https://openai.com/index/introducing-structured-outputs-in-the-api/ [type: company-blog]; Structured Outputs, OpenAI, undated, https://developers.openai.com/api/docs/guides/structured-outputs [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the post's limitations text calls the refusal a boolean while its example shows a string; currency: `gpt-4-0613` shut down 23 Oct 2026 and `gpt-4o-2024-08-06` shuts down 14 Jan 2027, per https://developers.openai.com/api/docs/deprecations; the results stand as history).

C14. GPT-5 (7 August 2025) added free-form "custom tools" with optional grammar constraints, and preambles: user-visible messages before and between tool calls.
  - Details:
    - Definition: `{"type":"custom","name","description","format":{"type":"grammar","syntax":"lark"|"regex","definition":...}}`. The model returns a `custom_tool_call` item whose `input` is a plain string.
    - Lark grammars are sampled through LLGuidance. Not supported: lookarounds in lexer regexes, lazy modifiers, terminal priorities, templates, imports other than the built-in common ones, `%declare`.
    - Regex grammars use Rust regex-crate syntax (not Python `re`), written on a single line (no verbose mode; use `\n` for newlines), with no lookarounds or lazy modifiers.
    - OpenAI advises bounded quantifiers and avoiding broad `%ignore`.
    - Purpose: avoid JSON-escaping errors in long inputs such as code.
    - Company-reported results for GPT-5: τ²-bench telecom 96.7% (o3 58.2%); SWE-bench Verified 74.9% (o3 69.1%), using 22% fewer output tokens and 45% fewer tool calls than o3 at high reasoning effort. Custom tools scored about the same as JSON tools on SWE-bench Verified.
  - Source: Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]; Introducing GPT-5 for developers, OpenAI, 7 Aug 2025, https://openai.com/index/introducing-gpt-5-for-developers/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the launch post says "regex" or "context-free grammar" without naming Lark; Lark appears in the guide; the `gpt-5` snapshot is scheduled to shut down 11 Dec 2026).

C15. OpenAI tool search, available only on gpt-5.4 and later, defers tool schemas and lets the model load them on demand; OpenAI prefers it to be used through namespaces or MCP servers.
  - Details:
    - Declaration: add `{"type":"tool_search"}` (hosted) or `{"type":"tool_search","execution":"client"}`.
    - `defer_loading: true` on a function keeps its name and description visible and defers mainly the parameter schema.
    - Namespaces: `{"type":"namespace","name","description","tools":[...]}`. OpenAI recommends fewer than 10 functions per namespace and a short namespace description.
    - MCP servers take `defer_loading` on the server entry in the Responses API; in OpenAI's Agents API, MCP tools are deferred automatically.
    - Hosted mode emits a `tool_search_call` (with `call_id: null` and arguments such as `{"paths":["crm"]}`), then a `tool_search_output` holding the loaded tools, then a `function_call` with a `namespace` field. In client mode you return the `tool_search_output` yourself, with the same `call_id`.
    - Loaded tools are injected at the end of the context window so the cached prefix is preserved.
    - There is also an `additional_tools` input item (`role: "developer"`); its tools become available only after the item, so keep its position when round-tripping.
    - Schemas returned in client mode should be validated before use.
  - Source: Tool search, OpenAI, undated, https://developers.openai.com/api/docs/guides/tools-tool-search.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (added the Agents API auto-deferral note; one client-mode example on the page sets an odd `namespace` value, so test before copying it).

C16. OpenAI's programmatic tool calling runs model-written JavaScript that calls your tools from inside an isolated sandbox.
  - Details:
    - Declaration: `{"type":"programmatic_tool_calling"}`, with a per-tool `allowed_callers` of `["direct"]` (the default), `["programmatic"]`, or both.
    - Eligible tool types: function, custom, mcp, apply_patch, local and hosted shell, code_interpreter.
    - Runtime: a fresh V8 isolate for each program, with top-level `await`. It has no Node.js, packages, network, filesystem, subprocesses, console or state between runs; output is written with `text(...)` or `image(...)`.
    - Output items:
      - `program`: `id`, `call_id`, `code`, `fingerprint`.
      - `function_call` with `caller: {type:"program", caller_id}`.
      - `program_output`: `result` as a JSON string, and `status` of `completed` or `incomplete`.
    - Your `function_call_output` must copy the `caller` object unchanged.
    - Deferred tools must be loaded by tool search at the top level before a program can call them.
    - It is enabled by default in OpenAI's Agents API.
    - OpenAI publishes no token or latency numbers and advises benchmarking against direct calling. It recommends direct calls for writes and approval-sensitive actions.
  - Source: Programmatic Tool Calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling.md [type: docs]; Using tools, OpenAI, undated, https://developers.openai.com/api/docs/guides/tools [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C17. OpenAI's tool calling has moved to the Responses API: the newest models require it for tool calling, and the Assistants API shut down on 26 August 2026.
  - Details:
    - The Responses API launched on 11 March 2025 with built-in web search, file search, computer use and the Agents SDK.
    - Company-reported launch figures: the computer-use agent scored 38.1% on OSWorld, 58.1% on WebArena and 87% on WebVoyager. Launch prices: web search from $30 per 1K queries (GPT-4o search) and $25 per 1K (GPT-4o mini search); file search $2.50 per 1K queries.
    - The function calling guide, read November 2026, says GPT-6 Astra and GPT-6.1 Sol require the Responses API for tool calling, and uses GPT-5.6 Terra (reasoning disabled) for its Chat Completions examples. The GPT-6 model guide adds GPT-6.1 Terra to the Responses-only list.
    - The deprecations page lists the Assistants API notice on 26 Aug 2025 and shutdown on 26 Aug 2026, replaced by the Responses and Conversations APIs. (At the March 2025 launch, the sunset was only planned, with a target of mid-2026.)
    - Support for the legacy local shell tool ended when `codex-mini-latest` shut down on 12 Feb 2026.
  - Source: New tools for building agents, OpenAI, 11 Mar 2025, https://openai.com/index/new-tools-for-building-agents/ [type: company-blog]; Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]; Deprecations, OpenAI, undated, https://developers.openai.com/api/docs/deprecations [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: GPT-6.1 Terra also requires the Responses API for tool calling (checked https://developers.openai.com/api/docs/guides/latest-model); added the GPT-4o mini search price and the fact that the Assistants sunset was only planned at launch.

C18. Anthropic's Messages API has no tool role: calls are `tool_use` content blocks in the assistant message, results are `tool_result` blocks in the next user message, and the API enforces strict ordering.
  - Details:
    - `tool_use` fields: `id` (`toolu_...`), `name` and `input` (an object). It also carries `caller` for programmatic calls and `toolset_name` for computer or browser toolset members.
    - `tool_result` fields: `tool_use_id`, an optional `content` (a string or blocks of type text, image, document or search_result), and an optional `is_error`.
    - Ordering: results must directly follow the tool_use message. Within that user message every `tool_result` comes first and any text comes after. Breaking this returns an error saying tool_use ids were found without tool_result blocks immediately after.
    - Anthropic warns that tool results are untrusted input (indirect prompt injection) and should stay inside `tool_result` blocks rather than the system prompt or plain user text blocks.
  - Source: Handle tool calls, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the `caller` field is described on https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference).

C19. Anthropic's `tool_choice` has four options, and forcing a tool changes more than which tool is picked.
  - Details:
    - The four options:
      - `auto`: the default when tools are given.
      - `any`: must use some tool.
      - `tool`: must use the named tool.
      - `none`: the default with no tools.
    - With `any` or `tool`, the API prefills the assistant turn, so no text appears before the `tool_use` block and thinking is skipped.
    - Manual extended thinking (`thinking: {type:"enabled"}`) rejects `any` and `tool`.
    - To get an explanation and a tool call together, use `auto` with an instruction.
    - Where forcing is supported, `any` plus `strict: true` guarantees both a call and a schema-valid input.
    - Changing `tool_choice` invalidates the cached message blocks.
  - Source: Define tools, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C20. On Anthropic's newest models, forced tool use is not supported: `tool_choice` `any` or `tool` returns HTTP 400.
  - Details:
    - Affected models: Claude Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1 and Mythos 5.1.
    - Recommended replacement: `auto` with `strict: true` for schema-valid inputs, or structured outputs for a fixed JSON reply. `none` still works.
    - Models that think by default, such as Opus 5 and Haiku 5.5, still accept forcing, but a forced call skips thinking.
  - Source: Define tools, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools [type: docs]; Parallel tool use, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C21. Anthropic parallel tool use is on by default; you turn it off with a field inside `tool_choice`, and the way you return results can quietly teach the model to stop calling tools in parallel.
  - Details:
    - Claude 4 and later models make parallel calls by default.
    - `disable_parallel_tool_use: true` goes inside `tool_choice`, not at the top level. With `auto` it means at most one call; with `any` or `tool`, exactly one.
    - The API does not set an execution order, so independent read-only calls can run concurrently.
    - All `tool_result` blocks for a batch must go back in one user message. Sending a separate user message per result "teaches" Claude to avoid parallel calls.
    - The docs provide a system-prompt snippet that encourages parallel calls.
    - Fable 5.1 may issue fewer parallel calls in long agent loops.
  - Source: Parallel tool use, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C22. Anthropic stop reasons distinguish a client tool call (`tool_use`) from a server-tool loop that hit its cap (`pause_turn`), and `max_tokens` can cut a tool call off.
  - Details:
    - Values: `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn`, `refusal`, `model_context_window_exceeded`.
    - `pause_turn` means the server-side loop reached its iteration limit, 10 per request by default. Send the assistant content back unchanged, with the `container` id if one is present, to let it continue.
    - If `max_tokens` truncates a `tool_use` block, retry with a higher `max_tokens`.
    - When Claude calls a server tool and a client tool in the same parallel group, the response contains a `server_tool_use` block with no result. Reply with only `tool_result` blocks and the same `tools` array. Adding text after the results returns a 400.
  - Source: Handling stop reasons, Anthropic, undated, https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C23. Anthropic recommends returning tool failures as `tool_result` blocks with `is_error: true` and an instructive message; Claude usually retries an invalid call 2 to 3 times with corrections before apologizing.
  - Details:
    - Example error contents: a missing required `location` parameter; a rate limit with a retry time.
    - When the user's request lacks a required value, Opus is more likely to ask for it, while Sonnet may invent one (for example "New York, NY" for "What's the weather?").
    - Server-tool errors are handled by Claude itself. Web search, for example, can return `too_many_requests`, `invalid_input`, `max_uses_exceeded`, `query_too_long` or `unavailable`.
    - `strict: true` removes schema-level invalid calls.
  - Source: Handle tool calls, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls [type: docs]; Tool use with Claude, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C24. Anthropic strict tool use (`strict: true`) guarantees schema-valid tool inputs and valid tool names through grammar-constrained sampling, and it is now stable on all current models.
  - Details: The guarantee covers two things: `input` follows `input_schema`, and `name` is one of the provided or server tools. For example, `passengers` comes back as the integer 2, never "two" or "2". Schemas are compiled into grammars by the same pipeline as structured outputs and cached for up to 24 hours after last use. PHI must not appear in schema names, enums, consts or patterns, because cached schemas do not get PHI protections. The computer and browser toolset entries do not accept `strict`.
  - Source: Strict tool use, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (page status "stable", available on every model).

C25. Anthropic supports only a subset of JSON Schema for strict tools and for structured outputs (`output_config.format`), and it caches the compiled grammars.
  - Details:
    - Supported:
      - object, array, string, integer, number, boolean, null;
      - enum with primitive values; const; anyOf; allOf (but not with `$ref`);
      - internal `$ref`/`$defs`/`definitions`; default; required; `additionalProperties: false` only;
      - string formats date-time, time, date, duration, email, hostname, uri, ipv4, ipv6, uuid;
      - array `minItems` of 0 or 1.
    - Not supported:
      - recursive schemas and external `$ref`;
      - `minimum`, `maximum`, `multipleOf`, `minLength`, `maxLength`;
      - other array constraints;
      - regex backreferences, lookarounds, word boundaries and complex `{n,m}` quantifiers with large ranges.
    - An unsupported feature returns a 400. The SDK helpers move dropped constraints into descriptions and validate the reply afterwards (behaviour differs by SDK language).
    - The first use of a schema adds compile latency.
    - The grammar cache is invalidated when the schema structure or the tool set changes, but not by changes to name or description.
    - Changing `output_config.format` invalidates the prompt cache.
    - The wire format is `output_config: {format: {type:"json_schema", schema}}`; the Python SDK wraps it as `messages.parse(output_format=...)`.
  - Source: Structured outputs, Anthropic, undated, https://platform.claude.com/docs/en/build-with-claude/structured-outputs [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (added the large-range quantifier exclusion and the per-SDK difference: Java validates locally instead of transforming, TypeScript's helper does not validate the response).

C26. Tool-use examples (`input_examples`) show the model concrete valid calls. Anthropic reports a large accuracy gain on complex parameters; OpenAI warns that examples can hurt reasoning models.
  - Details: `input_examples` is an array of example inputs, each of which must validate against `input_schema` or the request returns 400. It is not available on server tools or on the computer and browser toolsets. Cost: about 20 to 50 tokens per simple example and 100 to 200 for a complex nested one. Examples are expanded together with deferred tools. Anthropic reports internal testing in which complex-parameter handling went from 72% to 90% (company-reported, Nov 2025), and advises 1 to 5 realistic examples showing minimal, partial and full use. OpenAI's guide says adding examples may hurt performance for reasoning models.
  - Source: Define tools, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools [type: docs]; Introducing advanced tool use on the Claude Developer Platform, Anthropic, 24 Nov 2025, https://www.anthropic.com/engineering/advanced-tool-use [type: company-blog]; Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the deferred-expansion rule is on https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool).

C27. Anthropic's tool search tool lets Claude find and load deferred tools on demand from a catalog of up to 10,000.
  - Details:
    - Two variants:
      - `tool_search_tool_regex_20251119`: Claude writes case-insensitive Python `re.search` patterns of at most 200 characters.
      - `tool_search_tool_bm25_20251119`: natural-language queries of at most 500 characters.
    - Setup:
      - Mark tools `defer_loading: true`, but still send every full definition on every request.
      - At least one tool must stay non-deferred.
    - Search results:
      - The search returns `tool_reference` blocks (5 by default; a `limit` of 1 to 10,000 is allowed), which the API expands into full definitions.
      - The limit is 10,000 deferred tools per request.
    - Caching: deferred tools are left out of the system-prompt prefix, so caching is preserved.
    - Custom search: return `tool_reference` blocks from your own tool, for example one backed by embeddings.
    - Billing: tool search is not metered separately; the definitions it loads count as ordinary input tokens.
    - Guidance:
      - Anthropic says selection accuracy degrades beyond 30 to 50 tools.
      - Use tool search with 10 or more tools or more than 10K tokens of definitions.
      - Keep the 3 to 5 most-used tools non-deferred.
  - Source: Tool search tool, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C28. Anthropic's launch post for tool search and programmatic tool calling (24 November 2025) reported large token savings and accuracy gains (all company-reported).
  - Details:
    - Tool definitions: a five-server setup (GitHub 35 tools, about 26K tokens; Slack 11, about 21K; Sentry 5, about 3K; Grafana 5, about 3K; Splunk 2, about 2K) totals 58 tools and about 55K tokens. Anthropic has seen definitions reach 134K tokens.
    - Tool search: about 8.7K tokens in total instead of about 77K, which the post calls an 85% reduction (the two figures themselves imply about 89%). On MCP evaluations, Opus 4 went from 49% to 74% and Opus 4.5 from 79.5% to 88.1%.
    - Programmatic tool calling: average tokens on complex research tasks fell from 43,588 to 27,297 (37%). Internal knowledge retrieval went from 25.6% to 28.5%, and GIA benchmarks from 46.5% to 51.2%. Running 20 or more calls in one code block removes 19 or more inference passes.
    - The launch beta header was `advanced-tool-use-2025-11-20`; the features are now documented as stable.
  - Source: Introducing advanced tool use on the Claude Developer Platform, Anthropic, 24 Nov 2025, https://www.anthropic.com/engineering/advanced-tool-use [type: company-blog]
  - Confidence: high (as company-reported figures). Volatile: yes. Relevance: useful.
  - Verified: confirmed (added the arithmetic note; the "30 to 50 tools" degradation figure is from the tool search docs, not this post).

C29. In Anthropic's programmatic tool calling, Claude writes Python in the code execution container and calls your tools as async functions; each call pauses the API response until you return its result.
  - Details:
    - Setup: requires `code_execution_20260120` or later. A tool opts in with `allowed_callers: ["code_execution_20260120"]` (the `20260521` version is interchangeable).
    - Tools appear to Claude's code as async functions that take a dict and return a string, so they can be run together with `asyncio.gather`.
    - When the code calls a tool, the response stops with `stop_reason: "tool_use"`, a `container` id, and a `tool_use` block whose `caller` names the code run.
    - Your reply must contain only `tool_result` blocks, whose content is a string or text blocks (images and documents are rejected), plus the container id.
    - Timing: a pending call times out after about 4 minutes, raising `TimeoutError` inside the code. Containers expire 30 days after creation and are checkpointed after about 5 idle minutes.
    - Not compatible with:
      - strict tools;
      - forcing a programmatic call through `tool_choice`;
      - `disable_parallel_tool_use`;
      - MCP connector tools;
      - the computer and browser toolsets;
      - recursive `$ref` schemas (400 with a circular-reference message).
    - `allowed_callers` guides the model but is not a security boundary.
    - It is not eligible for Zero Data Retention (30-day retention).
    - Results of programmatic calls do not count toward token usage.
  - Source: Programmatic tool calling, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (wording of the `tool_choice` restriction made precise: the page says you cannot force programmatic calling of a specific tool through `tool_choice`).

C30. Anthropic's later evidence shows programmatic tool calling helps fan-out and large-result workloads but not sequential single-call workflows.
  - Details: Company-reported internal evaluations on a production Claude model:
    - A 75-tool project-management agent benchmark: about 38% fewer billed input tokens with no change in accuracy.
    - τ²-bench (airline, retail, telecom): scores unchanged and cost about 8% higher.
    - Production requests with 10 to 49 tool definitions: typical savings of 20% to 40%.
    - BrowseComp and DeepSearchQA, when added to basic search tools: performance up 11% on average with 24% fewer input tokens.
    - Rule of thumb: calling 10 tools directly uses about 10 times the tokens of calling them programmatically and returning a summary.
  - Source: Programmatic tool calling, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling [type: docs]
  - Confidence: medium (company-reported; evaluation dates not given). Volatile: yes. Relevance: useful.
  - Verified: confirmed (the BrowseComp/DeepSearchQA figure is attributed on the page to Anthropic's "Improved web search with dynamic filtering" post).

C31. Tool definitions sit at the front of the cached prompt prefix, so changing them is the most expensive way to invalidate the cache, and every vendor now designs around this.
  - Details:
    - Anthropic's cache hierarchy runs tools, then system, then messages:
      - Changing tool definitions invalidates everything.
      - Toggling web search or citations invalidates the system and messages caches.
      - Changing `tool_choice` or `disable_parallel_tool_use` invalidates the messages cache.
      - Put `cache_control` on the last tool.
      - Deferred tools loaded through `tool_reference` leave the prefix untouched.
      - When caching is on (at least one `cache_control` marker), the API adds a 5-minute cache breakpoint on server-tool results automatically.
    - The MCP 2026-07-28 spec asks servers to return tools in a stable order to improve prompt-cache hit rates.
    - OpenAI's `allowed_tools` and its injection of searched tools at the end of the context serve the same goal.
  - Source: Tool use with prompt caching, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching [type: docs]; MCP specification 2026-07-28, Tools, MCP project, 28 Jul 2026, https://modelcontextprotocol.io/specification/2026-07-28/server/tools [type: spec]; Tool search, OpenAI, undated, https://developers.openai.com/api/docs/guides/tools-tool-search.md [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the Anthropic table also lists images, thinking parameters and `output_config.effort` as invalidators).

C32. Tool arguments can be streamed, but fine-grained streaming trades validation for latency.
  - Details:
    - Anthropic: a `tool_use` `content_block_start` carries an `input: {}` placeholder. `input_json_delta` events then deliver `partial_json` strings, which you concatenate and parse at `content_block_stop`. Setting `eager_input_streaming: true` on a tool replaces the `fine-grained-tool-streaming-2025-05-14` header and skips server-side buffering and validation. The first fragment arrives sooner, but the JSON may be invalid or cut off at `max_tokens`. Return unparseable input as an `is_error` tool result containing `{"INVALID_JSON": "..."}`.
    - OpenAI: streams `response.function_call_arguments.delta` and then `.done` events.
    - Gemini 3 and later (preview): `streamFunctionCallArguments` streams `partialArgs` (each with a `jsonPath` and a value) plus a `willContinue` flag. Not supported on Gemini 3.1 Flash-Lite.
  - Source: Fine-grained tool streaming, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming [type: docs]; Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]; Function calling (Vertex AI), Google Cloud, undated, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (added the Flash-Lite exception).

C33. Anthropic's own tools are date-versioned `type` strings, and older versions stay available.
  - Details:
    - Server tools:
      - `web_search_20260318`, `_20260209`, `_20250305`;
      - `web_fetch_20260318`, `_20260309`, `_20260209`, `_20250910`;
      - `code_execution_20260521` (discloses the per-cell time limit), `_20260120` (adds programmatic tool calling), `_20250825` (adds Bash and file operations over the legacy Python-only `_20250522`);
      - `advisor_20260301` (beta header `advisor-tool-2026-03-01`);
      - `tool_search_tool_regex_20251119` and `tool_search_tool_bm25_20251119` (undated aliases resolve to the latest);
      - `mcp_toolset` (beta header `mcp-client-2025-11-20`).
    - Client tools with Anthropic-defined schemas:
      - `memory_20250818` and `bash_20250124`;
      - `text_editor_20250728` (Claude 4 and later) and `text_editor_20250124`;
      - `computer_toolset_20260801`, the stable successor to the beta `computer_20251124` and `computer_20250124`;
      - `browser_toolset_20260801`.
  - Source: Tool reference, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (added three small details from the same page).

C34. Anthropic API version `2026-10-21`, the latest, removes `temperature`, `top_p` and `top_k` from the Messages API; sending any of them returns 400 on every model.
  - Details: The same version also returns 400 for a `document` block in an assistant message and for a text block with non-empty citations in a user message. The previous version was `2023-06-01`, and the header is `anthropic-version: 2026-10-21`. On Amazon Bedrock it is available for Claude 4.7 and later models only. The migration guide says Claude 4.7 and later models already accept only the default sampling values, so for them nothing changes; the change matters for models that still accept other values, such as Claude Sonnet 4.6: once the parameter is removed, sampling returns to the default (temperature 1.0) and no other setting replaces it, so a request that needs a non-default value can stay on `2023-06-01`. My inference: the common advice to "set temperature 0 for deterministic tool calls" does not apply to current Claude models.
  - Source: API versions, Anthropic, undated, https://platform.claude.com/docs/en/api/versioning [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: added that Claude 4.7+ models already accept only default sampling values, that older models can stay on `2023-06-01`, and the Bedrock restriction (checked https://platform.claude.com/docs/en/api/migration-2026-10-21).

C35. Gemini function declarations use an OpenAPI-style schema subset and four calling modes, AUTO, ANY, NONE and VALIDATED; the newer Interactions API exposes the same choices as `tool_choice`.
  - Details:
    - Supported schema fields: `type`, `nullable`, `required`, `format`, `description`, `properties`, `items`, `enum`, `anyOf`, `$ref` and `$defs`. The GenerateContent API writes `ref`/`defs` without the `$`.
    - Schema limits: nesting depth 32; self-recursion limited to two levels.
    - `functionCallingConfig` modes:
      - AUTO: the default.
      - ANY: a call is required; `allowed_function_names` restricts which functions.
      - NONE: as if no declarations were sent.
      - VALIDATED: call or text, with schema adherence. From Gemini 3 it also enforces required parameters.
    - The Interactions API uses `tool_choice` values auto, any, none and validated, plus `allowed_tools`. It returns `function_call` steps (`id`, `name`, `arguments`) and takes `function_result` steps (`name`, `call_id`, `result` blocks).
    - Stateless use requires resending the model's steps exactly as they were received.
  - Source: Function calling (Vertex AI), Google Cloud, undated, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/function-calling [type: docs]; Function calling (Gemini API docs), Google, undated, https://aistudio.google.com/docs/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C36. Gemini 3 enforces thought signatures on function calling: if a response contained `functionCall` parts and you do not return their signature, the next request fails with HTTP 400.
  - Details:
    - Returning results: all `functionResponse` parts for a multi-call response go back together in one `Content` object. They are matched by `id` (v1beta1, Gemini 3 and later; a name mismatch gives 400), otherwise by name and order.
    - Where signatures appear: in a parallel response only the first `functionCall` part carries the signature; in sequential calls each one does.
    - Validation scope: every step in the current turn, which begins at the most recent user message that is not a `functionResponse`.
    - Interleaving (FC1 with its signature, FR1, FC2, FR2) gives 400, and signed parts must not be merged with unsigned ones or with each other.
    - For history the API did not generate, `thought_signature: "skip_thought_signature_validator"` is allowed as a last resort, at a cost in quality.
    - The Google Gen AI SDKs handle signatures automatically when you keep the standard chat history or append the full model response. The thought-signatures page does not say the same for the Interactions API; its docs instead require stateless callers to resend model steps exactly as received.
    - Exception: Gemini 3 Pro Image does not return 400 for a missing signature, though it still recommends returning them.
  - Source: Thought signatures (Vertex AI), Google Cloud, undated, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/thought-signatures [type: docs]; Function calling (Vertex AI), Google Cloud, undated, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: automatic handling is documented for the SDKs only, not for the Interactions API; added the Gemini 3 Pro Image exception.

C37. Gemini adds hosted tools, mixed built-in and custom calling, multimodal function responses, and explicit limits on schema complexity.
  - Details:
    - Built-in tools: Google Search, Google Maps, Code Execution, URL Context and File Search run on Google's side. Computer Use generates UI actions that the client executes.
    - Mixing built-in and custom function calls in one turn: Gemini 4 and 3 series only; the Tools page calls it a preview feature, while the function-calling page says it works out of the box in the Interactions API.
    - Google recommends keeping the active set to 10 to 20 tools at most.
    - Schemas that exceed the state-machine limits (total states, branches, depth) return 400 INVALID_ARGUMENT.
    - Requiring structured text just before a tool call can occasionally cause `Malformed_Function_Call`.
    - Multimodal function responses (Gemini 3 and later, preview) accept image/png, image/jpeg, image/webp, application/pdf and text/plain, referenced by `displayName` (each name referenced once).
  - Source: Tools (Gemini API), Google, undated, https://aistudio.google.com/docs/tools [type: docs]; Function calling (Gemini API docs), Google, undated, https://aistudio.google.com/docs/function-calling [type: docs]; Function calling (Vertex AI), Google Cloud, undated, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/function-calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the `Malformed_Function_Call` note says "structured text", and the original "such as XML" example is not on the page; added the preview versus out-of-the-box wording difference between the two Google pages.

C38. Constrained decoding works by masking every vocabulary token that would take the output outside the grammar at each step. Finite-state machines handle regex-like formats; recursive JSON needs a context-free grammar.
  - Details: Outlines (Willard and Louf, July 2023) recast regex- and grammar-guided generation as transitions of a finite-state machine with a precomputed index over the vocabulary. OpenAI chose context-free grammars because FSM approaches cannot express recursive schemas such as deeply nested or balanced structures. Compiling a grammar is a one-time cost per schema that providers cache: OpenAI reports under 10 s for typical schemas, and Anthropic caches grammars for 24 hours.
  - Source: Efficient Guided Generation for Large Language Models, Willard and Louf, 19 Jul 2023, https://arxiv.org/abs/2307.09702 [type: paper]; Introducing Structured Outputs in the API, OpenAI, 6 Aug 2024, https://openai.com/index/introducing-structured-outputs-in-the-api/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (Outlines paper v1 19 Jul 2023, v4 19 Aug 2023).

C39. XGrammar is a context-free-grammar engine for constrained decoding that pre-checks most of the vocabulary ahead of time, and it is the default structured-generation backend in the main open serving engines.
  - Details: Paper arXiv 2411.15100 (v1 22 Nov 2024; v3 12 May 2025; MLSys 2025; Dong et al.). Its techniques:
    - It splits the vocabulary into context-independent tokens, which are checked in advance, and context-dependent tokens, which are checked at run time.
    - It applies grammar transformations and uses a persistent stack.
    - It overlaps grammar computation with GPU execution.
    The authors report up to 100 times speedup over existing solutions. The repository says (project-reported) XGrammar is the default backend for most inference engines, including vLLM, SGLang, TensorRT-LLM (officially integrated January 2025) and MLC-LLM. License Apache-2.0, about 2.0k stars on 16 Nov 2026.
  - Source: XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models, Dong et al., 22 Nov 2024, https://arxiv.org/abs/2411.15100 [type: paper]; mlc-ai/xgrammar, MLC AI, undated, https://github.com/mlc-ai/xgrammar [type: repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (note: vLLM's own docs describe its default backend setting as `auto`, which picks xgrammar or guidance per request, so "default" is the project's wording).

C40. llguidance is a fast constrained-decoding library based on an Earley parser; its README says it powers OpenAI's Structured Outputs.
  - Details: It runs an Earley parser over a lexer built from regex derivatives and walks a token trie to compute masks. Project-reported speed: about 50 µs of CPU time per token for a 128k-token vocabulary, with negligible startup because its automata are built lazily. A full mask for a typical JSON schema takes about 1.5 ms, but a "slicer" optimization brings the average under 50 µs on JSON Schema Bench. It is integrated in vLLM v0.8.2, SGLang v0.4.4, llama.cpp build b4613 and Chromium. MIT license; declared v1.0.0 on 2025-06-23; 912 stars on 16 Nov 2026. The README limits the OpenAI claim to JSON Schema and dates it 2025-05-20; separately, OpenAI's own guide says Lark grammars for custom tools are sampled with LLGuidance (C14).
  - Source: guidance-ai/llguidance, Guidance AI, undated, https://github.com/guidance-ai/llguidance [type: repo]
  - Confidence: high (project-reported). Volatile: yes. Relevance: useful.
  - Verified: confirmed (added the README's "JSON Schema only" qualifier and date).

C41. XGrammar-2 (May 2026) introduced "Structural Tags": a way to constrain only the tool-call region of an output that otherwise mixes free text, reasoning and tool calls.
  - Details:
    - A Structural Tag is a composable JSON description built from sequence, tag, any-text, triggered-tags and JSON Schema elements. It can express harmony channels, tool calls and reasoning sections.
    - Example: DeepSeek V4 reasons freely until `</think>`; a trigger marker then switches decoding into the constrained tool-call format.
    - Built-in tags ship for DeepSeek V4, Qwen 3.6, GPT-OSS and more.
    - Project-reported results:
      - A cross-grammar cache reuses about 50% of structures when compiling 50 tool schemas.
      - Compilation is up to 80 times faster than XGrammar as the tool count grows from 10 to 500.
      - Repetition compression cut one schema's compile time from 534 ms to 5.37 ms.
      - Schema accuracy was 100% on the BFCL-V3 simple and parallel subsets across four models (the post does not name them).
    - Integrated into SGLang, vLLM, TensorRT-LLM and MLC-LLM.
    - The companion technical report (arXiv 2601.04426, 7 Jan 2026, Li, Dong et al.) describes "TagDispatch" for dynamic structure dispatch and reports over 6x faster compilation than prior engines.
  - Source: XGrammar-2: Fast and Customizable Structured Generation for Tool Calling and Agents, MLC community, 4 May 2026, https://blog.mlc.ai/2026/05/04/xgrammar-2-fast-customizable-structured-generation [type: other]
  - Confidence: medium (project-reported). Volatile: yes. Relevance: useful.
  - Verified: confirmed (also checked https://arxiv.org/abs/2601.04426, which resolves the researcher's open issue about the paper).

C42. JSONSchemaBench found that constrained-decoding frameworks differ widely in which schemas they can handle, and that constraining output did not hurt, and slightly helped, accuracy on simple reasoning tasks.
  - Details:
    - Setup: 9,558 real-world JSON schemas in 10 datasets (the abstract rounds to 10K; 8 datasets were used in the experiments) plus the official JSON Schema Test Suite. Frameworks tested: Guidance, Outlines, Llamacpp, XGrammar, OpenAI and Gemini.
    - Coverage:
      - The paper's introduction says the best framework supports about twice as many schemas as the worst; per-dataset gaps vary a lot.
      - Guidance had the highest coverage on 6 of 8 datasets (Llamacpp led on the other two).
      - On the "GitHub Hard" set, empirical coverage was Guidance 0.41, Llamacpp 0.39, XGrammar 0.28 and Outlines 0.03, using Llama-3.2-1B-Instruct.
    - Speed:
      - Compile time on "GitHub Medium" (llama.cpp backend): Guidance 0.01 s, Llamacpp 0.06 s, Outlines 8.05 s (XGrammar, on the Hugging Face backend: 0.20 s).
      - Guidance cut total generation time on GitHub Medium by about 50% (2.56 s to 1.29 s; Llama-3.1-8B-Instruct, llama.cpp backend), with reductions of about 15% to 54% across datasets. On the same dataset Llamacpp (2.85 s) and Outlines (12.23 s) were slower than unconstrained generation.
    - Quality (Llama-3.1-8B-Instruct): GSM8K 80.1% unconstrained against 83.8% with Guidance, 83.7% with XGrammar, 82.4% with Llamacpp and 81.6% with Outlines (single runs, no error bars).
  - Source: JSONSchemaBench: A Rigorous Benchmark of Structured Outputs for Language Models, Geng et al., 18 Jan 2025 (v3 27 Feb 2025), https://arxiv.org/abs/2501.10868 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the ~50% speed-up applies to Guidance on one dataset, not to constrained decoding in general (Outlines and Llamacpp were slower there); added the dataset count and full GSM8K row (checked https://arxiv.org/html/2501.10868v3).

C43. Forcing a strict output format can hurt reasoning: "Let Me Speak Freely?" reports significant reasoning declines under format restrictions, with larger drops for stricter constraints.
  - Details: Tam et al., arXiv 2408.02442 (Aug 2024; v3 Oct 2024), compared JSON and XML format restrictions with free-form answers. My reading of the practical lesson: let the model reason in free text or a thinking block before it emits a constrained call. Anthropic's note that forced tool calls skip thinking points the same way. This should be weighed against JSONSchemaBench's positive results (C42).
  - Source: Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models, Tam et al., 5 Aug 2024, https://arxiv.org/abs/2408.02442 [type: paper]
  - Confidence: medium (I read the abstract only). Volatile: no. Relevance: useful.
  - Verified: confirmed (abstract level: v1 5 Aug 2024, v3 14 Oct 2024; no venue stated on the arXiv page).

C44. vLLM's OpenAI-compatible server extracts tool calls with a model-specific parser and only guarantees parseable output when the call is constrained.
  - Details:
    - Flags and settings:
      - `--enable-auto-tool-choice`: needed even for named or required calls.
      - `--tool-call-parser <name>`, `--chat-template`, `--tool-parser-plugin`.
      - `--tool-strict-level` (`auto`, `function` or `parameter`; default `function` for `glm47`, `auto` otherwise).
      - `--exclude-tools-when-tool-choice-none`.
      - The environment variable `VLLM_ENFORCE_STRICT_TOOL_CALLING`, default true.
    - Named and `required` calls (required supported since vllm>=0.8.3) are constrained by structured outputs, so they always parse but may still be wrong. They need a loaded parser, or the server returns HTTP 400. Exception: recent Mistral models using Mistral's official format do not get this guarantee.
    - In `auto` mode calls are parsed from raw text and can be malformed, unless the tool sets `strict: true` (structural-tag constraints) or the server's strict floor is raised, and the parser supports structural tags.
    - Parsers include:
      - `hermes` (Hermes 2 Pro and later, Qwen2.5, QwQ-32B);
      - `mistral`, `llama3_json` (Llama 3.1, 3.2 and 4), `llama4_pythonic`, `pythonic`;
      - `qwen3_xml` (Qwen3-Coder), `deepseek_v3`, `deepseek_v31`, `openai` (gpt-oss), `kimi_k2`, `glm45`, `glm47`, `functiongemma` and others.
    - Structured-output backends: `xgrammar` and `guidance`, chosen automatically by default.
    - The request field is `structured_outputs` (`choice`, `regex`, `json`, `grammar`, `structural_tag`). The old `guided_*` fields were removed in v0.12.0.
  - Source: Tool Calling, vLLM project, undated, https://docs.vllm.ai/en/latest/features/tool_calling.html [type: docs]; Structured Outputs, vLLM project, undated, https://docs.vllm.ai/en/latest/features/structured_outputs.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: added the Mistral exception to the "always parse" guarantee, the parser-or-400 rule, the vllm>=0.8.3 note and the strict-level defaults; everything else confirmed.

C45. "Code as the action" is the research and industry lineage behind programmatic tool calling: instead of emitting tool-call JSON, the model writes code that calls the tools.
  - Details:
    - CodeAct (arXiv 2402.01030, ICML 2024) used executable Python as a single action space across 17 LLMs and reported up to 20% higher success than JSON or text actions. It released a 7k-interaction dataset, CodeActInstruct.
    - Cloudflare Code Mode (26 Sep 2025):
      - It converts MCP tool schemas into a TypeScript API, and the agent gets a single tool that runs TypeScript.
      - The code runs in fresh V8 isolates with no internet access.
      - MCP calls go through bindings, so credentials never reach the generated code.
      - Cloudflare's argument is that models have seen far more real code than synthetic tool-call data.
    - Anthropic's "Code execution with MCP" (4 Nov 2025):
      - It exposes MCP servers as a file tree of code modules, with a `search_tools` tool offering progressive detail levels.
      - Its example dropped from about 150,000 to 2,000 tokens (98.7%).
      - It can tokenize personal data so the model never sees raw values (presented as an option for more sensitive workloads).
      - The cost is a sandbox to secure and run.
  - Source: Executable Code Actions Elicit Better LLM Agents, CodeAct authors, 1 Feb 2024, https://arxiv.org/abs/2402.01030 [type: paper]; Code Mode, Cloudflare, 26 Sep 2025, https://blog.cloudflare.com/code-mode/ [type: company-blog]; Code execution with MCP, Anthropic, 4 Nov 2025, https://www.anthropic.com/engineering/code-execution-with-mcp [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (CodeAct first author Xingyao Wang; Code Mode authors Kenton Varda and Sunil Pai).

C46. SGLang also uses model-specific tool-call parsers, implements forced and required calls with EBNF-grammar constrained decoding, and documents streaming pitfalls.
  - Details:
    - `--tool-call-parser` values: `deepseekv3`, `deepseekv31`, `deepseekv32`, `gpt-oss`, `kimi_k2`, `llama3`, `llama4`, `mistral`, `pythonic`, `qwen`, `qwen3_coder`, `step3`, `glm`, `granite_toolcall_parser`, among others.
    - `tool_choice: "required"` and named functions use EBNF grammars. They are fully supported with the default `xgrammar` backend and may not be with `outlines`.
    - Parsers key on model markers such as `<tool_call>`, `<function=`, `<|python_tag|>` and `[TOOL_CALLS]`. The gpt-oss parser filters out the analysis channel.
    - Streaming pitfalls:
      - Accumulate fragments per call `index`.
      - `finish_reason: "length"` can leave the last call's arguments incomplete even when they parse.
      - `"tool_calls"` does not guarantee every call was closed.
      - A custom stop sequence that appears inside arguments can truncate them.
  - Source: Tool Parser, SGLang project, undated, https://docs.sglang.io/advanced_features/tool_parser.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the table also lists apertus2509, ernie55 "coming soon" and xing4_0).

C47. For open models, Hugging Face chat templates turn tool schemas and tool messages into the model's own prompt format; parsing the model's output back into a call is specific to each model.
  - Details:
    - Input: `apply_chat_template(messages, tools=...)` accepts JSON Schemas or Python functions. Functions are converted by `get_json_schema` from type hints (basic types, Literal or Enum become an `enum`, plus list, tuple, dict and Union) and Google-style docstrings. Pydantic and dataclass arguments raise an error.
    - Tool calls go in the assistant's `tool_calls` as `{type:"function", function:{name, arguments}}`, with `arguments` as a dict, not OpenAI's JSON string. Passing strings can cause errors.
    - Results use `role: "tool"` with string content.
    - Output parsing:
      - Some models support `parse_response()`; for others you parse the output string yourself.
      - Hermes-2-Pro, for example, emits `<tool_call>{"arguments":...,"name":...}</tool_call>`.
    - Most open models emit one call at a time.
  - Source: Tool use, Hugging Face, undated, https://huggingface.co/docs/transformers/main/en/chat_extras [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C48. Llama 3.1 marks tool calls with special tokens: `<|python_tag|>` opens a call, `<|eom_id|>` means "paused for a tool result", `<|eot_id|>` means "turn finished", and tool output comes back under the `ipython` role.
  - Details:
    - Built-in tools: `brave_search` and `wolfram_alpha` are enabled with the system-prompt lines `Environment: ipython` and `Tools: brave_search, wolfram_alpha`, and are called in Python syntax. The code interpreter is enabled by `Environment: ipython` alone.
    - Custom tools use either JSON (`{"name": ..., "parameters": {...}}`) or a developer-defined `<function=NAME>{...}</function>` format.
    - Without `Environment: ipython`, the model ends a turn with `<|eot_id|>`.
  - Source: Llama 3.1 model card and prompt formats, Meta, undated, https://dev.meta.ai/llama/docs/model-cards-and-prompt-formats/llama3_1 [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the page glosses `<|eom_id|>` as continued multi-step reasoning, where a tool result is expected next).

C49. The same open-weight model can call tools very differently depending on who serves it. Moonshot AI's K2 Vendor Verifier measured schema accuracy from 100% down to about 72% across providers serving Kimi K2.
  - Details:
    - Method: about 4,000 requests, 50% of them released. Two metrics: ToolCall-Trigger similarity (`tool_call_f1` on whether the response finishes with `tool_calls`) and ToolCall-Schema accuracy (share of tool-call payloads that pass schema validation).
    - Results, tested 2025-11-15:
      - K2-thinking: official API, Turbo and Fireworks 100%; vLLM 87.22%; Together 84.63%; Chutes 83.05%.
      - K2-0905: official, DeepInfra, Fireworks and Groq 100%; vLLM 76.00%; SGLang 73.13%; Together 71.96%.
    - Moonshot's advice to vendors:
      - Use recent engine versions (vLLM v0.11.0 or later for K2-0905; v0.11.1rc6 for K2-thinking).
      - Rename historical tool-call ids to `functions.func_name:idx`.
      - Add guided decoding, because the model does not enforce schemas by itself.
  - Source: K2-Vendor-Verifier, Moonshot AI, results dated 2025-11-15, https://github.com/MoonshotAI/K2-Vendor-Verifier [type: repo]
  - Confidence: high (vendor-reported). Volatile: yes. Relevance: useful.
  - Verified: confirmed (no newer result tables as of 16 Nov 2026; the page says a next round is in preparation).

C50. BFCL V1 scores single function calls by checking the call's syntax tree (AST matching) against allowed answers, and by executing a subset of calls.
  - Details:
    - Size: about 2,000 question-function-answer pairs (1,680 Python, 100 Java, 50 JavaScript, 70 REST, 100 SQL).
    - Categories:
      - simple;
      - multiple: pick one of several functions;
      - parallel: several calls to one function;
      - parallel multiple;
      - relevance detection: none of the tools should be called (240 entries);
      - REST, SQL, Java, JavaScript and chatting.
    - AST checks: the function name matches; required parameters are present; no parameters outside the documentation (counted as hallucination); types are strict; strings are normalized; values come from the possible answers.
    - Early findings: GPT-4 led, and fine-tuned open models matched proprietary ones on simple calls.
  - Source: Berkeley Function Calling Leaderboard (V1 blog), UC Berkeley Gorilla project, undated, https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the 240 relevance count comes from a table that renders poorly; the page shows "Last updated: 2024-08-19").

C51. BFCL V2 "Live" showed that real users mostly need the model to choose among several functions, and rarely to make parallel calls.
  - Details:
    - Data: user-contributed queries collected 2024-02-26 to 2024-04-01. Filtering started from 64,517 queries and kept under 3% of the data; the final-stage figure of 1,692 counts function docs left, not queries.
    - The 2,251 entries break down as live simple 258, live multiple 1,053, live parallel 16, live parallel multiple 24, live irrelevance 882, live relevance 18.
    - On average each entry offers 3 functions (maximum 37), and each function has 4 parameters (maximum 28).
    - The blog suggests that models scoring far lower on V2 than on V1 may have had V1 data contamination or overfitting; it hedges this.
    - The blog was last updated 2024-08-19.
  - Source: BFCL V2 Live blog, UC Berkeley Gorilla project, last updated 19 Aug 2024, https://gorilla.cs.berkeley.edu/blogs/12_bfcl_v2_live.html [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: 1,692 is the count of function docs left after filtering, not of queries; the V1-overfitting point is a hedged possibility on the page, not a demonstrated finding.

C52. BFCL V3 (19 September 2024) added multi-turn, multi-step tasks graded by comparing the final state of simulated backends.
  - Details:
    - Tasks: 200 base multi-turn tasks, plus 200 each for missing parameters, missing functions, long context and composite.
    - Grading:
      - State-based check: compare the backend state, ignoring attributes that start with `_`.
      - Response-based check: the minimal ground-truth call path must be a subset of the model's calls.
      - Both checks must pass on every turn, and each turn is capped at 20 steps.
    - Domains: vehicle control, trading bots, travel booking and a simulated file system, plus message, Twitter, ticket and math APIs.
    - Typical failures:
      - skipping an implicit check (filling a fuel tank without checking its level);
      - ignoring current state;
      - needless re-authentication.
  - Source: BFCL V3 multi-turn blog, UC Berkeley Gorilla project, 19 Sep 2024 (updated 10 Dec 2024), https://gorilla.cs.berkeley.edu/blogs/13_bfcl_v3_multi_turn.html [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the page notes that the composite category's leaderboard composition is outdated and points to the V4 blog).

C53. BFCL V4 (17 July 2025) moved to "holistic agentic evaluation": web search, memory and format sensitivity. The overall-score weighting is described inconsistently between the blog and the leaderboard page.
  - Details:
    - Web search: 100 human-crafted multi-hop questions. The tools are DuckDuckGo search and `fetch_url_content`; each fetch has a random chance of one of six errors (503, 429, 403, ConnectTimeout, ReadTimeout, ConnectionError). A later section of the same post describes a different, deterministic failure scheme, and its composition table lists "Web Search (200)". Only the answer field is scored, by exact match after normalization.
    - Format sensitivity:
      - 26 prompt variations on 200 V2 entries, across 39 models.
      - Python and JSON return formats beat XML, especially for small models.
      - Requiring tool-call tags causes significant drops for some small models (for example Llama-3.1-8B-Instruct).
      - The post's text and figure caption disagree on the ranking of function-doc formats.
    - Scoring: the V4 blog weights the overall score as agentic 40%, multi-turn 30%, live 10%, non-live 10% and hallucination 10%. The leaderboard page (last updated 2026-04-12, `bfcl-eval==2025.12.17`) calls Overall an unweighted average of sub-categories.
    - Modes: FC means native tool calling; Prompt means text-generation workarounds.
    - The ICML 2025 paper (PMLR 267:48371–48392) says state-of-the-art models excel at single-turn calls, while memory, dynamic decision-making and long-horizon reasoning remain open challenges.
  - Source: BFCL V4 Part 1: Web Search, UC Berkeley Gorilla project, 17 Jul 2025, https://gorilla.cs.berkeley.edu/blogs/15_bfcl_v4_web_search.html [type: other]; BFCL V4 Part 3: Format Sensitivity, UC Berkeley Gorilla project, 17 Jul 2025 (updated 20 Jul 2025), https://gorilla.cs.berkeley.edu/blogs/17_bfcl_v4_prompt_variation.html [type: other]; Berkeley Function Calling Leaderboard, UC Berkeley, last updated 12 Apr 2026, https://gorilla.cs.berkeley.edu/leaderboard.html [type: other]; The Berkeley Function Calling Leaderboard (BFCL): From Tool Use to Agentic Evaluation of Large Language Models, Patil et al., ICML 2025, https://proceedings.mlr.press/v267/patil25a.html [type: paper]
  - Confidence: medium (because of the weighting conflict and the post's internal inconsistencies). Volatile: yes. Relevance: core.
  - Verified: corrected: the paper says models "excel at" single-turn calls, not that the problem is "largely solved"; the injected errors apply to fetches and include ConnectionError; added the post's internal inconsistencies (100 vs 200 web-search entries, two failure schemes, doc-format ranking).

C54. Anthropic's tool-design guidance (11 September 2025) says to design tools around agent workflows rather than wrapping API endpoints, and to keep their outputs high-signal and token-efficient.
  - Details:
    - Consolidate: `schedule_event` instead of `list_users` + `list_events` + `create_event`; `search_logs` instead of `read_logs`; `get_customer_context` instead of separate customer, transaction and note lookups.
    - Namespace by service and resource (`asana_search`, `asana_projects_search`), and test whether a prefix or a suffix works better (the post says the choice had non-trivial, model-dependent effects).
    - Return readable, meaningful fields instead of UUIDs or mime types; the post says resolving UUIDs to meaningful names improves retrieval precision by reducing hallucinations (no figures given).
    - Offer a `response_format` choice of concise or detailed. In a Slack example the detailed answer took 206 tokens and the concise one 72.
    - Paginate, filter and truncate with sensible defaults. Claude Code caps tool responses at 25,000 tokens by default.
    - Write actionable error messages and unambiguous parameter names (`user_id`, not `user`).
    - Evaluate on realistic multi-call tasks and check results on a held-out set.
    - Reported anecdotes: improving the web-search tool description steered Claude away from needlessly appending "2025" to queries; Claude 3.5 Sonnet's state-of-the-art SWE-bench Verified score followed precise refinements to tool descriptions.
  - Source: Writing effective tools for agents — with agents, Anthropic, 11 Sep 2025, https://www.anthropic.com/engineering/writing-tools-for-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the post says the description change "steered" Claude in the right direction, not that the behaviour stopped; the hallucination benefit is qualitative; added the `get_customer_context` example.

C55. Anthropic and OpenAI agree that the tool description matters most, and both publish concrete rules for writing descriptions.
  - Details:
    - Anthropic:
      - Detailed descriptions are by far the most important factor.
      - Write at least 3 to 4 sentences covering what the tool does, when to use it and when not to, what each parameter means, and its caveats.
      - Fold related operations into one tool with an `action` parameter instead of separate `create_pr`, `review_pr` and `merge_pr` tools.
      - Namespace names (`github_list_prs`).
      - Ask for a short explanation parameter rather than "reasoning", which can trigger a `reasoning_extraction` refusal.
    - OpenAI:
      - The "intern test": could a person use the function given only what the model sees?
      - Use enums and object structure so invalid states cannot be expressed.
      - Do not ask the model for arguments your code already knows.
      - Merge functions that are always called in sequence.
      - Keep fewer than 20 functions.
  - Source: Define tools, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools [type: docs]; Function calling, OpenAI, undated, https://developers.openai.com/api/docs/guides/function-calling [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (OpenAI's example of an argument not to ask for is a parameterless `submit_refund()` when the order is already known).

C56. SWE-agent showed that the "agent-computer interface", meaning the tool commands and the shape of their outputs, strongly affects agent performance.
  - Details:
    - Paper: arXiv 2405.15793 (May 2024; v3 Nov 2024). Author-reported: SWE-bench pass@1 12.5% and HumanEvalFix 87.7%, state of the art at the time.
    - Design choices:
      - an edit command with a linter that rejects syntactically invalid edits;
      - a file viewer that shows 100 lines per turn, which worked best;
      - directory search that lists only the names of matching files, because more context confused the model;
      - an explicit message when a command succeeds with no output.
    - The project is now in maintenance-only mode and points users to mini-swe-agent.
  - Source: SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering, SWE-agent team, 6 May 2024, https://arxiv.org/abs/2405.15793 [type: paper]; ACI background page, SWE-agent project, undated, https://swe-agent.com/latest/background/aci/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (first author John Yang; v3 11 Nov 2024; the GitHub README says mini-swe-agent has superseded it).

C57. MCP (spec version 2026-07-28) defines a portable tool format and two kinds of error: protocol errors, and tool execution errors that should go back to the model so it can correct itself.
  - Details:
    - Tool fields: `name`, `title`, `description`, `icons`, `inputSchema`, `outputSchema`, `annotations` (plus `_meta` in the schema reference).
      - `inputSchema` defaults to JSON Schema 2020-12 and must not be null; the schema reference requires `type: "object"` at the root. For a tool with no arguments, the recommended schema is `{"type":"object","additionalProperties":false}`.
      - If `outputSchema` is given, `structuredContent` must conform to it. This is unrelated to LLM structured outputs.
      - `annotations` must be treated as untrusted unless the server is trusted (fields listed in V1).
    - Names (SHOULD-level guidance, not MUST): 1 to 128 characters, case-sensitive, using only A–Z, a–z, 0–9, `_`, `-` and `.`, unique within a server. Clients should prefix a server identifier when names from different servers collide.
    - `tools/list` is paginated and cacheable (`ttlMs`, `cacheScope`).
    - Result content types: text, image, audio, `resource_link` and embedded resources.
    - Errors:
      - Protocol errors are JSON-RPC errors, for example -32602 for an unknown tool.
      - Tool execution errors use `isError: true` and cover API failures, invalid inputs and business-rule failures. Clients SHOULD pass them to the model.
    - State across calls uses explicit handles passed as tool arguments.
    - Servers must validate inputs, implement access controls, rate-limit and sanitize outputs.
  - Source: MCP specification 2026-07-28, Tools, Model Context Protocol project, 28 Jul 2026, https://modelcontextprotocol.io/specification/2026-07-28/server/tools [type: spec]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the naming rules are SHOULD-level recommendations, not requirements; added the root `type: "object"` rule and `_meta` from https://modelcontextprotocol.io/specification/2026-07-28/schema.

C58. MCP 2026-07-28 made the protocol stateless and changed how servers ask clients for extra input mid-call.
  - Details:
    - Removed:
      - protocol-level sessions and the `Mcp-Session-Id` header;
      - the `initialize` handshake: each request now carries its protocol version and capabilities in `_meta`.
    - Added:
      - `server/discover`.
      - `subscriptions/listen` for change notifications.
      - Multi Round-Trip Requests: a server returns `resultType: "input_required"` with `inputRequests`, and the client retries with `inputResponses` and `requestState`. This replaces server-initiated requests such as elicitation, sampling and roots listing.
      - A required `resultType` on every result.
      - `x-mcp-header`, which mirrors tool parameters into `Mcp-Param-*` HTTP headers.
      - Required `ttlMs`/`cacheScope` on list results (and on `resources/read`).
    - Changed:
      - Tasks moved into an extension.
      - Tools should be returned in a deterministic order.
      - Schemas may use any JSON Schema 2020-12 keyword.
    - Deprecated: Roots, Sampling and Logging.
  - Source: Key Changes (2026-07-28 changelog), Model Context Protocol project, 28 Jul 2026, https://modelcontextprotocol.io/specification/2026-07-28/changelog [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the changelog also removes `ping` and SSE stream resumability).

C59. Research lineage, part 1: ReAct (2022) established the loop of interleaved reasoning and tool actions, and Toolformer (2023) showed a model can teach itself when to call tools.
  - Details:
    - ReAct: arXiv 2210.03629, ICLR camera-ready. It interleaves reasoning traces with actions such as Wikipedia API calls. It improved absolute success by 34% on ALFWorld and 10% on WebShop over imitation and RL baselines, using 1 or 2 in-context examples.
    - Toolformer: arXiv 2302.04761, 9 Feb 2023, Meta AI Research (with Universitat Pompeu Fabra).
      - Base model: GPT-J with 6.7B parameters.
      - The model samples candidate calls to a calculator, a QA system, Wikipedia search, a translator and a calendar, executes them, and keeps only calls whose results lower the loss on the following tokens by at least a threshold τf (compared with making no call or getting no result). It is then fine-tuned on the kept calls.
      - Calls are written inline as `[QA("...") → answer]`.
      - It beat OPT (66B) and GPT-3 (175B) on some zero-shot tasks, for example math with the calculator.
  - Source: ReAct: Synergizing Reasoning and Acting in Language Models, Yao et al., 6 Oct 2022, https://arxiv.org/abs/2210.03629 [type: paper]; Toolformer: Language Models Can Teach Themselves to Use Tools, Schick et al. (Meta AI Research), 9 Feb 2023, https://arxiv.org/abs/2302.04761 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (Toolformer details checked in the paper PDF, https://arxiv.org/pdf/2302.04761; ReAct v3 10 Mar 2023).

C60. Research lineage, part 2: Gorilla, ToolLLM and APIGen built the datasets and benchmarks that taught open models function calling.
  - Details:
    - Gorilla (arXiv 2305.15334, May 2023):
      - A fine-tuned LLaMA-based model for writing API calls, evaluated on APIBench (HuggingFace, TorchHub and TensorHub APIs).
      - It used retrieval to adapt to documentation changes.
      - Its authors report it beat GPT-4 at writing API calls and hallucinated less.
      - The same group later built BFCL.
    - ToolLLM (arXiv 2307.16789, Jul 2023):
      - ToolBench: 16,464 REST APIs in 49 RapidAPI categories.
      - It added DFSDT, a depth-first tree search over reasoning paths; ToolEval; and a neural API retriever.
      - Its ToolLLaMA model was comparable to ChatGPT.
    - APIGen (arXiv 2406.18518, Jun 2024, Salesforce):
      - Synthetic function-calling data with three verification stages: format check, real execution and a semantic check.
      - 3,673 APIs in 21 categories, released as 60,000 entries (`xlam-function-calling-60k`).
      - Author-reported: its 7B model was state of the art on BFCL at the time, and its 1B model beat GPT-3.5-Turbo and Claude-3 Haiku.
  - Source: Gorilla: Large Language Model Connected with Massive APIs, Gorilla authors (UC Berkeley), 24 May 2023, https://arxiv.org/abs/2305.15334 [type: paper]; ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs, ToolLLM authors, 31 Jul 2023, https://arxiv.org/abs/2307.16789 [type: paper]; APIGen: Automated Pipeline for Generating Verifiable and Diverse Function-Calling Datasets, Salesforce authors, 26 Jun 2024, https://arxiv.org/abs/2406.18518 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (first authors: Shishir G. Patil, Yujia Qin, Zuxin Liu; the Salesforce attribution is confirmed by the dataset card, https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k, which lists Salesforce AI Research; BFCL paper first author is also Patil).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified |
|---|---|---|---|---|---|---|---|
| XGrammar | https://github.com/mlc-ai/xgrammar | Constrained-decoding engine for JSON, regex and context-free grammars | Version number not shown on the repo page; XGrammar-2 announced 2026-05 (blog dated 4 May 2026) | Apache-2.0 | about 2.0k (16 Nov 2026) | The repo says it is the default backend for most engines, including vLLM, SGLang, TensorRT-LLM and MLC-LLM. Structural Tags target tool-calling formats. | confirmed; repo news dates: SGLang and MLC-LLM 2024/11, vLLM 2024/12, TensorRT-LLM 2025/01, XGrammar-2 2026/05 |
| llguidance | https://github.com/guidance-ai/llguidance | Earley-parser constrained decoding; Lark-like grammars and JSON Schema | Declared v1.0.0 on 2025-06-23; newer releases not shown on the page | MIT | 912 (16 Nov 2026) | Its README credits it with powering OpenAI Structured Outputs (JSON Schema only, shipped 2025-05-20); integrated in vLLM, SGLang, llama.cpp and Chromium. | confirmed |
| Outlines | https://github.com/dottxt-ai/outlines | Structured-output library (choices, regex, JSON Schema/Pydantic, grammars) by .txt | Not shown on the page | Apache-2.0 | about 16.0k (16 Nov 2026) | Built on the FSM-index technique of arXiv 2307.09702. | confirmed |
| vLLM | https://docs.vllm.ai (repo not opened) | Inference server with an OpenAI-compatible API, tool-call parsers and structured outputs | Not checked; docs mention `guided_*` fields removed in v0.12.0 and lm-format-enforcer deprecated from v0.33.0 (opt-in in v0.34.0, removal planned in v0.35.0) | not checked | not checked | Flags: `--enable-auto-tool-choice`, `--tool-call-parser`, `--tool-strict-level`. | confirmed (docs only; repo metadata still not checked) |
| SGLang | https://docs.sglang.io (repo not opened) | Inference server with `--tool-call-parser` and EBNF-constrained `tool_choice` | not checked | not checked | not checked | Default grammar backend is xgrammar. | confirmed (docs only) |
| Hugging Face transformers (chat templates) | https://huggingface.co/docs/transformers/main/en/chat_extras | `apply_chat_template(tools=...)`, `get_json_schema`, `parse_response` | not checked | not checked | not checked | `tool_calls` arguments are dicts, not JSON strings. | confirmed |
| Berkeley Function Calling Leaderboard (Gorilla) | https://gorilla.cs.berkeley.edu/leaderboard.html | Function-calling benchmark and leaderboard (V1–V4) | Leaderboard last updated 2026-04-12; `bfcl-eval==2025.12.17` | not checked | not checked | Overall-score weighting is described inconsistently (see C53). | confirmed |
| SWE-agent | https://swe-agent.com ; https://github.com/SWE-agent/SWE-agent | Coding agent that introduced the "agent-computer interface" idea | Maintenance-only; the project recommends mini-swe-agent; no release shown on the repo page | MIT | 20.8k (16 Nov 2026) | ACI design lessons (C56). README: built and maintained by researchers from Princeton University and Stanford University. | confirmed (license, stars and affiliation added from the README) |
| K2-Vendor-Verifier | https://github.com/MoonshotAI/K2-Vendor-Verifier | Checks tool-call trigger and schema accuracy of Kimi K2 providers against the official API | Results dated 2025-11-15; a K2.5 testing note but no K2.5 results | not stated on the page | 601 (16 Nov 2026) | Shows variance in serving open-weight tool calling (C49). | confirmed (stars added) |
| Model Context Protocol specification | https://modelcontextprotocol.io/specification/2026-07-28 | Open protocol for exposing tools, resources and prompts to models | 2026-07-28 (previous revision 2025-11-25) | not checked | not applicable | Stateless revision; see C57–C58. | confirmed |
| xlam-function-calling-60k (dataset) | https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k | 60,000 verified synthetic function-calling examples | June 2024 | cc-by-4.0 | not applicable | Training data behind the xLAM models; gated (log in and accept conditions). | confirmed (page now opened: owner Salesforce AI Research) |

## Case studies

**1. Moonshot AI: K2 Vendor Verifier (the same model's tool calling across inference providers)**
- What it does: compares third-party API endpoints serving Kimi K2 with Moonshot's official API on whether the model triggers tool calls when it should, and whether the calls pass schema validation.
- Architecture (as described): about 4,000 requests, half of them released. Metrics are `tool_call_f1` (agreement on finishing with `tool_calls`) and `schema_accuracy`.
- Reported numbers (vendor-reported, tested 2025-11-15):
  - K2-thinking: 100% schema accuracy for the official API, Moonshot Turbo and Fireworks; vLLM 87.22%; Together 84.63%; Chutes 83.05%.
  - K2-0905: official, DeepInfra, Fireworks and Groq 100%; vLLM 76.00%; SGLang 73.13%; Together 71.96%.
  - Acceptable trigger similarity was set at 73% or more for K2-thinking and 80% or more for K2-0905.
- Lessons and failures: providers chosen for price and latency differed in tool-call accuracy. Moonshot's fixes were recent engine versions, tool-call ids in the `functions.func_name:idx` form, and guided decoding to enforce schemas, because the model does not enforce them by itself.
- Date: results 2025-11-15. URL: https://github.com/MoonshotAI/K2-Vendor-Verifier
- Verified: confirmed.

**2. Anthropic: tool search and programmatic tool calling in Claude's API (and in Claude for Excel)**
- What it does: lets agents with large tool catalogs, typically many MCP servers, load only the tools they need, and lets Claude handle fan-out work in code.
- Architecture:
  - Catalog: deferred tool definitions (`defer_loading`) plus a server-side regex or BM25 search tool that returns `tool_reference` blocks.
  - Code: a Python sandbox (`code_execution_20260120`) in which opted-in tools are async functions. Results of those calls stay out of Claude's context.
  - Approvals and checks stay in the application: `allowed_callers` is guidance only.
- Evaluation and numbers (company-reported):
  - Tool search on MCP evaluations: Opus 4 went from 49% to 74% and Opus 4.5 from 79.5% to 88.1%, with about 85% fewer definition tokens.
  - Programmatic calling: 37% fewer tokens on complex research tasks; about 38% fewer billed input tokens on a 75-tool project-management benchmark; no gain and about 8% more cost on τ²-bench; typical 20% to 40% savings in production traffic with 10 to 49 tools.
  - Claude for Excel uses programmatic tool calling to read and modify spreadsheets of thousands of rows.
- Lessons: programmatic calling pays off for parallel, filtering and aggregation work and not for sequential single calls. Keep the 3 to 5 hottest tools loaded.
- Date: 24 Nov 2025 (launch); docs read 16 Nov 2026. URLs: https://www.anthropic.com/engineering/advanced-tool-use ; https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling
- Verified: confirmed (the Claude for Excel statement is in the launch post).

**3. Anthropic: tool-description engineering for Claude Code, web search and MCP servers**
- What it does: Anthropic's internal practice for designing the tools its own agents use.
- Architecture: tools prototyped as local MCP servers (or Desktop extensions); evaluation tasks that may need dozens of calls; Claude Code used to analyse transcripts and refactor tools; held-out test sets.
- Reported results (company-reported, mostly without exact figures):
  - Charts in the post show Claude-optimized Slack and Asana MCP servers doing better than human-written versions on held-out tests; the text gives no figures.
  - Refining tool descriptions helped Claude 3.5 Sonnet reach state of the art on SWE-bench Verified.
  - Improving the web search tool's description steered Claude away from needlessly appending "2025" to queries.
- Guardrails: Claude Code truncates tool responses at 25,000 tokens by default. A `response_format` parameter (concise or detailed; 72 against 206 tokens in a Slack example) saves context.
- Lessons: tool wording and output shape behave like prompts; resolving UUIDs to readable names reduced hallucinations.
- Date: 11 Sep 2025. URL: https://www.anthropic.com/engineering/writing-tools-for-agents
- Verified: corrected: "stopped" the 2025 behaviour softened to "steered" (the post's word); the Slack/Asana comparison is chart-only.

**4. Cloudflare: Code Mode for MCP tools**
- What it does: instead of handing an agent every MCP tool, Cloudflare's Agents SDK converts MCP schemas into a TypeScript API with doc comments and gives the model a single "run code" tool.
- Architecture: each generated snippet runs in a fresh V8 isolate created through the Worker Loader API, with no general internet access (`fetch()` and `connect()` throw). MCP calls go through environment bindings relayed to a supervisor that holds the credentials, so API keys never reach the generated code. Results come back through `console.log()`.
- Evaluation and numbers: none published; the claims are qualitative. Isolates start in "a handful of milliseconds" and use a few MB of memory (a general description of the platform, not a measurement in this post).
- Lessons: chaining calls in code keeps intermediate results out of the model's context. Cloudflare argues that models write real code better than synthetic tool-call formats.
- Date: 26 Sep 2025 (authors Kenton Varda and Sunil Pai). URL: https://blog.cloudflare.com/code-mode/
- Verified: confirmed (the post notes the Worker Loader API was in closed beta for production use).

**5. Anthropic: "Code execution with MCP" pattern (Google Drive to Salesforce example)**
- What it does: exposes MCP servers to the agent as a file tree of code modules (for example `./servers/google-drive/getDocument.ts`) that it reads only when needed, plus a `search_tools` tool with adjustable detail.
- Architecture: a sandboxed execution environment; intermediate data such as a meeting transcript stays in the sandbox; optional tokenization of personal data so the model never sees raw values; agents can save reusable functions as "skills".
- Reported number (company-reported, illustrative): about 150,000 tokens down to about 2,000 (98.7%) for one workflow.
- Lessons and failures: the token savings come with sandbox security, resource limits and monitoring overhead.
- Date: 4 Nov 2025. URL: https://www.anthropic.com/engineering/code-execution-with-mcp
- Verified: confirmed (the post does not explain how the 150,000 baseline was measured).

**6. SWE-agent (Princeton/Stanford research system): designing the agent-computer interface**
- What it does: an agent that resolves GitHub issues through custom shell-like commands.
- Architecture: a file viewer showing 100 lines per turn; an edit command guarded by a linter that rejects syntactically invalid edits; search that lists only matching filenames; an explicit message for successful commands with no output.
- Evaluation: SWE-bench and HumanEvalFix. Author-reported pass@1 of 12.5% on SWE-bench and 87.7% on HumanEvalFix (May 2024).
- Lessons: concise, structured feedback and guardrails inside the tools themselves improve agents. Showing more context per search result confused the model.
- Date: 2024 (paper v3 Nov 2024); the project is now maintenance-only. URLs: https://arxiv.org/abs/2405.15793 ; https://swe-agent.com/latest/background/aci/
- Verified: confirmed (the Princeton/Stanford affiliation is stated in the GitHub README, https://github.com/SWE-agent/SWE-agent).

## Interview questions

1. **Walk me through, message by message, what happens when a user asks a support agent "Where is order 123?" and the agent has a `get_order` tool.** (easy)
   - The request carries the tool definition: name, description and JSON Schema.
   - The model returns a call and stops: on Anthropic a `tool_use` block with `id`, `name` and `input` and `stop_reason: "tool_use"`; on OpenAI Responses a `function_call` item whose `call_id` and `arguments` are a JSON string.
   - The application parses and validates the call, including authorization (is order 123 this customer's?), runs it, and returns `tool_result` or `function_call_output` with the same id.
   - The model then answers in text. Handle zero, one or many calls, and cap the number of loop iterations.

2. **Your agent has 150 tools from six MCP servers. It is expensive and often picks the wrong tool. What do you do?** (medium)
   - Measure the definition tokens plus the hidden tool prompt (C4, C5).
   - Merge and namespace tools (C54, C55).
   - Turn on tool search with deferred loading while keeping the 3 to 5 hottest tools loaded (C27, C15), or narrow the set per state with `allowed_tools`.
   - Keep the tool order stable and cache the prefix (C31).
   - Use programmatic calling for fan-out work (C29, C30).
   - Re-run a selection eval with BFCL-style multiple and irrelevance cases (C50, C51) before and after.

3. **What does strict mode guarantee, how is it implemented, and what can still go wrong?** (medium)
   - The schema is compiled into a grammar, and tokens that would break it are masked at every step (C13, C24, C38).
   - It guarantees valid JSON, the schema and a valid tool name. It does not guarantee the right tool, correct values or business rules.
   - It can still fail through refusals or a `max_tokens` cutoff; the vendor's schema subset (C11, C12, C25) may not support your schema; the first request pays compile latency.
   - There are parallel-call caveats on older OpenAI models.

4. **Design the tools for the food-delivery support agent: order lookup, refunds within policy, escalation to a person.** (medium)
   - `get_order(order_id)` scoped server-side to the authenticated customer; never trust a customer id supplied by the model.
   - `issue_refund(order_id, item_ids, reason_code enum, amount_cents integer)`, with the policy enforced inside the tool, an idempotency key, and actionable errors (for example "exceeds policy cap of 20 dollars; offer escalation").
   - `escalate_to_human(summary, priority enum)`.
   - Strict schemas, concise outputs, and human approval for refunds above a threshold. If the tools are exposed over MCP, annotate the refund tool as destructive and non-idempotent (V1), but enforce approval in your own code because annotations are hints.
   - Log every call and evaluate on realistic multi-turn tasks, measuring consistency across repeated runs (pass^k, V4).

5. **When would you disable parallel tool calls, and how must parallel results be returned?** (medium)
   - Disable them for dependent or side-effecting actions, for strict-mode limits on older or fine-tuned OpenAI models, and for models known to duplicate calls (C9).
   - Anthropic: `disable_parallel_tool_use` inside `tool_choice` (C21). OpenAI: `parallel_tool_calls: false`.
   - Return all results together: one user message for Anthropic, one `Content` object for Gemini (C36), and one output per `call_id` for OpenAI. On Anthropic, a call you chose not to run still gets an `is_error` result (V10).
   - Do not interleave results with calls; on Gemini 3 that gives a 400.

6. **You self-host an open-weight model with vLLM and about 10% of tool calls fail to parse. How do you debug it?** (hard)
   - Check `--enable-auto-tool-choice`, the right `--tool-call-parser` and the chat template (C44, C47, C48).
   - `auto` mode is not constrained: set `strict: true` or raise `--tool-strict-level`, or use `required` where it fits.
   - Upgrade the engine, and check tool-call id formats in the history (C49).
   - Look for stop sequences or `max_tokens` cutting arguments (C46), and for reasoning-parser interplay.
   - Measure trigger F1 and schema accuracy against a reference deployment (C49), and add validate, repair and retry.

7. **Explain programmatic tool calling. When would you use it instead of direct calls, and what are the risks?** (hard)
   - The model writes code (Python in Anthropic's sandbox, JavaScript in OpenAI's V8 isolate) that calls the tools; intermediate results stay out of the model's context (C16, C29).
   - It wins on fan-out and large-result workloads: reported savings of 37% and 20% to 40% (C28, C30). It loses on sequential single calls: τ²-bench cost rose about 8%.
   - Risks: sandbox security, code injection through tool outputs, `allowed_callers` not being a security boundary, harder approvals and observability, and incompatibilities with strict and forced calls.
   - Keep writes and refunds as direct calls with approval.

8. **What does BFCL measure, and how would you use it to choose a model for your agent?** (medium)
   - V1: AST checks for simple, multiple, parallel and relevance cases (C50). V2: live user data (C51). V3: multi-turn, state-based grading (C52). V4: web search, memory and format sensitivity (C53).
   - It distinguishes FC (native tool calling) from Prompt mode.
   - Limits: generic APIs rather than yours, weighting that has changed, and contamination risk.
   - Complement it with τ-bench/τ²-bench-style tool-agent-user simulations (V4, V5) and an eval built from your own tools and traces.

9. **Why must you send back reasoning items or thought signatures with tool results?** (medium)
   - OpenAI requires reasoning items to be returned alongside tool outputs (C10).
   - Gemini 3 rejects requests with missing signatures (400), and only the first parallel call carries one (C36).
   - Harmony keeps the chain of thought during the tool loop and drops it after the final answer (C6).
   - The model's plan has to carry over between calls, so do not edit or merge signed parts. Stateful APIs (`previous_response_id`, stored interactions) handle this for you.

10. **Compare `tool_choice` auto, any or required, a specific tool, and none. When should you force a call?** (easy)
    - Use forcing for extraction-style steps.
    - Forced calls skip thinking and prefill the turn, so no explanation appears (C19).
    - The newest Claude models reject forcing; use `auto` with `strict` or structured outputs instead (C20).
    - OpenAI's `allowed_tools` narrows the choice without breaking the cache (C9).

## Common misconceptions

- **Mistake:** "The model calls the API." **Correction:** The model only emits a structured request. Your code, or the provider for hosted server tools, runs it, so authorization and validation live in your code. **Source:** Anthropic, Tool use with Claude (https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview); Hugging Face, Tool use (https://huggingface.co/docs/transformers/main/en/chat_extras).
- **Mistake:** "With strict mode or structured outputs the tool calls are correct." **Correction:** Strict mode guarantees the schema and the tool name, not the right tool, the right values or business rules. Refusals and `max_tokens` cutoffs can still break output. vLLM's docs say constrained calls always parse but may still be poor. **Source:** OpenAI, Introducing Structured Outputs (https://openai.com/index/introducing-structured-outputs-in-the-api/); vLLM Tool Calling (https://docs.vllm.ai/en/latest/features/tool_calling.html).
- **Mistake:** "Constrained decoding always degrades quality" (or the opposite, "it is free"). **Correction:** The evidence is mixed. Format restrictions reduced reasoning in "Let Me Speak Freely?", while JSONSchemaBench found constrained decoding slightly improved GSM8K (80.1% unconstrained against 81.6% to 83.8% across four engines). Speed depends on the engine: Guidance halved generation time on one dataset while Outlines and llama.cpp grammars were slower than unconstrained generation there. Engines differ greatly in schema coverage, and the first request pays compile latency. Let the model reason before the constrained call. **Source:** arXiv 2408.02442; arXiv 2501.10868.
- **Mistake:** "Tool definitions are a one-off setup cost." **Correction:** They are resent and billed as input on every request, plus a hidden tool prompt of 286 to 675 tokens on Claude with `tool_choice` auto or none (up to 804 when forcing a tool on Opus 4.7). Changing them invalidates the entire prompt cache, because tools come first in the prefix. **Source:** Anthropic overview and prompt-caching pages (https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching); OpenAI Function calling (https://developers.openai.com/api/docs/guides/function-calling).
- **Mistake:** "More tools make a more capable agent." **Correction:** Selection accuracy drops as the catalog grows. Anthropic cites degradation beyond 30 to 50 tools, OpenAI suggests fewer than 20, and Google 10 to 20 active at most. Merge tools, namespace them, or use tool search. **Source:** Anthropic Tool search tool (https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool); OpenAI Function calling; Gemini Function calling (https://aistudio.google.com/docs/function-calling).
- **Mistake:** "Tool arguments arrive as a parsed object you can pass straight to your function." **Correction:** OpenAI returns `arguments` as a JSON string that may be invalid, so parse and validate it. Hugging Face templates expect a dict instead, and mixing the two up causes errors. Fine-grained streaming can deliver partial JSON. **Source:** OpenAI Chat Completions reference; Hugging Face Tool use; Anthropic Fine-grained tool streaming.
- **Mistake:** "Send each tool result back as soon as it is ready, in its own message." **Correction:** Anthropic needs all results of a parallel batch in one user message, and separate messages teach the model to stop calling in parallel. Gemini needs all `functionResponse` parts together, and interleaving gives a 400 on Gemini 3. **Source:** Anthropic Parallel tool use; Vertex AI Thought signatures.
- **Mistake:** "Drop the model's reasoning from the history to save tokens during tool loops." **Correction:** OpenAI requires reasoning items to be passed back with tool outputs, Gemini 3 returns 400 without thought signatures, and harmony keeps the chain of thought until the final answer. **Source:** OpenAI Function calling; Vertex AI Thought signatures; OpenAI harmony format.
- **Mistake:** "Force the tool with `tool_choice` and set temperature 0 for reliable calls." **Correction:** The newest Claude models reject forced `tool_choice` (400), Claude 4.7 and later models accept only the default sampling values, and API version 2026-10-21 removes `temperature`, `top_p` and `top_k` for every model. Use `auto` with `strict`, plus good descriptions. **Source:** Anthropic Define tools; Anthropic API versions (https://platform.claude.com/docs/en/api/versioning); Anthropic migration guide (https://platform.claude.com/docs/en/api/migration-2026-10-21).
- **Mistake:** "An open-weight model behaves the same wherever it is hosted." **Correction:** Serving details (chat template, parser, engine version, guided decoding, call-id format) change tool-call accuracy. Kimi K2's schema accuracy ranged from 100% to about 72% across providers. **Source:** K2-Vendor-Verifier (https://github.com/MoonshotAI/K2-Vendor-Verifier).
- **Mistake:** "Tool metadata such as MCP annotations or `allowed_callers` enforces safety." **Correction:** MCP says clients must treat annotations as untrusted unless the server is trusted (the schema calls every annotation a hint), and Anthropic says `allowed_callers` is not a security boundary. Enforce permissions and approvals in your own code. **Source:** MCP spec 2026-07-28 Tools and Schema; Anthropic Programmatic tool calling.
- **Mistake:** "Parallel calling is the main real-world pattern to optimize for." **Correction:** In BFCL V2's real user data, choosing among several functions (1,053 entries) far outnumbered parallel calls (16) and parallel-multiple calls (24). **Source:** BFCL V2 Live blog (https://gorilla.cs.berkeley.edu/blogs/12_bfcl_v2_live.html).

## What changed recently

- **OpenAI.** All of these make older Chat Completions-centric material out of date:
  - 11 Mar 2025: the Responses API launched with built-in web search, file search and computer use, plus the Agents SDK.
  - 7 Aug 2025: GPT-5 added custom tools with regex and context-free (Lark) grammars, and preambles. (`allowed_tools` exists today, but its launch date was not verified; see Dropped.)
  - Later: tool search with namespaces and `defer_loading` (gpt-5.4 and later); programmatic tool calling in JavaScript (on by default in the Agents API); strict-by-default schema normalization in Responses.
  - By Nov 2026: GPT-6 Astra, GPT-6.1 Sol and GPT-6.1 Terra require the Responses API for tool calling, and GPT-6 adds asynchronous tool calls (`async: true`, V3).
  - 26 Aug 2026: the Assistants API shut down. On 23 Oct 2026 many older models used in tool-calling examples (gpt-4.1-nano, o4-mini, gpt-4-0613) shut down; the gpt-5 snapshot follows on 11 Dec 2026 (V7).
- **Anthropic.**
  - Strict tool use and structured outputs (`output_config.format`) are now stable on all current models.
  - The advanced tool-use features launched 24 Nov 2025 (tool search, programmatic tool calling, `input_examples`) are now stable, and programmatic calling requires `code_execution_20260120` or later.
  - Forced `tool_choice` returns 400 on Opus 5.5, Sonnet 5.5 and the Fable/Mythos 5.1–5.2 models.
  - The hidden tool prompt shrank from about 500–675 tokens (4.5–4.7 generation) to 290 tokens on Opus 4.8 and 286 tokens on Opus 5, Haiku 5.5, Opus 5.5 and Sonnet 5.5 (Sonnet 5: 354).
  - API version 2026-10-21 removed sampling parameters.
  - `eager_input_streaming` replaced the fine-grained streaming beta header.
  - The computer and browser toolsets (`*_toolset_20260801`) became stable.
- **Google Gemini.**
  - Gemini 3 made thought signatures mandatory for function calling (400 if missing).
  - Added: the VALIDATED mode, which enforces required parameters from Gemini 3; streaming of function-call arguments; multimodal function responses; and combined built-in and custom tools (preview).
  - The docs now centre on a new Interactions API with `tool_choice` and step objects.
- **MCP.** Spec 2026-07-28 removed sessions and the initialize handshake and introduced multi round-trip requests. It also added `ttlMs`/`cacheScope` and deterministic tool ordering, and allows any JSON Schema 2020-12 keyword.
- **Constrained decoding.**
  - XGrammar became the default backend across the main engines (TensorRT-LLM in January 2025).
  - llguidance reached v1.0 on 23 Jun 2025.
  - XGrammar-2 (technical report arXiv 2601.04426, 7 Jan 2026; blog 4 May 2026) added Structural Tags, which constrain just the tool-call region.
  - vLLM added strict tool calling via structural tags (`--tool-strict-level`) and removed the `guided_*` parameters in v0.12.0.
- **Benchmarks.**
  - BFCL V4 (17 Jul 2025) added agentic web search, memory and format-sensitivity tests; the leaderboard was last updated 2026-04-12.
  - The BFCL paper appeared at ICML 2025.
  - The K2 Vendor Verifier (results 15 Nov 2025) made provider-level tool-call accuracy a visible issue.
- **Patterns.** Moving work from "model calls tools" to "model writes code that calls tools" became mainstream: Cloudflare Code Mode (Sep 2025), Anthropic's code execution with MCP (Nov 2025), and programmatic tool calling on both Anthropic and OpenAI.

## Open issues

- **Search budget.** The shared web-search limit for this workflow ran out partway through the research, and again early in verification. Everything in this file was checked by reading primary pages directly. Areas still not covered: Mistral and Qwen native tool formats, OpenAI's new Agents API, and BFCL V4's memory category.
- **OpenAI token overhead.** OpenAI does not publish the per-request token overhead of tool definitions.
- **OpenAI built-in tool names.** The exact type strings and current prices for code interpreter, computer use and image generation were not shown on the "Using tools" page. `code_interpreter` appears only as an eligible tool type in the programmatic tool calling guide.
- **BFCL scoring and scores.** The V4 blog gives 40/30/10/10/10 weights for the overall score, but the leaderboard page says the overall is an unweighted average. The current top-model scores were not in the fetched content.
- **BFCL memory category.** The memory-store designs (key-value store, vector store, recursive summarization) came only from a search-result summary and were not verified; the leaderboard page does not mention them.
- **MCP annotations.** Resolved by the verifier: the 2026-07-28 schema lists `title`, `readOnlyHint`, `destructiveHint`, `idempotentHint` and `openWorldHint` (V1).
- **Gemini.** The launch date of the Interactions API, and the Gemini model names seen in the docs (Gemini 4 Argon, Carbon, Hydrogen; 3.x), were not cross-checked against announcements. The AI Studio docs also contained inconsistent examples (different model names across languages).
- **Anthropic launch dates.** The dates when strict tool use and structured outputs were first released (beta) and became generally available were not captured; the docs only show them as stable now.
- **XGrammar-2 paper.** Resolved by the verifier: arXiv 2601.04426 (7 Jan 2026) describes TagDispatch and reports over 6x faster compilation (C41).
- **OpenAI `allowed_tools` origin.** When `allowed_tools` was introduced is not stated on any page read (see Dropped).
- **Repository metadata.** Latest versions, licenses and star counts for vLLM, SGLang, transformers and Gorilla/BFCL were not checked; SWE-agent and K2-Vendor-Verifier now have stars and (for SWE-agent) license.
- **Paper details.** For "Let Me Speak Freely?" only the abstract was read (models and tasks not confirmed). First authors are now given in the Verified lines of C45, C56, C59 and C60.
- **Paraphrase risk.** All page reads went through a summarizing fetch tool. Short quoted fragments were requested as verbatim quotes, but small paraphrase errors are possible.

## Verifier's additions

V1. MCP 2026-07-28 defines five tool annotations, all of them hints, with defaults that assume the worst about a tool's side effects.
  - Details: `ToolAnnotations` has `title`; `readOnlyHint` (default false; true means the tool does not modify its environment); `destructiveHint` (default true; meaningful only when `readOnlyHint` is false; false means the tool only adds); `idempotentHint` (default false; true means repeating a call with the same arguments has no further effect); and `openWorldHint` (default true; a web search tool is open-world, a memory tool is not). The schema says clients should never make tool-use decisions from annotations sent by untrusted servers. The `Tool` interface itself is `name`, optional `title`, `description`, `icons`, `inputSchema` (root must be `type: "object"`; any JSON Schema 2020-12 keyword allowed, including `oneOf`, `if`/`then`/`else` and `$ref`), optional `outputSchema`, `annotations` and `_meta`. The schema warns that type constraints inside `oneOf` branches are not enforced for the branch that does not match, so declare `properties` at the root. My example for the food-delivery agent: a refund tool would carry readOnlyHint false, destructiveHint true, idempotentHint false, and the application would still enforce approval itself.
  - Source: MCP specification 2026-07-28, Schema reference (Tool, ToolAnnotations), Model Context Protocol project, 28 Jul 2026, https://modelcontextprotocol.io/specification/2026-07-28/schema [type: spec]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (read the Tool and ToolAnnotations entries directly; the refund example is my illustration).

V2. MCP 2026-07-28 ties tool visibility to per-request authorization and recommends a human in the loop for tool calls.
  - Details: The set returned by `tools/list` may change over time but must not vary per connection or as a side effect of other requests; it may vary with the authorization on each request, for example listing only tools the caller's scopes permit. The spec says there should always be a human in the loop who can deny tool invocations, with UI that shows which tools are exposed, signals when they run and asks for confirmation. Clients should confirm sensitive operations, show tool inputs to the user before calling, validate results before passing them to the model, set timeouts and log tool use for audit. For state across calls, servers mint explicit handles, re-check the caller's authorization against the handle on every call, and return a tool execution error for expired handles so the model can recover.
  - Source: MCP specification 2026-07-28, Tools, Model Context Protocol project, 28 Jul 2026, https://modelcontextprotocol.io/specification/2026-07-28/server/tools [type: spec]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

V3. OpenAI's GPT-6 family adds asynchronous tool calls: the model can keep working while a slow tool runs.
  - Details: The GPT-6 model guide lists async tool calling: mark a function or custom tool `async: true`, then return its result whenever it is ready using the original `call_id`. Supported models can keep reasoning, call other tools or answer independent parts of the request in the meantime, and the application tracks the pending work. The guide does not say which models support it and points to a separate async tool-calling guide for compatibility. The same guide says tool calling on GPT-6 Astra, GPT-6.1 Sol and GPT-6.1 Terra requires the Responses API, and lists mid-turn steering (sending extra user instructions while the model works, over a WebSocket connection) and a `configuration_update` input item that changes reasoning effort mid-conversation without rewriting the cached prompt prefix.
  - Source: GPT-6 model guide ("latest model"), OpenAI, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/guides/latest-model [type: docs]
  - Confidence: medium (feature list read; the dedicated async guide was not opened). Volatile: yes. Relevance: useful.
  - Verified: confirmed (on the cited page).

V4. τ-bench introduced pass^k, a reliability metric for tool-using agents measured over repeated trials, and showed that early-2024 agents were far from consistent.
  - Details: τ-bench (Yao, Shinn, Razavi and Narasimhan; arXiv 2406.12045, 17 Jun 2024) evaluates tool-agent-user interaction in real-world domains: a language-model-simulated user talks to an agent that has domain-specific API tools and policy guidelines, and grading compares the database state at the end of the conversation with an annotated goal state (the same state-based idea as BFCL V3, C52). Its pass^k metric measures how reliably an agent behaves across multiple trials of the same task. Author-reported: state-of-the-art function-calling agents such as gpt-4o succeeded on under 50% of tasks, and pass^8 was under 25% in the retail domain. For a refund agent this is the number that matters: a policy that is followed on one run in four is not acceptable.
  - Source: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, Yao et al., 17 Jun 2024, https://arxiv.org/abs/2406.12045 [type: paper]
  - Confidence: high (abstract). Volatile: no. Relevance: core.
  - Verified: confirmed (the abstract page gives no formal definition of pass^k; the last sentence of Details is my interpretation).

V5. τ²-bench extends τ-bench to "dual control", where the simulated user also acts with tools on shared state.
  - Details: τ²-Bench (Barres, Dong, Ray, Si and Narasimhan; arXiv 2506.07982, 9 Jun 2025) adds a telecom domain modelled as a Dec-POMDP, in which both the agent and the user act on a shared, changing environment, as in technical support where the customer must perform steps. Tasks are generated compositionally from atomic parts, and the user simulator is constrained by tools and observable state. The authors report significant drops when agents move from no-user to dual-control settings, which they attribute to the difficulty of guiding users. Anthropic used τ²-bench (airline, retail, telecom) in its programmatic tool calling evaluation (C30), and OpenAI reported GPT-5's τ²-bench telecom score (C14).
  - Source: τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment, Barres et al., 9 Jun 2025, https://arxiv.org/abs/2506.07982 [type: paper]
  - Confidence: high (abstract). Volatile: no. Relevance: useful.
  - Verified: confirmed.

V6. Anthropic's SDKs ship a beta Tool Runner that runs the client-tool loop for you.
  - Details: Status: beta on every platform. It runs your tools when Claude calls them, handles the request and response cycle, manages conversation state, and adds type safety and validation. It is available in the Python, TypeScript, C#, Go, Java, PHP and Ruby SDKs (Python: the `@beta_tool` decorator with `client.beta.messages.tool_runner(...)`; TypeScript: `betaZodTool()` or `betaTool()` with `client.beta.messages.toolRunner(...)`). The docs say to use the manual loop instead when you need human-in-the-loop approval, custom logging or conditional execution, which matters for a refund flow.
  - Source: Tool runner (SDK), Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V7. Several OpenAI models that appear in tool-calling guides and benchmarks have been retired or are about to be.
  - Details: Per OpenAI's deprecations page: `gpt-4.1-nano` and `gpt-4.1-nano-2025-04-14`, `o4-mini` and `o4-mini-2025-04-16`, and `gpt-4-0613` shut down on 23 Oct 2026 (notice 22 Apr 2026; replacements gpt-5.6-luna, gpt-5.6-terra and gpt-5.6-sol). `gpt-5` and `gpt-5-2025-08-07` shut down on 11 Dec 2026 (notice 11 Jun 2026; replacement gpt-6.1-sol). The GPT-4o snapshots `gpt-4o-2024-08-06` and `gpt-4o-2024-11-20` shut down on 14 Jan 2027 (notice 14 Oct 2026; replacement gpt-6-luna). Earlier: `codex-mini-latest` on 12 Feb 2026 and the Assistants API on 26 Aug 2026.
  - Source: Deprecations, OpenAI, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/deprecations [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V8. Anthropic's tool search has a handful of operational rules that trip up first implementations.
  - Details: Both variants search tool names, descriptions, argument names and argument descriptions. Never return a `tool_result` for the search call's `srvtoolu_...` id (the API rejects it); pass the `server_tool_use` and `tool_search_tool_result` blocks back unchanged with the same `tools` array, and discovered tools stay usable in later turns without searching again. A search with no matches returns an empty `tool_references` array, not an error. Execution failures come back with HTTP 200 and error codes `invalid_tool_input`, `unavailable` or `too_many_requests`; deferring every tool is a 400. Claude Opus 4.1 and earlier do not support tool search, and on Amazon Bedrock it works only through InvokeModel, not the Converse API. Because the strict-mode grammar is built from the full tool list, deferring tools does not force a grammar recompile.
  - Source: Tool search tool, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V9. In vLLM, "strict" tool calling has levels, and a strict tool does not make its neighbours strict.
  - Details: Structural-tag constraints apply only when `VLLM_ENFORCE_STRICT_TOOL_CALLING` is true (the default), at least one tool sets `strict: true` or `--tool-strict-level` is raised, and the chosen parser supports structural tags. At level `function` only the envelope (the call markup and the function name) is constrained; `parameter` also pins every argument schema. A non-strict tool keeps unconstrained arguments even when another tool in the same request is strict. `tool_choice="required"` has been supported since vllm>=0.8.3, and without `--exclude-tools-when-tool-choice-none` the tool definitions stay in the prompt even when `tool_choice` is `none`.
  - Source: Tool Calling, vLLM project, undated, https://docs.vllm.ai/en/latest/features/tool_calling.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V10. Anthropic expects a result for every call in a parallel batch, including calls you decided not to run.
  - Details: The API does not prescribe an execution order: run independent read-only calls concurrently and calls with side effects or ordering needs one after another. Return one `tool_result` per `tool_use`, all in the next user message, with every result before any text. If you skip a call (for example because an earlier call in a sequential batch failed), still return a result for it with `is_error: true` and a short explanation. Computer-use and browser-use batch actions must run in order and stop at the first failure. If a call failed because its prerequisite had not finished, return the natural error and Claude reissues it next turn; the docs suggest a system-prompt line asking Claude to batch only independent calls.
  - Source: Parallel tool use, Anthropic, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

## Dropped or unverified claims

- **From C6 (sub-point): "OpenAI's hosted models use a similar internal syntax [to harmony]."** The researcher marked this as their own inference. No primary source supports it: OpenAI's function calling guide says only that definitions are injected into the system message in a syntax the model was trained on, without describing that syntax. Dropped as unverified.
- **From "What changed recently" (OpenAI): "7 Aug 2025: GPT-5 added ... `allowed_tools`."** `allowed_tools` is a current, verified option (C9), but its introduction date could not be tied to the GPT-5 launch: the GPT-5 developer post (7 Aug 2025) covers custom tools and preambles without mentioning it, the archived GPT-5 "new params and tools" cookbook does not mention it, and the function calling guide gives no date. With the search budget exhausted, the dating stays unverified and was removed from that bullet.
