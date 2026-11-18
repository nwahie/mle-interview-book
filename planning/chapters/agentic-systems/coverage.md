# Coverage: Agentic systems: tool calling, agent loops, memory, evaluation & safety (`agentic-systems`)

This chapter has no note pages and no E-ids. Its atoms are (1) the 60 items of the must-know checklist in `research/README.md` §2 and (2) the sections of the reviewed plan, `research/outline.md`. Every atom ends up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason). Section names are the chapter's slugs (`sec-agentic-systems-<slug>`). Audit finished on 17 November 2026: 60 of 60 checklist items and every plan section resolved (100%).

## 1. Must-know checklist (research/README.md §2)


### A. Foundations

| # | Item | Planned home | Status |
|---|---|---|---|
| 1 | Workflow versus agent | spectrum, workflows | ✅ spectrum (agency as a matter of degree); workflows (@tbl-agentic-systems-patterns, Anthropic's five patterns and other vendors' names); intuition (@fig-agentic-systems-ladder) |
| 2 | The loop and its stop conditions | loop | ✅ loop ("When does it stop?": every stop condition, and the four framework defaults dated as of Nov 2026); code-loop (turn cap and repeat detection); mistakes |
| 3 | Compounding error and reliability metrics | spectrum, eval | ✅ spectrum (@eq-agentic-systems-horizon, @fig-agentic-systems-compounding, METR's 50% and 80% horizons); eval (pass^k) |
| 4 | Start simple | spectrum, multi | ✅ short; spectrum (when not to build an agent); multi (rules of thumb); example (minutes 7 to 10) |

### B. Tools and protocols

| # | Item | Planned home | Status |
|---|---|---|---|
| 5 | A tool-call round trip in each major API | tools | ✅ tools (@tbl-agentic-systems-apis: Responses, Chat Completions, Messages, Gemini; server tools as the exception; @fig-agentic-systems-loop); code-loop (provider sketch, not run) |
| 6 | What strict mode guarantees | structured | ✅ structured (constrained decoding, XGrammar and llguidance, what strict mode does and doesn't guarantee, the mixed evidence); code-schema |
| 7 | The cost of tool catalogs | tools, aci | ✅ tools (about 1,210 definition tokens plus the 286-token hidden tool prompt on every call, and what that costs a day); aci (58 tools, about 55,000 tokens; selection limits per vendor; tool search; programmatic calling) |
| 8 | Designing tools for agents | aci | ✅ aci (tool rules; the 536-token raw payload against the 115-token view); tools; protocols (`isError`); code-schema (errors returned as results) |
| 9 | Passing reasoning state back | tools, loop (box) | ✅ loop ("Planning and reasoning inside the model": thinking blocks, reasoning items, thought signatures, DeepSeek; prefill and forced tool choice rejected); tools (API version 2026-10-21 rejects sampling parameters) |
| 10 | MCP and its 2026 revision | protocols | ✅ protocols (hosts, clients, servers; tools, resources, prompts; stdio and Streamable HTTP; the stateless 2026-07-28 revision and its deprecations) |
| 11 | MCP security | protocols, security | ✅ protocols (authorization in one sentence plus the box: OAuth 2.1, RFC 8707 and 9728, no token passthrough; confused deputy, state-handle hijacking, SSRF, tool poisoning, shadowing, rug pulls; annotations untrusted); security |
| 12 | MCP versus A2A | protocols | ✅ protocols (@tbl-agentic-systems-protocols; A2A 1.0.1: Agent Cards, tasks, bindings; when to use which) |

### C. Planning, reasoning, context and memory

| # | Item | Planned home | Status |
|---|---|---|---|
| 13 | Planning patterns and their costs | workflows | ✅ workflows ("Planning before acting": ReAct, plan-and-execute, ReWOO, LLMCompiler, Tree of Thoughts and LATS, replanning) |
| 14 | Self-correction needs an outside signal | loop | ✅ loop ("Self-correction needs a signal from outside"; the verifier reads the refund row) |
| 15 | Tune reasoning effort | loop | ✅ loop (effort as a setting; HAL: equal or lower accuracy in 21 of 36 combinations) |
| 16 | Context engineering | context | ✅ context (Chroma's context-rot study, lost in the middle, RULER; write, select, compress, isolate) |
| 17 | Prompt caching | context | ✅ context (caching rules; @tbl-agentic-systems-prices, the one dated table of model names and prices; cache accounting; @eq-agentic-systems-cost; @fig-agentic-systems-tokens); ops (cache hit rate as a key metric); code-cost |
| 18 | Long-horizon work | context, practical | ✅ context ("Compress and isolate": clearing old tool results, compaction, recitation); practical (long-horizon coding: the initializer session); security (a compaction summary can carry an injection) |
| 19 | Long-term memory design | memory | ✅ memory (memory types; the add, update, delete or no-op write policy; ranked retrieval; consolidation; forgetting and validity; per-user scope; the support agent's memory); security (memory poisoning, OWASP ASI06) |

### D. Multi-agent, frameworks and durability

| # | Item | Planned home | Status |
|---|---|---|---|
| 20 | When several agents help | multi | ✅ multi (Anthropic's 90.2% and 15 times the tokens; token use explains 80% of variance; the 260-configuration study: mean -0.3%, losses of 39% to 70% on sequential planning) |
| 21 | Handoff versus agent-as-tool | multi | ✅ multi (handoff as `transfer_to_<agent>` against `as_tool()`; which guardrails run where); questions (follow-up) |
| 22 | The framework map | compare | ✅ compare (@tbl-agentic-systems-frameworks: raw APIs, agent SDKs, graph orchestrators, durable-execution engines, managed runtimes and their limits); reliability |
| 23 | At-least-once, not exactly-once | reliability | ✅ reliability (at least once, never exactly once: Temporal, LangGraph, OpenAI; keys derived from the decision id; Stripe's design; sagas); code-idempotency |
| 24 | Durable execution and approval waits | reliability | ✅ reliability (durable execution); humans (approval waits that pause with saved state) |

### E. Evaluation

| # | Item | Planned home | Status |
|---|---|---|---|
| 25 | Eval vocabulary and process | eval | ✅ eval (task, trial, grader, transcript, outcome; capability and regression suites; start with 20 to 50 tasks from real failures; read transcripts) |
| 26 | Grade the end state | eval | ✅ eval ("Grade the end state"; τ-bench and τ²-bench; simulated users err in 16% to 47% of conversations; the truthfulness gap); example (minutes 29 to 34) |
| 27 | Calibrate LLM judges | eval | ✅ eval ("LLM judges": one binary judge per failure mode, validated with kappa; position, length and self-preference biases; Shopify's 0.02 to 0.61) |
| 28 | Treat scores as estimates | eval | ✅ eval ("A score is an estimate": about plus or minus 14 points at 50 tasks; a score belongs to a model and harness; @tbl-agentic-systems-benchmarks with version caveats) |

### F. Production and serving

| # | Item | Planned home | Status |
|---|---|---|---|
| 29 | Reliability basics | reliability | ✅ reliability (timeouts; retry only transient errors; full jitter with its formula; one retry layer, 3^5 = 243; the SDKs' own two retries; fallback models with a cold cache); code-idempotency (async retries) |
| 30 | Cost per task | context, ops | ✅ context (@eq-agentic-systems-tokens; input dominates, Manus's 100 to 1; \$0.156 uncached against \$0.036 cached); ops (other cost levers); code-cost |
| 31 | Latency per turn | ops | ✅ ops (@eq-agentic-systems-latency, @fig-agentic-systems-latency, the levers); context (cached prompt: 11.5 s to 2.4 s to first token) |
| 32 | Serving agent traffic | context | ✅ context (Going deeper box "Serving agent traffic on your own GPUs": prefix reuse, KV cache across pauses, session routing until saturation, disaggregation trade-off); ops (self-hosting box); example (minutes 34 to 39, admission control) |
| 33 | Observability | ops | ✅ ops (one trace per run; OpenTelemetry GenAI spans at Development stability; don't record content by default, while the OpenAI Agents SDK does; redact) |
| 34 | Releasing changes | ops | ✅ ops (pinned snapshots, prompts in git, eval-gated CI, deprecation dates); reliability (rainbow deploys); example (minutes 39 to 43) |

### G. Security and safety

| # | Item | Planned home | Status |
|---|---|---|---|
| 35 | Prompt injection with real cases | security | ✅ security (direct and indirect injection; EchoLeak, the GitHub MCP leak, the Supabase ticket, ForcedLeak) |
| 36 | Capability combinations | security | ✅ security (lethal trifecta, Meta's Rule of Two, @fig-agentic-systems-trifecta; exfiltration through a rendered markdown image) |
| 37 | Layered defenses, with the hard boundary named | security | ✅ security (@tbl-agentic-systems-defenses: probabilistic and deterministic layers; @eq-agentic-systems-breach; CaMeL and the dual-LLM pattern; measure with adaptive attackers); code-policy (gate and quarantine simulation) |
| 38 | Sandboxes and permissions | security | ✅ security ("Sandboxes and secrets": containers, gVisor, microVMs; credentials through a proxy; 93% of prompts approved; classifiers approve routine actions and have been bypassed); humans (approval fatigue) |
| 39 | Failures without an attacker | security | ✅ security ("Failures with no attacker": deleted data, edited tests and graders, unintended actions; separation, backups, logging); training (reward hacking) |

### H. Improving the model

| # | Item | Planned home | Status |
|---|---|---|---|
| 40 | Choose the right lever | training | ✅ training (four levers; GEPA against GRPO; SFT; RL with verifiable rewards; distillation; tool outputs masked out of the loss; reward hacking; the decision rule) |

### I. Retrieval and data agents

| # | Item | Planned home | Status |
|---|---|---|---|
| 41 | Agentic retrieval patterns | context | ✅ context ("Retrieval as a tool": Adaptive-RAG, CRAG, IRCoT; BrowseComp-Plus 55.9% to 70.1%; GraphRAG's 331,000 prompt tokens a global query) |
| 42 | Text-to-SQL recipe and risks | practical, Q11 | ✅ practical ("Data agents": the production recipe and the plausible-but-wrong risk); questions (the text-to-SQL question) |
| 43 | Permission-aware retrieval | context | ✅ context (permission-aware retrieval: the end user's identity, sync lag, post-filtering pointer to @sec-vector-search-databases) |

### J. Agent archetypes

| # | Item | Planned home | Status |
|---|---|---|---|
| 44 | Coding and computer-use design choices | practical | ✅ practical (@tbl-agentic-systems-archetypes and @tbl-agentic-systems-coding: action space, environment, feedback; grep against an index; screenshots against the accessibility tree; hooks against instruction files) |

### K. The food-delivery support agent

| # | Item | Planned home | Status |
|---|---|---|---|
| 45 | Split duties for money | security, example | ✅ security (split duties for money); example (minutes 7 to 10: τ-bench policy guard 0.227 to 0.500; minutes 17 to 22 and 22 to 29); code-policy |
| 46 | Where a rule can be enforced | security | ✅ security ("Where a rule can be enforced": service, gateway, framework hooks that may fail open, conversation structure); example (velocity keyed to the person, device and card because a new session starts empty) |
| 47 | Operate policy as code | example, code-policy | ✅ example (minutes 17 to 22: Cedar, OPA and decision tables; tests, equivalence, backtests, shadow mode, decision log; minutes 39 to 43: pushing a policy change); code-policy (5,000 property checks) |
| 48 | Refund-abuse controls | example, code-policy | ✅ example (minutes 17 to 22: the decision ladder in policy v12; velocity counts; original payment method only; reason codes, never thresholds; friction preferred to blocking, Airbnb's loss model); code-policy |
| 49 | Identity on every call | security, practical | ✅ security (signed session identity; the order-ownership check on every call); practical ("Identity on a phone line": caller ID, STIR/SHAKEN, NIST 2025 on SMS codes and voice biometrics, the assurance ladder in code); protocols (step-up) |
| 50 | Handoff mechanics | humans, practical | ✅ humans ("The handoff itself": structured outcome and context package, skills that relax, priority credit, wait estimate or callback); practical ("Transfers": cold SIP REFER against warm; context in a header or by key); example (card digits by keypad, outside the model) |
| 51 | Approval queues | humans | ✅ humans ("Approval queues": the approval item, pause and resume, idempotent execution, time out closed; ASAPP's 30-second and Copilot Studio defaults); example (minutes 34 to 39) |
| 52 | Check the reply before sending | security, example | ✅ security ("Check every reply before the customer sees it": grounding, every action and amount matched to a tool result, o3's 61%, templates, PII, the streaming caveat); example (minutes 22 to 29) |
| 53 | Voice agents | practical | ✅ practical ("Voice and messaging, in brief": three architectures, the 1.2 to 1.5 s budget, end-of-turn models, barge-in) |
| 54 | Define success honestly | example, humans | ✅ example (minutes 7 to 10: verified resolution with recontact, not containment; Fin's 'assumed' and Zendesk's 'verified' resolutions); humans (Salesforce's 1% to 5%; CFPB on doom loops); mistakes |
| 55 | Launch in stages | example | ✅ example (minutes 39 to 43: @tbl-agentic-systems-launch: offline gates, replay, shadow, assist, canary, ramp, holdout, kill switches; time confounding, queue interference, sticky assignment) |
| 56 | Size the system | example, humans (box) | ✅ example (minutes 0 to 7: orders times contacts, 3 and 5 times peaks, calls and tokens, rate limits and spend caps); humans (Erlang C box with shrinkage) |
| 57 | Test for fairness | practical, example | ✅ practical ("Fairness, languages and vulnerable customers": counterfactual pairs, production audits, what a deterministic policy does and doesn't fix); example (minutes 29 to 34) |
| 58 | Must-escalate safety cases | humans, example | ✅ humans (must-escalate cases; high-recall triggers; a holding message at once; recall per language and late in long conversations); example (minutes 0 to 7) |
| 59 | Legal duties of a support agent | practical | ✅ practical (@tbl-agentic-systems-rules: EU AI Act Article 50 from 2 August 2026, GDPR Article 22, PCI DSS, recording consent and the FCC, E-SIGN, disclaimers). *Moffatt v. Air Canada* left out on purpose: its decision text couldn't be read, so the chapter uses the verified incidents (Cursor, MyCity, Fullpath), the alternative the outline offered |
| 60 | Customers' own AI agents | practical | ✅ practical ("Customers' own AI agents": a signed-in channel with scopes; PACT and the Personal Agent Protocol 1.0; inbox access isn't consent) |

## 2. The plan's sections (research/outline.md)

| Plan § | Atom | Planned home | Status |
|---|---|---|---|
| 2 | Opening box with the Last-checked line | opening box | ✅ loop ("When does it stop?": every stop condition, and the four framework defaults dated as of Nov 2026); code-loop (turn cap and repeat detection); mistakes |
| 3 | The 60-second answer; opening tip; short-on-time line | short | ✅ spectrum (@eq-agentic-systems-horizon, @fig-agentic-systems-compounding, METR's 50% and 80% horizons); eval (pass^k) |
| 4 | Intuition: follow one complaint; the ladder figure | intuition, follow | ✅ short; spectrum (when not to build an agent); multi (rules of thumb); example (minutes 7 to 10) |
| 5.1 | What makes a system agentic; harness; when not to build; compounding error and horizons; METR box | spectrum | ✅ spectrum (degree of agency; the harness defined; when not to build an agent, as an interview tip; @eq-agentic-systems-horizon; @fig-agentic-systems-compounding; the METR box) |
| 5.2 | Tool calling end to end; the four core tools; provider table; tool_choice; reasoning state; stop reasons; open-weight templates; 2,286 tokens per call | tools | ✅ tools (the four core tools; @tbl-agentic-systems-apis; `tool_choice`; stop reasons; the "what the model actually sees" box for open-weight chat templates). Departure: tool tokens per call computed from the chapter's real definitions (about 1,210 plus the 286-token hidden prompt), not the outline's 2,286; logged in review.md |
| 5.3 | Structured outputs; constrained decoding; what strict mode guarantees; repair loop; hallucinated calls; masking box | structured | ✅ structured (constrained decoding; strict-mode guarantees and limits; validation and the repair loop; hallucinated calls; the masking-by-hand box) |
| 5.4 | Workflows: five patterns; planning patterns; evidence workflows win; routers; procedures | workflows | ✅ workflows (@tbl-agentic-systems-patterns; planning before acting; the evidence that workflows often win; routers; procedures) |
| 5.5 | Agents: the loop; mini-loop cell; exit conditions; budgets; dollar budget; loop detection; reasoning; self-correction; reward hacking; failure table; retries with a verifier | loop | ✅ loop (the mini-loop cell; stop conditions; budgets including dollars; loop detection; reasoning inside the model, with the reasoning-state box; self-correction; reward hacking defined; @tbl-agentic-systems-failures; retries with a verifier) |
| 5.6 | Tool design: payload counts; rules; tool count; tool search; programmatic calling; examples; code as action; risk tiers and kill switches; upstream rules | aci | ✅ aci (payload token counts; tool rules; tool count; tool search; programmatic calling; examples; code as action; @tbl-agentic-systems-tiers with kill switches; upstream rules) |
| 5.7 | Context engineering and caching: rot; token growth formula; caching rules; the dated price table; cache accounting; compress and isolate; Agent Skills; retrieval as a tool; permission-aware retrieval; serving agent traffic | context | ✅ context (context rot; @eq-agentic-systems-tokens; caching rules; @tbl-agentic-systems-prices; cache accounting; @fig-agentic-systems-tokens; compress and isolate; Agent Skills; retrieval as a tool; permission-aware retrieval; serving agent traffic) |
| 5.8 | Memory: short and long term; reading and writing memory; contested evidence; governance; the support agent's memory | memory | ✅ memory (short and long term; reading and writing memory; contested evidence; governance; the support agent's memory) |
| 5.9 | Several agents: vocabulary; reasons; cost; evidence against; rules of thumb; mechanics; one-vs-several table | multi | ✅ multi (vocabulary; reasons; cost; evidence against; rules of thumb; handoff mechanics; @tbl-agentic-systems-multi) |
| 5.10 | Protocols: table; MCP basics; 2026-07-28; errors and annotations; authorization (box); attacks; A2A; others in a sentence | protocols | ✅ protocols (@tbl-agentic-systems-protocols; MCP basics; revision 2026-07-28; errors and annotations; the authorization box; attacks; A2A; others in a sentence) |
| 5.11 | Evaluating agents: vocabulary; end-state grading; pass@k and pass^k; derivation box; CI of a score; simulated users; judges; process; benchmarks table | eval | ✅ eval (vocabulary; end-state grading; @eq-agentic-systems-passk and @fig-agentic-systems-passk; the derivation box; the interval of a score; simulated users; judges; process; @tbl-agentic-systems-benchmarks) |
| 5.12 | Security: injection; guardrails defined; trifecta and Rule of Two; where a rule is enforced; incidents; exfiltration; persistent injection; defenses table; breach formula; architectural defenses; reply checks; sandboxes; supply chain; failures without attackers; measuring; identity | security | ✅ security (injection; guardrails defined; trifecta and Rule of Two with @fig-agentic-systems-trifecta; where a rule is enforced; incidents; exfiltration; persistent injection; @tbl-agentic-systems-defenses; @eq-agentic-systems-breach; architectural defenses; reply checks; sandboxes; supply chain; failures without attackers; measuring; identity) |
| 5.13 | Reliability: timeouts and retries; full jitter; one retry layer; idempotency keys; at least once; sagas; durable execution; fallback; rainbow deploys | reliability | ✅ reliability (timeouts and retries; full jitter; one retry layer; idempotency keys; at least once; sagas; durable execution; fallback models; rainbow deploys) |
| 5.14 | People in the loop: reasons; approval queues; fatigue; escalation as a model; trapped customers; handoff; degraded modes; agent assist; Erlang C box | humans | ✅ humans (reasons, including must-escalate cases; approval queues; fatigue; escalation as a model; trapped customers; the handoff; degraded modes; agent assist; the Erlang C box) |
| 5.15 | Latency, cost, capacity, observability: latency sum; per-call assumptions; anchors; levers; parallel guardrails; cost formula; other levers; capacity; observability; releases; monitoring; self-hosting box | ops | ✅ ops (@eq-agentic-systems-latency and @fig-agentic-systems-latency; per-call assumptions; levers; parallel guardrails; @eq-agentic-systems-cost; other cost levers; capacity; observability; releases; monitoring; the self-hosting box) |
| 5.16 | Improving the model: four levers; GRPO by link; reward hacking; decision rule | training | ✅ training (four levers; the Going deeper box on GRPO, linking @sec-pretrained-lms-alignment; reward hacking; the decision rule) |
| 6 | Worked example, minutes 0 to 45: requirements and estimates; framing; data; context and tools (the board: tools, policy v12); architecture; offline evaluation; serving; rollout and monitoring (launch ladder, policy-change push); wrap-up | example | ✅ structured (constrained decoding, XGrammar and llguidance, what strict mode does and doesn't guarantee, the mixed evidence); code-schema |
| 7.1 | Listing 1: loop, registry, parallel batch, loop detection; provider sketch not run | code-loop | ✅ code-loop (Tool dataclass, registry, a concurrent batch with per-call timeouts and partial failure, five stop conditions, a separate trace printer; `ScriptedModel` shown in loop; the async provider sketch with `eval: false`) |
| 7.2 | Listing 2: validation and repair | code-schema | ✅ code-schema (a validator, the repair loop, and the jsonschema cross-check) |
| 7.3 | Listing 3: idempotent refunds and async retries | code-idempotency | ✅ code-idempotency (1,000 refunds over a lossy network, with and without keys; async retries with full jitter that retry only transient errors and honor `retry-after`) |
| 7.4 | Listing 4: cost, latency, routing | code-cost | ✅ code-cost (token and cache accounting, cost, peak load and rate limits, latency, routing on an intent mix) |
| 7.5 | Listing 5: pass@k and pass^k | code-passk | ✅ code-passk (unbiased estimators; three simulated agents; exact curves) |
| 7.6 | Listing 6: policy v12 as code, gate, extractor, injection run | code-policy | ✅ code-policy (policy v12 as pure functions; 5,000 property checks; the gate with no amount argument; the courier-note extractor; the injection run) |
| 8.1 | Design-round checklist; coding-round map; 'tell me about an agent you built' | practical | ✅ practical (the design-round checklist; @tbl-agentic-systems-coding for coding rounds; "Tell me about an agent you built") |
| 8.2 | Adapting the design: archetype table; long-horizon coding; data agents | practical | ✅ practical (@tbl-agentic-systems-archetypes; long-horizon coding; data agents) |
| 8.3 | Debugging table | practical | ✅ practical (@tbl-agentic-systems-debug) |
| 8.4 | Voice and messaging; identity on a phone line; transfers; customers' own agents | practical | ✅ practical (voice architectures and latency; identity on a phone line; transfers; messaging; customers' own agents) |
| 8.5 | Fairness, languages and vulnerable customers | practical | ✅ practical (fairness, languages and vulnerable customers) |
| 8.6 | Rules that shape the design (not legal advice) | practical | ✅ practical (@tbl-agentic-systems-rules, marked as not legal advice) |
| 9 | How it compares: one call / workflow / agent; frameworks by layer | compare | ✅ loop ("Planning and reasoning inside the model": thinking blocks, reasoning items, thought signatures, DeepSeek; prefill and forced tool choice rejected); tools (API version 2026-10-21 rejects sampling parameters) |
| 10 | Twelve graded interview questions | questions | ✅ protocols (hosts, clients, servers; tools, resources, prompts; stdio and Streamable HTTP; the stateless 2026-07-28 revision and its deprecations) |
| 11 | Common mistakes with the opener for a chapter without notes | mistakes | ✅ protocols (authorization in one sentence plus the box: OAuth 2.1, RFC 8707 and 9728, no token passthrough; confused deputy, state-handle hijacking, SSRF, tool poisoning, shadowing, rug pulls; annotations untrusted); security |
| 12 | Cheat sheet | cheatsheet | ✅ protocols (@tbl-agentic-systems-protocols; A2A 1.0.1: Agent Cards, tasks, bindings; when to use which) |
| 13 | Further reading | reading | ✅ workflows ("Planning before acting": ReAct, plan-and-execute, ReWOO, LLMCompiler, Tree of Thoughts and LATS, replanning) |
| 15 | Nine figures: ladder, compounding, loop, tokens, passk, trifecta, architecture, refund, latency | figures | ✅ loop (effort as a setting; HAL: equal or lower accuracy in 21 of 36 combinations) |
| 16 | Volatile facts dated as of November 2026 | throughout; review.md | ✅ context (Chroma's context-rot study, lost in the middle, RULER; write, select, compress, isolate) |
| 17 | Open decisions for the author | review.md, hand-over | ✅ context (caching rules; @tbl-agentic-systems-prices, the one dated table of model names and prices; cache accounting; @eq-agentic-systems-cost; @fig-agentic-systems-tokens); ops (cache hit rate as a key metric); code-cost |
