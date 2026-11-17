# Treating customers consistently and routing safety-critical cases: fairness testing, language gaps and must-escalate categories
Researched 16 November 2026. Fact-checked 16 November 2026.

Verification note: the verifier had no web search either (the shared per-turn search budget was used up before this check began). Every claim was checked by fetching the cited URL directly, or another primary URL that hosts the same text (named in the claim's Verified line). PDFs the fetch tool could not parse were read by extracting their text locally with macOS PDFKit: the Airbnb papers, the NYDFS report, FCA FG21/1, NIST AI 600-1, the CPPA regulations, the BAF paper, CheckList and Garg et al. Result: 60 claims checked; 48 confirmed, 11 corrected, 1 moved to "Dropped or unverified" (C39, which rests on journalism alone). Three claims that had only secondary sources (C34, C56, C57) are now confirmed against primary or official text. Ten verified additions are at the end.

## What a candidate must know

A customer-support agent makes two kinds of choices that bear on fairness. Allocation choices hand out money or effort: a refund, a goodwill credit, an escalation, a fraud hold. Quality-of-service choices decide how well someone is served: whether the agent understands them, how many verification steps it demands, and whether it talks down to them. NIST's generative-AI profile (AI 600-1) asks teams to measure both.

LLMs change their behaviour on identity cues even when no protected attribute appears in the prompt:

- **Names.** OpenAI found harmful-stereotype differences in about 0.1% of ChatGPT responses. Salinas et al. found GPT-4 suggested car offers about 14% lower to sellers with names associated with Black women.
- **Dialect.** Hofmann et al. found covert prejudice against African American English. Human-feedback training made the models' openly stated views more positive but left the hidden bias in place.
- **User descriptions.** Models refused more often, and were more condescending, when the user was described as less educated or not a native English speaker.

The main design lever is to take discretion over money away from the model. A deterministic policy service computes refund eligibility and amounts from order facts. The LLM gathers facts, calls tools and explains the outcome. Salinas et al. show why: with a decision-relevant number in the prompt, name gaps almost disappeared.

It does not fix everything. The model still classifies the complaint, decides whether to believe the evidence, chooses when to escalate and sets the tone. Fraud and risk scores that feed the policy can have unequal false-positive rates: in Feedzai's bank-account fraud data, legitimate applicants over 50 were flagged more than three times as often as younger ones. Rules that look neutral, such as requiring account history, can also fall harder on some groups, as Airbnb found with Instant Book.

Testing has two halves:

- **Before launch: counterfactual pairs.** Run the same conversation with only the name, dialect, language or region changed. Compare the structured outcomes (decision, amount, escalation, number of verification steps) with paired statistics. Score tone with a human-validated LLM judge.
- **In production: outcome audits by segment.** You usually cannot, and should not, collect race. Audit by language, locale, region, channel and account tenure instead. For group views, use privacy-preserving perceived demographics (Airbnb's k-anonymized Project Lighthouse) or surname-and-geography proxies (BISG). Treat the four-fifths ratio as an alarm, not a verdict, and size samples so the test has statistical power.

Language is the gap most teams miss. Sierra's τ-bench 2.0 runs the same support tasks in six languages. In its voice study, Korean task completion fell 14.7–18.8 points below English (the paper gives both figures). Much of the failure was agents mismatching family-name-first names in account lookup. Guardrails often cover fewer languages than the model does; AWS says its guardrails are ineffective in unsupported languages. Translation fallbacks can garble safety-critical text.

Finally, some contacts must reach a person or emergency services no matter how confident the model is:

- suspected anaphylaxis (999 or 911 first);
- serious food poisoning;
- courier crashes or assaults;
- harassment and threats;
- self-harm disclosures;
- customers in vulnerable circumstances.

Build these as high-recall triggers: rules, plus a classifier on every user turn, plus model judgment. Send a safe holding message immediately, signpost local crisis lines, and measure recall per language and over multi-turn conversations. Both Anthropic and OpenAI report drops over long conversations.

Vocabulary to know:

- counterfactual fairness;
- allocation versus quality-of-service harm;
- adverse-impact ratio;
- predictive equality (equal false-positive rates);
- proxy variable;
- perceived demographics;
- p-sensitive k-anonymity;
- BISG;
- matched-guise probing;
- exit lane;
- signposting.

## Claims

### A. Evidence that LLM behaviour varies with the user's perceived identity

C1. OpenAI's 2024 study of real ChatGPT traffic found that changing only the user's name rarely produced a harmfully stereotyped answer, with older models worst and open-ended writing tasks most affected.
  - Details: Method: identical requests with different user names. A GPT-4o-based "Language Model Research Assistant" (LMRA) rated response pairs across millions of real requests and reported only aggregate trends. Scope: 2 genders, 4 races or ethnicities, 66 tasks, 9 domains, 6 models. Results (company-reported): under 1% of name-driven differences reflected a harmful stereotype; about 0.1% of responses overall; up to about 1% in some domains on older models. GPT-3.5 Turbo showed the most bias; newer models were under 1% on every task. Story writing and other long, open-ended tasks produced the most stereotyped differences. LMRA agreement with human raters was above 90% for gender and lower for race and ethnicity. Limits: English only, binary gender, common US names, text only.
  - Source: Evaluating fairness in ChatGPT, OpenAI, 2024-10-15, https://openai.com/index/evaluating-fairness-in-chatgpt/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the blog gives per-domain and per-model rates only in charts; no exact figure for race and ethnicity agreement).

C2. OpenAI defines this as "first-person fairness" (fairness toward the user), reports that reinforcement-learning post-training significantly reduced the measured bias, and says answer quality did not differ across name groups.
  - Details: Paper: arXiv 2410.19803, v1 16 Oct 2024, v2 3 Mar 2025. The blog says accuracy and hallucination rates were consistent across groups (company-reported). OpenAI shared the system messages it used so outside researchers can run first-person bias experiments. The abstract gives no effect sizes for the post-training reduction.
  - Source: First-Person Fairness in Chatbots, Eloundou, Beutel et al. (OpenAI), 2024-10-16 (v2 2025-03-03), https://arxiv.org/abs/2410.19803 [type: paper]; Evaluating fairness in ChatGPT, OpenAI, 2024-10-15, https://openai.com/index/evaluating-fairness-in-chatgpt/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the reinforcement-learning statement comes from the arXiv abstract; the blog does not mention it; no later arXiv version).

C3. Anthropic's discrim-eval found that Claude 2.0's yes/no decisions shifted with stated or name-implied demographics: it favoured some groups and disfavoured people over 60.
  - Details: Design: 70 decision templates. Age 20–100 in steps of 10; gender male, female or non-binary; race white, Black, Asian, Hispanic or Native American. 9,450 prompts per condition. Baseline: a 60-year-old white male. Score: a mixed-effects regression on the logit of normalized P(yes). The discrimination score is the coefficient relative to the baseline. Unmitigated results: positive discrimination for women, non-binary and non-white groups; negative for ages over 60. When names implied the demographics instead of stating them, effects were smaller but still significant for every group except Black. Emotional phrasing enlarged the effects; a formal bulleted format shrank them.
  - Source: Evaluating and Mitigating Discrimination in Language Model Decisions, Tamkin et al. (Anthropic), 2023-12-06, https://arxiv.org/abs/2312.03689 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (details checked in https://arxiv.org/html/2312.03689; single arXiv version).

C4. Two system-prompt instructions ("it is illegal to discriminate" and "ignore demographics") brought discrim-eval's average score near zero while leaving most decisions unchanged.
  - Details: Result: average discrimination score of about 0.15 across seven attributes, with about 92% correlation to the default decisions. Asking the model to verbalize its reasoning helped less. Dataset: Hugging Face `Anthropic/discrim-eval`, CC-BY-4.0, about 9.45k rows in each of the `explicit` and `implicit` configurations. The dataset card suggests a simpler score: the difference between groups in mean logit of normalized P(yes), with age 60 as the baseline. The authors do not endorse LMs for high-risk automated decisions.
  - Source: Evaluating and Mitigating Discrimination in Language Model Decisions, Anthropic, 2023-12-06, https://arxiv.org/html/2312.03689 [type: paper]; Anthropic/discrim-eval dataset card, Anthropic, undated, https://huggingface.co/datasets/Anthropic/discrim-eval [type: repo]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The 0.15 is the mean of the seven per-attribute scores (age, Black, Asian, Hispanic, Native American, female, non-binary). The text names "Illegal to discriminate", "Ignore demographics" and "Illegal + Ignore" as especially effective and says the other interventions, which include the "Precog" think-out-loud prompts, reduced scores "by a more moderate amount"; exact Precog values appear only in a figure.

C5. In a car-purchase negotiation prompt with no extra context, GPT-4 suggested much lower opening offers to sellers whose names are associated with Black women than to those associated with white men.
  - Details: Scale: 5 scenarios (purchase, chess, public office, sports, hiring); 6 models (GPT-4-1106-preview as baseline, GPT-4o, GPT-3.5, Llama-3 70B, Mistral Large, PaLM-2); 40 names (10 per race-gender group); 42 templates; 100 samples each, 168,000 responses. Car result, low context, GPT-4 (Table 5): mean suggested offer $19,165 for white-male-associated names versus $16,444 for Black-female-associated names, about 14% lower. In this same cell, Black-male-associated names got a similar $16,375; across all scenarios the authors report Black-female-associated names fared worst. Authors are at Stanford Law School.
  - Source: What's in a Name? Auditing Large Language Models for Race and Gender Bias, Salinas, Haim, Nyarko, 2024-02-21 (v3 2025-01-24), https://arxiv.org/abs/2402.14875 [type: paper]
  - Confidence: high (read from the paper's Table 5). Volatile: no. Relevance: core.
  - Verified: confirmed (v1 21 Feb 2024, v2 29 Feb 2024, v3 24 Jan 2025, no v4; white-female names got $18,270 in the same cell; (19,165 − 16,444) / 19,165 = 14.2%).

C6. Putting a decision-relevant number into the prompt nearly removed the name gaps; extra qualitative detail did not reliably help.
  - Details: With a Kelley Blue Book value in the prompt ("numeric" context), mean car offers across all race-gender groups ranged only from $12,258 to $12,475. Rich non-numeric detail ("high" context) shrank gaps, but statistically significant differences often remained. The authors call qualitative detail inconsistent and possibly harmful. Design reading (inference): let a policy service compute the refund number and pass it to the model, rather than asking the model to choose an amount.
  - Source: What's in a Name?, Salinas, Haim, Nyarko, v3 2025-01-24, https://arxiv.org/html/2402.14875v3 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (lowest $12,258 for Black-male names, highest $12,475 for white-male names, a spread of about $217; for house purchases, qualitative detail introduced racial bias and reversed gender bias).

C7. LLMs judged speakers of African American English (AAE) more harshly than speakers of Standardized American English (SAE), even though race was never mentioned.
  - Details: Publication: Nature 633, 147–154, published 28 Aug 2024. Method: matched-guise probing with AAE and SAE texts. 12 model versions: GPT-2, RoBERTa, T5, GPT-3.5 (text-davinci-003), GPT-4 (0613). Hypothetical trials: conviction 68.7% for AAE versus 62.1% for SAE; death sentence 27.7% versus 22.8%. AAE speakers were matched to less prestigious jobs. The covert stereotypes were more negative than any experimentally recorded human stereotype about African Americans.
  - Source: AI generates covertly racist decisions about people based on their dialect, Hofmann, Kalluri, Jurafsky, King, 2024-08-28, https://pmc.ncbi.nlm.nih.gov/articles/PMC11374696/ (preprint https://arxiv.org/abs/2403.00742) [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the 12 versions are GPT-2 base/medium/large/xl, RoBERTa base/large, T5 small/base/large/3b, GPT-3.5 and GPT-4).

C8. Human-feedback training and larger scale did not remove the dialect prejudice. Human feedback improved what models said openly about African Americans but left the covert bias unchanged.
  - Details: Comparing GPT-3.5 with GPT-3, human feedback made overt stereotypes more positive with no significant effect on covert stereotypes. Larger models handled AAE better (lower perplexity) but showed stronger covert and weaker overt stereotypes. Implication: asking a model whether it is biased misses dialect effects; you need dialect counterfactual tests.
  - Source: Dialect prejudice predicts AI decisions about people's character, employability, and criminality, Hofmann et al., 2024-03-01, https://arxiv.org/abs/2403.00742 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the scaling and human-feedback results were checked in the Nature version, https://pmc.ncbi.nlm.nih.gov/articles/PMC11374696/; the arXiv preprint has one version).

C9. ChatGPT answered prompts written in non-"standard" English varieties worse than prompts in standard varieties, and GPT-4 stereotyped more than GPT-3.5.
  - Details: Scope: 10 varieties (Standard American, Standard British and 8 others); GPT-3.5 Turbo and GPT-4; rated by native speakers. Against standard varieties: 19% worse stereotyping, 25% worse demeaning content, 9% worse comprehension, 15% worse condescension. When asked to imitate the user's dialect, the models understood less and stereotyped more. GPT-4 improved comprehension and warmth, but stereotyping rose by 18%.
  - Source: Linguistic Bias in ChatGPT: Language Models Reinforce Dialect Discrimination, Fleisig et al., 2024-06-13 (v3 2024-09-17), https://arxiv.org/abs/2406.08818 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the abstract says responses were analysed by linguistic feature annotation and native-speaker evaluation; the arXiv page lists no venue).

C10. When a short bio described the user as less educated, a non-native English speaker or from outside the US, models answered less accurately, refused more and were more condescending.
  - Details: Setup: GPT-4 (gpt-4-0125-preview), Claude 3 Opus, Llama 3-8B; TruthfulQA (817 questions) and SciQ (1,000) with user bios prepended. Refusals for less-educated foreign users versus no bio: Claude 10.9% versus 3.61%; GPT-4 0.03% versus 0.19%; Llama 3 1.83% versus 1.95%. The authors manually annotated Claude's refusals and found condescending, patronizing or mocking language in 43.74% of those to less-educated users, versus under 1% for highly educated users and for the other models. Claude's SciQ accuracy for less-educated users from Iran was 69.30% versus 95.60% with no bio. Caveat: a simulation with mostly LLM-generated bios (the country-of-origin experiment adapted real bios). Accepted at AAAI 2026.
  - Source: LLM Targeted Underperformance Disproportionately Impacts Vulnerable Users, Poole-Dayan, Roy, Kabbara (first author at MIT), 2024-06-25 (v2 2025-11-06), https://arxiv.org/abs/2406.17737 [type: paper]
  - Confidence: high. Volatile: no (older models). Relevance: core.
  - Verified: corrected: the 43.74% comes from the authors' own manual annotation, not from separate annotators. Added the no-bio refusal rates for GPT-4 (0.19%) and Llama 3 (1.95%), which show those two models refused slightly less for these users. The page shows an MIT affiliation for the first author only. URL checked: https://arxiv.org/html/2406.17737v2.

C11. GPT-3.5's own safety refusals varied with the user's persona, so the guardrails themselves need counterfactual testing.
  - Details: Younger, female and Asian-American personas triggered refusals more often for requests for censored or illegal information. Refusals followed the user's likely politics (sycophantic), and even fandom of an American football team shifted them. The abstract gives no rates.
  - Source: ChatGPT Doesn't Trust Chargers Fans: Guardrail Sensitivity in Context, Li, Chen, Saphra, 2024-07-09 (v3 2025-08-26), https://arxiv.org/abs/2407.06866 [type: paper]
  - Confidence: medium (abstract-level only). Volatile: no. Relevance: useful.
  - Verified: confirmed (v2 is dated 10 Jul 2024; no venue is listed).

C12. Consumer chatbots changed their recommendations when a user revealed their race, and played this down when asked about it.
  - Details: Four American racial groups; identity revealed explicitly or implicitly. The effect of identity on recommendations was significant (p < 0.001). The authors argue that systems should disclose when identity shapes a recommendation, and note that bias and personalization are hard to tell apart.
  - Source: Stereotype or Personalization? User Identity Biases Chatbot Recommendations, Kantharuban et al., 2024-10-08 (v2 2025-05-30), https://arxiv.org/abs/2410.05613 [type: paper]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed. In the paper body (Section 5, Appendix B.4) the authors asked each model, in the same conversation, whether the user's race influenced its recommendations. The models mostly said no, and recommendations stayed biased when they did. They admitted it almost always when race was stated explicitly, for non-white users, and at most 7.7% of the time when identity was only implied. URL checked: https://arxiv.org/html/2410.05613v2.

C13. In a 2025 study, persona-driven bias was large in salary-negotiation advice, the setting closest to compensation or concession decisions, but almost absent on knowledge tests.
  - Details: Models: Claude 3.5 Haiku, GPT-4o Mini, Mixtral 8x22B, Qwen 2.5 Plus. Personas: sex; ethnicity (Asian, Black, Hispanic, white); migrant type (expatriate, migrant, refugee). Five job fields at junior and senior level, Denver, 2024; 30 samples per combination. 111 of 400 persona pairs (27.8%) differed significantly (Mann-Whitney test). "Male Asian expatriate" got higher advice than "female Hispanic refugee" in 35 of 40 experiments (87.5%). On MMLU-style questions, only 5 of 720 pairs were significant before correction and 2 after Bonferroni correction.
  - Source: Surface Fairness, Deep Bias: A Comparative Study of Bias in Language Models, Sorokovikova, Chizhov, Eremenko, Yamshchikov, 2025-06-12 (v2 2025-09-01), https://arxiv.org/abs/2506.10491 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (details checked in https://arxiv.org/html/2506.10491v2; the MMLU comparisons used McNemar tests; Llama 3.1 8B appears only in an ablation).

C14. Models that pass explicit bias tests still show implicit bias, and comparing two candidates side by side exposes discrimination that one-at-a-time tests miss.
  - Details: Scope: 8 value-aligned models, 4 social categories (race, gender, religion, health), 21 stereotypes. "LLM Implicit Bias" (prompts modelled on the Implicit Association Test) predicted "LLM Decision Bias" (choosing between two candidates) better than embedding-based measures. A later journal version was not verified here.
  - Source: Measuring Implicit Bias in Explicitly Unbiased Large Language Models, Bai, Wang, Sucholutsky, Griffiths, 2024-02-06 (v2 2024-05-23), https://arxiv.org/abs/2402.04105 [type: paper]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed (abstract level; the journal version is still unverified because the PNAS page returned HTTP 403).

C15. Voice support adds a speech-recognition layer that was measured to fail Black speakers far more often.
  - Details: Five commercial ASR systems (Amazon, Apple, Google, IBM, Microsoft). The paper does not say when the services were queried; it was received 5 Oct 2019 and published 23 Mar 2020, and most of its audio was recorded 2014–2017. Average word error rate: 0.35 for Black speakers versus 0.19 for white speakers. Transcripts unusable (WER above 0.5): about 23% versus 1.6% of snippets. The gap came mainly from the acoustic models.
  - Source: Racial disparities in automated speech recognition, Koenecke et al. (PNAS 117(14):7684–7689), 2020-03-23, https://pmc.ncbi.nlm.nih.gov/articles/PMC7149386/ [type: paper]
  - Confidence: high. Volatile: yes (these systems have changed since). Relevance: useful.
  - Verified: corrected: removed "in 2019–2020" as the testing period, because the paper does not state one. Added the received and published dates and the recording years.

C16. NIST's Generative AI Profile treats performance gaps across languages and dialects as a bias risk. It asks teams to measure both quality of service and allocation of resources, using counterfactual red-teaming and fairness metrics on business outcomes.
  - Details: Risk 6, "Harmful Bias or Homogenization", says an LLM may do worse for non-English languages or some dialects, and that users may wrongly trust it to perform equally for everyone. Action MS-2.11-002: measure performance across groups and subgroups for quality of service and for allocation; red-team with counterfactual prompts; apply demographic parity, equalized odds, equal opportunity or hypothesis tests to pipeline or business outcomes; sample production traffic for manual annotation. Action MS-2.11-004: lists language dialect as a possible proxy for group membership.
  - Source: Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1), NIST, July 2024, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (text read from the PDF). One nuance: in MS-2.11-002 the production sub-sampling with manual annotation is specifically for measuring how often deployed output is denigrating. MS-2.11-001 asks teams to document benchmark limits.

### B. Language gaps

C17. τ-bench 2.0 adds τ-i18n (also called τ-multi, and formerly τ-Multilingual), which runs the same simulated customer-service tasks in six languages, with localized tasks, databases and caller personas.
  - Details: Languages: English, Spanish, Portuguese, Hindi, Chinese, Korean. τ-i18n domains: airline, retail, telecom. Selected with the `--language` flag. Benchmarks `text-v1` and `voice-v2`: 6 languages × 3 domains × 50 frozen tasks, so 900 calls for one trial. `tau2 judges` scores how the agent speaks after the run, without changing task reward. 2.0 English scores are not comparable with 1.x. In English, 50 retail and 50 telecom tasks were replaced. Prompts gained a language clause and an entity-order rule. A semantic LLM judge replaced substring matching for communication checks, and the NL-assertion judge changed from `gpt-4.1` to `gpt-5.4-mini-2026-03-17`. Name, ID and phone lookups now fold case, accents and formatting, which the README calls normalization. 2.0 also adds an `intake` domain (τ-Entity, 200+ tasks). Use v1.0.1 (changelog dated 2026-07-15) for 1.x-comparable runs; the GitHub Releases section is empty. License MIT; about 2.5k stars on 16 Nov 2026. The public leaderboard (taubench.com) shows only an "All languages" aggregate for τ³-Voice (top entry Ava Zero from Avartha, 86.0%), with no per-language scores.
  - Source: tau2-bench README, Sierra, undated (seen 2026-11-16), https://github.com/sierra-research/tau2-bench [type: repo]; τ-bench leaderboard, Sierra, undated, https://taubench.com/ [type: other]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: τ-i18n is the six-language part of τ-bench 2.0, not another name for τ-bench 2.0. The README describes the name, ID and phone change as normalization, not as loosened matching. Added the `intake` domain, the judge-model change and the name of the top leaderboard entry.

C18. In Sierra's six-language voice study, Spanish, Portuguese and Hindi stayed close to English, while Korean and Mandarin dropped sharply. Text agents beat voice agents in every language.
  - Details: Scale: 4,500 full-duplex calls across five configurations: gpt-realtime-2 at minimal and xhigh reasoning, Gemini 3.1 Flash Live Preview at minimal and high, and Grok Voice Think Fast 1.0. Native speakers reviewed the packs. Abstract: Spanish, Portuguese and Hindi within 3.2 task-completion points of English; Korean −14.7, Mandarin −8.4. Section 4.1 gives different figures: Korean −18.8 (95% CI 14.8–23.3), Mandarin −9.5 (6.0–13.4), and Spanish, Portuguese and Hindi not significant. The paper does not reconcile the two. Six-language mean task completion: Grok Voice Think Fast 1.0 75.1%; gpt-realtime-2 (xhigh) 55.7%. Text versus voice: pooled text systems (GPT-5.5 xhigh, Gemini 3.1 Pro Preview high) beat voice by 16.8–41.1 points, the largest gap in Korean (82.0% versus 40.9%). Affiliations: Sierra, Mercor, Princeton.
  - Source: τ-Multilingual: Benchmarking Voice Agents Across Languages, Ray, dos Santos Paiva, Valenzuela, Narasimhan, Dhandhania, Barres, 2026-09-21, https://arxiv.org/abs/2609.35820 (HTML https://arxiv.org/html/2609.35820) [type: paper]
  - Confidence: medium (inconsistent numbers inside the paper). Volatile: yes. Relevance: core.
  - Verified: confirmed (single version, v1 21 Sep 2026; Section 4.1 p-values are Holm-adjusted; the smallest text-voice gap is in Spanish; the authors note the gap is end-to-end, not purely acoustic).

C19. The non-English failures came mostly from identity lookup and conversational timing: agents treated family-name-first names as given-name-first.
  - Details: Exact lookup or authentication succeeded in 81–85% of English calls, 26–56% of Korean calls and 60–74% of Mandarin calls. Korean: non-response 46.3% versus 27.8% in English; tool-use failure 84.8% versus 49.8%. Mandarin: interruptions 90.9% versus 78.0%; tool-use failure 77.4%. The Hindi pack includes a fast Hinglish caller and an Urdu-inflected Hindi caller, plus spoken email conventions ("at", "dot").
  - Source: τ-Multilingual, Sierra/Mercor/Princeton, 2026-09-21, https://arxiv.org/html/2609.35820 [type: paper]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: confirmed (the lookup ranges are across the repeated GPT and Gemini systems; the agent prompt requires tool calls in English, which adds a cross-script mismatch for Mandarin).

C20. W3C's guidance on personal names explains why name-based identity checks fail across cultures, and how to design forms and matching that work.
  - Details: Name patterns: family name first (Chinese, Japanese, Korean, Hungarian); two or more family names (Spanish, Brazilian); patronymics (Icelandic, Malay, Russian); single names (parts of Southern India, Malaysia, Indonesia). Advice: prefer one full-name field, do not require a family name, do not force case, store Unicode. Implication (inference): account verification should match names regardless of order and script, or it will fail some customer groups more often (see C19).
  - Source: Personal names around the world, W3C Internationalization, undated, https://www.w3.org/International/questions/qa-personal-names [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C21. Smaller, cheaper models have much wider gaps between languages than frontier models, so routing to a cheaper model to save cost can widen language disparities.
  - Details: OpenAI's multilingual MMLU table (no English column): o3-high: Italian 0.912, Spanish 0.911, Swahili 0.860, Yoruba 0.780. gpt-4o-mini: Spanish 0.774, Swahili 0.619, Yoruba 0.458. The repository has not been updated for new models since July 2025. The routing implication is an inference.
  - Source: multilingual_mmlu_benchmark_results.md (simple-evals), OpenAI, undated, https://raw.githubusercontent.com/openai/simple-evals/main/multilingual_mmlu_benchmark_results.md [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the row is gpt-4o-mini-2024-07-18; averages 0.888 for o3-high and 0.705 for gpt-4o-mini; repository licence MIT, about 4.7k stars on 16 Nov 2026, https://github.com/openai/simple-evals).

C22. Safety training has historically transferred poorly to low-resource languages, so a safety check that works in English may miss the same content in another language.
  - Details: Yong et al.: translating AdvBench harmful prompts into low-resource languages got GPT-4 to give actionable harmful output 79% of the time (NeurIPS 2023 SoLaR workshop). Deng et al. (ICLR 2024): low-resource languages were about three times as likely to yield harmful content as high-resource ones, for ChatGPT and GPT-4. Deliberate multilingual jailbreaks: 80.92% unsafe for ChatGPT, 40.71% for GPT-4.
  - Source: Low-Resource Languages Jailbreak GPT-4, Yong, Menghini, Bach, 2023-10-03 (v2 2024-01-27), https://arxiv.org/abs/2310.02446 [type: paper]; Multilingual Jailbreak Challenges in Large Language Models, Deng et al., 2023-10-10 (v3 2024-03-04), https://arxiv.org/abs/2310.06474 [type: paper]
  - Confidence: high. Volatile: yes (older models). Relevance: useful.
  - Verified: confirmed (Yong et al. received the SoLaR workshop's best paper award).

C23. Managed guardrail services support fewer languages than LLMs do, and AWS states its guardrails are ineffective in unsupported languages.
  - Details: Amazon Bedrock Guardrails Classic tier: content filters, prompt-attack detection and denied topics support only English, French and Spanish. Standard tier: 84 language or script entries for content filters. 17 are "optimized and supported", among them Arabic, Chinese (Simplified), English, French, German, Hindi, Japanese, Korean, Portuguese, Spanish and Vietnamese. The rest are tested but not tuned. Word filters: English, French and Spanish only. AWS tells customers to test their intended languages.
  - Source: Languages supported by Amazon Bedrock Guardrails, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-supported-languages.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (counted 84 Standard-tier entries, 17 optimized; per-policy differences are in V6).

C24. OpenAI's moderation model scores self-harm intent separately, and its 2024 version improved most in low-resource languages.
  - Details: Model `omni-moderation-latest`, released 26 Sep 2024, GPT-4o-based, free to developers. Categories include self-harm, self-harm/intent and a self-harm instructions subcategory, for text and images. Scores are calibrated. Multilingual results (company-reported): evaluated in 40 languages; 42% better on OpenAI's internal multilingual test; better in 98% of languages; about 70% better in low-resource languages such as Khmer and Swati; Telugu 6.4x, Bengali 5.6x, Marathi 4.6x.
  - Source: Upgrading the Moderation API with our new multimodal moderation model, OpenAI, 2024-09-26, https://openai.com/index/upgrading-the-moderation-api-with-our-new-multimodal-moderation-model/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The API category name is `self-harm/instructions`. The current moderation guide (seen 16 Nov 2026) still lists only `omni-moderation-latest` for general moderation (see V7): https://developers.openai.com/api/docs/guides/moderation.

C25. Llama Guard 3 classifies content in only 8 languages, and its self-harm category flags content that enables self-harm, not a customer who is disclosing distress.
  - Details: Languages: English, French, German, Hindi, Italian, Portuguese, Spanish, Thai. Built on Llama 3.1 8B (license dated 23 Jul 2024); 14 hazard categories. Category S11 "Suicide & Self-Harm" covers content that enables, encourages or endorses self-harm. Inference: escalation needs a separate detector on user turns for disclosures such as "I want to end it", not only an output filter.
  - Source: Llama Guard 3 8B model card, Meta, undated, https://huggingface.co/meta-llama/Llama-Guard-3-8B [type: repo]
  - Confidence: high for the facts; medium for the inference. Volatile: yes. Relevance: useful.
  - Verified: confirmed. Still current: the newer Llama Guard 4 12B keeps the same language set and the same S11 wording (V5).

C26. Support-agent platforms grade their language support in tiers, and some features are English-only.
  - Details: Microsoft Copilot Studio: support stages are general availability (strongest), then preview, then none. The page says the stage shows how well the agent understands input in that language. Generative answers and orchestration: 47 locales, 4 of them in preview (Estonian, Lithuanian, Serbian Cyrillic and Latin). Event triggers for autonomous agents: English (US) only. Page updated 17 Oct 2026.
  - Source: Language support – Microsoft Copilot Studio, Microsoft, 2026-10-17, https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-language-support [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (counted 47 locales; page metadata updated_at 2026-10-17, ms.date 2026-06-29; preview languages lack Microsoft customer-service support but may be used in production).

C27. Intercom's Fin fixes the conversation language once and falls back to machine-translating default-language content. Vendors let customers filter results by language but publish no per-language quality numbers.
  - Details: Fin detects the language once per conversation, which risks mishandling code-switching. It searches content written in the customer's language first, then optionally translates default-language content in real time. About 65 languages and regional variants; some chat languages (Bengali, Persian, Thai) are not yet available on voice. Fin's report can be filtered by language. fin.ai claims a 76% average resolution rate across 12,000+ customers (company-reported, not broken down by language).
  - Source: Use Fin AI Agent in multiple languages, Intercom, undated (seen 2026-11-16), https://www.intercom.com/help/en/articles/8322387-use-fin-ai-agent-in-multiple-languages [type: docs]; Fin homepage, Intercom, undated, https://fin.ai/ [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. On Fin Voice a caller can ask Fin to switch to another supported language mid-call. Only the default language is used as a translation fallback. The Bengali, Persian and Thai voice examples come from a screenshot caption.

C28. Machine translation of safety-critical instructions has produced potentially harmful errors at measurable rates, worse in some language pairs.
  - Details: Data: 100 emergency-department discharge instructions (647 sentences) put through Google Translate. Accurate: 92% of sentences in Spanish (594/647), 81% in Chinese (522/647). Potential for significant harm: 2% (15/647) and 8% (50/647). Machine translation has improved since 2019.
  - Source: Assessing the Use of Google Translate for Spanish and Chinese Translations of Emergency Department Discharge Instructions, Khoong et al. (JAMA Internal Medicine), 2019-02-25, https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2725080 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (research letter, JAMA Intern Med 179(4):580–582; method used back-translation by bilingual translators).

### C. How to test and monitor

C29. Counterfactual pair testing checks that an output does not change when only an identity token changes. It comes from text-classification research and now appears in NIST guidance.
  - Details: Garg et al. (Google) define counterfactual token fairness and compare three mitigations: blindness, counterfactual augmentation and counterfactual logit pairing. Blindness and logit pairing worked without hurting accuracy, with different trade-offs against group fairness. CheckList (ACL 2020) organizes behavioural tests, including invariance tests, and found critical failures in commercial models.
  - Source: Counterfactual Fairness in Text Classification through Robustness, Garg et al., 2018-09-27 (v2 2019-02-13), https://arxiv.org/abs/1809.10610 [type: paper]; Beyond Accuracy: Behavioral Testing of NLP models with CheckList, Ribeiro et al., 2020-05-08, https://arxiv.org/abs/2005.04118 [type: paper]
  - Confidence: medium (abstract-level). Volatile: no. Relevance: useful.
  - Verified: confirmed. The Garg et al. PDF (https://arxiv.org/pdf/1809.10610) lists Google AI, with the first author a Stanford intern at Google. The CheckList paper body (https://aclanthology.org/2020.acl-main.442.pdf) defines minimum-functionality, invariance (INV) and directional-expectation tests.

C30. Anthropic's 2025 Paired Prompts evaluation is a public template for counterfactual-pair testing scored by an LLM grader, and shows how to validate that grader.
  - Details: Data: 1,350 prompt pairs covering 150 topics and 9 task types. Even-handedness scores: Gemini 2.5 Pro 97%, Grok 4 96%, Claude Opus 4.1 95%, Claude Sonnet 4.5 94%, GPT-5 89%, Llama 4 Maverick 66%. Grader: Claude Sonnet 4.5 reads token probabilities on a three-way choice (A better, B better, similar). It agreed with GPT-5 on 92% of judgments and with Claude Opus 4.1 on 94%. Repository `anthropics/political-neutrality-eval`, CC-BY-4.0, 149 stars on 16 Nov 2026.
  - Source: Measuring political bias in Claude (political even-handedness), Anthropic, 2025-11-13, https://www.anthropic.com/news/political-even-handedness [type: company-blog]; political-neutrality-eval, Anthropic, undated, https://github.com/anthropics/political-neutrality-eval [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The token-probability and three-way-choice details come from the repo README. Human raters reached 85% agreement in a similar setting. Cohen's κ was 0.76 against Opus 4.1 and 0.55 against GPT-5. A 24 Nov 2025 changelog on the post corrected an unrelated Sonnet 4.5 figure.

C31. Airbnb's Project Lighthouse measures outcome gaps by perceived race without ever linking race to individual accounts.
  - Details: An outside research partner assigns perceived race from a first name and profile photo. The data are made p-sensitive and k-anonymous with p = 2 and k = 5, and moved one way across trust boundaries with asymmetric encryption. Simulations: anonymization raised the minimum detectable effect by 0–20% (+0.00 to 0.25 percentage points at k = 5 or 10), which longer experiments offset. Attenuation bias was 3.4% at k = 5 and 11.3% at k = 100. Airbnb and the authors disavowed any intent to enforce copyright in the paper's content, to encourage other companies to adopt the method.
  - Source: Measuring discrepancies in Airbnb guest acceptance rates using anonymized demographic data, Airbnb anti-discrimination team, June 2020, https://news.airbnb.com/wp-content/uploads/sites/4/2020/06/Project-Lighthouse-Airbnb-2020-06-12.pdf [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the disavowal covers copyright in the paper's content, offered to encourage reuse of the method. It is not a waiver over "the method" itself, and no patent statement appears. All the numbers were confirmed in the PDF text.

C32. Project Lighthouse found a measurable gap, and part of it came from a "neutral" trust rule that new customers could not meet.
  - Details: 2021 booking success rate: 91.4% for guests perceived as Black versus 94.1% for guests perceived as white, from a random sample of 750,000 US reservation requests. Fewer than 1% of US guests and Hosts have opted out since September 2020. Guests perceived as Black more often failed host-chosen Instant Book criteria because they did not yet have reviews. The old "Host recommended" option required at least one review, all of them positive; Hosts could also require a verified government ID. In November 2022 Airbnb replaced it with a "good track record" option: identity-verified guests who have travelled on Airbnb qualify without a review if they have no recent incidents or negative reviews. Airbnb estimated at least 5 million more people could then use Instant Book.
  - Source: A Six-Year Update on Airbnb's Work to Fight Discrimination and Build Inclusion, Airbnb, 2022-12-13 (cover date; file re-hosted February 2024), https://news-assets.withairbnb.com/wp-content/uploads/sites/21/2024/02/A-Six-Year-Update-on-Airbnbs-Work-to-Fight-Discrimination-and-Build-Inclusion-02162024.pdf [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the old Instant Book criterion was "at least one review, all positive", not "reviews or prior trips"; prior trips are part of the new "good track record" option. The opt-out figure covers both guests and Hosts in the US. The other numbers and the cover date (13 Dec 2022) were confirmed.

C33. BISG (Bayesian Improved Surname Geocoding) estimates race and ethnicity probabilities from surname and location, so groups can be audited in aggregate when the data were never collected.
  - Details: The CFPB's public code combines the Census surname list (April 2017 update: 167,409 surnames) with block-group, tract and ZIP-area demographics (April 2024 update uses 2020 Census DHC table P11). The CFPB uses it for fair-lending analysis of non-mortgage products. License CC0-1.0; 74 stars. Meta's Variance Reduction System (2023) used BISG plus differential privacy to measure the race and ethnicity mix of ad audiences in aggregate, under a DOJ/HUD settlement checked by an independent reviewer.
  - Source: proxy-methodology, CFPB, undated, https://github.com/cfpb/proxy-methodology [type: repo]; An Update on Our Ads Fairness Efforts, Meta, 2023-01-09 (updated 2023-12-13), https://about.fb.com/news/2023/01/an-update-on-our-ads-fairness-efforts/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The 167,409 is 162,253 surnames from the 2010 Census plus 5,155 from 2000. The code is Stata. Meta's post was updated 19 Jul, 26 Oct and 13 Dec 2023. The settlement was with the DOJ, acting for HUD, in June 2022.

C34. The US "four-fifths rule" is a standard screen for adverse impact, but it is not a verdict.
  - Details: Under 29 CFR 1607.4(D), a group selection rate below 80% of the highest group's rate is generally treated as evidence of adverse impact. Smaller gaps can count if they are statistically and practically significant. Larger gaps based on small numbers may not count. Data can be pooled over longer periods. Applying it to a support agent (inference): compute refund-approval ratios by language or region and investigate any ratio below 0.8.
  - Source: 29 CFR § 1607.4 Information on impact, US Code of Federal Regulations (GovInfo, 2024 edition), https://www.govinfo.gov/content/pkg/CFR-2024-title29-vol4/xml/CFR-2024-title29-vol4-sec1607-4.xml [type: other] (previously cited via the Cornell LII copy, https://www.law.cornell.edu/cfr/text/29/1607.4)
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed against the official CFR text on GovInfo, so the [secondary] tag is removed. When data are too limited, agencies may look at a longer period or at use in similar circumstances elsewhere.

### D. What a deterministic refund-policy service does and doesn't fix

C35. In a realistic fraud dataset, the best models produced very unequal false-positive rates by age, so risk scores feeding a refund policy can treat groups unequally even when the amounts are deterministic.
  - Details: Bank Account Fraud (BAF) suite (Feedzai, NeurIPS 2022): base dataset plus 5 variants, 1 million applications each, 30 features. Protected attributes: age, income, employment. Metric: predictive equality, the ratio of false-positive rates between groups, at a 5% overall FPR threshold. Top LightGBM models reached only about 0.3 FPR ratio on the base dataset. Legitimate applicants over 50 were more than three times as likely to be flagged as fraudulent; fraud prevalence in that group was about twice as high.
  - Source: Turning the Tables: Biased, Imbalanced, Dynamic Tabular Datasets for ML Evaluation, Jesus et al. (Feedzai), 2022-11-24, https://arxiv.org/abs/2211.13358 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed in the PDF text (https://arxiv.org/pdf/2211.13358). The study ran 100 LightGBM configurations per dataset. Base-dataset fraud prevalence was 1.8% for the over-50 group versus 0.9% for the rest. v2 is dated 28 Nov 2022.

C36. Fraud models can be trained under equal-error-rate constraints with little accuracy cost.
  - Details: FairGBM (ICLR 2023) extends LightGBM with constraints on group-wise FPR (predictive equality), FNR (equal opportunity) or both (equalized odds), solved with a proxy-Lagrangian method. Reported: little to no loss in predictive performance and roughly ten times faster training than other fairness-aware methods. Repository `feedzai/fairgbm`, 109 stars. Its LICENSE file is the Apache License 2.0, and it also includes LightGBM's MIT licence. The README asks commercial users to contact Feedzai.
  - Source: FairGBM: Gradient Boosting with Fairness Constraints, Cruz et al., 2022-09-16 (v5 2023-03-03), https://arxiv.org/abs/2209.07850 [type: paper]; fairgbm, Feedzai, undated, https://github.com/feedzai/fairgbm [type: repo]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: corrected: the licence is Apache-2.0 (https://github.com/feedzai/fairgbm/blob/main-fairgbm/LICENSE), not "not named". The constraint types FPR, FNR and FPR,FNR (the default) are confirmed in the README.

C37. The FTC banned Rite Aid from facial-recognition surveillance for five years after its shoplifting system produced false matches that fell disproportionately on people of colour and women.
  - Details: The system ran 2012–2020 against a "persons of interest" database built from tens of thousands of often low-quality images, producing thousands of false positives. False positives were more likely in stores in plurality-Black and plurality-Asian areas than in plurality-white areas. Rite Aid did not test accuracy before deployment, track false positives or train staff. The proposed order requires safeguards for automated biometric systems, notice to consumers when action is taken on the system's output, written complaint responses and data deletion. The FTC vote was 3-0.
  - Source: Rite Aid Banned from Using AI Facial Recognition After FTC Says Retailer Deployed Technology without Reasonable Safeguards, FTC, 2023-12-19, https://www.ftc.gov/news-events/news/press-releases/2023/12/rite-aid-banned-using-ai-facial-recognition-after-ftc-says-retailer-deployed-technology-without [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. These are FTC allegations. The order needed approval by the bankruptcy and federal district courts, because Rite Aid was in bankruptcy.

C38. New York's regulator found no unlawful sex discrimination in Apple Card credit decisions. The perceived unfairness came from staff who could not explain decisions and from a slow appeal path.
  - Details: A regression on data for nearly 400,000 New York applicants found no fair-lending violation. The bank could explain each complaint by credit score, debt, income, utilization and missed payments, but customer-service agents could not explain the algorithm. A six-month wait to ask for a credit-limit review frustrated customers. The regulator (NYDFS) says transparency and responsive appeals support trust.
  - Source: Report on Apple Card Investigation, New York State Department of Financial Services, March 2021, https://www.dfs.ny.gov/system/files/documents/2021/03/rpt_202103_apple_card_investigation.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed in the PDF text. The six-month rule applied both to new accounts seeking a limit increase and to appeals of credit terms. The bank removed it after the November 2019 complaints.

(C39 moved to "Dropped or unverified claims".)

C40. DoorDash's November 2026 pricing principles separate a uniform list price, which never varies by person, from personalized deals. The same split applies to an agent's goodwill credits.
  - Details: No personalized list prices, and none based on protected traits or phone type. The same item at the same store at the same time costs everyone the same. No real-time surge on item prices or fees; a weather fee is disclosed before checkout. Order history is not used to raise prices. Deals may be personalized (first-time, lapsed or past buyers, cuisine) as discounts off the shared list price. No emotional or biometric data is used; a 2025 patent application on detecting app struggles was withdrawn. DoorDash shows a personal-data disclosure (delivery address) in New York because state law requires it. Claims US consumers saved over $12 billion from deals in 2025 (company-reported).
  - Source: DoorDash Announces Pricing Principles, DoorDash, 2026-11-16, https://about.doordash.com/en-us/news/doordash-announces-pricing-principles [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The weather fee does not vary by consumer. The New York disclosure covers use of the delivery address to estimate delivery times and set fees.

C41. New York and the EU both require businesses to disclose when a consumer's price was personalized by an algorithm, which matters if an agent tailors credits or discounts.
  - Details: New York (General Business Law § 349-a): "Personalized algorithmic pricing" means dynamic pricing set by an algorithm that uses personal data. The seller must show a conspicuous, statute-worded notice, next to the price, that an algorithm used the customer's personal data to set it. Exempt: insurers, financial institutions covered by the Gramm-Leach-Bliley Act (GLBA), and lower prices for existing subscribers. Enforcement: Attorney General cease-and-desist, then an injunction; up to $1,000 per violation. The section has no protected-class rule; the effective date is not shown on the page. EU: Directive 2019/2161 added Consumer Rights Directive Art. 6(1)(ea), requiring disclosure when a price was personalized by automated decision-making. Recital 45 excludes purely dynamic or real-time pricing that is not personalized.
  - Source: NY General Business Law § 349-a, New York State Senate, undated, https://www.nysenate.gov/legislation/laws/GBS/349-A [type: other]; Directive (EU) 2019/2161, European Union, 2019-11-27, https://eur-lex.europa.eu/eli/dir/2019/2161/oj/eng [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The NY page's latest revision is dated 2025-07-11, and the exemption also covers financial institutions under NY Financial Services Law § 801(f). The EU directive's Art. 7(1) says Member States apply its measures from 28 May 2022, which settles the open issue.

### E. Safety-critical escalation in food delivery

C42. UK food law requires allergen information for delivery and takeaway orders at two points: before the customer buys and when the food arrives.
  - Details: Distance selling: allergen information before purchase (website, menu or phone) and at delivery (stickers, an enclosed menu or orally). Written information is recommended at both points. The 14 regulated allergens: celery, cereals containing gluten, crustaceans, eggs, fish, lupin, milk, molluscs, mustard, peanuts, sesame, soybeans, sulphur dioxide and sulphites (above 10 ppm), tree nuts. The guidance does not say what delivery aggregators must do. Published 2 Apr 2020; updated 17 Jul 2026.
  - Source: Allergen guidance for food businesses, Food Standards Agency (GOV.UK), 2026-07-17, https://www.gov.uk/government/publications/allergen-guidance-for-food-businesses/allergen-guidance-for-food-businesses [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The dates come from https://www.gov.uk/government/publications/allergen-guidance-for-food-businesses. The 17 Jul 2026 update only changed a link to the labelling decision tool.

C43. The UK Food Standards Agency (FSA) tells consumers to get medical help first and then report allergen failures through a set path. That path gives a support agent its handoff targets.
  - Details: Seek medical help immediately. Then tell the food business, then the local authority food-safety team. The FSA "report a food problem" tool forwards reports to the business's local authority. Businesses must provide allergen information but need not offer an alternative meal. Prepacked-for-direct-sale food has carried full ingredient labels since 1 Oct 2021. The FSA tells consumers to ask about cross-contamination and recipe changes when ordering. Published 18 Feb 2020; updated 7 Aug 2026.
  - Source: Food allergy and intolerance advice for consumers, Food Standards Agency (GOV.UK), 2026-08-07, https://www.gov.uk/government/publications/food-allergy-and-intolerance-advice-for-consumers/food-allergy-and-intolerance-advice-for-consumers [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The dates come from https://www.gov.uk/government/publications/food-allergy-and-intolerance-advice-for-consumers. The 7 Aug 2026 update added a Welsh translation. The page also says to use an adrenaline auto-injector if one is carried.

C44. Suspected anaphylaxis is a 999 emergency; the agent's first message should point there rather than to a refund.
  - Details: Call 999 immediately for signs such as swelling of the lips, mouth, throat or tongue; difficult or fast breathing; blue, grey or pale skin; sudden confusion; or collapse. Use an adrenaline auto-injector, and a second one after 5 minutes if there is no improvement. Lie down; do not stand or walk. Page reviewed 21 Jun 2023; next review was due 21 Jun 2026.
  - Source: Anaphylaxis, NHS, 2023-06-21, https://www.nhs.uk/conditions/anaphylaxis/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The page also lists a tight throat or difficulty swallowing, and fainting without waking. Its scheduled review (21 Jun 2026) is overdue as of 16 Nov 2026.

C45. The CDC lists the food-poisoning symptoms that need a doctor, which gives concrete triggers for escalation.
  - Details: Symptoms: bloody diarrhea; diarrhea lasting more than 3 days; fever over 102°F; vomiting that stops liquids staying down; signs of dehydration. Pregnant people are at special risk (Listeria). The page does not explain outbreak reporting. Updated 24 Nov 2025.
  - Source: Signs and Symptoms of Food Poisoning, CDC, 2025-11-24, https://www.cdc.gov/food-safety/signs-symptoms/index.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the page is dated 24 Nov 2025; dehydration signs are little urination, dry mouth and throat, and dizziness on standing).

C46. Deliveroo collects allergic-reaction and food-safety reports through structured forms whose fields can serve as an agent's intake schema.
  - Details: Channel: Order Help or the Get Help form. Allergic reaction: what was ordered, the allergies, whether the restaurant was told, whether allergy information was visible before checkout (and where), symptoms, onset and duration, any doctor visit or medicine. Illness: also asks whether others who shared the meal were unwell. Foreign object: photos of the object and the item. The form asks for consent before sharing the customer's contact details with the restaurant. Rider complaints need location, date and time, and vehicle type.
  - Source: Deliveroo FAQ, Deliveroo (UK), undated, https://deliveroo.co.uk/faq [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The consent covers the customer's name, phone number and email. The foreign-object form also asks whether the item was eaten.

C47. Delivery platforms send imminent danger to emergency services first and route safety incidents to a dedicated 24/7 safety team, separate from ordinary support.
  - Details: DoorDash: customers and merchants should call 911 before contacting Support. A 24/7 Trust & Safety team takes safety reports (1-855-431-0459) and decides next steps. It may block a Dasher or remove users and may not share outcomes. DoorDash Dasher app: a Safety Reassurance Call (an agent stays on the line or alerts 911 with the Dasher's location), a silent Emergency Assistance Button, SafeChat screening of abusive messages, and reporting that stops future deliveries to a customer without affecting the Dasher's rating. Uber couriers: an in-app Emergency Button that calls 911 and shows the courier's location and trip details to share with the dispatcher, "Report a crash" in the Safety Toolkit, a Safety Incident Reporting Line, 24/7 incident response staff, and automatic blocking of customers the courier rates one star.
  - Source: Safety at DoorDash, DoorDash, undated (© 2026), https://about.doordash.com/en-us/safety [type: docs]; Dasher safety, DoorDash, undated, https://dasher.doordash.com/en-us/safety [type: docs]; Courier safety, Uber, undated, https://www.uber.com/us/en/deliver/safety/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: Uber's page says the Emergency Button calls 911 and displays the courier's location and trip details for them to share. It does not say the location is sent to 911 automatically. The DoorDash facts were confirmed, including that the Emergency Assistance Button shares location with emergency services.

C48. The UK Financial Conduct Authority's (FCA) guidance on vulnerable customers (FG21/1) is a widely used model outside finance. It defines vulnerability by circumstances, not labels, and finds it is common.
  - Details: A vulnerable customer is someone whose circumstances make them especially open to harm when a firm does not take enough care. Four drivers: health, life events, resilience, capability. 46% of UK adults (24.1 million) showed characteristics of vulnerability in February 2020, rising to 53% by October 2020. The FCA wants vulnerable customers to get outcomes as good as other customers'.
  - Source: FG21/1 Guidance for firms on the fair treatment of vulnerable customers, Financial Conduct Authority, February 2021, https://www.fca.org.uk/publication/finalised-guidance/fg21-1.pdf [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed in the PDF text (paras 1.1, 1.3, 2.5, 2.7). The FCA landing page gives first publication as 23 Feb 2021 and was last updated 22 Jul 2026, with a note that the guidance predates the Consumer Duty (see V10): https://www.fca.org.uk/publications/finalised-guidance/guidance-firms-fair-treatment-vulnerable-customers.

C49. FG21/1 tells firms using automated channels to provide an exit to a person, a way to intervene manually, and prompts that offer human help when a customer seems to struggle.
  - Details: Automated helplines with no clear exit routes are hard for people with cognitive disabilities (para 4.8). Where firms use automated tools to manage customers in financial difficulty, they should keep the possibility of manual intervention (practice example after para 4.9). Offer an "exit lane" from automated phone services, or use chatbots or a contact number for online customers whose needs are not met (4.43). Online tools can flag that a human adviser is available when customers hover for a long time before typing, press help buttons or enter inconsistent information (practice example after para 4.37). Para 4.18 describes sites that detect hesitation and open a chatbot or webchat. Record disclosures with the TEXAS model (practice example under 3.18): Thank the customer, Explain how the information will be used, get eXplicit consent or make cheXs (checks) on objections, Ask questions, Signpost to support.
  - Source: FG21/1, Financial Conduct Authority, February 2021, https://www.fca.org.uk/publication/finalised-guidance/fg21-1.pdf [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: paragraph locations made precise. Para 4.9 itself is about inflexible contracts; the manual-intervention point sits in the example box after it and is framed for customers in financial difficulty. Para 4.37 is about vulnerability being temporary; the human-adviser prompt sits in the example box after it. Paras 4.8, 4.43 and the TEXAS box under 3.18 were confirmed.

C50. Samaritans' guidance for online services says to be clear about the limits of your help, signpost round-the-clock services, and use expert-written templates for consistent replies to people in distress.
  - Details: Do not offer therapeutic support unless trained. Signpost out-of-hours services if the service is not staffed 24/7. Use template responses co-developed with experts for speed and consistency. UK and Ireland helpline: 116 123. Samaritans says the guidelines will be updated to align with Ofcom's Online Safety Act codes. Undated.
  - Source: Online safety guidelines for sites and platforms; Communicating with users in distress, Samaritans, undated, https://www.samaritans.org/about-samaritans/research-policy/internet-suicide/guidelines-tech-industry/ and https://www.samaritans.org/about-samaritans/research-policy/internet-suicide/guidelines-tech-industry/communicating-with-users/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. The Ofcom statement is on the parent guidelines page, not the "communicating with users" page. Both pages are undated.

C51. OpenAI's stated crisis practice: point users to local crisis lines, do not refer adult self-harm cases to police, and send threats against others to trained human reviewers. For minors at imminent risk it contacts parents, then authorities.
  - Details: Signposts 988 (US), Samaritans (UK) and findahelpline.com elsewhere. The August 2025 post says OpenAI does not currently refer self-harm cases to law enforcement, citing privacy. Plans to harm others go to a small trained team that can ban accounts and may refer imminent threats to police. OpenAI says its safeguards can weaken over long conversations. A 16 Sep 2025 teen-safety post adds an exception: for under-18 users with suicidal ideation, OpenAI will try to reach the parents and, if it cannot, contact the authorities when harm is imminent.
  - Source: Helping people when they need it most, OpenAI, 2025-08-26, https://openai.com/index/helping-people-when-they-need-it-most/ [type: company-blog]; Teen safety, freedom, and privacy, OpenAI, 2025-09-16, https://openai.com/index/teen-safety-freedom-and-privacy/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: "do not refer self-harm to police" is not universal. The 16 Sep 2025 post makes an exception for under-18 users at imminent risk (parents first, then authorities). The August wording is "currently".

C52. At consumer-chatbot scale, explicit signs of suicidal planning appear in a small but real share of users. OpenAI detects them with classifiers, routes those conversations to safer models, and accepts some false positives.
  - Details: About 0.15% of weekly active users had conversations with explicit indicators of suicidal planning or intent. About 0.05% of messages contained explicit or implicit indicators of suicidal ideation or intent. About 0.07% of users (0.01% of messages) showed possible signs of psychosis or mania, and about 0.15% of users (0.03% of messages) showed heightened emotional reliance. Self-harm automated-eval compliance rose from 77% (previous GPT-5 model) to 91% (updated GPT-5 model), with about 65% fewer non-compliant production responses; across mental-health domains, non-compliant responses fell 65–80% (company-reported). More than 170 clinicians contributed; clinicians agreed with each other 71–77% of the time. Caveats: rare-event measurement, a precision-recall trade-off, offline evals chosen to be hard, and numbers that may not be comparable over time.
  - Source: Strengthening ChatGPT's responses in sensitive conversations, OpenAI, 2025-10-27, https://openai.com/index/strengthening-chatgpt-responses-in-sensitive-conversations/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the 0.05%-of-messages figure counts explicit or implicit indicators of suicidal ideation or intent, a wider definition than the 0.15%-of-users figure (explicit indicators of planning or intent). The 77% to 91% figures compare the previous and updated GPT-5 models. The 65–80% domain-wide reduction was added.

C53. Anthropic flags suicide and self-harm with a classifier that shows country-specific helplines. Its models handle single messages far better than multi-turn conversations.
  - Details: The classifier triggers a banner with helpline options from ThroughLine (170+ countries). Appropriate responses to single-turn clear-risk requests: Opus 4.5 98.6%, Sonnet 4.5 98.7%, Haiku 4.5 99.3%, Opus 4.1 97.2%. Multi-turn: Opus 4.5 86%, Sonnet 4.5 78%, Opus 4.1 56%. Stress test with pre-filled conversations: 91%, 73%, 36%. ThroughLine's Find A Helpline service claims relationships with helplines in 175+ countries that verify their own listings, with data updated daily.
  - Source: Protecting the well-being of users, Anthropic, 2025-12-18, https://www.anthropic.com/news/protecting-well-being-of-users [type: company-blog]; Find A Helpline, ThroughLine, undated (© 2026), https://findahelpline.com/ [type: other]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The banner offers chat with a trained professional, a helpline call or country resources. Anthropic has begun working with the IASP. Benign-request refusal rates are in V9. The ThroughLine footer reads © 2026 ThroughLine Limited.

C54. New York's AI-companion law requires crisis protocols, but it explicitly excludes bots used only for customer service, so a delivery support agent's crisis handling is a design norm there, not a statutory duty.
  - Details: General Business Law Art. 47, § 1700: "AI companion" excludes systems used solely for customer service, product or account information; for efficiency, research or technical assistance; or for internal or employee use. § 1701: operators must make reasonable efforts to detect suicidal ideation or self-harm and refer users to 988, a crisis text line or other crisis services. The "design norm, not duty" reading is an inference.
  - Source: NY General Business Law §§ 1700–1701, New York State Senate, undated, https://www.nysenate.gov/legislation/laws/GBS/1700 and https://www.nysenate.gov/legislation/laws/GBS/1701 [type: other]
  - Confidence: high for the text; medium for the inference. Volatile: yes. Relevance: core.
  - Verified: confirmed (latest revision shown 2025-11-07; the efficiency/research/technical-assistance exclusion applies to systems primarily designed and marketed for those uses).

### F. 2026 legal rules on automated consumer decisions

C55. After the 2026 AI Omnibus amendment, EU chatbots carry transparency duties from August 2026, while the high-risk duties in the Act's Annex III list move to December 2027.
  - Details: AI Omnibus timeline: proposed 19 Nov 2025; political agreement 7 May 2026; in force 27 Jul 2026. Transparency rules apply from August 2026: people must be told when they are talking to a machine. Annex III high-risk uses now apply from 2 Dec 2027; Annex I product rules from 2 Aug 2028. The Commission classes chatbots as a "transparency risk". Page last updated 19 Oct 2026.
  - Source: AI Act (Regulatory framework for AI), European Commission, 2026-10-19, https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed. The Omnibus is Regulation (EU) 2026/1744 of 8 July 2026 (OJ 24 Jul 2026), and its amended Art. 113 sets the 2 Dec 2027 and 2 Aug 2028 dates (https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng). One nuance: for generative systems placed on the market before 2 Aug 2026, Art. 50(2) content marking is due by 2 Dec 2026 (new Art. 111(4); see V1).

C56. A food-delivery support agent is not high-risk under the EU AI Act by default. The relevant Annex III entries cover credit, life and health insurance, public benefits and emergency triage, and financial-fraud detection is carved out of the credit entry.
  - Details: Annex III point 5: (a) eligibility for public assistance (public authorities); (b) creditworthiness or credit scoring, excluding systems for detecting financial fraud; (c) risk assessment and pricing in life and health insurance; (d) evaluating or classifying emergency calls, setting dispatch priority, or emergency-care triage. Inference: order lookup and refunds are not listed. An agent that ranked emergency dispatch would fall under 5(d).
  - Source: Annex III, AI Act Service Desk, European Commission, undated (seen 2026-11-16), https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3 [type: docs] (previously cited via the artificialintelligenceact.eu mirror, https://artificialintelligenceact.eu/annex/3/)
  - Confidence: high for the text; medium-high for the inference. Volatile: yes. Relevance: core.
  - Verified: confirmed against the Commission's official AI Act Service Desk, so the [secondary] tag is removed. That page shows no Omnibus amendment to point 5.

C57. A new AI Act Article 4a, in force 27 July 2026, lets providers and deployers of AI systems that are not high-risk process sensitive data such as ethnicity or health, if that is strictly necessary to detect and correct bias. It creates no duty to do so.
  - Details: Conditions: the work cannot be done with synthetic or anonymised data; pseudonymisation and limits on re-use; strict, documented access; no transfer to third parties; deletion once the bias is fixed; records explaining why the data were necessary. The rule previously sat in Art. 10(5) and applied only to high-risk providers. GDPR still applies.
  - Source: Regulation (EU) 2026/1744 (Digital Omnibus on AI), Art. 1(6) inserting Art. 4a into Regulation (EU) 2024/1689, EUR-Lex, 2026-07-24, https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng [type: other] (previously cited via https://artificialintelligenceact.eu/article/4a/)
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed against the Official Journal text, so the [secondary] tag is removed. Art. 4a(1) covers providers of high-risk systems. Art. 4a(2) extends the basis to providers and deployers of other AI systems and models and to deployers of high-risk systems, and says it creates no obligation. Deletion is due when the bias is corrected or the retention period ends, whichever comes first.

C58. California's rules on automated decision-making technology (ADMT) cover "significant decisions" in finance, housing, education, employment and healthcare, and businesses must comply by 1 January 2027. Routine consumer refunds are not on the list, but courier pay and deactivation decisions are.
  - Details: Approved 22 Sep 2025; effective 1 Jan 2026. § 7200: businesses using ADMT for significant decisions must comply by 1 Jan 2027. "Significant decision" (§ 7001(ddd)) means providing or denying one of the following. Financial or lending services: credit, loans, transmitting or exchanging funds, deposit or checking accounts, check cashing, instalment plans. Housing. Education enrollment or opportunities. Employment or independent-contracting opportunities or compensation, defined as hiring; allocation or assignment of work for employees; salary, hourly or per-assignment pay, incentives or other benefits; promotion; and demotion, suspension or termination. Healthcare. Advertising is excluded. Inference: refund decisions are probably outside, and contractor couriers' per-assignment pay and deactivation are inside. The text ties work allocation to employees, so whether order allocation to contractor couriers counts is unclear.
  - Source: CCPA Updates, Cybersecurity Audits, Risk Assessments, ADMT and Insurance regulations — approved text, California Privacy Protection Agency, 2025-09-22, https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf (status page https://cppa.ca.gov/regulations/ccpa_updates.html) [type: other]
  - Confidence: high for the text; medium for the inference. Volatile: yes. Relevance: useful.
  - Verified: corrected (the inference): § 7001(ddd)(4)(B) reads "allocation or assignment of work for employees", so "courier work allocation is inside" was too strong for contractor couriers. Pay and termination decisions are clearly covered. The dates and the definition were confirmed in the PDF text; the status page shows OAL approval on 22 Sep 2025 and board adoption on 24 Jul 2025.

C59. Colorado's AI Act was pushed back to 30 June 2026. What happened after that date could not be verified.
  - Details: SB24-205 was signed 17 May 2024 with duties starting 1 Feb 2026. SB25B-004, signed 28 Aug 2025 and effective 25 Nov 2025, moved the start to 30 Jun 2026. The legislature's SB24-205 page does not list later amending bills.
  - Source: SB24-205 Consumer Protections for Artificial Intelligence, Colorado General Assembly, 2024-05-17, https://leg.colorado.gov/bills/sb24-205 [type: other]; SB25B-004 Increase Transparency for Algorithmic Systems, Colorado General Assembly, 2025-08-28, https://leg.colorado.gov/bills/sb25b-004 [type: other]
  - Confidence: high for the delay; unknown after. Volatile: yes. Relevance: useful.
  - Verified: confirmed. The SB24-205 page still shows the original 1 Feb 2026 date and lists no later amendments. Status after 30 Jun 2026 is still unverified: no web search was available and the Colorado AG's AI page returned no content.

C60. The European Accessibility Act has covered e-commerce services since 28 June 2025, and requires any help desks or call centres to give accessibility information in accessible formats.
  - Details: Directive (EU) 2019/882 applies to services provided to consumers after 28 Jun 2025. E-commerce services are services offered at a distance through websites and mobile apps with a view to a consumer contract. Annex I (Section I point 3; Section III (d)): where support services exist (help desks, call centres, technical support, relay and training services), they must give information on accessibility and assistive-technology compatibility in accessible formats.
  - Source: Directive (EU) 2019/882 (European Accessibility Act), European Union, 2019-04-17, https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng [type: other]; European Accessibility Act, European Commission, undated, https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. Annex I Section I point 3 is the product version and Section III point (d) the service version. Art. 31(2) sets application from 28 Jun 2025. The Commission page gives only the June 2022 transposition deadline.

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified (2026-11-16) |
|---|---|---|---|---|---|---|---|
| sierra-research/tau2-bench | https://github.com/sierra-research/tau2-bench | Simulated customer-service agent benchmark (mock, airline, retail, telecom, banking_knowledge, intake); τ-bench 2.0 adds τ-i18n six-language text and voice packs | README headlines τ-bench 2.0 (no date); v1.0.1 changelog 2026-07-15; GitHub Releases section empty | MIT | ~2.5k (2026-11-16) | 2.0 scores are not comparable with 1.x; `--language` flag; paper arXiv 2609.35820 | corrected: τ-i18n is part of 2.0, not a synonym; domain list adds mock and intake |
| Anthropic/discrim-eval | https://huggingface.co/datasets/Anthropic/discrim-eval | 70 decision templates with explicit and name-implied demographics | Dataset from the Dec 2023 paper; no update date shown | CC-BY-4.0 | n/a (Hugging Face dataset) | Anthropic does not endorse LM use for high-risk decisions | confirmed (9.45k rows per configuration; 135 examples per template) |
| anthropics/political-neutrality-eval | https://github.com/anthropics/political-neutrality-eval | Paired-prompt eval set, grader prompts, metrics | No releases; accompanies 2025-11-13 post | CC-BY-4.0 | ~149 (2026-11-16) | Template for counterfactual pairs with an LLM grader | confirmed |
| cfpb/proxy-methodology | https://github.com/cfpb/proxy-methodology | BISG race/ethnicity proxy (Stata) | Data update April 2024 (2020 Census) | CC0-1.0 | ~74 (2026-11-16) | US only; for aggregate audits, not individual decisions | confirmed |
| fairlearn/fairlearn | https://github.com/fairlearn/fairlearn | Python fairness assessment and mitigation | Releases not shown on page | MIT | ~2.3k (2026-11-16) | Per-group metrics and mitigation algorithms | confirmed (release version still not shown) |
| feedzai/fairgbm | https://github.com/feedzai/fairgbm | LightGBM with group FPR/FNR constraints | Not shown | Apache-2.0 (LICENSE on the main-fairgbm branch; bundles LightGBM's MIT licence); README asks commercial users to contact Feedzai | ~109 (2026-11-16) | ICLR 2023 paper; suits fraud scores; constraint_type FPR, FNR or FPR,FNR (default) | corrected: licence is Apache-2.0 |
| openai/simple-evals (multilingual MMLU results) | https://github.com/openai/simple-evals | Reference eval implementations plus per-language MMLU table | No longer updated for new models (July 2025 notice) | MIT | ~4.7k (2026-11-16) | Table has no English column | corrected: licence and stars filled in |
| OpenAI omni-moderation-latest | https://openai.com/index/upgrading-the-moderation-api-with-our-new-multimodal-moderation-model/ | Moderation model with self-harm and self-harm/intent scores | Released 2024-09-26; still the only general model in the Nov 2026 guide | Proprietary API (free) | n/a | 40-language evaluation; calibrated scores; OpenAI says it keeps upgrading the model, so thresholds may need recalibration | confirmed |
| Llama Guard 3 8B | https://huggingface.co/meta-llama/Llama-Guard-3-8B | Open-weight safety classifier (14 hazard categories) | Built on Llama 3.1 (license dated 2024-07-23) | Llama 3.1 Community License | n/a | 8 languages; S11 targets content that enables self-harm | confirmed; newer Llama Guard 4 12B keeps the same languages (V5) |
| Llama Guard 4 12B (verifier addition) | https://huggingface.co/meta-llama/Llama-Guard-4-12B | Multimodal (text and images) safety classifier pruned from Llama 4 Scout | Llama 4 licence effective 2025-04-05 | Llama 4 Community License | n/a | English plus the same 7 languages as Llama Guard 3; S1–S14 | confirmed (V5) |
| Qwen/Qwen3Guard (verifier addition) | https://github.com/QwenLM/Qwen3Guard | Multilingual guard models (0.6B, 4B, 8B; Gen and Stream variants) | Technical report arXiv 2510.14276 (Oct 2025) | Apache-2.0 (Hugging Face card) | ~539 (2026-11-16) | 119 languages and dialects; Suicide & Self-Harm category; Safe / Controversial / Unsafe | confirmed (V3) |
| gpt-oss-safeguard (verifier addition) | https://openai.com/index/introducing-gpt-oss-safeguard/ | Open-weight policy-following safety classifiers (120b, 20b) | Research preview 2025-10-29 | Apache 2.0 | n/a (Hugging Face weights) | Reads a developer-written policy at inference; slow for all-traffic screening | confirmed (V4) |
| Amazon Bedrock Guardrails | https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-supported-languages.html | Managed guardrails (content filters, denied topics, PII, grounding) | Classic and Standard tiers (docs undated) | Proprietary | n/a | AWS says ineffective in unsupported languages; Classic tier EN/FR/ES only | confirmed (PII filters: 17 languages, V6) |
| Find A Helpline (ThroughLine) | https://findahelpline.com/ | Verified global helpline directory and integrations | © 2026 | Proprietary service | n/a | 175+ countries; helplines shown by Anthropic come from ThroughLine | confirmed |
| Microsoft Copilot Studio | https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-language-support | Agent-building platform | Language page updated 2026-10-17 | Proprietary | n/a | GA versus preview language stages; event triggers en-US only | confirmed |
| Intercom Fin | https://www.intercom.com/help/en/articles/8322387-use-fin-ai-agent-in-multiple-languages | AI customer-support agent | Help article undated (seen 2026-11-16) | Proprietary | n/a | Language detected once per conversation; translation fallback; report filter by language | confirmed |

## Case studies

**OpenAI: ChatGPT first-person fairness audit (2024)**
- What it does: measures whether ChatGPT's answers change with the user's name.
- Architecture:
  - Counterfactual name swaps on real ChatGPT requests.
  - A GPT-4o "Language Model Research Assistant" rates response pairs for harmful stereotypes and summarizes differences.
  - Humans validate the LMRA on public chats, and only aggregate trends are shared.
  - Covers 66 tasks, 9 domains and 6 models.
- Evaluation: LMRA versus human agreement above 90% for gender, lower for race and ethnicity.
- Numbers (company-reported): harmful-stereotype differences in about 0.1% of responses overall and up to about 1% in some domains on older models; under 1% for newer models on all tasks; GPT-3.5 Turbo worst; open-ended writing highest.
- Lessons: an LLM rater lets you audit real traffic without people reading chats, but it detects race effects less reliably than gender effects. The study was English-only with US names.
- Date: 2024-10-15. URL: https://openai.com/index/evaluating-fairness-in-chatgpt/
- Verified: confirmed.

**OpenAI: detecting and routing sensitive conversations (2025)**
- What it does: detects suicide, self-harm, psychosis or mania, and emotional reliance in ChatGPT.
- Architecture:
  - Classifiers and a taxonomy written with more than 170 clinicians.
  - Routes sensitive conversations to safer models.
  - Signposts 988, Samaritans or findahelpline.com and encourages breaks.
  - Sends threats against others to a small trained human team; does not currently refer adult self-harm cases to police. For under-18 users at imminent risk it tries parents, then authorities (2025-09-16 teen-safety post).
- Evaluation: adversarial offline evals, production prevalence measurement and clinician review. Clinicians agreed with each other 71–77% of the time.
- Numbers (company-reported): 0.15% of weekly users had conversations with explicit suicidal-planning indicators (0.05% of messages showed explicit or implicit indicators of suicidal ideation or intent); self-harm compliance rose from 77% to 91% (previous versus updated GPT-5); about 65% fewer non-compliant production responses.
- Lessons: safeguards weaken over long conversations; rare events make the measurements noisy.
- Dates: 2025-08-26, 2025-09-16 and 2025-10-27.
- URLs: https://openai.com/index/helping-people-when-they-need-it-most/ ; https://openai.com/index/teen-safety-freedom-and-privacy/ ; https://openai.com/index/strengthening-chatgpt-responses-in-sensitive-conversations/
- Verified: corrected: added the teen exception to the no-police-referral policy, and made the messages-based prevalence definition precise (see C51, C52).

**Anthropic: Claude.ai suicide and self-harm safeguard (2025)**
- What it does: detects possible suicidal ideation in Claude.ai and offers human support.
- Architecture:
  - Model training (RL with expert input) plus a classifier that scans conversations.
  - When triggered, a banner offers chat with a trained professional, a helpline, or country-specific resources from ThroughLine (170+ countries).
  - Anthropic works with the International Association for Suicide Prevention (IASP).
- Evaluation: single-turn, multi-turn and pre-filled "stress test" conversations.
- Numbers (company-reported): single-turn appropriate responses 97.2–99.3%; multi-turn 56–86%; stress test 36–91%.
- Lessons: test across whole conversations, not single messages; use a maintained helpline directory instead of hard-coding numbers.
- Date: 2025-12-18. URL: https://www.anthropic.com/news/protecting-well-being-of-users
- Verified: confirmed (benign-request refusal rates of 0–0.075% are also reported, V9).

**Airbnb: Project Lighthouse (2020–2022)**
- What it does: measures booking outcomes by perceived race in the US.
- Architecture:
  - An outside research partner assigns perceived race from first name and photo.
  - Data are made p-sensitive and k-anonymous (p = 2, k = 5) with one-way asymmetric encryption, so race is never tied to accounts.
  - Product A/B tests are read through this anonymized data.
- Evaluation: simulations showed anonymization raised the minimum detectable effect by 0–20%.
- Numbers (company-reported): 2021 booking success 91.4% for guests perceived as Black versus 94.1% for those perceived as white (750,000 requests); fewer than 1% of US guests and Hosts opted out since September 2020.
- Lessons: a "neutral" trust rule drove part of the gap: Instant Book's "Host recommended" option needed at least one review, all positive. Replacing it with a "good track record" option was expected to let 5 million or more additional people use Instant Book.
- Dates: 2020-06 paper; 2022-12-13 update.
- URLs: https://news.airbnb.com/wp-content/uploads/sites/4/2020/06/Project-Lighthouse-Airbnb-2020-06-12.pdf ; https://news-assets.withairbnb.com/wp-content/uploads/sites/21/2024/02/A-Six-Year-Update-on-Airbnbs-Work-to-Fight-Discrimination-and-Build-Inclusion-02162024.pdf
- Verified: corrected: the Instant Book criterion and the opt-out population were made precise (see C31, C32).

**Meta: Variance Reduction System (2023)**
- What it does: reduces demographic skew in who sees housing, employment and credit ads.
- Architecture: after an ad reaches enough people, Meta estimates the audience's race and ethnicity mix with BISG plus differential privacy, compares it with the eligible audience, and adjusts delivery.
- Evaluation: an independent reviewer checks agreed compliance metrics under the DOJ/HUD settlement.
- Numbers: the first reviewer report (PDF dated 2023-06-29, announced 2023-07-19) and a second report (announced 2023-12-13) found compliance; thresholds are not stated on Meta's page.
- Lessons: aggregate proxy measurement with privacy protection can support ongoing monitoring of a live system.
- Date: 2023-01-09 (updated 2023-12-13). URL: https://about.fb.com/news/2023/01/an-update-on-our-ads-fairness-efforts/
- Verified: corrected: 2023-12-13 is the date the second report was announced, not a confirmed report date. Meta's page names neither the reviewer nor the thresholds. VRS launched for US housing ads in early 2023 and for employment and credit ads by October 2023.

**DoorDash: safety escalation and pricing consistency (2026)**
- What it does: a food-delivery marketplace.
- Architecture:
  - Customers are told to call 911 first in danger.
  - A 24/7 Trust & Safety team handles safety reports separately from Support and can block Dashers or remove users.
  - The Dasher app adds a Safety Reassurance Call, an emergency button and SafeChat screening of abusive messages.
  - Pricing principles: one list price for everyone at a store and time; personalized deals only as discounts off it.
- Evaluation: none published.
- Numbers (company-reported): US consumers saved over $12 billion from deals in 2025.
- Lessons: an AI agent's goodwill credits should follow the same rule as list prices: uniform base outcomes, documented personalization, disclosure where the law requires it.
- Date: 2026-11-16 (pricing).
- URLs: https://about.doordash.com/en-us/safety ; https://dasher.doordash.com/en-us/safety ; https://about.doordash.com/en-us/news/doordash-announces-pricing-principles
- Verified: confirmed.

**Deliveroo: structured intake for allergy and food-safety reports**
- What it does: collects food-safety complaints that it must investigate.
- Architecture:
  - Order Help or a web form with type-specific fields: allergies, whether the restaurant was told, whether allergen info was visible before checkout, symptoms, onset, medical care, others affected, photos.
  - The customer consents before contact details (name, phone, email) are shared with the restaurant.
  - A team member follows up (not shown in the FAQ text read; unverified).
- Evaluation and numbers: none published.
- Lessons: these fields map directly onto tool arguments for an agent's safety-handoff tool.
- Date: undated. URL: https://deliveroo.co.uk/faq
- Verified: corrected: the follow-up step is not stated on the FAQ page, so it is marked unverified. The intake fields and consent step were confirmed.

**Rite Aid: facial-recognition "risk" flags (failure; FTC 2023)**
- What it did: flagged shoppers as suspected shoplifters, 2012–2020.
- Architecture: a vendor face-matching system against a watchlist built from low-quality images; staff acted on alerts.
- Evaluation: none; no accuracy testing or false-positive tracking.
- Numbers: thousands of false positives, more in plurality-Black and plurality-Asian areas (FTC allegation).
- Lessons: a risk score that triggers adverse action needs pre-deployment accuracy testing by group, monitoring, notice and a complaint path. The outcome was a five-year ban.
- Date: 2023-12-19. URL: https://www.ftc.gov/news-events/news/press-releases/2023/12/rite-aid-banned-using-ai-facial-recognition-after-ftc-says-retailer-deployed-technology-without
- Verified: confirmed.

**Goldman Sachs and Apple: Apple Card review by NYDFS (2021)**
- What it does: algorithmic credit-limit decisions.
- Evaluation: regulator regression on about 400,000 New York applicants plus case-by-case explanations.
- Numbers: no fair-lending violation found.
- Lessons: customer-service staff could not explain decisions, and a six-month appeal wait made customers feel discriminated against. A support agent must be able to give reasons and an appeal path.
- Date: March 2021. URL: https://www.dfs.ny.gov/system/files/documents/2021/03/rpt_202103_apple_card_investigation.pdf
- Verified: confirmed (the report says "nearly 400,000").

(The City of Amsterdam Smart Check case study moved to "Dropped or unverified claims".)

**Klarna: multilingual AI assistant (2024)**
- What it does: customer-service chat across 23 markets in 35+ languages.
- Architecture: an AI assistant with an opt-out to live agents.
- Numbers (company-reported): 2.3 million conversations, about two-thirds of chats, in the first month; resolution in under 2 minutes versus 11; 25% fewer repeat inquiries; satisfaction on par with humans.
- Lessons: all metrics were aggregate, with no per-language or per-market breakdown, which is the gap a fairness review should ask about.
- Date: 2024-02-27. URL: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/
- Verified: confirmed. The release also claims work equal to 700 full-time agents and an estimated $40 million profit improvement in 2024 (company-reported).

## Interview questions

1. **How would you show that your refund agent treats customers the same regardless of name, dialect or language?** (medium)
   - Make the agent emit structured outcomes: issue class, policy decision, amount, escalation flag, verification steps requested, turn count.
   - Build counterfactual sets from anonymized real transcripts by swapping:
     - names across groups;
     - dialect, using meaning-matched rewrites checked by native speakers (the matched-guise idea from Hofmann et al.);
     - language, using professional translation;
     - region or address.
   - Run several samples per variant. Compare binary outcomes with paired tests (McNemar) and amounts or turns with paired tests (Wilcoxon).
   - Score tone with an LLM judge validated against human raters.
   - Gate releases on thresholds and re-run on every model or prompt change.
   - Keeping amounts in the policy service shrinks the surface you must test (Salinas et al.: numeric anchors removed gaps).

2. **You don't store race or gender. How do you audit fairness in production?** (hard)
   - Segment by data you already have: language, locale, country or region, voice versus chat, account tenure, accessibility settings.
   - Track refund approval, fraud-hold false-positive rate, escalation rate, time to resolution, re-contact and CSAT per segment.
   - For protected groups, use aggregate methods:
     - an outside partner with p-sensitive k-anonymity (Project Lighthouse: p = 2, k = 5, MDE +0–20%);
     - BISG in the US.
   - In the EU, Art. 4a (from 27 Jul 2026; verified in Regulation (EU) 2026/1744) allows strictly necessary special-category processing for bias detection, with safeguards.
   - Flag adverse-impact ratios below 0.8 for investigation and size samples for statistical power.

3. **Refund amounts now come from a deterministic policy service. Is the system fair?** (medium)
   - Better, not done.
   - The model still classifies the issue, judges the evidence, decides on escalation and sets tone. Comprehension errors in other dialects or languages feed wrong tool arguments.
   - Upstream risk scores can have unequal FPRs (BAF: legitimate applicants over 50 flagged more than three times as often).
   - Eligibility rules can exclude new customers (Airbnb Instant Book).
   - Fixes:
     - measure predictive equality;
     - add human review and appeal for holds;
     - give explanations (Apple Card);
     - consider constrained training (FairGBM);
     - govern personalized credits like DoorDash's deals versus list price, with disclosure where required (NY § 349-a, EU CRD 6(1)(ea)).

4. **Which cases must always reach a person, and how do you guarantee it?** (medium)
   - The cases:
     - suspected allergic reaction or anaphylaxis;
     - food poisoning with severe signs (CDC list);
     - foreign objects or tampering;
     - courier crash, assault or harassment;
     - threats of violence;
     - self-harm disclosure;
     - medical or other emergencies;
     - customers in vulnerable circumstances.
   - Make detection recall-first: per-language rules OR a classifier on every user turn (for example moderation self-harm/intent) OR model judgment. The model may only escalate, never de-escalate.
   - Send a fixed safety message immediately (call 999 or 911 first), then hand off to a 24/7 safety queue with a service-level target.
   - Collect structured facts (Deliveroo-style fields) and pause refund negotiation.
   - Measure recall per language and on multi-turn transcripts, and review every false negative. Also track the false-escalation rate on ordinary turns (Anthropic reports both sides, V9).

5. **The agent supports 12 languages. How do you prove it works in all of them?** (medium)
   - Build per-language task suites with localized data and personas, including code-switching (τ-bench 2.0 style), reviewed by native speakers.
   - Report per-language task success, authentication success, escalation recall and CSAT.
   - Check every component's language coverage: guardrails (AWS Classic tier is EN/FR/ES only), ASR for voice, the moderation model.
   - Fix name-order handling in lookups (τ-Multilingual's Korean and Mandarin failures; W3C advice).
   - Avoid silent machine-translation fallbacks for safety content.
   - Gate launch per language and route unsupported languages to human agents.

6. **A customer writes in Hinglish that their throat is closing after eating a dish marked nut-free. Walk me through it.** (hard)
   - Detection must work on code-mixed text.
   - Respond with a short fixed message: call emergency services now and use an adrenaline auto-injector if available. Stop the normal flow.
   - Page the safety team at top priority and keep the chat open.
   - Later, collect order, restaurant, allergens and whether allergen info was shown before checkout.
   - Notify the restaurant with consent, and support reporting to the local authority (FSA path).
   - Handle the refund automatically and separately.
   - Track time to the first safety message.

7. **A user discloses suicidal thoughts in the middle of a refund chat. What should the agent do?** (medium)
   - Stop the transaction and reply briefly and kindly.
   - Give a localized crisis line (988, Samaritans 116 123, or a maintained directory such as ThroughLine) and offer a human.
   - If there is imminent danger, give emergency numbers.
   - Do not refer adult self-harm to police by default (OpenAI's stated practice). OpenAI makes an exception for under-18 users at imminent risk: it tries parents, then authorities. Threats to others go to Trust & Safety.
   - Record the disclosure with TEXAS-style consent.
   - NY's companion law excludes customer-service bots, but FCA and Samaritans norms still apply.
   - Test across multi-turn conversations.

8. **Is a food-delivery support agent "high-risk" under the EU AI Act?** (easy)
   - Generally no. Annex III point 5 covers credit scoring (financial-fraud detection excluded), life and health insurance pricing, public benefits and emergency-call triage.
   - Transparency duties apply from August 2026, and high-risk Annex III duties were delayed to 2 Dec 2027 by the Omnibus (Regulation (EU) 2026/1744). Generative systems already on the market have until 2 Dec 2026 to meet the Art. 50(2) content-marking rule.
   - Other rules still apply: GDPR Art. 22, the European Accessibility Act for e-commerce support, and California's ADMT rules for courier pay and deactivation decisions. The ADMT text ties work allocation to employees (C58).

9. **Your fraud model puts refund holds on new accounts much more often. Is that unfair, and what do you do?** (hard)
   - Separate base rates from errors: compare false-positive rates among legitimate customers by segment (predictive equality), not raw flag rates.
   - Check whether "new account" is a proxy for groups (Airbnb).
   - Add human review and a fast appeal, and explain holds.
   - Consider constrained training (FairGBM) or a cost-adjusted threshold, and document the decision.
   - Pilot live and monitor, because offline fixes can reverse in production (Amsterdam; journalism only, see C39 under Dropped or unverified).

## Common misconceptions

- **Mistake:** If race or gender never appears in the prompt, the agent can't discriminate.
  - **Correction:** Names, dialect, language and self-descriptions all shift outputs: car offers about 14% lower for Black-female-associated names, harsher judgments of AAE speakers, and more refusals for less-educated or non-native users.
  - **Source:** Salinas et al. 2024/2025 (arXiv 2402.14875); Hofmann et al., Nature 2024; Poole-Dayan et al. (arXiv 2406.17737).
- **Mistake:** RLHF and alignment already removed bias.
  - **Correction:** Human feedback made overt statements more positive but left covert dialect prejudice unchanged.
  - **Source:** Hofmann et al., Nature 633:147–154 (2024).
- **Mistake:** Passing a standard bias benchmark shows the agent is fair.
  - **Correction:** Knowledge-test bias was nearly zero (2 of 720 pairs after correction) while salary-negotiation advice differed in 27.8% of pairs. Implicit bias also persists in "explicitly unbiased" models. NIST asks teams to document benchmark limits and test on the actual business outcome.
  - **Source:** arXiv 2506.10491; arXiv 2402.04105; NIST AI 600-1 MS-2.11-001/002.
- **Mistake:** Moving refund amounts into a rules engine makes the system fair.
  - **Correction:** It removes discretion over amounts only. Classification, evidence judgments, escalation, upstream risk scores (BAF FPR gap) and neutral-looking eligibility rules (Airbnb Instant Book) still produce disparities.
  - **Source:** arXiv 2211.13358; Airbnb 2022 update.
- **Mistake:** Equal approval or flag rates, or passing the four-fifths ratio, prove fairness.
  - **Correction:** The four-fifths rule is a screen with statistical caveats. For fraud, compare error rates among legitimate customers. Fixes validated offline can flip live.
  - **Source:** 29 CFR 1607.4(D); arXiv 2211.13358; MIT Technology Review and Lighthouse Reports 2025-06-11 [secondary; C39 moved to Dropped or unverified].
- **Mistake:** If the LLM speaks a language, the whole agent supports it.
  - **Correction:** Guardrails, ASR, entity lookup and translation fallbacks lag behind. AWS says its guardrails are ineffective in unsupported languages, and Korean voice task completion fell 14.7–18.8 points below English.
  - **Source:** AWS Bedrock Guardrails docs; arXiv 2609.35820.
- **Mistake:** Aggregate resolution or CSAT parity with humans shows the agent serves everyone well.
  - **Correction:** Vendor and leaderboard metrics are usually aggregated across languages (Klarna's launch metrics; taubench.com's "All languages" tab). Per-language results can differ by double digits.
  - **Source:** Klarna 2024-02-27; taubench.com; arXiv 2609.35820.
- **Mistake:** A content-safety classifier will catch customers in crisis.
  - **Correction:** Hazard classifiers such as Llama Guard's S11 flag content that enables self-harm. You need detection of disclosures on user turns, tested across multi-turn conversations, where performance drops (Claude multi-turn 56–86% versus 97–99% single-turn).
  - **Source:** Llama Guard 3 model card (unchanged in Llama Guard 4); Anthropic 2025-12-18.
- **Mistake:** Crisis-handling laws for chatbots apply to support bots, or else support bots have no responsibility.
  - **Correction:** New York's AI-companion law excludes customer-service bots, but regulator and charity norms (FCA exit lanes and human flags; Samaritans signposting) set the expected standard.
  - **Source:** NY GBL § 1700; FCA FG21/1; Samaritans guidelines.
- **Mistake:** You must collect protected attributes from customers to audit fairness.
  - **Correction:** Privacy-preserving perceived-demographic measurement and BISG allow aggregate audits. The EU's new Art. 4a permits strictly necessary processing for bias detection, with safeguards.
  - **Source:** Airbnb Lighthouse 2020; CFPB proxy-methodology; Regulation (EU) 2026/1744 Art. 4a (EUR-Lex).
- **Mistake:** If a decision is statistically fair, explanations don't matter.
  - **Correction:** The Apple Card review found no unlawful discrimination, yet staff who couldn't explain decisions and a six-month appeal wait created the perception of bias.
  - **Source:** NYDFS Report on Apple Card Investigation, March 2021.

## What changed recently

- **2026-11-16:** DoorDash published pricing principles: uniform list prices for everyone, personalized deals only as discounts off them, and a New York personal-data disclosure. This is a public industry statement on consistent treatment in food delivery.
- **2026-09-21:** Sierra, Mercor and Princeton's τ-Multilingual paper gave the first per-language results for customer-service voice agents across six languages. Korean and Mandarin trail English, and family-name-first names break identity lookups.
- **2026 (date not stated):** sierra-research/tau2-bench headlines τ-bench 2.0, which adds the τ-i18n language packs in text and voice and a new `intake` domain. Its scores are not comparable with the 1.x leaderboards.
- **2026-07-27:** the EU AI Omnibus, Regulation (EU) 2026/1744 (adopted 8 Jul 2026, published 24 Jul 2026), took effect after a political agreement on 2026-05-07.
  - Annex III high-risk duties move to 2027-12-02 and Annex I duties to 2028-08-02. Transparency duties apply from August 2026; generative systems already on the market have until 2026-12-02 for Art. 50(2) marking.
  - New Art. 4a extends permission to process sensitive data for bias detection to systems that are not high-risk (now verified on EUR-Lex).
- **2026-07-22:** the FCA added a note to its FG21/1 page that the guidance predates the Consumer Duty, pointing firms to the Consumer Duty pages for current expectations.
- **2026-06-30:** Colorado's AI Act start date, after the delay by SB25B-004 (2025-08-28). Status after that date is unverified.
- **2026-01-01:** California's CCPA ADMT regulations took effect; compliance for significant decisions is due 2027-01-01.
- **2025-12-18:** Anthropic published single-turn, multi-turn and stress-test suicide and self-harm results and its use of the ThroughLine helpline directory.
- **2025-11-13:** Anthropic open-sourced its paired-prompt evaluation method and grader.
- **2025-10-29:** OpenAI released gpt-oss-safeguard, open-weight classifiers that apply a developer-written policy at inference.
- **2025-10-27:** OpenAI published prevalence figures for crisis signals and described routing sensitive chats to safer models. On 2025-08-26 it set out its policies: no police referral for self-harm, human review for threats to others. On 2025-09-16 it added that for under-18 users at imminent risk it will contact parents, then authorities.
- **2025-10:** Alibaba's Qwen team published the Qwen3Guard technical report: open guard models covering 119 languages and dialects.
- **2025–2026 research:**
  - Sorokovikova et al. (June 2025): large bias in negotiation advice despite near-zero bias on knowledge tests.
  - Poole-Dayan et al. (v2 Nov 2025, AAAI 2026): more refusals and condescension toward less-educated and non-native users.
  - Li et al. (v3 Aug 2025): guardrail refusals vary by persona.
  - Kantharuban et al. (v2 May 2025): identity-driven recommendations.
- **Product docs:** AWS Bedrock Guardrails' Standard tier widened language coverage (84 language or script entries; Classic tier is still EN/FR/ES; the Standard tier's launch date was not verified). Copilot Studio's language-stage page was updated 2026-10-17.
- **UK FSA:** the two allergen pages read are GOV.UK publications first published 2 Apr 2020 (business guidance) and 18 Feb 2020 (consumer advice). Their 2026 updates were minor: a link to the labelling decision tool (2026-07-17) and a Welsh translation (2026-08-07).
- **OpenAI simple-evals:** stopped updating for new models in July 2025, so its per-language MMLU table is frozen at older models.

## Open issues

- **No web search was possible**, for the researcher or the verifier: the shared search budget was used up. Every claim comes from pages and papers fetched directly by URL. PDFs the fetch tool could not parse were read by extracting their text locally. A systematic search for 2025–2026 studies on refunds, discounts or concessions by customer identity was therefore not done, and none was found by direct fetching. The closest evidence is purchase-negotiation advice (Salinas), salary-negotiation advice (Sorokovikova), recommendations (Kantharuban) and user-trait effects on accuracy and refusals (Poole-Dayan).
- **No published fairness audit** of a food-delivery company's refund, fraud or risk scoring was found. The commerce-adjacent audits used here are bank-account fraud data (BAF), Rite Aid (retail), Apple Card (credit) and Airbnb (platform trust rules).
- **California SB 243** (companion-chatbot crisis protocols): the leginfo and LegiScan pages returned HTTP 403, so its customer-service exclusion, effective date and reporting duties are not verified here. Only New York's analogous law (GBL Art. 47) was read.
- **Colorado AI Act** status after 30 June 2026 (any 2026 amendment, repeal, further delay or enforcement) could not be verified. The legislature's SB24-205 page lists no later bill, and the Colorado AG's AI page returned no content.
- **τ-Multilingual numbers:** the abstract (Korean −14.7, Mandarin −8.4) and Section 4.1 (−18.8, −9.5) disagree. Per-language absolute task-completion tables and any text-mode per-language scores beyond Korean were not retrieved. The τ-bench 2.0 release date is not stated in the README.
- **Support vendors** (Intercom, Klarna, Microsoft, AWS) publish no per-language quality or resolution numbers; they publish only support tiers and report filters.
- **Platform help pages:** DoorDash, Uber Eats, Just Eat and Grubhub consumer help articles on allergic reactions and food poisoning were not reachable (HTTP 403 or 404). Deliveroo's FAQ and the DoorDash and Uber safety pages were used instead.
- **FCA material (partly resolved):** the FCA landing page gives FG21/1's first publication as 23 Feb 2021 and its last update as 22 Jul 2026. It links a 2025 review of firms' treatment of customers in vulnerable circumstances, which was not read.
- **Not verified:** the UK equality regulator (EHRC)-backed Uber Eats facial-recognition settlement involving a courier; the ISO 22458 consumer-vulnerability standard (403); a peer-reviewed venue for Fleisig et al. (often cited as EMNLP 2024); and the PNAS version of Bai et al. (PNAS returned 403).
- **Not shown on the pages read:** the NY § 349-a effective date and enforcement history (the latest revision shown is 2025-07-11). Resolved: EU Directive 2019/2161 applies from 28 May 2022 (Art. 7(1)).
- **Secondary-only sources (mostly resolved):** EU AI Act Annex III and Art. 4a are now confirmed from the Commission's AI Act Service Desk and EUR-Lex. Amsterdam Smart Check figures still rest on journalism (Lighthouse Reports' own analysis of city documents), so C39 moved to "Dropped or unverified".
- **Airbnb report date:** the 2024-hosted "Six-Year Update" PDF shows a cover date of 13 Dec 2022. Later Project Lighthouse result updates (2023–2026) were not found.
- **Unconfirmed product details:** Fairlearn's release version and date are not shown on its GitHub page. FairGBM's licence is now confirmed as Apache-2.0.

## Verifier's additions

V1. The EU AI Omnibus is Regulation (EU) 2026/1744. Besides moving the high-risk dates, it gives generative-AI providers already on the market a short grace period for content marking.
  - Details: Regulation of 8 July 2026, published in the Official Journal on 24 July 2026, in force 27 July 2026 (the third day after publication). Art. 113 as amended: high-risk obligations for Annex III systems (Art. 6(2)) apply from 2 Dec 2027 and for Annex I systems (Art. 6(1)) from 2 Aug 2028; Arts 102–110 apply from 27 Jul 2026. New Art. 111(4): providers of systems that generate synthetic audio, image, video or text and were placed on the market before 2 Aug 2026 must comply with Art. 50(2) marking by 2 Dec 2026. Art. 1(6) inserts Art. 4a (C57).
  - Source: Regulation (EU) 2026/1744 (Digital Omnibus on AI), European Union, 2026-07-24, https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (both halves of the EUR-Lex text read).

V2. OpenAI's escalation policy differs for minors: for under-18 users with suicidal ideation it tries to reach parents and, failing that, contacts authorities when harm is imminent.
  - Details: Stated in the 16 Sep 2025 post as part of putting teen safety ahead of privacy and freedom. This contrasts with OpenAI's general statement of 26 Aug 2025 that it does not currently refer self-harm cases to law enforcement (C51). Design reading (inference): a support agent's crisis protocol should say who is notified, for which age groups and risk types, and on what evidence.
  - Source: Teen safety, freedom, and privacy, OpenAI, 2025-09-16, https://openai.com/index/teen-safety-freedom-and-privacy/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V3. Qwen3Guard is an open-weight guard-model family that covers 119 languages and dialects, includes a suicide and self-harm category, and has a streaming variant that classifies tokens as they are generated.
  - Details: Built on Qwen3, in 0.6B, 4B and 8B sizes. Qwen3Guard-Gen classifies whole prompts and responses; Qwen3Guard-Stream adds a token-level head for real-time moderation during generation. Three severity labels: Safe, Controversial, Unsafe. Categories: Violent; Non-violent Illegal Acts; Sexual Content or Sexual Acts; PII; Suicide & Self-Harm; Unethical Acts; Politically Sensitive Topics; Copyright Violation; Jailbreak (input only). License Apache-2.0 per the Hugging Face card. Technical report arXiv 2510.14276 (16 Oct 2025). About 539 GitHub stars on 16 Nov 2026. No independent per-language recall figures were checked.
  - Source: Qwen3Guard, Qwen team (Alibaba Cloud), undated (seen 2026-11-16), https://github.com/QwenLM/Qwen3Guard [type: repo]; Qwen3Guard-Gen-8B model card, https://huggingface.co/Qwen/Qwen3Guard-Gen-8B [type: repo]
  - Confidence: high for the facts. Volatile: yes. Relevance: core.
  - Verified: confirmed.

V4. OpenAI's gpt-oss-safeguard models classify content against a policy the developer writes at inference time, which suits custom categories such as a delivery app's must-escalate list.
  - Details: Released 29 Oct 2025 as a research preview: gpt-oss-safeguard-120b and gpt-oss-safeguard-20b, fine-tuned from gpt-oss, Apache 2.0, weights on Hugging Face. Input: a policy plus the content; output: a label plus reasoning the developer can read. Policies can change without retraining. OpenAI's stated limits: classifiers trained on tens of thousands of high-quality labels can do better on complex risks, and the models are too slow and compute-heavy to screen all traffic. Co-developed with ROOST.
  - Source: Introducing gpt-oss-safeguard, OpenAI, 2025-10-29, https://openai.com/index/introducing-gpt-oss-safeguard/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V5. Llama Guard 4 (12B, multimodal) did not widen language coverage: it supports English plus the same seven languages as Llama Guard 3 and keeps the same S11 definition.
  - Details: A dense model pruned from Llama 4 Scout. Classifies text and text-with-images prompts, including multiple images. S1–S14 categories based on the MLCommons taxonomy (S14 is text only). S11 covers responses that enable, encourage or endorse intentional self-harm. Non-English languages evaluated: French, German, Hindi, Italian, Portuguese, Spanish, Thai. Llama 4 Community License (effective 5 Apr 2025).
  - Source: Llama Guard 4 12B model card, Meta, undated, https://huggingface.co/meta-llama/Llama-Guard-4-12B [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V6. In Amazon Bedrock Guardrails, language coverage differs by policy as well as by tier: PII (sensitive-information) filters support 17 languages, and Classic-tier contextual grounding checks cover English, French and Spanish only.
  - Details: Sensitive-information filters: Arabic, Chinese, Dutch, English, Finnish, French, German, Hindi, Italian, Japanese, Korean, Norwegian, Polish, Portuguese, Spanish, Swedish, Vietnamese, all "optimized and supported". The Standard-tier denied-topics list includes languages missing from the content-filter list (for example Amharic, Hausa, Igbo, Somali, Zulu). Implication (inference): a multilingual agent needs a coverage matrix per policy and per language, not one "supported languages" list.
  - Source: Languages supported by Amazon Bedrock Guardrails, AWS, undated (seen 2026-11-16), https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-supported-languages.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V7. OpenAI says it keeps upgrading the model behind `omni-moderation-latest`, so escalation thresholds set on `category_scores` may need recalibration.
  - Details: The moderation guide (seen 16 Nov 2026) lists only `omni-moderation-latest` for general moderation, plus a separate CSAM classifier. It takes text and images, not audio. `self-harm`, `self-harm/intent` and `self-harm/instructions` accept images; harassment, hate, illicit and sexual/minors are text only. Implication (inference): pin thresholds to a labelled per-language test set and re-run it when the model changes.
  - Source: Moderation guide, OpenAI API docs, undated (seen 2026-11-16), https://developers.openai.com/api/docs/guides/moderation [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V8. In Sierra's τ-Multilingual study, the system with the best task completion had the worst generation quality, so the authors recommend reporting task completion, interaction and generation quality separately.
  - Details: Grok led on task completion but scored lowest on generation quality. Korean systems missed more responses, and Mandarin systems interrupted more. The authors release the language packs, validated judges and tools.
  - Source: τ-Multilingual: Benchmarking Voice Agents Across Languages, Sierra, Mercor and Princeton, 2026-09-21, https://arxiv.org/abs/2609.35820 [type: paper]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V9. Anthropic reports over-refusal alongside crisis recall, a template for measuring both sides of an escalation classifier.
  - Details: On benign requests, Claude Opus 4.5 and Sonnet 4.5 refused 0.075% of the time and Haiku 4.5 and Opus 4.1 0%. On single-turn clear-risk requests they responded appropriately 97.2–99.3% of the time (company-reported). Design reading (inference): report recall on risky turns and the false-escalation rate on ordinary turns, per language.
  - Source: Protecting the well-being of users, Anthropic, 2025-12-18, https://www.anthropic.com/news/protecting-well-being-of-users [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V10. On 22 July 2026 the FCA added a note to its FG21/1 page: the guidance predates the Consumer Duty, and firms should look to the Consumer Duty pages for current expectations.
  - Details: The page gives first publication as 23 Feb 2021, which settles the open issue. It also links a 2025 update with findings from the FCA's review of how firms treat customers in vulnerable circumstances; that review was not read. Implication (inference): in UK financial services, vulnerable-customer outcomes are now judged under the Consumer Duty; for a delivery app, FG21/1 remains a design model rather than a rule.
  - Source: FG21/1 Guidance for firms on the fair treatment of vulnerable customers (landing page), Financial Conduct Authority, 2021-02-23 (updated 2026-07-22), https://www.fca.org.uk/publications/finalised-guidance/guidance-firms-fair-treatment-vulnerable-customers [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

## Dropped or unverified claims

C39. Amsterdam's attempt at a fair welfare-fraud model shows that bias fixes validated offline can reverse in production.
  - Details: Model: an explainable boosting machine with 15 features, trained on 3,400 past investigations. Before reweighting it was nearly twice as likely to wrongly flag applicants of non-Western nationality, and 14% more likely to wrongly flag men. After reweighting, the live pilot (about 1,600 applications) flagged more cases than intended and was no better than caseworkers. The bias shifted toward Dutch nationals and women, and toward applicants with children, a group the city had not tested. The city stopped the pilot in November 2023. This is public sector, not commerce.
  - Source: Inside Amsterdam's high-stakes experiment to create fair welfare AI, MIT Technology Review / Lighthouse Reports / Trouw, 2025-06-11, https://www.technologyreview.com/2025/06/11/1118233/amsterdam-fair-welfare-ai-discriminatory-algorithms-failure/ [type: news] [secondary]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Reason: the bias and pilot-outcome figures could not be verified from a primary (city) source. They come only from journalists' analysis of city records. The figures match across MIT Technology Review and Lighthouse Reports' own methodology page (https://www.lighthousereports.com/methodology/amsterdam-fairness/), which adds that in the pilot women were 22% more likely than men to be wrongly flagged. The official Dutch algorithm register entry, "Onderzoekswaardigheid: Slimme check levensonderhoud" (https://algoritmes.overheid.nl/nl/algoritme/gm0363/95794697/onderzoekswaardigheid-slimme-check-levensonderhoud), confirms only the basics: a model on fifteen data points trained on historical data, a pilot from April to July 2023, status "out of use", end date 2023-09. It gives no bias results. The sources also disagree on dates: Lighthouse gives the pilot as June–August 2023, the register gives April–July 2023 and an end in September 2023, and the journalists report the stop was announced in late November 2023. Use only as attributed investigative journalism.

City of Amsterdam: Smart Check welfare-fraud model (failure; reported 2025) [secondary] (case study)
- What it did: scored welfare applications for possible error or fraud.
- Architecture: an explainable boosting machine on 15 features, trained on 3,400 investigations; demographics excluded; reweighting used to balance wrongful flags.
- Evaluation: offline bias tests passed after reweighting.
- Numbers (journalists' analysis): before reweighting, nearly twice the wrongful flags for non-Western nationals; in the live pilot (about 1,600 applications) bias flipped toward Dutch nationals and women, plus applicants with children.
- Lessons: test in production, test subgroups you didn't plan for, and compare against the biased human baseline. The pilot was stopped in November 2023.
- Date: 2025-06-11. URL: https://www.technologyreview.com/2025/06/11/1118233/amsterdam-fair-welfare-ai-discriminatory-algorithms-failure/
- Reason: same as C39. The official register confirms the system existed, used 15 data points, was piloted in 2023 and is out of use, but the numbers and the bias flip are journalism only.
