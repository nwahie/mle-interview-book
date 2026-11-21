# Fact-check part 2: chapters/agentic-systems.qmd lines 766–1166 (17 Nov 2026)

checked 150 claims: 146 confirmed, 4 wrong or outdated, 0 unverifiable

All 146 confirmed facts are correct, but for 5 of them the cited source doesn't contain the fact (items 5–9), and 6 need a small precision fix (items 10–15).

## Problems, most serious first

1. L884 (Going deeper box): "DeepSeek's reasoning models return their reasoning separately and keep it across tool calls until the next user message." Outdated, and cited to Anthropic, OpenAI and Google docs, none a DeepSeek source.
   - Evidence: https://api-docs.deepseek.com/guides/thinking_mode (current models deepseek-flash and deepseek-v4-pro): if the request carries the tools parameter, "the reasoning_content of all previous turns should be passed back to the API and will be concatenated into the context"; it must be passed back in every later request, or the API returns a 400 error; its sample passes Turn 1's reasoning into Turn 2, a new user question. Only requests without tools ignore earlier reasoning.
   - Fix: "DeepSeek's thinking models return reasoning in a separate reasoning_content field. In a conversation that uses tools, you must send all earlier reasoning back on every request (the API returns a 400 error otherwise), and it stays in context." Add a bib entry for that page.

2. L922: "rate every tool's risk (low, medium, high), keep reads and writes in separate tools, and give each write tool a kill switch ... [@openai2025practical]". The guide supports only the risk ratings; it never mentions a kill switch, disabling a tool, or splitting reads from writes.
   - Evidence: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf, p. 26 ("Tool safeguards"): assign each tool a low, medium or high rating "based on factors like read-only vs. write access, reversibility, required account permissions, and financial impact", and use the rating to pause for checks or escalate to a person.
   - Fix: cite the guide for the risk tiers only; present the read/write split and the kill switch as the book's own advice, uncited.

3. L1094: a triage agent "that hands off to a refund agent, an FAQ agent and an account agent? OpenAI's customer-service demo is built exactly that way". The demo is an airline example with no account agent.
   - Evidence: https://github.com/openai/openai-cs-agents-demo (README): a Triage Agent routing to Flight Information, Booking & Cancellation, Seat & Special Services, FAQ, and Refunds and Compensation agents.
   - Fix: "OpenAI's customer-service demo has this shape: a triage agent that hands off to specialists (in its airline example: flight information, booking and cancellation, seats, FAQ, and refunds)."

4. L1068 (Going deeper box): "in coding-agent traces that vLLM's developers measured, more than 96% of input tokens were prefix-cache hits". Wrong attribution: the traces come from SemiAnalysis's AgentX benchmark; the vLLM post reports the figure as a property of that workload ("Prefix-cache hit rate above 96%"; elsewhere "theoretical cache hit rate of more than 96%").
   - Evidence: https://vllm.ai/blog/2026-09-08-vllm-agentx
   - Fix: "In SemiAnalysis's AgentX benchmark, built from real coding-agent traces, the prefix-cache hit rate is above 96% [@vllm2026agentx]."

Items 5–9: the fact is right, but the cited source doesn't contain it.

5. L836, "smolagents stops after 20 steps [@smolagents2026agents]": the "What are agents?" page never mentions a step limit. The default is at https://huggingface.co/docs/smolagents/reference/agents ("max_steps (int, default 20)") and in agents.py. Fix: cite the reference page.

6. L916, "Anthropic supports catalogs of up to 10,000 tools this way ... [@wu2025advanced]": the post confirms the 85% figure but gives no maximum. The limit is at https://platform.claude.com/docs/en/agents-and-tools/tool-search-tool ("Maximum deferred tools: 10,000 tools with defer_loading: true for each request"). Fix: cite that page for the 10,000.

7. L884 and L912, cited as @anthropic2026tooluse (the Tool use overview page), which doesn't state these facts:
   - "30 to 50 tools" is on the tool-search-tool page ("degrades once you exceed 30–50 available tools").
   - The forced tool_choice rules are on https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#forcing-tool-use (400 on Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1, Mythos 5.1; Opus 5 and Haiku 5.5 accept forcing).
   - The prefill rule is on the prompting best-practices page (@anthropic2026prompting): "Starting with Claude 4.6 models ... prefilled responses ... return a 400 error."
   - Related, L844: the advisory task budget is cited to the Effort page (@anthropic2026effort); it's documented at https://platform.claude.com/docs/en/build-with-claude/task-budgets.
   - Fix: add bib entries for these pages, or repoint the existing ones.

8. L934, "returns HTTP 409 after that [@doordash2026cancel]": the cited page says you can cancel only "until a Dasher has been assigned" but gives no status code. The Drive API reference (https://developer.doordash.com/en-US/api/drive/, Cancel Delivery) lists "409 Cancel is not allowed". Fix: cite the API reference.

9. L1112, "its prebuilt supervisor library is archived [@langchain2026langgraph]": true, but it's a different repository (langchain-ai/langgraph-supervisor-py, archived; its README recommends "the supervisor pattern directly via tools"). Fix: cite https://github.com/langchain-ai/langgraph-supervisor-py.

Items 10–15: precision fixes.

10. L967 and L978–980 (OpenAI rows of the price table): the prices are the short-context tier (up to 272K input tokens); above that, input, cache-read and cache-write prices double and output rises 1.5x (https://developers.openai.com/api/docs/pricing). The 12-hour cache lifetime is available only in the Responses API (https://developers.openai.com/api/docs/guides/prompt-caching). Fix: add "(prompts up to 272K tokens)" and "(12 hours in the Responses API)".

11. L844, "21 of 36 model-and-benchmark pairs": the paper's unit includes the agent scaffold ("in 21 of 36 model-agent-benchmark combinations, increased reasoning effort produces equal or lower accuracy", arXiv 2510.11977). Fix: "model, scaffold and benchmark combinations".

12. L1068, prefill/decode splitting "can hurt warm agent turns": the cited guide (https://vllm.ai/blog/2026-09-29-disaggregated-serving-guide) agrees "Every first token pays for the transfer" and that one-way splitting is wasteful for agent loops, but recommends splitting for "Chat or agent loops over a growing context" when the KV cache can move both ways. Fix: add "unless the KV cache can move back to prefill (bidirectional transfer)".

13. L1141, "the next is due on 30 March 2027": SEP-3398 (accepted 14 Oct 2026) gives that date "subject to confirmation in the transition calendar". Fix: add "subject to confirmation".

14. L884, the Interactions API "keeps them for you": holds in stateful mode (store: true); in stateless mode you resend the thought steps (https://aistudio.google.com/docs/thought-signatures). Fix: add "in its stateful mode".

15. Bib metadata (minor):
   - uber2026mcp: author Uday Kiran Medisetty, not "Uber Engineering".
   - srivastava2026gateway: exactly three authors; drop "and others".
   - harness post: page title says "long-running apps", H1 "long-running application development"; either works.
   - openai-agents-python v0.25.0 and claude-agent-sdk-python v0.2.184 released 17 Nov 2026 (Pacific); DEFAULT_MAX_TURNS = 10 and max_turns/max_budget_usd still default to None, so L836 holds; only the bib notes' version numbers are one release old.

## Could not verify
- ICLR 2026 venue for kapoor2026hal, laban2026lost, sinha2026illusion (OpenReview bot check; arXiv versions match).
- agentskills2026spec note "last modified 4 August 2026" (date not in the fetched text).
- Not re-checked (stable, low-risk): Lost in the Middle, CoALA, MemGPT, generative-agents scoring, Mem0's four operations, Zep's validity dates, MemoryBank, LangChain's write/select/compress/isolate, Breunig's failure types, GraphRAG community summaries, Adaptive-RAG, CRAG, IRCoT, CRITIC/Reflexion.

## Volatile claims confirmed today (line numbers)
836, 840, 844, 846, 884, 912, 916–918, 934, 942, 966–967, 974–980 and the 982 caption, 1036, 1040, 1053–1054, 1059, 1110, 1112, 1130–1139, 1141–1147, 1149 (CVE-2025-6514 correct but uncited), 1151, 1153, 1155, 1158–1163. The L840 Antigravity sentence is correct but uncited (the gemini-cli README supports it).
