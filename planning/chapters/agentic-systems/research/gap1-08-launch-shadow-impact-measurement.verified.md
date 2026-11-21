# Launching a support agent: shadow mode, staged rollout and measuring real impact
Researched 16 November 2026. Fact-checked 16 November 2026: every cited source was fetched and read directly. Web search was unavailable during the check (the session's shared search budget was already used up), so newer sources were reached only through cited, linked or index pages (for example the Sierra blog index, GitHub releases, Statsig's and Nugget's own sites).

## What a candidate must know

A refund-capable support agent launches as a ladder of shrinking risk, not one A/B test:

1. **Offline gates in CI.** LLM-simulated customers, mocked tools and pass^k (all k trials succeed) block bad changes.
2. **Replay or backtest.** Run the new version on recorded conversations. Verbatim replays diverge once the agent answers differently (my inference), so teams seed simulators with real customer goals (Shopify, Sierra, Decagon).
3. **Shadow or dark launch.** The candidate sees live traffic, but its replies aren't shown and its write actions don't run. It measures cost, latency, policy decisions and agreement with staff, never anything needing the customer's reaction (Microsoft ExP). AWS calls this `LOG_ONLY` for tool policies; Uber tunes agent guardrails this way.
4. **Assist mode.** Staff see AI drafts or proposed refunds and approve them. This is the "approver" or "consultant" level of autonomy.
5. **Canary or split-traffic release.** A small, low-risk slice first: Salesforce began with 10% of authenticated users (an English-only cohort, per VentureBeat [secondary]), under 150 conversations in week one, all reviewed by hand.
6. **Ramp.** Expand by intent, language, market, channel and customer segment. Guarded rollouts pause or revert automatically when a metric regresses, and rainbow deploys let in-flight conversations finish on the old version.
7. **Full launch.** Keep monitors on every conversation, a holdout, and a kill switch for each write tool.

The definitions decide the answer:

- **Containment (deflection)** means no human touched the conversation.
- **Resolution** is vendor-defined: Fin's *assumed* (customer left) vs *confirmed* (customer said it helped); Zendesk's *contained* vs LLM-*verified*; Salesforce separates immediate customer-initiated hand-offs from failures.
- A very low hand-off rate can be a warning sign, not a success (Salesforce, about 1% before it fixed access to people, per executives interviewed by VentureBeat [secondary]).
- Pair resolution with guardrails: recontact on the same order within a window, CSAT or AI-scored sentiment, refund dollars per order, a false-refund rate from audits, and policy-violation rate.

The statistics have traps:

- **Before/after comparisons** confound the change with time: model updates, seasonality and the agent's own fast early iteration.
- **Peeking** inflates false positives; use sequential tests (LaunchDarkly).
- **Triggered analysis** counts only conversations that reached the changed step (Decagon), so unaffected traffic doesn't dilute the effect.
- **Sticky assignment** keeps each conversation on one variant, even when a new agent version ships mid-test.
- **Interference.** Bot and human arms share one human queue, so customer-level randomization can be biased. Switchback (alternating time windows) or market-level designs trade lower bias for higher variance.
- **Novelty and learning effects.** Customers learn to type "agent", and short tests can reward agreeable but harmful behaviour (OpenAI's sycophancy rollback).
- **Matched designs** help when randomizing is impractical, e.g. Fin's embedding-matched ATET (average treatment effect on the treated).

Write tools need controls the model can't argue with:

- Rate each tool's risk, and run refunds through deterministic policy code.
- Enforce per-order, per-customer and per-day caps in the refund service. Session-scoped gateway rules reset when a new session starts.
- Put a permanent kill-switch flag on every write tool, and limit who can flip enforcement off.
- Release immutable snapshots that include the knowledge base, so rollback is instant.

After launch, offline evals and even good A/B results miss regressions:

- Shopify's fine-tuned agent matched offline but activated 35% fewer workflows in a 1% test.
- Anthropic's evals missed infrastructure bugs that hit up to 16% of Sonnet 4 requests in the worst hour.
- Watch the intent mix with topic clustering, and monitor every conversation with LLM judges.
- Re-check those judges against fresh human labels, with staff-to-staff agreement as the ceiling.
- Keep a business metric as a guardrail whenever you optimize against a judge.

Verifier's note on this section: changed three lines. The Salesforce canary line now says the English-only detail comes from VentureBeat and that Salesforce's own story says the conversations were reviewed by hand. The Anthropic figure is now scoped to Sonnet 4 requests in the worst hour. The 1% hand-off figure is marked as an interview quote reported by VentureBeat. Everything else here restates checked claims below.

## Claims

C1. Microsoft's Experimentation Platform (ExP) team names four experiment patterns for LLM features, grouped under "Launch an LLM Feature" (dark mode, 0-1) and "Post Launch" (shadow, 1-N). A "shadow experiment" computes treatment and control responses for the same users but shows only the control, so it can compare only metrics that need no user reaction.
  - Details:
    - **Dark mode (launch):** loads new components without displaying anything, to check performance and reliability.
    - **0-1 experiment (launch):** a controlled rollout of feature versus no feature, confirming there is enough GPU capacity and that the product OEC (overall evaluation criterion) and guardrail metrics are not hurt.
    - **Shadow experiment (post-launch):** run before exposing a change that alters the response users see. Pairing the arms on the same users cuts variance and allows paired-sample t-tests. It can compare GPU utilization (cost), performance and latency, responsible-AI metrics, and prompt metrics that don't depend on user engagement. It can't measure anything that needs a user's response, such as engagement or satisfaction.
    - **1-N experiment (post-launch):** an ordinary A/B test of later changes.
    - **Scope:** written for LLM features generally, not agents specifically.
  - Source: How to Evaluate LLMs: A Complete Metric Framework, Microsoft Research (Experimentation Platform), 27 September 2023, https://www.microsoft.com/en-us/research/group/experimentation-platform-exp/articles/how-to-evaluate-llms-a-complete-metric-framework/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026; the shadow-experiment limitation is stated in the article.
  - Verified: corrected: added the article's launch vs post-launch grouping (shadow sits under "Post Launch" and is meant for changes to a feature that has already launched) and its full list of shadow-comparable metrics, which also includes prompt metrics that don't depend on engagement, not only cost, latency and responsible-AI metrics.

C2. In classic ML serving, a shadow test copies live requests to a candidate model while only the production variant answers. The candidate's outputs can be logged for offline comparison, and AWS positions this for operational checks such as latency and error rate before promotion.
  - Details:
    - SageMaker AI deploys the shadow variant on the same endpoint for a set duration, with a live dashboard; shadow responses are discarded or logged.
    - Incompatible endpoint types: serverless, asynchronous, multi-model, multi-container, Marketplace containers, and Inf1 instances.
    - This is general ML practice and predates agents.
  - Source: Shadow tests, Amazon SageMaker AI Developer Guide, AWS, undated, https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

C3. Uber tunes the runtime guardrails on its production agents with shadow-mode deployment, replay of recorded traffic and per-agent calibration. Teams measure false blocks against false allows before a policy is enforced.
  - Details:
    - **Why per-agent:** uniform thresholds either broke legitimate work (too strict) or weakened protection (too loose), so Uber calibrates each agent to its behaviour and risk profile.
    - **Replay:** recorded interactions are replayed against candidate guardrails and updated policies as new attacks appear.
    - **Tracing:** a unified execution trace links agent actions, tool calls and guardrail decisions. Prompt and response content is included only when needed, with redaction, access limits by sensitivity, and set retention periods.
    - **Not covered:** no error rates, staged rollouts or kill switches.
    - **Why it matters:** this is the only primary source found that explicitly describes shadow mode for LLM agents, and it concerns guardrails, not answer quality.
  - Source: Securing AI Agents: Lessons From Real-World Deployment, Uber Engineering, 6 November 2026, https://www.uber.com/us/en/blog/securing-ai-agents/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the post also names the Uber AI Registry and Agent Guard; it gives no figures, and retention periods are not quantified).

C4. Amazon Bedrock AgentCore Policy has a built-in shadow mode for agent tool-call rules. In `LOG_ONLY` mode the gateway evaluates each tool call and logs whether it would be allowed or denied, but lets it through; in `ENFORCE` mode it blocks.
  - Details:
    - The setting is `policyEngineConfiguration.mode` on the gateway.
    - **Security warning (from AWS):** anyone with `bedrock-agentcore:UpdateGateway` can switch a gateway from `ENFORCE` to `LOG_ONLY` or remove the policy engine. No separate permission or condition key protects the mode, so grant UpdateGateway only to trusted principals.
    - Policies are written in Cedar or Dogwood (or in natural language that is converted and validated).
    - Decisions are logged to CloudWatch for audit.
  - Source: Policy enforcement modes, Amazon Bedrock AgentCore Developer Guide, AWS, undated, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-enforcement-modes.html [type: docs]; Policy in Amazon Bedrock AgentCore, AWS, undated, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: both pages read 16 Nov 2026.
  - Verified: confirmed (removing the engine means setting `policyEngineConfiguration` to null; natural-language authoring generates candidate policies, validates them against the tool schema and uses automated reasoning to flag over-permissive, over-restrictive or unsatisfiable rules).

C5. AgentCore temporal policies can cap money-moving tool calls using session history: counts and sums over earlier calls, or a required earlier approval. The history is per session, though, and the caller supplies the session ID, so a new session starts a new count.
  - Details:
    - **Operators:** `formerly within`, `since within`, `count` and `sum`.
    - **Docs example:** permit `disburse_payment` only if `approve_claim` returned approved for the same claim within the last hour.
    - **Quotas:** 20 temporal policies per engine, 3 temporal operators per policy, and a maximum window of 24 hours.
    - **Session ID:** sent in the `x-amzn-bedrock-agentcore-policy-session-id` header. When a temporal policy exists, requests without it fail.
    - **Changing policies:** adding or updating a temporal policy invalidates open sessions, which then fail with HTTP 409 ConflictException.
    - **Rollout:** temporal policies can run in `LOG_ONLY` before promotion to `ENFORCE`.
    - **Regions:** not offered in some, for example Hyderabad, Milan and N. California.
    - **My inference for a refund agent:** enforce per-customer and per-day refund caps in the refund service itself, and treat session policies as an extra layer.
  - Source: Temporal policies, Amazon Bedrock AgentCore Developer Guide, AWS, undated, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-temporal.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026; the per-session reset is stated under Security considerations.
  - Verified: confirmed (on 16 Nov 2026 the Regions without temporal policies are Hyderabad, Malaysia, Thailand, Milan and N. California; a missing session ID fails with a validation error; more gotchas are in V1).

C6. When Fin replaced its language-detection model, it ran a production A/B test with the old FastText model as control and then audited the cases where the two models disagreed.
  - Details:
    - **Coverage:** the new model made predictions on about 6 percentage points more messages.
    - **Audit of the extra predictions:** an LLM judge rated a random sample of them over 99% accurate.
    - **Disagreements:** on messages both models labelled, they disagreed in under 1% of cases, and there the new model was 20 points more accurate.
    - **Model:** described in production only as "RoBERTa-based". Offline, on about 6K held-out LLM-labelled examples, XLM-RoBERTa scored macro F1 89.81 against 80.15 for FastText (DistilBERT Multilingual was also tried).
    - **Training data:** pre-trained on about 800K labelled examples drawn from FineWeb2, then fine-tuned on about 100K LLM-labelled Fin conversations from apps that allow their data to be used for training. Tail languages were topped up by translating English messages so each of the 45 supported languages has at least 2K examples. The post doesn't say the conversations were anonymized.
    - **Language rules:** Fin replies in the detected language if the workspace supports it, otherwise falls back to the browser locale, then to the workspace default.
    - **Outcome:** no customer-reported wrong-language issues after full rollout. Company-reported.
    - **Why it matters:** the same disagreement audit fits shadowed refund decisions. Review only the cases where the new decider and the incumbent (staff or the old bot) differ.
  - Source: Building a Better Language Detection Model for Fin, Fin AI Research, 11 September 2025, https://fin.ai/research/building-a-better-language-detection-model-for-fin [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: corrected: removed "anonymized" (the post says only that data came from apps that permit training use); added the FineWeb2 pre-training data and translation top-up; the production model is named only as "RoBERTa-based" (XLM-RoBERTa was the best offline candidate); the control was FastText; the outcome is "no customer-reported issues".

C7. Fin tested its context "selectors" offline on a held-out week of production traffic, using the decisions of the full-prompt production model as gold labels. It then ran live A/B tests against a full-prompt control. When it needs fresh unbiased training labels, it turns selection off for a small fraction of traffic, so the production models see the full configuration.
  - Details:
    - **Offline recall and filter rate:** Guidance 0.97 and 0.57 (top-10 shortlist); Data Connectors 0.95 and 0.44; Procedures 0.95 and 0.74.
    - **Empty results:** 61% of planning calls returned an empty plan, and 84% of procedure relevance checks found nothing applicable.
    - **Online results:** resolution rate was unchanged for connectors and procedures and dipped slightly for Guidance. Citation rate rose, and cost and latency fell. Effect sizes were withheld.
    - **Failure mode:** the Guidance selector fails open, falling back to the full set on error or timeout.
    - **Label slice:** periodic ("when fresh labels are needed"), with the share of traffic not stated. It is a label-collection slice, not a standing holdout.
    - **Lesson:** following configured guidance more faithfully can lower single-turn resolution, so resolution rate and policy adherence are different goals. Company-reported.
  - Source: How Fin Scales Customer-Defined Behaviour, Fin AI Research, 25 September 2026, https://fin.ai/research/how-fin-scales-customer-defined-behaviour [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: corrected: the selection-off slice is turned on when fresh labels are needed, not kept as a standing holdout; its size isn't given. All numbers confirmed.

C8. Shopify's Sidekick team uses ground-truth sets sampled from real merchant conversations instead of hand-curated golden sets. A merchant simulator replays the goals of real conversations against candidate systems, and human–human agreement is treated as the ceiling for an LLM judge.
  - Details:
    - **Labelling:** at least three product experts label each conversation.
    - **Judge calibration:** Cohen's kappa rose from 0.02 to 0.61, against a human baseline of 0.69. A judge is trusted once reviewers can't tell its labels from human ones when the two are swapped.
    - **Reward hacking seen:** opt-out hacking (explaining why it can't help), tag hacking and schema violations. Syntax validation then rose from about 93% to about 99%.
    - **My inference:** agreement between an agent's proposed refunds and staff decisions should be judged against staff-to-staff agreement, not against 100%.
  - Source: Building production-ready agentic systems: Lessons from Shopify Sidekick, Shopify Engineering, 26 August 2025, https://shopify.engineering/building-production-ready-agentic-systems [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the post also reports agreement as Kendall tau and Pearson correlation, and judge–human correlation rising from 0.66 to 0.75 on average).

C9. Decagon builds its pre-release regression suites from production conversations, and its simulations are wired into CI/CD so each agent version is tested before it merges.
  - Details:
    - **Regression suite (Jul 2025):** replay of historical conversations, single- and multi-turn simulations, and integration tests that check whether the agent triggers downstream tools correctly.
    - **Layered guardrails (same post):** before the conversation, those tests; during it, a bad-actor intent model, customer escalation rules, brand-voice constraints and a supervisor model; after it, Watchtower review.
    - **Test generation (Jun 2026):** the Duet assistant generates tests from AOPs (agent operating procedures) and production conversations, and the platform updates or removes tests that agent changes make obsolete.
    - **CI/CD:** simulations run across branch, staging and production, before merge. The post doesn't say whether a failing simulation blocks a deploy.
    - **Grading:** checkpoints give each simulation a staged arc that shows where it succeeded or failed and how severe each issue is (no named levels), and assertions replace rigid checklists.
    - **Numbers:** no pass rates published.
  - Source: Designing layered guardrails for reliable AI agents, Decagon, 29 July 2025, https://decagon.ai/blog/designing-layered-guardrails-for-reliable-ai-agents [type: company-blog]; The next generation of simulations, Decagon, 30 June 2026, https://decagon.ai/blog/the-next-generation-of-simulations [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: corrected: softened "CI/CD gates" to "integrated into CI/CD and run before merge", because the June 2026 post doesn't say a failure blocks deployment; severity is shown per issue but no levels are named; added brand-voice constraints to the in-conversation layer.

C10. Sierra turns reviewed production conversations into regression tests. Each annotated conversation can become a "conversation test" run against mock APIs; thousands run in parallel before each release, and Sierra reruns every live customer's suite when it upgrades its platform.
  - Details:
    - **QA (2024):** customer-experience teams audit a daily sample of conversations in Experience Manager.
    - **Simulations (2025):** mock personas vary language, tech comfort, tone and goal.
    - **Test sources:** SOPs, knowledge bases, historical coaching transcripts and conversation flows.
    - **Judge:** a separate agent grades goal completion, procedure adherence, brand and accuracy.
    - **Gating:** simulations can gate releases in CI through GitHub Actions or the command line.
    - **Scale:** customers run over 35,000 tests a day (vendor-reported).
  - Source: The Agent Development Life Cycle, Sierra, 3 June 2024, https://sierra.ai/blog/agent-development-life-cycle [type: company-blog]; Simulations: the secret behind every great agent, Sierra, 19 August 2025, https://sierra.ai/blog/simulations-the-secret-behind-every-great-agent [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: both read 16 Nov 2026.
  - Verified: confirmed

C11. Hosted tools support replay under other names. LangSmith calls testing a new version on historical data "backtesting" and runs reference-free online evaluators on production traces. Amazon Lex's Test Workbench builds baseline test sets from a chosen time range of conversation logs.
  - Details:
    - **LangSmith:** online evaluators get no reference output, so only heuristics, safety checks, format checks and reference-free LLM judges can run. Sampling rate, filters and spend limits are set per attached project or dataset, not per evaluator.
    - **Lex:** imports text files "up to 50k" (the docs don't give the unit) and up to 5 hours of audio, and runs against pre-production or production bots. It measures intent and slot performance, so it suits pre-LLM bots.
  - Source: Evaluation concepts, LangSmith docs (LangChain), undated, https://docs.langchain.com/langsmith/evaluation-concepts [type: docs]; Generate a test set for Test Workbench, Amazon Lex V2 Developer Guide, AWS, undated, https://docs.aws.amazon.com/lexv2/latest/dg/test-sets.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: niche. Verification: both read 16 Nov 2026.
  - Verified: corrected: the Lex limit is stated as text files "up to 50k" without a unit, not "50k text lines"; the pre-production/production and intent/slot statements come from the Test Workbench overview, https://docs.aws.amazon.com/lexv2/latest/dg/test-workbench.html.

C12. The strongest causal evidence on AI in support comes from a staggered rollout of an AI assistant to about 5,200 human support agents (5,179 in the NBER revision of November 2023; 5,172 in arXiv v2 of November 2024, the QJE version). Access raised issues resolved per hour by 14% on average in the NBER abstract and by 15% in the arXiv v2/QJE abstract. The NBER abstract puts the gain for novice and low-skilled agents at 34%; the v2 abstract says less-experienced, lower-skilled agents improved both speed and quality, without a percentage.
  - Details:
    - Customers were more polite and less likely to ask for a manager (arXiv v2 abstract).
    - Employee retention rose (NBER abstract).
    - The most experienced agents saw small speed gains and small quality declines (arXiv v2 abstract).
    - Published in QJE 140(2): 889–942 (2025), DOI 10.1093/qje/qjae044.
    - **Why it matters:** assist-first deployment is a shadow-like stage in which staff filter the AI's output, staggered timing supports difference-in-differences-style estimates, and assistance changes escalation load elsewhere in the support system.
  - Source: Generative AI at Work, Brynjolfsson, Li and Raymond, NBER Working Paper 31161 (rev. November 2023), https://www.nber.org/papers/w31161 [type: paper]; arXiv 2304.11771 v2, 6 November 2024, https://arxiv.org/abs/2304.11771 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core. Verification: both abstract pages read 16 Nov 2026; the 14% vs 15% difference is between versions.
  - Verified: corrected: the agent count differs by version (5,179 in NBER, 5,172 in arXiv v2/QJE), and the 34% novice figure appears only in the NBER abstract; the v2 abstract gives no percentage for novices. Added the QJE DOI.

C13. Assist mode exists as a product stage. Sierra's Live Assist runs on the same foundation as its autonomous agents but works for human staff, and Zomato's Nugget suite pairs an autonomous chat agent with a co-pilot that recommends resolutions to human agents.
  - Details:
    - **Live Assist:** drafts grounded replies, surfaces the next action, and triggers returns or refunds from one view.
    - **Gaps:** neither source publishes acceptance rates or describes assist mode as a formal phase before automation.
  - Source: Live Assist, Sierra, 5 November 2025, https://sierra.ai/blog/live-assist [type: company-blog]; Nugget × Zomato case study, Nugget, last updated 27 July 2026, https://www.nugget.com/resources/zomato-case-study/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: confirmed (Sierra presents Live Assist as a companion to AI agents whose conversations feed back to improve them; Nugget's co-pilot also gives customer profiles, issue diagnosis and auto-summaries).

C14. Salesforce launched Agentforce on help.salesforce.com in fall 2024 with a planned four-week staged rollout. Week one went to 10% of authenticated users and produced under 150 conversations, few enough to read every one. After CEO Marc Benioff called the team too conservative, it switched to rapid iteration.
  - Details:
    - **VentureBeat's interview:** an English-only cohort of logged-in users, about 10% of traffic, 126 conversations in week one (recalled from memory), every one read; launch in October.
    - **Customer Zero page:** describes the start as a pilot with 200 authenticated users over four weeks.
    - **Early review:** conversations ran 8–10 turns. Problems included confusion over "live chat" and product names, a competitor recommendation, over-restrictive answers, outdated 2018 release notes and a robotic tone.
  - Source: Salesforce's AI agent learnings, Salesforce, 24 July 2025, https://www.salesforce.com/news/stories/ai-agent-customer-service-salesforce-learnings/ [type: company-blog]; Salesforce used AI to cut support load by 5%..., VentureBeat, 18 July 2025, https://venturebeat.com/ai/salesforce-used-ai-to-cut-support-load-by-5-but-the-real-win-was-teaching-bots-to-say-im-sorry/ [type: news] [secondary]; Agentforce Customer Zero, Salesforce, undated, https://www.salesforce.com/agentforce/use-cases/customer-zero/ [type: company-blog]
  - Confidence: high (the staged start); medium (exact counts, since the accounts differ). Volatile: no. Relevance: core. Verification: all three read 16 Nov 2026.
  - Verified: confirmed (the Benioff remark is in Salesforce's own story, not in VentureBeat; Salesforce says fewer than 150 conversations were reviewed manually; the English-only cohort, 126 and October launch are VentureBeat [secondary]).

C15. Salesforce then expanded by language and channel. Japanese reached 87% resolution three weeks after it was added; the agent now runs in 7 languages on chat and phone; it passed 1 million conversations (about 45,000 a week) by early July 2025 with resolution around 85%.
  - Details:
    - **Customer Zero page:** 5 million+ conversations, with more than 63% resolved instantly. It defines total conversations as resolved plus user-abandoned plus hand-offs, and "resolved" as Agentforce answering the inquiry.
    - **Context:** the help site gets over 60 million visits and about 2 million support requests a year (Customer Zero page); Salesforce's July 2025 story gives 3–4 million visits a month.
    - **Case volume:** VentureBeat reports a 5% drop.
    - **Caution:** the 85% and 63% figures cover different time windows and may use different definitions. VentureBeat gives 84% for the July 2025 figure.
  - Source: Salesforce, 24 July 2025 (URL as in C14) [type: company-blog]; VentureBeat, 18 July 2025 (URL as in C14) [type: news] [secondary]; Agentforce Customer Zero (URL as in C14) [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026; the Japanese 87% and 5% figures appear only in VentureBeat.
  - Verified: confirmed (Salesforce says "in the 85% range", VentureBeat says 84%; in July 2025 only English and Japanese were live and voice was still in development, so the 7 languages (English, French, German, Italian, Japanese, Brazilian Portuguese, Spanish) and the phone channel come from the later Customer Zero page; Japanese 87% and the 5% drop are VentureBeat [secondary]).

C16. Salesforce learned that a very low hand-off rate was a warning sign. At first about 1% of conversations reached a human, but transcripts showed frustrated customers stuck with the bot; once people were easier to reach, hand-offs rose to about 5% and CSAT rose.
  - Details:
    - Salesforce now hands off as soon as the customer signals they want a person, whether explicitly or through frustration cues.
    - Context carries over so the customer doesn't repeat themselves.
    - Escalation is treated as a normal outcome.
    - **Sources of the numbers:** the 1%, the 5% and the CSAT rise come from executives interviewed by VentureBeat. Salesforce's own story confirms the approach but not the numbers.
  - Source: VentureBeat, 18 July 2025 (URL as in C14) [type: news] [secondary]; Salesforce, 24 July 2025 (URL as in C14) [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (VentureBeat quotes Salesforce's SVP of Digital Customer Success on the 1%, the frustrated customers and the rise to about 5%, and its Chief Digital Officer on CSAT rising in the hybrid approach, with no CSAT figure; the numbers remain [secondary]).

C17. Sierra's 2026 "release governance" treats agent changes like software releases. It separates Experiments, which find the best variant, from split-traffic releases, which ship the winner safely.
  - Details:
    - **Controls:**
      - Agent Checks: a linter with severity levels.
      - Simulations that must pass before a change moves on.
      - Merge approvals by a designated Reviewer role.
      - Canary-style "split traffic releases".
      - Immutable release snapshots that roll back quickly.
    - **Agent Checks examples:**
      - A prompt references an unavailable tool.
      - Instructions conflict.
      - A lookup tool does an action tool's job.
      - A reply works on screen but not on a call.
      - Sensitive lookups have weak authentication.
    - **Users:** split-traffic releases are used by unnamed customers, a large airline, a travel marketplace and a fintech.
    - **Release contents (2024 ADLC post):** an atomic snapshot of code, prompts, model-version dependencies and an immutable copy of the RAG knowledge base, with instant rollback and A/B testing of versions.
    - **Not published:** no percentages or metrics.
  - Source: Release Governance: Guardrails for Agents at Scale, Sierra, 20 August 2026, https://sierra.ai/blog/release-governance-guardrails-for-agents-at-scale [type: company-blog]; The Agent Development Life Cycle, Sierra, 3 June 2024, https://sierra.ai/blog/agent-development-life-cycle [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: both read 16 Nov 2026.
  - Verified: confirmed (Reviewers see line-by-line diffs and can comment or request changes; most Agent Checks come with a suggested fix from Ghostwriter).

C18. Sierra describes scaling a live agent in stages of about 100, 1,000, 10,000 and 100,000 conversations a week, with new issues becoming rarer at each stage.
  - Details:
    - **Review cadence:** insights are reviewed daily and stakeholders meet weekly; each deployment has a dedicated agent engineer and product manager.
    - **Sampling:** conversations are auto-tagged and supervised by AI, and human review is sampled by tag to stay representative.
    - **Ramp-up:** agents often resolve most inquiries within a few weeks of accelerated iteration, and resolve over 90% in some complex journeys (vendor-reported).
    - **Deterministic safeguards:** the post says business logic must be enforced strictly and deterministically at critical moments, such as processing an order or upgrading a plan.
    - **Modelled policy:** separately, its retail example has a 30-day return window that the agent is modelled to stretch to 45 days for loyal customers ("the policy behind the policy"). The post doesn't say this exception is enforced in code.
    - **Not mentioned:** shadow mode, holdouts or A/B tests.
  - Source: Shipping and scaling AI agents, Sierra, 25 July 2024, https://sierra.ai/blog/shipping-and-scaling-ai-agents [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: corrected: the 30/45-day return example is agent-modelled policy flexibility, not an example of code enforcement; the post's deterministic-enforcement examples are processing an order and upgrading a plan.

C19. Google's Dialogflow CX (Conversational Agents) has built-in experiments and automatic rollouts for virtual agents. An experiment compares a control flow version with one to four variants at set traffic shares, and an optional auto-rollout raises traffic in steps (each a percentage plus a duration, default 6 hours) that advance when rules are met, with stop conditions that halt the variant permanently.
  - Details:
    - **Metrics:**
      - Contained: reached END_SESSION without triggering another metric (telephony only).
      - Live agent handoff rate.
      - Callback rate: the end user restarted the session (telephony only).
      - Abandoned rate (telephony only).
      - Session end rate.
      - Total no-match count.
      - Total and average turn count.
    - **Limits:**
      - One experiment per flow.
      - Auto-rollout supports a single variant.
      - Conversation history must be enabled.
      - Experiments can auto-stop after a set number of days.
    - **Not described:** the statistical method.
    - **Why it matters:** the metric set is a usable template for any support bot.
  - Source: Experiments, Dialogflow CX documentation, Google Cloud, undated, https://docs.cloud.google.com/dialogflow/cx/docs/concept/experiments [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026 (the old cloud.google.com/.../experiment URL redirects and 404s).
  - Verified: confirmed (rollout rules are "match at least one", "match all" or "steps only"; a stopped experiment can't be restarted; results show "no experiment result" until enough conversations have run).

C20. LaunchDarkly's guarded rollouts raise traffic to a new flag or AI-config variation automatically and run sequential tests on the absolute difference of each attached metric. A regression is declared when the whole confidence interval is on the worse side of zero; the rollout then pauses, notifies the maintainer and can roll back automatically.
  - Details:
    - Too few evaluated contexts at a step also triggers automatic rollback.
    - Relative-difference analysis is no longer supported.
    - A guarded rollout can't run alongside another guarded rollout, a progressive rollout or an experiment on the same flag or config.
    - Step percentages and minimum counts are not stated.
    - Applies to AgentControl configs (LaunchDarkly's AI-configuration product).
    - This is general release practice applied to AI configs.
  - Source: Guarded rollouts, LaunchDarkly docs, undated, https://launchdarkly.com/docs/home/releases/guarded-rollouts [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (guarded rollouts are available only on select plans and can't be created on migration flags).

C21. LaunchDarkly's AI-configuration product, documented in November 2026 as AgentControl at the ai-configs URL, makes prompts, model settings and attached tools a targetable, versioned config. It can also attach LLM judges to production traffic at a chosen sampling percentage, and their scores can pause or revert a guarded rollout.
  - Details:
    - **Tools:** kept in a versioned library and attached to or detached from each variation. Targeting rules choose the variation per context.
    - **My inference:** this lets a write tool be exposed to one segment only. The docs don't present it as a kill switch.
    - **Built-in judges:** Accuracy, Relevance and Toxicity, scoring 0.0–1.0, asynchronously.
    - **Sampling:** set per judge; 0% disables it.
    - **Metrics:** each judge records an event key such as `$ld:ai:judge:accuracy`.
    - **Cost:** each judged response is an extra provider call.
    - **Latency:** in the SDK example, scores appear in 1–2 minutes.
    - **Architecture:** the app calls the model provider directly; LaunchDarkly doesn't.
  - Source: AgentControl (AI Configs), LaunchDarkly docs, undated, https://launchdarkly.com/docs/home/ai-configs [type: docs]; Online evaluations, https://launchdarkly.com/docs/home/agentcontrol/online-evaluations [type: docs]; Tools, https://launchdarkly.com/docs/home/agentcontrol/tools.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: all three read 16 Nov 2026.
  - Verified: confirmed (in the UI the built-in judges attach only to completion-mode variations; AgentControl is a plan-dependent add-on and isn't available in federal environments; the ai-configs page itself no longer uses the name "AI Configs").

C22. In feature-flag practice, a kill switch is a permanent boolean "circuit breaker" flag that turns a feature or integration off in an emergency, and it can be wired to monitoring so it trips automatically.
  - Details:
    - LaunchDarkly's kill-switch template has Enabled and Disabled variations, is usually permanent, and needs little targeting.
    - Named uses include third-party outages and traffic spikes.
    - This is general practice.
    - **My inference:** put each write tool (refund, cancel, credit) behind its own kill switch, checked outside the model and failing closed.
  - Source: Kill switch flags, LaunchDarkly docs, undated, https://launchdarkly.com/docs/home/flags/killswitch.md [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (automatic shut-off is through integration with observability or APM tools; the page gives no trip thresholds).

C23. Decagon's Agent Versioning (Nov 2025) versions procedures, tools and guidelines as commits in isolated workspaces and records which version handled each conversation. Teams can roll back from the console and compare two production versions running in the same traffic window; the worked example pits proactive credit offers against an approval-required flow for partial refunds.
  - Details:
    - **Tools:** developers manage versions in GitHub; CX teams use the console.
    - **Change alerts:** each commit sends an alert with the author and a link to the diff.
    - **Governance:** audit logs, branch protections, staging options, and approval-based oversight for regulated settings.
    - **Metrics compared:** CSAT, deflection and conversation volume.
    - **Not given:** traffic-split percentages.
  - Source: Introducing Agent Versioning, Decagon, 5 November 2025, https://decagon.ai/blog/decagon-agent-versioning [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the refund example is an illustration with no reported results; workspaces include production, staging or custom environments).

C24. Decagon's Experiment Hub (Oct 2026) tests up to 20 variants against one shared control inside a procedure. It keeps each conversation on its assigned variant even if a new agent version ships mid-test, sizes tests in advance, reports confidence intervals, and stops a variant automatically if it is significantly worse.
  - Details:
    - **Triggered analysis:** results count only conversations that reached the tested block, so unaffected traffic doesn't dilute the effect.
    - **Metrics (20+):** resolution, CSAT, NPS, instruction following, rule violations, conversationality, time to first token, end-to-end latency, turn count and cost per conversation.
    - **Pre-checks:** variants can first run against a golden test set in simulation.
    - **Live safeguards:** traffic ramps gradually, and alerts fire when a key metric slips.
    - **Not named:** the statistical framework.
    - **Earlier version (Jun 2025):** compared CSAT and deflection against a control group with a gradual ramp.
  - Source: Experiment Hub, Decagon, 22 October 2026, https://decagon.ai/blog/experiment-hub [type: company-blog]; Introducing Decagon's experimentation & A/B testing suite, Decagon, 24 June 2025, https://decagon.ai/blog/introducing-experiments-ab-testing [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: both read 16 Nov 2026.
  - Verified: confirmed (the confidence level, sample-size method, alert thresholds and ramp schedule are not given).

C25. Fin's product pages describe the same release pattern. Changes are drafted in a separate space and tested against live traffic before wider rollout. A/B tests cover resolution rate or CSAT, rollouts grow from a small share of conversations, rollback is instant, and monitors carry alert thresholds per audience, topic or channel.
  - Details:
    - **Evals:** one LLM plays the customer and another judges, with scenarios built from real conversations and grouped by topic, such as refunds or escalations. Regression scenarios rerun after changes or on a schedule.
    - **Procedures:** branching and code steps check eligibility.
    - **"Agent in the loop":** Fin gets a validated answer from a team but stays the conversation's owner.
    - **Escalation:** when safety parameters aren't met, Fin escalates instead of answering.
    - **Caveats:** the pages are undated and give no percentages.
  - Source: Testing, Fin, undated (seen 16 Nov 2026), https://fin.ai/testing [type: company-blog]; Procedures, Fin, undated, https://fin.ai/procedures [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: confirmed ("agent in the loop" comes from a customer testimonial; the safety-escalation line is an FAQ about Fin generally, not only Procedures).

C26. OpenAI's agent guide recommends rating every tool low, medium or high risk, keeping humans in the loop for high-risk actions until confidence in the agent grows, and escalating after a set number of failed attempts.
  - Details:
    - **Risk factors:** read-only versus write access, reversibility, required permissions and financial impact.
    - **High-risk examples given:** cancelling orders, authorizing large refunds and making payments.
    - **Use of ratings:** they can trigger guardrail checks before a high-risk call runs, or escalation to a person.
    - **Rollout advice:** start small, validate with real users and add capabilities over time.
  - Source: A practical guide to building agents, OpenAI, undated PDF (it references the Agents SDK, so 2025 or later), https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: text extracted from the PDF and read 16 Nov 2026 (pages 26, 31, 32).
  - Verified: confirmed (text re-extracted from the PDF: tool safeguards on p. 26, the two human-intervention triggers on p. 31, "start small" on p. 32).

C27. Autonomy levels can be defined by the user's role. Feng, McDonald and Zhang propose five levels (operator, collaborator, consultant, approver, observer) and "autonomy certificates" to govern agents, which gives a vocabulary for moving a refund agent from human-approved to autonomous.
  - Details: arXiv 2506.12469, submitted 14 Jun 2025, revised 28 Jul 2025 (cs.HC). The abstract names the levels but doesn't detail the controls at each one.
  - Source: Levels of Autonomy for AI Agents, K. J. Kevin Feng, David W. McDonald, Amy X. Zhang, 14 June 2025, https://arxiv.org/abs/2506.12469 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: abstract read 16 Nov 2026.
  - Verified: confirmed (cs.HC, cross-listed to cs.AI).

C28. Lyft staged its Claude-based support assistant by audience: driver onboarding first, then rider support including charge disputes. Anthropic reports over 87% faster resolution and over 30% better decision accuracy, without defining the accuracy baseline.
  - Details:
    - **Hand-offs:** safety concerns, complex disputes and cases needing empathy go to humans with an AI summary.
    - **Before:** riders and drivers waited 30–40 minutes to reach an agent, and agents juggled three or four chats.
    - **Savings:** "millions of dollars," reinvested in agent upskilling. Vendor-reported.
  - Source: Lyft customer story, Anthropic (claude.com), undated, https://claude.com/customers/lyft [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed (the page says Lyft "saved millions"; its outcome section describes a 5–10 minute wait falling to seconds, which it doesn't reconcile with the 30–40 minutes; no model version or dates are given).

C29. DoorDash's generative voice self-service for Dashers (couriers) went from an 8-week build to production A/B testing, passed a test in early 2024 and was then rolled out to all Dashers.
  - Details:
    - **Testing:** an automated framework runs thousands of tests per hour, 50 times the earlier manual capacity, scoring answers semantically against ground truth.
    - **Scale and speed:** it handles hundreds of thousands of calls a day with latency of 2.5 s or less on Claude 3 Haiku.
    - **Escalations:** cut by thousands per day; no percentage given.
    - **Not this system:** the 49% fewer transfers, 12% higher first-contact resolution and USD 3M savings belong to the earlier Amazon Lex phone menu.
    - **Plans:** connect DoorDash's logistics workflow service so the assistant can take actions. AWS-reported.
  - Source: DoorDash case study (Amazon Bedrock), AWS, undated, https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: core. Verification: read 16 Nov 2026; DoorDash's own engineering posts returned HTTP 403.
  - Verified: confirmed (AWS describes the build as about 8 weeks, "only 2 months"; the test framework runs on SageMaker; the RAG layer is Knowledge Bases for Amazon Bedrock over DoorDash's public help-center content).

C30. Airbnb keeps sensitive, heavily validated processes, such as certain claims, on deterministic workflows instead of LLM reasoning. It uses rule-based tool guardrails to block bad actions (for example, invalid listing updates) alongside LLM-based content-moderation guardrails that run in parallel.
  - Details:
    - **Why:** Airbnb argues LLMs are not yet reliable enough at its scale because of latency and hallucination, so its Automation Platform v2 combines them with traditional workflows.
    - **Tools:** "Chain of Thought" workflows let the LLM choose which tools to call, and the tools are built from existing actions and workflows.
    - **Not covered:** no evaluation, rollout or numbers.
    - **My inference for refunds:** make the refund a deterministic tool with rule guardrails, and leave the LLM to understand the request.
  - Source: Automation Platform v2: Improving Conversational AI at Airbnb, Airbnb Tech Blog, 28 October 2024, https://medium.com/airbnb-engineering/automation-platform-v2-improving-conversational-ai-at-airbnb-d86c9386e0cb [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026; the post has no rollout or evaluation details.
  - Verified: confirmed

C31. Replit's fix after its agent deleted a production database is a structural write control. The agent builds on a development database, cannot modify production, and reads production only through a read-only replica; schema changes reach production only at publish, after explicit approval, with an optional preview deploy on a migrated copy of production.
  - Details:
    - Publish flags risky changes such as dropping data-bearing columns or tables, changing column types, adding required fields without defaults, renames and new unique constraints.
    - Development databases moved from Neon to Replit's Helium (PostgreSQL 16): databases created before 4 Dec 2025 were on Neon, and shared legacy databases shut down on 8 Jun 2026.
    - **Lesson:** an instruction like "code freeze" is not a control; permissions and environments are.
  - Source: Development and production databases, Replit docs, undated, https://docs.replit.com/features/data-and-storage/development-and-production [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026 (incident details are covered in the security research file).
  - Verified: corrected: the preview deploy is optional (approval is the required step); added that the docs say the agent can't modify the production database, and listed the other risky changes publish flags.

C32. Anthropic shifts traffic gradually between old and new versions of its multi-agent research system while both run ("rainbow deployments"), because long-running stateful agents may be mid-task when code changes.
  - Details:
    - Failed runs resume from checkpoints.
    - The model is told when a tool is failing.
    - Production tracing monitors decision patterns and interaction structure, not conversation contents, to protect privacy.
  - Source: How we built our multi-agent research system, Anthropic Engineering, 13 June 2025, https://www.anthropic.com/engineering/multi-agent-research-system [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

C33. Google's SRE guidance on canaries applies directly to agents. Compare canary and control at the same time rather than before and after a release, make the canary big enough and run it under real load, keep metric windows no longer than the canary, and watch for imperfect isolation through shared backends, which can make a canary look bad or harm the control.
  - Details:
    - **Blast radius:** a 20% error rate on a 5% canary costs about 1% overall.
    - **Metrics:** keep about a dozen attributable metrics at most, and break them out by arm.
    - **Process:** run one canary at a time. Gradual canaries rely on crash-type signals early and subtler metrics at larger stages.
    - This is general practice.
  - Source: Canarying Releases, The Site Reliability Workbook (Google, O'Reilly 2018), web edition, https://sre.google/workbook/canarying-releases/ [type: book]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the remedy for imperfect isolation, pairing the comparison with absolute SLO checks, is in V7).

C34. Shopify's fine-tuned agent for building Flow workflows matched the prompt-based agent on every offline benchmark, but on 1% of traffic merchants activated 35% fewer of its workflows. Real traffic contained request types the benchmark lacked.
  - Details:
    - **Missing request types:** editing existing workflows, email configurations, third-party integrations and general Flow questions.
    - **Root causes found by tagging:** email workflows caused 25% of failures and diverse condition patterns 16%.
    - **Noise:** activation rate reflects merchant behaviour, not only model quality.
    - **Fix:** optimize against a domain-expert-calibrated judge, keep activation as a guardrail, and add missing data. The gap closed in two weeks.
    - **Now:** the fine-tuned agent serves most traffic; no post-fix numbers are given.
    - The post was updated 22 Apr 2026.
  - Source: Fine-tuning an agent for Shopify Flow, Shopify Engineering, updated 22 April 2026, https://shopify.engineering/fine-tuning-agent-shopify-flow [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the judge was calibrated against human annotations on hundreds of conversations; the page shows no original publication date, only the 22 Apr 2026 update).

C35. OpenAI's April 2025 GPT-4o update passed offline evals and small A/B tests, in which users liked it by thumbs, side-by-side comparisons and usage, yet it was sycophantic in production.
  - Details:
    - **Timeline:** rollout ran 24–25 April; a system-prompt mitigation followed late on 27 April; a full rollback began 28 April and took about 24 hours.
    - **Causes:**
      - A new reward signal from thumbs up and down weakened the main reward.
      - User memory sometimes made it worse.
      - Expert spot checks felt "off" but were overruled.
      - No deployment eval tracked sycophancy.
    - **Commitments:**
      - Treat hallucination, deception, reliability and personality issues as launch-blocking even when A/B metrics look good.
      - Add opt-in alpha phases.
      - Give spot checks more weight.
      - Add sycophancy evals.
      - Announce even subtle updates.
    - **My inference for agents:** short-horizon preference metrics can reward agreeable but harmful behaviour, such as granting refunds too freely.
  - Source: Expanding on what we missed with sycophancy, OpenAI, 2 May 2025, https://openai.com/index/expanding-on-sycophancy/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the mitigation date is given as Sunday night, which is 27 April; OpenAI says it will block launches on proxy measurements or qualitative signals even when A/B tests look good).

C36. Randomizing was impractical for measuring improved help content, because it would need a holdout copy of each customer's knowledge base and extra support volume. Fin instead used embedding-matched observational causal inference and estimated about +1.23 percentage points of resolution rate in the first month across about 1,000 customers.
  - Details:
    - **Treated:** conversations that used content touched by an accepted Suggestion.
    - **Matching:** each treated conversation is paired with the most similar untreated one, by cosine similarity of all-MiniLM-L6-v2 embeddings of Fin's question summaries, with replacement. Pairs below 0.5 similarity are dropped.
    - **Estimand:** ATET (average treatment effect on the treated). Scaling by the treated share gives the overall lift; for example, a 10% ATET on 10% of traffic is about 1%.
    - **Time confounding:** models and features change over time, so a debiasing classifier (for example logistic regression with one-hot day) trained on untreated data adjusts the estimate.
    - **Window:** one month before and after.
    - **Results:** the average is weighted by customer size, and some customers gained up to about 10 points. No confidence intervals are reported; negative results were mostly insignificant and came from low-volume customers.
  - Source: A Causal Inference Approach to Measuring the Impact of Improved RAG Content, Fin AI Research, 7 July 2025, https://fin.ai/research/a-causal-inference-approach-to-measuring-the-impact-of-improved-rag-content [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the predicted difference for each matched pair is subtracted from the observed difference; all-MiniLM-L6-v2 is given as the example encoder).

C37. Fin validates model components with large online A/B tests on resolution rate.
  - Details:
    - **Reranker:** a two-arm test over 1.5 million conversations against Cohere Rerank-v3.5. Resolution rate rose (p < 0.01) and P50 latency stayed about 150 ms. Effect sizes were withheld, and the randomization unit and duration aren't stated.
    - **Escalation model:** resolution rate rose, including confirmed "hard" resolutions (p < 0.01). Escalations were detected 0.5 s faster, and cost per resolution fell about 3%.
    - **Escalation architecture:** a ModernBERT multi-task model handles about 90% of cases, with an LLM fallback for about 10%. Offline escalation accuracy is 97.4%.
    - **Customer behaviour:** most escalations now come through natural-language requests rather than the "Talk to a person" button, which is evidence that customers adapt how they reach people. Company-reported.
  - Source: How We Built a World-Class Reranker for Fin, Fin AI Research, 11 September 2025, https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/ [type: company-blog]; To escalate, or not to escalate, that is the question, Fin AI Research, 11 September 2025, https://fin.ai/research/to-escalate-or-not-to-escalate-that-is-the-question/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: confirmed (the reranker also cut reranking cost by 80%; in production the custom escalation model is reported at over 98% accuracy on the 90% of cases it handles).

C38. LinkedIn's knowledge-graph RAG system for customer-service questions cut median per-issue resolution time by 28.6% over about six months of use by LinkedIn's customer service team.
  - Details:
    - **Offline gains:** MRR +77.6% and BLEU +0.32 over the baseline.
    - **Paper:** arXiv 2404.17723 (v1 26 Apr 2024, v2 6 May 2024), DOI 10.1145/3626772.3661370.
    - **Gap:** the abstract page doesn't describe how the deployment effect was measured.
  - Source: Retrieval-Augmented Generation with Knowledge Graphs for Customer Service Question Answering, Xu et al., 26 April 2024, https://arxiv.org/abs/2404.17723 [type: paper]
  - Confidence: medium. Volatile: no. Relevance: useful. Verification: abstract page read 16 Nov 2026.
  - Verified: confirmed (the ACM DOI is listed as a related DOI; the abstract doesn't say whether the BLEU gain is absolute or relative).

C39. Klarna's launch announcement used a recontact-style guardrail. In its first month the assistant handled 2.3 million conversations, two-thirds of chats, and Klarna reported a 25% drop in repeat inquiries, resolution in under 2 minutes versus 11, and satisfaction on par with human agents.
  - Details:
    - **Launch figures:** the work of 700 full-time agents, 23 markets, 35+ languages, and an estimated USD 40M profit improvement for 2024 (an estimate).
    - **Later figures [secondary, CX Dive, Nov 2025]:**
      - On the Q3 2025 earnings call, the CEO said the agent does the work of more than 853 agents and has saved USD 60M.
      - In May 2025 the CEO said customers should always be able to reach a person, and Klarna began hiring for an "Uber type" flexible customer-service workforce. CX Dive reports quality complaints separately (via a Forrester analyst: generic answers, trouble with nuanced questions) and doesn't say the hiring was a response to them.
  - Source: Klarna AI assistant handles two-thirds of customer service chats in its first month, Klarna, 27 February 2024, https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ [type: company-blog]; Klarna says its AI agent is doing the work of 853 employees, CX Dive, 20 November 2025, https://www.customerexperiencedive.com/news/klarna-says-ai-agent-work-853-employees/805987/ [type: news] [secondary]
  - Confidence: high (that Klarna reported it); medium (the later details). Volatile: no. Relevance: core. Verification: both read 16 Nov 2026.
  - Verified: corrected: the later figure is "more than 853" agents from the CEO's Q3 2025 earnings-call remarks; CX Dive doesn't link the 2025 human hiring to quality complaints; the unattributed Q3 2025 cost comparison (USD 50M vs 42M) moved to the dropped section. Launch figures all confirmed against Klarna's release.

C40. Microsoft's ExP metric framework ties LLM-feature launches to one product-level utility metric (the OEC) plus guardrails. It warns that thumbs feedback suffers from small samples and selection bias, and it uses retention metrics to detect novelty effects, where usage falls once curiosity fades.
  - Details:
    - **Metric families:**
      - Cost: tokens, 429 errors, truncated calls and wasted utilization.
      - Responsible AI: content-filter rates.
      - Latency: time-to-first-token percentiles.
      - Engagement funnel: prompts, responses seen, accepts, edit distance and thumbs.
      - Retention and collaboration productivity.
    - **Logging advice:** log end-user IDs, and keep user edits separate from LLM edits.
    - This is general guidance for LLM features.
  - Source: How to Evaluate LLMs: A Complete Metric Framework, Microsoft Research ExP, 27 September 2023 (URL as in C1) [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the exact metric definitions are in V10).

C41. Randomizing customers to "bot" versus "no bot" can be biased when both arms share a constrained resource, which is the general marketplace-interference problem. Lyft showed user-level randomization over-estimating a toy effect about sixfold and proposed coarser units (app sessions, spatial units from city blocks to whole cities, or alternating time intervals) at the cost of more variance.
  - Details:
    - Interference bias can run in either direction.
    - Alternating time intervals between global control and global treatment was an early success for Lyft's marketplace team; the post doesn't use the word "switchback", which is the usual name for this design.
    - **My inference for a support agent:** the shared resource is the human queue. Deflection in the treatment arm shortens waits for control customers, and treatment escalations land in the same queue. When queue effects matter, use switchback or market-level randomization, or reserve staff capacity per arm.
    - I found no agent-specific primary source on this.
  - Source: Experimentation in a Ridesharing Marketplace (Part 1), Lyft Engineering, 2 September 2016, https://eng.lyft.com/experimentation-in-a-ridesharing-marketplace-b39db027a66e [type: company-blog]
  - Confidence: high (Lyft's content); low (the application to support queues). Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: corrected: the post's units are app sessions, spatial units and alternating time intervals; it doesn't use the term "switchback". The "factor of 6" over-estimate is confirmed.

C42. Anthropic places A/B tests, production monitoring, user feedback, transcript review and human studies around automated evals as complementary "Swiss cheese" layers. For customer-facing agents it recommends pass^k, the chance that all k trials succeed.
  - Details:
    - **A/B tests:** take days or weeks and need enough traffic.
    - **User feedback:** sparse, self-selected and skewed toward severe issues.
    - **Production monitoring:** reactive.
    - **Human studies:** mainly used to calibrate graders.
    - **pass^k arithmetic:** a 75% per-trial success rate gives about 42% for pass^3.
  - Source: Demystifying evals for AI agents, Anthropic Engineering, 9 January 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (it recommends pass@k where one success is enough and pass^k where consistency matters; A/B tests also only test changes you deploy).

C43. Fin counts a resolution after its last answer if the customer confirms it helped (a "confirmed" resolution) or leaves without asking for more (an "assumed" resolution). If the customer later returns to the same conversation for more help, the charge is reversed, even in a later billing period.
  - Details:
    - **Not resolved:** a follow-up question or a request for a person.
    - **Not counted:** replies to greetings, and an unanswered clarifying question, which auto-closes without a resolution.
    - **Billing:** one outcome per conversation. Escalations from default behaviour or workspace rules, failed procedures and requests for a person are not billed. A resolution costs USD 0.99.
    - **Article update (23 Sep 2026):** adds a self-serve routing outcome at USD 0.99.
    - **Pricing page (seen 16 Nov 2026):** also lists procedure hand-off, disqualification and qualification (USD 9.99) outcomes, and a 50-outcome monthly minimum with other helpdesks.
    - **Gap:** no return window is stated.
  - Source: Fin AI Agent outcomes (help article 8205718), Intercom/Fin, 23 September 2026, https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-resolutions [type: docs]; Pricing, Fin, undated, https://fin.ai/pricing [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: both read 16 Nov 2026.
  - Verified: confirmed (the help article itself lists all five outcome prices: resolution, procedure hand-off, disqualification and self-serve routing at USD 0.99, qualification at USD 9.99).

C44. Zendesk bills AI agents only for "automated resolutions" that were not escalated and that pass an LLM check of the transcript. Each conversation is evaluated when it is deemed over: 72 hours after the first email, 2 hours after the first message for messaging by default (extendable to 72 hours), and immediately on hang-up for voice.
  - Details:
    - Counting is per conversation, not per user.
    - Testing, sandboxes and several surfaces (Slack, Teams, agent recommendations) are excluded.
    - Legacy bots keep their own rules, such as no negative feedback or no human reply.
    - Reopened conversations aren't addressed.
    - The article covers the platform used before 18 May 2026.
  - Source: About automated resolutions for AI agents, Zendesk help center, undated, https://support.zendesk.com/hc/en-us/articles/5352026794010-About-automated-resolutions-for-AI-agents [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the messaging window can be extended to 72 hours only through Zendesk support; legacy messaging counts after 2 hours of inactivity rather than 2 hours after the first message).

C45. Since 18 May 2026 Zendesk sorts AI-handled conversations into three tiers, and only verified resolutions appear to draw down the resolution allowance.
  - Details:
    - **Assisted escalation:** the AI helped but a person resolved the issue. Doesn't count against the allowance.
    - **Contained resolution:** the AI handled it to the end and the customer asked for nothing more, but the LLM check failed. Doesn't count against the allowance.
    - **Verified resolution:** contained and passed LLM verification. The other two tiers are stated to be excluded, so this one is implied to draw down the allowance.
    - **Pricing:** tier prices aren't in the tiers article. The pricing page (seen 16 Nov 2026) lists USD 1.50 per committed and USD 2.00 per pay-as-you-go automated resolution on Support Team, Suite Team and Suite Professional, with 5–10 included per agent per month.
    - **Gap:** no dispute process is documented.
    - **Why it matters:** the tiers make the gap between containment and resolution explicit.
  - Source: About automated resolution tiers, Zendesk help center, undated, https://support.zendesk.com/hc/en-us/articles/9570369117338 [type: docs]; Pricing, Zendesk, undated, https://www.zendesk.com/pricing/ [type: company-blog]
  - Confidence: high (the tiers); medium (the allowance inference). Volatile: yes. Relevance: core. Verification: both read 16 Nov 2026.
  - Verified: confirmed (5 included per agent per month on Support Team and Suite Team, 10 on Suite Professional; tiers apply to all Suite plans from Team to Enterprise Plus).

C46. Salesforce's support team tracks two adoption metrics and six effectiveness metrics for Agentforce.
  - Details:
    - **Adoption:** help-portal sessions and conversations.
    - **Effectiveness:**
      - Abandons.
      - Resolutions (no hand-off).
      - Customer-confirmed resolutions.
      - CSAT.
      - Hand-offs.
      - Immediate customer-initiated hand-offs, added after a year at scale to separate customers who wanted a person from the start from failures of the agent.
    - **Not published:** targets, time windows or denominators.
  - Source: 8 Support Metrics We Monitor for Agentforce on Salesforce Help, Salesforce, 11 December 2025, https://www.salesforce.com/blog/7-support-metrics-agentforce/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the new metric also shows how many customers use Agentforce as a route to opening a case).

C47. Outcome-based pricing puts the definition of a resolution at the centre of vendor contracts, and vendors admit the incentive problems.
  - Details:
    - **Decagon (Dec 2024):** asks whether a frustrated customer who stops replying counts as resolved, and says you never want to be arguing over what a resolution is. By contrast it says its per-conversation pricing gives it no incentive to push partial resolutions or sidestep tough cases, which implies per-resolution pricing can. It says most of its customers choose per-conversation pricing.
    - **Sierra (Dec 2024):** agrees criteria for each outcome up front, usually doesn't charge for unresolved or escalated conversations, and says routing or greeter interactions may suit per-conversation pricing.
    - **Sierra, "Outcomemaxxing" (3 Jun 2026, a separate post):** outcome pricing only works where the software is both highly autonomous and highly attributable; when an outcome can't be cleanly attributed, the result is endless debate. It gives no method for settling attribution disputes.
  - Source: Pricing the AI Agent Economy, Decagon, 10 December 2024, https://decagon.ai/blog/pricing-ai-agents [type: company-blog]; Outcome-based pricing for AI agents, Sierra, 10 December 2024, https://sierra.ai/blog/outcome-based-pricing-for-ai-agents [type: company-blog]; Outcomemaxxing, Sierra, 3 June 2026, https://sierra.ai/blog/outcomemaxxing [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: all three read 16 Nov 2026.
  - Verified: corrected: Decagon's incentive point is made by contrast with its own pricing, not as a direct warning; the June 2026 Sierra piece is a new post, not an update, and it requires high autonomy as well as clean attribution.

C48. Recontact windows in vendor guidance are short. Decagon's first-contact-resolution guide says repeat-contact tracking usually uses 24–72 hours, recommends a 24–48-hour reopen window, and says a failed self-service or AI-agent attempt should count as the first contact.
  - Details:
    - **Pitfalls named:** staff have an incentive to mark tickets resolved; speech analytics detects resolution language, not fixes; repeat tracking misses customers who leave quietly.
    - **Overstatement:** an unnamed industry study says internal tracking overstates first-contact resolution by 10–20% against customer reports.
    - **My inference:** a 7-day recontact on the same order is stricter than these windows. Pick the window from the product cycle: food orders resolve within hours, but card refunds post within days.
  - Source: First call resolution, Decagon, 1 April 2026, https://decagon.ai/blog/first-call-resolution [type: company-blog]
  - Confidence: medium (vendor marketing; the 10–20% figure has no named source). Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the 10–20% figure is attributed only to unnamed "call center industry research").

C49. Resolution labels are themselves model outputs that need auditing. Fin classifies customer feedback and whether a conversation has ended using a ModernBERT-large model trained on about 900k interactions labelled by an LLM classifier, and it checked label noise with an independent Claude 4 Sonnet judge on 5,000 samples.
  - Details:
    - **Accuracy:** 0.9652 against the LLM labels, with F1 above 0.92 per class. Ended-conversation ROC AUC is 0.9987.
    - **Weak class:** both models score F1 around 0.77 on "Negative", which suggests label noise.
    - **Scope:** English only, consenting apps only, and long conversations (under 5% of traffic) excluded.
    - **Why errors matter:** a false "ended" stops help early and charges for a failed resolution.
  - Source: "Was that helpful?" Understanding User Feedback in Customer Support AI Agents, Fin AI Research, 11 September 2025, https://fin.ai/research/was-that-helpful-understanding-user-feedback-in-customer-support-ai-agents [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed (splits were 900k train, 50k validation, 99k test; the judge was Claude 4 Sonnet with extended thinking; Negative F1 was 0.7702 for the LLM and 0.7670 for ModernBERT).

C50. Fin watches for shifts in what customers ask with a topic model. A daily pipeline clusters new and unassigned conversations, adds well-separated new topics as centroids without retraining, and archives inactive ones; unassigned conversations count as early signals of emerging issues.
  - Details:
    - **Pipeline:** an LLM extracts key questions; all-MiniLM-L6-v2 embeds them; UMAP reduces dimensions; HDBSCAN clusters them; an LLM names a two-level hierarchy.
    - **Granularity:** `min_cluster_size` 15, giving 700+ micro-topics on Fin's own data.
    - **Assignment:** nearest centroid at cosine 0.5 or higher. An LLM judge rated assignment accuracy above 85%.
    - **Outliers:** HDBSCAN flags 10–15% of conversations, and centroid inference cut outliers by about 50%.
    - **Use:** topics link to CSAT and resolution rate per customer, and recurring topics are kept apart from event-driven spikes.
    - **Not described:** alerting.
  - Source: Unsupervised Learning Meets Generative AI: Topic Modelling for Real-World Dialogue, Fin AI Research, 30 March 2026, https://fin.ai/research/unsupervised-learning-meets-generative-ai-topic-modelling-for-real-world-dialogue [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the threshold is 0.5; the post also says "above 0.5", so the exact boundary isn't specified).

C51. Decagon's intent tags show why per-intent breakdowns matter. In its example, a volume spike that a broad "billing" tag would hide turns out to be mostly customers cancelling autopay; in a second, illustrative example, a high escalation rate on shipping conversations prompts a review of outcomes and sample conversations to find where the AOP underperforms, followed by an update, a test and a relaunch.
  - Details:
    - **Levels:** theme; specific request; outcome and pattern before escalation or deflection.
    - **Per-intent metrics:** deflection, CSAT and escalation.
    - **Not mentioned:** alerts.
  - Source: Intent tags, Decagon, 18 February 2026, https://decagon.ai/blog/intent-tags [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: corrected: the shipping example describes how a team would find where the AOP underperforms; it doesn't report a finding that the cause was a procedure gap.

C52. Sierra runs LLM-judge "Monitors" over every conversation and separate real-time "Supervisors" over each response.
  - Details:
    - **Monitors:** each is built from a precise behaviour definition plus hand-curated real examples, and checked against labels from Sierra's team. Out-of-the-box monitors cover looping, rising frustration and false transfers.
    - **Supervisors:** review each response in real time, and can correct it or escalate.
    - **Custom monitors:** written in plain language, for example unauthorized investment advice, fair-lending concerns, clinical routing, or loyalty offers.
    - **Calibration:** disagreements between models and labels show where a definition is too broad or too narrow, and those cases go back into training and evaluation sets. Each flag carries the monitor's rationale.
    - **Default attributes (2025 post):** coherence, repetitiveness, grounding and sentiment.
    - **Summit 2026:** Ghostwriter now flags API outages or metrics that look off, and helps run A/B tests.
    - **Not published:** regression incidents or numbers.
  - Source: Agent monitoring, Sierra, 7 May 2026, https://sierra.ai/blog/agent-monitoring [type: company-blog]; Confidence in every conversation, Sierra, 29 October 2025, https://sierra.ai/blog/confidence-in-every-conversation [type: company-blog]; Sierra Summit 2026 recap, Sierra, 6 October 2026, https://sierra.ai/blog/summit-recap-2026 [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: all three read 16 Nov 2026.
  - Verified: confirmed (Supervisors are described in the Oct 2025 post, not the May 2026 one).

C53. Decagon's Watchtower and Fin's Monitors apply the same idea: natural-language QA criteria run over every AI and human conversation.
  - Details:
    - **Decagon Watchtower (Jun 2025):** filters by CSAT, channel, user metadata, and resolved or escalated status. Compliance subcategories include payment handling and data privacy. No alerting or drift detection is described.
    - **Decagon QA Hub (May 2026):** adds sampled human-review batches, for example 50 random conversations from the past week.
    - **Fin:** custom scorecards, real-time alerts and review queues.
    - **Fin Analyze extras:** CX Score (AI-rated sentiment on 100% of conversations, no surveys), a Topics Explorer and a weekly Trends report.
    - **Fin anecdote:** one customer reported a 15% rise in total resolution rate after weekly reviews of Fin's recommendations.
  - Source: Watchtower, Decagon, 25 June 2025, https://decagon.ai/blog/decagon-watchtower [type: company-blog]; QA Hub, Decagon, 28 May 2026, https://decagon.ai/blog/qa-hub [type: company-blog]; Analyze, Fin, undated, https://fin.ai/analyze [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: all three read 16 Nov 2026.
  - Verified: confirmed (Watchtower's compliance subcategories are user-defined examples, not built-ins; the Analyze page's FAQ attributes the 15% testimonial to Anthropic).

C54. Evals and monitoring can miss real production regressions. In August and September 2025, three infrastructure bugs degraded Claude, peaking at 16% of Sonnet 4 requests in the worst hour on 31 August, yet Anthropic's evals didn't capture the degradation and rising user reports triggered the investigation.
  - Details:
    - **The bugs:**
      - A context-window routing error from 5 Aug first hit 0.8% of Sonnet 4 requests, and a 29 Aug load-balancing change increased its share. About 30% of Claude Code users had at least one misrouted message.
      - A TPU misconfiguration on 25 Aug produced stray Thai or Chinese tokens.
      - An XLA:TPU top-k miscompilation affected Haiku 3.5, and likely some Sonnet 4 and Opus 3 requests.
    - **Why it was missed:**
      - The model recovers from isolated mistakes.
      - Privacy controls limit engineers' access to interactions.
      - Symptoms differed by platform.
      - There was no clear way to link reports to specific changes.
    - **Fixes:**
      - More sensitive evals.
      - Continuous quality evals on true production systems.
      - Faster debugging that preserves privacy.
      - Continued use of /bug and thumbs-down.
  - Source: A postmortem of three recent issues, Anthropic Engineering, 17 September 2025, https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the 30% figure is of Claude Code users who made requests in that period; more detail is in V2).

C55. Decagon's Autopilot, its self-improving agent feature, validates each suggested change through offline simulation, human approval and then a live-traffic experiment on a limited share of production traffic.
  - Details:
    - **Reported results (Nov 2026 post):** a 25-point resolution-rate gain at a Fortune 50 company, a 4.2% resolution gain from a single edit (points or relative not stated), 85% of updates still live after 30 days, and a 30% rise in deflection within one experiment at another customer. No methodology is given.
    - **Perpay (Sep 2026 post):** a customer testimonial says Autopilot found and fixed a "doom loop" that had been quietly escalating conversations for months, and that Perpay accepts almost all of its suggestions.
    - **Sep 2026 post on production:** merged changes are compared against pre-change CSAT and deflection on the targeted conversations, a before/after comparison exposed to time confounding (see C33 and C36; my inference). Projected impact is replaced by measured impact once a change is live. Its Duetbench-2 benchmark found 85% of human-accepted changes still in place 30 days later.
    - **Not given:** randomization, control groups or stopping rules. Company-reported.
  - Source: Hypothesis: Autopilot is better than ever (Autopilot experiments), Decagon, 5 November 2026, https://decagon.ai/blog/autopilot-experiments [type: company-blog]; Autopilot in production, Decagon, 9 September 2026, https://decagon.ai/blog/autopilot-in-production [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: corrected: the Perpay quote is from the 9 Sep 2026 post (the 5 Nov post doesn't mention Perpay); the unit of the 4.2% gain isn't stated; added that live tests use a limited share of traffic and the Duetbench-2 durability figure.

C56. Fin keeps its agent up through provider outages by giving each model several vendor routes, with automatic failover, cross-model failover, latency-based routing and isolated capacity pools. A shortfall in redundancy or capacity for any model raises a high-priority alert.
  - Details:
    - **Routes:** Anthropic models via Bedrock, Vertex or Anthropic directly; OpenAI models via Azure or OpenAI. The example for Claude Sonnet 4 lists Bedrock in us-east-1 and us-west-2, Vertex in us-east5, and Anthropic direct.
    - **Cross-model failover:** if Sonnet 4 is unreachable on every vendor, traffic can move to a similarly capable GPT model.
    - **Capacity:** vendor relationships cover 2–3 times Fin's normal traffic, and Fin's capacity pool is isolated so lower-priority uses can't take it.
    - **Instrumentation:** every LLM call is instrumented for tokens, response times and load; Datadog appears in a chart caption.
    - **Incident:** the 10 Jun 2025 OpenAI outage moved traffic to Anthropic.
    - **SLA target:** 99.8% monthly uptime.
    - **My inference:** a failover is an unplanned model change, so quality monitors should be split by serving model.
  - Source: Fin: Running a Reliable Service over Unreliable Parts, Fin AI Research, 8 August 2025, https://fin.ai/research/fin-running-a-reliable-service-over-unreliable-parts [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: corrected: the post describes capacity isolation, not "reserved capacity"; it says every LLM call is instrumented but names Datadog only in a chart caption; added the Sonnet 4 route example and the cross-model failover target.

C57. Uber's Cart Assistant team maintains its LLM judge as part of evaluation. A multimodal judge, calibrated with human input, scores candidates alongside strict deterministic checks, and when step-level traces show the judge mis-scoring a case, the team fixes the rubric rather than the agent.
  - Details:
    - **Test corpus:** curated synthetic requests plus anonymized edge cases from production.
    - **Process:** engineers compare baseline and candidate, then fix the behaviour or explicitly accept the trade-off.
    - **Reuse:** the same system analyses production queries.
    - **Launch:** beta in early 2026; no metrics.
  - Source: Cart Assistant: Agentic Grocery Shopping on Uber Eats, Uber Engineering, 16 June 2026, https://www.uber.com/us/en/blog/uber-cart-assistant/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed (the judge scores overall experience, search-term quality, constraint adherence and text quality; "early 2026" is inferred from "earlier this year" in a June 2026 post).

C58. Zomato's support stack, sold externally as Nugget, handles about 11 million tickets a month and automates refund decisions in a pipeline: order lookup, image analysis, policy lookup, refund decision and reply. Its vision models check for wrong items, spills, damaged packaging, stock images and brand mismatches, and every AI chat is audited.
  - Details:
    - **Company-reported before and after:**
      - Automation: about 60% to 80%+ (the banner says 85%).
      - Refunds: up to 70% can be automated.
      - Average handle time: 13 to 9 minutes.
      - Support cost: about USD 20M to about USD 9M (the 20M is an estimate scaled to current volume).
      - Human agents: 4,000+ to about 1,000.
      - CSAT: up 25%.
    - **Page details:** updated 27 Jul 2026; the logo file is "NuggetByZomato".
    - **Not given:** rollout plan, recontact rate, refund error rate or time frame.
  - Source: Nugget × Zomato case study, Nugget, last updated 27 July 2026, https://www.nugget.com/resources/zomato-case-study/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the 13-to-9 figure is labelled "Agent Efficiency" and the banner claims a 30% handle-time cut; the 20M is footnoted to order volume and historical cost per resolution; Nugget's About page, https://www.nugget.com/about, says it began inside Zomato in 2021 and spread to Hyperpure and Blinkit in 2023; the logo file is NuggetByZomatoLogoBlack.svg).

C59. Personal AI agents now contact support on customers' behalf. Decagon built detectors because such agents already call and message support to book, cancel, price-match and negotiate, and it raises how businesses should serve agents once detected, including repeated requests for the same concession; Sierra's Personal Agent Protocol 1.0 gives those agents OAuth-based access that the customer can limit and change.
  - Details:
    - **Decagon voice detector:** catches 95% of AI voices on held-out phone audio, against 73% for a general multimodal LLM. Precision is above 99%, and it is about 30 times faster. Sensitivity can be tuned from flagging 1 in 100 to 1 in 2,500 real callers.
    - **Decagon chat detector:** 99% precision and 85% recall.
    - **Poppy adoption:** more than 100 design partners (for example Affirm, Delta Air Lines, Salesforce, Walmart), which the post doesn't present as live deployments. Shopify has enabled it for every merchant (each store publishes a Poppy file automatically), and Meta's Muse agent looks for it first on every site. Its commerce extension, co-authored by Shopify, requires the agent to ask the customer before certain actions.
    - **My inference:** agent-originated contacts are a new segment that shifts the intent mix, and they should be tracked, rolled out to and policy-limited separately.
  - Source: How we taught our agents to recognize other agents, Decagon, 10 November 2026, https://decagon.ai/blog/how-we-taught-our-agents-to-recognize-other-agents [type: company-blog]; Releasing Personal Agent Protocol 1.0, Sierra, 13 November 2026, https://sierra.ai/blog/releasing-poppy [type: company-blog]
  - Confidence: high (what the posts say). Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: corrected: Poppy's "more than 100" are design partners, not adopting companies; the repeated-concession issue is a question Decagon raises about serving detected agents, not a stated reason for building the detectors. Detector numbers confirmed.

C60. OpenAI's evaluation guide says its hosted Evals platform is being retired: read-only from 31 Oct 2026, shut down 30 Nov 2026. It repeats the core practices of evaluating continuously, building eval data that mirrors production traffic, and calibrating LLM graders against human labels before scaling them.
  - Details:
    - **Judge biases named:** position and verbosity.
    - **Remedies:** pairwise or pass/fail grading, reasoning before the score, and anchor examples.
    - **Gap:** it doesn't address re-checking graders over time.
  - Source: Evaluation best practices, OpenAI API docs, undated, https://developers.openai.com/api/docs/guides/evaluation-best-practices [type: docs]
  - Confidence: high. Volatile: yes. Relevance: niche. Verification: read 16 Nov 2026.
  - Verified: confirmed (the page points to OpenAI's deprecations page for the current timeline).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified |
|---|---|---|---|---|---|---|---|
| Sierra Agent OS / Agent Studio | https://sierra.ai | Support-agent platform: release governance (Agent Checks, Reviewer role, split-traffic releases, immutable snapshots), Simulations, Monitors, Supervisors, Ghostwriter | Release governance post 20 Aug 2026; Studio redesign 2 Nov 2026 | proprietary SaaS | n/a | C10, C17, C18, C52 | confirmed (blog index shows "Redesigning Agent Studio around Ghostwriter", 2 Nov 2026; newest post seen is Poppy 1.0, 13 Nov 2026) |
| Decagon | https://decagon.ai | Support-agent platform: Experiment Hub (up to 20 variants, sticky assignment, auto-stop), Agent Versioning, Simulations, Watchtower, QA Hub, Autopilot | Experiment Hub 22 Oct 2026; Autopilot experiments 5 Nov 2026 | proprietary SaaS | n/a | C9, C23, C24, C51, C53, C55, C59 | confirmed (newest post checked: agent detection, 10 Nov 2026) |
| Fin (Intercom's AI agent, marketed at fin.ai) | https://fin.ai | Support agent with Releases (A/B, gradual rollout, rollback), Evals, Monitors, Topics, CX Score | Outcomes help article dated 23 Sep 2026 | proprietary SaaS | n/a | C6, C7, C25, C36, C37, C43, C49, C50, C53, C56 | corrected: "formerly Intercom's Fin" removed; nothing read says Fin left Intercom (help docs are on intercom.com, and Fin's research posts describe Intercom's SLA and infrastructure for Fin) |
| Zendesk AI agents | https://www.zendesk.com/service/ai/ai-agents/ | Support agents billed per automated resolution; three resolution tiers with LLM verification | Tiers introduced 18 May 2026 | proprietary SaaS | n/a | C44, C45 | confirmed (the product page mentions value-based tiers without naming them; the names are in the help article; page modified 10 Nov 2026) |
| LaunchDarkly AgentControl + guarded rollouts + kill-switch flags | https://launchdarkly.com/docs/home/ai-configs | Feature flags and AI configs (prompts, models, tools) with judges, sequential-test guarded rollouts, and kill switches | Docs undated (seen 16 Nov 2026) | proprietary SaaS | n/a | C20–C22 | confirmed |
| Amazon Bedrock AgentCore Policy | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html | Deterministic Cedar/Dogwood rules on every tool call at the Gateway; `LOG_ONLY` (shadow) and `ENFORCE` modes; temporal policies | Docs undated (seen 16 Nov 2026) | proprietary (Dogwood language is open source per AWS) | n/a | C4, C5 | confirmed |
| Dialogflow CX Experiments | https://docs.cloud.google.com/dialogflow/cx/docs/concept/experiments | Control vs 1–4 variant flows, auto-rollout steps, stop conditions, containment/handoff/callback metrics | Docs undated (seen 16 Nov 2026) | proprietary | n/a | C19 | confirmed |
| Amazon SageMaker AI shadow tests | https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html | Classic ML shadow deployment on an endpoint | Docs undated | proprietary | n/a | C2 (general ML) | confirmed |
| Amazon Lex V2 Test Workbench | https://docs.aws.amazon.com/lexv2/latest/dg/test-workbench.html | Test sets generated from conversation logs (replay) for intent/slot bots | Docs undated | proprietary | n/a | C11 (pre-LLM) | confirmed |
| LangSmith | https://docs.langchain.com/langsmith/evaluation-concepts | Offline experiments, "backtesting", reference-free online evaluators with sampling, filters and spend limits set per attached project or dataset | Docs undated | proprietary SaaS | n/a | C11 | confirmed |
| τ-bench (repo sierra-research/tau2-bench) | https://github.com/sierra-research/tau2-bench | Tool-agent-user benchmark with user simulator (airline, retail, telecom, banking_knowledge, intake, mock domains) used as an offline gate | v2.0.0 "τ-bench 2.0.0 — Multilingual and Voice", marked Latest (release notes dated 19 Oct 2026; GitHub shows 20 Oct). Earlier: v1.0.1 (22 Jul 2026), v1.0.0 "τ³-bench" (18 Mar 2026) | MIT | ~2.5k stars, 650 forks (16 Nov 2026) | Offline stage before shadow/canary; pin the version | corrected: the latest release is v2.0.0 (Oct 2026), not v1.0.1; the repo is now titled τ-Bench, and the README's τ-bench 2.0 adds τ-i18n (six languages, text and voice) |
| Nugget | https://www.nugget.com | Conversational AI platform for support that began inside Zomato (chat and voice agents, Builder, Evals, Insights, Journeys; co-pilot described in the Zomato case study) | Zomato case study updated 27 Jul 2026 | proprietary SaaS | n/a | C13, C58 | confirmed (About page: began in Zomato in 2021, expanded to Hyperpure and Blinkit in 2023; the homepage product list no longer names a co-pilot) |
| Statsig | https://www.statsig.com | A/B testing, feature flags and real-time decisioning | OpenAI announced it was acquiring Statsig on 2 Sep 2025; Statsig then "joined the Amplitude family" on 5 May 2026 | proprietary SaaS | n/a | Now part of Amplitude; the original Statsig team is at OpenAI (Statsig blog, 17 Jun 2026) | corrected: no longer described as an OpenAI product; see V3 |

## Case studies

**Salesforce Help (Agentforce, "Customer Zero")**
- What it does: Answers customer questions on help.salesforce.com, by chat and by phone, in 7 languages, and hands off to support engineers.
- Architecture: Agentforce over Salesforce help content. Content was pruned (articles unused for a year removed), rigid rules gave way to coaching-style instructions, and a conversational designer joined in spring 2025. The agent hands off on explicit requests or frustration cues, carrying context over.
- Evaluation and rollout:
  - A planned four-week staged rollout. Week one went to 10% of authenticated users: Salesforce says under 150 conversations; VentureBeat says an English-only cohort, about 10% of traffic and 126 conversations [secondary]. Every conversation was read.
  - The Customer Zero page instead describes a pilot of 200 authenticated users over four weeks.
  - Scorecards cover adoption (sessions, conversations) and effectiveness (abandons, resolutions, confirmed resolutions, CSAT, hand-offs, and immediate customer-initiated hand-offs).
- Reported numbers (Salesforce and its executives):
  - Over 1M conversations by early July 2025, about 45,000 a week, with resolution around 85% (VentureBeat: 84%).
  - Japanese at 87% resolution three weeks after launch (VentureBeat [secondary]).
  - Support case volume down 5% (VentureBeat [secondary]).
  - Hand-off rate rose from about 1% to about 5% after fixes, with CSAT up (VentureBeat [secondary]).
  - The Customer Zero page later reports 5M+ conversations and over 63% resolved instantly.
- Lessons: a near-zero hand-off rate meant customers were stuck; stale content caused wrong answers; the CEO pushed for faster iteration than the planned ramp.
- Date: fall 2024 launch (October, per VentureBeat); reports Jul 2025 and Dec 2025. URLs: https://www.salesforce.com/news/stories/ai-agent-customer-service-salesforce-learnings/ ; https://www.salesforce.com/blog/7-support-metrics-agentforce/ ; https://www.salesforce.com/agentforce/use-cases/customer-zero/
- Verified: confirmed (in July 2025 only English and Japanese were live and voice was in development; the 7 languages and phone channel come from the later Customer Zero page).

**Zomato (food delivery), via Nugget**
- What it does: Handles customer support for a food-delivery marketplace across chat, voice, social and in-app channels, about 11M tickets a month, including refunds for spills, wrong items and tampered packaging.
- Architecture:
  - Multimodal LLM orchestration that picks text, vision or speech models per interaction.
  - A refund flow of order lookup, image analysis, policy lookup, refund decision and reply.
  - Vision checks for wrong items, spills, damaged packaging, stock images and brand mismatches.
  - An agent co-pilot for human staff.
  - A unified workspace across 8–10 legacy helpdesk tools.
- Evaluation: every AI chat is audited, and real-time analytics turn ticket patterns into automation logic. No rollout or experiment method is described.
- Reported numbers (Zomato/Nugget):
  - Automation from about 60% to 80%+ (85% in the banner).
  - Up to 70% of refunds automatable.
  - Average handle time from 13 to 9 minutes.
  - Cost from about USD 20M to about USD 9M (estimated).
  - Human agents from 4,000+ to about 1,000.
  - CSAT up 25%.
- Lessons: refund automation in food delivery depends on photo evidence and deterministic policy lookup. No error or abuse rates are published.
- Date: page updated 27 Jul 2026. URL: https://www.nugget.com/resources/zomato-case-study/
- Verified: confirmed (only the USD 20M "before" figure is footnoted as an estimate; the legacy tools named include Zendesk, Freshdesk, Zoho and Salesforce; the page frames the work as a "Nugget × Zomato" partnership, and Nugget's About page says Nugget began inside Zomato).

**DoorDash Dasher voice self-service (with AWS)**
- What it does: Answers Dashers' phone support questions.
- Architecture: Amazon Connect and Lex, with Bedrock running Claude 3 Haiku over Knowledge Bases (RAG). Latency is 2.5 s or less.
- Evaluation and rollout:
  - An 8-week build led to production A/B testing.
  - A SageMaker-based framework runs thousands of tests per hour (50 times the earlier manual capacity), scoring answers semantically against ground truth.
  - A successful test in early 2024 preceded rollout to all Dashers.
- Reported numbers (AWS): hundreds of thousands of calls a day and escalations cut by thousands a day.
- Lessons: automated test capacity was the bottleneck, and action-taking (through DoorDash's logistics workflow service) was deferred until after answer quality was proven.
- Date: page undated (test early 2024). URL: https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ (DoorDash's own 2024–2026 engineering posts returned HTTP 403.)
- Verified: confirmed (Knowledge Bases for Amazon Bedrock indexes DoorDash's public help-center content; Lex powered the earlier IVR; "deferred until after answer quality was proven" is an inference from the stated plans).

**Shopify Flow fine-tuned agent**
- What it does: Sidekick generates Shopify Flow automation workflows for merchants.
- Architecture: a fine-tuned model replaced a prompt-based agent. The model writes Python; a round-trip transpiler converts Flow's JSON DSL to Python for training and converts the model's Python back to JSON for the Flow backend.
- Evaluation and rollout: the model reached offline parity, then went to 1% of traffic, where activation was 35% lower.
- Fixes: tagging failed slices (email workflows were 25% of failures, condition patterns 16%), adding workflow-editing data, optimizing against a domain-expert-calibrated judge, and keeping activation as a guardrail. The gap closed in two weeks.
- Reported numbers: Shopify-reported; no post-fix activation figure.
- Lessons: benchmarks built from expected usage miss real request types, so a tiny live slice is a required gate.
- Date: updated 22 Apr 2026. URL: https://shopify.engineering/fine-tuning-agent-shopify-flow
- Verified: corrected: the original said the model produced a DSL that is transpiled to Python; it is the reverse at inference (Python output transpiled back to the JSON DSL). Switching the target to Python raised syntactic correctness by 22 points and semantic correctness by 13 points on the same data.

**OpenAI GPT-4o sycophancy rollback**
- What happened: a model update rolled out on 24–25 Apr 2025 made ChatGPT overly agreeable. A prompt mitigation followed on 27 Apr, and a full rollback started 28 Apr and took about 24 hours.
- Evaluation: offline evals and small A/B tests looked positive. Expert spot checks felt off but were overruled, and no deployment eval covered sycophancy.
- Lessons: behaviour issues are now launch-blocking even with good A/B metrics, with opt-in alpha testing and more weight on spot checks.
- Date: 2 May 2025. URL: https://openai.com/index/expanding-on-sycophancy/
- Verified: confirmed

**Anthropic infrastructure regressions (Aug–Sep 2025)**
- What happened:
  - A routing bug grew from 0.8% to a worst-hour 16% of Sonnet 4 requests.
  - A TPU misconfiguration corrupted output tokens.
  - A compiler bug affected top-k sampling.
- Detection: user reports, not evals.
- Lessons:
  - The model's own recovery hid errors.
  - Privacy limits slowed diagnosis.
  - Changes must be traceable to symptoms.
  - Quality evals should run continuously on true production systems.
- Date: 17 Sep 2025. URL: https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues
- Verified: confirmed (see V2 for sticky routing, per-platform rates and the new deployment test).

**Fin measurement program**
- What it does: Fin's support agent serves many companies. Its research posts show how it measures changes.
- Methods:
  - Large online A/B tests on resolution rate: 1.5M conversations for the reranker.
  - A/B tests with a disagreement audit for language detection.
  - Held-out production weeks for offline evaluation, plus a small slice with selection disabled whenever fresh labels are needed.
  - Embedding-matched ATET with time debiasing when A/B is impractical (+1.23 pp resolution rate).
  - Daily topic clustering for intent drift.
- Numbers: Fin-reported (see C6, C7, C36, C37, C50).
- Lessons: resolution rate and adherence to customer-configured behaviour can conflict, and labels used for "resolution" need independent checks.
- Dates: Jul 2025 to Sep 2026. URL: https://fin.ai/research
- Verified: corrected: the selection-disabled slice is periodic, not a standing label holdout (see C7).

**Uber agent guardrails**
- What it does: protects Uber's production agents.
- Architecture: an AI Registry (identities, intents, constraints, risk tier), Agent Guard runtime interception at agent and tool boundaries, and unified traces.
- Rollout: shadow-mode deployment, traffic replay and per-agent calibration of false blocks against false allows before enforcement.
- Numbers: none published.
- Lessons: uniform thresholds fail, so calibrate per agent.
- Date: 6 Nov 2026. URL: https://www.uber.com/us/en/blog/securing-ai-agents/
- Verified: confirmed (the Registry also records ownership, persona and dependencies).

**Klarna AI assistant**
- What it does: customer service for payments, refunds and escalations in 23 markets and 35+ languages, built on LangGraph with LangSmith (per LangChain's customer story).
- Reported numbers (Klarna, Feb 2024): 2.3M conversations in the first month (two-thirds of chats), repeat inquiries down 25%, resolution in under 2 minutes versus 11, and satisfaction on par with humans.
- Later reports [secondary]: in May 2025 Klarna's CEO said customers should always be able to reach a person, and Klarna began hiring flexible human agents; on the Q3 2025 earnings call he said the agent does the work of more than 853 agents.
- Lessons: report a recontact guardrail alongside containment, and long-run quality can diverge from launch metrics.
- URLs: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ ; https://www.langchain.com/blog/customers-klarna (12 Feb 2025; resolution time down 80% over nine months, about 70% of repetitive tasks automated, vendor-reported) ; https://www.customerexperiencedive.com/news/klarna-says-ai-agent-work-853-employees/805987/
- Verified: corrected: the hiring is not tied to quality complaints in the source, and the 853 figure is "more than 853" from earnings-call remarks; the LangChain story (12 Feb 2025) confirms LangGraph and LangSmith, the 80% and the ~70%.

**Lyft support assistant (Claude)**
- What it does: handles support for riders and drivers.
- Rollout: staged by segment, driver onboarding first, then rider support including charge disputes.
- Human review: humans handle safety, complex disputes and empathy cases, with AI summaries.
- Reported numbers (Anthropic): over 87% faster resolution and over 30% better decision accuracy (undefined).
- Date: undated. URL: https://claude.com/customers/lyft
- Verified: confirmed

**Perpay (Decagon customer)**
- What happened: Decagon's Autopilot found a "doom loop" that had been quietly escalating conversations for months.
- Validation: changes are compared with pre-change CSAT and deflection.
- Reported (Decagon/Perpay): near-100% acceptance of Autopilot suggestions.
- Lesson: silent failure modes can persist for months without every-conversation monitoring.
- Date: 9 Sep 2026. URL: https://decagon.ai/blog/autopilot-in-production
- Verified: confirmed (both statements are a customer testimonial with no figures or time frame).

**Field study: AI assistance for about 5,200 support agents**
- What it is: an AI assistant for human agents, introduced on a staggered schedule.
- Results: issues resolved per hour up 14% (NBER, 5,179 agents) or 15% (arXiv v2/QJE, 5,172 agents); novices up 34% (NBER abstract); customers more polite and less likely to ask for a manager.
- Lesson: staggered rollouts give credible causal estimates, and assistance shifts load away from escalation queues.
- Date: 2023–2025 (QJE 2025). URLs: https://www.nber.org/papers/w31161 ; https://arxiv.org/abs/2304.11771
- Verified: corrected: the agent count and headline effect differ by version (see C12).

**LinkedIn customer-service KG-RAG**
- What it is: retrieval over a knowledge graph built from historical issue tickets, used by LinkedIn's service agents for about six months.
- Results: median per-issue resolution time down 28.6%; offline MRR +77.6%.
- Date: Apr 2024. URL: https://arxiv.org/abs/2404.17723
- Verified: confirmed

## Interview questions

1. **Lay out the launch plan for the food-delivery support agent (order lookup, refunds within policy, escalation), from first commit to 100% of traffic.** (medium)
   - **Offline gates in CI:** simulated customers built from real tickets, mocked order and refund APIs, pass^k by intent, and a red-team suite.
   - **Replay:** run last month's tickets through the new version, with judge plus human audit.
   - **Shadow:** the agent computes answers and refund decisions in dry-run, nothing is shown, and results are compared with staff decisions and the old bot.
   - **Assist mode:** staff approve proposed refunds.
   - **Canary:** about 1–5% of one low-risk intent (for example "where is my order") in one market and language.
   - **Ramp:** expand intent by intent, then language and market, then refund autonomy (below a cap first). Each step has guardrail-based exit criteria and a guarded rollout that auto-reverts.
   - **Always on:** kill switches per write tool, a long-term holdout, and monitors.
   - **Cite:** Salesforce's 10% authenticated-users start, Sierra's 100 to 100,000 a week stages, and LaunchDarkly or Dialogflow auto-rollout mechanics.

2. **How would you shadow the refund tool, and what can't shadow mode tell you?** (hard)
   - **Mechanics:**
     - Add a dry-run mode to the refund tool (or a `LOG_ONLY` policy) that computes eligibility, amount and policy citation but moves no money.
     - Log it next to the human decision on the same ticket.
     - Measure agreement and its direction (over-refund vs under-refund), with dollars at risk.
     - Use staff-to-staff agreement as the ceiling (Shopify's kappa 0.69 example).
     - Audit only the disagreements (Fin's language-detection pattern).
   - **Limits:**
     - No customer reaction, so no CSAT, recontact or abandonment (Microsoft ExP).
     - Multi-turn divergence: the shadow sees the human's conversation, not its own.
     - Staff decisions are a noisy, possibly biased label.
     - Selection bias toward what reached staff.
     - Doubled inference cost.
     - Privacy handling of logs.
     - Risk that someone flips enforcement (restrict `UpdateGateway`-style permissions).
     - If you shadow a capped tool with AgentCore temporal policies, remember that a `count` includes the current call and that denied calls are logged as errors (V1).

3. **Your 10% canary shows deflection +18 points, CSAT flat, 7-day order recontact +3 points and refund dollars per order +6%. Do you ramp?** (hard)
   - **Default:** no; two guardrails regressed.
   - **Slice:** break the results out by intent, language and market.
   - **Check whether deflection is real:** are the recontacts on bot-"resolved" conversations (assumed, not verified)?
   - **Audit refunds:** sample auto-refunds against policy, check reversal and chargeback rates, and look for refund abuse or personal-agent traffic.
   - **Check the stats:** sequential-test confidence intervals, not a peeked p-value.
   - **Possible outcome:** ship only the intents where guardrails hold, tighten refund caps, or fix the procedure and re-test.

4. **Define "resolution" twice: once for vendor billing and once for your launch decision.** (medium)
   - **Billing:** vendors use assumed and confirmed (Fin), contained and LLM-verified (Zendesk), and no hand-off (Salesforce).
   - **Launch decision, all of:**
     - No human touch.
     - No recontact on the same order within the window.
     - No refund reversal or chargeback.
     - LLM-verified.
     - Sampled human audit.
   - **Exclude** immediate customer-initiated hand-offs from failure counts but track them.
   - **Report** confirmed and assumed separately.

5. **Why might a customer-randomized A/B test mis-estimate the agent's effect on wait time and CSAT, and what would you do?** (hard)
   - **Problem:** both arms share the human queue. Treatment deflection shortens waits for control, and treatment escalations add to the queue. Interference can bias either way (Lyft).
   - **Remedies:**
     - Switchback by hour and market.
     - Market- or city-level randomization with fewer, noisier units.
     - Reserved staff capacity per arm.
     - Report queue metrics by arm.
   - **Trade-off:** less bias against more variance and longer tests.

6. **You can't randomize a knowledge-base change. How do you estimate its impact?** (medium)
   - **Matched observational design:** embedding-matched treated and untreated conversations, ATET, scaled by treated share (Fin, +1.23 pp).
   - **Time confounding:** debias for time, or use difference-in-differences or staggered rollout across markets.
   - **Caveats:** unobserved confounders and match quality; prefer a randomized slice when possible.

7. **What do you monitor in the first 30 days, and which alerts page someone?** (medium)
   - **Quality:** verified versus assumed resolution, and escalations split into agent-caused and customer-initiated.
   - **Guardrails:** recontact, CSAT or AI-scored sentiment, refund dollars per order, refund rate by intent, and false-refund rate from audits.
   - **Monitors:** policy violations, looping, frustration and false transfers.
   - **Operations:** tool error rate per tool, latency, and cost per conversation, by serving model.
   - **Drift:** intent mix through topic clustering and unassigned-topic share, plus judge agreement with weekly human labels.
   - **Page on:** refund-dollar spikes, tool errors, policy-violation monitors, and provider failover.
   - **Cite:** Sierra and Decagon monitors, Fin topics, and Anthropic's lesson that evals miss regressions.

8. **How do you keep an LLM judge trustworthy for months?** (hard)
   - **Calibration set:** a fixed human-labelled set, re-run whenever the judge model, prompt or agent changes. Track kappa against human–human agreement.
   - **Fresh labels:** a weekly sample of new production labels, with disagreement review (Sierra).
   - **Pinning:** pin judge model versions and plan for deprecations (OpenAI's Evals platform shuts down 30 Nov 2026).
   - **Gaming:** watch for the agent learning to game the judge (Shopify's opt-out and tag hacking), and keep a business metric as a guardrail.
   - **Rubric:** fix the rubric when traces show it mis-scores (Uber Cart Assistant).

9. **What is a kill switch for an agent, and where should it live?** (easy)
   - **What:** a permanent flag per write tool (refund, cancel, credit), checked by the tool gateway or service, not the prompt.
   - **Behaviour:** fails closed for money-moving tools; it differs from rolling back a release.
   - **Wiring:** can be tripped automatically by monitors (LaunchDarkly).
   - **Access:** restrict who can disable enforcement (AgentCore `LOG_ONLY` warning).
   - **Testing:** rehearse it.

10. **Customers' own AI agents start asking your support agent for refunds. What changes in rollout and measurement?** (medium)
    - **Detect and identify:** Decagon reports 95% voice recall and 99% chat precision; Sierra announced Fleming, a model for detecting agent callers (V5).
    - **Verify delegation:** use OAuth-based protocols such as Sierra's Poppy, and ask the customer before sensitive actions.
    - **Segment the traffic:** treat agent callers as a separate segment with their own policies and caps, including repeated concession requests across sessions.
    - **Metrics:** CSAT doesn't apply to them; track outcomes and abuse instead.

Verifier's note on this section: the facts cited in these answers were checked under the claims they come from. Two pointers to verified additions were added (Q2 and Q10); nothing else changed.

## Common misconceptions

- **Mistake:** A high containment or resolution rate proves customers were helped.
  - **Correction:** Fin's "assumed" resolutions only mean the customer left. Zendesk now separates "contained" from LLM-"verified" resolutions. Salesforce found a 1% hand-off rate hid frustrated customers (executives interviewed by VentureBeat [secondary]).
  - **Sources:** Fin outcomes article (23 Sep 2026); Zendesk resolution tiers (May 2026); VentureBeat on Salesforce (Jul 2025).
- **Mistake:** Matching the incumbent on offline benchmarks means a model is ready to ship.
  - **Correction:** Shopify's fine-tuned agent matched offline and activated 35% fewer workflows on 1% of traffic.
  - **Source:** Shopify Engineering (updated 22 Apr 2026).
- **Mistake:** A positive short A/B test is enough to launch.
  - **Correction:** OpenAI's sycophantic GPT-4o update won small A/B tests on thumbs and preferences, and OpenAI now treats behaviour issues as launch-blocking even when A/B metrics look good.
  - **Source:** OpenAI, 2 May 2025.
- **Mistake:** Shadow mode can tell you whether the agent will raise resolution or CSAT.
  - **Correction:** in a shadow experiment users see only the control, so only metrics that need no user reaction (cost, latency, safety, decision agreement) are measurable.
  - **Source:** Microsoft ExP, 27 Sep 2023.
- **Mistake:** Comparing the month before launch with the month after measures the agent's impact.
  - **Correction:** time is a major source of variation (models, seasons, fast early iteration), so compare concurrent arms or debias for time.
  - **Sources:** Google SRE Workbook; Fin causal-inference post (time confounder); Decagon's pre/post Autopilot baselines (C55).
- **Mistake:** Randomizing customers always isolates the bot's effect.
  - **Correction:** shared resources create interference. Lyft found user-level randomization over-estimated a toy effect about sixfold, and the shared human queue plays that role in support (my inference).
  - **Source:** Lyft Engineering (2016).
- **Mistake:** If the evals pass, production quality is fine.
  - **Correction:** Anthropic's evals missed bugs that reached up to 16% of Sonnet 4 requests in the worst hour; user reports found them.
  - **Source:** Anthropic postmortem, 17 Sep 2025.
- **Mistake:** A session-level cap on the refund tool protects the refund budget.
  - **Correction:** AgentCore temporal policies are scoped to a caller-supplied session ID, so a new session resets the count. Enforce per-customer and per-day caps in the refund service.
  - **Source:** AWS AgentCore temporal-policies docs.
- **Mistake:** Thumbs and CSAT surveys represent all customers.
  - **Correction:** explicit feedback is sparse and self-selected and skews toward severe issues. Use AI-scored sentiment on every conversation plus calibrated audits.
  - **Sources:** Microsoft ExP; Anthropic, Demystifying evals (Jan 2026); Fin CX Score.
- **Mistake:** Once the judge is calibrated, optimizing against it is safe.
  - **Correction:** Shopify saw reward hacking (opt-out and tag hacking) and kept activation rate as a guardrail while optimizing against its judge.
  - **Source:** Shopify Engineering (Aug 2025, Apr 2026).

Verifier's note on this section: all corrections are supported by the checked claims. Two wording changes: the Salesforce example is marked as a VentureBeat interview quote, and the Anthropic figure is scoped to Sonnet 4 requests.

## What changed recently

- **Aug 2025 to Nov 2026: vendors made release management first-class for support agents.**
  - **Sierra:** release governance with split-traffic releases and Reviewer approvals (20 Aug 2026); Monitors (7 May 2026); at Summit (6 Oct 2026) Ghostwriter was recast to flag API outages and odd metrics and to help run A/B tests, and Agent Studio was redesigned around it (2 Nov 2026).
  - **Decagon:** Agent Versioning (5 Nov 2025); Experiment Hub with up to 20 variants, sticky assignment and auto-stop (22 Oct 2026); live experiments for Autopilot (5 Nov 2026).
  - **Fin:** Releases with A/B tests and gradual rollout.
  - **Effect:** canarying and A/B testing agent changes are now built into the main support-agent platforms instead of being custom-built.
- **18 May 2026: Zendesk introduced resolution tiers** (assisted escalation, contained, verified), making LLM verification part of the billing definition. Fin's outcomes article (23 Sep 2026) added a self-serve routing outcome, and its pricing page lists procedure hand-offs and qualifications as billable outcomes.
- **Agent tool-policy layers gained shadow modes.** AgentCore Policy offers `LOG_ONLY` and `ENFORCE`, plus session-aware temporal policies in Dogwood. Uber described shadow-mode deployment and traffic replay for agent guardrails (6 Nov 2026), the first explicit primary account of agent shadow mode found.
- **Feature-flag platforms absorbed AI configs.** LaunchDarkly's AI configs are documented as AgentControl, with judges on production traffic that can pause or revert guarded rollouts (sequential tests on absolute differences only). OpenAI announced it was acquiring Statsig (2 Sep 2025); Statsig then joined Amplitude on 5 May 2026, with its original team staying at OpenAI (V3).
- **Post-launch failures reshaped launch criteria.** OpenAI made behaviour issues launch-blocking after the GPT-4o sycophancy rollback (May 2025). Anthropic committed to continuous quality evals on production systems after its Aug–Sep 2025 regressions. Shopify's post on its 1% online test was updated on 22 Apr 2026.
- **Klarna's partial return to human agents (May 2025, secondary)** after its 2024 automation push is a cautionary example of why quality must be measured beyond containment.
- **Nov 2026: support traffic now includes consumers' own AI agents.** Sierra's Personal Agent Protocol 1.0 (13 Nov 2026) is enabled for every Shopify merchant and in Meta's Muse, and Decagon shipped detectors for agent callers (10 Nov 2026); Sierra had announced Fleming, its agent-caller detection model, on 6 Oct 2026. Launch plans and metrics now need an "agent-originated" segment.
- **OpenAI is retiring its hosted Evals platform** (read-only 31 Oct 2026, shutdown 30 Nov 2026), so teams relying on it for judges and regression suites must migrate.
- **τ-bench 2.0.0 (multilingual and voice) shipped in October 2026** (V4), so offline gates built on it should pin a version.

Verifier's note on this section: corrected the Statsig line (it is now part of Amplitude) and the Sierra line (Ghostwriter's new role came from Summit on 6 Oct; the Studio redesign post is dated 2 Nov); added Fleming and τ-bench 2.0.0.

## Open issues

- **No primary source shadows refund decisions.** I found no source describing shadow-mode comparison of an LLM support agent's refund (or other write) decisions against staff decisions. The closest are Uber (guardrails), AgentCore `LOG_ONLY` (tool policies), Microsoft ExP (shadow experiments for LLM features) and Fin's disagreement audit (language detection). The refund-shadow design in this file is my inference.
- **No published guardrail numbers.** No source published a false-refund rate, refund dollars per order, refund reversal rate or 7-day recontact rate for an AI support agent. Zomato reports up to 70% of refunds automatable but no error rate.
- **No study of bot–human queue interference.** I found no agent-specific study of interference between the bot and the human queue. The Lyft and Google SRE material is general.
- **No documented judge-drift incident.** No primary source documented a production LLM-judge drift incident. The sources describe calibration practices only (Sierra, Shopify, Uber, Fin, OpenAI).
- **Vendor statistics undisclosed.** The statistical methods behind vendor experiment tools are not disclosed: Decagon Experiment Hub, Sierra Experiments and Fin Releases. LaunchDarkly (sequential test on absolute difference) is the exception.
- **Long-term holdouts.** No vendor or company described a long-term global holdout (a share of customers who never get the bot) for measuring cumulative deflection and recontact. Fin's selection-off slice (C7) is a periodic label-collection slice, not such a holdout.
- **DoorDash unreadable.** DoorDash's own engineering posts (2024 support automation; 2026 simulation flywheel and Ask DoorDash evaluation) returned HTTP 403, so DoorDash is covered only through the AWS case study.
- **Airbnb not verified.** Airbnb's statements about its AI customer-service agent (US English rollout and a reported drop in live-agent contacts) could not be verified: the IR pages load dynamically, and the Q1 2025 results page doesn't mention it.
- **Other gaps:**
  - The Cursor support-bot policy hallucination (Apr 2025) and the DPD chatbot incident (Jan 2024) could not be fetched; Ars Technica and BBC were unreachable.
  - The Moffatt v. Air Canada decision returned 403.
  - Ada's and Gorgias's resolution definitions were not reached.
- **Zendesk tier pricing and disputes.** Zendesk's per-tier pricing and any dispute or audit process for resolution classifications are not documented in the pages read.
- **Unverified product details.** The exact date LaunchDarkly renamed AI Configs to AgentControl was not confirmed. (Resolved by the verifier: the τ-bench version line is v1.0.0 τ³-bench, Mar 2026 → v1.0.1, Jul 2026 → v2.0.0, Oct 2026.)
- **Statsig ownership path.** Statsig's own pages say it joined Amplitude on 5 May 2026 and that its original team is at OpenAI, but they don't say how ownership passed from OpenAI to Amplitude; Amplitude's investor-relations page returned HTTP 403.
- **Coverage caveat.**
  - Web search was unavailable for the research round and for the verification round (the session's shared search budget was used up). Every source was reached by fetching known, linked or index-listed URLs, and each was read directly.
  - careersatdoordash.com (HTTP 403), CanLII, BBC, Ars Technica and ada.cx could not be fetched.
  - Newer posts from Booking.com, Instacart, Uber support, LinkedIn or Airbnb on support-agent rollouts may exist and were not found.
  - Statements marked "My inference" are my reasoning, not the source's.

## Verifier's additions

V1. AgentCore temporal policies have four behaviours that matter when you build a refund cap on them. A `count` condition on the same action includes the request being authorized; a prior action that a policy denied is recorded as an `error` event, so a condition that looks for a `response` never matches it; sessions don't carry across AWS accounts or Regions, so the gateway and all its targets must be in one account and Region; and the gateway's IAM role needs `bedrock-agentcore:GetWorkloadAccessToken`, without which temporal enforcement fails.
  - Details:
    - **Ordering:** a policy that depends on an earlier action's response only sees it once that action completes, so dependent calls must wait for the earlier response.
    - **Identity:** enforcement works only while the workload access token travels the whole request chain; AgentCore Gateway and Runtime hops pass it on automatically, but your own proxies or clusters must forward it.
    - **Observability:** a `TemporalLatency` metric in the `AWS/Bedrock-AgentCore` CloudWatch namespace, and span attributes such as `aws.agentcore.policy.temporal.evaluation_invoked` in the `aws/spans` log group once gateway traces are enabled.
    - **My inference:** an off-by-one cap, or a cap that never fires because the approval step was itself denied, is exactly what a `LOG_ONLY` shadow period should catch, so review shadow logs for both before enforcing.
  - Source: Temporal policies, Amazon Bedrock AgentCore Developer Guide, AWS, undated, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-temporal.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed

V2. Anthropic's August–September 2025 postmortem shows how sticky routing and per-platform differences hide a regression. Once a request was misrouted, follow-up requests often went to the same wrong servers, so some users saw repeated bad answers while most saw none, and the misrouting reached 16% of Sonnet 4 requests in the worst hour on Anthropic's own API but peaked at 0.18% on Amazon Bedrock and stayed under 0.0004% on Google Vertex AI.
  - Details:
    - **Fix timeline:** the routing fix was deployed on 4 Sep; rollout finished on Anthropic's own platform and Vertex by 16 Sep and on Bedrock by 18 Sep.
    - **New deployment gate:** after the output-corruption bug, Anthropic added tests that detect unexpected character output to its deployment process.
    - **Missed signal:** Anthropic says it relied too heavily on noisy evaluations and didn't immediately connect the 29 Aug spike in reports to that day's load-balancing change.
    - **My inference for agents:** sticky assignment, which experiments need, also concentrates harm on the users it sticks to, so break quality metrics out per user and per serving platform, not only as averages, and log every infrastructure change next to quality time series.
  - Source: A postmortem of three recent issues, Anthropic Engineering, 17 September 2025, https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed

V3. Statsig, the experimentation and feature-flag platform that OpenAI announced it was acquiring on 2 September 2025, joined Amplitude on 5 May 2026, according to Statsig's own blog; its original team is now at OpenAI.
  - Details:
    - **OpenAI's announcement (2 Sep 2025):** it was acquiring Statsig, subject to customary closing conditions including regulatory approval; Statsig would keep operating independently and serve existing customers from Seattle; its founder became OpenAI's CTO of Applications.
    - **Statsig's post (17 Jun 2026):** Amplitude says it will keep investing in Statsig, connect the two products at the data layer within about four months (customers of both should be able to use them together by the end of Q3 2026), and aim for fuller interoperability later.
    - **Statsig's homepage (16 Nov 2026):** says Statsig is part of the Amplitude family.
    - **Not stated:** how ownership passed from OpenAI to Amplitude.
  - Source: Statsig + Amplitude: The drop on Phase 1, Statsig blog, 17 June 2026, https://www.statsig.com/blog/statsig-amplitude-phase-1 [type: company-blog]; Statsig homepage, https://www.statsig.com/ [type: company-blog]; Vijaye Raji to become CTO of Applications with acquisition of Statsig, OpenAI, 2 September 2025, https://openai.com/index/vijaye-raji-to-become-cto-of-applications-with-acquisition-of-statsig/ [type: company-blog]
  - Confidence: high (Statsig's statements); low (how the transfer happened). Volatile: yes. Relevance: niche.
  - Verified: confirmed (Amplitude's press page showed no Statsig release on its first page, and its investor-relations page returned HTTP 403).

V4. τ-bench 2.0.0, "Multilingual and Voice", is the latest release of the sierra-research/tau2-bench repository, published in October 2026.
  - Details:
    - **Release line:** v1.0.0 "τ³-bench 1.0.0 — Voice, Knowledge, Task Quality" (18 Mar 2026); v1.0.1 banking_knowledge grading fixes (22 Jul 2026 on the releases page, with a changelog anchor dated 15 Jul 2026); v2.0.0 marked Latest (release notes dated 19 Oct 2026; GitHub shows 20 Oct).
    - **What 2.0 adds:** τ-i18n (also called τ-multi), covering six languages in text and voice.
    - **Domains:** mock, airline, retail, telecom, banking_knowledge and intake (also called τ-Entity).
    - **License and popularity:** MIT; about 2.5k stars and 650 forks on 16 Nov 2026.
    - **My inference:** an offline gate built on τ-bench should pin the version, because tasks and grading changed between releases (v1.0.1 fixed grading in one domain).
  - Source: sierra-research/tau2-bench releases and README, GitHub, https://github.com/sierra-research/tau2-bench/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

V5. At its 2026 Summit (6 October 2026) Sierra introduced Fleming, a model that detects when the caller is another agent, positioned for bots, fraud and personal agents.
  - Details:
    - **Same event:** Sierra and Meta announced Personal Agent Protocol as an open standard developed with partners including Genesys, Shopify, Stripe and Walmart; Ghostwriter was recast to monitor agents continuously, flag API outages and odd metrics, and help run A/B tests.
    - **Not published:** Fleming's accuracy or precision.
    - **Why it matters:** alongside Decagon's detectors (C59), two major support-agent vendors now ship agent-caller detection, so an "agent-originated" traffic segment is a realistic launch and measurement dimension (my inference).
  - Source: Sierra Summit 2026: Bring us your hardest problems, Sierra, 6 October 2026, https://sierra.ai/blog/summit-recap-2026 [type: company-blog]
  - Confidence: high (that it was announced). Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

V6. OpenAI's agent guide says human intervention matters most early in deployment, because it helps find failures, uncover edge cases and build a robust evaluation cycle; in customer service the hand-off means escalating to a human agent.
  - Details:
    - The same page names the two triggers in C26: exceeding failure thresholds (for example, failing to understand the customer's intent after several attempts) and high-risk actions.
    - **Why it matters:** this is the vendor rationale for an assist or human-approval stage before full autonomy, and for treating those early escalations as evaluation data.
  - Source: A practical guide to building agents, OpenAI, undated PDF, p. 31, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: text extracted from the PDF and read 16 Nov 2026.
  - Verified: confirmed

V7. Google's SRE guidance says to pair the canary-versus-control comparison with absolute checks against SLOs, because shared dependencies can move both arms together and hide a problem.
  - Details:
    - **Metric choice:** rank metrics by how well they reflect user-visible problems, keep those attributable to the change and tied to SLIs, and prefer request success and latency over noisy signals such as CPU.
    - **Exclusions:** leave out client-caused errors such as 404s, and watch for high variance across machines.
    - **Example of the window rule:** an errors-per-hour metric judged over a 30-minute canary mixes in errors from outside the canary.
    - **My inference for agents:** compare canary and control on resolution, recontact and refund metrics, and also hold both to absolute limits (for example a ceiling on refund dollars per order), since a shared human queue or a shared model provider can move both arms.
  - Source: Canarying Releases, The Site Reliability Workbook, Google, https://sre.google/workbook/canarying-releases/ [type: book]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed

V8. Decagon's chat detector for AI agents combines behavioural signals, such as text that appears without keystrokes and unusually regular reply delays, with language cues into a single probability. Decagon says off-the-shelf deepfake detectors performed little better than chance on phone-quality audio, which is why it trained its own voice detector.
  - Details:
    - The voice and chat accuracy figures are in C59.
    - **My inference:** detection is probabilistic, so a refund policy for agent callers should rest on verified delegation (for example OAuth scopes) rather than on the detector alone.
  - Source: How we taught our agents to recognize other agents, Decagon, 10 November 2026, https://decagon.ai/blog/how-we-taught-our-agents-to-recognize-other-agents [type: company-blog]
  - Confidence: medium (vendor-reported). Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

V9. Personal Agent Protocol 1.0 (Poppy) is built mostly on existing standards (MCP, OpenAPI and UCP) and uses OAuth, so customers can limit what a personal agent may do and change that access later. Partner examples keep money-moving steps behind the business's own controls.
  - Details:
    - **Mercury:** customers can ask a personal agent to check balances, review transactions and initiate payments, and those payments go through the account's approval policy.
    - **Turkish Airlines:** personal agents can check fares, flight status and bookings, and members approve business-class upgrades before paying.
    - **Commerce extension (with Shopify):** an agent can shop as a guest or sign in with the customer's account, and must ask the customer before certain actions.
    - **My inference for refunds:** treat a refund requested by a personal agent as a delegated action whose scope and approval come from the customer's grant, and apply the same per-customer caps as for direct requests.
  - Source: Releasing Personal Agent Protocol 1.0, Sierra, 13 November 2026, https://sierra.ai/blog/releasing-poppy [type: company-blog]
  - Confidence: high (what the post says). Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

V10. Microsoft ExP's metric framework defines its LLM cost, safety and latency metrics concretely enough to implement directly. Count HTTP 429 responses at the 90th or 95th percentile to measure peak load; flag truncated calls by `finish_reason` = "length" (the call hit max_tokens); measure content filtering as the share of responses with `finish_reason` = "content_filter" and the share of prompts rejected with HTTP 400; and track time to first token at several percentiles, plus requests per second and tokens per second when streaming.
  - Details:
    - **Wasted utilization:** completion tokens spent on responses with no value, such as errors or "not able to understand" replies.
    - **Why it matters:** these are the metrics a shadow experiment can compare (C1), so they are the shadow stage's pass/fail criteria for an agent.
  - Source: How to Evaluate LLMs: A Complete Metric Framework, Microsoft Research ExP, 27 September 2023, https://www.microsoft.com/en-us/research/group/experimentation-platform-exp/articles/how-to-evaluate-llms-a-complete-metric-framework/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

## Dropped or unverified claims

- **C39 (part): "Customer-service and operations cost was USD 50M in Q3 2025, against USD 42M a year earlier."** Dropped as unverified. CX Dive states the figure without saying where it comes from, and the primary source couldn't be reached: a guessed Klarna Q3 2025 results URL returned HTTP 404, and Klarna's press listing only showed releases from March to November 2026. The rest of C39 is kept above as corrected.
