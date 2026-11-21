# Review of the chapter plan "Agentic systems" (`agentic-systems`)

Reviewed 16 November 2026. Inputs: `outline.md` (the plan), the 60-item must-know checklist in `README.md` §2, `STYLE.md`, `templates/chapter-template.qmd`, the 29 `*.verified.md` research files, and the book as it stands (`chapters/*.qmd` and the built PDF `_book/The-MLE-Interview-Handbook.pdf`).

## Bottom line

The plan is accurate, well sourced and built around the right design case. Its main problem is size: as written it would print at roughly 105 to 125 pages, not the 88 it budgets. Before drafting, it needs four kinds of change, in this order:

1. **Cut to fit.** Re-budget from measured sibling chapters and cut about a third of the facts in How it works, plus one listing and two comparison tables. Moving material into Going-deeper boxes doesn't help, because those boxes print in full (recommendation 1).
2. **Fix the worked example.** The AI side and the human queue assume different traffic peaks (the staffing answer doubles once they agree). The latency budget is faster than the plan's own measurements. Policy v12 contradicts the book's help-center articles in four places and has no rule for two of the three problems in the opening complaint. The model still types the refund amount. The 45 minutes can't hold what's scripted, and there is no safety segment (recommendations 2 to 6).
3. **Fix the code and coverage.** The chapter's central claim (code, not the model, decides money) has no listing. Nine checklist items have no home. One listing's expected output is wrong, and the policy checks would read the wall clock (7 to 10).
4. **Polish.** Teaching order, repeats of other chapters, fashionable content, question coverage, notation clashes and a few overstated sources (11 to 17).

**What I checked, and how** (anything marked "my estimate" or "my reading" below is inference):

- I recomputed every number in the plan with a script: tokens, cache accounting, costs, rate limits, horizons, pass^k, confidence intervals, breach probability, jitter, retry multiplication, routing, latency sums and memory scores. Erlang C I checked with my own implementation. Every figure reproduces for its stated inputs. The problems in 2 and 3 are in the inputs, not the arithmetic.
- All 41 cross-reference targets the plan names (the `@sec-…` ids and `@fig-mlsd-framework-clock`) exist in `chapters/*.qmd`.
- I re-ran the citation check independently. The plan's body makes 1,205 claim references, and none points to a dropped or missing claim. I confirmed the checker does flag known dropped claims, such as gap1-01 C5 and 12-cases-support C59.
- I measured printed pages per section for three sibling chapters, using the PDF's outline (table in 1).
- I read the help-center article texts in `chapters/vector-search.qmd` that the plan says policy v12 is built on.
- I ran `asyncio.run()` and a top-level `await` under the book's own Jupyter engine (nbclient 0.11.0, ipykernel 7.4.0).
- I cross-checked the plan's Anthropic API facts against the Claude API reference skill (cached 3 November 2026). Prices, forced `tool_choice`, sampling parameters, the cache multipliers and lifetime, the 20-block lookback and the parallel-tool-result rules all agree, except one multiplier (16).

---

## Recommendations, most important first

### 1. Re-budget the pages from measured sibling chapters, and cut facts rather than boxes

**Now.** The plan budgets 88 pages: How it works 43, worked example 13, In code 10 (seven listings), practical notes 4, comparisons 3, questions 6, and mistakes, cheat sheet and reading 4. Its fallback is "cut from Going-deeper boxes and the benchmark table first", and open decision 7 suggests moving the benchmark table into a Going-deeper box.

**The evidence.** These are printed pages per section, measured from the built PDF:

| Section | `vector-search` (98 pp) | `efficient-inference` (98 pp) | `mlsd-framework` (58 pp) | This plan |
|---|---|---|---|---|
| How it works | 42 (17 subsections) | 52 (19) | 27 (10) | 43 (16) |
| Worked example | 3 | 2 | 11 (the 45-minute dialogue) | 13 |
| In code | 30 (11 listings) | 21 (6 listings) | 5 (3 listings) | 10 (7 listings) |
| Practical notes | 3 | 3 | 3 | 4 |
| How it compares | 2 | 2 | 1 | 3 (4 tables) |
| Interview questions | 6 (12 questions) | 6 (12) | 4 (11) | 6 (12) |
| Mistakes, cheat sheet, reading | 7 | 7 | 4 | 4 |

- **How it works.** The two siblings' How-it-works sections hold about 730 sentences and 78 to 83 citations each, at 310 to 375 words a page. The plan's How it works carries about 396 citation groups, roughly one sourced fact each, and its outline text alone runs 10,600 words. House-style prose ("concrete case first", "walk through every formula", "one idea per sentence") usually runs 1.5 to 2 times an outline. That gives 16,000 to 21,000 words, or about 45 to 60 pages.
- **In code.** Seven listings at the siblings' 1.7 to 3.5 pages each come to 12 to 25 pages.
- **Worked example.** The framework chapter's dialogue took 11 pages for 3,600 words and one figure. This one has more turns, four tables and two figures, so 15 to 18 pages.

**My estimate** is 105 to 125 printed pages as planned. That is above the longest chapter so far (`monitoring-mlops`, 102 pages). The fallback can't close the gap. STYLE.md says Going-deeper boxes are "collapsed on the web, printed as a box", so only deleting a box saves paper. The plan's ten boxes plus the benchmark table come to roughly 6 to 7 pages. Moving the benchmark table into a box saves nothing in print.

**Change.** First decide whether 70 to 90 pages is a hard limit. The book's rule (CLAUDE.md, "Full depth first") favors length, while this task asks for at most 90. If 90 is the limit, budget like this:

| Section | Plan | Revised |
|---|---|---|
| Opening box and 60-second answer | 2 | 2 |
| Intuition | 3 | 3 |
| How it works | 43 | 42 |
| Worked example | 13 | 14 |
| In code | 10 | 12 (six listings; see 7) |
| Practical notes | 4 | 4 |
| How it compares | 3 | 2 |
| Interview questions | 6 | 6 |
| Mistakes, cheat sheet, reading | 4 | 5 |
| **Total** | **88** | **90** |

These cuts save roughly 7 to 8 pages in How it works (rough savings in brackets; most are argued in later recommendations):

- 5.10 protocols, without the commerce protocols, personal-agent product names and governance, and with a six-line auth box (1 page).
- 5.16, linking to GRPO instead of re-deriving it (0.5; see 11).
- 5.8 merged into 5.7, without the generative-agents scoring example, which is the plan's own decision 7 (1).
- No "many agents at scale" box (0.5).
- A six-row benchmark table (1).
- Four incidents instead of eight in 5.12, and its defense numbers as a five-row table (1).
- Vendor handoff APIs reduced to one sentence in 5.13 (0.5).
- 5.7's GPU-cache box and most of "retrieval as a tool" replaced by links (1).
- 5.1 without Google's five levels, Microsoft's three levels and most of the METR box (0.5).
- 5.15 without capacity product names and renames (0.5).

Outside How it works:

- Move Tables 2 and 4 into 5.9 and 5.10 in place of prose (1.5 pages).
- Cut voice in 8.4 to half a page (1).
- Merge two pairs of listings (see 7).

If the draft still runs long, cut further from the catalogs in 5.12 and 5.15, never from the worked example or evaluation (the plan's own rule). If you keep full depth instead, expect about 110 pages and change the opening box's reading time from "about 2.5 hours" to "about 3 hours".

### 2. Use one traffic-peak assumption for the AI and for the human queue

**Now.** The estimate table sizes the AI at 5 times the 24-hour average ("×5 at the dinner peak = 58/s") and says the framework chapter's 3 times "under-provisions food delivery". A spare common mistake repeats that. The Erlang C box (the queueing formula for staffing the human team) assumes "10% of those in the peak hour". That is 2.4 times the 24-hour average.

**Why it matters.**

- **The two assumptions contradict each other.** At 5 times the average, the peak hour carries 21% of a day's contacts, not 10%. Keep the box's other inputs (9-minute handling): 600 contacts an hour become 1,250. The offered load (arrivals per hour times handle time in hours) becomes 187.5 instead of 90. To answer 80% of contacts within 20 seconds, Erlang C then needs about 199 agents, 221 with an 85% occupancy cap, and about 369 scheduled at 40% shrinkage (my calculation). The box says 99, 106 and 177, which is right for its own inputs.
- **The research measures 5 times for orders, not contacts.** gap1-04's summary measures orders on two Grubhub city-days of about 500 orders each, and the busiest hour came to about 5 times the 24-hour average. Its worked estimate (step 5) then uses 3 times as the "book convention" for support contacts and 5 times as a "stress case". It notes that support traffic "really lags orders by 30–60 minutes and is more spread out", and its own interview answer works at 3 times. The plan's 10% comes from a different file (gap2-02 C39).

**Change.**

- **Base and stress case.** Use 3 times as the base for contacts and 5 times as the stress test. The plan's conclusion survives at 3 times: 34.7 conversations a second, 16,700 model calls a minute, and 14.5M uncached input and 2.5M output tokens a minute. That is still over all three limits of Anthropic's Scale tier (10M input tokens, 2M output tokens and 13,000 requests a minute).
- **The Erlang box.** Use the same peak share there. At 3 times, the peak hour is 12.5% of a day, giving a load of 112.5: about 122 agents for 80/20, 133 at an 85% cap and about 222 scheduled (my calculation).
- **The spare mistake.** Scope it to orders ("check the peak factor against your own order curve"), or drop it.
- **Handle time.** The human cost per contact (gap1-04 step 15) assumes 11 minutes and two chats at once. The Erlang box assumes 9 minutes and one contact per agent. Pick one, and say which.

### 3. Rebuild the latency budget from the plan's own measurements

**Now.** The budget has four model calls in a row at 1.0 s each, with 0.7 s to the last call's first token. That gives 4.5 s to the first token of the final reply, or 2.3 s with prefetching and a single remedy tool. Section 5.15 cites the anchors:

- In third-party measurements, fast API models take about 1 to 5 s to their first answer token. gap2-03 C32 lists Haiku 5.5 at low effort at 4.89 s, and the fastest leaderboard models at 1.2 to 1.8 s.
- Fin's median time to start a reply was about 7 s (gap2-03 C33).

**Why it matters.**

- **Below the anchors.** 1.0 s per call, output included, sits below the low end of those anchors, and the plan never says why its agent would start replying faster than Fin. An interviewer will push on exactly this.
- **Not one number.** The figure also changes from place to place: listing 7 uses 4.0 s, and 5.15 opens with "about four seconds".

**Change.** State the per-call assumptions (time to first token with a warm cache, output tokens, output speed) and give a range.

- **Example.** 1.5 s to the first token, plus 60 output tokens at 150 tokens a second, is 1.9 s a call. Four calls plus 0.7 s of tools come to about 8 s (my arithmetic), close to Fin's 7 s.
- **The way down.** Present prefetching, one remedy tool, a small model for routing and a status message within 100 ms as the levers that bring it down.
- **One number.** Use the same figures in 5.15, the worked example, listings 4 and 7, and the latency figure.
- **Voice.** This also makes the voice section consistent. With about 1.5 s to answer a caller, four model calls in a row can't fit. That is why voice agents speak first ("let me check") and run the agent behind.

### 4. Make policy v12 agree with the help-center articles, and resolve the whole opening complaint

The plan says policy v12 is built on the help-center articles in `chapters/vector-search.qmd`, "so the two chapters agree". Checked against those texts:

- **Cancellation has three cut-offs.**
  - The `cancel-order` article: free "until the restaurant accepts it" (policy v12 agrees).
  - The `cancel_order` tool: "works only before a courier is assigned", taken from DoorDash Drive's merchant API (gap2-02 C27).
  - Table 1 and the architecture figure: "cancel before pickup".

  Use the article's rule. Present Drive's HTTP 409 as an example of an upstream API rule the tool has to translate.
- **Never delivered.** The `never-arrived` article says to report it "within 24 hours". Policy v12's never-delivered rows have no time window.
- **Late.** The `late-order` article says the credit is added "automatically". Policy v12 marks it "auto", but the agent must check whether the automatic credit was already paid, or the customer gets it twice. That makes a natural idempotency example.
- **"I think I was charged twice."** This is 5.5's opener, and the ladder figure uses it too.
  - The `double-charge` article says this is usually a temporary authorization hold that disappears within three to five business days.
  - No tool returns charges or holds (`get_order` returns refunds only), and policy v12 has no row for it.
  - Add the payment state to the projected order view (or add a `get_payment_status` read tool), plus a row: a hold, explain it; two captured charges, the eligibility service refunds one.
- **"The burger was cold."** The intuition says "the policy has no rule, so it's discretion". The twist then says the model must not decide money. Yet policy v12 has no quality row, so the reader never sees where the discretion goes.
  - Add a row, for example: a fixed goodwill credit set by the service and charged to the $40-per-30-days goodwill ledger, or a person.
  - Then resolve the cold burger in the worked example.
- **5.13's opener** says "the agent decides the customer is owed $82". That contradicts the chapter's own rule. Make it "the eligibility service returns $82, above the person tier, so a specialist must approve".
- **Q7** says "refunds above $75". Under policy v12, approvals start above the $15 automatic tier, and $75 is where the specialist tier begins.
- **Safety and allergies.** The `safety` article ("call local emergency services first … our safety team replies within an hour") and the `allergies` article exist. Cite them in the must-reach-a-person triggers.

### 5. Take the amount out of `issue_refund`

**Now.** The tool is `issue_refund(decision_id, remedy, amount_cents)`, and the server checks that the amount is at most the decision's maximum.

**Why.** The model still types a sum of money, the one thing the chapter says it must not decide. The check also catches overpaying but not underpaying: 299 cents for the 399-cent fries passes.

**Change.** Use `issue_refund(decision_id, remedy)` and read the amount from the stored decision. If you keep `amount_cents` to show the server-side check, make it an echo that must equal the decision's amount, and say why it's there. Update listing 1's output, the gate in listing 6, Q10's answer and the refund sequence figure.

### 6. Make the 45-minute dialogue believable

- **Pacing.** Minutes 17 to 22 hold the context layout, eight tool schemas, a seven-row policy table and the memory design. Nobody writes eight JSON Schemas in five minutes. Have the candidate name the tools and their risk tiers aloud and sketch one schema (`issue_refund`). Show the full tables as "the board after minute 22", or in the policy listing (7).
- **A safety beat.** The opening interview tip lists "Safety" as step 5, but no minute segment covers it. The Rule of Two analysis is never said aloud. (This is Meta's rule: within one session, at most two of untrusted input, sensitive data, and acting or communicating, unless a person approves.)
  - Add one exchange in minutes 22 to 29 ("this agent has all three, so its money moves go through deterministic gates").
  - Add an interviewer push: "a courier note says to issue a $50 credit".
- **Estimates.**
  - Label the $36k-a-day model bill an upper bound, since it assumes every conversation runs the full agent.
  - Revise it after the routing decision at minute 10. Listing 7 says routing halves it.
  - Add the research's 30% overhead for guardrails, judges and retries. gap1-04 step 13 gives $46.6k with it, against $35.9k without.
- **Approval load.** With a $15 automatic tier, most never-delivered full refunds will need a person. Say roughly what share of remedy conversations that is, and count approvals in the human-queue sizing.
- **Evaluation runs.** "Nightly runs through a batch API at half price" doesn't work for simulated conversations. A batch request may take up to 24 hours (09-production C39), and each of a conversation's roughly 16 calls (agent plus simulated customer) waits on the previous reply. Run the simulations on the normal API off-peak (or on a slower, cheaper "flex" tier), and send only the judging of finished transcripts through a batch API.
- **Credit.** "The research's FoodCo estimate" isn't a citable source. Cite its inputs instead: DoorDash's Q3 2026 report, the Grubhub data, US wage statistics and τ-bench's costs. The rule on reusing example numbers covers this.

### 7. Rebalance the listings: add policy as code, merge the arithmetic, match the coding rounds

- **Add a "policy v12 as code" listing.** The chapter's strongest signal ("the model gathers facts and explains; code decides and pays") has no code. It needs about 30 lines.
  - A pure function `check_refund_eligibility(order, claim, history, now)` returns the decision, maximum, tier, reason code and decision id.
  - A test cell runs property-style checks, such as "a refund never exceeds what was paid", "the automatic tier never pays more than $15" and "a third claim in 30 days returns NEED_EVIDENCE".
  - This gives must-know items 45 to 47 a home (see 8).
- **Fold listing 6 into it.** As planned, listing 6's results are set by construction (the plan says so itself), so the parts worth showing are the gate and the extractor that returns only enum flags. Keep the injection run as a short second cell that calls the same gate, with the outcome table and the breach formula.
- **Merge listing 7 into listing 4.** Both are cost and latency arithmetic.
- **Match the coding rounds.**
  - Turn listing 1's tools into a registry: each name maps to a schema, a function, a risk tier and a timeout.
  - Have listing 1 run one parallel batch with per-call timeouts and a partial failure. The registry and the parallel batch are two of the five coding exercises the research reports (15-interviews, exercises 28 and 31).
  - Listing 3 covers exercise 29 if it's made async (see 10). Listing 5 covers exercise 30.
- **Result: six listings.** They are the loop and registry; validation and repair; retries and idempotency; cost, latency and routing; pass^k; and policy as code with the gate. That's about 12 pages. In 8.1, add a five-row table that maps each reported coding-round prompt to its listing.

### 8. Give the homeless must-know items a home

Item numbers are those of the README checklist.

| Item | What the plan lacks | Suggested home |
|---|---|---|
| 13 | Tree of Thoughts and LATS: searching and backtracking multiply calls and need an environment you can reset [03-planning C9–C10] | one sentence in 5.4's planning paragraph |
| 18 | The long-horizon pattern for coding agents: an initializer session writes a feature list, progress notes and git commits [03-planning C41, C47] | a coding-agent paragraph in 8.2 |
| 26 | τ-bench doesn't check whether the agent tells the truth about its own actions [gap2-01 C29] | one sentence in 5.11; it motivates the worked example's "claims match tool results" check |
| 41 | GraphRAG and its cost (about 331K prompt tokens per global query) [16-agentic-retrieval C23–C27] | one sentence in 5.7 |
| 42 | The text-to-SQL recipe: route to a domain, retrieve candidate tables, prune columns, match values, use verified examples and a semantic layer, validate (parse, dry run, cost cap), run read-only as the asking user, show the SQL [16-agentic-retrieval C33–C37, C41, C44–C45] | a data-agent paragraph in 8.2. Today it's a single table cell, and data agents are a reported design prompt (15-interviews, prompt 5) |
| 43 | Permission-aware retrieval [16-agentic-retrieval C28–C29, V3] | link @sec-vector-search-databases (it already teaches pre- and post-filtering) and add the agent's part: tools run with the end user's identity, and permission changes apply only after the next sync |
| 45 | The one controlled result behind "policy in code": compiling τ-bench's airline policy into guard functions raised pass^1 from 0.450 to 0.685 and pass^10 from 0.227 to 0.500 on 22 policy-violation tasks [gap1-02 C3] | worked example minutes 7 to 10 ("where the LLM stops and code starts") and 5.12 |
| 46 | Where a rule can be enforced. The business service sees trusted facts. A tool gateway sees only the arguments, the clock and the session, so `amount < 500` caps a request but proves no eligibility. Session-scoped caps reset when the caller opens a new session [gap1-02 C1, C17–C18, C20, C25, C33–C36, A1, A5] | one paragraph in 5.12; the architecture figure shows a tool gateway the text never explains |
| 47 | Operating policy as code: Cedar, OPA/Rego or decision tables, chosen by who edits the rules; unit and property tests; equivalence checks on refactors; backtests; shadow rules; logging the policy version and decision id [gap1-02 C5–C9, C12–C15, C22, C49, C51] | the new listing (7), plus two sentences in the worked example |

Three more are only partly covered:

- **Item 10.** The 2026-07-28 MCP revision also deprecates Roots, Sampling and Logging. One line in 5.10.
- **Item 52.** Checking a reply before the customer sees it appears only in the worked example's serving segment, though gap2-01 is a whole research file. Give it a named paragraph in 5.12.
- **Item 21.** Tool guardrails in the OpenAI Agents SDK don't cover handoffs or hosted tools. One clause in 5.9.

### 9. Teaching order: problem before solution, and every term before it's used

- **Show a minimal loop where the loop is taught.** As planned, a reader first sees the loop's code in In code, about 60 pages after 5.5. Put a 12- to 15-line loop with the scripted model in 5.5. Siblings do show code in How it works (`efficient-inference` has nine short visible cells there). Listing 1 stays the full version.
- **Introduce the cast early.** In 5.2, name the support agent's four core tools (`get_order`, `check_refund_eligibility`, `issue_refund`, `handoff_to_human`) with one line each. Then 5.3's bad call isn't the reader's first sight of them.
- **Problem before solution.** Move tool search with deferred loading, programmatic tool calling and `input_examples` from 5.2 to 5.6, after the too-many-tools problem they solve.
- **Caching before cache prices.** 5.2's "about $1,840 a day as cache reads at 0.05×" comes three sections before prompt caching is taught (5.7). Keep the uncached figure there and point forward.
- **Idempotency before approvals.** Swap 5.13 and 5.14. Right now 5.13 has to forward-link to 5.14 to say "approval doesn't make the action run exactly once".
- **Define each term where it first appears:**

| Term | First used in | Explained in | Fix |
|---|---|---|---|
| reward hacking | 5.1 (METR box) | 5.12, 5.16 | define it in 5.5 with the grader-patching example; drop it from the METR box |
| MAST | 5.5 | 5.9 | mention it only in 5.9 |
| JSON-RPC, `isError` | 5.3 | 5.10 | keep 5.3 neutral ("return the failure as a tool result with an error flag"); the MCP detail moves to 5.10 |
| `readOnlyHint`, `destructiveHint` | 5.6 | 5.10 | same |
| OWASP ASI06, memory poisoning | 5.8 | 5.12 | move to 5.12 as "injection that persists", together with 5.7's compaction-summary attack |
| guardrails (OpenAI's input and output guardrails) | 5.9 | 5.12, 5.15 | define once, in 5.12 |
| harness | 5.5 | never | define in 5.1: the code around the model (loop, tools, context, checks) |
| Agent Skills | 5.10, 5.12 | never | one sentence in 5.7 (folders of instructions and scripts loaded only when needed), or drop |
| kill switch | 5.6 | never | one clause |
| idempotent | 60-second answer | 5.14 | use plain words there: "every write is safe to repeat" |

- **Prerequisites.** Add @sec-data-infra-acid, where the book first teaches idempotency keys, to the opening box's "Helpful" list.

### 10. Fix listing details before the hidden checks or CI catch them late

- **Listing 2's expected output is wrong.** Under the plan's strict-style schemas, every field is required. Listing 1's good call passes `evidence_ids=[]`. So the bad call `{"order_id": 4417, "issue": "missing", "item_ids": "fries"}` has five errors, not four, because `evidence_ids` is missing too. Either add `"evidence_ids": []` to the bad call, or print five lines and change 5.3's "Four things are wrong".
- **No wall clock.** Pass a fixed `NOW` into every 48-hour, 24-hour and expiry check, for example `datetime(2026, 11, 16, 19, 5, tzinfo=timezone.utc)`. With `datetime.now()`, the outputs change as the calendar moves, and CI fails months later.
- **If listing 3 goes async.** The reported Sierra prompt asks for async retries with timeouts, so this is worth doing.
  - Under the book's Jupyter engine, `asyncio.run()` raises "cannot be called from a running event loop", while a top-level `await` works. I ran both under nbclient 0.11.0 with ipykernel 7.4.0.
  - Use `await` in the cell, and a simulated clock instead of real sleeps.
  - Add a comment that a script would call `asyncio.run(main())`.
- **Listing 5's figure.** Plot the exact curves, with the sampled estimates as points. For agent A, pass^k is 0.8^k and pass@k is 1 − 0.2^k. For B, both are 0.8. For C, pass^k is 4/(4+k). (pass^k is the chance that all k tries succeed; pass@k the chance that at least one does.) The caption says the lines "all meet at 0.80 for k = 1", but the sampled values are 0.81 and 0.79.
- **Smaller:**
  - Listing 3's seeded 128 duplicates is about 1.5 standard deviations above the expected 111 per 1,000 (my calculation). Print the expected value beside the run.
  - 5.6's raw-versus-projected comparison (2,750 against 520 characters) rests on a payload the researcher made up (the verifier's note on gap2-02 C48). Build both payloads in a hidden cell and count them in code.
  - 5.2's tool-definition arithmetic is 2,286 tokens a call. That makes 18.3 billion tokens and $36,576 a day, not 18.4 billion and $36,800. Print the figures from the code.

### 11. Link to other chapters instead of re-teaching

- **GRPO.** @sec-pretrained-lms-alignment already explains it with the same example: four rewards, two right and two wrong, give mean 0.5, standard deviation 0.5, and advantages of +1 and −1. Drop @eq-agentic-systems-grpo and the worked rewards. Keep one sentence plus the agent-specific points: a group where every rollout passes teaches nothing; tool outputs are masked out of the loss; reward hacking.
- **LLM-judge biases.** @sec-vector-search-evaluation already covers position, verbosity and self-preference bias, with the same citation (`zheng2023judging`). Link it, and spend 5.11's words on what's new: one binary judge per failure mode, true-positive and true-negative rates, kappa, and judges that can be prompt-injected.
- **Idempotency keys.** @sec-data-infra-acid already teaches them ("store it with a unique constraint, and answer a repeat with the original result"), but the plan's cross-link table points only to @sec-data-infra-kafka. Link both. Keep 5.14 on what agents add: keys derived from the decision id, rejecting a reused key with different parameters, resumed approvals and re-run nodes.
- **KV offload, session routing, prefill/decode disaggregation.** @sec-efficient-inference covers all three. Its offload figure is also different: 17 ms per GiB over PCIe Gen5, against the plan's box's 20 ms per GB at 50 GB/s. Keep the agent-trace findings (94 to 99% prefix reuse; pauses spanning five orders of magnitude) and link the rest.
- **The comparison tables.** Table 1 is about who controls the flow, but its fine-tuning column reads "Who decides the steps: (doesn't change the flow)". Drop that column and link the RAG chapter's RAG versus long-context versus fine-tuning table. Tables 2 and 4 restate 5.9 and 5.10, so move them into those sections in place of prose.

### 12. Cut what's in because it's new, not because interviews ask about it

The plan's own stance is "concrete, opinionated and established over hype".

- **Commerce protocols.** ACP, AP2, UCP, x402 and Table 4's commerce column get one sentence at most.
- **Personal-agent protocols.** Poppy 1.0 came out on 13 November 2026, three days before this plan; there's also PACT and "1 in 80 callers". Keep the idea in one sentence in 8.4: customers' own agents now contact support, so give them a channel where the person grants scoped access, and remember that an agent relaying a code proves inbox access, not consent. Drop the names from 5.10 and the wrap-up.
- **AG-UI and the Agentic AI Foundation.** A clause each, or nothing.
- **The "many agents at scale" box.** It's company-reported anecdotes. Cut it, or keep two sentences in 5.9.
- **The benchmark table.** Keep the τ-bench family (with the warning that 2.0 isn't comparable with 1.x), BFCL, SWE-bench Verified against Pro, and one computer-use and one web benchmark. Drop Vending-Bench, GDPval, CRMArena-Pro, MCP-Universe and the Terminal-Bench version details.
- **Vendor handoff APIs.** Amazon Connect's Escalate tool, Zendesk's `passControl`, Twilio's `handoffData`, SIP REFER against INVITE and the User-to-User header: the idea fits one sentence in 5.13, and the names go to 8.4 or out.
- **Trivia.** OpenAI's Priority-to-Fast rename, capacity product names, framework version numbers inside Table 3 (keep those in the Last-checked line), and "dreams".
- **Open decision 2 (vendor names).** I'd describe models by tier in both text and code ("a mid-tier model at $2 and $10 per million tokens") and give one dated price table. Prices age fastest, and one in section 16 is already off (16).
- **The intuition's company list.** Fin, Sierra, Decagon, Salesforce, Stripe, Ramp, Spotify and Uber belong in an In-production callout in 5.1, so the intuition stays on the fries.

### 13. Interview questions: cover what 2026 rounds ask, and stay at twelve

The research's question bank (15-interviews) lists 8 design prompts, 18 concept questions and 5 coding exercises. Between them, the plan's twelve questions touch 13 of the 18 concept questions, two of them only in part. They skip five:

- ReAct versus plan-and-execute.
- Memory design.
- Context engineering for long-running agents.
- Tool design versus exposing a REST API.
- Trusting an LLM judge.

Four of the twelve are about the support agent itself (Q6, Q7, Q10, Q11).

These changes keep the split at 3 easy, 6 medium and 3 hard:

- **Fold Q4 into Q2.** Make strict mode Q2's follow-up: "Does strict mode make the call correct?"
- **Add a medium question in the freed slot.** "Conversations run 40 turns. Quality drops after turn 30, and cost per conversation climbs. What do you change?" The answer covers context rot, clearing old tool results, compaction that keeps the cache warm, memory outside the window, and subagents. Follow-up: "What should the agent remember about a returning customer?" (system facts, not the customer's claims).
- **New follow-ups elsewhere:**
  - ReAct versus plan-and-execute, under Q1.
  - "Would you expose your REST API as tools?", under Q5.
  - "How do you know the judge can be trusted?", under Q6.
- **Reframe Q7.** "What guardrails go around the refund tool, and how do approvals above the automatic tier avoid paying twice?"
- **Q3.** It is labeled easy but includes the C(c,k)/C(n,k) estimator. Move the estimator to its follow-up.
- **Q9.** Lead with the concept. Move "stateless since 2026-07-28, OAuth 2.1 with resource indicators" to the follow-up.
- **Optional: a design question outside support.** Data agents are a commonly reported prompt. If you want one, Q11 is the question to give up, since the worked example's rollout segment already covers a policy change.
- **In 8.1, add a structure for "tell me about an agent you built"** (also a reported prompt): the task and why it needed an agent; the rung; the tools and their tiers; the evaluation and pass^k; one failure found and fixed; cost and latency per task; what you'd change.

### 14. Resolve the notation clashes before drafting

The notation paragraph in section 0 covers some symbols. Several others clash:

- **$P$** is the first call's prompt tokens and also probability: $P(\cdot)$ in `appendices/notation.qmd`, and the plan's own $P(\text{breach})$.
- **$q$** is one attempt's success in 5.5's retry formula and a detector's catch rate in 5.12. The notation paragraph assigns only the second.
- **$r$** is the number of retries (5.5), the τ-bench reward (5.11), cache-read tokens (5.15) and GRPO's rewards (5.16).
- **Others:**
  - $A$: Erlang load and GRPO advantage.
  - $k$: pass^k and the summation index in @eq-agentic-systems-tokens.
  - $p$: per-step success, the pass rate in the standard-error formula, and prices $p_{\text{in}}$ and $p_{\text{out}}$.
  - $n$: trials, $n_{\text{tasks}}$ and $n_{\text{out},i}$.
  - $\rho$: the cache-read multiplier, and Erlang's utilization if the box shows it.
  - $t$: attacker attempts, and the 20-second service-level threshold.

**One way out:**

- **Tokens** as $T$ with subscripts, since $T$ already means a sequence length in the book: the first call's input $T_1$, and uncached, written, read and output tokens $T_{\text{u}}, T_{\text{w}}, T_{\text{r}}, T_{\text{o}}$.
- **Retries** as $a$ attempts that each succeed with probability $p$, so the chance one gets through is $1-(1-p)^a$.
- **The rest.** Keep $q$ for the detector and $R$ for the τ-bench reward, write prices as $\pi_{\text{in}}$ and $\pi_{\text{out}}$, and give occupancy in words.

Write the full table into section 0.

### 15. Say no more than the sources do

- **Opening box.** "Almost every company is now building on LLM agents" and "in most generative-AI and AI-engineering loops in 2026" rest on candidate-reported prep guides. 15-interviews C5 finds that the two best-known model labs' candidate-reported design prompts are about serving and chat products, not agents. Suggested wording: many companies now ship agents, and agent design has joined RAG and chatbot design among the standard generative-AI design prompts (candidate-reported), while model labs' design rounds lean toward serving.
- **"Company-reported".** The plan's rule names seven companies. Widen it to every number a company reports about its own product: Shopify's judge kappa, Notion's memory result, Manus's token ratio, Cursor's harness trim, Anthropic's 90.2%, Vercel's tool cut, and Salesforce's routing and hand-off figures.
- **PCI DSS (8.6).** "Card data never stored after authorization" overstates the rule. gap1-06 C56 says sensitive authentication data (security codes, PINs) may never be stored after authorization, while card numbers may be stored if rendered unreadable. The design consequence stands: keep all card data out of prompts, transcripts and recordings.
- **E-SIGN (8.6).** gap1-06 C3 marks "an agent's confirmed refund can bind the business" as the researcher's inference, and found no case applying the statute to an LLM agent. Say so in the text.
- **Smaller attributions:**
  - Salesforce's 1% to 5% hand-off figures come from its executives' interview with VentureBeat, not from Salesforce's own post (12-cases-support C24).
  - The Lyft post doesn't use the word "switchback" (gap1-08 C41). Keep the book's term, but don't credit it to Lyft.
  - VitaBench's "Pass@4 about 60%, Pass^4 near 0" is from its first release. An update shipped in January 2026 (gap1-01 C49).
  - The 17.2-fold against 4.4-fold error amplification is descriptive. The verifier notes that the paper's fitted coefficient for it isn't significant (05-multi-agent C28).
  - Put Prompt Guard 2's 97.5% catch rate next to the search attack that beat it at over 90% success (10-security C36 and C30).

### 16. Re-check one price

The Claude API reference (cached 3 November 2026) gives Fable 5.2 cache reads at $0.20 per million tokens. That is 0.025 times the input price, not the "0.1× elsewhere" in section 16. Check it on drafting day, along with the other volatile facts.

### 17. Housekeeping

- **Copy the research into the repository before drafting.** The 29 research files, the README, this plan and `sources.bib` live in a session scratchpad under `/private/tmp`. The drafting session may not see it, and the system can clear it. Copy them to `planning/chapters/agentic-systems/research/` so that `sources.md` and `coverage.md` point at files that exist.
- **Back-links from approved chapters** (your call, since these chapters are merged). One sentence each:
  - The "Applications of large language models" row of `mlsd-framework`'s "Adapting the framework to the question" table, and its paragraph on LLM application questions.
  - `vector-search`'s routing step ("needs the order system, through an API call") and its further-reading line on agents.
  - `efficient-inference`'s prefix-caching section, for multi-turn agent traffic.
- **Estimation helpers.** Reuse the framework chapter's helpers (`qps(daily_users, requests_per_user, peak_factor=3)`, `units_needed` and the others in its hidden cell) in the walkthrough cell, the way the Part VI diagram helpers are reused.
- **Trifecta figure.** Define the third circle as "changes state, or sends data anywhere other than the signed-in customer (a rendered link or image counts)". Otherwise the "read-only order assistant" example, which does reply to the customer, falls into all three circles.
- **Cheat sheet.** "(4) cache hit rate is the top cost metric" is Manus's view, and 5.7's own numbers show that cache writes (48%) and output (33%) dominate the bill once caching is on. State the mechanism instead: one changed byte in the prefix makes a conversation about 4 times dearer.
- **A dated example.** Gemini CLI, the source of 5.5's loop-detection example, stopped serving individual users on 18 June 2026. Say "Google's Gemini CLI (2025 to 2026)".
- **An unused key.** Toolformer is on the list of new bibliography keys, but nothing in the plan cites it.

---

## What to keep as it is

- **The arithmetic.** Every number reproduces. Examples: 71,800 input tokens a conversation; $0.1556 against $0.0359 per conversation; pass^3 of 0.357 for 6 successes in 8 trials; horizons of 13.5 and 69 steps; a 64% breach chance at 20 attempts; 49% cheaper with routing.
- **Citation hygiene.** No dropped claim is cited, and the "Do not cite" list is right.
- **Cross-references.** All 41 targets exist.
- **The structure.** It follows the template's section order. A concrete moment from the fries conversation opens each subsection. The twist ("the courier told me I'd get a full refund plus $50") is there. The dialogue reuses the format and clock of @sec-mlsd-framework-example.
- **The design stance.** Workflows first; one agent; code owns money; people approve consequential actions; injection is treated as unsolved.
- **The practicalities.**
  - `jsonschema` 4.26.0 is already installed in `.venv`.
  - The figures use the Part VI helpers at the usual 7.0-inch width.
  - Inline values sit below the cell that defines them.
  - The proposed Common-mistakes opener fits your rule that "I" is used only for the author's own experience.

## Decisions for you

1. **Length.** Cut to about 90 pages (recommendation 1), or keep full depth at about 110.
2. **Vendor names.** Tiers as parameters plus one dated price table (my suggestion), or model names in the text.
3. **Question 11.** Keep the policy-change question, or swap it for a design question outside support.
4. **Approved chapters.** Whether the drafting session may add the back-links in 17.
