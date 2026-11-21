# Sources for Agentic systems: tool calling, agent loops, memory, evaluation & safety (`agentic-systems`)

Primary pages: none. Agents are absent from the author's notes (PLAN.md §1.2 and decision 12), so this chapter has no transcript pages and no E-ids. Its sources are the research dossier in `research/`, built on 16 Nov 2026 by a multi-agent workflow: 29 topic files whose 1,705 numbered claims were each re-read against a primary source (1,249 confirmed, 418 corrected in place, 38 dropped), plus an index, a reviewed outline and a draft bibliography.

Written by hand (not by `tools/gather_chapter.py`, which only knows note pages), 17 Nov 2026.

## How to use these files

- Claims are numbered `C1`, `C2`, … in each file, with verifier additions `V1`… (most files) or `A1`… (04, 07, 13, gap1-02, gap1-05, gap1-06, gap1-07); `10-security` numbers its additions C61–C70. Each claim carries Details, a Source with its date and type, a confidence rating, a "Volatile" flag and a "Verified" line (confirmed, or corrected with what changed).
- Never cite a claim from a file's "Dropped or unverified claims" section. The outline's §0 lists the known traps (DoorDash support-bot internals, Ask DoorDash, *Moffatt v. Air Canada*, Klarna's May 2025 reversal, Riskified's shares, DPD, India's DPDP details, two benchmark scores).
- The research is leads with sources, not facts: open a claim's primary source before relying on it, and re-check every volatile fact on the drafting day. `review.md` logs what was re-checked, with URLs and dates.
- Cited in `coverage.md` and `review.md` as `<file key> C<n>`; a file key is the shortest unique start of the file name (`02-tool-calling`, `gap1-04`).

## The index, the plan and the bibliography

| File | What it holds |
|---|---|
| `research/README.md` | Index of the 29 files with their reliability counts; the 60-item must-know checklist (§2); volatile facts with as-of dates (§3); contested points and where the files disagree (§4); 30 numbers worth remembering (§5); known gaps and what not to cite (§6); which files feed which part of the chapter (§7). |
| `research/outline.md` | The reviewed chapter plan: page budget (about 90 pages), notation table, editorial stance, section-by-section content with claim ids, the worked example's numbers and dialogue beats, six code listings with expected output, 12 interview questions, 12 common mistakes, the cheat sheet, 9 figures, cross-links, volatile facts to date, and 10 open decisions for the author. |
| `research/outline.v1.md`, `research/outline-review.md` | The plan before review, and the review's 17 recommendations (all applied, some with changes, as listed at the end of `outline.md`). |
| `research/sources.bib` | 111 draft BibTeX entries checked on 16 Nov 2026 against the sources and against `references.bib` for duplicates. Entries are verified again before they move into `references.bib`. |

## The 29 research files

| Key | Topic | Claims (kept / dropped) | What the chapter takes from it |
|---|---|---|---|
| `01-patterns` | Workflows vs agents, the five workflow patterns, the agent loop and its stop conditions, guardrails, compounding error | 60 (59 / 1) + 9 additions | the workflow/agent split and its spectrum; Anthropic's five patterns; OpenAI's run loop and approvals; framework turn caps; compounding error and the horizon formula; METR's 80% vs 50% horizons |
| `02-tool-calling` | Function calling in OpenAI Responses and Chat Completions, Anthropic Messages, Gemini; token costs; tool search; strict mode and constrained decoding; chat templates; BFCL; tool design | 60 (60 / 0) + 10 | the round trip and the provider vocabulary table; the hidden tool prompt's tokens; forced tool use and sampling parameters on new Claude models; what strict mode does and doesn't guarantee; schema subsets; open-weight parsers; error results |
| `03-planning` | ReAct, plan-and-execute, ReWOO, LLMCompiler, Reflexion, ToT, LATS, CRITIC; reasoning state across tool calls; effort and overthinking; METR; reward hacking; long-horizon harnesses | 60 (60 / 0) + 10 | planning patterns and their costs; self-correction needs an outside signal; reasoning state passed back; failure modes and guards; the initializer-session harness |
| `04-memory-context` | Context windows and prices; context rot and lost in the middle; write/select/compress/isolate; context editing and compaction; prompt caching at three providers and in vLLM/SGLang; long-term memory designs and benchmarks; memory poisoning | 60 (60 / 0) + 10 | context engineering; the quadratic token growth; prefix-cache rules and multipliers; compaction and clearing; memory types, write policies and the contested benchmarks |
| `05-multi-agent` | Anthropic's research system, Cognition's position, Cursor's harness, Google's 260-configuration study, debate vs voting, MAST, handoffs vs agents-as-tools | 60 (60 / 0) + 9 | when several agents help and what they cost; the evidence against; the handoff/agent-as-tool mechanics and which guardrails run |
| `06-protocols` | MCP roles, primitives and revisions (the stateless 2026-07-28 revision), transports, errors, annotations, OAuth and its attacks, registry; A2A; AG-UI; commerce protocols; Agent Skills | 60 (60 / 0) + 10 | MCP basics and the 2026 shift; tool vs protocol errors; annotations as hints; authorization; attacks; A2A's Agent Card and Task states; the protocol table |
| `07-frameworks` | The five-layer stack: raw APIs, agent SDKs, graph orchestrators, durable execution, managed platforms; versions and defaults as of Nov 2026 | 60 (60 / 0) + 8 | the framework table; checkpoints and interrupts that re-run a node; durable execution; retirements (Assistants API, Agent Builder) |
| `08-evaluation` | Eval vocabulary, capability vs regression suites, state-based grading, pass^k, simulated users, LLM judges, statistics, benchmarks | 60 (60 / 0) + 8 | grading the end state; pass@k and pass^k; the confidence interval of a score; simulator error rates; judge calibration; the benchmark table and its caveats |
| `09-production` | Compounding failure, timeouts, retries and backoff, rate limits, budgets, loop detection, fallback, idempotency, sagas, durable execution, latency, caching, cost, OpenTelemetry, releases | 59 (59 / 0) + 10 | retries at one layer (243x); full jitter; idempotency keys; the cost-per-task arithmetic; latency levers; GenAI spans; release engineering |
| `10-security` | Prompt injection, OWASP lists, the lethal trifecta, the Rule of Two, incidents, vendor and trained defenses, CaMeL, adaptive attacks, guard models, MCP security, sandboxes, supply chain, safety failures | 60 (60 / 0) + 10 (C61-C70) | the injection section: definitions, incidents, the defenses table, the adaptive-attack results, design patterns, sandboxes, failures without an attacker |
| `11-archetypes` | Coding, computer-use, browser and deep-research agents; SWE-agent's interface; Claude Code internals; code as the action | 60 (60 / 0) + 10 | the agent-computer interface; the archetype table in Practical notes |
| `12-cases-support` | Customer-facing agents in production: Klarna, Shopify, Fin, Salesforce, Sierra, the tau-bench family, Uber, Rufus, voice stacks | 59 (49 / 10) + 10 | escalation as a model (Fin); hand-off rates (Salesforce, via its executives' interview); voice latency and the tau-voice gap; outcome pricing |
| `13-cases-internal` | Internal and developer agents: Uber, Stripe, Ramp, Spotify, Pinterest, LinkedIn, Notion, Vercel, Cursor; agent identity and MCP gateways; failure stories | 60 (58 / 2) + 10 | company-reported examples for tool counts, gateways, text-to-SQL and memory |
| `14-training` | Prompt optimization (MIPROv2, GEPA), SFT on tool data, RL with verifiable rewards, GRPO variants, small models, reward hacking | 60 (60 / 0) + 10 | the four levers and the decision rule; zero-spread groups and masked tool outputs; reward-hacking evidence |
| `15-interviews` | What agent interviews ask: rounds, candidate-reported prompts, AI-tool policies, a concept bank of questions | 60 (60 / 0) + 9 | the opening box; the coding-round map; the question bank behind the 12 questions |
| `16-agentic-retrieval` | Retrieval as a tool, Adaptive-RAG, CRAG, IRCoT, trained search agents, grep vs embeddings, GraphRAG, permission-aware retrieval, text-to-SQL | 59 (59 / 0) + 10 | the agentic-retrieval paragraph; permission-aware retrieval; the data-agent recipe (question 11) |
| `gap1-01` | Food-delivery support cases: DoorDash (primary material only), Zomato, Swiggy, Instacart, Uber, Grab and others | 51 (40 / 11) + 8 | food-delivery evidence that money decisions stay in code; Instacart's judge lesson; VitaBench |
| `gap1-02` | Refund policy as code: model/service split, policy languages, AgentCore Policy and gateway limits, research enforcers, framework hooks, conversation structure, Stripe, platforms' refund terms | 60 (60 / 0) + 10 | where a rule can be enforced; the tau-bench guard-code result (pass^10 0.227 to 0.500); session-scoped caps; testing and shadowing policy |
| `gap1-03` | Refund abuse and account security: vocabulary, rules engines, friction vs blocking, original payment method, photo evidence, BOLA, customers' own agents | 57 (53 / 4) + 8 | the decision ladder; velocity keyed to person, device and card; reason codes, never thresholds |
| `gap1-04` | Sizing: order volumes, contact rates, peak factors, conversation lengths, tau-bench token costs, wages, outcome prices, rate limits, a worked estimate | 53 (53 / 0) + 10 | the worked example's estimates and their inputs |
| `gap1-05` | Human handoff: contact-center integrations, queue mechanics, voice transfers, payment capture, approval queues, provider fallback, agent assist | 60 (60 / 0) + 10 | approval queues and their time-outs; handoff packages; cold and warm transfers; agent-assist evidence |
| `gap1-06` | Incidents, liability and 2026 regulation: Cursor's invented policy, NYC MyCity, Project Vend, EU AI Act Article 50, recording consent, PCI DSS, GDPR Article 22, E-SIGN | 59 (53 / 6) + 8 | the rules table; verified incidents in place of *Moffatt* |
| `gap1-07` | Late-2026 freshness sweep: managed runtimes, OpenAI retirements, SDK pre-releases, voice, 2026 incidents, auto-mode approvals | 60 (59 / 1) + 10 | volatile facts and dated examples |
| `gap1-08` | Launch: the ladder from offline gates to full launch, shadow mode's limits, rollout tooling, kill switches, causal inference with a shared human queue, resolution definitions | 60 (60 / 0) + 10 | the launch ladder; switchback-style designs; how vendors define a resolution |
| `gap2-01` | Checking replies before the customer sees them: grounding checks, claimed actions, templates, PII, streaming | 60 (58 / 2) + 9 | the reply-check paragraph; false action claims (o3 61%); streaming caveats |
| `gap2-02` | Contact rates and reasons, delivery APIs and their payloads, Erlang C staffing | 50 (50 / 0) + 8 | the order-tool payload shape; upstream rules a tool must translate; the queueing box |
| `gap2-03` | Serving agent traffic: KV cache across pauses, measured traces, sticky routing, disaggregation, latency budget, rate limits, admission control | 58 (58 / 0) + 10 | the latency anchors; the serving paragraph; capacity and admission control |
| `gap2-04` | Caller and messaging identity: caller ID, STIR/SHAKEN, NIST 2025 guidelines, assurance ladders, AI callers, WhatsApp and SMS rules | 60 (60 / 0) + 10 | identity on every call; voice and messaging in brief |
| `gap2-05` | Fairness and safety-critical escalation: name and language effects, counterfactual tests, must-escalate categories | 60 (59 / 1) + 10 | fairness testing; must-reach-a-person cases |

## Chapters this one builds on (links, not repeats)

`chapters/mlsd-framework.qmd` (the eight steps, the 45-minute clock and dialogue format, the estimation helpers), `chapters/vector-search.qmd` (RAG, its evaluation and failures, routing, and the help-center articles that policy v12 must match), `chapters/efficient-inference.qmd` (prefix caching, TTFT and TPOT), `chapters/data-infra.qmd` (the Part VI diagram helpers, transactions and idempotency keys), `chapters/pretrained-lms.qmd` (alignment and GRPO), `chapters/ab-testing.qmd` and `chapters/monitoring-mlops.qmd`.

## Cross-check references (PLAN.md §5)

- Huyen, *AI Engineering* (O'Reilly, 2025), chapter 6 on agents (`huyen2025aieng`, already in `references.bib`).
- Anthropic, "Building effective agents" (19 Dec 2024), the draft entry `anthropic2024building` in `research/sources.bib`.
