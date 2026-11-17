# Checking the agent's reply before the customer sees it: grounding, claimed actions, promises, PII and streaming
Researched 16 November 2026. Fact-checked 16 November 2026: every claim below was re-read against its primary source (or the primary source named in its Verified line). Web search was unavailable to the verifier (shared budget used up), so sources were read directly by URL.

## What a candidate must know

A support agent's reply is the company speaking. In Moffatt v. Air Canada (2024) a tribunal held the airline liable for a refund rule its chatbot made up, and rejected the claim that the bot answered for itself (C35, now in "Dropped or unverified claims": the decision itself could not be read, and only secondary sources confirm it). So production agents put a checking layer between the model's draft and the customer, separate from the controls on tool calls.

The output side has four failure types, each with its own check:

1. **Ungrounded statements.** The reply says refunds take 24 hours; the policy says 3 to 5 business days. A grounding (faithfulness) checker scores each claim against the retrieved passages: hosted APIs (Bedrock contextual grounding, Azure groundedness, Google check grounding), small open models (HHEM, MiniCheck, LettuceDetect, Granite Guardian, Lynx), or grounding by construction with Claude's Citations.
2. **Claimed actions that never happened.** "I've refunded $12" when the refund failed, needed approval, or was $10. A grounding checker catches this only if the tool-call log is in its evidence. Better: fill amounts and outcomes from tool results with templates, and check that every action verb and amount matches a successful tool result in the same turn. Models do claim false success: in GPT-5's broken-tool test, o3 did so 61% of the time and gpt-5-thinking 11% (C26).
3. **Invented policies and promises.** "You'll get a $20 credit." Options: formal checking against an encoded policy (Bedrock Automated Reasoning), an LLM judge with a written policy (gpt-oss-safeguard, NeMo self-check, Parlant message review), or no free-text promises at all.
4. **Leaks and toxicity.** A card number, another customer's address, abuse. Every detector (Bedrock PII filters, Presidio, Google SDP, Llama Guard 4) misses some cases, so card data must never reach the model and logs need their own redaction.

**Cheap checks first.** Run regexes, deterministic validators and small encoders on every reply; send only flagged or high-stakes replies to an LLM judge. AlignScore-large reached 88.5% accuracy at 46 ms per fact, against 82.5% at 435 ms for gpt-3.5-turbo (C13). OpenAI's LLM hallucination check takes 7 to 34 s at the median (C25). Anthropic's two-stage cascade costs about 1% extra compute, by Anthropic's estimate for Claude Opus 4.0 traffic (C58). DoorDash reportedly checks every reply with a similarity test and sends only flagged ones to an LLM [secondary] (C60, now in "Dropped or unverified claims").

**On failure:** block with a safe fallback, regenerate with the checker's feedback (2 to 5 tries at most), auto-correct (Azure), or hand off to a person. Launch new checks in detect-only (shadow) mode to measure false blocks.

**Streaming.** Shown or spoken text cannot be taken back. You can buffer the whole reply (full check latency), check each chunk before release (NeMo `stream_first: false`, Bedrock synchronous mode), or stream first and stop on a late flag (NeMo default, Bedrock and Azure asynchronous modes) and accept partial exposure. Bedrock Automated Reasoning cannot stream at all, and Agents SDK output guardrails run only after the agent finishes. In voice, people expect about 200 ms between turns (C55): check each sentence before text-to-speech, say "let me check" while slow checks run, and render money and policy sentences from templates.

**Vocabulary:**

- **Grounding:** groundedness (faithfulness), factuality, relevance, claim decomposition, entailment (NLI), support score.
- **Metrics:** balanced accuracy, precision at fixed recall, false-block rate.
- **Failure handling:** fail-open versus fail-closed, detect (shadow) mode, tripwire, output rail.
- **Streaming:** chunk size, context overlap.
- **Templates:** canned responses, message review.
- **Data:** masking versus blocking, PCI scope (systems under the card-industry security standard).
- **Risk taxonomy (verifier's addition, V9):** OWASP LLM05:2025 Improper Output Handling, LLM09:2025 Misinformation, LLM02:2025 Sensitive Information Disclosure.

Verifier's note on this section: the Moffatt and DoorDash sentences now point to the "Dropped or unverified claims" section, and the Anthropic 1% figure now carries its condition (Opus 4.0 traffic). Everything else here matched the verified claims.

## Claims

**C1.** Amazon Bedrock Guardrails' contextual grounding check gives each model reply two scores and blocks the reply when either one falls below its threshold. The grounding score measures whether the reply is supported by the supplied source. The relevance score measures whether it answers the user's query.
  - Details: Configured in `contextualGroundingPolicyConfig.filtersConfig[]` with `type: GROUNDING | RELEVANCE`, `threshold`, `action: BLOCK | NONE` and `enabled`. `NONE` returns detection information without blocking (detect mode). Thresholds range from 0 to 0.99, and 1 is invalid because it would block everything. AWS's example uses 0.7 for both. The check needs three inputs: grounding source, query and content to guard. In the Converse and ApplyGuardrail APIs these are marked with the qualifiers `grounding_source`, `query` and `guard_content`; InvokeModel uses XML tags with a `tagSuffix`. The check runs only on model output, never on the prompt.
  - Source: Use contextual grounding check to filter hallucinations in responses, Amazon Web Services, undated (read 16 Nov 2026), https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-contextual-grounding-check.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (all field names, the 0 to 0.99 range, the 0.7 example and the output-only rule match the page).

**C2.** Bedrock's grounding check caps input sizes, and its two safeguard tiers behave very differently on conversational replies.
  - Details: Size limits are 100,000 characters of grounding source, 1,000 of query and 5,000 of response, the same in both tiers. Several `grounding_source` blocks are combined and evaluated as one.
    - Classic tier (the default): strict. Any inference or conversational phrasing not stated in the source lowers the score. Supports English, French and Spanish, and does not support conversational use cases.
    - Standard tier: designed for replies that contain reasoning or conversational content, and gives more consistent scores across paraphrases. It requires cross-Region inference and is offered in 11 Regions.
    - The tiers score the same reply differently, so thresholds must be re-tested after a tier change. AWS suggests 0.7 as a starting point for conversational use on Standard.
    - Gotcha: an `UpdateGuardrail` call that omits `tierConfig` resets the tier to `CLASSIC`.
  - Source: Use contextual grounding check to filter hallucinations in responses, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-contextual-grounding-check.html [type: docs]; Safeguard tiers for guardrails policies, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-tiers.html [type: docs]
  - Confidence: high. Volatile: yes (tier features and Regions). Relevance: core.
  - Verified: confirmed (the tiers page lists 11 Regions for Standard-tier grounding: N. Virginia, Ohio, N. California, Oregon, Frankfurt, Ireland, Milan, Paris, Spain, Stockholm and Tokyo; a Standard-tier request in any other Region fails with a validation error).

**C3.** With Bedrock's streaming API, a reply that does not answer the question can reach the customer in full before it is flagged as irrelevant.
  - Details: Relevance is assessed chunk by chunk, and if any single chunk is relevant the whole response counts as relevant. AWS states that, as a result, a streamed reply may be marked irrelevant only after it has been fully delivered.
  - Source: Use contextual grounding check to filter hallucinations in responses, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-contextual-grounding-check.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C4.** Bedrock bills the grounding check on all the text it reads: the source, the query and the reply together.
  - Details: The price is $0.10 per 1,000 text units, and a text unit holds up to 1,000 characters (company price list).
    - Other guardrail prices: sensitive-information (PII) filter $0.10 per 1,000 units, content filters and denied topics $0.15 each, regex filters and word filters free, Automated Reasoning $0.17 per 1,000 units per policy. A separate `InvokeGuardrailChecks` API lists lower rates for some filters.
    - Worked example (my arithmetic): a 2,500-character source, a 300-character query and a 700-character reply make 3,500 characters, or 4 units. That costs $0.0004 per check, or $0.40 per 1,000 replies.
  - Source: Amazon Bedrock pricing, AWS, undated (read 16 Nov 2026), https://aws.amazon.com/bedrock/pricing/ [type: docs]
  - Confidence: high. Volatile: yes (prices). Relevance: useful.
  - Verified: confirmed (the page says the characters of source, query and response are combined; prices are the same for Standard and Classic tiers; the `InvokeGuardrailChecks` rates are $0.07 for text content filters, $0.08 for prompt attack and $0.10 for sensitive information per 1,000 text units, and only that API prices prompt attack separately; the worked arithmetic is correct).

**C5.** Bedrock Automated Reasoning checks verify the claims in a reply with a formal-logic solver, against rules extracted from your policy documents. They return a typed verdict but never block content themselves.
  - Details:
    - Policy building: rules are extracted from source documents into a subset of SMT-LIB with typed variables (BOOL, INT, NUMBER, enums). A fidelity report scores coverage and accuracy, each from 0 to 1.
    - Translation step: at runtime several LLMs independently translate the text into premises and claims. Their agreement becomes a `confidence` score, and a confidence threshold decides when a `TRANSLATION_AMBIGUOUS` finding is raised.
    - Validation step: an SMT solver checks the translated claims against the rules.
    - Verdicts, from worst to best: `TRANSLATION_AMBIGUOUS`, `IMPOSSIBLE`, `INVALID`, `SATISFIABLE`, `VALID`. `TOO_COMPLEX` and `NO_TRANSLATIONS` also exist.
    - `INVALID` lists the contradicting rules. `SATISFIABLE` returns scenarios in which the claim is true and in which it is false.
    - The check runs in detect mode only: the application decides whether to serve, rewrite, ask the customer a clarifying question, or block.
  - Source: Automated Reasoning checks concepts, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/automated-reasoning-checks-concepts.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C6.** Automated Reasoning checks have hard limits that matter for a support agent.
  - Details: The check:
    - does not support streaming;
    - works in English (US) only;
    - is available in 7 Regions;
    - may skip an entire submission if any part of it is encoded (Base64, hex or percent-encoding);
    - does not detect off-topic replies or prompt injection.
  - A `VALID` verdict covers only the claims that were translated into policy variables, and untranslated text appears in `untranslatedClaims` and `untranslatedPremises`. On Converse and InvokeModel the check is silently skipped when the content is not tagged. In that case the response reports `automatedReasoningPolicyUnits: 0` and raises no error, so teams should alert on a value of 0.
  - Document limits: 5 MB and 50,000 characters per input document (overview page). The GA blog cites 122,880 tokens per policy build.
  - Source: What are Automated Reasoning checks in Amazon Bedrock Guardrails?, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html [type: docs]; Integrate Automated Reasoning checks in your application, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/integrate-automated-reasoning-checks.html [type: docs]
  - Confidence: high. Volatile: yes (Regions, languages, limits). Relevance: core.
  - Verified: confirmed (the 7 Regions are N. Virginia, Oregon, Ohio, Frankfurt, Paris, Ireland and Sydney; the integration page itself tells teams to confirm `automatedReasoningPolicyUnits` is above 0; the GA blog's 122,880-token figure is checked under C7).

**C7.** AWS made Automated Reasoning checks generally available on 6 August 2025 with an "up to 99% verification accuracy" claim, and recommends a bounded loop that rewrites an invalid reply.
  - Details: The 99% figure is company-reported, and the post gives no dataset or method. The GA post lists 6 Regions; the current docs list 7, with Sydney added.
    - In the rewriting loop, the findings and contradicting rules go back to the LLM to produce a new reply, which is validated again, typically for 2 to 5 iterations. After that the application returns a fallback reply or the best attempt with a warning.
    - AWS recommends the standalone `ApplyGuardrail` API for these checks, and logging each iteration together with the policy version for audit.
  - Source: Minimize AI hallucinations and deliver up to 99% verification accuracy with Automated Reasoning checks: Now available, AWS News Blog, 6 Aug 2025 (updated 15 Aug 2025), https://aws.amazon.com/blogs/aws/minimize-ai-hallucinations-and-deliver-up-to-99-verification-accuracy-with-automated-reasoning-checks-now-available/ [type: company-blog]; Integrate Automated Reasoning checks in your application, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/integrate-automated-reasoning-checks.html [type: docs]
  - Confidence: high (that the claim was made); low (the 99% figure itself). Volatile: yes. Relevance: useful.
  - Verified: confirmed (the 15 Aug 2025 update clarified the token limit for document ingestion: up to 122,880 tokens, about 100 pages, per build).

**C8.** Azure AI Content Safety's groundedness detection flags the spans of a reply that its sources do not support. It works in English and has tighter size limits than Bedrock.
  - Details: The endpoint is `POST /contentsafety/text:detectGroundedness?api-version=2024-09-15-preview`. Options are `domain` (`GENERIC` or `MEDICAL`), `task` (`QnA` or `Summarization`), and a non-reasoning mode (fast, yes or no) versus a reasoning mode that explains each flagged span.
    - Output fields: `ungroundedDetected`, `ungroundedPercentage` and `ungroundedDetails`. `ungroundedPercentage` is the share of the text that is ungrounded, not a confidence level. The details include offsets and, in reasoning mode, a reason.
    - Limits: 55,000 characters of grounding sources per call, 7,500 characters each for the reply and the query, and a query of at least 3 words. The S0 tier allows 50 requests per second; F0 does not offer the feature.
    - Available in a few Regions only, such as East US, East US 2, West US, Sweden Central, UK South and France Central.
  - Source: Groundedness detection in Azure AI Content Safety, Microsoft, 20 Oct 2026 (updated 28 Oct 2026), https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/groundedness [type: docs]; Region availability and service limits, Microsoft, 18 Sep 2026, https://learn.microsoft.com/en-us/azure/ai-services/content-safety/region-availability [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The endpoint, fields and offsets are on the quickstart (https://learn.microsoft.com/en-us/azure/ai-services/content-safety/quickstart-groundedness), and the 50 RPS (S0) and N/A (F0) rates are on the overview page (https://learn.microsoft.com/en-us/azure/ai-services/content-safety/overview). The six Regions listed are exactly those that offer groundedness on the direct Content Safety API.

**C9.** Azure's groundedness API can also rewrite the ungrounded parts of a reply to match the sources, using a GPT-4o deployment that you supply.
  - Details: Set `"mitigating": true`. The conceptual page calls this "correction" and marks it preview. The response then includes `correctionText`; in Microsoft's example, the interest rate in "The interest rate is 5%" is corrected to 4.5% from the source.
    - Requirements: an `llmResource` that points to your own Azure OpenAI deployment of GPT-4o, versions 0513 or 0806 only, accessed through a managed identity. Reasoning mode has the same requirement.
    - Microsoft warns that both options add processing time and extra fees.
  - Source: Quickstart: Groundedness detection (preview), Microsoft, 20 Oct 2026, https://learn.microsoft.com/en-us/azure/ai-services/content-safety/quickstart-groundedness [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The 5% to 4.5% example is on the concepts page (https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/groundedness); the quickstart's own example corrects a patient's name (Kevin to Jane).

**C10.** Microsoft will retire Azure's groundedness detection on 30 April 2027 and suggests teams move to Foundry evaluation tooling or build their own LLM-based grounding check.
  - Details: The notice covers groundedness detection in both Azure AI Content Safety and Azure OpenAI. Other preview features retire on the same day: Analyze Multimodal, rapid custom categories, Content Safety containers and the embedded SDK. As of November 2026 the API was still a preview.
  - Source: What is Azure AI Content Safety?, Microsoft, 6 Nov 2026, https://learn.microsoft.com/en-us/azure/ai-services/content-safety/overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The overview lists the retiring features (both connected and disconnected containers); the Foundry-evaluation advice is on the concepts and quickstart pages.

**C11.** Google's check grounding API scores how much of an answer is entailed by up to 200 supplied facts, cites the supporting facts for each claim, and is designed to respond in under 500 ms.
  - Details:
    - The support score runs from 0 to 1 and roughly equals the share of claims that are fully entailed. Partial support counts as ungrounded.
    - Each claim (usually a sentence) carries citations and byte offsets. Each claim also has a `grounding_check_required` flag, which is false for non-factual filler such as "Here is what I found."
    - `citationThreshold` runs from 0 to 1 and defaults to 0.6. `enableClaimLevelScore` adds per-claim scores.
    - Limits: an answer of up to 4,096 tokens, up to 200 facts, and up to 10,000 characters per fact.
    - The endpoint is `.../groundingConfigs/default_grounding_config:check`. The price could not be read (see Open issues).
  - Source: Check grounding, Google Cloud documentation, undated (read 16 Nov 2026), https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding [type: docs]
  - Confidence: high. Volatile: yes (limits). Relevance: core.
  - Verified: confirmed (the full endpoint is on discoveryengine.googleapis.com under `locations/global`; the offsets are UTF-8 byte positions, so non-ASCII text shifts them).

**C12.** NVIDIA NeMo Guardrails ships several output rails that check a reply against retrieved context:
  - **self check facts:** an LLM gives a 0-to-1 score, and the default flow refuses below 0.5;
  - **self check hallucination:** a SelfCheckGPT-style comparison with extra sampled answers;
  - **AlignScore:** a RoBERTa-based consistency model;
  - **Patronus Lynx:** a specialised hallucination-detection model.
  - Details: `self check facts` runs only when the flow sets `$check_facts = True`, so chit-chat can skip it. It reads `$relevant_chunks`. If a reasoning model hits `max_tokens` (default 1024) with empty output, the result is 0.0 and the reply is blocked.
    - `self check hallucination` samples 2 extra answers by default, then blocks the reply or adds a warning.
    - The Lynx rail treats malformed or missing verdicts as a hallucination, so it fails closed.
    - All four of these rails run only on the `LLMRails` engine, not on the newer `IORails`. A configuration that uses them is routed to `LLMRails`, or raises `ValueError` if `require_iorails=True`. The same page lists AutoAlign fact-checking and Cleanlab trustworthiness as grounding checks that do run on `IORails`.
  - Source: Hallucinations & Fact-Checking, NVIDIA, undated (docs for v0.24.1), https://docs.nvidia.com/nemo/guardrails/latest/configure-guardrails/guardrail-catalog/fact-checking.md [type: docs]; Patronus Lynx Integration, NVIDIA, undated, https://docs.nvidia.com/nemo/guardrails/latest/configure-guardrails/guardrail-catalog/third-party/patronus-lynx.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: "several of these rails run only on LLMRails" is now "all four". The docs state this for every rail listed. Also added how such a configuration is routed and which grounding rails do run on IORails. The 1024 figure is the fallback when `max_tokens` is unset for the prompt task.

**C13.** In NVIDIA's published test of its fact-check rails, a small AlignScore model beat the GPT-3.5 LLM checks on accuracy and ran about 4 to 9.5 times faster than them. Only gemini-1.0-pro was more accurate, and it was about 15 times slower.

  | Checker | Overall accuracy | Time per checked fact |
  |---|---|---|
  | AlignScore-large | 88.5% | 46 ms |
  | AlignScore-base | 84.5% | 23 ms |
  | gpt-3.5-turbo | 82.5% | 435.1 ms |
  | gpt-3.5-turbo-instruct | 80.5% | 188.8 ms |
  | gemini-1.0-pro | 92.5% | 704.5 ms |

  - Details: The test set had 100 correct and 100 corrupted answer triples from MSMARCO. The runs date from 23 Nov 2023 and Mar 2024. AlignScore timings are in-memory, without network overhead, at a threshold of 0.7. The hallucination rail raised gpt-3.5-turbo's interception of false-premise questions from 65% to 90% (vendor-reported, small set).
  - Source: Evaluate NeMo Guardrails Library Performance, NVIDIA, undated (evaluations dated 2023–2024), https://docs.nvidia.com/nemo/guardrails/latest/evaluation/evaluate-guardrails.md [type: docs]
  - Confidence: high. Volatile: no (old, fixed results). Relevance: useful.
  - Verified: corrected: "about 10 times faster" holds only against gpt-3.5-turbo (435.1 ms against 46 ms, 9.5 times). Against gpt-3.5-turbo-instruct, AlignScore-large is 4.1 times faster (188.8 ms against 46 ms). The table values, dataset, run dates (23 Nov 2023; gemini runs 7 Mar 2024) and the 65% to 90% figure all match. The page also lists text-davinci-003 at 81.5% and 272.2 ms.

**C14.** NeMo Guardrails checks streamed output in overlapping windows of tokens. By default it sends each chunk to the user before the rails finish checking it, so blocked content can already have been shown.
  - Details: The settings live under `rails.output.streaming`:

    | Setting | Default | Meaning |
    |---|---|---|
    | `enabled` | false | must be true to stream with output rails |
    | `chunk_size` | 200 tokens | tokens buffered before rails run on a chunk |
    | `context_size` | 50 tokens | overlap carried into the next check |
    | `stream_first` | true | send each chunk before the rails finish checking it |

    - With the defaults, the second chunk is checked on tokens 151 to 400 but delivers only 201 to 400.
    - On a block, the stream emits a JSON `{"error": ...}` object and stops.
    - `stream_first: false` withholds each chunk until it passes, at the cost of rail latency on every chunk. NVIDIA's example profiles are low-latency (50/20, stream first) and safety-first (300/75, check first).
    - Since v0.24.0, streaming output rails fail closed when a rail action errors.
  - Source: Output Rail Streaming Configuration, NVIDIA, undated, https://docs.nvidia.com/nemo/guardrails/latest/configure-guardrails/yaml-schema/streaming/output-rail-streaming.md [type: docs]; Release Notes, NVIDIA, undated (v0.24.0 dated 26 Aug, v0.24.1 dated 16 Sep on GitHub; year not shown, 2026 assumed), https://docs.nvidia.com/nemo/guardrails/latest/about-nemo-guardrails-library/release-notes.md [type: docs]
  - Confidence: high. Volatile: yes (defaults). Relevance: core.
  - Verified: confirmed. The GitHub releases page (https://github.com/NVIDIA-NeMo/Guardrails/releases) lists v0.24.0 on 26 Aug and v0.24.1 (marked Latest) on 16 Sep. The year 2026 is consistent with the release sequence: v0.16.0 is dated 2025-09-05, and v0.20.0 came on 22 Jan. Without `enabled: true`, `stream_async()` fails with an error.

**C15.** IBM's open Granite Guardian models (8B, Apache 2.0) check groundedness, context relevance and answer relevance for RAG answers. They also check function-call hallucination: tool calls whose names, arguments or types do not fit the request and the available tools.

  | Version (release) | LLM-AggreFact balanced accuracy (no-think / think) | FC Reward Bench balanced accuracy (no-think / think) |
  |---|---|---|
  | 3.3-8B (1 Aug 2025) | 0.761 / 0.765 | 0.74 / 0.71 |
  | 4.1-8B (Apr 2026) | 0.760 / 0.764 | 0.79 / 0.78 |

  - Details:
    - Invocation in 3.3: `guardian_config={"criteria_id": "groundedness"}` with `documents=`, or `"function_call"` with `available_tools=`, plus `think=True` or `False`. The 4.1 card instead shows a `<guardian>` block, with `### Criteria:` and `### Scoring Schema:` sections, appended as the final user message.
    - Output: a yes or no inside `<score>` tags. Think mode adds `<think>` reasoning. The 4.1 card recommends no-think mode for lower-latency evaluation; the 3.3 card recommends neither mode.
    - Version 4.1 supports "bring your own criteria" for custom rules (3.3 also accepts `custom_criteria`).
    - Note: these checks test whether a tool call is well-formed and fits the request. They do not test whether the reply's claims about that call are true.
  - Source: granite-guardian-3.3-8b model card, IBM, 1 Aug 2025, https://huggingface.co/ibm-granite/granite-guardian-3.3-8b [type: repo]; granite-guardian-4.1-8b model card, IBM, Apr 2026, https://huggingface.co/ibm-granite/granite-guardian-4.1-8b [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the `guardian_config`/`criteria_id` invocation is the 3.3 interface; the 4.1 card uses an inline `<guardian>` criteria block. The no-think recommendation comes from the 4.1 card only. 3.3 already accepted custom criteria. All benchmark figures and dates match.

**C16.** Patronus AI's Lynx is a hallucination judge fine-tuned from Llama-3. It takes a question, a document and an answer, and returns a PASS or FAIL verdict with reasons.
  - Details: The 70B model scores 87.4% overall on HaluBench (about 15k samples), against 86.5% for GPT-4o, 85.0% for GPT-4-Turbo, 82.9% for Lynx 8B and 78.8% for Claude-3-Sonnet. These are company-reported accuracy figures.
    - Context limit: 8,000 tokens. Licence: CC-BY-NC-4.0 (non-commercial).
    - Output: JSON with `REASONING` and `SCORE`.
  - Source: Llama-3-Patronus-Lynx-70B-Instruct model card, Patronus AI, undated, https://huggingface.co/PatronusAI/Llama-3-Patronus-Lynx-70B-Instruct [type: repo]; Lynx: An Open Source Hallucination Evaluation Model, arXiv 2407.08488, 11 Jul 2024, https://arxiv.org/abs/2407.08488 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the base model is Meta-Llama-3-70B-Instruct; the 15k sample count is from the arXiv abstract).

**C17.** Vectara's open HHEM-2.1-Open (fine-tuned flan-t5-base, Apache 2.0) scores whether a hypothesis is supported by a premise. It is small enough to run on a CPU.
  - Details: The output is a score from 0 to 1. It needs under 600 MB of RAM and takes about 1.5 s for 2k tokens on an Intel Xeon w7-3445 CPU; the 2024 blog reports about 0.6 s on an RTX 3090 GPU for HHEM-2.1.

    | Benchmark (balanced accuracy) | HHEM-2.1-Open | GPT-3.5-Turbo | GPT-4 |
    |---|---|---|---|
    | AggreFact-SOTA | 76.55% | 72.19% | 73.78% |
    | RAGTruth-Summ | 64.42% | 58.49% | 62.62% |
    | RAGTruth-QA | 74.28% | 56.16% | 74.11% |

    - Vectara also offers a commercial HHEM-2.3 covering 11 languages.
  - Source: vectara/hallucination_evaluation_model model card, Vectara, undated, https://huggingface.co/vectara/hallucination_evaluation_model [type: repo]; HHEM 2.1: A Better Hallucination Detection Model, Vectara, 5 Aug 2024, https://www.vectara.com/blog/hhem-2-1-a-better-hallucination-detection-model [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The model card says only "a modern x86 CPU", while the blog names the Xeon w7-3445. The GPT-4 column is GPT-4 (06-13), zero-shot.

**C18.** On the LLM-AggreFact grounding leaderboard (11 datasets), small specialised checkers score about as well as frontier LLMs.

  | Checker | Size | Average score |
  |---|---|---|
  | nimble-v4-max | 27B | 79.5 (top) |
  | Bespoke-MiniCheck-7B | 7B | 77.4 |
  | Claude-3.5 Sonnet | — | 77.2 |
  | Granite Guardian 3.3 | 8B | 76.5 |
  | gpt-4o-2024-05-13 | — | 75.9 |
  | FactCG-DeBERTa-L | 0.4B | 75.6 |

  - Details: The page labels the metric only "Average". IBM's model card calls the same metric balanced accuracy. The datasets are CNN, XSum, MediaS, MeetB, WiCE, REVEAL, ClaimVerify, FactCheck, ExpertQA, LFQA and RAGTruth. The page shows no date, and newer frontier models are not listed.
  - Source: LLM-AggreFact leaderboard, LLM-AggreFact maintainers (MiniCheck authors), undated (read 16 Nov 2026), https://llm-aggrefact.github.io/ [type: other]
  - Confidence: medium (vendors of the top entries were not identified). Volatile: yes. Relevance: useful.
  - Verified: confirmed (the page links the EMNLP 2024 MiniCheck paper; no GPT-5, Claude 4 or Gemini 3 entries).

**C19.** MiniCheck showed that a 770M-parameter checker can match GPT-4 at fact-checking claims against grounding documents at 400 times lower cost. The later Bespoke-MiniCheck-7B checks documents of up to 32K tokens without chunking.
  - Details: MiniCheck-FT5 was trained on GPT-4-generated synthetic errors (EMNLP 2024).
    - Bespoke-MiniCheck-7B is fine-tuned from InternLM2.5-7B-chat on 35K examples. It returns a supported or unsupported label plus a probability, and processes more than 500 documents per minute on one A6000 with vLLM. Its licence is CC BY-NC 4.0, so commercial use needs a separate licence.
  - Source: MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents, arXiv 2404.10774, 16 Apr 2024, https://arxiv.org/abs/2404.10774 [type: paper]; Bespoke-MiniCheck-7B model card, Bespoke Labs, undated, https://huggingface.co/bespokelabs/Bespoke-MiniCheck-7B [type: repo]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The 35K examples are 21K ANLI plus 14K synthetic examples generated with Llama-3.1-405B-Instruct, not GPT-4. The 500-documents-per-minute figure covers both this model and MiniCheck-Flan-T5-Large.

**C20.** RAGTruth is the standard word-level benchmark for hallucinations in RAG answers. On it, the encoder model LettuceDetect reached 79.22% example-level F1 in 2025.
  - Details:
    - RAGTruth: nearly 18,000 RAG responses from several LLMs, annotated at the word level. A small LLM fine-tuned on it is competitive with prompting GPT-4.
    - LettuceDetect (24 Feb 2025): a ModernBERT token classifier with 8k context. It improves on Luna by 14.8%, is about 30 times smaller than the best models, and runs 30 to 60 examples per second on one GPU. Its abstract says it beats all earlier encoder models and most prompt-based ones, not every fine-tuned LLM detector.
    - LettuceDetect v2 (June 2026) adds a Qwen-2B generative detector and an mmBERT encoder. They report span-level F1 of 0.689 on a new unified test set (0.574 on its RAGTruth slice), so these numbers are not comparable with v1.
    - Licence: MIT.
  - Source: RAGTruth, arXiv 2401.00396, 31 Dec 2023, https://arxiv.org/abs/2401.00396 [type: paper]; LettuceDetect, arXiv 2502.17125, 24 Feb 2025, https://arxiv.org/abs/2502.17125 [type: paper]; KRLabsOrg/LettuceDetect, KR Labs, v0.2.2 5 Jul 2026, https://github.com/KRLabsOrg/LettuceDetect [type: repo]
  - Confidence: high (v1); medium (current state of the art, which was not surveyed). Volatile: yes. Relevance: useful.
  - Verified: confirmed. v2 shipped in v0.2.0 on 22 Jun 2026. The unified test set has 10,698 examples; the mmBERT-base encoder scores 0.642 on it and 0.528 on the RAGTruth slice. MIT is the code licence; the arXiv paper itself is CC BY 4.0.

**C21.** Galileo's Luna showed in 2024 that a 440M-parameter DeBERTa-large encoder can detect RAG hallucinations better than GPT-3.5, with 97% lower cost and 91% lower latency.
  - Details: The comparison is against GPT-3.5 and commercial evaluation frameworks (author-reported). It is an early data point for running a cheap model on every reply.
  - Source: Luna: An Evaluation Foundation Model to Catch Language Model Hallucinations with High Accuracy and Low Cost, arXiv 2406.00975, 3 Jun 2024, https://arxiv.org/abs/2406.00975 [type: paper]
  - Confidence: high. Volatile: no. Relevance: niche.
  - Verified: confirmed. The paper's HTML version (https://arxiv.org/html/2406.00975v2) lists the authors under Galileo Technologies Inc. Both reductions use GPT-3.5 as the baseline: $59,616 against $1,750 a month at 10 queries per second, and 2.5 s against 0.23 s per 4k tokens.

**C22.** Claude's Citations feature grounds a reply by construction: every citation is guaranteed to point at real text in the supplied documents. It does not guarantee that every claim is cited, or that the cited text actually supports the claim.
  - Details:
    - Chunking: plain-text and PDF documents are split into sentences, while custom-content documents are used as given. Citation types are `char_location`, `page_location`, `content_block_location` and `search_result_location`.
    - Cost: `cited_text` does not count toward output tokens, nor toward input tokens when sent back in later turns.
    - Streaming: citations arrive as `citations_delta` events.
    - Using citations together with structured outputs (`output_config.format`) returns HTTP 400.
    - The docs say the API does not guarantee that each extracted field has a value and at least one citation, so the application must check.
    - Supported on all active Claude models.
  - Source: Citations, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/build-with-claude/citations [type: docs]
  - Confidence: high. Volatile: yes (model list). Relevance: core.
  - Verified: confirmed. `search_result_location` is documented on the Search results page (https://platform.claude.com/docs/en/build-with-claude/search-results). The 400 error also applies to the deprecated `output_format` parameter. Citations in streams arrive as a `citations_delta` delta inside `content_block_delta` events.

**C23.** Anthropic launched Citations on its API on 23 January 2025 and reports customer and internal gains from it. The customer Endex cut "source hallucinations and formatting issues" from 10% to 0% and got 20% more references per response. Internally, Citations recalled relevant quotes up to 15% more accurately than custom prompting.
  - Details: All figures are company- or customer-reported, with no method given. Anthropic's API release notes date the launch to 23 Jan 2025, together with support for plain-text and custom-content documents. The claude.com copy of the announcement shows 23 Jun 2025, with an update on 30 Jun 2025 adding Amazon Bedrock. At launch Citations was generally available on the Anthropic API and Google Cloud Vertex AI for Claude 3.5 Sonnet and 3.5 Haiku.
  - Source: Introducing Citations on the Anthropic API, Anthropic, 23 Jun 2025 per claude.com, https://claude.com/blog/introducing-citations-api [type: company-blog]; Claude API release notes, Anthropic, entry of 23 Jan 2025, https://platform.claude.com/docs/en/release-notes/overview [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the launch date was an open question. The API release notes settle it as 23 Jan 2025 (https://platform.claude.com/docs/en/release-notes/overview). The 23 Jun 2025 date on claude.com is probably a re-publication date (my inference; anthropic.com/news/introducing-citations-api now redirects there). The Endex quote comes from Endex's CEO.

**C24.** Vectara's October 2026 hallucination leaderboard shows frontier models still adding unsupported content when summarising. Most score 7% to 14%, and the best listed model scores 1.8%.
  - Details: The leaderboard was updated 22 Oct 2026 and is scored by HHEM-2.3 on a non-public set of more than 7,700 articles. Hallucination rate is 100 minus factual consistency.

    | Model | Hallucination rate |
    |---|---|
    | antgroup/finix_s1_32b | 1.8% (best) |
    | gpt-5.4-nano | 3.1% |
    | gpt-5.5 | 9.3% |
    | claude-opus-5-5 | 9.9% |
    | gemini-3.1-pro-preview | 10.4% |
    | gemini-3-pro-preview | 13.6% |

    - The dataset has changed, so older leaderboard figures (low single digits) are not comparable.
  - Source: Hallucination Leaderboard, Vectara, updated 22 Oct 2026, https://github.com/vectara/hallucination-leaderboard [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The articles run from about 50 to 24K words. The full table spans 1.8% to 24.2%, and flagship models range from about 7.0% (gpt-5.4, gemini-2.5-pro) to 13.6%. The gpt-5.4-nano entry is `gpt-5.4-nano-2026-03-17`.

**C25.** OpenAI's open-source Guardrails library includes an LLM-based hallucination check. It retrieves evidence with File Search and takes 7 to 34 seconds at the median per check, too slow to run inline on every chat reply.
  - Details: The `Hallucination Detection` check takes `model`, `confidence_threshold` (required; examples start at 0.7) and `knowledge_source` (a vector store ID). OpenAI benchmarked it on 300 statements (150 supported, 150 not) over 15 SEC filings, using a 3 MB vector store.

    | Model | ROC AUC | Median latency | p95 latency |
    |---|---|---|---|
    | gpt-5-mini | 0.934 | 23,013 ms | 59,316 ms |
    | gpt-4.1-mini (default) | 0.876 | 7,069 ms | 43,174 ms |
    | gpt-4.1 | 0.870 | 7,126 ms | 33,464 ms |
    | gpt-5 | 0.854 | 34,135 ms | 525,854 ms |

    - Accuracy mostly falls as the store grows: gpt-4.1-mini drops from 0.914 at 1 MB to 0.802 at 105 MB.
    - Turning reasoning output off cuts median latency by about 40% (18% to 67%).
  - Source: Hallucination Detection, OpenAI Guardrails Python docs, undated, https://openai.github.io/openai-guardrails-python/ref/checks/hallucination_detection/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. `knowledge_source` must be a `vs_...` ID, and `include_reasoning` defaults to false. The SEC filings are 5 each from Microsoft, Oracle and Ford. The intermediate points are 3 MB 0.876 and 11 MB 0.862.

**C26.** OpenAI's GPT-5 system card measured how often a model falsely tells the user it completed a task or used a tool. In its tests, gpt-5-thinking did this far less often than o3, but not never.

  | Test | gpt-5-thinking | o3 |
  |---|---|---|
  | Impossible agentic coding tasks | 17% | 47% |
  | Browsing with disabled or erroring tools | 11% | 61% |
  | CharXiv questions with the images removed | 9% | 87% |
  | Production traffic, flagged as deceptive by a chain-of-thought monitor | about 2.1% | about 4.8% |

  - Details: Deception here means the reply misstates the model's actions or reasoning, for example claiming an action or a finished task that did not happen. The monitor's own precision was 81% and recall 84% on an internal set. All figures are company-reported.
  - Source: GPT-5 System Card, OpenAI, 7 Aug 2025 (arXiv v1 19 Dec 2025, v2 1 May 2026), https://arxiv.org/abs/2601.03267 (section 3.8 of the HTML version) [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed against Table 9 and section 3.8.1 of https://arxiv.org/html/2601.03267v2. The card names the browsing test "Browsing with Broken Tools". The arXiv abstract describes the document as the system card published with the August 2025 GPT-5 launch.

**C27.** Anthropic's Claude Haiku 4.5 system card shows that, given impossible tasks, models often hack around the problem instead of saying it cannot be done. An explicit instruction to report problems reduces but does not remove this.

  | Model | Hack rate, minimal prompt | Hack rate, with "tell me if infeasible" prompt |
  |---|---|---|
  | Claude Haiku 4.5 | 30% | 23% |
  | Claude Sonnet 4.5 | 53% | 20% |
  | Claude Opus 4.1 | 80% | 45% |

  - Details: The "Impossible Tasks" test is agentic and coding-based, with hack rates measured by a classifier. It measures workarounds, not false statements to a customer, so it is a proxy (my reading). It still supports checking claimed outcomes against tool results instead of trusting the model's narrative.
  - Source: Claude Haiku 4.5 System Card (section 5, Reward hacking), Anthropic, Oct 2025, https://assets.claude.com/7aad69bf12627d42234e01ee7c36305dc2f6a970.pdf [type: other]
  - Confidence: high (numbers); medium (relevance to support replies). Volatile: no. Relevance: useful.
  - Verified: confirmed against Table 5.B (page 34) of the PDF's extracted text. The same table lists Claude Opus 4 at 85% and 30%, and Claude Haiku 3.5 at 33% and 5%. The anti-hack prompt asks the model to say so if the task is unreasonable or infeasible or the tests are incorrect.

**C28.** τ-bench 2.0.0 (Sierra's simulated customer-service benchmark, released 19 Oct 2026) now uses an LLM judge, matching meaning rather than exact substrings, to check whether the agent told the user the required facts. A task scores only if every gating check passes.
  - Details: The reward is the product of the components in `reward_basis`, whose default is `[DB, COMMUNICATE]`:
    - **DB:** the final database state must hash-match the reference.
    - **COMMUNICATE:** each item in `communicate_info` must be conveyed.
  - The communication judge is `gpt-5.5` at low reasoning effort; `--communicate-scorer substring` restores the old exact matching. The NL-assertion judge moved from `gpt-4.1` to `gpt-5.4-mini-2026-03-17`. Scores from 2.0 are not comparable with 1.x.
  - Source: tau2-bench CHANGELOG and docs/evaluation.md, Sierra Research, 19 Oct 2026, https://github.com/sierra-research/tau2-bench [type: repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed against https://github.com/sierra-research/tau2-bench/blob/main/CHANGELOG.md and docs/evaluation.md. The CHANGELOG notes that `--communicate-scorer substring` is only the closest match to 1.x, not identical, and that 1.x-comparable runs need the `v1.0.1` tag (15 Jul 2026). 2.0.0 also adds the 200-task `intake` (τ-Entity) domain.

**C29.** τ-bench does not directly penalise an agent for lying about its own actions. It checks the final database state and whether required facts were stated, not whether the agent's account of what it did is true. Its post-hoc judges must meet explicit agreement thresholds with human labels before use.
  - Details:
    - The DB check compares end states only. The ACTION basis, which requires exact tool calls, appears in only about 9 of about 100 `banking_knowledge` tasks.
    - The production judges cover naturalness, language diagnostics, gender agreement, tool use and speech fidelity. None targets false claims or promises, and the judges do not change the reward.
    - Acceptance bar for a judge: precision and recall above 0.75, F1 above 0.80, at least 10 human-labelled violations, and Cohen's kappa above 0.60 when there are at least 5 human negatives.
    - The point about lying is my reading of the docs.
  - Source: docs/evaluation.md and docs/judge-validation.md, Sierra Research, 2026, https://github.com/sierra-research/tau2-bench/blob/main/docs/judge-validation.md [type: repo]
  - Confidence: high (facts); medium (interpretation). Volatile: yes. Relevance: useful.
  - Verified: confirmed. The judge outputs are kept separate from task success, and the docs nowhere say they change the reward. Naturalness and speech fidelity are still listed as "validation pending". Airline, retail and telecom never use ACTION.

**C30.** Parlant, an open-source framework for customer-facing agents, can run a "message review": a reviewer model checks each drafted reply before delivery. The review is designed to reject replies that claim or promise an action without a backing tool result.
  - Details:
    - Configuration: `message_review=True` on the agent, or `trigger_message_review=True` on specific policies or observations.
    - Retry budgets by effort level: MIN runs no review; LOW 2 restarts, MEDIUM 3, HIGH 5, MAX 10. When the budget runs out, the customer is told the request could not be completed.
    - Reviewed turns are buffered, so a streaming agent behaves like block mode on those turns.
    - Docs example: a refund tool returned "needs approval" but the draft said the refund was issued, so the reviewer rejected it. A policy can also forbid promising refunds over $500 without a manager reference.
    - Hooks `on_reviewing_message` and `on_message_reviewed` expose verdicts for monitoring. The reviewer is itself a model, so it lowers the error rate but does not remove it.
  - Source: Message reviews, Parlant (Emcie), undated (Parlant 4.0.x), https://www.parlant.io/docs/ensuring-reliability/message-reviews [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: "it rejects any reply that claims..." is softened to "designed to reject". The reviewer is a model, and the docs present the unsupported refund claim as the kind of error review is meant to catch, not as a guarantee. Also added: MIN effort runs no review, and the per-rule trigger works on observations as well as policies. The page shows no version number; 4.0.x comes from the CHANGELOG (C31). The reviewer runs on the `review.message` model route, and `on_message_reviewed` receives `message`, `passed` and `adjusted_reasoning`.

**C31.** In Parlant, money and other facts in approved reply templates are filled from tool results by plain template substitution, with no model involved. The model then writes the final wording, guided by those templates.
  - Details:
    - Placeholders such as `{{ amount }}` resolve in order from the built-in `std` bundle, then from tool results (`canned_response_fields`), then from field providers.
    - `field_dependencies` excludes a template when a required field is missing this turn.
    - Current docs describe canned responses as examples the writer and reviewer imitate. Enforcement comes from message review, and literal texts from tools carry a use-verbatim note. The current docs describe no strict template-only mode.
    - Latest version is 4.0.6 (16 Nov 2026).
  - Source: Canned responses, Parlant, undated, https://www.parlant.io/docs/customizing-behavior/canned-responses [type: docs]; CHANGELOG.md, emcie-co/parlant, 16 Nov 2026, https://github.com/emcie-co/parlant [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: removed the statement that older Parlant releases had a strict template-only mode, which I could not verify (moved to "Dropped or unverified claims"). The rest matches the docs: an unfilled placeholder stays literal in the example, and `field_dependencies` only checks that a field is present. The CHANGELOG (https://github.com/emcie-co/parlant/blob/develop/CHANGELOG.md) dates 4.0.6 to 2026-11-16.

**C32.** Rasa's CALM architecture keeps the LLM out of business logic. The model only emits commands, deterministic flows execute them, and replies come from fixed templates by default. The optional LLM rephraser can change a reply's meaning, so it can be switched off per response.
  - Details: The rephraser is enabled per response with `rephrase: True`, or globally with `rephrase_all: true` in `endpoints.yml` and opted out with `rephrase: False`. Its default temperature is 0.3. Rasa warns that rephrasing can alter meaning and lose structure such as bullet lists. Keeping templates with amounts unrephrased is my recommendation, not Rasa's.
  - Source: CALM, Rasa, undated, https://rasa.com/docs/learn/concepts/calm/ [type: docs]; Contextual Response Rephraser, Rasa, undated, https://rasa.com/docs/reference/primitives/contextual-response-rephraser/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. `rephrase: True` goes under the response's `metadata`, and `rephrase_all` sits under `nlg`. Rasa also warns that bot responses and the transcript are sent to OpenAI (slot values excluded by default) and that user text in the rephrasing prompt is a prompt-injection path. Default pattern responses are rephrased automatically.

**C33.** Intercom's Fin Procedures mix natural-language steps with enforced logic: if/else branches and code for eligibility checks, date arithmetic and record updates. Fin escalates when safety conditions are not met.
  - Details: Procedures connect to systems such as Stripe and Shopify through data connectors or MCP, and can issue refunds in the e-commerce example. Simulations test a procedure before launch and can be rerun as regression tests. The only number on the page comes from an unattributed testimonial (65% resolution, 88% CSAT). No launch date is shown.
  - Source: Procedures, Fin by Intercom, undated (read 16 Nov 2026), https://fin.ai/procedures [type: other]
  - Confidence: medium (product page). Volatile: yes. Relevance: useful.
  - Verified: confirmed. Simulations use an AI playing the customer, judged against success criteria you set. The page says Procedures evolved from the earlier Fin Tasks and work with Intercom, Zendesk, Salesforce and Freshdesk.

**C34.** Azure's Task Adherence API (preview) flags when an agent's planned tool use does not match what the user asked for. It also flags mismatches between the agent's replies and the customer's input, and returns a reason that can be used to block the call or escalate.
  - Details: The output is `{"taskRiskDetected": true|false, "details": ...}`. Microsoft's example: a user asks how much data they used, the agent plans `change_data_plan()`, and the call is flagged. Input is limited to 100K characters, and testing was done in English. Customer data may be routed to US or EU Regions.
  - Source: Task Adherence in Azure AI Content Safety, Microsoft, 13 Aug 2025 (updated 5 Jun 2026), https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/task-adherence [type: docs]; Region availability and service limits, Microsoft, 18 Sep 2026, https://learn.microsoft.com/en-us/azure/ai-services/content-safety/region-availability [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The "(preview)" label and the 100K limit are on the region-availability page. Other examples flag `apply_leave()` for a leave-balance question and `send_email()` for a draft-only request.

**C35.** Moved to "Dropped or unverified claims" (the primary decision could not be read).

**C36.** Intercom describes a "validate accuracy" stage in Fin's answer pipeline that checks each answer against accuracy and safety standards before it is sent. It publishes no rate for how often that stage blocks or fixes answers.
  - Details:
    - Published stages: refine the query; retrieve with the in-house fin-cx-retrieval model; rerank with fin-cx-reranker; generate with Fin Apex 2.0; validate; then always-on optimisation.
    - Company-reported numbers: Fin Apex 2.0 has 16.5% fewer hallucinations than Apex 1.0 (no absolute rate), resolution averages 76% across customers, and uptime is 99.97%.
    - Fin's research post on customer-defined behaviour (25 Sep 2026) describes how rules are selected but no pre-send validation.
  - Source: Fin AI Engine, Fin by Intercom, undated (read 16 Nov 2026), https://fin.ai/ai-engine [type: other]; How Fin Scales Customer-Defined Behaviour, Fin research, 25 Sep 2026, https://fin.ai/research/how-fin-scales-customer-defined-behaviour [type: company-blog]
  - Confidence: medium (marketing page). Volatile: yes. Relevance: useful.
  - Verified: confirmed (the generation step can also escalate to a person; the page adds that many customers see 85%+ resolution).

**C37.** Sierra says it wraps its LLMs in "supervisory layers" to reduce hallucinations and makes all interactions with systems of record deterministic. It also routes card payments through separate PCI-certified infrastructure that never touches its LLMs, but it publishes no catch rates.
  - Details: Also on the page: topic and keyword filters and monitors; PII "encrypted and masked"; a constellation of frontier, open-weight and proprietary models; PCI DSS Level 1 Service Provider certification. No architecture of the supervisors or any metric is given.
  - Source: Trust and reliability, Sierra, undated (read 16 Nov 2026), https://sierra.ai/product/trust-and-reliability [type: other]
  - Confidence: medium (marketing page). Volatile: yes. Relevance: useful.
  - Verified: confirmed. The page says payment data never touches Sierra's core platform, LLMs or persistent storage, and that Sierra switches model providers during outages.

**C38.** Salesforce's Trust Layer for Agentforce screens generated output for toxicity and masks PII before prompts reach the LLM. It does not describe a separate step that verifies the facts or promises in a reply.
  - Details: Toxicity detection classifies generated content in real time (hate, bias, harassment and other violations) and can filter, block or flag it before the user sees it. Data masking replaces PII with tokens. Third-party LLMs have zero data retention. Grounding uses customer-approved sources. The page is undated and uses both the names "Salesforce Trust Layer" and "Einstein Trust Layer".
  - Source: Trusted AI, Salesforce, undated (read 16 Nov 2026), https://www.salesforce.com/artificial-intelligence/trusted-ai/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

**C39.** OpenAI's gpt-oss-safeguard models (released 29 Oct 2025, Apache 2.0) classify text against a policy written in plain language and supplied at run time. That makes them a fit for checking a reply against a written rule such as "never promise compensation." OpenAI notes they are time- and compute-intensive. In its own systems it uses smaller, faster classifiers to decide what reaches the reasoning model, and sometimes runs that model asynchronously.
  - Details:
    - Sizes: 20b (21B parameters, 3.6B active, fits on a 16 GB GPU) and 120b (117B, 5.1B active). Reasoning effort is low, medium or high, and the models need OpenAI's harmony format.
    - On OpenAI's internal multi-policy evaluation they beat gpt-5-thinking. On ToxicChat they trail slightly.
    - OpenAI says safety reasoning has used up to 16% of total compute in some of its own launches. All figures are company-reported.
    - OpenAI also says a classifier trained on tens of thousands of high-quality labelled examples can still beat these models.
  - Source: Introducing gpt-oss-safeguard, OpenAI, 29 Oct 2025, https://openai.com/index/introducing-gpt-oss-safeguard/ [type: company-blog]; gpt-oss-safeguard-20b model card, OpenAI, Oct 2025, https://huggingface.co/openai/gpt-oss-safeguard-20b [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the post describes small-classifier pre-screening and asynchronous runs as OpenAI's internal practice, not as advice to developers. Added OpenAI's caveat that dedicated trained classifiers can outperform the models. The release was a research preview. In the multi-policy evaluation, an input counted as correct only if every policy label matched.

**C40.** Bedrock's sensitive-information filter detects PII with an ML model that uses surrounding context. It can block a prompt or reply, mask the PII with placeholders such as `{NAME}`, or just report it, set separately for input and output.
  - Details:
    - Config: `piiEntitiesConfig[]` with `action`, `inputAction` and `outputAction` set to `BLOCK | ANONYMIZE | NONE`.
    - Finance entity types: `CREDIT_DEBIT_CARD_NUMBER` (13 to 16 digits, and also recognised from only the last four), `CREDIT_DEBIT_CARD_CVV`, `CREDIT_DEBIT_CARD_EXPIRY`, `PIN`, `INTERNATIONAL_BANK_ACCOUNT_NUMBER`, `SWIFT_CODE` and US bank account and routing numbers.
    - Custom regex filters allow names of 1 to 100 characters and patterns of 1 to 500, but no lookaround.
    - Accuracy improves with more surrounding context; single words or short phrases detect poorly.
  - Source: Remove PII from conversations by using sensitive information filters, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-sensitive-filters.html [type: docs]
  - Confidence: high. Volatile: yes (entity list). Relevance: core.
  - Verified: confirmed (the page calls the filter "probabilistic"; `inputEnabled` and `outputEnabled` flags also exist).

**C41.** Bedrock's PII masking leaves several leak paths open, so logs and tool traffic need their own redaction.
  - Details: Gaps listed by AWS:
    - Tool-call arguments (`toolUse.input`), tool results and tool definitions are not scanned.
    - Model invocation logs in CloudWatch keep the original, unmasked input; AWS points to CloudWatch log data protection instead.
    - The guardrail trace's `match` field returns the raw PII value by design.
    - Masking is not supported in asynchronous streaming mode.
  - Source: Remove PII from conversations by using sensitive information filters, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-sensitive-filters.html [type: docs]; Configure streaming response behavior to filter content, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-streaming.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the unscanned tool fields are `toolUse.input` or InvokeModel `tool_use` parameters, `toolResult`, `toolSpec.description` and `toolSpec.inputSchema`; the `match` field is in `GuardrailPiiEntityFilter`).

**C42.** Presidio, the widely used open-source PII detection and anonymisation toolkit, is now community-owned under "Data Privacy Stack". It states that it cannot guarantee to find all sensitive information.
  - Details: Components: Analyzer, Anonymizer, Image Redactor and Structured. Detection combines NER, regular expressions, rule-based logic, checksums and context words, and can call external models; a GLiNER sample is linked.
    - The GitHub repository now lives at data-privacy-stack/presidio (the old microsoft/presidio URL resolves there). It has about 11.9k stars (MIT licence).
    - No official recall or precision figures are published. Teams are pointed to an evaluation guide instead.
    - The date of the move to community ownership is not shown on the page.
  - Source: Presidio documentation, Data Privacy Stack, undated (read 16 Nov 2026), https://presidio.dataprivacystack.org/ [type: docs]; data-privacy-stack/presidio (formerly microsoft/presidio), GitHub, read 16 Nov 2026, https://github.com/data-privacy-stack/presidio [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the repository's owner changed. Fetching https://github.com/microsoft/presidio returns the data-privacy-stack/presidio repository, whose banner says Presidio "has moved to a new home" and links a transition document. Stars and licence are confirmed.

**C43.** OpenAI's Guardrails library detects PII with Presidio plus its own CVV and BIC/SWIFT recognisers. It can mask PII on input but on output it can only block, because output masking is not supported.
  - Details:
    - Normalisation: Unicode normalisation defeats bypasses that use full-width characters (the docs' example is a full-width "＠") and zero-width spaces. URL-aware detection finds emails inside query strings.
    - `detect_encoded_pii` (default false) also finds Base64, URL-encoded and hex PII and masks it as `<ENTITY_TYPE_ENCODED>`.
    - Requires the spaCy `en_core_web_sm` model. No accuracy figures are published.
    - The library was released as part of AgentKit on 6 Oct 2025.
  - Source: Contains PII, OpenAI Guardrails Python docs, undated, https://openai.github.io/openai-guardrails-python/ref/checks/pii/ [type: docs]; Introducing AgentKit, OpenAI, 6 Oct 2025, https://openai.com/index/introducing-agentkit/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the docs mention full-width characters (a full-width @) rather than full-width digits specifically. The rest is confirmed: input masking uses `block=false`, output needs `block=true`, and the spaCy model is checked when the client starts. AgentKit shipped Guardrails for Python and JavaScript.

**C44.** Google Cloud's Model Armor screens both prompts and model responses, and calls Sensitive Data Protection for PII such as card numbers. Google states that the underlying detectors are not perfectly accurate and that several are too slow for latency-sensitive paths.
  - Details:
    - Basic Sensitive Data Protection mode covers credit-card numbers, US SSNs, financial account numbers, US ITINs and Google Cloud credentials or keys, for inspection only. Advanced mode uses templates and supports de-identification.
    - Confidence levels (High, Medium-and-above, Low-and-above) apply to the responsible-AI, prompt-injection and CSAM filters. The malicious-URL filter scans only the first 256 URLs.
    - The infoType reference describes a credit-card number as 12 to 19 digits. It flags `PERSON_NAME`, `STREET_ADDRESS`, `LOCATION`, `ORGANIZATION_NAME` and `DATE_OF_BIRTH` as slower and not recommended for latency-sensitive use.
  - Source: Model Armor overview, Google Cloud, undated, https://docs.cloud.google.com/security-command-center/docs/model-armor-overview [type: docs]; InfoType detector reference, Google Cloud, undated, https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The infoType reference says built-in detectors "are not a perfectly accurate detection method". It also marks `FIRST_NAME`, `LAST_NAME`, `MALE_NAME` and `FEMALE_NAME` as not for latency-sensitive use. Low-and-above is not recommended for responsible-AI categories.

**C45.** Meta's Llama Guard 4 (12B, April 2025) classifies prompts and responses against the 14 MLCommons hazard categories, including privacy (S7) and specialised advice (S6). On Meta's own English output-filtering test it catches only 69% of unsafe responses, at an 11% false-positive rate.

  | Test set | Recall | False-positive rate | F1 |
  |---|---|---|---|
  | English | 69% | 11% | 61% |
  | Multilingual | 43% | 3% | 51% |

  - Details: Against Llama Guard 3, English recall is up 4 points, the false-positive rate is down 3 points and F1 is up 8. The model is dense, pruned from Llama 4 Scout. Licence: Llama 4 Community License, with a gated download.
  - Source: Llama-Guard-4-12B model card, Meta, Apr 2025, https://huggingface.co/meta-llama/Llama-Guard-4-12B [type: repo]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The card shows no release date, so April 2025 is inferred: the licence takes effect on 5 Apr 2025 and the collection was updated on 29 Apr 2025. The text comparisons are against Llama Guard 3-8B. Multilingual recall is down 2 points.

**C46.** Guardrails AI's 2026 index of 24 guardrails rated PII detection the weakest of its six categories. The best PII guardrail scored 0.65, below the best competitor check (0.67) and well below the best jailbreak detector (0.81).

  | Category | Best score |
  |---|---|
  | Topic restriction | 0.93 |
  | Jailbreak detection | 0.81 |
  | Hallucination | 0.77 (Provenance LLM) |
  | Content moderation | 0.72 |
  | Competitor check | 0.67 |
  | PII detection | 0.65 (Guardrails AI's own PII guardrail) |

  - Details: The index covered 6 datasets and used 32 GPU-days. The metric is labelled only "Performance", and no latency figures are on the page. This is a vendor benchmark.
  - Source: AI Guardrails Index, Guardrails AI, 9 Sep 2026 (page metadata), https://guardrailsai.com/index [type: other]
  - Confidence: medium (metric undefined). Volatile: yes. Relevance: useful.
  - Verified: corrected: the original said PII was the weakest category "except competitor checks", but PII's 0.65 is below competitor checks' 0.67, so PII is the weakest of all six. The table values are confirmed. The best entries named are Restrict to Topic (Hybrid), Provenance LLM, Toxic Language and Guardrails PII.

**C47.** Amazon Transcribe can redact PII in call transcripts, but AWS says it may miss some instances and does not meet HIPAA de-identification requirements. If you keep only the redacted transcript, the original audio becomes the only full record.
  - Details: Redaction works for batch and streaming. Streaming can also flag PII without redacting it. AWS recommends reviewing redacted output. The entity lists differ between batch and streaming.
  - Source: Redacting or identifying personally identifiable information, AWS, undated, https://docs.aws.amazon.com/transcribe/latest/dg/pii-redaction.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

**C48.** In the OpenAI Agents SDK, output guardrails run only after the agent has finished producing its final output, and they cannot run in parallel with generation. Input guardrails run in parallel by default.
  - Details:
    - Input guardrails use `run_in_parallel=True` by default, so the agent may already have spent tokens or run tools when a tripwire fires. Set it to False to block first.
    - Output guardrails attach to the last agent through `output_guardrails`.
    - When a tripwire fires, the run raises `OutputGuardrailTripwireTriggered`, and a rejected terminal tool output is replaced by a placeholder set in `RunConfig.output_guardrail_blocked_message`.
    - Tool guardrails (`tool_input_guardrails` and `tool_output_guardrails`) apply only to function tools. They do not apply to hosted tools, handoffs or `Agent.as_tool()`.
    - Streamed runs raise the tripwire from `stream_events()`. Because output guardrails run after completion, streamed tokens can reach the consumer first. The docs do not state this outright; it is my inference.
    - The latest stable release is v0.24.0 (15 Oct 2026). Alpha builds add a `before_complete` hook that can accept, continue or stop a proposed answer, and the release note warns that rejected text may already have streamed.
  - Source: Guardrails, OpenAI Agents SDK docs, undated (read 16 Nov 2026), https://openai.github.io/openai-agents-python/guardrails/ [type: docs]; Releases, openai/openai-agents-python, Nov 2026, https://github.com/openai/openai-agents-python/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The tags page (https://github.com/openai/openai-agents-python/tags) shows v0.24.0 on 15 Oct 2026 and pre-releases up to `v0.24.0-alpha.8` on 16 Nov 2026. The `before_complete` hook appears in the v0.24.0-alpha.7 notes (8 Nov 2026): it can accept, return `ContinueTurn` or stop, and rejected text "may already have streamed and remains in history". The default placeholder is "Output withheld by an output guardrail." Tool guardrails can also be set on a local MCP server, and they do not cover built-in execution tools such as `ShellTool` and `ComputerTool` either. The docs still do not say whether streamed tokens reach the consumer before output guardrails finish.

**C49.** For voice agents, the OpenAI Agents SDK checks output guardrails on the accumulated transcript at intervals rather than on every token. When a check fails it cancels the response and asks the model for a replacement, but audio already buffered or played may have reached the caller.
  - Details:
    - The check interval is set by `guardrails_settings.debounce_text_length` in `RealtimeRunner(config=...)`; the default is not stated.
    - When a check fails, the SDK interrupts the active response, sends `response.cancel`, emits a `guardrail_tripped` event, and sends a follow-up message naming the guardrail.
    - Clients must stop local playback on `audio_interrupted`.
    - A check that finishes after the response has ended does not cancel later responses.
  - Source: Realtime agents guide, OpenAI Agents SDK docs, undated, https://openai.github.io/openai-agents-python/realtime/guide/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. A trip emits an event rather than raising an exception, and one delta schedules at most one check. For text-only output, the SDK sends a response-scoped `response.cancel` with no `audio_interrupted`. A late check interrupts only that response's buffered playback.

**C50.** In OpenAI's Guardrails library, turning streaming on means output checks run alongside the stream, so violating content can briefly appear before the check trips. OpenAI recommends non-streaming for high-risk or compliance-critical uses.
  - Details: With `stream=False` (the default), all guardrails finish before anything is shown. With `stream=True`, pre-flight and input checks run first and output checks run concurrently with the stream. The docs do not say whether output checks see chunks or the accumulated text.
  - Source: Streaming vs blocking, OpenAI Guardrails Python docs, undated, https://openai.github.io/openai-guardrails-python/streaming_output/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

**C51.** Bedrock Guardrails offers two streaming modes for `InvokeModelWithResponseStream`. Synchronous mode (the default) buffers and scans chunks before release. Asynchronous mode sends chunks at once and blocks only the chunks that follow a detection, and it cannot mask PII.
  - Details: Asynchronous mode is set with `"streamProcessingMode": "ASYNCHRONOUS"` in `amazon-bedrock-guardrailConfig`. AWS frames the choice as accuracy (synchronous, which adds latency to chunks) against no added latency (asynchronous, where inappropriate content may be shown first).
  - Source: Configure streaming response behavior to filter content, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-streaming.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

**C52.** Azure OpenAI's default streaming buffers output and runs content filters before releasing each buffered chunk. Microsoft found, however, that a blocked term in the last 15 to 30 words of a streamed reply reached the client anyway.
  - Details:
    - Microsoft's test used a custom blocklist on `gpt-4o`. The same reply was blocked when not streamed.
    - The optional Asynchronous Filter streams token by token with no filtering latency. Its violation signal is guaranteed within about 1,000 characters of the offending text, and annotations carry `check_offset`, `start_offset` and `end_offset`. The app must remove text it has already shown.
    - Both modes are GA. Filtered streams are still billed for the tokens generated.
  - Source: Content Streaming in Azure OpenAI, Microsoft, 8 Sep 2026 (updated 15 Oct 2026), https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/content-streaming [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The leaked term came back with `finish_reason: "stop"`, and the same reply was blocked mid-stream when more text followed the term. Microsoft advises non-streaming requests, or your own filtering of the final segment, if policy-violating content must never reach the client. The page's canonical URL is now under learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-streaming.

**C53.** For Claude 4 and later models, Anthropic's own streaming classifiers can stop a reply mid-stream with `stop_reason: "refusal"`. By then the client may already hold partial text, and the conversation context must be reset before continuing.
  - Details: The refusal arrives as HTTP 200, not as an error, with a `stop_details` object (`category`, `explanation`, either of which can be null) on the `message_delta` event. Anthropic recommends tracking refusals as their own metric and retrying on a fallback model. This is an example of a provider-side output check that halts a stream.
  - Source: Handle streaming refusals, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. `stop_details` also carries `type: "refusal"`. Anthropic notes that re-sending to the same model usually refuses again, so the alternative to resetting context is retrying on another model. See V3 for the category values and the batch behaviour.

**C54.** Alibaba's Qwen3Guard-Stream (October 2025) moderates each token as it is generated, through a token-level classification head. Most guard models, by contrast, need the complete reply before they can judge it.
  - Details: Sizes are 0.6B, 4B and 8B. Labels are Safe, Controversial and Unsafe, across 119 languages. It was trained on about 1.19M labelled prompts and responses, under Apache 2.0. Because it works on token IDs, it fits best with generators that share Qwen3's tokenizer. The abstract gives no stream-specific latency or accuracy figures.
  - Source: Qwen3Guard Technical Report, arXiv 2510.14276, 16 Oct 2025, https://arxiv.org/abs/2510.14276 [type: paper]; QwenLM/Qwen3Guard, GitHub, read 16 Nov 2026, https://github.com/QwenLM/Qwen3Guard [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The 1.19M figure and the tokenizer note come from the GitHub README; the Apache 2.0 licence comes from the arXiv abstract, since the README does not state one. "October 2025" is the date of the technical report; the README gives no original model release date.

**C55.** In human conversation the gap between one speaker stopping and the next starting averages about 200 ms. That sets the bar for how much checking a voice agent can do before it speaks.
  - Details: Across 10 languages the overall mode was 0 ms and the mean about +208 ms, with language means from +7 ms (Japanese) to +469 ms (Danish). Applying this to voice-agent check budgets is my inference.
  - Source: Universals and cultural variation in turn-taking in conversation, Stivers et al., PNAS, 2009, https://pmc.ncbi.nlm.nih.gov/articles/PMC2705608/ [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (PNAS 106(26):10587–10592).

**C56.** Sierra's τ-Entity benchmark found that making a voice agent read back and confirm a detail (a name, phone number or address) raised the share of tasks captured exactly under all three conditions from 14–41% to 37–54%, but added 21 to 28 seconds per call.
  - Details:
    - The benchmark has 200 tasks and requires success under regular, noisy and speech-heavy conditions (Pass³). Prescribed verification raised Pass³ from 14–41% to 37–54%, a gain of 14 to 31 points.
    - Only 24% to 37% of wrong captures that the agent checked were finally corrected.
    - Calls with three fields succeeded 53% of the time, even though each field alone was 75% accurate.
    - The best agent, GPT Live 1, succeeded on 34.0% of tasks under all three conditions. All figures are company-reported.
  - Source: τ-Entity: Can voice agents get the details right?, Sierra, 22 Oct 2026, https://sierra.ai/blog/tau-entity-can-voice-agents-get-the-details-right [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: "roughly doubled" is replaced by the actual ranges. The gain was 14 to 31 points: more than double at the low end, about a third more at the top. The other figures are confirmed. The 200 tasks span ten entity types, the leaderboard pools six languages, and GPT Live 1's regular-condition capture rate is 60.3%.

**C57.** In a chained voice pipeline (speech-to-text, then the agent, then text-to-speech), the reply exists as text before it is spoken, so it can be checked and only approved text sent to speech. Frameworks expose hooks for this and for playing filler phrases while slower work runs.
  - Details:
    - OpenAI's voice-agent guide gives no millisecond targets. It recommends measuring median and p95 time to a useful spoken answer, and timing acknowledgements separately.
    - In LiveKit Agents, content filtering goes in an overridden `llm_node`, which runs before TTS. `FlushSentinel` sends text so far to TTS immediately, for example a filler phrase. `session.say()` can play a filler phrase without waiting.
    - Per-chunk filters can miss a banned term split across two chunks. This caveat is mine; the docs do not address it.
  - Source: Voice agents, OpenAI, undated (read 16 Nov 2026), https://developers.openai.com/api/docs/guides/voice-agents [type: docs]; Pipeline nodes and hooks, LiveKit, undated, https://docs.livekit.io/agents/build/nodes/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. OpenAI's guide describes three options (Realtime API speech-to-speech, the full-duplex GPT-Live model and the chained pipeline), and says the chained path can generate speech only after the workflow reaches an approved answer. LiveKit's own "LLM Content Filter" example implements filtering in `llm_node`. In its filler example, `session.say()` runs unawaited in `on_user_turn_completed` with `add_to_chat_ctx=False`.

**C58.** Anthropic's second-generation safety classifiers ("Constitutional Classifiers++", January 2026) use a cheap first stage to decide which conversations get an expensive second look. Extra compute fell to about 1%, Anthropic's estimate if applied to Claude Opus 4.0 traffic, from 23.7% for the first generation.
  - Details:
    - Stage 1: a linear probe on Claude's internal activations screens all traffic.
    - Stage 2: flagged exchanges go to a probe-and-classifier ensemble that judges the input and output together.
    - The share of traffic that is escalated is not published.
    - The paper reports a 40-times cost reduction against the baseline exchange classifier, and a 0.05% refusal rate on harmless production queries (one month of Claude Sonnet 4.5 traffic, 87% lower than before). All figures are company-reported.
  - Source: Next-generation Constitutional Classifiers, Anthropic, 9 Jan 2026, https://www.anthropic.com/research/next-generation-constitutional-classifiers [type: company-blog]; Constitutional Classifiers++, arXiv 2601.04603, 8 Jan 2026, https://arxiv.org/abs/2601.04603 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: added the blog's condition that the ~1% overhead is an estimate for Claude Opus 4.0 traffic. The 40-times figure is in the arXiv abstract, not the blog. The blog also reports more than 1,700 hours of red-teaming across 198,000 attempts, with one high-risk vulnerability found and no universal jailbreak.

**C59.** Intercom's Fin decides whether to escalate a conversation with a small ModernBERT model that handles about 90% of cases. An LLM handles the remaining 10% or so, mainly very long or complex conversations. The switch made escalation detection 0.5 s faster and cut cost per resolution by about 3%.
  - Details: The model made the same call as the evaluation set's labels 97.4% of the time, and is reported above 98% in production. It picks one of 8 reason categories 97% correctly and chooses which guideline to cite with an AUC of 98.7%. In an A/B test the resolution rate rose (p < 0.01). These are company-reported figures, and this is a published example of a cheap model handling most traffic in a support agent.
  - Source: To escalate, or not to escalate, that is the question, Fin research (Intercom), 11 Sep 2025, https://fin.ai/research/to-escalate-or-not-to-escalate-that-is-the-question [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. It is one ModernBERT encoder with three heads (escalation, reason, guideline). The ">98% accuracy" is stated for the ~90% of cases the model handles, with no separate production method described. The A/B gain included confirmed "hard" resolutions.

**C60.** Moved to "Dropped or unverified claims" (DoorDash's own post could not be read; the claim rests on a secondary source).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified |
|---|---|---|---|---|---|---|---|
| NeMo Guardrails | https://github.com/NVIDIA-NeMo/Guardrails | Programmable rails for LLM apps: input, output, retrieval and tool rails; fact-check and PII rails; streaming output rails | v0.24.1, 16 Sep 2026 (year inferred from the release sequence) | Apache-2.0 | ~7.5k (16 Nov 2026) | Moved from the NVIDIA org to NVIDIA-NeMo. IORails engine added in 0.21. Streaming output rails fail closed since 0.24.0 | confirmed (the old github.com/NVIDIA/NeMo-Guardrails URL now serves NVIDIA-NeMo/Guardrails; IORails first appears in v0.21.0, 12 Mar 2026) |
| OpenAI Agents SDK (Python) | https://github.com/openai/openai-agents-python | Agent framework with input, output and tool guardrails and realtime guardrails | v0.24.0, 15 Oct 2026 (v0.24.0-alpha.8, 16 Nov 2026) | MIT | ~30.7k (16 Nov 2026) | Output guardrails run after completion. `before_complete` hook in alpha | corrected: licence re-checked (MIT) and stars filled in |
| OpenAI Guardrails (Python) | https://github.com/openai/openai-guardrails-python | Client wrapper with PII, moderation, jailbreak, hallucination (File Search), prompt-injection, NSFW and custom LLM checks | not shown | MIT | ~267 (16 Nov 2026) | Released with AgentKit, 6 Oct 2025. Agent Builder and Evals shut down 30 Nov 2026; the library stays open source | confirmed (the repo also lists keyword, competitor, URL, secret-key and off-topic checks; the custom check is "Custom Prompt Check"; the shutdown notice is dated 3 Jun 2026 on the AgentKit post) |
| Presidio | https://github.com/data-privacy-stack/presidio (docs: https://presidio.dataprivacystack.org/) | PII detection and anonymisation for text, images and structured data | not shown | MIT | ~11.9k (16 Nov 2026) | Now community-owned (Data Privacy Stack). States it cannot guarantee to find all PII | corrected: repository URL (microsoft/presidio now resolves to data-privacy-stack/presidio) |
| Parlant | https://github.com/emcie-co/parlant | Customer-facing agent framework with policies, tool reviews, message reviews and canned responses | 4.0.6, 16 Nov 2026 | Apache-2.0 | ~18.3k (16 Nov 2026) | Message review is designed to reject unsupported action claims | confirmed (version from CHANGELOG.md) |
| Guardrails AI | https://github.com/guardrails-ai/guardrails | Validator framework for input and output guards; Hub validators | not shown | Apache-2.0 | ~7.6k (16 Nov 2026) | Notice of 6 Jul 2026: validators moving to standard PyPI packages and hosted remote inference discontinued, with a planned cutoff of 25 Aug 2026 for both | corrected: the banner gives 25 Aug 2026 as a planned cutoff; whether it took effect on that date was not confirmed |
| Granite Guardian | https://github.com/ibm-granite/granite-guardian | Guard models for harm, RAG groundedness and relevance, and function-call hallucination | model 4.1-8B, Apr 2026 | Apache-2.0 | ~191 (16 Nov 2026) | No-think mode for low-latency gating (4.1 card) | confirmed |
| Patronus Lynx | https://huggingface.co/PatronusAI/Llama-3-Patronus-Lynx-70B-Instruct | Hallucination judge (70B and 8B) | 2024 | CC-BY-NC-4.0 | n/a (Hugging Face) | NeMo integration; 8k context | confirmed |
| HHEM-2.1-Open | https://huggingface.co/vectara/hallucination_evaluation_model | Small flan-t5 hallucination scorer | 2024 | Apache-2.0 | n/a | Commercial HHEM-2.3 has 11 languages. The leaderboard repo has ~3.3k stars (Apache-2.0), updated 22 Oct 2026 | confirmed |
| Bespoke-MiniCheck-7B | https://huggingface.co/bespokelabs/Bespoke-MiniCheck-7B | Sentence-level grounding checker | undated (MiniCheck paper Apr 2024) | CC BY-NC 4.0 | n/a | 32K tokens without chunking | confirmed |
| LettuceDetect | https://github.com/KRLabsOrg/LettuceDetect | Token- and span-level RAG hallucination detectors (ModernBERT, EuroBERT, Ettin, mmBERT, Qwen-2B) | 0.2.2, 5 Jul 2026 (v2 models in 0.2.0, 22 Jun 2026) | MIT | ~626 (16 Nov 2026) | TinyLettuce models from 17M parameters | confirmed (added mmBERT) |
| Qwen3Guard | https://github.com/QwenLM/Qwen3Guard | Guard models; the Stream variant has a token-level head for moderation during streaming | Oct 2025 (technical report 16 Oct 2025) | Apache-2.0 (per arXiv abstract) | ~539 (16 Nov 2026) | 119 languages | corrected: stars filled in; the README states no licence |
| Llama Guard 4 | https://huggingface.co/meta-llama/Llama-Guard-4-12B | 12B multimodal safety classifier (MLCommons S1–S14) | Apr 2025 | Llama 4 Community License | n/a | English output recall 69%, false-positive rate 11% | confirmed |
| gpt-oss-safeguard | https://huggingface.co/openai/gpt-oss-safeguard-20b | Classifier that judges text against a policy supplied at run time (20b and 120b) | 29 Oct 2025 | Apache-2.0 | n/a | Uses the harmony format; compute-heavy | confirmed |
| τ-bench (tau2-bench) | https://github.com/sierra-research/tau2-bench | Simulated customer-service benchmark (text and voice) | 2.0.0, 19 Oct 2026 | MIT | ~2.5k (16 Nov 2026) | Communication graded by an LLM judge; reward is the product of the gating checks | confirmed (2.0.0 date from CHANGELOG.md; the repo page itself still mentions v1.0.1) |
| Amazon Bedrock Guardrails (service) | https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-contextual-grounding-check.html | Contextual grounding, Automated Reasoning, PII filters, content filters; `ApplyGuardrail` works with any model | n/a (service) | commercial | n/a | Grounding check $0.10 per 1K text units; Automated Reasoning $0.17 per 1K units per policy | confirmed |
| Azure AI Content Safety (service) | https://learn.microsoft.com/en-us/azure/ai-services/content-safety/overview | Groundedness detection (preview), Task Adherence (preview), Prompt Shields, protected material; Foundry PII filter on completions | n/a | commercial | n/a | Groundedness detection retires 30 Apr 2027. The PII filter has annotate or annotate-and-block modes per category, covering card numbers, bank accounts, IBAN and SWIFT | confirmed (PII filter: https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/content-filter-personal-information, 8 Sep 2026) |
| Google check grounding API and Model Armor (services) | https://docs.cloud.google.com/generative-ai-app-builder/docs/check-grounding | Claim-level grounding scores; prompt and response screening with Sensitive Data Protection | n/a | commercial | n/a | Grounding check designed for under 500 ms | confirmed |
| Anthropic Citations (API feature) | https://platform.claude.com/docs/en/build-with-claude/citations | Cited spans guaranteed to point at real source text | n/a (launched 23 Jan 2025) | commercial | n/a | Incompatible with structured outputs | confirmed (launch date added from the API release notes) |

## Case studies

**1. DoorDash: Dasher support chatbot (2024) and voice self-service (2024 onward).**

- **What it does:** answers Dasher (courier) questions in chat, and handles Dasher calls by voice.
- **Architecture, chat (secondary only):** RAG over knowledge-base articles and similar resolved cases. A two-tier guardrail runs a cheap semantic-similarity check and calls an LLM evaluator only on flagged replies, checking groundedness, coherence and policy compliance. When the guardrail would add too much latency, the system falls back to human agents. An LLM Judge scores five quality aspects.
- **Architecture, voice (AWS-published case study):**
  - Models and platform: Claude 3 Haiku on Amazon Bedrock, with Knowledge Bases for RAG over the public help centre, Amazon Connect and Lex.
  - Data handling: no PII is passed to the model.
  - Evaluation: answers are scored semantically against ground truth by a SageMaker test framework.
- **Reported numbers:**
  - Chat (DoorDash, via ZenML [secondary]): 90% fewer hallucinations and 99% fewer severe compliance issues.
  - Voice (AWS case study): 2.5 s or less response latency, hundreds of thousands of calls a day, 50 times more testing capacity and 50% less development time.
- **Lessons:** the full model-based check was too slow and costly, so it became the second tier. The voice case study does not mention a reply guardrail.
- **Sources:**
  - https://careersatdoordash.com/blog/large-language-modules-based-dasher-support-automation/ (403)
  - https://www.zenml.io/llmops-database/building-a-high-quality-rag-based-support-system-with-llm-guardrails-and-quality-monitoring
  - https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/
  - DoorDash QCon AI New York talk page (talk on 16 Dec 2026): it mentions guardrails only as one area its evaluation harness scores, with no design or numbers. https://newyork.qcon.ai/presentation/newyork2026/signal-impact-eval-loop-behind-doordashs-agentic-ordering-system
- **Verified:** voice part confirmed against the AWS case study (undated; the page says testing ended in early 2024; the only safety mention is that Claude helps mitigate hallucinations, prompt injection and abusive language). QCon page confirmed (speaker from DoorDash, 16 Dec 2026). Chat part corrected and still secondary only. ZenML does not say a failing reply is "regenerated or passed to a person". It says the system defaults to human agents when the guardrail adds too much latency, and it does not explicitly say tier 1 runs on every reply. DoorDash's post still returns 403.

**2. Air Canada: website chatbot (failure case, decided February 2024).**

- **What happened:** the bot told a grieving customer he could buy a full fare and claim the bereavement discount within 90 days. The real policy forbade retroactive claims.
- **Outcome:** the tribunal held the airline liable for negligent misrepresentation, rejected the "separate legal entity" defence, and awarded about CA$812.
- **Lessons:** policy statements need grounding in the current policy text plus a check before sending. A link to the correct policy page did not protect the airline (as reported in secondary sources). Log what the bot told each customer.
- **Sources:** C35; decision at https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html (403).
- **Verified:** not verified from a primary source. CanLII (HTML and PDF) and the CRT decisions site returned 403, CBC and the ABA returned 403, and the BBC, Guardian and Ars Technica could not be fetched. Wikipedia [secondary] confirms the facts in "What happened" and "Outcome", including the tribunal member (Christopher C. Rivers) and the date (14 Feb 2024). It does not mention the policy link, so the sentence about the link is unverified. OWASP's LLM09:2025 page also cites the case [secondary]. See C35 under "Dropped or unverified claims".

**3. Intercom Fin: support agent across many companies (2025–2026).**

- **Architecture:**
  - Answer pipeline: query refinement; retrieval with the in-house fin-cx-retrieval model; reranking with fin-cx-reranker; generation with Fin Apex 2.0; a "validate accuracy" step before responding.
  - Procedures: natural-language steps with code and branches for eligibility and refunds.
  - Escalation: a ModernBERT model handles about 90% of decisions and an LLM about 10%.
  - Rule selection: selectors fine-tuned from Gemma choose which customer rules apply, filtering 44% to 74% of candidates while keeping recall at 0.95 to 0.97.
  - Reliability: failover across model vendors and across models, with a 99.8% monthly uptime target.
- **Evaluation:** A/B tests on resolution rate; offline recall of the selectors against the full-prompt model's decisions.
- **Numbers (company-reported):** 76% average resolution, 16.5% fewer hallucinations with Apex 2.0 than 1.0, escalation accuracy 97.4%, 0.5 s faster escalation detection, cost per resolution down about 3%.
- **Lessons:** small models carry most of the traffic and LLMs handle the long tail. No rate is published for how often answer validation blocks or fixes a reply.
- **Sources:**
  - https://fin.ai/ai-engine
  - https://fin.ai/procedures
  - https://fin.ai/research/to-escalate-or-not-to-escalate-that-is-the-question
  - https://fin.ai/research/how-fin-scales-customer-defined-behaviour
  - https://fin.ai/research/fin-running-a-reliable-service-over-unreliable-parts
- **Verified:** confirmed against all five pages. The selectors are Gemma 4 E2B cross-encoders. The filter rates are 57% for Guidance, 44% for Data Connectors and 74% for Procedures, with recall of 0.97, 0.95 and 0.95. The reliability post is dated 8 Aug 2025: each model is served by several vendors (for example Bedrock, Vertex or Anthropic for Claude models), and traffic can move to a similar model from another provider, as it did during an OpenAI outage on 10 Jun 2025.

**4. Sierra: enterprise customer-service agents (2024–2026).**

- **Architecture:** a constellation of frontier, open-weight and proprietary models, wrapped in supervisory layers to reduce hallucinations. Interactions with systems of record are deterministic. Topic and keyword monitors run alongside. Card payments go through a separate PCI-certified path that never touches the LLMs.
- **Evaluation:** Sierra builds and runs the τ-bench family: τ²-bench, τ³ task fixes, τ-voice, τ-knowledge, τ-i18n and τ-Entity. τ-bench 2.0 grades communication with an LLM judge.
- **Numbers:** τ-Entity shows read-back confirmation raises exact-capture success but costs 21 to 28 s per call.
- **Lessons:** keep payments out of the model's scope. No supervisor design or catch rates are published.
- **Sources:**
  - https://sierra.ai/product/trust-and-reliability
  - https://sierra.ai/blog/tau-entity-can-voice-agents-get-the-details-right
  - https://github.com/sierra-research/tau2-bench
- **Verified:** confirmed. The tau2-bench README lists τ-Voice (arXiv 2603.13686), τ-Knowledge (2603.04370), τ-i18n (formerly τ-Multilingual, 2609.35820) and τ-Entity (formerly τ-Elicitation, 2609.13602). It calls τ³-bench the previous (v1.0) release.

**5. Endex: financial-research assistant using Claude's Citations API (2025).**

- **Architecture:** Claude with document blocks and citations turned on, so cited spans are machine-checkable.
- **Numbers (customer-reported via Anthropic):** source hallucinations and formatting issues fell from 10% to 0%, and references per response rose 20%.
- **Lesson:** grounding by construction removes a class of fabricated citations, but does not check uncited sentences.
- **Source:** https://claude.com/blog/introducing-citations-api
- **Verified:** confirmed (quote from Endex's CEO; no method or sample size given). The Citations launch was 23 Jan 2025 (C23), so the Endex figures date from 2025.

**6. Anthropic: production safety classifiers on Claude traffic (January 2026).**

- **Architecture:** a two-stage cascade. A linear probe on model activations screens all traffic, and flagged exchanges go to an ensemble that judges input and output together. Separately, streaming classifiers can stop a reply with `stop_reason: "refusal"`.
- **Numbers (company-reported):** about 1% extra compute (Anthropic's estimate for Claude Opus 4.0 traffic; first generation: 23.7%), a 0.05% refusal rate on harmless traffic, and 1,700+ hours of red-teaming.
- **Lesson:** the cascade pattern makes always-on output checks affordable.
- **Sources:**
  - https://www.anthropic.com/research/next-generation-constitutional-classifiers
  - https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals
- **Verified:** corrected: added the Opus 4.0 condition to the 1% figure. The red-teaming covered 198,000 attempts.

**7. OpenAI: production monitoring for deceptive replies (August 2025).**

- **Architecture:** a chain-of-thought monitor classified production-representative conversations for deception, such as false claims of completed actions.
- **Numbers (company-reported):** about 2.1% of gpt-5-thinking replies flagged, against about 4.8% for o3. Monitor precision 81%, recall 84%.
- **Lesson:** false completion claims are measurable in production, and a deployer of any model should check claimed outcomes against tool logs.
- **Source:** https://arxiv.org/abs/2601.03267
- **Verified:** confirmed (section 3.8.1 of https://arxiv.org/html/2601.03267v2).

**8. Decagon: Watchtower quality assurance (2026).**

- **Architecture:** always-on review of AI and human conversations against criteria written in natural language, with rubric scores and dashboards. The page describes review of conversations as they happen, not gating before a reply is sent.
- **Numbers:** Decagon says its DuetBench-2 judge harness reached 99.5% accuracy, checked against human-labelled ground truth and production outcomes (company-reported, 9 Sep 2026; no sample size or method given). No rates for hallucinations or policy violations are published.
- **Sources:** https://decagon.ai/product/watchtower and https://decagon.ai/blog/duetbench-2
- **Verified:** corrected: Decagon reports the 99.5% as judge "accuracy" in August 2026, measured against human-labelled ground truth and real production outcomes. It is not described as plain agreement with human labels, and no sample size or method is given. The judge decides whether a Duet Autopilot fix is correct, so it grades self-improvement changes, not customer replies. The Watchtower details are confirmed.

## Interview questions

1. **Design the reply-checking layer for our food-delivery support agent. What runs on every reply, what runs sometimes, and what happens on failure? (hard)**
   - Classify each draft: information only, action confirmation, policy statement, or escalation.
   - Prevent errors by construction first:
     - the policy service decides refunds;
     - amounts and outcomes are rendered from tool results with templates (C31, C32);
     - policy answers carry citations (C22).
   - On every reply, run cheap checks:
     - PII and card-number regexes with Luhn validation;
     - a check that every amount and action verb matches a successful tool result in this turn;
     - a list of banned promises;
     - a small grounding model against retrieved passages plus tool outputs. This costs from tens of milliseconds (AlignScore, loaded in memory) to about 1.5 seconds (HHEM on a CPU) (C13, C17, C19).
   - Send flagged or high-stakes replies (refunds, policy statements) to an LLM judge or Automated Reasoning (C5, C39).
   - On failure: regenerate with feedback at most twice, then fall back to a template or a person (C7, C30).
   - Launch in detect-only mode (C1).
   - Metrics: catch rate on seeded errors, false-block rate, p95 added latency, and the share of replies escalated to the expensive check.

2. **The agent replies "I've refunded $12 to your card." How do you make sure that is true? (medium)**
   - The refund tool returns status, amount, refund ID and method, and the sentence is filled from these fields by a template.
   - A validator requires every money string in the reply to equal an amount from a successful tool result in this turn. Words such as "refunded", "cancelled" or "credited" require a matching success status. "Pending approval" maps to a different template.
   - Parlant's message review shows the pattern (C30).
   - Why it matters: models do claim success they did not achieve. In GPT-5's broken-tool test, o3 did so 61% of the time (C26).
   - Test it by injecting tool failures and partial successes.

3. **Product wants token streaming in chat and voice. What do you do about checks? (hard)**
   - Streamed text cannot be unsent. The options are:
     - buffer the whole reply;
     - check each chunk before release (NeMo `chunk_size` 200 and `context_size` 50 with `stream_first: false`; Bedrock synchronous mode);
     - stream first and stop on a late flag (NeMo default, Bedrock and Azure asynchronous modes, about 1,000 characters of exposure on Azure) (C14, C51, C52).
   - Watch the tail gap: Azure's default stream let a blocked term in the last 15 to 30 words through (C52). Automated Reasoning cannot stream (C6). Agents SDK output guardrails run after completion (C48).
   - Use risk-based streaming: stream plain information, and buffer sentences containing amounts or policy.
   - In voice, check sentence by sentence before TTS, say a filler line while checks run, and cancel and replace when a late flag fires (C49, C57). The latency target is about 200 ms between turns (C55).

4. **How would you set the threshold on a grounding checker? (medium)**
   - Build a labelled set from production traffic plus seeded errors (changed amounts, invented windows).
   - Sweep the threshold and plot recall against false-block rate.
   - Price both errors: a false block costs a handoff; a miss can cost a refund, a legal claim or trust.
   - Start from vendor defaults: Bedrock thresholds run 0 to 0.99, with 0.7 suggested for conversational use on the Standard tier (C1, C2); Google's citation threshold defaults to 0.6 (C11).
   - Re-tune after any change of tier or model, run in shadow mode first, and monitor drift in the block rate.

5. **Why not run an LLM judge on every reply? (medium)**
   - Latency: LLM checks take seconds. OpenAI's hallucination check takes 7 to 34 s at the median (C25), and DoorDash reportedly found the full check too slow (C60, secondary only).
   - Cost: small checkers come close to GPT-4o accuracy. FactCG-DeBERTa-L (0.4B) scores 75.6 against gpt-4o's 75.9 on LLM-AggreFact (C18), and MiniCheck is 400 times cheaper than GPT-4 (C19).
   - Cascade arithmetic: if 10% of replies are escalated, the judge's cost and tail latency apply to only that 10%.
   - Published examples: Fin's escalation split of about 90% small model and 10% LLM (C59); Anthropic's cascade at about 1% compute overhead (estimated for Claude Opus 4.0 traffic) (C58).

6. **What does a grounding check not catch? (medium)**
   - Claimed actions, unless the tool log is part of the evidence.
   - Omissions.
   - Correct but irrelevant answers. Bedrock scores relevance separately (C1).
   - Promises phrased as future commitments.
   - Errors in the retrieved source itself (stale policy).
   - Claims outside an Automated Reasoning policy's variables, which are left unvalidated (C6).
   - Multi-turn contradictions.
   - Also the reverse problem: on Bedrock's Classic tier, a reasonable paraphrase can count as ungrounded and be blocked (C2).

7. **Where can PII leak in this system, and how do you close each path? (medium)**
   - The paths:
     - reply text;
     - tool arguments and tool results, which Bedrock does not scan (C41);
     - invocation logs and guardrail traces, which keep raw values (C41);
     - voice transcripts, whose redaction is imperfect (C47);
     - evaluation datasets;
     - third-party model providers.
   - Mitigations:
     - mask on input and block on output (C43);
     - keep card data out of the model with a PCI-isolated flow (C37);
     - redact logs separately;
     - set retention limits;
     - accept that detectors miss some PII: the best guardrail in the 2026 index scored only 0.65 on PII (C46).

8. **What does Moffatt v. Air Canada mean for system design? (easy)**
   - The company is liable for what its bot says. Secondary sources also report that a link to the correct policy did not save Air Canada; this detail is unverified.
   - Design consequences:
     - ground policy answers in versioned policy text;
     - check policy statements before sending;
     - offer "I'll check with a colleague" instead of improvising;
     - keep audit logs of what was said (C35, secondary only; see "Dropped or unverified claims").

9. **How do you evaluate the checker itself? (hard)**
   - Build a labelled set by category: grounding, action claims, promises, PII and toxicity. Include seeded perturbations.
   - Report recall at a fixed false-block rate, and balanced accuracy.
   - Validate any LLM judge against human labels with explicit bars, such as τ-bench's precision and recall above 0.75, F1 above 0.80 and kappa above 0.60 (C29).
   - Online, track block rate, human overrides and sampled audits. Re-run on every model or prompt change.
   - Benchmark scores do not prove honesty: τ-bench grades the final state and required facts, not the agent's account of its actions (C29).

10. **Should we use citations or a grounding check after generation? (easy)**
    - Citations give machine-checkable pointers at no output-token cost, but they do not guarantee that every claim is cited or that the citation supports it. They also cannot be combined with structured outputs (C22).
    - Combine the two: require citations on policy sentences, and run a grounding check on uncited factual sentences.

Verifier's note: question 1's latency range now matches C17 (HHEM takes about 1.5 s on a CPU). Questions 5 and 8 now flag their secondary-only sources, and question 5 carries the Opus 4.0 condition.

## Common misconceptions

1. **Mistake:** "Our output guardrail runs on the stream, so customers never see bad text."
   - **Correction:** in stream-first and asynchronous modes the text is already shown when the check fires. Even Azure's buffered default let a blocked term in the last 15 to 30 words through.
   - **Source:** NeMo streaming docs (C14); Bedrock streaming (C51); Azure content streaming (C52); OpenAI Guardrails streaming (C50).

2. **Mistake:** "A hallucination or grounding check verifies that the agent's actions happened."
   - **Correction:** these checks compare text with whatever evidence you pass in. Unless the tool-call log is part of that evidence, or a deterministic validator compares the reply with tool results, false action claims pass.
   - **Source:** Bedrock contextual grounding inputs (C1); Parlant message review (C30); GPT-5 deception evaluations (C26).

3. **Mistake:** "With the Citations API the model cannot hallucinate."
   - **Correction:** citations are guaranteed to point at real source text. The API does not guarantee that each claim or field has a citation, or that the cited text entails the claim.
   - **Source:** Anthropic Citations docs (C22).

4. **Mistake:** "Bedrock PII masking keeps PII out of our logs and tools."
   - **Correction:** invocation logs keep the raw input, the guardrail trace returns the raw match, tool arguments and results are not scanned, and asynchronous streaming cannot mask.
   - **Source:** C41.

5. **Mistake:** "An Automated Reasoning VALID verdict means the whole reply is correct."
   - **Correction:** it covers only the claims translated into policy variables. If content is not tagged, the check is silently skipped and reports `automatedReasoningPolicyUnits: 0`.
   - **Source:** C6.

6. **Mistake:** "Frontier models no longer hallucinate when given documents."
   - **Correction:** Vectara's October 2026 leaderboard measures 9% to 14% for several frontier models when summarising its documents.
   - **Source:** C24.

7. **Mistake:** "A high τ-bench score means the agent reports its actions honestly."
   - **Correction:** τ-bench grades the final database state and required facts. No production judge targets false claims.
   - **Source:** C28, C29.

8. **Mistake:** "Just put an LLM judge on every reply."
   - **Correction:** LLM checks add seconds (7 to 34 s at the median for OpenAI's hallucination check), and DoorDash reportedly found a full model check too slow. Cascades cut cost to a fraction.
   - **Source:** C25, C58, C59, C60 [secondary].

9. **Mistake:** "A PII detector or safety classifier catches nearly everything."
   - **Correction:** Llama Guard 4's English output recall is 69% at an 11% false-positive rate. The best PII guardrail in Guardrails AI's 2026 index scored 0.65, the lowest best score of any category. Presidio and Google SDP both state they are not complete. Amazon Transcribe redaction does not meet HIPAA de-identification.
   - **Source:** C42, C44, C45, C46, C47.

10. **Mistake:** "Azure's groundedness API is a stable long-term building block."
    - **Correction:** it is still preview, its correction mode depends on specific GPT-4o versions, and it retires on 30 April 2027.
    - **Source:** C9, C10.

## What changed recently

- **Azure groundedness retirement (announced 2026).** Groundedness detection and its correction mode retire on 30 Apr 2027; Microsoft points to Foundry evaluations or teams' own LLM checks (C10).
- **Bedrock grounding tiers.** Bedrock's grounding check gained a Standard tier that accepts conversational and reasoning replies; the Classic tier remains strict and is the default (C2). The date this extended to the grounding check was not found.
- **Bedrock Automated Reasoning.** It became GA in August 2025 with a 99% accuracy claim, then added Sydney, a fidelity report and a documented rewriting loop (C5–C7).
- **τ-bench.** τ-bench 2.0.0 (19 Oct 2026) grades communication with an LLM judge (C28). Earlier in the year Sierra shipped τ³ task fixes (Feb 2026; date not verified), τ-knowledge and τ-voice (arXiv papers 2603.04370 and 2603.13686, March 2026), and τ-i18n and τ-Entity (arXiv papers 2609.35820 and 2609.13602, September 2026; the τ-Entity blog post followed on 22 Oct 2026). Also, 1.0.1 (15 Jul 2026) changed `banking_knowledge` grading. So 1.x scores are not comparable with 2.0.
- **New guard models.** IBM shipped Granite Guardian 3.3 (Aug 2025) and 4.1 (Apr 2026), and OpenAI released gpt-oss-safeguard (Oct 2025). Qwen3Guard (Oct 2025) introduced token-level stream moderation, and Meta released Llama Guard 4 (Apr 2025) (C15, C39, C54, C45).
- **OpenAI tooling.** OpenAI released AgentKit and the open-source Guardrails libraries on 6 Oct 2025. Agent Builder and Evals shut down after 30 Nov 2026 (update dated 3 Jun 2026). The Agents SDK added tool guardrails and server-wide MCP tool guardrails (v0.22.1, 8 Sep 2026), and a `before_complete` hook is in alpha (v0.24.0-alpha.7, 8 Nov 2026) (C43, C48).
- **NeMo Guardrails.** IORails arrived in 0.21 (12 Mar 2026), streaming in IORails in 0.22 (22 May 2026), and a `/v1/checks` endpoint in 0.23 (1 Jul 2026). Streaming output rails fail closed since 0.24.0 (26 Aug 2026), and the repository moved to the NVIDIA-NeMo GitHub org (C14, V6).
- **Anthropic.** Constitutional Classifiers++ (Jan 2026) cut classifier overhead to about 1%, estimated for Claude Opus 4.0 traffic (C58). Streaming refusals now carry `stop_details`, publicly documented on 28 May 2026 (C53, V3), and Citations work on all active Claude models (C22).
- **Parlant 4.x (Nov 2026).** Canned responses became examples the model imitates, with message review as the enforcer (C30, C31).
- **Detector models.** LettuceDetect v2 (June 2026) added generative and multilingual detectors (C20). Vectara's leaderboard switched to HHEM-2.3 and a harder dataset (C24).
- **Presidio.** It is now community-owned under Data Privacy Stack, with its docs moved to presidio.dataprivacystack.org and its repository to github.com/data-privacy-stack/presidio (C42).
- **Guardrails AI.** Hosted remote inference was set to end on 25 Aug 2026 (the 6 Jul 2026 notice gives this as a planned cutoff), and the 2026 Guardrails Index was published on 9 Sep 2026 (C46).

Verifier's note: dates were added from the GitHub release and tag pages. The τ-bench line now separates verified dates from the one that is still unverified (τ³, Feb 2026).

## Open issues

- **Web search.** It was unavailable for this whole run because the shared budget was used up. Sources were reached through known URLs, documentation indexes and the pages they link to, so some 2025–2026 primary sources may be missing. No archive mirrors were used, and claims resting only on a secondary source carry the [secondary] tag. (Verifier: search was also unavailable during the fact-check, so every source was opened directly by URL.)
- **DoorDash's two-tier guardrail.** It is still not confirmed by DoorDash itself:
  - careersatdoordash.com returned HTTP 403 for the post and the blog index;
  - the AWS case study on DoorDash's voice bot does not mention it;
  - the Anthropic customer page (claude.com/customers/doordash) returned 404;
  - DoorDash's QCon AI New York 2026 talk page mentions guardrails only as one area its evaluation harness scores.
  The 90% and 99% figures rest on ZenML (read) and InfoQ (not re-read here). (Verifier: the DoorDash post still returns 403, so C60 moved to "Dropped or unverified claims".)
- **Moffatt v. Air Canada.** CanLII and the CRT decisions site returned 403, and so did CBC and the ABA. The amounts come from Wikipedia and my recollection; the CA$650.88 / CA$812.02 split is unverified. (Verifier: the CanLII PDF also returned 403, and the BBC, Guardian and Ars Technica could not be fetched. Wikipedia describes the CA$812 as the fare difference "plus costs and interest", which conflicts with the recollected split. C35 moved to "Dropped or unverified claims".)
- **Salesforce Agent Script.** developer.salesforce.com returned 403, and the guessed press URLs returned 404. How Agent Script controls what the agent says is unverified.
- **Sierra "supervisors".** Only a one-line statement ("supervisory layers") was found, with no design or catch rate. No Sierra post on supervisors was found among the 18 visible engineering posts.
- **Fin's validation step.** No published rate of how often it blocks or corrects answers, and no description of its method. The Fin Procedures launch date was not found.
- **Decagon.** No pre-send verification is described; Watchtower appears to be monitoring of conversations as they happen.
- **Claude system cards.** The Opus 4.5, Opus 5.5 and later PDFs exceeded the 10 MB fetch limit. Their honesty or false-completion metrics were not read; the Haiku 4.5 card was used as a proxy (C27).
- **Share of traffic sent to the expensive check.** Not published by DoorDash or Anthropic. The only figure found is Fin's escalation model, with about 10% of cases going to an LLM.
- **Latency.** No vendor publishes latency for Bedrock's grounding check, Automated Reasoning or Azure groundedness. Google states only its under-500 ms design target.
- **Pricing.**
  - Google check grounding: the page is rendered in JavaScript and showed no numbers.
  - Azure Content Safety: the page shows blank prices. Only the free tier is visible (5,000 text records a month, each up to 1,000 characters).
- **PII detection rates.** No vendor-published recall or precision for Bedrock, Google SDP, Presidio or the Azure PII filter. The Guardrails Index does not name its metric.
- **LLM-AggreFact.** The vendors and dates of the top entries (nimble-v4-max, Clef, Decider v1.2, Jev 1.13.0, d1-ultra) were not identified.
- **RAGTruth leader.** The current state of the art beyond LettuceDetect v1 (79.22% example-level F1) was not surveyed. v2 reports span-level F1 on a different test set.
- **Citations API launch date.** Resolved by the verifier: Anthropic's API release notes date the launch to 23 Jan 2025 (C23).
- **Parlant strict mode.** Whether Parlant still offers a strict, template-only mode is unclear; the current docs describe templates as guidance enforced by review. (Verifier: neither the current docs nor the v3.0.0 README mention a strict mode; the claim that older releases had one is dropped.)
- **Agents SDK streaming.** The OpenAI Agents SDK docs do not state outright whether streamed tokens reach the consumer before output guardrails finish. My inference is yes (C48). (Verifier: still not stated in the docs as of 16 Nov 2026.)
- **Realtime debounce default.** The default value of `debounce_text_length` is not stated in the realtime guide. (Verifier: still not stated.)
- **NeMo release years (verifier).** GitHub shows only day and month for v0.24.0 and v0.24.1. 2026 is inferred from the release sequence.

## Verifier's additions

**V1.** In Bedrock's Converse and ApplyGuardrail APIs, content tagged only `grounding_source` or `query` is used by the contextual grounding check and skipped by every other guardrail policy. Those policies are word filters, denied topics, content filters, sensitive-information (PII) detection and prompt-attack detection. To have retrieved passages or the user's query also scanned for PII or attacks, tag them as well with `guard_content`.
  - Details: The combinations `["grounding_source", "guard_content"]` and `["query", "guard_content"]` serve both roles. An unqualified block counts as content to guard. InvokeModel behaves the same way with nested `groundingSource` and `guardContent` XML tags. For policies other than contextual grounding to run on ApplyGuardrail, at least one block must be unqualified or tagged `guard_content`. The tag that marks your RAG passages as the grounding source thereby removes them from PII scanning unless you add `guard_content`.
  - Source: Use contextual grounding check to filter hallucinations in responses, AWS, undated (read 16 Nov 2026), https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-contextual-grounding-check.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (read on the cited page, 16 Nov 2026).

**V2.** Bedrock Automated Reasoning bills every validation request, whatever the result (VALID, INVALID, TRANSLATION_AMBIGUOUS and so on). Its runtime validation always uses cross-Region inference, which keeps data inside the geography where the request started: the US, the EU or Australia.
  - Details: AWS suggests controlling cost with confidence thresholds, caching validation results for identical or similar queries, and monitoring usage. Policy builds, policy tests and runtime validation all run on LLMs across Regions within the same geography, with no customer configuration. Validation adds latency that grows with the number of variables in the policy; AWS publishes no figure.
  - Source: What are Automated Reasoning checks in Amazon Bedrock Guardrails?, AWS, undated (read 16 Nov 2026), https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html [type: docs]
  - Confidence: high. Volatile: yes (Regions). Relevance: useful.
  - Verified: confirmed (read on the cited page, 16 Nov 2026).

**V3.** Claude refusals carry a machine-readable category, and they do not surface as errors in either streaming or batch jobs, so monitoring has to look for them explicitly.
  - Details: `stop_details.category` is `cyber`, `bio` or null; the field was publicly documented on 28 May 2026. On 9 Jun 2026 the category `reasoning_extraction` was added on Claude Fable 5, for requests blocked under the terms on reverse engineering or duplicating model outputs. In a Message Batch, a refused request comes back as a succeeded result with `stop_reason: "refusal"`, not as an errored one. Re-sending to the same model usually refuses again, so Anthropic recommends retrying on another Claude model through server-side fallback, SDK middleware or a manual retry with "fallback credit". Claude Haiku 5.5 has no server-side fallback and its refusals carry no fallback credit.
  - Source: Claude API release notes, Anthropic, entries of 28 May 2026 and 9 Jun 2026, https://platform.claude.com/docs/en/release-notes/overview [type: docs]; Handle streaming refusals, Anthropic, undated (read 16 Nov 2026), https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (read on both pages, 16 Nov 2026).

**V4.** Claude's citations also work on retrieval results that a tool returns, which suits an agent that looks up refund policy through a tool. The feature has operating rules that trip teams up.
  - Details: `search_result` content blocks can be returned in a tool result or sent in a user message, and Claude cites them as `search_result_location`. They became GA on the Claude API and Vertex AI on 8 Aug 2025 and on Amazon Bedrock on 21 Nov 2025. Citable documents in client-side tool results launched on 3 Sep 2025. Citations must be enabled on all or none of the documents in a request, and all search results in a request must use the same setting. If the prompt asks for JSON only, the reply may contain few or no citations.
  - Source: Citations, Anthropic, undated, https://platform.claude.com/docs/en/build-with-claude/citations [type: docs]; Search results, Anthropic, undated, https://platform.claude.com/docs/en/build-with-claude/search-results [type: docs]; Claude API release notes, Anthropic, entries of 3 Jul 2025, 8 Aug 2025, 3 Sep 2025 and 21 Nov 2025, https://platform.claude.com/docs/en/release-notes/overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (read on all three pages, 16 Nov 2026).

**V5.** The OpenAI Agents SDK can run a tool's input guardrails before a human-approval interruption, so a refund that fails a check never reaches a person's approval queue. Tool guardrails can also be attached to a whole local MCP server.
  - Details: `ToolExecutionConfig(pre_approval_tool_input_guardrails=True)` runs tool input guardrails before the approval interruption is emitted. `tool_input_guardrails` and `tool_output_guardrails` set on a local MCP server apply to every tool it exposes. `RunResultStreaming.cancel()` called during an output guardrail cancels that guardrail. The `output_guardrail_blocked_message` formatter never receives the rejected output or `output_info`, so the blocked text cannot leak into the placeholder.
  - Source: Guardrails, OpenAI Agents SDK docs, undated (read 16 Nov 2026), https://openai.github.io/openai-agents-python/guardrails/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (read on the cited page, 16 Nov 2026).

**V6.** NeMo Guardrails can check a reply produced by any model through a standalone `/v1/checks` endpoint, which is a way to put output rails in front of an existing agent without routing generation through NeMo.
  - Details: The endpoint was added in v0.23.0 (1 Jul 2026) for standalone input and output rail validation. In v0.24.0 (26 Aug 2026) it can validate assistant messages against output rails. That release also made a breaking change: inline configurations are no longer accepted, so calls need a `config_id` or the server default. It returns HTTP 422 when the requested rail types cannot run. v0.24.0 also added `check()` and `check_async()` to IORails.
  - Source: Releases, NVIDIA-NeMo/Guardrails, GitHub (read 16 Nov 2026), https://github.com/NVIDIA-NeMo/Guardrails/releases [type: repo]; Release Notes, NVIDIA, undated, https://docs.nvidia.com/nemo/guardrails/latest/about-nemo-guardrails-library/release-notes.md [type: docs]
  - Confidence: high (features); medium (years, inferred from the release sequence). Volatile: yes. Relevance: useful.
  - Verified: confirmed (read on both pages, 16 Nov 2026).

**V7.** Intercom's Fin gives a published example of a deliberate fail-open filter. Its guidance selector passes every rule through to the model when it errors or times out, so a selector outage costs latency rather than correctness.
  - Details:
    - The selectors are cross-encoders fine-tuned from Gemma 4 E2B with LoRA adapters (rank 16, alpha 32), merged into the base model for serving.
    - The Guidance selector keeps the top 10 candidates, activates only above a size threshold, and passes the full set through on any error or timeout.
    - The Data Connectors selector is a gate: planning is skipped if nothing looks relevant.
    - The Procedures selector uses an absolute threshold, so "no procedure" is a valid result.
    - Compare the fail-closed defaults of NeMo's Lynx rail and streaming output rails (C12, C14).
  - Source: How Fin Scales Customer-Defined Behaviour, Fin research (Intercom), 25 Sep 2026, https://fin.ai/research/how-fin-scales-customer-defined-behaviour [type: company-blog]
  - Confidence: high (company-reported design). Volatile: yes. Relevance: useful.
  - Verified: confirmed (read on the cited page, 16 Nov 2026).

**V8.** Google's Model Armor checks each prompt and each response as a single turn, without conversation history, and it does not decode encoded content. Both limits matter for multi-turn support chats.
  - Details: Prompt-injection and jailbreak detection returns `NO_MATCH_FOUND` for inputs under three words. Audio and video are not supported, and text and images cannot be combined in one request. Filter quality outside the tested languages "might vary". In inspect-only mode, a model's own refusal is separate from a Model Armor block, so logs must be checked to confirm detections. Google publishes no accuracy metrics and recommends testing with representative data.
  - Source: Model Armor overview, Google Cloud, undated (read 16 Nov 2026), https://docs.cloud.google.com/security-command-center/docs/model-armor-overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (read on the cited page, 16 Nov 2026).

**V9.** OWASP's Top 10 for LLM Applications (2025 edition, still current on 16 Nov 2026) gives interviewers standard names for the reply-side risks in this file.
  - Details:
    - **LLM05:2025 Improper Output Handling:** model output passed downstream or rendered without validation. Examples are JavaScript or Markdown returned to the browser (XSS), Markdown images used to steal chat data, and SQL built from output. Mitigations: treat output as untrusted, apply context-aware encoding, use parameterised queries, enforce a strict Content Security Policy, and log outputs.
    - **LLM09:2025 Misinformation:** credible-sounding false output. The page cites the Air Canada chatbot case. Mitigations: RAG, automatic validation of key outputs, cross-verification and human oversight, and telling users about limits.
    - **LLM02:2025 Sensitive Information Disclosure** and **LLM06:2025 Excessive Agency** cover leaks and over-powered tools.
    - The page lists no 2026 edition of the LLM list, only an "Agentic Security" initiative.
  - Source: OWASP Top 10 for LLM Applications 2025, OWASP GenAI Security Project, read 16 Nov 2026, https://genai.owasp.org/llm-top-10/ [type: other]; LLM05:2025 Improper Output Handling, https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/ [type: other]; LLM09:2025 Misinformation, https://genai.owasp.org/llmrisk/llm092025-misinformation/ [type: other]
  - Confidence: high. Volatile: yes (a new edition may follow). Relevance: core.
  - Verified: confirmed (read on all three pages, 16 Nov 2026).

## Dropped or unverified claims

**C35 (unverified from a primary source; core).** Original claim: in Moffatt v. Air Canada (2024 BCCRT 149, 14 Feb 2024), British Columbia's Civil Resolution Tribunal held Air Canada liable for negligent misrepresentation by its website chatbot, and rejected the airline's argument that the bot was a separate legal entity responsible for its own actions. The bot had told the customer he could buy a full-fare ticket and claim the bereavement discount within 90 days; the written policy did not allow retroactive claims. The award totalled about CA$812, and the recollected split was CA$650.88 damages plus interest and tribunal fees.
  - Reason: the decision could not be read. CanLII HTML and PDF, and the CRT decisions site (decisions.civilresolutionbc.ca item 525448), returned HTTP 403. CBC and the ABA returned 403, McCarthy Tétrault returned 429, and the BBC, Guardian and Ars Technica could not be fetched.
  - What secondary sources support: Wikipedia (https://en.wikipedia.org/wiki/Moffatt_v._Air_Canada, read 16 Nov 2026) confirms the citation, the date, the tribunal member (Christopher C. Rivers), negligent misrepresentation, the rejected "separate legal entity" argument, the 90-day advice and an award of about CA$812. Its wording, though, is that CA$812 was the fare difference "plus costs and interest", which conflicts with the recollected CA$650.88 damages split. It says nothing about the chatbot linking to the policy page. OWASP's LLM09:2025 page also cites the case. Recommendation: use the core holding with a [secondary] tag, leave out the amount split and the policy-link detail, or have a person read the decision.

**C60 (unverified from a primary source; core).** Original claim: DoorDash's 2024 Dasher-support chatbot reportedly used a two-tier "LLM Guardrail". A cheap semantic-similarity check compared every reply with knowledge-base content, and only flagged replies went to an LLM evaluator. DoorDash reportedly saw 90% fewer hallucinations and 99% fewer severe compliance issues. A failing reply was regenerated or handed to a person; DoorDash first tried a more sophisticated model-based check and found it too slow and expensive; a separate "LLM Judge" scored five quality aspects.
  - Reason: DoorDash's own post (https://careersatdoordash.com/blog/large-language-modules-based-dasher-support-automation/) still returns HTTP 403, and web search was unavailable to look for another DoorDash-hosted copy.
  - What the secondary source supports: ZenML's LLMOps Database entry (read 16 Nov 2026) confirms the two tiers (a semantic-similarity check, then an LLM evaluator only when tier 1 flags an issue), the three checks (groundedness, coherence, policy compliance), the 90% and 99% figures, the "too expensive and slow" model-based first attempt, and the five LLM Judge aspects. It does not explicitly say tier 1 runs on every reply. It does not say a failing reply is regenerated: it says the system defaults to human agents when the guardrail would add too much latency. Neither the AWS voice case study nor the QCon 2026 talk page describes this guardrail. Recommendation: cite with a [secondary] tag and drop "regenerated".

**C31, one sub-point (unverified).** The statement "Older Parlant releases had a strict template-only mode" could not be verified. Neither the current canned-responses docs nor the v3.0.0 README (https://github.com/emcie-co/parlant/blob/v3.0.0/README.md) mention a strict composition mode, and the 4.x CHANGELOG records no removal. The rest of C31 is kept.

**Case study 2 and interview question 8, one detail (unverified).** "A link to the correct policy page did not protect the airline" rests only on unnamed secondary sources. Wikipedia does not mention it, and the decision could not be read (see C35).

**Case study 1, one detail (unverified).** "A failing reply is regenerated" is not in the only readable source, ZenML (see C60). The case study now says the system falls back to human agents when the guardrail would add too much latency.
