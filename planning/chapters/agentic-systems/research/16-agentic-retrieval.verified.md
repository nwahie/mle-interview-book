# Agentic retrieval and data agents
Researched 16 November 2026. Fact-checked 16 November 2026: every claim, the repositories table and the case studies were checked against primary sources (papers, official docs, company posts, GitHub pages and the GitHub REST API, leaderboards). The verifier's web-search budget was also exhausted, so checks used direct fetches of the cited pages and of primary pages linked from them.

## What a candidate must know

Agentic retrieval means the model, not a fixed pipeline, controls retrieval. Classic RAG does one retrieve-then-read pass. An agent decides whether to retrieve at all, writes and rewrites queries, chooses a source (vector index, keyword search, web, SQL, an MCP server), judges what came back, and decides when it has enough. Expect to explain the main patterns and their costs:

- **Routing (adaptive retrieval).** Skip retrieval for easy questions, retrieve once for simple ones, and loop only for hard ones (Adaptive-RAG's complexity classifier, Self-RAG's learned retrieve token, Azure AI Search's reasoning-effort levels).
- **Correction.** Grade retrieved passages and fall back (rewrite the query, search elsewhere) when they are weak (CRAG; the LangGraph grade-and-rewrite loop). Always cap the loop: LangGraph's own backstop is a default recursion limit of about 10,000 super-steps, which is no practical cap.
- **Multi-hop and decomposition.** Interleave retrieval with reasoning (IRCoT, ReAct), split compound questions into parallel subqueries (Azure agentic retrieval), or fan out to parallel subagents (Anthropic's Research system, about 15 times the tokens of a chat).
- **Trained search policies.** Reinforcement learning with an outcome reward teaches a model when and how to search (Search-R1, Tongyi DeepResearch, Glean's Waldo). Retrieved tokens are masked out of the loss.
- **Retriever quality still matters.** On BrowseComp-Plus, replacing BM25 with a strong embedding model lifted GPT-5 from 55.9% to 70.1% with fewer searches.

For code and files, know the grep-versus-embeddings debate. Claude Code dropped an embedding index for agentic search with grep and glob: always fresh, exact, nothing extra to secure, but slower and token-hungry. Cursor measured that adding a trained semantic search on top of grep raises agent accuracy, most on large repositories. The defensible answer is hybrid: exact tools (grep, glob, language-server lookups) plus semantic search for concept-level queries.

GraphRAG (Microsoft) builds an LLM-extracted entity graph and community summaries. It helps with corpus-wide "themes" questions and with multi-hop, comparison and temporal questions, but plain RAG wins on single-hop facts, and global search can cost hundreds of thousands of prompt tokens per query. LazyGraphRAG and HippoRAG 2 are cheaper variants.

Enterprise search agents (Glean, ChatGPT company knowledge, Microsoft Foundry IQ) are mostly a permissions and freshness problem: mirror source ACLs into the index, pass the end user's identity with every query, filter inside the index (post-filtering approximate vector search silently drops results), attach labels to every chunk, and remember that permission changes apply only after the next sync. Treat retrieved text as untrusted data: EchoLeak and the Supabase MCP leak both turned retrieved content into instructions.

Text-to-SQL and data agents follow a common recipe: route to a business domain, retrieve candidate tables (summaries, usage, lineage), prune columns, retrieve column values and verified example queries, generate SQL, validate it (parse, EXPLAIN, dry run, cost cap), execute it read-only as the user, self-correct on errors and on suspicious results such as zero rows, and show the SQL and its assumptions. A semantic layer (governed metrics, joins, synonyms) is the biggest accuracy lever. Evaluate by comparing execution results with golden queries, allow several correct answers, and track plausible-but-wrong answers. Know the benchmarks: BIRD (best test execution accuracy 83.40% against 92.96% for humans), Spider 2.0 (enterprise workflows; the Snowflake track is near saturation on the leaderboard, dbt-project tasks are not), and BIRD-Interact (about 16–17% success on the full interactive tasks).

Vocabulary: agentic RAG, query decomposition, multi-hop retrieval, retrieval evaluator, reflection tokens, outcome reward, deep research, orchestrator-worker, community summaries, global/local/DRIFT search, security trimming, ACL sync, schema linking, column pruning, value (entity) matching, semantic layer, verified queries, execution accuracy, dry run, row-level security, prompt-to-SQL injection, contextual retrieval, dynamic filtering.

## Claims

### Retrieval as a tool

C1. In agentic RAG the model treats retrieval as a tool it may call, grade and retry, instead of a fixed retrieve-then-read step; LangGraph's reference implementation is a small graph of a query-or-respond node, a retrieval tool node, a question rewriter and an answer node, with a document-grading function on the edge after retrieval.
  - Details: Nodes: `generate_query_or_respond` (chat model `openai:gpt-5.4-mini` at temperature 0 with the `@tool` retriever `retrieve_blog_posts` bound through `bind_tools`; answers directly or emits a tool call; the conditional edge `route_on_tool_calls` sends tool calls to `retrieve`, else to END) → `retrieve` (prebuilt `ToolNode`) → conditional edge `grade_documents` (a routing function, not a node; structured output `GradeDocuments` with field `binary_score`, "yes" or "no") → `generate_answer` if relevant, else `rewrite_question` → back to `generate_query_or_respond`. The tutorial sets no iteration cap; the only backstop is LangGraph's default recursion limit (10,007 super-steps from v1.1.4; 10,000 in 1.0.6–1.1.3), which raises `GraphRecursionError`, so a production version needs an explicit small limit and a fallback. Tutorial chunking: `RecursiveCharacterTextSplitter.from_tiktoken_encoder`, 100 tokens with 50 overlap.
  - Source: Agentic RAG (LangGraph docs), LangChain, undated (seen 16 Nov 2026), https://docs.langchain.com/oss/python/langgraph/agentic-rag [type: docs]; Graph API (recursion limit), LangChain, undated, https://docs.langchain.com/oss/python/langgraph/graph-api [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: `grade_documents` is a conditional-edge routing function, not a graph node; added the `route_on_tool_calls` edge, the model name, and LangGraph's default recursion limit (checked at https://docs.langchain.com/oss/python/langgraph/graph-api).

C2. Anthropic's Messages API lets a custom retrieval tool return `search_result` content blocks, so Claude cites your own documents the way it cites web results, down to a range of content blocks.
  - Details: Block fields: `type: "search_result"`, required `source` (URL or any stable ID such as `kb://article-1234`), `title`, `content` (array of text blocks); optional `citations: {"enabled": true}` (off by default; every search result in a request must use the same setting) and `cache_control`. Accepted in tool results or as top-level user content (Managed Agents: tool results only). Citations return as `type: "search_result_location"` with `cited_text`, `search_result_index`, `start_block_index`, `end_block_index` (exclusive); `cited_text` does not count toward output tokens. Feature status: stable; supported-model list runs from Claude Sonnet 4.5 (2025-09-29) through the 5.x families.
  - Source: Search results, Anthropic (Claude Platform docs), undated (seen 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/search-results [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed

C3. OpenAI exposes retrieval to agents in two standard shapes: a hosted `file_search` tool over vector stores, and MCP servers that implement a two-tool `search`/`fetch` contract used by ChatGPT deep research and company knowledge.
  - Details: `file_search`: `vector_store_ids`, `max_num_results`, metadata `filters` (e.g., `in` on a `category` attribute); results are omitted unless the request sets `include: ["file_search_call.results"]`; citations arrive as message annotations; 500 RPM on the Build tier. MCP contract: `search(query)` returns `{results: [{id, title, url}]}`; `fetch(id)` returns `{id, title, text, url, metadata?}`; return the object as `structuredContent` and as a JSON string in `content`; ChatGPT makes a citation only when `url` is a non-empty string. Security notes: injected instructions can pull data from one connected server and send it out through another, so restrict servers holding sensitive data; write actions need manual confirmation in ChatGPT.
  - Source: File search, OpenAI, undated, https://developers.openai.com/api/docs/guides/tools-file-search [type: docs]; MCP servers for ChatGPT and the API, OpenAI, undated, https://developers.openai.com/api/docs/mcp [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (citations are `file_citation` annotations; the Launch and Grow tiers get 1,000 RPM)

### Query planning, iterative and multi-hop retrieval

C4. IRCoT showed that for multi-hop questions, retrieving again after each chain-of-thought sentence beats one retrieve-then-read step, because what to fetch next depends on what has been derived so far.
  - Details: Datasets HotpotQA, 2WikiMultihopQA, MuSiQue, IIRC. With GPT-3: retrieval up to 21 points better and downstream QA up to 15 points better; gains also hold out of distribution and with Flan-T5-large without extra training. ACL 2023.
  - Source: Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions, Trivedi, Balasubramanian, Khot, Sabharwal, 2022-12-20 (v2 2023-06-23), https://arxiv.org/abs/2212.10509 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C5. FLARE retrieves only when the model's draft of the next sentence contains low-confidence tokens, and uses that draft as the search query before regenerating the sentence.
  - Details: "Forward-Looking Active REtrieval"; repeats through long-form generation; better than or comparable to baselines on four long-form, knowledge-intensive tasks. EMNLP 2023.
  - Source: Active Retrieval Augmented Generation, Jiang et al., 2023-05-11 (v2 2023-10-22), https://arxiv.org/abs/2305.06983 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed

C6. Azure AI Search offers "agentic retrieval" as a managed service: an LLM plans focused subqueries from the question and chat history, the subqueries run in parallel and are semantically reranked, and the service returns merged grounding content plus references and an activity log.
  - Details: Objects: a knowledge base plus at least one knowledge source (indexed, or remote and fetched at query time). Retrieval reasoning effort: `minimal` (no LLM planning), `low` (default), `medium`. Subqueries may be keyword, vector or hybrid; each gets L2 semantic reranking. REST `2026-04-01` is GA for GA knowledge sources with minimal, extractive retrieval; `2026-08-01-preview` adds LLM query planning, answer synthesis, non-minimal effort and multi-turn messages. Also callable as an MCP tool (`knowledge_base_retrieve`). It underpins Foundry IQ, described as a permission-aware knowledge layer for agents. Billing is per token (Azure AI Search for subquery and rerank tokens; Azure OpenAI for planning and synthesis). Docs dated 2026-09-16.
  - Source: Agentic retrieval overview, Microsoft Learn, 2026-09-16, https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (MCP tool name checked at https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-retrieve, ms.date 2026-10-31)

C7. Microsoft reported that agentic retrieval improves answer relevance on complex questions by up to 40% over single-shot RAG; its own illustrative cost example, which assumes a hypothetical rerank price, has reranking tokens rather than the planning LLM dominating the bill.
  - Details: Announced 2025-05-19 as a public preview (the page also shows "Updated May 18, 2025"); the "up to 40%" figure is company-reported and the post gives no dataset or metric (it links to aka.ms/aisearch-arevals, not read). Docs cost example (query planning and execution only; answer synthesis excluded): 2,000 retrievals × 3 subqueries × 50 reranked chunks × 500 tokens = 150M rerank tokens → $3.30 at a price the docs call hypothetical (written as "0.022 per token"; the arithmetic implies $0.022 per 1M tokens); planning with gpt-4o-mini ($0.15 per 1M input, $0.60 per 1M output; 2,000 input and 350 output tokens per plan) → $0.60 + $0.42 = $1.02; total $4.32. Cost levers: fewer knowledge sources, lower reasoning effort, curated summaries.
  - Source: Introducing agentic retrieval in Azure AI Search, Microsoft (Tech Community blog), 2025-05-19, https://techcommunity.microsoft.com/blog/azure-ai-services-blog/introducing-agentic-retrieval-in-azure-ai-search/4414677 [type: company-blog]; Agentic retrieval overview, Microsoft Learn, 2026-09-16, https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview [type: docs]
  - Confidence: medium (relevance figure), high (cost arithmetic). Volatile: yes. Relevance: useful.
  - Verified: corrected: the docs label the rerank price hypothetical and leave answer synthesis out of the example, so "reranking dominates" holds only for that assumed price; the arithmetic and the "up to 40%" wording are as the sources state.

C8. Anthropic's multi-agent Research system (a lead agent plans and spawns parallel search subagents, then a citation agent attributes claims) beat a single agent by 90.2% on Anthropic's internal research eval, at a large token cost.
  - Details: Lead Claude Opus 4 with Claude Sonnet 4 subagents vs single-agent Claude Opus 4: +90.2%. On BrowseComp, token usage alone explained 80% of performance variance; tokens, number of tool calls and model choice together explained 95%. Agents use about 4× the tokens of chat; multi-agent systems about 15×. Parallel tool calls cut research time by up to 90% on complex queries. The lead saves its plan to memory to survive context truncation (past 200,000 tokens). Search heuristic: short, broad queries first, then narrow. Evaluation: about 20 real queries at first; one LLM-judge prompt with a rubric (factual accuracy, citation accuracy, completeness, source quality, tool efficiency) giving a 0.0–1.0 score and pass/fail; human testers caught a bias toward SEO content farms. Failure modes: too many subagents for simple queries (up to 50), endless searching for sources that don't exist, duplicated work, vague delegation.
  - Source: How we built our multi-agent research system, Anthropic, 2025-06-13, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

### Adaptive, corrective and self-reflective RAG

C9. Self-RAG trains one model to emit reflection tokens that decide when to retrieve and that critique passage relevance, support and usefulness, which makes retrieval on-demand and tunable at inference time.
  - Details: Token families: Retrieve (retrieve or not), IsRel (relevance), IsSup (support, e.g., "Fully supported"), IsUse (utility, e.g., "Utility:5"). A critic fine-tuned from Llama-2-7B on GPT-4-generated labels inserts the tokens into training data offline; the generator learns them with ordinary next-token prediction; released 7B and 13B checkpoints. Inference knobs in the repo: `mode` = `adaptive_retrieval` | `always_retrieve` | `no_retrieval`; `threshold` 0.2; `w_rel` 1.0; `w_sup` 1.0; `w_use` 0.5; `beam_width` 2; segment-level beam search scored by critique-token probabilities. Ablation: retrieving less hurts PopQA by about 40% relative but PubHealth by only about 2%. ICLR 2024 oral (top 1%). University of Washington, IBM AI Research, Allen Institute for AI.
  - Source: Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection, Asai et al., 2023-10-17, https://arxiv.org/abs/2310.11511 [type: paper]; self-rag README, https://github.com/AkariAsai/self-rag [type: repo]; project page, https://selfrag.github.io/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (ablation and affiliations on the project page and https://arxiv.org/html/2310.11511; knobs, critic base and "ICLR 2024, Oral top 1%" in the README)

C10. Corrective RAG (CRAG) adds a small retrieval evaluator that labels each retrieval Correct, Incorrect or Ambiguous, and routes to passage refinement, web search, or both.
  - Details: Evaluator: fine-tuned T5-large (about 0.77B). Each document gets a score from −1 to 1. Correct if at least one document beats the upper threshold; Incorrect if all fall below the lower threshold; otherwise Ambiguous. Thresholds (upper, lower): PopQA (0.59, −0.99); PubHealth and Arc-Challenge (0.5, −0.91); Biography (0.95, −0.91). Correct → decompose-then-recompose: split documents into strips of a few sentences, score each, drop low scorers, rejoin in order. Incorrect → discard documents; GPT-3.5 Turbo rewrites the input into at most three keywords; Google Search API top 5 URLs, Wikipedia preferred. Ambiguous → use both. Table 1, LLaMA2-hf-7b, RAG → CRAG: PopQA 50.5 → 54.9; PubHealth 48.9 → 59.5; Arc-Challenge 43.4 → 53.7. SelfRAG-LLaMA2-7b, RAG → CRAG: PopQA 52.8 → 59.8; Biography FactScore 59.2 → 74.1; PubHealth 39.0 → 75.6. Described as plug-and-play with other RAG methods.
  - Source: Corrective Retrieval Augmented Generation, Yan, Gu, Zhu, Ling, 2024-01-29 (v3 2024-10-07), https://arxiv.org/abs/2401.15884 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (checked https://arxiv.org/html/2401.15884v3; the paper prints the PubHealth thresholds under the name "PubQA")

C11. Adaptive-RAG routes each question by predicted complexity to no retrieval, single-step retrieval, or multi-step retrieval, keeping most of the multi-step accuracy at a fraction of its cost.
  - Details: Classifier T5-Large (770M) with labels A (no retrieval), B (single step), C (multi-step). Training labels: A if the no-retrieval method answers correctly; otherwise the simplest strategy that answers correctly; still-unanswered queries get B for single-hop datasets and C for multi-hop ones; 400 queries sampled from each of 6 datasets (SQuAD v1.1, Natural Questions, TriviaQA, MuSiQue, HotpotQA, 2WikiMultiHopQA). Averages, time relative to single-step = 1.00: GPT-3.5 single-step F1 46.99; multi-step 50.87 (2.81 steps, 3.33×); Adaptive-RAG 50.91 (1.03 steps, 1.46×). FLAN-T5-XL: multi-step 48.85 (8.81×) vs Adaptive-RAG 46.94 (3.60×). KAIST; NAACL 2024.
  - Source: Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity, Jeong et al. (KAIST), 2024-03-21, https://arxiv.org/abs/2403.14403 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (table checked at https://arxiv.org/html/2403.14403; NAACL 2024 in the arXiv comments)

### Search agents and deep research

C12. Search-o1 inserts a search step into a large reasoning model's chain of thought whenever the model is uncertain, and runs a separate Reason-in-Documents pass that condenses retrieved pages before they enter the chain.
  - Details: Base model QwQ-32B-Preview. Queries are wrapped in `<|begin_search_query|>` … `<|end_search_query|>`; results are injected between `<|begin_search_result|>` and `<|end_search_result|>`. Bing Web Search API top-10 plus Jina Reader for page text. GPQA diamond: Search-o1 63.6 vs agentic RAG with QwQ-32B 61.6, standard RAG 58.6, QwQ-32B alone 58.1. Multi-hop QA average EM: 29.6% (relative) above standard RAG and 5.3% above agentic RAG. Renmin University of China and Tsinghua University; EMNLP 2025 (per the repository).
  - Source: Search-o1: Agentic Search-Enhanced Large Reasoning Models, Li et al., 2025-01-09, https://arxiv.org/abs/2501.05366 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (checked https://arxiv.org/html/2501.05366; EMNLP 2025 main conference per https://github.com/sunnynexus/Search-o1)

C13. Search-R1 trains an LLM with reinforcement learning and only an outcome reward to interleave reasoning with search calls, and masks retrieved tokens out of the loss so training stays stable.
  - Details: Rollout tags `<think>`, `<search>`, `<information>`, `<answer>`. Loss and KL are computed only on model-generated tokens (7B PPO ablation: average EM 0.431 with masking vs 0.343 without). Reward: exact match of the final answer; no format reward, no neural reward model. PPO is the default; GRPO converges faster but can collapse after many steps. Retriever E5 over a 2018 Wikipedia dump, top 3 passages; at most 4 interaction rounds; trained on NQ + HotpotQA; evaluated on NQ, TriviaQA, PopQA, HotpotQA, 2WikiMultiHopQA, Musique, Bamboogle. Average EM, Qwen2.5-7B: Search-R1-base 0.431, -instruct 0.385, RAG 0.304; Qwen2.5-3B: 0.303 and 0.325 vs RAG 0.270. The arXiv v5 abstract states improvements of 41% (7B) and 20% (3B) over RAG; an HTML version's abstract gives 24% for 7B, so cite the version. UIUC, UMass Amherst, Google Cloud AI Research. Repo (Apache-2.0, built on veRL) supports PPO, GRPO and REINFORCE, BM25 and dense retrievers, and Google/Bing/Brave search.
  - Source: Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning, Jin et al., 2025-03-12 (v5 2025-08-05), https://arxiv.org/abs/2503.09516 [type: paper]; Search-R1 README, https://github.com/PeterGriffinJin/Search-R1 [type: repo]
  - Confidence: high (method), medium (headline percentages). Volatile: no. Relevance: core.
  - Verified: confirmed (method and table checked at https://arxiv.org/html/2503.09516v5; the 41% vs 24% abstract mismatch between the abs page and the HTML is real)

C14. BrowseComp measures whether browsing agents can find hard-to-find but easy-to-verify facts; chat models score near zero while OpenAI's trained Deep Research agent reached about half.
  - Details: 1,266 questions. GPT-4o 0.6%; GPT-4o with browsing 1.9%; GPT-4.5 0.9%; o1 9.9%; Deep Research 51.5% (trained on BrowseComp-like data). Human trainers solved 29.2% of 1,255 questions and gave up on 70.8% after about two hours. Accuracy rises smoothly with browsing effort; majority, weighted and best-of-N voting over 64 samples improved Deep Research by roughly 15–25%, best-of-N most.
  - Source: BrowseComp: a benchmark for browsing agents, OpenAI, 2025-04-10, https://openai.com/index/browsecomp/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (note: the Deep Research API models were later shut down; see V5)

C15. On a fixed-corpus version of BrowseComp, the retriever alone moved a frontier agent's accuracy by about 14 points, with fewer search calls: retrieval quality still matters inside agents.
  - Details: BrowseComp-Plus: 100,195 documents, 830 queries, human-verified evidence and mined hard negatives. GPT-5: BM25 55.90% accuracy, 61.70% recall, 23.23 search calls → Qwen3-Embedding-8B 70.12%, 78.98%, 21.74. o3: 49.28% → 63.49%. Search-R1-32B: 3.86% → 10.36%, with only about 1.7–1.8 search calls per query. University of Queensland, CMU, University of Waterloo, CSIRO.
  - Source: BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent, Chen, Ma et al., 2025-08-08, https://arxiv.org/abs/2508.06600 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (Table 1 checked at https://arxiv.org/html/2508.06600)

C16. Tongyi DeepResearch is an open-weight deep-research agent model (30.5B total, 3.3B active parameters) trained with agentic continual pre-training, supervised fine-tuning and on-policy RL.
  - Details: 128K context; customized GRPO (token-level policy gradients, leave-one-out advantages, filtering of negative samples); ReAct mode and an IterResearch-based "Heavy" mode for test-time scaling; benchmarks named HLE, BrowseComp, BrowseComp-ZH, WebWalkerQA, xbench-DeepSearch, FRAMES, SimpleQA (scores only in an image; not recorded here). Released 2025-09-17; Apache-2.0.
  - Source: Alibaba-NLP/DeepResearch README, Alibaba Tongyi Lab, 2025-09-17, https://github.com/Alibaba-NLP/DeepResearch [type: repo]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed (README news has no 2026 entries)

C17. Glean's Waldo is a small model trained to plan enterprise searches and judge when evidence is sufficient, then hand off to a frontier model for the answer; Glean reports it halves latency with no quality regression.
  - Details: Base NVIDIA Nemotron 3 Nano (mixture of experts, 30B total, 3B active), instruct mode. LoRA fine-tuning through Thinking Machines Lab's Tinker API: DPO on preference pairs from anonymized production tool-use traces (no customer document content), then RL on production queries with a reward combining a binary termination signal and recall/F1 against the documents the production system cited. Tools: Glean Search, employee search, web search, document reader. About 250 ms per LLM call vs about 3 s for GPT-5.4 (medium); in Glean's harness about 50% lower latency and about 25% fewer tokens; adaptive routing on Waldo's signals halves latency at similar task success; about half of queries stay on a fast path. Company-reported.
  - Source: Glean Waldo: An agentic search model that pairs with LLMs, Glean, 2026-04-28, https://www.glean.com/blog/waldo-launch [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the page shows "Last updated Apr 28, 2026" rather than a publication date)

C18. OpenAI's current web-search guide recommends a search-refining model with high reasoning for multi-source research, background mode for multi-minute reports, and separate requests for public web search and private MCP lookups.
  - Details: Model named `gpt-6-astra` with `high` or `xhigh` reasoning; `background: true` for long reports; `return_token_budget` accepts only `default` (same as omitting it) or `unlimited`, and the guide says to keep the default for most requests and use `unlimited` selectively for high-effort research or evaluation runs; inline web citations must be shown as prominent clickable links. The former deep-research guide URL now serves this web-search content (seen 2026-11-16).
  - Source: Web search guide (served at the deep-research URL), OpenAI, undated (seen 16 Nov 2026), https://developers.openai.com/api/docs/guides/deep-research [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: niche.
  - Verified: confirmed

### Agentic search over code and documents

C19. Claude Code's team replaced an early embedding-based RAG index with agentic search (the model running glob and grep in as many loops as it needs) because it did much better in their testing and avoided index staleness and the risk of storing a code index, at the cost of latency and tokens.
  - Details: The early version indexed the codebase (Voyage embeddings were mentioned) and off-the-shelf RAG worked reasonably well; agentic search beat it by a wide margin, judged mostly by internal feel plus some internal benchmarks. Stated RAG problems: the index drifts out of sync as code changes; an index stored with a third party is a liability if that party is breached; a first-party index still has the sync problem. Statement by Boris Cherny (Claude Code lead) on the Latent Space podcast.
  - Source: Claude Code: Anthropic's CLI Agent (podcast episode), Latent Space, 2025-05-07 (year inferred from page context), https://www.latent.space/p/claude-code [type: talk]
  - Confidence: medium. Volatile: no. Relevance: core.
  - Verified: confirmed (the page shows "May 7" without a year; 2025 is inferred)

C20. Anthropic's published guidance is to start agents with agentic search over the file system and add semantic (vector) search only when you need faster results or broader matching, and to retrieve just in time through lightweight references rather than loading everything up front.
  - Details: Agent SDK post: the agent uses bash tools such as grep and tail; folder structure is a form of context engineering; semantic search is usually faster but less accurate, harder to maintain and less transparent. Context-engineering post: keep references (file paths, stored queries, web links) and load data at run time; Claude Code puts CLAUDE.md files into context up front and uses glob and grep just in time (a hybrid), which avoids stale indexes; it uses head and tail on large query results; trade-offs: runtime exploration is slower than precomputed retrieval and needs well-designed tools.
  - Source: Building agents with the Claude Agent SDK, Anthropic, 2025-09-29, https://claude.com/blog/building-agents-with-the-claude-agent-sdk [type: company-blog]; Effective context engineering for AI agents, Anthropic, 2025-09-29, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C21. Claude Code's code search is exact rather than semantic: a ripgrep-based Grep, a Glob file finder, language-server navigation, and by default on macOS, Linux and WSL plain `find` and `grep` through Bash, plus a read-only Explore subagent that keeps search output out of the main context.
  - Details: Grep: ripgrep regex syntax; output modes `files_with_matches` (default), `content`, `count`; `glob` and `type` scoping; `multiline`; skips gitignored files. Glob: `**` patterns; results sorted by modification time and capped at 100 files; does not respect .gitignore by default. On macOS, Linux and WSL, Glob and Grep are left out of the default tool set and Claude runs `find` and `grep` via Bash, which execute embedded `bfs` and `ugrep`; naming the tools in `--tools` or `--allowedTools` restores them. LSP tool (needs a code-intelligence plugin): go to definition, find references, type info, workspace symbol search, implementations, call hierarchy, diagnostics after edits. Explore subagent: read-only (Write and Edit denied), thoroughness `quick` / `medium` / `very thorough`, starts without CLAUDE.md. Date of the default-toolset change not found.
  - Source: Tools reference, Anthropic (Claude Code docs), undated (seen 16 Nov 2026), https://code.claude.com/docs/en/tools-reference [type: docs]; Create custom subagents, Anthropic (Claude Code docs), undated, https://code.claude.com/docs/en/sub-agents [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the tools also return when Bash is removed by a deny rule, `--disallowedTools` or `--restricted`, or when a subagent lists them without Bash)

C22. Cursor measured that adding a semantic-search tool (with an embedding model trained on agent traces) to grep-style tools improves coding-agent results, most on large codebases, and that grep plus semantic search together works best.
  - Details: Training: an LLM ranks which content would have helped at each step of real agent sessions, and the embedding model is trained to match those rankings. Offline (Cursor Context Bench): +12.5% average answer accuracy, range 6.5%–23.5% across models, every model improved. Online A/B (same model, with vs without semantic search): code retention +0.3% overall and +2.6% on codebases with 1,000+ files; dissatisfied follow-up requests +2.2% when semantic search was missing. Company-reported.
  - Source: Improving agent with semantic search, Cursor, 2025-11-06, https://cursor.com/blog/semsearch [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: core.
  - Verified: confirmed

### GraphRAG and when it helps

C23. Microsoft GraphRAG answers corpus-wide questions by building an LLM-extracted entity graph, clustering it into hierarchical communities, pre-summarizing each community, and answering map-reduce style over those summaries.
  - Details: Indexing: text units → entities, relationships, claims → hierarchical Leiden clustering → bottom-up community summaries. Query modes: Global (community summaries), Local (an entity's neighborhood), DRIFT (local plus community context), Basic (top-k vector search). The paper evaluated global sensemaking questions on datasets of about 1M tokens with LLM-judged comprehensiveness and diversity against naive RAG. Docs strongly recommend prompt tuning for your data and running `graphrag init --root [path] --force` between minor versions. Repo: v3.3.0 released 2026-10-08; MIT.
  - Source: From Local to Global: A Graph RAG Approach to Query-Focused Summarization, Edge et al. (Microsoft Research), 2024-04-24 (v2 2025-02-19), https://arxiv.org/abs/2404.16130 [type: paper]; GraphRAG docs, Microsoft, undated, https://microsoft.github.io/graphrag/ [type: docs]; GraphRAG releases, https://github.com/microsoft/graphrag/releases [type: repo]
  - Confidence: high. Volatile: yes (versions). Relevance: core.
  - Verified: confirmed (v3.3.0 published 2026-10-08 per https://api.github.com/repos/microsoft/graphrag/releases/latest; the paper calls the baseline "conventional RAG"; `init --force` overwrites config and prompts, so back them up)

C24. LazyGraphRAG removes GraphRAG's up-front LLM summarization (it builds a concept graph from NLP noun phrases and defers all LLM work to query time), which brings indexing cost down to vector-RAG levels.
  - Details: Indexing cost equal to vector RAG and 0.1% of full GraphRAG. Global-query quality comparable to GraphRAG Global Search at more than 700× lower query cost; at 4% of global search's query cost it significantly beat all compared methods on local and global queries. A single "relevance test budget" trades cost for quality (100, 500, 1,500 tested). Eval: 5,590 AP news articles; 100 synthetic queries (50 local, 50 global); LLM-judged comprehensiveness, diversity, empowerment; compared with GraphRAG global (C1, C2, C3 dynamic), local, DRIFT, vector RAG with 8K and 64K context, RAPTOR. Editor's note 2025-06-06: integrated into Microsoft Discovery and Azure Local (public preview). Company-reported.
  - Source: LazyGraphRAG: Setting a new standard for quality and cost, Microsoft Research, 2024-11-25, https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed

C25. DRIFT search combines a cheap global "primer" over community reports with iterative local searches on generated follow-up questions.
  - Details: Primer expands the query with hypothetical document embeddings (HyDE), matches top community reports, and produces an initial answer and follow-up questions; follow-ups run through local search; the loop currently stops after two iterations; output is a ranked hierarchy of questions and answers. Against local search on 5,000+ AP articles and 50 questions (LLM judge): more comprehensive 78% of the time, more diverse 81%. Built with Uncharted Software.
  - Source: Introducing DRIFT Search, Microsoft Research, 2024-10-31, https://www.microsoft.com/en-us/research/blog/introducing-drift-search-combining-global-and-local-search-methods-to-improve-quality-and-efficiency/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: niche.
  - Verified: confirmed

C26. Controlled comparisons find GraphRAG is not a drop-in upgrade: plain RAG wins single-hop, detail-oriented questions, graph methods win multi-hop, comparison and temporal questions, and running both in parallel beats choosing one.
  - Details: NQ F1: RAG 64.78; HippoRAG2 61.03; Community-GraphRAG (Local) 63.01. HotpotQA F1: HippoRAG2 63.01 vs RAG 60.04; MultiHop-RAG overall 70.27 vs 67.02. Community-GraphRAG (Global) vs RAG: Comparison 64.02 vs 57.59; Temporal 53.34 vs 30.70. Graph extraction misses answers: only about 65.8% (HotpotQA) and 65.5% (NQ) of answer entities appear in the knowledge graph; triplets-only retrieval accuracy 39.20% on HotpotQA. Hybrids on MultiHop-RAG with Llama 3.1-70B: Selection (an LLM routes fact queries to RAG and reasoning queries to GraphRAG) +1.1%; Integration (retrieve with both and concatenate) +6.4% but runs both pipelines. Construction time on MultiHop-RAG: RAG 135 s, KG-GraphRAG 7,702 s, Community-GraphRAG 5,560 s. LLM-judge position bias can flip verdicts; score both orders and average. Latest revision v4 (November 2026).
  - Source: RAG vs. GraphRAG: A Systematic Evaluation and Key Insights, Han et al., 2025-02-17 (v4 2026-11), https://arxiv.org/abs/2502.11371 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (checked https://arxiv.org/html/2502.11371v4; v4 dated 2026-11-07; the QA F1 figures use Llama-3.1-8B-Instruct, the paper's default)

C27. GraphRAG-Bench measured the token bill: Microsoft GraphRAG global search averaged about 331k prompt tokens per query against under 1k for vanilla RAG, while graph methods won mainly on complex reasoning and some summarization tasks.
  - Details: Average prompt tokens per query (novel corpus): vanilla RAG 879; HippoRAG2 1,008; RAPTOR 3,441; Fast-GraphRAG 4,204; HippoRAG 7,208; MS-GraphRAG local 38,707; LightRAG 100,832; MS-GraphRAG global 331,375 (the paper's prose elsewhere cites about 7.8k–40k for global, which conflicts with its table). Fact retrieval (novel): RAG with reranking 60.9% vs MS-GraphRAG 49.3% vs HippoRAG2 60.1%. Complex reasoning (novel): MS-GraphRAG 50.9% vs RAG 42.9%; HippoRAG2 53.4%. Contextual summarization: novel MS-GraphRAG 64.4% vs RAG 51.3%; medical RAG 65.8% vs HippoRAG2 63.1%. HippoRAG 2 (ICML 2025) runs Personalized PageRank over a knowledge graph with passage integration and reports +7% on associative-memory tasks over a strong embedding retriever.
  - Source: When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation, Xiang et al., 2025-06-06 (v3 2026-02-22), https://arxiv.org/abs/2506.05690 [type: paper]; From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2), Gutiérrez et al., 2025-02-20, https://arxiv.org/abs/2502.14802 [type: paper]
  - Confidence: medium (internal inconsistency noted). Volatile: no. Relevance: useful.
  - Verified: confirmed (tables checked at https://arxiv.org/html/2506.05690; the prose-vs-table conflict is real)

### Enterprise search and permission-aware retrieval

C28. Permission-aware retrieval should be enforced inside the search index with the end user's identity, and it is only as current as the last ACL sync: permission changes in the source apply after the next indexer run or push update.
  - Details: Azure AI Search approaches: security filters (string match on user or group IDs, any API version, GA); POSIX-like ACL and RBAC scopes for ADLS Gen2 and Blob (preview); Microsoft Purview sensitivity labels (preview; single tenant; system-assigned managed identity); SharePoint in Microsoft 365 ACLs (preview). At query time the user's Microsoft Entra token goes in the `x-ms-query-source-authorization` header (Work IQ sources use `x-ms-query-work-iq-source-authorization`; the token is scoped to `https://search.azure.com/.default`); the service checks the app's Search Index Data Reader role, then trims documents by the synced permission metadata. SharePoint: from `2026-05-01-preview`, changes on items with unique permissions sync incrementally, but inherited changes (site, library, list, folder) need an explicit refresh. For chunked indexes, ACL fields move from indexer field mappings to index projections, and sensitivity labels must be projected onto every chunk row, or chunk-level references are not filtered. The agentic retrieve action and MCP `knowledge_base_retrieve` return per-reference `sensitivityLabelInfo` (plus a response-level `metadata.responseSensitivityLabelInfo`). Docs say in-index trimming is faster than post-query trimming.
  - Source: Document-level access control in Azure AI Search, Microsoft Learn, 2026-08-08, https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the "chunk-level references aren't filtered" warning is stated for sensitivity labels, while for ACLs the docs say the fields move to index projections; inherited SharePoint scopes include lists; Work IQ header and token scope added from https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-retrieve (ms.date 2026-10-31).

C29. Post-filtering approximate vector search silently returns fewer results than requested, which bites when ACL or tenant filters are selective.
  - Details: pgvector applies filters after HNSW or IVFFlat index scans; with the default `hnsw.ef_search = 40` and a filter matching 10% of rows, about 4 rows come back on average. Remedies: iterative index scans (from 0.8.0) with `hnsw.iterative_scan = strict_order | relaxed_order` (IVFFlat accepts `relaxed_order`), capped by `hnsw.max_scan_tuples` (default 20,000) and `hnsw.scan_mem_multiplier` (a multiple of `work_mem`, default 1); an index on the filter column (B-tree by default) for exact search, which the README calls a good place to start; partial indexes when filtering on a few distinct values; partitioning (for example by list) when filtering on many values; the README's Multitenancy section also suggests separate tables. Latest release 0.8.7 (2026-10-01; 0.9.0 unreleased). License: PostgreSQL License.
  - Source: pgvector README, pgvector project, undated (seen 16 Nov 2026), https://github.com/pgvector/pgvector [type: repo]; pgvector CHANGELOG, https://raw.githubusercontent.com/pgvector/pgvector/master/CHANGELOG.md [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the README presents a filter-column index as the starting point for exact filtered search, not specifically "when the filter is very selective"; separate tables come from its Multitenancy section; added the 0.8.7 release date (CHANGELOG) and the license (https://raw.githubusercontent.com/pgvector/pgvector/master/LICENSE).

C30. Enterprise-search vendors argue for a permission-mirroring index over per-query federated calls to each app, because ranking signals and cross-system entity matching can be prepared before the query.
  - Details: Glean (page last updated 2026-07-29): source permissions are mirrored into the index and updated as sources change; ranking uses authorship, views, edits, comments, freshness and relationships, not only semantic similarity; most content is indexed with metadata, entities, identities and activity, structured systems may be queried directly, and some sources need live federation; no numbers given. Developer platform: Search and Chat APIs described as permission-aware (Search spans 100+ connected sources); `https://developers.glean.com/mcp` is the Docs MCP server that gives IDEs Glean's developer documentation, not a server for searching enterprise data; agent toolkit for LangChain, OpenAI Agents SDK and Google ADK (CrewAI also shown in code); OAuth preferred for per-user access; a Glean-issued token for indexing, global ActAs, or when no OAuth path exists.
  - Source: Enterprise context starts with indexing, but it doesn't end there, Glean, 2026-07-29, https://www.glean.com/blog/enterprise-ai-indexing-context [type: company-blog]; Glean Developer Platform, Glean, undated, https://developers.glean.com/ [type: docs]
  - Confidence: medium (vendor argument). Volatile: yes. Relevance: useful.
  - Verified: corrected: the MCP URL on the developer page is the Docs MCP server for developer documentation, not an enterprise-search MCP server; the blog shows only a "last updated" date; "views" added to the ranking signals.

C31. ChatGPT company knowledge uses a GPT-5 variant trained to search across connected work apps, running several searches to reconcile sources, citing snippets, and answering only from content the user can already open.
  - Details: Connectors named in the post: Slack, SharePoint, Google Drive, Google Docs, Sheets and Slides, Gmail, Outlook, GitHub, Linear, HubSpot, Intercom; Asana, GitLab Issues and ClickUp were added later in launch week. Uses date filters and recency ranking; every response carries citations; shows the search process in a sidebar; Business, Enterprise and Edu plans; no training on company data by default; at launch it had to be selected manually for each new conversation, and while enabled ChatGPT could not search the web or create charts and images.
  - Source: Introducing company knowledge, OpenAI, 2025-10-23, https://openai.com/index/introducing-company-knowledge/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: Asana, GitLab Issues and ClickUp arrived later in launch week rather than at launch; added the manual-selection requirement.

C32. Glean's own human-graded head-to-head (about 280 internal queries) found its answers preferred on correctness about 1.9× as often as ChatGPT company knowledge and 1.6× as often as Claude enterprise search, counting only cases with a preference; vendor-run, with cost and latency not measured.
  - Details: Four blind graders, randomized positions; comparisons on the same underlying models (Glean on GPT-5.1 vs ChatGPT Business; Glean on Sonnet 4.5 vs Claude Teams on Sonnet 4.5); query classes: analyzing data, coding and debugging, decisions, drafting, learning, finding information; ChatGPT lacked Jira and Salesforce connectors at the time; Claude asked clarifying questions more often.
  - Source: Not all enterprise context is created equal, Glean, 2026-02-12, https://www.glean.com/blog/enterprise-search-evaluation-2026 [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: niche.
  - Verified: confirmed (the page shows "Last updated Feb 12, 2026"; queries were mined from Glean's own deployment)

### Text-to-SQL and data agents in production

C33. Uber's QueryGPT splits text-to-SQL into narrow LLM agents (map the question to business "workspaces", pick tables with user confirmation, prune columns) after one-shot retrieval over a growing pool of tables and examples lost accuracy.
  - Details: Version 1 (hackathon, May 2023): k-NN over schemas and SQL samples retrieved 3 tables and 7 SQL samples from a set of 7 Tier 1 tables and 20 queries; accuracy fell as more were onboarded. Current: 12 system workspaces (Mobility, Ads, Core Services and others) plus custom ones narrow the search; Intent agent → workspaces; Table agent proposes tables the user accepts or edits; Column prune agent drops irrelevant columns (tables with 200+ columns had cost 40–60K tokens each); GPT-4 Turbo (1106) with 128K context (earlier models had 32K). Over 20 algorithm iterations.
  - Source: QueryGPT, Uber Engineering (Data Platform team), 2024-09-19, https://www.uber.com/blog/query-gpt/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C34. Uber evaluates QueryGPT on a golden set from real logs in two flows, end-to-end ("vanilla") and with the correct intent and tables supplied ("decoupled"), to separate retrieval errors from SQL-writing errors.
  - Details: Per-question signals: intent accuracy; table overlap score from 0 to 1 (0.5 when one of two needed tables is chosen); successful run; run has output (more than 0 rows); LLM-scored similarity to the golden SQL from 0 to 1; about 5% run-to-run variation is treated as noise. Reported (company): about 1.2M interactive queries a month on the platform, Operations about 36%; about 300 daily active users in a limited release; about 78% of surveyed users said it saved time; estimated about 10 minutes per query by hand vs about 3 with QueryGPT. Hallucinated tables and columns remained unsolved; a validation agent was planned.
  - Source: QueryGPT, Uber Engineering, 2024-09-19, https://www.uber.com/blog/query-gpt/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C35. Pinterest found that finding the right tables was the bottleneck, and that embedding LLM-written table summaries (plus summaries of past queries) and weighting table documentation raised table-retrieval hit rate from 40% to 90%.
  - Details: Built into Querybook; hundreds of thousands of warehouse tables; only top-tier tables indexed; each table gets an LLM summary from its schema and recent sample queries; sample queries are summarized too; embeddings in OpenSearch; table-summary matches weighted above query-summary matches; an LLM picks top K of top N; the user confirms tables before generation. Low-cardinality column values go into the prompt so filters use exact values (e.g., 'WEB' not 'web'). Reported (company): first-shot acceptance rose from 20% to above 40%; 35% faster SQL task completion from uncontrolled real-world data.
  - Source: How we built Text-to-SQL at Pinterest, Pinterest Engineering, 2024-04-02, https://medium.com/pinterest-engineering/how-we-built-text-to-sql-at-pinterest-30bad30dabff [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (hit rate rose roughly linearly with the weight given to table documentation)

C36. LinkedIn's SQL Bot combines embedding retrieval, a knowledge graph, LLM re-ranking (20 candidate tables down to 7), step-by-step query planning, validators (existence checks and EXPLAIN) and a self-correction agent, and lives inside the company's data-science notebook platform.
  - Details: Multi-agent on LangChain and LangGraph inside DARWIN; certified descriptions for hundreds of key tables plus AI annotations; popularity narrows millions of tables to a few thousand; personalization from the org chart and Independent Component Analysis over access history; DataHub deprecation flags. Evaluation: 130+ questions across 10 product areas; about 60% have several accepted answers (without them recall was under-reported by 10–15%); LLM judge within one point of the human score about 75% of the time; benchmark reviewed every three months. Reported (company): about 95% of surveyed users rated accuracy "Passes" or above and about 40% "Very Good" or "Excellent"; the "Fix with AI" button drives about 80% of sessions; DARWIN integration raised adoption 5–10×.
  - Source: Practical text-to-SQL for data analytics, LinkedIn Engineering, 2024-12-09, https://www.linkedin.com/blog/engineering/ai/practical-text-to-sql-for-data-analytics [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C37. OpenAI's in-house data agent (GPT-5.2) grounds SQL in six layers of context and is evaluated by running its SQL and comparing both the query and the returned data with a golden query, as regression tests in development and canaries in production.
  - Details: Scale: 3.5k+ internal users, 600+ PB, 70k datasets. Surfaces: Slack, web, IDEs, Codex CLI via MCP, internal ChatGPT. Context layers: table usage (schema, lineage, past queries); expert annotations; Codex-derived meaning from pipeline code; institutional knowledge from Slack, Google Docs and Notion with access controls; memory of corrections (global or personal); live runtime queries. A daily offline pipeline embeds the context for retrieval. The agent investigates suspicious intermediate results (e.g., zero rows from a bad join), asks clarifying questions or applies defaults such as 7- or 30-day windows, and summarizes assumptions with links to results. Grading uses OpenAI's Evals grader with a score and explanation. Lessons: merge overlapping tools; give goals, not step-by-step scripts; table meaning comes best from the code that builds it.
  - Source: Inside our in-house data agent, OpenAI, 2026-01-29, https://openai.com/index/inside-our-in-house-data-agent/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C38. Vercel reports that replacing 17 specialized text-to-SQL tools with file-system exploration over its semantic-layer files in a sandbox made its agent faster, cheaper and more reliable, on a five-query test.
  - Details: Agent d0 (Slack). Old: 17 tools (catalog and schema lookup, join-path finding, planning, validation, execution, formatting, charts) with heavy prompt engineering. New: Claude Opus 4.5 via the AI SDK, Cube semantic layer as YAML, Markdown and JSON in a Vercel Sandbox, explored with grep, cat, find and ls (the code sample also has an `ExecuteSQL` tool). Five representative queries: average time 274.8 s → 77.4 s (3.5×); success 4/5 → 5/5; tokens about 102k → about 61k (37% fewer); steps about 12 → about 7 (42% fewer). Worst old case: 724 s, 100 steps, 145,463 tokens, failed; new: 141 s, 19 steps, 67,483 tokens, succeeded. Caveat stated: only works on a well-documented data layer.
  - Source: We removed 80% of our agent's tools, Vercel (Andrew Qu), 2025-12-22, https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools [type: company-blog]
  - Confidence: medium (five queries). Volatile: no. Relevance: core.
  - Verified: confirmed

C39. Swiggy (Indian food and grocery delivery) built Hermes, a Slack text-to-SQL agent, and found that splitting knowledge into per-business-unit "charters" with curated metrics, tables and verified example SQL worked far better than one kitchen-sink corpus.
  - Details: V1: GPT-3.5 with user-supplied table and column descriptions. V2: Slack → AWS Lambda → a Databricks job per request using the charter's GPT-4o; charters such as Swiggy Food, Instamart and Genie (a Swiggy business unit). Pipeline: retrieve relevant metrics (including similar historical queries by vector lookup) → find tables and columns (LLM calls plus vector search, split across calls for wide tables) → fetch verified few-shot SQL → build a structured prompt with data snapshots → execute; errors go back to the LLM for a limited number of retries, else the query is shared with notes. Snowflake authentication limits users to tables they can access. Reported (company): hundreds of users, several thousand queries, average turnaround under two minutes; no accuracy figures. Worked best for charters with good metadata and fewer tables.
  - Source: Hermes: A Text-to-SQL solution at Swiggy, Swiggy Bytes (Amaresh Marripudi, Rutvik Reddy), 2024-07-26, https://medium.com/swiggy-bytes/hermes-a-text-to-sql-solution-at-swiggy-81573fb4fb6e [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C40. Uber's Finch (a finance data agent in Slack) keeps SQL simple by querying curated single-table data marts, and maps business jargon to exact filter values through an OpenSearch index of column values and aliases, with an RBAC check before any query runs.
  - Details: LangGraph supervisor agent routes to a SQL Writer agent and a Document Reader agent; models through Uber's Generative AI Gateway (self-hosted and third-party); example: "US&C" maps to the US and Canada region; exports to Google Sheets. Evaluation: each sub-agent against expected answers, with generated SQL judged by comparing its result to a golden query's result; supervisor routing tests; end-to-end simulated queries and regression re-runs of historical queries before shipping prompt or model changes. Planned: an on-demand expert "Request validation" for executive answers. No accuracy numbers.
  - Source: Unlocking financial insights with Finch, Uber Engineering, 2025-07-17, https://www.uber.com/blog/unlocking-financial-insights-with-finch/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed

C41. Snowflake Cortex Analyst generates SQL from a governed semantic view (logical tables, dimensions, facts, metrics, relationships, verified queries); the SQL runs in the customer's own Snowflake warehouse under Snowflake RBAC, and Snowflake chooses the model.
  - Details: Semantic views are recommended; YAML semantic models on stages are legacy. Model preference order on the page: Claude Sonnet 4.6, Claude Sonnet 4.5, GPT 4.1, Arctic Text2SQL R1.5 (thinking), Mistral Large 2 with Llama 3.1 70b (the page also says the default is Snowflake-hosted Mistral and Meta models, which conflicts). The API returns the SQL as a `sql` content block; the docs say executing it adds warehouse cost and that the connector's role needs access to the underlying data, but they do not spell out who triggers execution. Roles: `SNOWFLAKE.CORTEX_USER` (granted to PUBLIC by default) or `CORTEX_ANALYST_USER`; READ on a stage lets users use its semantic models without table access, so grant SELECT deliberately. Multi-turn is stateless (full history reprocessed each turn); it cannot use earlier query results and answers only SQL-answerable questions. Billed per successful (HTTP 200) message plus warehouse compute (tokens affect cost only when Analyst is called through Cortex Agents); `ENABLE_CORTEX_ANALYST` defaults to TRUE; verified queries can be run against Analyst to measure SQL accuracy and track regressions; Snowflake now points new users to Cortex Agents. No accuracy figures on the page.
  - Source: Cortex Analyst, Snowflake documentation, undated (2026 footer), https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the docs do not say Cortex Analyst itself runs the SQL "under the caller's role"; they say the SQL is executed in your warehouse at separate cost with RBAC on the connector's role; added token billing via Cortex Agents and the verified-query evaluation loop.

C42. Databricks Genie Agents (formerly Genie spaces) are curated natural-language-to-SQL agents over at most 50 Unity Catalog tables, views or metric views; they read data as the end user and are tuned with a knowledge store, example SQL and trusted functions.
  - Details: Data access uses the end user's Unity Catalog identity (row filters and column masks apply; inaccessible data gives an empty response); compute uses the embedded credentials of the author who set the SQL warehouse (pro or serverless warehouse required). Limits: 100 instructions (each example query, each SQL function and the text block count as one); 200 knowledge snippets (table descriptions, joins, SQL expressions); entity matching on up to 120 string columns with up to 1,024 distinct values each, values up to 127 characters; 200,000 conversations per agent and 10,000 messages per conversation. SQL expressions (filters, measures, fields) give more consistent results than text instructions; parameterized example queries and Unity Catalog functions act as trusted assets (EXECUTE needed); knowledge mining proposes expressions and joins from thumbs-up conversations; a row filter excludes the whole table from prompt (value) matching, and a column mask excludes only the masked columns. Genie One and Genie Agents usage by users is free through 2027-01-31; service principals are excluded and billed. GA post (2025-06-12): 4,000+ customers during preview, benchmarks of test questions with expected SQL, "Ask for Review", and Genie Deep Research announced as a preview arriving later that summer.
  - Source: Create and manage a Genie Agent, Databricks docs, 2026-11-05, https://docs.databricks.com/aws/en/genie-agents/set-up [type: docs]; Tune Genie Agent quality, Databricks docs, 2026-11-05, https://docs.databricks.com/aws/en/genie-agents/tune-quality [type: docs]; Genie (overview), Databricks docs, 2026-11-12, https://docs.databricks.com/aws/en/genie/ [type: docs]; AI/BI Genie is now Generally Available, Databricks, 2025-06-12, https://www.databricks.com/blog/aibi-genie-now-generally-available [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the free-usage and service-principal facts are on the Genie overview page (https://docs.databricks.com/aws/en/genie/, updated 2026-11-12), not on the two cited pages; the instruction, snippet and entity-matching limits are on the tune-quality page; Genie Deep Research was announced as coming later, not available at GA.

C43. Giving the model a semantic layer or knowledge-graph view of the warehouse, instead of raw DDL, produced large accuracy gains in research and vendor tests, though the tests are small.
  - Details: data.world benchmark (insurance property and casualty schema): GPT-4 zero-shot 16% over SQL DDL vs 54% over a knowledge graph (dbt Labs quotes 16.7% vs 54.2%, and about 0% vs 35% on high-schema-complexity questions). dbt Labs follow-up: the dbt Semantic Layer answered 8 addressable questions with 83% accuracy (3 excluded because MetricFlow couldn't do the multi-hop joins); adding natural-language descriptions moved several questions from 0% to 100%. Google: Looker's semantic layer cuts data errors in gen-AI natural-language queries by as much as two thirds, per internal testing with no method published.
  - Source: A Benchmark to Understand the Role of Knowledge Graphs on Large Language Model's Accuracy for Question Answering on Enterprise SQL Databases, Sequeda, Allemang, Jacob, 2023-11-13, https://arxiv.org/abs/2311.07509 [type: paper]; Semantic Layer as the Data Interface for LLMs, dbt Labs (Jason Ganz), 2023-11-30, https://www.getdbt.com/blog/semantic-layer-as-the-data-interface-for-llms [type: company-blog]; How Looker's semantic layer enhances gen AI trustworthiness, Google Cloud, 2025-05-07, https://cloud.google.com/blog/products/business-intelligence/how-lookers-semantic-layer-enhances-gen-ai-trustworthiness [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: core.
  - Verified: confirmed (dbt's test covered only the high-question-complexity, low-schema-complexity cohort)

C44. Before running agent-written SQL, validate it cheaply: a BigQuery dry run checks the query and estimates bytes processed at no charge, and a maximum-bytes-billed setting caps cost.
  - Details: `bq query --dry_run`; API `dryRun: true` in the JobConfiguration; Python `QueryJobConfig(dry_run=True)`; output reports "Query successfully validated" and the bytes it would process; uses no slots and is not charged. Caveats: federated queries may report a lower bound of 0 bytes; tables with row-level security always report 0 bytes. LinkedIn's SQL Bot uses EXPLAIN plus table and field existence checks for the same purpose (C36).
  - Source: Run a query (BigQuery documentation), Google Cloud, undated, https://docs.cloud.google.com/bigquery/docs/running-queries [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the maximum-bytes-billed option appears in the page's query-settings list, not in the dry-run section)

C45. Execution feedback is the cheapest self-correction signal for generated code and SQL, but results that are wrong without raising an error (empty results, bad joins) need explicit checks.
  - Details: Self-Debugging teaches the model, with few-shot examples, to explain its code and use execution results: on Spider (no unit tests) +2–3% over baseline and about +9% on the hardest problems; up to +12% on TransCoder and MBPP with unit tests; matches baselines that sample over 10× more candidates. Production equivalents: OpenAI's agent treats zero rows as a signal to investigate (C37); Uber tracks "run has output" (C34); Swiggy feeds execution errors back with capped retries (C39); LinkedIn's self-correction agent can fetch more tables or fields (C36).
  - Source: Teaching Large Language Models to Self-Debug, Chen, Lin, Schärli, Zhou, 2023-04-11 (v2 2023-10-05), https://arxiv.org/abs/2304.05128 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C46. Leading text-to-SQL systems generate several candidate queries along different reasoning paths and then select among them, rather than trusting one generation.
  - Details: CHASE-SQL: divide-and-conquer decomposition, query-plan chain of thought, instance-aware synthetic few-shot examples; a fine-tuned LLM compares candidates pairwise to pick one; 73.0% BIRD test and 73.01% dev execution accuracy, top of the leaderboard at submission. ReFoRCE (for Spider 2.0): table-group compression with LLM schema linking, self-refinement across SQL dialects, majority-vote consensus, column exploration for low-confidence cases; 35.83 on Spider 2.0-Snow and 36.56 on Spider 2.0-Lite at the time.
  - Source: CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL, Pourreza et al., 2024-10-02, https://arxiv.org/abs/2410.01943 [type: paper]; ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration, Deng et al., 2025-02-02 (v5 2025-06-03), https://arxiv.org/abs/2502.00675 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed

C47. Reinforcement learning with a simple execution-based reward trains strong open text-to-SQL models: Snowflake's Arctic-Text2SQL-R1 used GRPO with a reward of 1 for matching results, 0.1 for valid executable SQL, and 0 otherwise.
  - Details: 7B, 14B and 32B models initialized from OmniSQL checkpoints (Qwen2.5-Coder lineage). BIRD dev/test execution accuracy: 7B 68.9/68.5; 14B 70.1/70.0; 32B 70.5/71.8. Average over six benchmarks (BIRD-dev, Spider-test, Spider2.0-SQLite, Spider-DK, EHRSQL, ScienceBenchmark): 57.2, 59.0, 59.5. Lessons: finer-grained rewards made the model "lazy"; online RL beat batch RL (66.6 vs 64.9 BIRD-dev on Qwen2.5-Coder-32B-Inst, with the online figure flagged by the authors as limited by a lost checkpoint); drop training examples with empty results (about 1,400 from BIRD and 1,700 from Spider); value retrieval plus majority voting lifted 32B from 70.5 to 71.5 dev; GRPO beat PPO (64.9 vs 63.0 BIRD-dev; PPO not tuned much). Arctic Text2SQL R1.5 now appears in Cortex Analyst's model list (C41). Snowflake AI Research, University of Maryland, UC San Diego.
  - Source: Arctic-Text2SQL-R1: Simple Rewards, Strong Reasoning in Text-to-SQL, Yao et al., 2025-05-22 (v2 2026-01-12), https://arxiv.org/abs/2505.20315 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: added the authors' caveat that the online-RL figure is limited by a lost checkpoint, plus the GRPO-vs-PPO and empty-result filtering numbers (checked at https://arxiv.org/html/2505.20315v2).

### Benchmarks and their state of the art

C48. BIRD is the standard large, "dirty" database text-to-SQL benchmark: 12,751 question–SQL pairs over 95 databases (33.4 GB, 37 domains), scored by execution accuracy, with human performance at 92.96%.
  - Details: At release ChatGPT reached 40.08% execution accuracy; questions often need external knowledge to link to real cell values. Efficiency is reported as R-VES (human 83.26 on test). NeurIPS 2023.
  - Source: Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs, Li et al., 2023-05-04 (v3 2023-11-15), https://arxiv.org/abs/2305.03111 [type: paper]; BIRD leaderboard, https://bird-bench.github.io/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C49. As of 16 November 2026 the best BIRD test execution accuracy is 83.40% (AskData, AT&T, dated 22 October 2026), about 9.6 points below humans; the best single-model entry is 80.04%.
  - Details: Top test EX: AskData (AT&T CDO-DSAIR) 83.40 (dev 78.49); GrainSQL (Purdue) 82.95; DataGallery-Text2SQL (Huawei 2012 Labs) 82.39; SiriusAI-SQL (Tencent) 82.28; Agentar-Scale-SQL (Ant Group, 2025-09-25) 81.67. Single-model track: Gemini-SQL2 (Google) 80.04 (2026-06-03); ReToolSQL (JPMorganChase) 78.14; Prime SeQueL (Amazon Prime Video) 77.81; SiriusAI-SQL-27B 77.70. R-VES: GrainSQL 84.10 vs human 83.26. Mini-Dev after its 2026-10-28 update (SQLite, MySQL, PostgreSQL): GPT-6.1 Sol 87.27; Claude Opus 5.5 87.13; Claude Sonnet 5.5 84.20; empirical upper bound 96.80.
  - Source: BIRD-bench leaderboard and news, BIRD-bench team, seen 16 Nov 2026, https://bird-bench.github.io/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: confirmed (row dates were readable on 16 Nov 2026 and match: GrainSQL 2026-09-26, DataGallery 2026-09-07, SiriusAI-SQL 2026-08-22; sixth is Sber Text2SQL 81.33; Mini-Dev overall figures are averages over the three dialects)

C50. Benchmark noise changes conclusions: a study of BIRD found errors in questions and gold SQL frequent enough that, after correcting the gold queries, simple zero-shot baselines outranked state-of-the-art prompting methods; BIRD has since released cleaned splits.
  - Details: Noise varied by domain and by type. BIRD news: cleaner dev split `bird-sql-dev-1106` (2025-11-13); Mini-Dev 2026 update with corrected annotations and replaced instances (2026-10-28). Spider 2.0 also notes that leaderboard results may change as examples are fixed (2025-01-10).
  - Source: Understanding the Effects of Noise in Text-to-SQL: An Examination of the BIRD-Bench Benchmark, Wretblad et al., 2024-02-19, https://arxiv.org/abs/2402.12243 [type: paper]; BIRD news, https://bird-bench.github.io/ [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed

C51. Spider 2.0 (ICLR 2025 oral) moved text-to-SQL evaluation to enterprise workflows: 632 tasks on real BigQuery, Snowflake, SQLite and DuckDB/dbt databases, often with more than 1,000 columns and SQL over 100 lines, where the first agents solved about a fifth of tasks.
  - Details: arXiv v2 (2025-03-17): an o1-preview code agent solves 21.3%, vs 91.2% on Spider 1.0 and 73.0% on BIRD; the project site still cites earlier figures (o1-preview 17.1%, GPT-4o 10.1%, vs 86.6% on Spider 1.0). Settings: Spider 2.0-Snow (547 tasks, Snowflake); Spider 2.0-Lite (547: BigQuery 214, Snowflake 198, SQLite 135); Spider 2.0-DBT (68 tasks, added 2025-05-22, replacing the original agentic setting). Gold answers released for self-evaluation (2024-12-24); authors advise against fine-tuning on gold SQL (2025-01-07); runs given ground-truth tables must be labeled as oracle (2025-04-20).
  - Source: Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows, Lei et al., 2024-11-12 (v2 2025-03-17), https://arxiv.org/abs/2411.07763 [type: paper]; Spider 2.0 site, https://spider2-sql.github.io/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the 2024-12-24 release includes gold answers but only a small amount of gold SQL)

C52. By mid-November 2026 the Spider 2.0-Snow leaderboard is near saturation (top 96.70) while Lite (76.23) and dbt-project tasks (65.6) remain hard, and classic single-pass pipelines score near zero on Snow.
  - Details: Snow: Genloop Sentinel Agent v2 Pro 96.70; Native mini (usenative.ai) 96.53; QUVI-3 + Gemini-3-pro-preview (DAQUV) 94.15; TCDataAgent-SQL (Tencent Cloud) 93.97; Prism Swarm with Deepthink + Claude-Sonnet-4.5 (Paytm) 90.49; ReFoRCE + o3 62.89; DAIL-SQL + GPT-4o 2.20; CHESS + GPT-4o 1.28; DIN-SQL + GPT-4o 0.00. Lite: Tianqiong Data Agent + GLM 5.2 (Tencent) 76.23; DecisionX Agent (DecisionX AI) 74.95; ktx (Kaelio) 73.67; DivSkill-SQL (Snowflake AI Research × UCSD) 73.13; Claude Code Agent + Sonnet 61.2. DBT: SignalPilot Agent 65.6; Databao Agent (JetBrains) 60.29; Shadowfax-DBT-Agent + GPT-5 41.18; Spider-Agent-Extended + GPT-5 39.71. Spider-Agent baselines on Snow: Claude-4-Sonnet 25.78; GPT-4o 12.98. Entries carry no dates on the page. My inference: with gold answers public and submissions largely self-run, leaderboard scores likely overstate accuracy on a new company's warehouse.
  - Source: Spider 2.0 leaderboard, Spider 2.0 team, seen 16 Nov 2026, https://spider2-sql.github.io/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: corrected: on Lite, DecisionX Agent (74.95) and ktx (73.67) rank second and third, so DivSkill-SQL (73.13) is fourth; added the third DBT entry (Shadowfax-DBT-Agent + GPT-5, 41.18).

C53. Interactive and continuously refreshed SQL benchmarks show agents are far from done once ambiguity, follow-up questions and fresh data appear.
  - Details: BIRD-Interact (ICLR 2026 oral): function-driven user simulator, hierarchical knowledge base, full CRUD, executable test cases; c-Interact (conversational, fixed workflow) vs a-Interact (agentic, model-led); Mini-Interact 300 tasks (SQLite), Lite 300 and Full 600 (PostgreSQL); at the Full release (2025-08-26) the best LLMs reached 16.33% success; GPT-5 (medium) scored 8.67% on c-Interact and 17.00% on a-Interact (2025-10-09). LiveSQLBench: launched 2025-05-29 (o3-mini 44.81% on Base-Lite); Base-Full-V1 with 600 tasks (2025-09-10); Large-v1 with 480 tasks and about 54 tables per database (2026-03-03). BIRD-Critic (SWE-SQL, NeurIPS 2025) tests diagnosing and fixing user SQL; a SQLite set of 500 issues followed (2026-03-23).
  - Source: BIRD-Interact, BIRD-bench team, undated (seen 16 Nov 2026), https://bird-interact.github.io/ [type: other]; BIRD news, https://bird-bench.github.io/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the BIRD-Interact site gives about 24% and 18% on Lite c-/a-Interact and about 16% on Full; LiveSQLBench-Base-Lite has 270 tasks)

C54. DABStep (Adyen with Hugging Face) tests multi-step data-analysis agents on 450+ payments-domain tasks that mix synthetic CSV/JSON data with business-rule documents; at launch the best model solved about 16% of the hard tasks.
  - Details: Easy and hard levels; data includes a synthetic payments dataset of about 138k transactions (fraud rates deliberately elevated), 1,000 scheme fee structures, merchant category codes and merchant data, a readme and a manual of business rules; factoid answers scored without a judge model (numeric tolerance, fuzzy string match, element-wise lists). Hard-set launch scores: o3-mini about 16%; DeepSeek R1 about 13% (extrapolated); Claude Sonnet about 12%; DeepSeek V3 about 6%; reasoning models first scored 0% with a standard ReAct prompt. Current leaderboard not read.
  - Source: DABStep: Data Agent Benchmark for Multi-step Reasoning, Hugging Face and Adyen, 2025-02-04, https://huggingface.co/blog/dabstep [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the post says the business data is synthetic with intentionally elevated fraud rates, so "real payments tasks" overstated it; added the fee-structure count.

### Risks: data leaks and wrong answers

C55. An agent that reads untrusted text while holding broad database privileges can be turned into an exfiltration tool: in the Supabase MCP demonstration, instructions planted in a support ticket made a coding agent copy a secrets table into the ticket thread.
  - Details: Cursor agent with Supabase MCP running SQL as `service_role`, which bypasses row-level security; the attacker filed a ticket with instructions; the developer asked the agent to review open tickets; the agent read the `integration_tokens` table (dummy secrets) and posted it where the attacker could read it; the support role itself could not access that table. Mitigations: scope the server to one project (`project_ref`), set `read_only=true`, restrict tool groups (`features`), review tool calls that touch sensitive tables or write data out; a prompt-injection filter cannot grant or restrict database permissions, so it only supplements these.
  - Source: Supabase MCP can leak your entire SQL database, General Analysis, 2025-07-08, https://www.generalanalysis.com/blog/supabase-mcp-blog [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (actual title recorded above; the page notes the guidance was reviewed 2026-10-21 without rerunning the demo, and that read-only mode blocks the write but still allows reads the role can perform)

C56. EchoLeak (CVE-2025-32711) showed zero-click data theft from an enterprise retrieval assistant: a crafted email that Microsoft 365 Copilot later retrieved carried instructions that leaked data through automatically fetched URLs.
  - Details: CVSS 3.1 base 9.3, Critical (AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:L/A:N); CWE-74 (injection); published 2025-06-11; record describes AI command injection letting an unauthorized attacker disclose information over a network. Per the case-study paper, the chain evaded Microsoft's cross-prompt-injection (XPIA) classifier, bypassed link redaction with reference-style Markdown links, used auto-fetched images, and abused a Microsoft Teams proxy allowed by the content security policy. Proposed mitigations: prompt partitioning, input and output filtering, provenance-based access control, strict content security policies, least privilege.
  - Source: CVE-2025-32711 record, CVE Program (CNA: Microsoft), 2025-06-11, https://cveawg.mitre.org/api/cve/CVE-2025-32711 [type: other]; EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System, Reddy and Gujral, 2025-09-06, https://arxiv.org/abs/2509.10540 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

C57. Prompt-to-SQL (P2SQL) injection: when middleware turns user prompts into SQL, crafted prompts can make the LLM issue unintended queries; the attacks worked across all seven LLMs tested.
  - Details: LangChain-based applications found highly susceptible; four defenses proposed as LangChain extensions and validated on a real-world application. ICSE 2025 (47th IEEE/ACM International Conference on Software Engineering).
  - Source: From Prompt Injections to SQL Injection Attacks: How Protected is Your LLM-Integrated Web Application?, Pedro, Castro, Carreira, Santos, 2023-08-03 (v4 2025-01-27), https://arxiv.org/abs/2308.01990 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed

C58. Production data agents converge on pass-through identity: the agent may query only what the asking user may query, and it says so when access is missing.
  - Details: OpenAI's agent inherits user permissions and flags gaps or falls back to accessible datasets (C37). Databricks Genie uses the end user's Unity Catalog identity for data but the author's embedded credentials for compute (C42). Cortex Analyst's SQL runs in the customer's warehouse under Snowflake RBAC (the connector's role needs access to the underlying data), but stage READ exposes semantic models (metadata) to users without table access (C41). LinkedIn's SQL Bot uses a group's credentials when the user belongs to an authorized group (C36). Swiggy relies on Snowflake authentication (C39); Uber Finch checks RBAC before execution (C40). Contrast: the Supabase leak ran as a role that bypassed row-level security (C55).
  - Source: Inside our in-house data agent, OpenAI, 2026-01-29, https://openai.com/index/inside-our-in-house-data-agent/ [type: company-blog]; Create and manage a Genie Agent, Databricks docs, 2026-11-05, https://docs.databricks.com/aws/en/genie-agents/set-up [type: docs]; Cortex Analyst, Snowflake docs, undated, https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: Cortex Analyst wording aligned with C41 (the docs describe RBAC on the connector's role, not Analyst running SQL "under the caller's role").

C59. Production teams treat plausible-but-wrong SQL as a primary risk and counter it by making the agent show its work and by adding human checkpoints.
  - Details: Uber: hallucinated tables and columns unsolved; users confirm or edit chosen tables (C33–C34). LinkedIn: guided mode, visible tables and validation checks, "Fix with AI" (C36). OpenAI: the agent states assumptions, links results, asks clarifying questions or applies default time windows (C37). Uber Finch: planned expert "Request validation" for executive answers (C40). Databricks: "Ask for Review" routes answers to space admins (C42). Snowflake warns that long conversations or shifting intent degrade follow-up interpretation (C41). Google lists miscalculated variables, wrong grouping and misread definitions (including when writing complex SQL) as typical errors on ungoverned data (C43).
  - Source: QueryGPT, Uber, 2024-09-19, https://www.uber.com/blog/query-gpt/ [type: company-blog]; Practical text-to-SQL for data analytics, LinkedIn, 2024-12-09, https://www.linkedin.com/blog/engineering/ai/practical-text-to-sql-for-data-analytics [type: company-blog]; Inside our in-house data agent, OpenAI, 2026-01-29, https://openai.com/index/inside-our-in-house-data-agent/ [type: company-blog]
  - Confidence: medium (synthesis across sources). Volatile: no. Relevance: core.
  - Verified: confirmed (LinkedIn's guided mode and table/validation display checked on the cited post)

## Repositories and products

| Name | URL | What it is | Latest version and its date | License | GitHub stars, approximate (date seen) | Notes | Verified (16 Nov 2026) |
|---|---|---|---|---|---|---|---|
| microsoft/graphrag | https://github.com/microsoft/graphrag | Graph-based RAG: LLM entity graph, Leiden communities, global/local/DRIFT/basic search | v3.3.0, 2026-10-08 | MIT | ~36.7k (2026-11-16) | Prompt tuning strongly advised; re-run `graphrag init --force` between minor versions (it overwrites config and prompts); README does not mention LazyGraphRAG | confirmed (GitHub API) |
| HKUDS/LightRAG | https://github.com/HKUDS/LightRAG | Lightweight graph-augmented RAG (EMNLP 2025) | v1.5.8rc1 (release candidate), 2026-11-15; latest non-candidate v1.5.7, 2026-09-02 | MIT | ~40.7k (2026-11-16) | GraphRAG-Bench measured about 100k prompt tokens per query | corrected: added the latest non-candidate release |
| OSU-NLP-Group/HippoRAG | https://github.com/OSU-NLP-Group/HippoRAG | HippoRAG and HippoRAG 2: knowledge graph plus Personalized PageRank retrieval | v1.0.0, 2025-02-27 (last push 2026-10-06) | MIT | ~4.1k (2026-11-16) | Prompt size close to vanilla RAG in GraphRAG-Bench | corrected: release now checked (GitHub API) |
| PeterGriffinJin/Search-R1 | https://github.com/PeterGriffinJin/Search-R1 | RL framework on veRL for training LLMs that interleave reasoning and search | no tagged release seen; last push 2025-11-13 | Apache-2.0 | ~5.6k (2026-11-16) | PPO, GRPO, REINFORCE; BM25, dense, Google/Bing/Brave backends; news: veRL integration (2025-06), SkyRL (2025-07), Tinker (2025-10) | confirmed |
| sunnynexus/Search-o1 | https://github.com/sunnynexus/Search-o1 | Agentic search plus Reason-in-Documents for reasoning models | no release seen; last push 2025-11-17 | MIT | ~1.3k (2026-11-16) | Repo lists EMNLP 2025 (main conference, accepted 2025-08-21) | confirmed |
| AkariAsai/self-rag | https://github.com/AkariAsai/self-rag | Self-RAG training and inference code, 7B and 13B checkpoints | no release seen; last push 2024-05-25 | MIT | ~2.4k (2026-11-16) | Knobs: `threshold`, `w_rel`, `w_sup`, `w_use`, `beam_width` | confirmed (last push added) |
| Alibaba-NLP/DeepResearch | https://github.com/Alibaba-NLP/DeepResearch | Tongyi DeepResearch open agent model (30B-A3B) and framework | model released 2025-09-17; last push 2026-02-27 | Apache-2.0 | ~20.1k (2026-11-16) | ReAct and Heavy (IterResearch) modes | confirmed |
| langchain-ai/open_deep_research | https://github.com/langchain-ai/open_deep_research | Open-source deep research agent on LangGraph | no release checked; last push 2026-08-10 | MIT | ~12.7k (2026-11-16) | README now read: see V7 | corrected: README read |
| vanna-ai/vanna | https://github.com/vanna-ai/vanna | Open-source text-to-SQL library, agent-based since 2.0, that retrieves schema and examples | v2.0.2, 2026-02-02 | MIT | ~23.8k (2026-11-16) | 2.0 adds user-aware permissions and row-level security: see V8 | confirmed |
| Canner/WrenAI | https://github.com/Canner/WrenAI | Generative BI: governed text-to-SQL through a semantic "context layer", served over MCP | wren-v0.18.0, 2026-11-10 | Mixed: Apache-2.0 for code (`core/`, `sdk/`, `skills/`, `examples/`, root files), CC BY 4.0 for `docs/`; AGPL-3.0 reserved for future modules (GitHub shows "Other") | ~18.3k (2026-11-16) | v0.18.0 added a project-bound agent and governed MCP serving | corrected: license read from the LICENSE overview |
| xlang-ai/Spider2 | https://github.com/xlang-ai/Spider2 | Spider 2.0 benchmark code and data (ICLR 2025 oral) | no release; last push 2026-08-12 | MIT | ~0.9k (2026-11-16) | Gold answers public (little gold SQL); authors advise against fine-tuning on gold SQL | confirmed |
| pgvector/pgvector | https://github.com/pgvector/pgvector | Postgres extension for vector search | 0.8.7, 2026-10-01 (0.9.0 unreleased) | PostgreSQL License (GitHub shows "Other") | ~23.7k (2026-11-16) | Filtered approximate search returns fewer rows; iterative scans since 0.8.0 | corrected: date, license and stars checked |
| Azure AI Search agentic retrieval (knowledge bases) | https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview | Managed query planning, parallel subqueries, semantic reranking | REST 2026-04-01 (GA, minimal effort); 2026-08-01-preview | proprietary | n/a | Underpins Foundry IQ; MCP tool `knowledge_base_retrieve` | confirmed |
| Snowflake Cortex Analyst | https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst | Managed text-to-SQL over semantic views | docs undated (2026) | proprietary | n/a | Snowflake points new users to Cortex Agents (V4) | confirmed |
| Databricks Genie Agents (formerly Genie spaces) | https://docs.databricks.com/aws/en/genie-agents/set-up | Managed natural-language-to-SQL agents on Unity Catalog | docs updated 2026-11-05 | proprietary | n/a | Up to 50 tables, views or metric views per agent; user usage free through 2027-01-31 | confirmed |
| Glean platform (Search, Chat, Agents APIs; Docs MCP server; Waldo model) | https://developers.glean.com/ | Enterprise search and agents | Waldo page last updated 2026-04-28 | proprietary | n/a | APIs described as permission-aware; `developers.glean.com/mcp` serves developer docs, not enterprise data | corrected: MCP server role |
| ChatGPT company knowledge | https://openai.com/index/introducing-company-knowledge/ | Multi-source search over connected work apps in ChatGPT | launched 2025-10-23 | proprietary | n/a | Answers only from content the user can access | confirmed |
| Claude Code | https://code.claude.com/docs/en/tools-reference | Coding agent that searches code with exact tools | docs seen 2026-11-16 | proprietary | n/a | Grep on ripgrep; LSP tool; Explore subagent | confirmed |

## Case studies

### Uber QueryGPT (text-to-SQL for operations analysts)
- **What it does:** turns analysts' questions into SQL over Uber's warehouse, which serves about 1.2M interactive queries a month.
- **Architecture:** OpenAI GPT-4 Turbo (1106, 128K context). Narrow LLM agents: an intent agent maps the question to curated "workspaces" (12 system ones plus custom ones) that bound the retrieval; a table agent proposes tables the user accepts or edits; a column-prune agent trims wide schemas; retrieval of tables and verified SQL samples by vector similarity; custom instructions for Uber terms and dates. No long-term memory described. Guardrail: human confirmation of tables. Embedding model and vector store not named.
- **Evaluation:** golden set from real logs with verified intent, tables and SQL; "vanilla" (end to end) and "decoupled" (correct intent and tables supplied) flows; signals: intent accuracy, table overlap, runs, returns rows, LLM-judged similarity to the golden SQL; about 5% run-to-run noise.
- **Reported numbers (company-reported):** about 300 daily active users in a limited release; about 78% of surveyed users said it saved time; estimated about 10 minutes per query by hand vs about 3 minutes.
- **Lessons and failures:** accuracy fell as one flat index grew; LLMs work best as narrow classifiers; hallucinated tables and columns persisted; vague prompts needed a prompt enhancer; a validation agent was planned.
- **Date and URL:** 2024-09-19, https://www.uber.com/blog/query-gpt/
- **Verified:** confirmed (prompt enhancer, custom instructions and the unnamed embedding model and vector store also checked)

### Uber Finch (finance data agent in Slack)
- **What it does:** answers finance questions in Slack with a summary, a breakdown table and optional export to Google Sheets.
- **Architecture:** LangGraph supervisor agent routing to a SQL Writer agent and a Document Reader agent; models (self-hosted and third-party) through Uber's Generative AI Gateway; curated single-table data marts plus a semantic metadata layer; an OpenSearch index of column names, values and natural-language aliases for reliable WHERE clauses; RBAC checked before queries run; live status updates in Slack.
- **Evaluation:** sub-agent tests against expected answers, judging SQL by comparing its result with a golden query's result; supervisor routing tests; end-to-end simulated queries; regression re-runs before prompt or model changes.
- **Reported numbers:** none beyond "within seconds" responses.
- **Lessons and failures:** simple single-table marts make errors easier to fix; ambiguous questions and overlapping tools cause misrouting; planned expert validation for executive answers.
- **Date and URL:** 2025-07-17, https://www.uber.com/blog/unlocking-financial-insights-with-finch/
- **Verified:** confirmed ("within seconds", live Slack status updates and the "intent collisions" lesson checked)

### Pinterest Text-to-SQL in Querybook
- **What it does:** writes SQL in Querybook, Pinterest's open-source SQL tool, over hundreds of thousands of tables.
- **Architecture:** LLM text-to-SQL with schema, dialect and low-cardinality values in the prompt; RAG for table selection: LLM-written summaries of top-tier tables and of past queries embedded in OpenSearch, scores aggregated per table, an LLM re-selects top K of top N; the user confirms tables; streaming over WebSocket. Models not named.
- **Evaluation:** Spider (comparable to published results, judged too easy); retrieval hit rate; production first-shot acceptance and task speed.
- **Reported numbers (company-reported):** hit rate 40% without table documentation, rising to 90% as its weight grew; first-shot acceptance 20% → above 40%; 35% faster SQL task completion (uncontrolled).
- **Lessons and failures:** table discovery is the hard part; most generated queries still needed several iterations; planned query validation and more realistic benchmarks.
- **Date and URL:** 2024-04-02, https://medium.com/pinterest-engineering/how-we-built-text-to-sql-at-pinterest-30bad30dabff
- **Verified:** confirmed (WebSocket streaming, unnamed models, multiple iterations and future work checked)

### LinkedIn SQL Bot
- **What it does:** finds tables, writes and fixes SQL for employees inside the DARWIN data-science platform.
- **Architecture:** multi-agent on LangChain and LangGraph; embedding retrieval over certified and AI-generated table descriptions; knowledge graph of users, table clusters, tables and fields (DataHub metadata, query-log popularity and joins, vetted example queries); LLM re-rankers (20 → 7 tables, then fields); a planner that solves steps incrementally; validators (table and field existence, EXPLAIN); a self-correction agent; intent routing; guided mode; user-defined datasets, instructions and certified examples; access through the user's or a group's credentials.
- **Evaluation:** 130+ benchmark questions across 10 product areas, multiple accepted answers for about 60%, human experts plus an LLM judge (within one point of humans about 75% of the time), automated table/field recall, hallucination rate, syntax, latency.
- **Reported numbers (company-reported):** about 95% of surveyed users rated accuracy "Passes" or better, about 40% "Very Good" or "Excellent"; "Fix with AI" about 80% of sessions; 5–10× adoption after DARWIN integration; used by hundreds of employees.
- **Lessons and failures:** metadata quality and personalization matter more than the model; single-answer benchmarks under-report recall by 10–15%; low-effort features such as debugging help drive usage.
- **Date and URL:** 2024-12-09, https://www.linkedin.com/blog/engineering/ai/practical-text-to-sql-for-data-analytics
- **Verified:** confirmed (guided mode, knowledge-graph node types, automated metrics and customization levers checked)

### Swiggy Hermes (food and grocery delivery)
- **What it does:** lets Swiggy employees ask data questions in Slack and get SQL plus results; the closest public match to the book's food-delivery running example.
- **Architecture:** Slack → AWS Lambda → a Databricks job per request using GPT-4o; per-business-unit "charters" (e.g., Swiggy Food, Instamart, Genie) with their own metrics, tables, columns and reference SQL; staged retrieval (metrics and similar past queries by vector lookup, then tables and columns with split calls for wide tables, then verified few-shot SQL); execute and retry on errors; Snowflake authentication for access control; in-Slack feedback; when a new charter is onboarded, a cron job generates queries for all its metrics and sends them to an analyst for QA.
- **Evaluation:** user feedback for error analysis and analyst QA of queries for newly onboarded metrics; no benchmark numbers.
- **Reported numbers (company-reported):** hundreds of users, several thousand queries, average turnaround under two minutes.
- **Lessons and failures:** one kitchen-sink corpus failed; charters with good metadata and fewer tables performed best; specific prompts beat vague ones; planned a ReAct agent for column retrieval, a knowledge base of historical queries for few-shot examples, and a query explanation layer.
- **Date and URL:** 2024-07-26, https://medium.com/swiggy-bytes/hermes-a-text-to-sql-solution-at-swiggy-81573fb4fb6e
- **Verified:** corrected: the QA of new-metric queries is done by an analyst, not automatically; added the planned historical-query knowledge base.

### OpenAI in-house data agent
- **What it does:** answers internal data questions for 3.5k+ users over 600+ PB and 70k datasets.
- **Architecture:** GPT-5.2; reachable from Slack, web, IDEs, Codex CLI (via MCP) and internal ChatGPT; six context layers (usage and lineage, expert annotations, Codex-derived meaning from pipeline code, institutional knowledge from Slack, Docs and Notion with access controls, memory of corrections, live runtime queries); a daily offline pipeline that embeds context for retrieval; self-correction on suspicious results; reusable workflows; pass-through permissions.
- **Evaluation:** curated questions with hand-written golden SQL; the generated SQL is run and both query and data are compared with the golden output by OpenAI's Evals grader; used as regression tests and production canaries.
- **Reported numbers:** scale figures only; no accuracy rate.
- **Lessons and failures:** overlapping tools confused the agent; prescriptive prompts hurt; meaning lives in pipeline code more than in schemas.
- **Date and URL:** 2026-01-29, https://openai.com/index/inside-our-in-house-data-agent/
- **Verified:** confirmed (reusable workflows and the permission-aware retrieval service for Slack, Docs and Notion checked)

### Vercel d0
- **What it does:** internal Slack agent that answers data questions without analyst help.
- **Architecture:** moved from 17 specialized tools and heavy prompting to Claude Opus 4.5 (AI SDK) exploring the Cube semantic layer's YAML, Markdown and JSON files with grep, cat, find and ls inside a Vercel Sandbox, plus SQL execution.
- **Evaluation:** five representative queries before and after.
- **Reported numbers (company-reported):** 274.8 s → 77.4 s average; 80% → 100% success; about 102k → 61k tokens; about 12 → 7 steps.
- **Lessons and failures:** each tool is a decision taken away from the model; the approach depends on clear naming and documentation; the evaluation is tiny.
- **Date and URL:** 2025-12-22, https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools
- **Verified:** confirmed (the prose says one bash tool; the code sample adds `ExecuteSQL`)

### Anthropic Research (multi-agent search)
- **What it does:** Claude's Research feature, which searches the web and connected sources and writes cited reports.
- **Architecture:** orchestrator-worker: a lead agent (Claude Opus 4) plans, saves its plan to memory, and spawns parallel subagents (Claude Sonnet 4) that search and filter; a CitationAgent attaches sources.
- **Evaluation:** small real-query sets early (about 20), one LLM-judge rubric prompt (0.0–1.0 plus pass/fail), human testing, end-state judging for stateful tasks.
- **Reported numbers (company-reported):** +90.2% over single-agent Opus 4 on an internal eval; tokens explain 80% of BrowseComp variance; about 15× chat tokens for multi-agent; up to 90% less time from parallel tool calls.
- **Lessons and failures:** too many subagents on simple queries, endless searching, duplicated work, SEO content farms, compounding errors in long runs.
- **Date and URL:** 2025-06-13, https://www.anthropic.com/engineering/multi-agent-research-system
- **Verified:** confirmed (end-state evaluation and compounding errors checked; resume-from-failure and rainbow deployments added as V9)

### Claude Code agentic code search
- **What it does:** a coding agent that finds relevant code without a vector index.
- **Architecture:** exact tools (ripgrep-based Grep, Glob, Read, LSP navigation; on macOS, Linux and WSL, `find` and `grep` through Bash by default), CLAUDE.md loaded up front, a read-only Explore subagent with three thoroughness levels.
- **Evaluation:** internal feel and some internal benchmarks when choosing agentic search over RAG (no numbers published); a "Claude Code Agent + Sonnet" entry scores 61.2 on Spider 2.0-Lite.
- **Reported numbers:** none for the RAG comparison.
- **Lessons and failures:** indexes go stale and must be secured; agentic search costs latency and tokens.
- **Date and URL:** podcast 2025-05-07 (year inferred), https://www.latent.space/p/claude-code; tools docs seen 2026-11-16, https://code.claude.com/docs/en/tools-reference
- **Verified:** confirmed

### Cursor semantic search for agents
- **What it does:** gives Cursor's agent a semantic search tool beside grep.
- **Architecture:** custom embedding model trained from agent traces, with an LLM ranking which retrieved content helped at each step.
- **Evaluation:** offline Cursor Context Bench; online A/B on code retention and dissatisfied follow-ups.
- **Reported numbers (company-reported):** +12.5% average offline accuracy (6.5%–23.5%); +0.3% code retention overall, +2.6% on 1,000+ file codebases; +2.2% dissatisfied follow-ups without semantic search.
- **Lessons and failures:** gains are smaller online because many requests need no search; grep plus semantic search is best.
- **Date and URL:** 2025-11-06, https://cursor.com/blog/semsearch
- **Verified:** confirmed

### Glean Waldo (enterprise search planner)
- **What it does:** plans enterprise searches and decides when to stop, then hands off to a frontier model.
- **Architecture:** Nemotron 3 Nano (30B total, 3B active) with LoRA; DPO on production tool-use traces, then RL rewarded on termination and recall against cited documents; tools: Glean Search, employee search, web search, document reader; its signals also route queries to light or heavy reasoning.
- **Evaluation:** latency, tokens and task success inside Glean's harness.
- **Reported numbers (company-reported):** about 250 ms per call vs about 3 s for GPT-5.4 medium; about 50% lower latency and 25% fewer tokens with no quality regression.
- **Lessons and failures:** permission handling not discussed in the post.
- **Date and URL:** 2026-04-28, https://www.glean.com/blog/waldo-launch
- **Verified:** confirmed (the post discusses training data but not permission-aware retrieval)

### Databricks Genie Agents (formerly Genie spaces)
- **What it does:** business users ask data questions in natural language through Genie One; data teams curate Genie Agents.
- **Architecture:** up to 50 Unity Catalog tables, views or metric views per agent; knowledge store (descriptions, synonyms, entity matching, join relationships, SQL expressions); instructions, example SQL and Unity Catalog functions as trusted assets; end-user identity for data access; knowledge mining from positive feedback; Genie Ontology, which the Genie docs describe as mapping business meaning for Genie One and Genie Code.
- **Evaluation:** benchmarks of test questions with expected SQL; "Ask for Review" for human verification.
- **Reported numbers (company-reported):** 4,000+ customers adopted Genie during preview (June 2025); no accuracy numbers found.
- **Lessons and failures:** conflicting instructions reduce reliability because Genie is nondeterministic; SQL expressions beat prose instructions for consistency.
- **Date and URL:** docs 2026-11-05, https://docs.databricks.com/aws/en/genie-agents/tune-quality; GA post 2025-06-12, https://www.databricks.com/blog/aibi-genie-now-generally-available
- **Verified:** corrected: "Genie Ontology connects external knowledge sources" was not supported; the Genie overview (https://docs.databricks.com/aws/en/genie/) says it maps business meaning for Genie One and Genie Code.

### Snowflake Cortex Analyst
- **What it does:** managed REST API that answers business questions with SQL over governed semantic views.
- **Architecture:** semantic views with logical tables, dimensions, facts, metrics, relationships and verified queries; model chosen by Snowflake (Claude Sonnet 4.6 first in the stated order); generated SQL executed in the customer's warehouse at separate warehouse cost, with Snowflake RBAC on the connector's role; stateless multi-turn.
- **Evaluation:** verified queries can be run against Cortex Analyst to measure SQL accuracy and track regressions over time (no published accuracy numbers read; the engineering blog returned 403 to the original researcher).
- **Reported numbers:** none read.
- **Lessons and failures:** long conversations degrade follow-ups; stage READ exposes semantic models to users without table access.
- **Date and URL:** docs undated (2026), https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst
- **Verified:** corrected: execution wording as in C41; the verified-query evaluation loop is now checked on the docs page.

## Interview questions

1. **Our food-delivery support agent must answer "where is my order", issue refunds within policy, and escalate. When should it retrieve policy documents, when should it call order tools, and how do you keep it from looping?** (medium)
   - Outline: structured facts (order status, refund eligibility) come from tools scoped to the signed-in customer, never from retrieval; policy text comes from agentic RAG with citations (e.g., search-result blocks); route by need (no retrieval for chit-chat, one retrieval for a policy question, multi-step only for multi-part issues, as in Adaptive-RAG); grade retrieved passages and rewrite once (CRAG-style), then escalate; hard caps on tool calls, tokens and time (framework defaults such as LangGraph's roughly 10,000-step recursion limit are not a real cap); treat retrieved and customer text as data; evaluate retrieval recall on labeled questions, answer faithfulness and escalation precision.
2. **Compare Self-RAG, CRAG and Adaptive-RAG. Which would you ship with a hosted API model?** (medium)
   - Outline: Self-RAG learns reflection tokens (needs fine-tuning; tunable threshold and critique weights); CRAG adds an external evaluator with web fallback and strip filtering (plug-and-play, extra calls); Adaptive-RAG routes before retrieval with a small classifier (GPT-3.5: multi-step accuracy at 1.46× instead of 3.33× time). With a hosted model, implement routing and grading as LLM or small-model calls in a graph (LangGraph pattern), with budgets.
3. **Your coding agent needs to find code in a 5-million-line monorepo. Grep or embeddings?** (medium)
   - Outline: exact symbols and fresh code favor grep, glob and language-server lookups, with no index to sync or secure (Claude Code's reasoning); concept queries in large repos gain from semantic search (Cursor: +12.5% offline, +2.6% retention on 1,000+ file repos); hybrid is best; cost: agentic search spends latency and tokens; isolate exploration in a subagent to protect the main context; measure on your own repository.
4. **When is GraphRAG worth its cost, and what would you try first?** (hard)
   - Outline: worth it for corpus-wide themes, multi-hop, comparison and temporal questions; not for single-hop facts (RAG wins NQ); costs: LLM extraction at indexing (e.g., 7,702 s vs 135 s), up to about 331k prompt tokens per global query, and about a third of answer entities missing from the graph; try hybrid retrieval and contextual retrieval first, then LazyGraphRAG (0.1% of indexing cost), HippoRAG 2 or DRIFT; evaluate with both answer orders under an LLM judge.
5. **Design a text-to-SQL analytics agent for the operations team of a food-delivery company.** (hard)
   - Outline: domains as workspaces or charters; a semantic layer with governed metrics (delivered orders, refund rate, delivery time), joins and synonyms; table retrieval from summaries, usage and lineage; column pruning; value matching for cities and restaurant names; verified example queries; generation; validation (parse to an AST and reject writes, EXPLAIN or dry run, byte caps, timeouts, LIMIT); execution read-only as the user with row-level security; self-correction on errors and empty results; show SQL and assumptions; feedback and knowledge mining; evaluation by result comparison with golden SQL, decoupled stages, canaries.
6. **How do you evaluate a text-to-SQL agent offline and online?** (medium)
   - Outline: compare execution results with golden queries (handle ordering and numeric tolerance), not SQL strings; allow several accepted answers (LinkedIn: about 60% of questions); stage metrics (intent, table overlap, column recall, hallucination rate, syntax/EXPLAIN pass, latency, cost); decoupled runs to isolate retrieval; calibrate an LLM judge against humans; public benchmarks with caveats (BIRD noise, Spider 2.0 public gold answers, BIRD-Interact for ambiguity); online first-shot acceptance, fix rate and ratings.
7. **How do you make an enterprise search agent permission-aware?** (hard)
   - Outline: ingest ACLs per document and per chunk; resolve groups; filter inside the index with the user's token rather than in app code; watch filtered approximate search (pgvector example: about 4 of 40 rows); handle sync lag (changes apply after the next sync; inherited SharePoint changes need refresh); per-user caches; run tools as the user, not a service account; surface sensitivity labels; audit; red-team cross-user queries (OWASP LLM08:2025 lists cross-tenant leakage in shared vector stores).
8. **Explain how Search-R1 trains a search agent and what can go wrong.** (hard)
   - Outline: rollouts with think/search/information/answer tags against a live retriever; outcome exact-match reward only; mask retrieved tokens because they are not the policy's actions; PPO stable, GRPO faster but can collapse; at most 4 rounds; gains (average EM 0.431 vs 0.304 for RAG on Qwen2.5-7B); risks: under-searching (about 1.7 calls on BrowseComp-Plus), reward hacking, dependence on retriever quality; production analogs: Glean Waldo, Tongyi DeepResearch.
9. **A data agent confidently reports a number that turns out wrong. How do you detect and prevent this?** (medium)
   - Outline: route metrics through the semantic layer; show SQL, tables and assumptions; sanity checks (zero rows, row counts, totals against certified dashboards); clarifying questions or stated defaults; human review for high-stakes answers (Finch); eval sets and canaries; log feedback and convert corrections into verified queries or memory.
10. **Threat-model a retrieval agent that can also call tools.** (hard)
    - Outline: indirect prompt injection through retrieved content (EchoLeak email, Supabase ticket); exfiltration channels (image URLs, links, writes to attacker-visible places, a second MCP server); excess privilege (role bypassing row-level security); poisoned or hidden text in indexed documents (OWASP LLM08:2025); mitigations: least privilege, read-only modes, project scoping, separate handling of untrusted content from privileged tools, approval for writes, egress and CSP controls, provenance-based access control, separate public and private lookups; injection filters only as a supplement; parameterized, validated SQL against P2SQL.

## Common misconceptions

1. **Mistake:** agentic retrieval is always better than single-shot RAG. **Correction:** it multiplies cost and latency; route by need. Multi-step retrieval took 3.33× the time of single-step on GPT-3.5 while Adaptive-RAG matched its F1 at 1.46×; multi-agent research uses about 15× chat tokens. **Source:** Adaptive-RAG (https://arxiv.org/abs/2403.14403); Anthropic (https://www.anthropic.com/engineering/multi-agent-research-system).
2. **Mistake:** a smart agent makes retriever quality irrelevant because it can just search more. **Correction:** on BrowseComp-Plus, GPT-5 went from 55.90% with BM25 to 70.12% with Qwen3-Embedding-8B, and used fewer search calls. **Source:** https://arxiv.org/abs/2508.06600
3. **Mistake:** Claude Code proved embeddings are obsolete for code search. **Correction:** Claude Code chose agentic search for freshness, security and simplicity at a latency and token cost; Anthropic says to add semantic search when you need speed or broader matching; Cursor measured gains from adding semantic search, largest on big repos. **Source:** https://www.latent.space/p/claude-code; https://claude.com/blog/building-agents-with-the-claude-agent-sdk; https://cursor.com/blog/semsearch
4. **Mistake:** GraphRAG is a better RAG. **Correction:** it loses on single-hop facts, adds large indexing and query costs, and its graphs miss about a third of answer entities; it wins on global, multi-hop, comparison and temporal questions. **Source:** https://arxiv.org/abs/2502.11371; https://arxiv.org/abs/2506.05690
5. **Mistake:** text-to-SQL is solved because leaderboards show 80–97%. **Correction:** BIRD's gold SQL has had enough errors to reorder methods; Spider 2.0's gold answers are public; dbt-project tasks top out at 65.6% and interactive BIRD-Interact tasks around 16–17%; production accuracy depends on the semantic layer and metadata. **Source:** https://arxiv.org/abs/2402.12243; https://spider2-sql.github.io/; https://bird-interact.github.io/
6. **Mistake:** if the SQL runs without error, the answer is right. **Correction:** bad joins and filters return empty or wrong results silently; agents must check results (OpenAI's agent investigates zero rows) and evaluations must compare data, not just executability. **Source:** https://openai.com/index/inside-our-in-house-data-agent/; https://www.uber.com/blog/query-gpt/
7. **Mistake:** filtering by permission in application code after retrieval is good enough. **Correction:** post-filtering approximate search returns fewer results (pgvector: about 4 rows for a 10% filter at `ef_search` 40); filters belong in the index with the user's identity, and they lag until the next ACL sync. **Source:** https://github.com/pgvector/pgvector; https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview
8. **Mistake:** a prompt-injection classifier protects a retrieval agent. **Correction:** EchoLeak evaded Microsoft's XPIA classifier; the Supabase analysis notes a filter cannot change database permissions; least privilege, read-only modes and egress controls come first. **Source:** https://arxiv.org/abs/2509.10540; https://www.generalanalysis.com/blog/supabase-mcp-blog
9. **Mistake:** more specialized tools make a data agent more reliable. **Correction:** Vercel's agent improved after cutting 17 tools to file exploration over a documented semantic layer, and OpenAI merged overlapping tools; narrow steps still help when the model or metadata is weak (Uber's 2024 design), so this is a trade-off, not a rule (my reading). **Source:** https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools; https://openai.com/index/inside-our-in-house-data-agent/
10. **Mistake:** comparing generated SQL text with the gold SQL is a fair metric. **Correction:** many different queries are correct; compare execution results and allow several accepted answers (LinkedIn found single-answer benchmarks under-report recall by 10–15%). **Source:** https://www.linkedin.com/blog/engineering/ai/practical-text-to-sql-for-data-analytics; https://www.uber.com/blog/unlocking-financial-insights-with-finch/

## What changed recently

- **RL-trained search agents became normal (2025–2026).** Search-o1 (January 2025), Search-R1 (March 2025; later supported by veRL, SkyRL and Thinking Machines' Tinker), Tongyi DeepResearch (open 30B-A3B, September 2025) and Glean's production Waldo model (April 2026). Prompt-only "agentic RAG" recipes from 2023–2024 are now one option among trained policies.
- **Deep-research evaluation matured.** BrowseComp (April 2025) and the fixed-corpus BrowseComp-Plus (August 2025) replaced older multi-hop QA sets as the reference for search agents; OpenAI's deep-research guide URL now serves its web-search guide, which recommends `gpt-6-astra` with background mode (seen November 2026), and OpenAI shut down the `o3-deep-research` and `o4-mini-deep-research` API models on 2026-07-23 (V5).
- **Multi-agent research systems arrived with explicit cost numbers** (Anthropic, June 2025: +90.2% quality, about 15× chat tokens).
- **Hosted search tools gained in-context filtering.** Anthropic's web search tool added dynamic filtering (`web_search_20260209`, Claude filters results in code before they enter context) and response-inclusion control (`web_search_20260318`) (V10).
- **Managed agentic retrieval and permission features.** Azure AI Search agentic retrieval went from preview (May 2025) to a GA API (`2026-04-01`, minimal effort) with LLM planning still in preview (`2026-08-01-preview`), Foundry IQ, an MCP retrieve tool, and preview document-level ACL, RBAC, Purview-label and SharePoint enforcement (2025–2026).
- **MCP became stateless.** The 2026-07-28 specification removed sessions and the initialize handshake, lets `tools/list` vary by the caller's authorization, and asks clients that aggregate servers to disambiguate colliding tool names such as `search` (V6).
- **The grep-versus-embeddings debate for code.** Claude Code's agentic search (2025), Anthropic's guidance to start agentic and add semantic search when needed (September 2025), Cursor's measured gains from trained semantic search (November 2025), and by late 2026 Claude Code docs describing `find`/`grep` via Bash (embedded `bfs`/`ugrep`) as the Unix default plus an LSP tool and an Explore subagent.
- **GraphRAG matured and was re-examined.** Microsoft GraphRAG reached v3 (v3.3.0, October 2026); LazyGraphRAG moved into Microsoft Discovery (June 2025); systematic studies (2025–2026) showed GraphRAG often loses on single-hop questions and costs far more tokens.
- **Enterprise search became agentic and MCP-based.** ChatGPT company knowledge (October 2025), Glean agents and Waldo (2026), a Glean Docs MCP server for developers, and vendor-run head-to-head evaluations.
- **Text-to-SQL benchmarks moved on.** Spider 2.0 (ICLR 2025) displaced Spider 1.0; by November 2026 its Snowflake track is near saturation (96.70) while dbt tasks reach 65.6; BIRD's best test score is 83.40% (October 2026); BIRD-Interact (ICLR 2026 oral), LiveSQLBench (2025–2026) and BIRD-Critic target interaction, freshness and debugging; BIRD released a cleaned dev split (November 2025) and corrected Mini-Dev (October 2026).
- **RL for SQL.** Arctic-Text2SQL-R1 (May 2025) showed simple execution rewards work; an R1.5 version now sits in Cortex Analyst's model list.
- **Production data agents shifted from fixed pipelines to general agent loops.** 2024 designs (Uber, LinkedIn, Pinterest, Swiggy) used narrow multi-stage pipelines; late-2025 and 2026 designs (Vercel, OpenAI) use few general tools over well-documented semantic layers and code-derived context; Snowflake now steers users from Cortex Analyst to Cortex Agents, which orchestrate Analyst, Cortex Search and custom tools (V4).
- **Semantic layers became the agent interface.** Snowflake semantic views (YAML now legacy) with Cortex Agents recommended; Databricks renamed Genie spaces to Genie Agents within Genie One, with Genie Ontology mapping business meaning (docs, 2026), and added metric views; Looker's semantic-layer claims (May 2025); WrenAI's governed MCP serving (November 2026).
- **Security incidents set the baseline.** EchoLeak (June 2025, CVSS 9.3) and the Supabase MCP leak (July 2025) made least privilege, read-only modes and treating retrieved text as data standard advice; OWASP's 2025 list names vector and embedding weaknesses as LLM08 (V3).

## Open issues

- Both the original researcher's and the verifier's web-search budgets were exhausted, so every check was a direct fetch of a primary page (known URLs, links on those pages, arXiv abstract and HTML pages, GitHub pages and the GitHub REST API). Newer 2026 papers and engineering posts that cannot be reached by known URLs (for example new search-agent RL methods after Tongyi DeepResearch, or 2025–2026 text-to-SQL posts from DoorDash, Instacart, Airbnb or Pinterest) may still be missing.
- Snowflake's engineering blog on Cortex Analyst accuracy returned HTTP 403 to the original researcher, so no Snowflake accuracy numbers are recorded; the Cortex Analyst docs still contradict themselves about default models, and they do not say who triggers execution of the generated SQL.
- DoorDash's support-automation post (relevant to the support-agent case) returned 403 to the original researcher; not retried.
- Aim Security's EchoLeak write-up returned 403; the attack chain comes from the CVE record and an independent arXiv case study.
- The DABStep leaderboard was not read, so its 2026 state of the art is unknown.
- Spider 2.0 leaderboard rows carry no dates and are largely self-reported. The BIRD leaderboard's row dates were readable on 16 November 2026 and matched the claim.
- Search-R1's headline improvement differs between versions of the paper (41% on the abs page vs 24% in the HTML abstract for the 7B model).
- No Databricks Genie accuracy numbers or benchmark scoring rules were found.
- The Claude Code RAG-to-agentic-search account comes from a podcast transcript; the episode year (2025) is inferred. The date when Claude Code dropped dedicated Glob and Grep tools from the Unix default was not found.
- Vendor numbers (Glean, Cursor, Vercel, Microsoft's "up to 40%", Google's "two thirds", Anthropic's contextual-retrieval figures) are company-reported and not independently replicated; Vercel's test used five queries; Microsoft's evaluation page was not read; Azure's cost example uses a hypothetical rerank price.
- Whether LazyGraphRAG ships in the open-source GraphRAG repository was not established (neither the README nor the docs home page mentions it), and what GraphRAG v3 changed was not verified.
- Resolved during verification: WrenAI's license (mixed Apache-2.0 and CC BY 4.0), pgvector's license (PostgreSQL License), stars and release date (0.8.7, 2026-10-01), HippoRAG's release (v1.0.0, 2025-02-27), the Genie free-usage source, and the status of OpenAI's deep-research models (shut down 2026-07-23).
- Whether Glean exposes a separate MCP server for enterprise data (as opposed to its Docs MCP server) was not checked.

## Verifier's additions

V1. ReAct interleaves reasoning traces with actions, the prompt pattern most agentic-retrieval loops descend from; on knowledge-intensive tasks its only action space was a simple Wikipedia API.
  - Details: Tasks: HotpotQA (multi-hop QA) and FEVER (fact verification); querying the Wikipedia API helped it overcome the hallucination and error propagation that chain-of-thought alone shows (abstract). On interactive tasks ALFWorld and WebShop, prompted with only one or two in-context examples, it beat imitation- and reinforcement-learning methods by 34 and 10 points of absolute success rate. arXiv v1 2022-10-06, v3 2023-03-10 (described on arXiv as the ICLR camera-ready version).
  - Source: ReAct: Synergizing Reasoning and Acting in Language Models, Yao et al., 2022-10-06 (v3 2023-03-10), https://arxiv.org/abs/2210.03629 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

V2. Anthropic's Contextual Retrieval prepends a short, model-written, chunk-specific context to each chunk before embedding it and before BM25 indexing; it cut top-20 retrieval failures by 49%, and by 67% with reranking.
  - Details: Metric: 1 − recall@20 (share of relevant chunks missing from the top 20); baseline failure rate 5.7%; Contextual Embeddings → 3.7% (−35%); plus Contextual BM25 → 2.9% (−49%); plus reranking → 1.9% (−67%). One-time context-generation cost about $1.02 per million document tokens with prompt caching (assuming 800-token chunks and 8k-token documents). For a knowledge base under 200,000 tokens (about 500 pages), the post advises putting it all in the prompt instead of building RAG. Company-reported.
  - Source: Introducing Contextual Retrieval, Anthropic, 2024-09-19, https://www.anthropic.com/news/contextual-retrieval [type: company-blog]
  - Confidence: high (as company-reported). Volatile: no. Relevance: useful.
  - Verified: confirmed

V3. The OWASP Top 10 for LLM Applications (2025 edition) lists "LLM08:2025 Vector and Embedding Weaknesses" as a distinct risk for RAG and agent retrieval: weak access control on vector stores, cross-tenant leakage, embedding inversion, and poisoning through hidden text.
  - Details: Risks: unauthorized access and data leakage; cross-context leaks and conflicting federated sources in shared multi-tenant vector databases; embedding inversion (recovering source text from vectors); data poisoning from insiders, prompts, seeded data or unverified providers; retrieval changing model behavior (for example less empathetic answers). Mitigations: fine-grained, permission-aware vector stores with logical partitioning by access level; validate and authenticate sources and audit for hidden content; tag data by classification when combining datasets; immutable logs of retrieval activity. Example: hidden white-on-white instructions in a résumé steer a RAG screening system.
  - Source: LLM08:2025 Vector and Embedding Weaknesses, OWASP GenAI Security Project, 2025 edition, https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed

V4. Snowflake Cortex Agents orchestrate structured and unstructured retrieval in one plan-act-reflect loop: Cortex Analyst for SQL over semantic views, Cortex Search for documents, plus custom tools, all under the caller's Snowflake privileges.
  - Details: Tools: Cortex Analyst (SQL over semantic views), Cortex Search (unstructured), custom tools (stored procedures and UDFs), and others such as code execution, Data to Chart, agent skills, MCP connectors, web search and analytical search (public preview). Access: requires the `SNOWFLAKE.CORTEX_USER` or `SNOWFLAKE.CORTEX_AGENT_USER` database role plus privileges on the agent and on each tool's objects; if the caller's role cannot use a tool, the run continues with the tools it can access. Billing: orchestration and Analyst by tokens, Cortex Search by index size and lifetime, custom tools by warehouse. Monitoring: threads, logs, traces, end-user feedback and evaluations. The Cortex Analyst page recommends moving to Cortex Agents (C41).
  - Source: Cortex Agents, Snowflake documentation, undated (2026 footer), https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed

V5. OpenAI shut down its dedicated deep-research API models (`o3-deep-research` and `o4-mini-deep-research`, including their 2025-06-26 snapshots) on 2026-07-23, recommending `gpt-5.6-sol` instead, and shut down the Assistants API on 2026-08-26 in favor of the Responses and Conversations APIs.
  - Details: Deprecation notice for the deep-research models dated 2026-04-22; the Assistants API notice was dated 2025-08-26. This explains why the old deep-research guide URL now serves the web-search guide (C18) and why hosted `file_search` (C3) should be described as a Responses API tool.
  - Source: Deprecations, OpenAI (API docs), undated (seen 16 Nov 2026), https://developers.openai.com/api/docs/deprecations [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed

V6. The MCP specification revision 2026-07-28 sets rules that matter for retrieval servers: structured results, authorization-dependent tool lists, name-collision handling for multiple `search` tools, and a stateless protocol.
  - Details: Tool results may carry `structuredContent` (any JSON value, conforming to an optional `outputSchema`), and a tool returning structured content SHOULD also return the serialized JSON in a text block for backward compatibility (the shape OpenAI's `search`/`fetch` contract uses, C3). `tools/list` MUST NOT vary per connection but MAY vary by the authorization on the request (for example only the tools the caller's scopes permit). Clients that aggregate servers may see collisions such as two servers each exposing `search` and SHOULD disambiguate, for example by prefixing a server identifier, not by the non-unique `serverInfo` name. Tool annotations MUST be treated as untrusted unless the server is trusted. The revision removed protocol-level sessions, the `Mcp-Session-Id` header and the `initialize` handshake (each request carries its protocol version and capabilities in `_meta`), so cross-call state uses explicit server-minted handles; list results carry `ttlMs` and `cacheScope` caching hints; Roots, Sampling and Logging are deprecated.
  - Source: Tools, Model Context Protocol specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/server/tools [type: spec]; Key changes, MCP specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/changelog [type: spec]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed

V7. LangChain's open_deep_research is a configurable open-source deep-research agent on LangGraph that ranked sixth on Deep Research Bench (RACE 0.4344) in August 2025; its earlier supervisor-researcher multi-agent design now lives in a legacy folder.
  - Details: Stages with separately configurable models (defaults): summarization `openai:gpt-4.1-mini`, research, compression and final report `openai:gpt-4.1`; each model must support structured output and tool calling. Search: Tavily by default, native web search for Anthropic and OpenAI, full MCP compatibility. Deep Research Bench: 100 PhD-level tasks (50 English, 50 Chinese) across 22 fields, scored by RACE with an LLM judge (Gemini). Results table (costs as listed in the README): defaults 0.4309 ($45.98), Claude Sonnet 4 0.4401 ($187.09), the submitted run 0.4344 ($87.83, #6 on 2025-08-02), GPT-5 0.4943 (added 2025-08-07). Legacy: a plan-and-execute workflow with human-in-the-loop planning, and a supervisor-researcher multi-agent version with parallel researchers.
  - Source: open_deep_research README, LangChain, undated (seen 16 Nov 2026), https://github.com/langchain-ai/open_deep_research [type: repo]
  - Confidence: high (as reported in the README). Volatile: yes. Relevance: useful.
  - Verified: confirmed

V8. Vanna 2.0 (v2.0.0 on 2025-11-19; v2.0.2 on 2026-02-02) re-architected the popular open-source text-to-SQL library as an agent framework with user identity carried through every layer.
  - Details: An app-supplied User Resolver turns cookies or JWTs into a user with group memberships; tools declare access groups and check them automatically; identity flows through system prompts, tool execution and SQL filtering; row-level security filters results per user; per-user audit logs and quotas (through lifecycle hooks); a prebuilt `<vanna-chat>` component streams tables, charts and progress. The API is agent-based instead of the old `VannaBase` class methods.
  - Source: vanna README, Vanna AI, undated (seen 16 Nov 2026), https://github.com/vanna-ai/vanna [type: repo]; releases, https://api.github.com/repos/vanna-ai/vanna/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed

V9. Running long research agents in production needs durable execution: Anthropic resumes agents from the point of failure instead of restarting them, and ships updates with rainbow deployments so running agents are not broken mid-task.
  - Details: The post says agents are stateful and errors compound, so it combines model-side adaptation to tool failures with retry logic and regular checkpoints; rainbow deployments shift traffic gradually from old to new versions while both run; for agents that change persistent state, it evaluates the end state rather than turn-by-turn paths.
  - Source: How we built our multi-agent research system, Anthropic, 2025-06-13, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed

V10. Anthropic's hosted web search tool is the reference server-side search tool for Claude agents: three versions, dynamic filtering that runs inside code execution, always-on citations, and per-search pricing.
  - Details: Versions: `web_search_20250305` (basic), `web_search_20260209` (adds dynamic filtering: Claude writes and runs code that filters results before they reach the context window; `allowed_callers` defaults to `["code_execution_20260120"]`, and `["direct"]` turns filtering off), `web_search_20260318` (adds `response_inclusion`, where `"excluded"` drops consumed result blocks from the response). Parameters: `max_uses` (per turn; failed searches count), `allowed_domains` or `blocked_domains` (not both, else HTTP 400), `user_location` (approximate). Citations are always on; `cited_text` holds up to 150 characters and does not count toward tokens; `encrypted_content` must be passed back unchanged in multi-turn conversations. Errors come back inside an HTTP 200 response as `web_search_tool_result_error` with codes such as `max_uses_exceeded`. Price: $10 per 1,000 searches plus tokens for retrieved content. Dynamic filtering is not eligible for zero data retention or HIPAA, and Google-managed Google Cloud and Azure-hosted Foundry deployments get only the basic version.
  - Source: Web search tool, Anthropic (Claude Platform docs), undated (seen 16 Nov 2026), https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed

## Dropped or unverified claims

No claim was dropped: all 59 claims were traced to a primary source that supports their core statement. Sub-details the sources did not support were corrected in place rather than dropped:

- C1: `grade_documents` described as a node (it is a conditional-edge function).
- C7: the cost example's rerank price is labeled hypothetical in the docs.
- C28: the "chunk-level references not filtered" warning applies to sensitivity labels.
- C29: "B-tree index when the filter is very selective" was the researcher's gloss; the README calls a filter-column index the starting point for exact search.
- C30: `https://developers.glean.com/mcp` is a Docs MCP server for developer documentation, not an enterprise-data MCP server.
- C31: three connectors listed "at launch" arrived later in launch week.
- C41 and C58: "runs it ... under the caller's role" is not stated; the docs say the SQL is executed in the customer's warehouse with RBAC on the connector's role.
- C42: the pricing fact came from a page other than the ones cited; Genie Deep Research was not available at GA.
- C47: the online-RL result carries an authors' caveat.
- C52: DivSkill-SQL was implied to rank second on Spider 2.0-Lite; it ranks fourth.
- C54: DABStep's data was described as real; it is synthetic.
- Case studies: the Swiggy QA step is analyst-run, not automated; "Genie Ontology connects external knowledge sources" was unsupported and was replaced with the docs' description.
