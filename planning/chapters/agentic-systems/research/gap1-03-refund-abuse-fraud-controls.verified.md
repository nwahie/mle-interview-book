# Refund abuse, fraud and account-security controls for an agent that issues refunds
Researched 16 November 2026. Web search was unavailable in this run (the session's shared search budget was already used up), so every source below was reached by fetching known URLs or links found on fetched pages; several sites returned HTTP 403 (see Open issues).

**Fact-check, 16 November 2026.** Every claim that states a number, date, version, API or parameter name, company metric or attribution, and every claim marked "Relevance: core", was opened again at its cited source, or at a primary replacement where one could be reached. Web search was also unavailable during verification (the shared search budget was exhausted), so all checks used direct fetches. Result: 57 claims checked; 36 confirmed, 17 corrected, 4 moved to "Dropped or unverified claims" (each rests only on news coverage or Wikipedia, because the primary page refused the fetch); 8 verifier's additions (V1–V8). The repositories table and case studies were checked the same way, and their notes say what changed. Claim numbers are unchanged, so other files can keep citing them.

## What a candidate must know

**The short answer.** The language model can talk about a refund, but it should not decide one. The decision belongs in a deterministic refund service that checks identity, order facts, policy and fraud risk, and returns one of a few outcomes. The agent gathers facts, calls the service and explains its answer.

**Vocabulary.**
- *First-party* (or *friendly*) *fraud*: the real account holder lies, for example claiming an order never arrived. *Third-party fraud*: stolen cards or a hijacked account (*ATO*, account takeover).
- Claim types: *INR* (item not received), *INAD/SNAD* (item, or significantly, not as described), missing items, *wardrobing* (use, then return) and *refund double-dipping* (a refund plus a chargeback on one charge).
- *Courier fraud*: marking an order delivered without delivering it. *Refund-as-a-service*: sellers who file false claims for paying customers.

**Scale.** In one vendor analysis of over a million 2024 claims, refunds were 1–2% of sales and nearly a quarter of refund dollars were abusive (Riskified, known only through news coverage; see C5 under Dropped or unverified claims). US retailers estimated that 9% of 2025 returns were fraudulent (NRF, the US National Retail Federation). INAD claims rose 49% in North America in January–April 2026 against the same months of 2025, which Signifyd links to AI-generated photos. No food-delivery platform publishes its abuse rate.

**The decision ladder.** Combine the risk score, the policy and velocity counts (claims per person, device or card per time window) into one outcome:
1. Approve instantly, often as non-cashable credit.
2. Ask for evidence through in-app photo capture.
3. Hold the refund until a check completes.
4. Send the claim to human review.
5. Deny it.

This mirrors Stripe Radar's allow, request-3D-Secure, review and block actions, and Airbnb's preference for friction (an extra check) over blocking. Payment processors now sell a refund-abuse signal directly: Stripe Radar gives each payment a refund-abuse risk level (V1). Every refund call should carry an idempotency key, so that a retried tool call cannot refund twice (V2).

**What the LLM sees.** Only the outcome and a customer-safe reason code, never scores, thresholds or which signal fired. Stripe tells merchants to show fraud declines as generic declines, and OWASP (a web-security standards project) warns that limits written into a prompt leak. The agent must never promise money: a British Columbia tribunal is widely reported to have held Air Canada to its chatbot's wrong refund answer (C36; the decision text could not be reached, so treat this as secondary).

**Identity.**
- Chat inside the logged-in app, which vouches for the customer with a signed token; one customer per session.
- On every tool call, check that the order belongs to that customer (the defence against *BOLA*, broken object-level authorization).
- Refund only to the original payment method or as credit.
- Require step-up checks before phone, email or payment changes; NIST (the US standards institute) now classes SMS and voice codes as "restricted", and requires that the customer be notified of a new authenticator through a channel independent of the change (V3).

**Agent-specific attacks.**
- Prompt injection and social engineering (the USD 1 Chevrolet chatbot).
- Claims such as "the courier promised me a full refund".
- Probing thresholds across chats: key counters to the person, device and card, not the session.
- Customers' own AI agents: identify the agent, verify the human, limit its scope.
- Token burning, countered by rate limits and quotas.
- Polished summaries that sway human reviewers.

**Evidence.** Handoff photos, signatures and ID checks help, but photos can now be faked. Prefer the in-app camera and C2PA Content Credentials (signed records of where and when a photo was made). Missing credentials are not proof of fraud.

**Metrics.**
- Refund loss per order or as a share of GMV (gross merchandise value), and the abuse rate.
- False positives (honest customers denied), estimated with small randomized holdouts because denials produce no labels.
- CSAT (customer satisfaction) and churn among denied customers, review-queue precision and the appeal overturn rate.

Weigh them in an explicit loss function; launch rules in shadow mode, roll out gradually, and expect decay within weeks.

## Claims

**Scale and patterns of refund abuse**

C1. US consumers were expected to return about USD 849.9 billion of merchandise in 2025, and retailers estimated that 9% of all returns were fraudulent.
  - Details: Return rate 15.8% of annual sales (16.9% and USD 890 billion the year before); online return rate 19.3% of online sales. Among retailers that track each scheme, the share reporting increases: overstated return quantities 71%, empty-box ("box of rocks") returns 65%, decoy returns such as counterfeits 64%. 85% of retailers said they use AI to detect or prevent return fraud. Samples: 2,006 US consumers with at least one online return in the past 12 months, and 358 e-commerce professionals at merchants with over USD 500 million revenue; fielded "this summer" (2025, exact dates not given). The 9% is the retailers' own estimate, not an audited figure. Co-produced with Happy Returns, a UPS company.
  - Source: Consumers Expected to Return Nearly $850 Billion in Merchandise in 2025, National Retail Federation, 15 October 2025, https://nrf.com/media-center/press-releases/consumers-expected-to-return-nearly-850-billion-in-merchandise-in-2025 [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: release read 16 Nov 2026; it does not break out "item not received" claims or food delivery.
  - Verified: confirmed (release dated 15 October 2025; every figure matches; the release gives no base for the 85%).

C2. In the Merchant Risk Council's (MRC) 2026 survey, 57% of merchants said refund and policy abuse had risen over the past year, and 62% said first-party misuse disputes had risen.
  - Details: 1,278 merchant professionals in e-commerce payments and fraud, based in 37 countries across North America, Europe, Asia-Pacific and Latin America; surveyed November–December 2025 by B2B International for the MRC, with Visa Acceptance Solutions and Verifi as partners. The page's introduction rounds these to "1,200+" merchants in "35+" countries. "First-party misuse" means a cardholder disputing a payment they made (my gloss; the page does not define it). A Truepic post (undated; its image file name suggests 24 September 2026) cites the same report differently: 41% naming policy abuse as their most-cited fraud risk, 61% seeing it rise, and 20% seeing spikes of 25% or more.
  - Source: Global eCommerce Payments and Fraud Report, Merchant Risk Council, undated (© 2026), https://merchantriskcouncil.org/learning/mrc-exclusive-reports/global-payments-and-fraud-report [type: other]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: summary page read; the full report is gated, so the discrepancy with Truepic's figures is unresolved.
  - Verified: corrected: the Truepic post shows no publication date (24 September 2026 is inferred from its image file name); Truepic's 41%, 61% and 20% confirmed at https://www.truepic.com/blog/one-prompt-a-million-refunds-warning-on-ai-fraud-for-retailers; MRC figures (57%, 62%, 1,278, 37 countries, November–December 2025, B2B International, Visa Acceptance Solutions and Verifi) confirmed; added the introduction's rounded figures.

C3. Ravelin's 2026 consumer survey says one shopper in four abused a refund policy in the past year, and that 98% of those who tried succeeded.
  - Details: Company-reported (Ravelin sells refund-abuse detection). More than 6,200 consumers in the UK, Germany and France; survey dates not stated; abuse is self-reported. The page also says almost GBP 1,000 a year is lost per frequent abuser in the UK, without saying whose loss it is or how it was computed.
  - Source: The State of Refund Abuse Report 2026 (landing page), Ravelin, undated (© 2026), https://pages.ravelin.com/refund-abuse-trends-report-2026-survey [type: other]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: landing page only (full report gated); no food-delivery breakdown.
  - Verified: confirmed.

C4. Ravelin's 2026 merchant survey found that refund abuse now hurts businesses more than the older forms of first-party abuse, such as fraudulent chargebacks.
  - Details: Company-reported. 1,504 fraud and payments professionals in 10 unnamed countries; the retail subsample size and survey period are not stated. Other figures: 78% of retail merchants say fraud has hurt growth; 52% have delayed entering markets or launching products because of fraud; the average retailer loses USD 9.3 million a year to fraud (not defined). No percentage is given for the refund-abuse ranking.
  - Source: Online Retail Fraud Trends 2026: New global report, Ravelin, 9 September 2026, https://www.ravelin.com/blog/online-retail-fraud-trends-2026 [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: blog post read 16 Nov 2026.
  - Verified: confirmed (the post writes "$9.3m" without naming the currency).

C6. Signifyd's network data for January–April 2026, compared with the same months of 2025, show "item not as described" (INAD) claims up 49% in North America, which Signifyd links to AI-generated images of damaged goods.
  - Details: Company-reported, Signifyd Commerce Network (merchant count not given; page undated). Other changes: INAD +35% in Europe and the UK (AI-altered delivery photos); INR +49% in Europe and the UK; consumer abuse (false delivery and product claims) +168% in Latin America; first-party fraud and abuse +9% in North America; ATO +78% in North America and +67% in Europe and the UK; card-testing attacks +175% in North America; buy-online-pick-up-in-store fraud +65% in North America (the page labels this period inconsistently).
  - Source: The State of Fraud Report 2026, Signifyd, undated, https://www.signifyd.com/ecommerce-fraud-trends/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: report page read 16 Nov 2026; its methodology box is truncated.
  - Verified: confirmed (the BOPIS text says "first third of 2026" while the chart says January–April; the merchant count is missing from the page text).

C7. Signifyd describes eight return and refund abuse schemes, and reports that fraudulent or abusive returns were 12% of all returns from 1 to 26 January 2026.
  - Details: Schemes: wardrobing; empty-box returns; item swapping (decoys); false "item missing" claims; false INAD/SNAD claims; false INR claims; gift-return or receipt fraud; refund double-dipping (a merchant refund plus a bank dispute on the same charge). Company-reported figures: returns rise 10–15% over the year-end holidays and claims peak in January; the 12% share is Signifyd data as reported by Digital Commerce 360. AI-doctored images are named as an emerging tactic in INAD claims.
  - Source: Holiday return fraud: Common schemes and prevention strategies, Signifyd, 26 October 2026, https://www.signifyd.com/blog/holiday-return-fraud/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026; the post does not cover refund-as-a-service.
  - Verified: confirmed (the post calls the 12% "Signifyd data" but links it to a Digital Commerce 360 article).

C8. Forter says false INR claims are up 30% year over year, and recommends applying abuse limits to the person, linked across accounts, devices and brands, rather than to one account, email or card.
  - Details: Company-reported "Forter data"; period and sample not stated. Other recommendations: instant, frictionless returns for customers with no abuse history; human review for grey-area policy abusers; purchase limits on scarce items; return, INR and promo rules tested before peak season; a clear route for wrongly blocked customers to be reinstated; tracking abuse, leakage, conversion, complaints and repeat purchases.
  - Source: How to Stop Holiday Return Abuse and Reseller Fraud, Forter, 29 October 2026, https://www.forter.com/blog/holiday-return-abuse/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026; it does not recommend return-before-refund or step-up checks.
  - Verified: confirmed.

C9. Sift projected worldwide chargeback losses of USD 33.79 billion in 2025, and says first-party fraud is a growing share of merchants' dispute volume.
  - Details: Company-reported, Q4 2025 Digital Trust Index. The summary page says consumers dispute more often, use chargebacks as leverage and test refund "hacks", but gives no rates, samples or periods (those are behind a gated data page).
  - Source: Q4 2025 Digital Trust Index: The Rising Impact of Chargebacks and Consumer Disputes, Sift, 11 December 2025, https://sift.com/resources/index-reports/q4-2025-digital-trust-index-the-rising-impact-of-chargebacks-and-consumer-disputes/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: summary page read.
  - Verified: confirmed (published 11 December 2025; page metadata shows a modification on 16 November 2026).

C10. Sift's food-and-delivery page quotes network benchmarks of a 2.6% payment-fraud attack rate, a 0.04% fraudulent chargeback rate and a 0.25% manual review rate.
  - Details: Company-reported, labeled "current", with no period, population or definitions. The page names restaurant-ordering customers (Ritual, ChowNow and others) but gives no refund-abuse data. Published 8 Feb 2024, modified 13 Oct 2026.
  - Source: Food & delivery solutions page, Sift, 8 February 2024 (modified 13 October 2026), https://sift.com/solutions/food-delivery/ [type: other]
  - Confidence: low. Volatile: yes. Relevance: niche. Verification: read; definitions absent, so treat as an order-of-magnitude benchmark only.
  - Verified: confirmed (logos also include Yelp, Texas Roadhouse and Bloomin' Brands).

**Food-delivery platform rules and courier-side fraud**

C11. DoorDash's US consumer terms forbid false claims that an order was missing, wrong, poor quality or never delivered, and make refunds and credits discretionary.
  - Details: Terms effective 16 October 2026. Section 5(x): no false or fraudulent claims that an order or items were missing, incorrect, of poor quality, defective or never delivered, and mis-delivered orders must be returned on request. 5(y): no false card disputes or chargebacks. 12(c)(i): charges for delivered orders are final; refunds or credits are at DoorDash's discretion; a "not delivered" claim is not honored if the customer did not provide a required ID or signature at delivery. 12(d) is the promotional-offers clause: DoorDash may withhold or deduct promotional credits or benefits it believes were obtained in error, fraudulently or against the promotion's terms. 12(e): DoorDash credits cannot be cashed out except where law requires; "Gratuitous Credits", which include promotional credits, some customer-support credits and referral credits, expire six months after issue. Closing paragraph of section 5: accounts can be suspended or permanently deactivated for breaches.
  - Source: DoorDash Consumer Terms and Conditions (US), DoorDash, effective 16 October 2026, https://help.doordash.com/legal/document?type=cx-terms-and-conditions&region=US&locale=en-US [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: sections 1–14 read; later sections not read.
  - Verified: corrected: 12(d) covers promotional credits and benefits only, not credits in general, so it is not a general clawback of fraudulent refund credits; added from 12(e) that some customer-support credits count as Gratuitous Credits and expire after six months. 5(x), 5(y), 12(c)(i) and the deactivation clause confirmed.

C12. Instacart's terms let it decline or reverse refunds when it suspects fraud, tampering or abuse, and allow it to cap credit balances.
  - Details: Last updated 7 May 2026. §1.4: refund, replacement or credit at Instacart's discretion; order problems are reported through the Help Center. §1.2: risk of loss passes to the customer on contactless delivery; refunds and redelivery may be denied if a failed delivery was within the customer's control. §4.1: on suspected fraud or abuse Instacart may decline or reverse refunds, charge amounts owed, revoke incentives and restrict or end access. §1.7: credits have no cash value; balances may be capped at USD 1,500 in total or USD 2,000 added in one day.
  - Source: Instacart Terms of Service, Instacart, last updated 7 May 2026, https://www.instacart.com/terms [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026; reporting deadlines live in the Help Center, not checked.
  - Verified: confirmed.

C13. Uber's Community Guidelines for the US and Canada count false information in disputes and credit requests as fraud, and forbid couriers from claiming a delivery is complete without delivering every item.
  - Details: Last modified 8/11/2025 (US date format, so probably 11 August 2025). Fraud includes falsifying information when disputing charges or requesting credits, and disputing charges for illegitimate reasons. Couriers must complete the whole delivery themselves; account sharing is banned (some places allow a designated substitute). Fraud can lead to immediate loss of access, and accounts can be put on hold while a report is reviewed.
  - Source: Uber Community Guidelines (United States and Canada), Uber, last modified 8/11/2025, https://www.uber.com/legal/en/document/?name=general-community-guidelines&country=united-states&lang=en [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed.

C15. Uber's Real-Time ID Check asks drivers for occasional in-app selfies and compares each with the account photo, to stop anyone else from using the account.
  - Details: Announced 23 September 2016; uses Microsoft Cognitive Services face verification; a mismatch blocks the account temporarily while Uber investigates. Company-reported pilot result: most mismatches came from unclear profile photos, and over 99% of drivers were ultimately verified.
  - Source: Real-Time ID Check (security selfies), Uber Newsroom, 23 September 2016, https://www.uber.com/newsroom/securityselfies/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: Wikipedia's Uber Eats article (citing the BBC, March 2024) says Uber has run face checks on couriers since April 2020; that was not checked against a primary source.
  - Verified: confirmed (the courier face-check detail in the Verification note is still unverified and should not be cited).

C16. Uber's courier guide says drop-off may require extra steps depending on the delivery type: collecting a signature, checking ID for alcohol and photographing the drop-off location.
  - Details: The page gives no dollar thresholds and does not mention PIN codes at handoff.
  - Source: Making deliveries (courier basics), Uber, undated (read 16 Nov 2026), https://www.uber.com/us/en/deliver/basics/making-deliveries/ [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: no primary source for PIN-at-handoff rules or thresholds (DoorDash or Uber Eats) could be reached; see Open issues.
  - Verified: confirmed.

**Fraud platforms: rules, velocity counters, review queues, anomaly detection**

C17. Uber's Mastermind rules engine checks fraud rules at about two dozen "checkpoints" (user events such as signup) and returns actions in a fraction of a second; Uber says 300 complex rules run in 30 ms.
  - Details: A rule has a property (its status per city or country: Active, Inactive or Evaluate), predicates (all must be true) and actions. A feature-aggregation service fetches real-time and precomputed features, an ML service adds risk scores, then Mastermind evaluates the rules. Synchronous actions go back to the caller; asynchronous ones such as bans go to a fraud-actions service. Example actions: slowing a moderate-risk user's request velocity to buy analysis time, rejecting and banning high-risk users, and demanding extra validation. New rules start in Evaluate mode, which logs hits without affecting users. Uber notes that rules lose effectiveness over several weeks as fraudsters adapt, which raises false positives. The rule language is built on Python's AST module with a whitelist.
  - Source: Mastermind: Using Uber Engineering to Combat Fraud in Real Time, Uber Engineering, 8 March 2017, https://www.uber.com/blog/mastermind/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the post credits the 30 ms figure partly to caching parsed syntax trees in memory; the four fraud types it names are payment fraud, account takeover, driver-partner/rider collusion and promotion abuse).

C18. Uber's Project RADAR detects fraud attacks as anomalies in time series of orders and payment losses, then mines candidate blocking rules that analysts approve before they go live in Mastermind.
  - Details: Targets "do not settle" (the trip or order happened but payment was never collected) and chargebacks. Hourly order-time series are forecast with Uber's Orbit package (KTR model). Losses are projected to full maturity from payment-settlement curves and compared with a threshold. Prioritized anomalies become Jira tasks for analysts. Rule generation: modified MRMR feature selection, one-hot feature-value pairs, FP-Growth pattern mining, then two-stage precision filtering (on a sample, then on full data with SQL). Analysts review rules with pre-computed metrics so that false positives do not reach users. Mastermind holds "thousands" of rules. No quantitative results are published.
  - Source: Project RADAR: Intelligent Early Fraud Detection System with Humans in the Loop, Uber Engineering, 1 February 2022, https://www.uber.com/blog/project-radar-intelligent-early-fraud-detection/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the post's term for the settlement curves is the "payment settlement maturity time" (PSMT) dimension, whose forecast acts as a "smart" threshold; FP-Growth runs on Spark).

C19. In an Uber experiment on collusion fraud, adding graph-model scores to a production risk model improved precision by 15% with a minimal rise in false positives, though Uber said the model was not used in production.
  - Details: A relational graph convolutional network (RGCN) over a rider-driver graph; the label is a chargeback within a time window. Trained on 4 months of data and tested on the following 6 weeks. The two scores (user as driver, user as rider) ranked 4th and 39th of 200 features in the downstream model. Recall and AUC values are not given.
  - Source: Fraud Detection: Using Relational Graph Learning to Detect Collusion, Uber Engineering, 21 May 2021, https://www.uber.com/blog/fraud-detection/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed.

C20. Grab's Griffin rule engine evaluates Python-based fraud rules at more than 100,000 queries per second at peak on six EC2 instances, with under 6 ms per prediction.
  - Details: Actions named include NotAllowBooking, AuthCapture and SendNotification; example treatments are Pass, Decline and Hold, with a default per checkpoint (usually "do nothing"). Shadow mode tests a rule with no production impact; rollouts step from 1% to 100%; every change is version-controlled and can be rolled back quickly; production changes need two people. Grab says rule changes went from about a week to about a minute. P99 latency peaks at 30 ms for batched requests of up to 50 predictions.
  - Source: Griffin, Grab Engineering, 28 October 2019, https://engineering.grab.com/griffin [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: corrected: the post shows a rollback button and describes quick rollback but does not say "one-click"; all numbers, action names and the two-person approval confirmed.

C21. Grab's Counter service supplies fraud rules with velocity counts (events per entity per time window). Its worked example counts driver-passenger pairs to catch people who ride with themselves to farm promotions.
  - Details: Analysts define counters in a UI; a processor evaluates them over event streams and writes results to Grab-Stats on ScyllaDB, which Grab says costs about 10x less than in-memory stores such as ElastiCache. Data are pre-aggregated into 15-minute, 1-hour and 1-day buckets, and each query is split across them. Designed to target 100K QPS; about 5K QPS of stream traffic at peak; the post says the "total counter saved to storage tier is about 4k" without a unit, so this is probably a write rate, not a count of counters; p99 read latency under 150 ms. Counters are inputs to Griffin rules; the post does not say how thresholds are set. No fraud-caught numbers.
  - Source: Using Grab's Trust Counter Service to Detect Fraud Successfully, Grab Engineering, 21 October 2019, https://engineering.grab.com/using-grabs-trust-counter-service-to-detect-fraud-successfully [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core (the pattern for counting refund claims per person across sessions). Verification: read 16 Nov 2026.
  - Verified: corrected: "about 4K counters" was a misreading (the 4k figure has no unit and sits beside the stream-QPS figure); "counters feed thresholds in Griffin" narrowed to "counters are inputs to Griffin rules"; the worked example is someone posing as both driver and passenger to collect promotions such as a one-dollar rebate.

C22. Stripe Radar rules take four actions (request 3D Secure, allow, block, review). They run in a fixed order, can be backtested on six months of history, and can be rolled out by traffic share, with 0% acting as a "shadow" mode.
  - Details: 3D Secure (3DS) is an extra cardholder check run by the card issuer. Request-3DS rules run first, and review rules run after block rules. Allow rules override every other rule and Stripe's own risk assessment, so Stripe suggests appending `and :risk_level: != 'highest'`. By default, payments at `:risk_level: = 'elevated'` go to review. Reviewed payments still process and appear in a review queue. The legacy default rule that blocks `'highest'` risk is marked deprecated in favour of risk controls with dynamic thresholds. Limits: 200 transaction rules and 100 account rules. Block-rule metrics include an estimated false-positive rate, which Stripe derives from experiments across its network. Review-rule metrics include the refund rate and disputes on approved reviews. Retries of one transaction stay in the same allocation bucket. Stripe advises starting with review rules and switching to block only after checking false positives.
  - Source: Fraud prevention rules, Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/radar/rules [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read in full 16 Nov 2026.
  - Verified: confirmed (also checked https://docs.stripe.com/radar/risk-settings: Stripe says it is deprecating the high-risk block rule, and choosing a risk setting disables that rule for good; traffic allocation applies only to custom transaction rules).

C23. Stripe tells merchants not to tell customers when a payment was declined for suspected fraud, a block-list match or a stolen card, and to show a generic decline instead.
  - Details: For the decline codes `fraudulent`, `merchant_blacklist` and `stolen_card`, Stripe says to present them the same way as `generic_decline`. For `lost_card`, it says not to report the specific reason. `generic_decline` also covers payments that Radar blocked. Applied to refund agents (my inference), the customer-facing message should not reveal which risk signal fired.
  - Source: Stripe decline codes, Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/declines/codes [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (`generic_decline` also covers blocks by Adaptive Acceptance).

C24. Stripe's primer treats fraud blocking as choosing a threshold on a precision-recall curve, with the right point set by profit margins. It notes that blocked payments produce no outcome labels, so evaluating them needs counterfactual estimates.
  - Details: Definitions: precision is the share of blocked payments that are fraud; recall is the share of fraud caught; false-positive rate is the share of legitimate payments blocked. Break-even example: a USD 26 sale at an 8% margin with a USD 15 chargeback fee gives a break-even precision of about 5.07%. The primer warns that teams overweight missed fraud and underweight false positives, and cites a survey in which 33% of consumers said they would not shop again after a false decline. It refers to a talk for the counterfactual methods and does not describe them.
  - Source: A primer on machine learning for fraud detection, Stripe, last updated 15 December 2021, https://stripe.com/guides/primer-on-machine-learning-for-fraud-protection [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026; it gives no figure for how much risky traffic to let through.
  - Verified: confirmed (the arithmetic: USD 2.08 profit per sale; one fraud costs USD 23.92 of goods plus the USD 15 fee, i.e. USD 38.92, the profit of 18.71 good sales; the 33% survey is linked to a 2020 Digital Commerce 360 article).

C25. Airbnb chooses between blocking and "friction" (extra verification) by minimizing a loss function. The function counts good users who give up, fraud that is missed, and fraud that gets past the friction. In its illustrative example, friction roughly halved total loss compared with blocking.
  - Details: Friction types: micro-authorization (the cardholder identifies two small charges) and uploading a billing statement. Loss ≈ FP·G·V + FN·C + TP·(1−F)·C. Here G is the share of good users who drop out at the friction, V their lifetime value, C the cost of a fraud, and F the share of fraudsters stopped by the friction. G is measured with an A/B test at about 95% control and 5% treatment; F is measured with the split reversed. Illustrative numbers (1% fraud, C=10, V=1): blocking gives a minimum loss of about 6, by blocking about 1% of events. Friction with F=0.95 and G=0.10 gives a minimum of about 3, by applying friction to about 11%. Airbnb acts slightly more aggressively than the optimum because the loss model ignores how frequent challenges deter repeat attacks; it tightens thresholds quickly when fraud rises and loosens them slowly when fraud falls.
  - Source: Fighting Financial Fraud with Targeted Friction, Airbnb Tech Blog, 6 February 2018, https://medium.com/airbnb-engineering/fighting-financial-fraud-with-targeted-friction-82d950d8900e [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026; the numbers are illustrative, not production results.
  - Verified: corrected: the stated reason for the tighter threshold is the deterrent effect the model leaves out, not adaptation in general; the formula itself is an image on the page, but its three terms are given in the text; all numbers confirmed.

C26. Deliveroo ran A/B tests to measure what each of its 3D Secure rules was worth, and cut its 3DS rate by nearly 40% without adding fraud risk.
  - Details: Tests ran in Q4 2022, starting with the highest-volume rules, which Deliveroo's operations team had written in Ravelin. The control group kept a rule; the treatment group was exempt from it. Cost-benefit = extra operating profit + 3DS fees saved − extra chargeback costs (including fees) − extra compensation costs. Lessons: judge rules by total business cost; rely mainly on ML models, which have lower false-positive rates; keep manual rules for spikes or policy; review rules regularly because they decay.
  - Source: 3DS rule experimentation and optimization, Deliveroo Engineering, 17 May 2023, https://deliveroo.engineering/2023/05/17/3ds-optimisation.html [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core (the only food-delivery primary source found that measures the cost of friction). Verification: read 16 Nov 2026; no other figures are given.
  - Verified: confirmed (the split used Ravelin tags; the post gives no sample sizes or money figures).

**Refund mechanics and evidence standards**

C27. Stripe can send a refund only to the original payment method, never to a different card or bank account.
  - Details: Customers see card refunds after about 5–10 business days. Eligible card refunds can be cancelled in the Dashboard within 30 minutes of creation. Refunds issued soon after the charge may appear as reversals. A refund fails with `charge_for_pending_refund_disputed` if the customer disputes while it is pending; Stripe warns that refunding while a bank dispute is open can pay the customer twice. Businesses with many quick refunds are advised to use manual authorization and capture. Events: `refund.created`, `refund.updated`, `refund.failed`, `charge.refunded`.
  - Source: Refund and cancel payments, Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/refunds [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core (this blocks the "send my refund to my new card" cash-out after an account takeover). Verification: read in full.
  - Verified: confirmed (the double-credit warning is explicit for bank-debit methods, and for `charge_for_pending_refund_disputed` Stripe advises accepting or challenging the dispute instead of refunding).

C28. Signifyd says some returns can qualify for an instant refund while others need the claim or merchandise reviewed first, and that refunds should be triggered by a completed inspection. Before issuing another credit, check that no refund, replacement or bank dispute already exists.
  - Details: A carrier or warehouse scan confirms that a parcel arrived, not what is inside it, so the refund should wait for the completed check. Also look at return reasons, repeat claims, past dispute outcomes, linked accounts (shared devices or payment methods), and the value returned versus kept. Compare claim photos with the listing, fulfilment records and inspection evidence, and watch for AI-altered images. Track refunds issued before inspection that later show discrepancies, and revisit risk thresholds if too many legitimate shoppers end up in extra reviews.
  - Source: Holiday return fraud: Common schemes and prevention strategies, Signifyd, 26 October 2026, https://www.signifyd.com/blog/holiday-return-fraud/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: corrected: the post does not explicitly pair instant refunds with low risk and holds with high risk (that pairing is the researcher's reading, now removed from the claim), and it says to "revisit" thresholds, not to "loosen" them; the check for existing refunds, replacements and disputes is confirmed.

C29. Visa's Compelling Evidence 3.0 (CE 3.0) lets a merchant contest a friendly-fraud dispute (Visa reason code 10.4). The merchant shows two earlier, undisputed payments from the same card that share device or IP data with the disputed one.
  - Details: The two prior payments must fall 120–364 days before the disputed one, and must be paid and undisputed. They must match on two main elements (customer purchase IP; device fingerprint or device ID), or on one main element plus one secondary (shipping address, email, account ID). Device fingerprint plus device ID does not count as a pair. In the Stripe API: `evidence.enhanced_evidence.visa_compelling_evidence_3` with `disputed_transaction` and `prior_undisputed_transactions`; the status is `qualified`, `requires_action` or `not_qualified`. My inference: a delivery platform that logs device and IP per order can contest false "I didn't order this" chargebacks.
  - Source: Visa Compelling Evidence 3.0 disputes, Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/disputes/api/visa-ce3 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026; Visa's own rules document not read.
  - Verified: confirmed (Stripe also requires product descriptions and a `merchandise_or_services` value, excludes validation charges, and must have processed the prior payments itself).

C30. The retail-domain policy in Sierra's τ²-bench makes the agent authenticate the user by email, or by name plus zip code, even when a user ID is given. It also allows one user per conversation and requires an explicit "yes" before any write.
  - Details: Return refunds go to the original payment method or an existing gift card. Gift-card refunds are immediate; others take 5–7 business days. Cancel and modify apply only to pending orders; return and exchange only to delivered ones. The agent makes at most one tool call at a time, and transfers to a human only when a request is out of scope. τ²-bench is a public benchmark, not a production system, but its policy encodes the identity checks, single-customer scoping and refund-destination rules an interviewer will expect.
  - Source: τ²-bench retail domain policy (policy.md), Sierra Research, GitHub main branch (read 16 Nov 2026), https://raw.githubusercontent.com/sierra-research/tau2-bench/main/data/tau2/domains/retail/policy.md [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed (requests about other users must be denied; item modification and exchange can each be used once per order).

**AI-generated evidence and provenance**

C32. Truepic, which sells controlled in-app photo capture, warns that AI agents can mass-produce refund claims with fabricated images. It says it runs more than 50 checks on each image at the moment of capture.
  - Details: Company-reported cases: at a large manufacturer, one device was tied to more than 400 retail and return scams that used photos of screens, spoofed locations and rotating contact details. In a small sample, more than 2,000 fraudulent claims were traced to eight US fraud rings, and over USD 1 million of fraud was prevented. Truepic also cites a viral X post (seen by over 1.5 million people) that gave an AI agent a prompt to file refund requests, with generated images, until it had collected USD 1 million; Truepic says it is unclear whether anyone ran it. A companion post argues that detecting fakes after the fact is a weakening defence compared with sealing authenticity at capture.
  - Source: One prompt, a million refunds: Warning on AI-fraud for retailers, Truepic, undated (image file name suggests 24 September 2026), https://www.truepic.com/blog/one-prompt-a-million-refunds-warning-on-ai-fraud-for-retailers [type: company-blog]; Recent news points to authenticity at capture as a critical layer for enterprises, Truepic, undated (published after 15 October 2026, the latest date it cites), https://www.truepic.com/blog/recent-news-points-to-authenticity-at-capture-as-a-critical-layer-for-enterprises [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026; vendor claims not independently checked.
  - Verified: corrected: neither Truepic page shows a publication date, so the 24 September date is inferred from an image file name and the 19 October date could not be confirmed; every figure confirmed.

C33. Since the Pixel 10 launch (announced 20 August 2025, on sale 28 August 2025), Google's Pixel Camera attaches C2PA Content Credentials to every JPEG it captures, not only to AI-edited images. Google says the camera reaches C2PA Conformance Assurance Level 2, the highest level currently defined.
  - Details: C2PA (Coalition for Content Provenance and Authenticity) is the standard behind Content Credentials. Signing keys are generated and stored in Android StrongBox on the Titan M2 security chip, and Android Key Attestation proves that a genuine device and app are requesting certificates. Each key and certificate signs exactly one image ("One-and-Done"), so no two images can be linked. An on-device, offline trusted timestamp is created at the shutter press, so credentials stay verifiable after the certificate expires. Google Photos adds credentials when it edits a JPEG that already carries them, and to any image edited with its AI tools, and shows them in a new section of the About panel. My inference: a support flow can check that a claim photo came from a real camera at a stated time, but a photo without credentials is not proof of fraud, because most devices still lack them.
  - Source: How Pixel and Android are bringing a new level of trust to your images with C2PA Content Credentials, Google Security Blog, 10 September 2025, https://security.googleblog.com/2025/09/pixel-android-trusted-images-c2pa-content-credentials.html [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read via the page's mobile view (?m=1) on 16 Nov 2026.
  - Verified: corrected: the Pixel 10 launched in August 2025, not September (checked https://blog.google/products/pixel/google-pixel-10-pro-xl/, 20 August 2025); the Google Photos scope was narrowed to match the post; the Assurance Level 2, StrongBox/Titan M2, key attestation, One-and-Done and offline timestamp details confirmed.

C34. The C2PA specification site shows version 2.5 as current; the open-source Rust SDK c2pa-rs implements a subset of version 2.4.
  - Details: spec.c2pa.org shows 2.5 (© 2026, no release date; the downloadable PDFs are versions 2.2 and 2.3), alongside a separate Soft Binding API specification. My gloss: soft binding means re-finding credentials by watermark or fingerprint after metadata is stripped. c2pa-rs creates, signs, embeds and validates C2PA manifests and CAWG identity assertions. It is dual-licensed MIT and Apache-2.0 and had 448 GitHub stars on 16 Nov 2026.
  - Source: C2PA Specifications 2.5, C2PA, undated (© 2026), https://spec.c2pa.org/specifications/specifications/2.5/index.html [type: spec]; contentauth/c2pa-rs, Content Authenticity Initiative, read 16 Nov 2026, https://github.com/contentauth/c2pa-rs [type: repo]
  - Confidence: medium. Volatile: yes. Relevance: niche. Verification: index pages only; the spec body was not read.
  - Verified: confirmed (the Soft Binding API link points into the 2.4 folder; crates.io lists the `c2pa` crate at 0.92.2, published 16 November 2026, https://crates.io/api/v1/crates/c2pa).

**Attacks on LLM support agents**

C35. In December 2023, users talked a Chevrolet dealer's ChatGPT-based website chatbot into agreeing to sell a 2024 Tahoe for USD 1 and calling it legally binding. The chatbot vendor, Fullpath, says 99% of about 3,000 attempts to make the bot say silly things failed.
  - Details: The AI Incident Database dates the incident to 18 December 2023, at Chevrolet of Watsonville, California; reports put the vehicle's value at about USD 76,000–81,000. The user's prompt told the bot to agree with anything the customer said. Fullpath's own account says hundreds of hacking attempts all failed, the bot already showed prominent disclaimers, and unspecified new measures were added afterwards. Fullpath does not say whether any offer was honored. Lesson: commitments about prices or refunds must come from systems of record, not from generated text.
  - Source: What really happened when Fullpath's ChatGPT chatbot went viral, Fullpath, 21 December 2023, https://www.fullpath.com/blog/what-really-happened-when-fullpaths-chatgpt-chatbot-went-viral/ [type: company-blog]; Incident 622: Chevrolet Dealer Chatbot Agrees to Sell Tahoe for $1, AI Incident Database, undated, https://incidentdatabase.ai/cite/622/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core. Verification: both read 16 Nov 2026; the original X post was not fetched.
  - Verified: confirmed (the USD 76,000 and USD 81,000 values come from news headlines listed by the database, not from a single confirmed figure).

C37. OWASP's LLM07:2025 (System Prompt Leakage) says a system prompt is neither a secret nor a security control. Its example is a banking chatbot whose prompt reveals transaction limits, giving attackers the thresholds they need to work around.
  - Details: Mitigations: keep credentials, roles and permission structures out of prompts; do not rely on prompts for strict behaviour; add independent guardrails on inputs and outputs; enforce authorization deterministically outside the model; split privileges across agents where needed. It also notes that users can infer many guardrails simply by interacting. Applied to refunds (my inference): never put refund caps or fraud thresholds in the prompt, and assume users will discover them by probing.
  - Source: LLM07:2025 System Prompt Leakage, OWASP GenAI Security Project, 2025, https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the banking example names a daily transaction cap and a total loan ceiling).

C38. OWASP's LLM06:2025 (Excessive Agency) traces harmful agent actions to excess functionality, excess permissions or excess autonomy.
  - Details: The trigger can be a hallucination, a weak model, or prompt injection from a user, a tool or another agent. Recommended controls: offer only narrow, purpose-built tools; act under the user's own identity with least privilege; require human approval for high-impact actions; enforce authorization in the downstream systems themselves. Logging, monitoring and rate limits limit the damage but do not prevent it.
  - Source: LLM06:2025 Excessive Agency, OWASP GenAI Security Project, 2025, https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (OWASP calls the downstream check "complete mediation" and suggests OAuth with narrow scopes for acting in the user's context).

C39. OWASP's LLM10:2025 (Unbounded Consumption) covers three threats. "Denial of wallet" runs up an operator's pay-per-use inference bill. Floods of oversized or variable-length inputs exhaust compute. Model extraction copies the model's behaviour.
  - Details: Mitigations: input size limits, rate limits, per-user quotas, timeouts and throttling, restricted exposure of logits and logprobs, sandboxed network access, anomaly monitoring, and graceful degradation with queue limits. For a support agent (my inference): cap turns, tokens and tool calls per session and per account, and give suspected abusers a lower budget.
  - Source: LLM10:2025 Unbounded Consumption, OWASP GenAI Security Project, 2025, https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed (the entry lists more threat variants than three, including continuous context-window overflow, resource-intensive queries, functional model replication and side channels; the three named here are the ones that matter for a support agent).

C40. OWASP API1:2023, Broken Object Level Authorization (BOLA), is the flaw that lets a caller read or change someone else's records by editing an object ID. The fix is an authorization check in every function that uses a client-supplied ID.
  - Details: Hard-to-guess IDs such as GUIDs help but do not replace the check; automated authorization tests should block deployment when they fail. Applied to the agent (my inference): the order-lookup tool must take the customer ID from the authenticated session, never from model output or user text.
  - Source: API1:2023 Broken Object Level Authorization, OWASP API Security Project, 2023, https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed.

C41. In June 2025, security researchers found that McHire, McDonald's hiring platform built around Paradox.ai's chatbot "Olivia", exposed records on what they put at more than 64 million job applicants. They got in through a default 123456/123456 admin login and an IDOR on applicant IDs.
  - Details: IDOR stands for insecure direct object reference. McHire is used by about 90% of McDonald's franchisees. The endpoint `PUT /api/lead/cem-xhr` accepted a `lead_id`; lowering it returned other applicants' names, emails, phone numbers, addresses, form answers, and auth tokens that exposed chat logs. Timeline: disclosed 30 June 2025 at 5:46 pm ET; the credentials stopped working by 7:31 pm; Paradox.ai confirmed the fix at 10:18 pm ET on 1 July 2025. The 64 million figure is the researchers' own and follows from the sequential ID range (the test applicant's ID was about 64,185,742), so treat it as the size of the exposed set, not a count of records anyone downloaded.
  - Source: McHire / McDonald's chatbot write-up, independent security researchers, July 2025 (undated in the copy read), https://ian.sh/mcdonalds [type: other]
  - Confidence: high. Volatile: no. Relevance: useful (shows enumeration of other people's records through a chatbot's backend). Verification: read 16 Nov 2026.
  - Verified: corrected: "reached records on" reworded to "found exposed", since the write-up reports reachable data rather than 64 million records pulled; added the 90% franchisee share and the 10:18 pm ET confirmation time; endpoint, parameter, credentials and timeline confirmed.

C42. A June 2025 paper proposes six design patterns against prompt injection. Its customer-service-chatbot case names the risk of actions on other users' orders, and advises authentication or limiting each session to one customer's data.
  - Details: Affiliations listed on the paper: Invariant Labs, IBM, EPFL, ETH Zurich, Swisscom, Google, ETH AI Center, AppliedAI Institute for Europe, Microsoft, Kyutai and Lakera. Patterns: action-selector, plan-then-execute, LLM map-reduce, dual LLM, code-then-execute and context-minimization. In the customer-service case, a topic classifier alone is weak, because attackers can mix related and unrelated questions in one prompt. The case applies the action-selector as a stricter filter: an allowlist of requests a benign user might make, matched by embedding similarity, with a matching request executed directly. Context-minimization drops the customer's prompt from the context once the request is issued, so the formatting step sees only the sanitized request and response. The paper has no refund case; the closest is the chatbot's return-filing action.
  - Source: Design Patterns for Securing LLM Agents against Prompt Injections, arXiv 2506.08837, submitted 10 June 2025 (v3 27 June 2025), https://arxiv.org/abs/2506.08837 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core. Verification: HTML version (v3) read 16 Nov 2026.
  - Verified: corrected: in the case study the action-selector matches prompts against an allowlist of benign requests (by embedding similarity) rather than simply limiting the action set; affiliation list completed from https://arxiv.org/html/2506.08837v3; dates, pattern names and the other-users'-orders risk confirmed.

C43. Meta's "Agents Rule of Two" says that until prompt injection can be reliably detected, an agent should not combine three properties without human approval or another reliable check: reading untrusted input, reaching sensitive data or systems, and changing state or communicating outward.
  - Details: Example: a travel assistant that reads untrusted web pages and holds private data needs human confirmation before purchases. Starting a fresh session can also break the combination. My application: a refund agent reads untrusted customer text, sees order and payment data, and moves money, so the refund step must go through a deterministic gate or a person.
  - Source: Agents Rule of Two: A Practical Approach to AI Agent Security, Meta AI, 31 October 2025, https://ai.meta.com/blog/practical-ai-agent-security/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed (the travel assistant also limits web requests to trusted URLs and never visits URLs it builds itself).

C44. The OWASP Top 10 for Agentic Applications (9 December 2025) includes ASI09, Human-Agent Trust Exploitation: confident, polished agent explanations that lead human operators to approve harmful actions.
  - Details: Full list: ASI01 Agent Goal Hijack; ASI02 Tool Misuse; ASI03 Identity & Privilege Abuse; ASI04 Agentic Supply Chain Vulnerabilities; ASI05 Unexpected Code Execution; ASI06 Memory & Context Poisoning; ASI07 Insecure Inter-Agent Communication; ASI08 Cascading Failures; ASI09 Human-Agent Trust Exploitation; ASI10 Rogue Agents. My inference: for refund review queues, show reviewers the raw evidence and risk signals, not only the agent's summary.
  - Source: OWASP Top 10 for Agentic Applications: The Benchmark for Agentic Security in the Age of Autonomous AI, OWASP GenAI Security Project, 9 December 2025, https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: announcement read 16 Nov 2026 (the resource page alone does not list the items).
  - Verified: confirmed (the announcement describes ASI09 only through a one-line example).

C45. Uber found that limiting each agent to explicitly permitted intents and constraints was its most effective agent-security control.
  - Details: Other controls: an AI Registry that records each agent's identity, owner, persona, permitted intents, constraints, dependencies and risk tier; Agent Guard, which intercepts actions at agent and tool-execution boundaries and calls AI Guard, which judges each proposed action, taking multi-turn session history into account, before it proceeds; static, dynamic and semantic vetting of third-party MCP servers and their tool descriptions; prompt provenance and evidence chains that tie privileged actions back to user requests (listed as something Uber is expanding next); replay of recorded interactions against candidate guardrails, and continuous red teaming. Threats covered: direct and indirect prompt injection, tool and memory poisoning, goal hijacking, behavioural drift, hallucinated actions, jailbreaks, unsafe content and sensitive-data exposure. Uber stresses that an agent can be manipulated even when every individual call is authorized. No numbers are published, and refunds are not mentioned.
  - Source: Securing AI Agents: Lessons From Real-World Deployment, Uber Engineering, 6 November 2026, https://www.uber.com/us/en/blog/securing-ai-agents/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: corrected: the session-history check belongs to AI Guard (invoked through Agent Guard's hooks), the registry also records dependencies, and provenance chains are a planned expansion rather than a deployed control; the "most effective" finding confirmed.

C46. Sierra treats "high-precision classification" of user behaviour, such as spotting suspicious activity, as a distinct task in its multi-model agent architecture. Supervisor components enforce guardrails and policies.
  - Details: Sierra picks a model per task based on task-specific evaluations and routes between models automatically. It publishes no fraud model, threshold or metric.
  - Source: Constellation of models: the architecture powering Sierra's agents, Sierra, 3 December 2025, https://sierra.ai/blog/constellation-of-models [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed (the post says agents draw on 15+ frontier, open-weight and proprietary models and fail over when a provider degrades).

C47. Decagon lists identity verification and refund processing among the tasks its Agent Operating Procedures (AOPs) handle "with strict validation". Its platform page advertises detecting customers' "personal agents" and serving them on a dedicated channel with permissions the business controls.
  - Details: AOPs pair natural-language steps with engineer-owned code. The platform page also describes a supervisor model that monitors live conversations, escalation intents for high-risk topics, and Watchtower quality checks after conversations end. Neither page says how personal agents are detected or what they may do.
  - Source: Agent Operating Procedures: Decagon's approach to AI agents for CX, Decagon, 8 April 2025, https://decagon.ai/blog/aop-the-future-of-cx [type: company-blog]; Agent architecture module, Decagon, undated (read 16 Nov 2026), https://decagon.ai/modules/agent-architecture [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: corrected: the blog post's title is "Agent Operating Procedures: Decagon's approach to AI agents for CX" (the URL slug is aop-the-future-of-cx); the supervisor, escalation and Watchtower details come from the platform page only; the quoted features confirmed.

C48. Fin, Intercom's AI customer-service agent, pairs natural-language Procedures with code that enforces written rules, for example checking eligibility, calculating dates and updating records. Fin escalates to a person when its confidence thresholds are not met.
  - Details: Procedures support if/else branching. Teams decide when Fin completes a task and when it escalates, and (per the Trust & reliability page) Procedures can trigger approval steps in multi-step workflows. Simulations replay whole conversations, including sensitive, high-impact cases, before launch, and saved simulations can be rerun after edits to catch regressions. The pages describe no end-user identity-verification method, refund cap or fraud control; the Procedures page even advertises that Fin issues refunds instantly in e-commerce.
  - Source: Procedures, Fin, undated (read 16 Nov 2026), https://fin.ai/procedures [type: docs]; Trust & reliability, Fin, undated, https://fin.ai/trust-reliability [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: corrected: the pages do not say Intercom was renamed Fin (https://fin.ai/ says Fin is natively integrated with Intercom and was launched by Intercom), so "formerly Intercom" was removed; the approvals and confidence-threshold statements are on the Trust & reliability page, not the Procedures page.

**Customers' own AI agents**

C49. Pindrop says it identified 727,000 confirmed AI-agent interactions on its customers' phone lines "in two months"; 94% were labeled "good" agents and 6% "bad". Weekly call volume from Meta's Muse, a personal agent that phones businesses for its users, reached eight times its first week's level by week four.
  - Details: Company-reported. Pindrop tracks 19 bot types, including payer, IVR, nuisance, retail-fraud (refund and item-not-received requests), reconnaissance-fraud, account-takeover and benign bots. Every Muse call matched one of Muse's two registered synthetic voices. Muse data for 9 September to 6 October 2026 (about four weeks, which does not match the "two months" label on the 727K figure): 47% of calls navigate the phone menu by keypad; 64% reach a human agent, after a median of 2 min 01 s in the menu, then 2 min 18 s with the human; financial institutions get the most Muse calls, then healthcare, then retail. The first Muse call Pindrop matched arrived on 9 September 2026; Pindrop says Meta announced an outbound-call beta a week later, on 16 September. Pindrop's advice: recognizing an AI voice does not identify the customer. Verify the human behind the agent and the scope of their delegation (a balance check carries far less risk than changing a payout address), and re-authenticate whoever takes over the call. Total call volume is not given, so the agent share of all calls cannot be computed.
  - Source: Inside the detection of Meta Muse, Pindrop, 9 October 2026, https://www.pindrop.com/resources/article/inside-the-detection-of-meta-muse [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: corrected: "banks" changed to "financial institutions"; noted that the 727K figure's "two months" label does not match the four-week Muse window; added the 9 September first-call date; other figures confirmed.

C50. Pindrop reports that AI-driven fraud in its data rose 1,210% during 2025, against 195% for non-AI fraud, and that 1 in 80 callers in its summer 2026 product data was an AI agent.
  - Details: Company-reported. "AI fraud" is not defined; the data cover January–December 2025; no sample is stated. The report also says AI fraud at major retail customers rose 330% in two months (based on aggregated 2025 retail data, exact months not given) and that fraudsters automate refund scams at scale, without describing tactics. The 1-in-80 figure comes from Pindrop's home page (footnote: Pindrop product data, summer 2026), not from the 2025 report. The home page also cites a 1,680% spike in AI attacks (footnoted to fall 2024 to spring 2026 data) next to a chart whose alt text reads 13.9x; the two figures do not match. A separate Wakefield Research survey for Pindrop found that 1 in 4 organizations hit by a deepfake attack lost USD 1 million or more in a single incident; it covered 250 US security leaders at organizations with at least 1,000 staff, fielded 11–22 June 2026, margin ±6.2 points at 95% confidence.
  - Source: The Year Trust Broke: Inside the 2025 AI Fraud Spike, Pindrop, undated on the page (the resources listing gave 4 February 2026), https://www.pindrop.com/resources/report/the-year-trust-broke-inside-the-2025-ai-fraud-spike [type: other]; The Deepfake Readiness Index, Pindrop, undated on the page (the listing gave 28 September 2026), https://www.pindrop.com/resources/report/deepfake-readiness-index [type: other]; Pindrop home page, read 16 Nov 2026, https://www.pindrop.com/ [type: company-blog]
  - Confidence: medium (vendor figures with thin definitions). Volatile: yes. Relevance: useful. Verification: report dates come from Pindrop's resources listing; full reports gated.
  - Verified: corrected: neither report page shows a publication date (the listing dates were not re-checked); the 1-in-80 figure was re-attributed to the home page; the 330% figure is from 2025 data; all numbers confirmed.

C51. Version 1.0 of the Personal Agent Protocol ("Poppy") was released on 13 November 2026. It is an open standard, developed by Meta and Sierra with industry partners, for how consumers' personal agents connect to companies. It is on for everyone who uses Meta's Muse agent, and Shopify has enabled it for every merchant.
  - Details: Announced 6 October 2026 with Genesys, Instinct, Rocket, Shopify, Stripe and Walmart; the 1.0 post lists the initial design partners as Meta, Genesys, Instinct, NiCE, Rocket, Shopify, Stripe and Walmart. A 9 October update added 35 design partners, including Bank of America, OpenAI, Visa and United Airlines; by 1.0, 60 more had joined, for more than 100 in all. Customers choose read-only or write access; companies choose which routes (their website, APIs such as MCP or OpenAPI, or their own agent) and which capabilities to expose. From the specification: sign-in uses the OAuth 2.0 authorization-code grant with PKCE (a device grant also exists); the agent's `client_id` is an HTTPS URL that serves its metadata, and the client authenticates at the token endpoint with `private_key_jwt` (companies must accept ES256 and PS384); a company MAY bind refresh tokens to a DPoP key; API, conversation and extension requests (but not discovery or OAuth requests) carry a `Poppy-Session` JWT signed by a delegated key whose delegation lasts at most 24 hours and which serves one user only; `auth.scope_hints` mark each scope's `changes` as `none`, `reversible` or `irreversible` (unknown values count as irreversible) and flag `personal_data`; rate limits use HTTP 429 with `Retry-After`; signing requests with Web Bot Auth (RFC 9421 HTTP message signatures) is a SHOULD. The parts read contain no refund- or dispute-specific rules.
  - Source: Introducing Personal Agent Protocol, Sierra, 6 October 2026, https://sierra.ai/blog/introducing-personal-agent-protocol [type: company-blog]; Releasing Personal Agent Protocol 1.0, Sierra, 13 November 2026, https://sierra.ai/blog/releasing-poppy [type: company-blog]; Personal Agent Protocol 1.0 specification, undated, https://personalagentprotocol.org/docs/1.0/spec [type: spec]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read the first 100,000 characters of the spec; the Operations extension (approvals) and section 10 (security considerations) were not read.
  - Verified: corrected: the session JWT is not sent on discovery or OAuth requests (it was "every request"); DPoP binding of refresh tokens is optional; partner counts updated (NiCE among the initial partners, more than 100 at 1.0); "led by" softened to "developed by Meta and Sierra with industry partners", as the announcement does not name a lead.

C52. Forter's network data (23 July to 16 November 2026) show agentic orders in November averaging USD 204, 2.3 times the USD 89 average for human orders on the same sites. Meta's Muse places 2.9 times as many orders a day as ChatGPT and Google agents combined.
  - Details: Company-reported. Agentic orders grew 67% month over month. OpenAI agents placed 80–92% of agentic orders each week in August. Commerce protocols carried 1.2% of agentic orders in the week of 17 August and 80.5% in the week of 2 November. 30% of agentic orders are USD 50 or less. "Human" orders are all other orders at sites that had an agentic order in the previous 14 days. No fraud, refund or ATO rates are given for agent orders. A Forter post of 12 October 2026 warns of malicious agents built on stolen identities and of hijacked legitimate agents ("agent takeover"). It reports that automation-driven fraud doubled over two months (undefined) and advises against blanket blocking of automated traffic.
  - Source: AI Agent Order Data: Agentic Commerce on Forter's Network, Forter, 16 November 2026, https://www.forter.com/blog/ai-agent-order-data/ [type: company-blog]; Agentic Commerce Is Here. So Are the Fraudsters Using It., Forter, 12 October 2026, https://www.forter.com/blog/agentic-commerce-trust/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: corrected: the USD 204 average covers November to date, not the whole July–November window; added the rise in protocol share to 80.5% by the week of 2 November; other figures confirmed.

C53. Signifyd describes "Know Your Agent" (KYA) checks as establishing which AI agent is acting, for whom and with what authority. It warns that a verified agent does not make a transaction safe, because an account takeover can make an authorized agent's purchase fraudulent.
  - Details: Signals: agent identity and provenance; authorization and intent (signed authorization records or mandates); scope and delegation limits (spending caps, expiry, revocation, OAuth-style permissions). Named approaches: Web Bot Auth, Visa's Trusted Agent Protocol, Mastercard Agent Pay and Verifiable Intent, Google's AP2 and the Personal Agent Protocol. Company-reported: e-commerce sales that began with AI-assisted search rose 815% year over year in the first half of 2026. No agent-fraud rates are given.
  - Source: What is Know Your Agent (KYA)? AI fraud signals explained, Signifyd, 21 October 2026, https://www.signifyd.com/blog/know-your-agent/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026; it does not cover agents filing refunds.
  - Verified: confirmed.

C54. ChatGPT Wallet (13 November 2026) names Forter, Riskified, Sardine and Signifyd as fraud-prevention partners. Each purchase needs the user's biometric approval and creates an authorization record, and the merchant receives a network token rather than card details.
  - Details: Payment partners: Adyen, Checkout.com and Stripe. Merchants can recognize ChatGPT agents' signed requests via Web Bot Auth. Users keep their card's dispute protections; merchants keep control of returns and customer service. Future versions may allow pre-approved spending within caps. Signifyd's same-day post says it gives instant decisions on agent orders using data on the agent and the human behind it, without technical detail.
  - Source: Introducing ChatGPT Wallet, OpenAI, 13 November 2026, https://openai.com/index/introducing-chatgpt-wallet/ [type: company-blog]; Signifyd collaborates with OpenAI to help protect ChatGPT Wallet transactions, Signifyd, 13 November 2026, https://www.signifyd.com/blog/signifyd-collaborates-with-openai-to-help-protect-chatgpt-wallet-transactions/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: confirmed (the approval check is "Face ID or a fingerprint scan" or similar; pre-approved spending with limits is described as a future expectation, not a feature).

**Account takeover and verification**

C55. NIST SP 800-63B-4 classes one-time codes sent over the phone network (SMS or voice) as "restricted". It tells verifiers to weigh risk signals such as device swaps, SIM changes and number porting, and treats changing the registered phone number as binding a new authenticator.
  - Details: The web version is dated 26 August 2025 and supersedes SP 800-63B. Verifiers must make alternatives to the phone channel available. At AAL2 (authentication assurance level 2) a phishing-resistant option must be offered; manually typed OTP and out-of-band codes are not phishing-resistant. AAL2 reauthentication: overall timeout of 24 hours or less and inactivity timeout of 1 hour or less (both SHOULD). AAL3 needs non-exportable keys, with at most 12 hours overall and 15 minutes of inactivity. Syncable authenticators (passkeys) are allowed up to AAL2. Lost or compromised authenticators must be revocable immediately.
  - Source: NIST SP 800-63B-4, Digital Identity Guidelines: Authentication and Authenticator Management, NIST, 26 August 2025 (web version), https://pages.nist.gov/800-63-4/sp800-63b.html [type: spec]
  - Confidence: high. Volatile: no. Relevance: core. Verification: first 100,000 characters read; section 4 (account recovery and change notifications) not read.
  - Verified: confirmed (setting an AAL2 overall timeout is a SHALL, while the 24-hour and 1-hour values are SHOULDs; the AAL3 12-hour limit is a SHALL and the 15-minute limit a SHOULD; syncable authenticators are barred from AAL3, which is why they top out at AAL2; section 4 has now been read, see V3).

C56. In Intercom's Messenger identity verification, the business's server computes an HMAC `user_hash` for each logged-in user, and an enforced Messenger rejects requests without a valid hash. That stops one user impersonating another in chat; Intercom now marks the method deprecated in favour of JWTs.
  - Details: The hash can be based on user ID or email (user ID wins if both are sent). The secret stays on the server, never in the app or in client code, and can be rotated without downtime. Turning enforcement off makes impersonation possible again.
  - Source: Set up identity verification for web and mobile, Intercom Help, 21 August 2026, https://www.intercom.com/help/en/articles/183-set-up-identity-verification-for-web-and-mobile [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core (this is what "authenticated in-app chat" means in practice). Verification: read 16 Nov 2026; the JWT articles were not read.
  - Verified: confirmed (the page does not name the hash function; no-downtime rotation applies when the customer rotates the secret, while an Intercom-run rotation can briefly let users connect unverified).

C57. Sift projected USD 17 billion in account-takeover losses for 2025, and its report teaser says 75% of consumers quit a brand after an account takeover.
  - Details: Company-reported, Q3 2025 Digital Trust Index summary; definitions, samples and period are not shown (gated). For a second source on ATO growth, Signifyd's network shows ATO up 78% in North America in January–April 2026, year over year (C6).
  - Source: Q3 2025 Digital Trust Index: Account Takeovers in the Era of Agentic AI, Sift, Q3 2025 (undated page), https://sift.com/resources/index-reports/q3-2025-digital-trust-index-account-takeovers-in-the-era-of-agentic-ai/ [type: other]
  - Confidence: low. Volatile: yes. Relevance: useful. Verification: summary page only.
  - Verified: confirmed (page metadata gives publication on 17 September 2025; the 75% appears only as a bullet naming what the report covers).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes |
|---|---|---|---|---|---|---|
| τ²-bench (sierra-research/tau2-bench) | https://github.com/sierra-research/tau2-bench | Benchmark for agents that use tools and talk to simulated users; its retail policy encodes authentication, explicit confirmation and refund destinations | 2.0.0, 2026-10-19 (CHANGELOG.md; also lists 1.0.1, 2026-07-15); GitHub Releases list empty | MIT | ~2.5k, 16 Nov 2026 | Domains: mock, airline, retail, telecom, banking_knowledge, intake. 2.0 adds τ-i18n (multilingual text and voice); 2.0 scores are not comparable with 1.x. Verified 16 Nov 2026 against the repo page and https://raw.githubusercontent.com/sierra-research/tau2-bench/main/CHANGELOG.md |
| c2pa-rs | https://github.com/contentauth/c2pa-rs | Rust SDK that creates, signs, embeds and validates C2PA manifests | crate `c2pa` 0.92.2, published 16 Nov 2026 (crates.io); GitHub Releases section empty | MIT and Apache-2.0 | 448, 16 Nov 2026 | Implements a subset of C2PA 2.4; also CAWG identity assertions. Verified via the repo page and https://crates.io/api/v1/crates/c2pa |
| C2PA specification | https://spec.c2pa.org/specifications/specifications/2.5/index.html | Content-provenance standard behind Content Credentials | 2.5 (no date shown; © 2026) | published specification | n/a | Separate Soft Binding API spec (link points into the 2.4 folder); PDFs offered only for 2.2 and 2.3. Verified 16 Nov 2026 |
| Personal Agent Protocol ("Poppy") | https://personalagentprotocol.org/docs/1.0/spec | Protocol for personal agents to sign in to and act with companies (OAuth, signed sessions, scope hints) | 1.0, 13 Nov 2026 (release post; the spec page itself is undated) | not stated | n/a | On for all Meta Muse users; Shopify enabled it for every merchant; more than 100 design partners. Verified 16 Nov 2026 |
| Stripe Radar | https://docs.stripe.com/radar/rules | Payment-fraud scoring and rules (allow, block, review, request 3DS), review queue, traffic allocation and shadow mode | hosted service | proprietary | n/a | Estimated false-positive rate per block rule; also a refund-abuse risk level and a bot score (V1, V5). Verified 16 Nov 2026 |
| Signifyd | https://www.signifyd.com/ | Commerce fraud and abuse decisions, including returns and INR/INAD abuse and agent checks | hosted service | proprietary | n/a | ChatGPT Wallet partner (confirmed on OpenAI's post); State of Fraud 2026 |
| Forter | https://www.forter.com/ | Identity-based fraud and abuse decisions; agent-order analytics | hosted service | proprietary | n/a | ChatGPT Wallet partner (confirmed); recommends person-level limits |
| Riskified (Policy Protect, Dynamic Returns) | https://www.riskified.com/ | Policy-abuse and return decisions by customer risk | Dynamic Returns announced c. Jan 2026 (known only through news; see C5) | proprietary | n/a | ChatGPT Wallet partner (confirmed); riskified.com and its investor site returned 403 again on 16 Nov 2026 |
| Ravelin | https://www.ravelin.com/ | Payment-fraud and refund-abuse detection; Deliveroo writes its 3DS rules in it | hosted service | proprietary | n/a | 2026 refund-abuse and retail surveys (confirmed); Deliveroo link confirmed |
| Sift | https://sift.com/ | Fraud decisioning with consortium risk scores and manual-review tools | hosted service | proprietary | n/a | Digital Trust Index reports (confirmed); the product description itself was not separately checked |
| Sardine | https://www.sardine.ai/ | Fraud and compliance platform | hosted service | proprietary | n/a | ChatGPT Wallet partner (confirmed); not researched further |
| Truepic | https://www.truepic.com/ | Controlled in-app capture with authenticity checks for claims photos | hosted service | proprietary | n/a | Says it runs 50+ checks per image (company-reported, confirmed on its post) |
| Pindrop | https://www.pindrop.com/ | Voice liveness, deepfake and AI-agent detection for contact centres | hosted service | proprietary | n/a | Detects Meta Muse calls; 19 bot types; AI Voice Consortium of 5,000+ voices checked by its BotStopper product (confirmed) |

## Case studies

**Uber fraud platform: Mastermind, Project RADAR and graph learning**
- What it does: Makes real-time fraud decisions at about two dozen user events (covering payment fraud, account takeover, collusion and promotion abuse), and spots new attacks in time series of losses.
- Architecture: A feature-aggregation service feeds ML risk scores to the Mastermind rules engine, whose rules each have a property, predicates and actions; synchronous actions return to the caller and asynchronous ones go to a fraud-actions service. RADAR forecasts hourly order series with Orbit KTR, projects losses to full maturity, files anomalies as Jira tasks, mines candidate rules with FP-Growth and sends them for analyst approval before they reach Mastermind. An experimental RGCN (relational graph network) scores collusion between riders and drivers.
- Human review: Analysts approve generated rules. New rules run first in Evaluate mode, which logs hits without acting.
- Evaluation: Shadow (Evaluate) mode; precision filtering of candidate rules on full data; the RGCN was tested offline (4 months of training data, 6 weeks of test data).
- Reported numbers (Uber): 300 rules in 30 ms; "thousands" of rules; RGCN +15% precision, not deployed.
- Lessons: Rules decay within weeks as fraudsters adapt. Chargeback labels arrive late, so losses must be projected forward. Analysts keep false positives away from users.
- Dates and URLs: 2017–2022. https://www.uber.com/blog/mastermind/ ; https://www.uber.com/blog/project-radar-intelligent-early-fraud-detection/ ; https://www.uber.com/blog/fraud-detection/
- Verified: confirmed (the Mastermind post names payment fraud, account takeover, driver-partner/rider collusion and promotion abuse).

**Grab Trust platform: Griffin rule engine and Counter service**
- What it does: Runs fraud rules on bookings and payments, fed by velocity counters.
- Architecture: Python rules written in a web UI; checkpoints with default treatments (Pass, Decline, Hold). Counters are computed from streams into ScyllaDB in 15-minute, 1-hour and 1-day buckets.
- Human review: Production rule changes need two people; every change is versioned and can be rolled back quickly.
- Evaluation: Shadow mode, then a percentage rollout from 1% to 100%.
- Reported numbers (Grab): 100K+ QPS at peak on six EC2 instances; under 6 ms per prediction; counter p99 read under 150 ms; a "total counter saved to storage tier" of about 4k (unit not stated).
- Lessons: A worked example counts driver-passenger pairs to catch self-dealing promo abuse. The same pattern fits counting refund claims per person, device or card across chat sessions.
- Dates and URLs: October 2019. https://engineering.grab.com/griffin ; https://engineering.grab.com/using-grabs-trust-counter-service-to-detect-fraud-successfully
- Verified: corrected: "about 4K counters" replaced by the post's unitless "total counter saved to storage tier" figure, and "one-click rollback" by "quick rollback" (see C20, C21).

**Airbnb targeted friction**
- What it does: Applies verification friction instead of outright blocks to bookings the chargeback model scores as risky.
- Architecture: An ML chargeback model plus a threshold chosen by minimizing a loss. Friction options are micro-authorization and billing-statement upload.
- Evaluation: An imbalanced A/B test (95/5) measures good-user dropout; the split is reversed to measure how many fraudsters the friction stops.
- Reported numbers: Illustrative only. Friction minimized loss at about 3 against about 6 for blocking.
- Lessons: Friction beats blocking when most flagged users are honest. Thresholds are tightened fast and relaxed slowly.
- Date and URL: 6 Feb 2018. https://medium.com/airbnb-engineering/fighting-financial-fraud-with-targeted-friction-82d950d8900e
- Verified: confirmed (Airbnb also sets thresholds slightly tighter than the loss optimum to capture the deterrent effect; see C25).

**Deliveroo 3DS rule experimentation**
- What it does: A food-delivery platform measured the business value of each 3D Secure trigger rule.
- Architecture: Rules live in Ravelin. Tags split users into a control group (rule on) and a treatment group (exempt).
- Evaluation: Large A/B tests in Q4 2022, judged with a cost-benefit equation (profit and fees saved against extra chargebacks and compensation).
- Reported numbers (Deliveroo): 3DS rate down nearly 40% with no added fraud risk.
- Lessons: ML models have lower false-positive rates than manual rules. Rules decay and need regular review.
- Date and URL: 17 May 2023. https://deliveroo.engineering/2023/05/17/3ds-optimisation.html
- Verified: confirmed.

**Chevrolet of Watsonville and Fullpath chatbot (failure case)**
- What it does: A ChatGPT-based sales and service chatbot on a car dealer's website.
- Architecture: An LLM with disclaimers. The post describes no deterministic pricing guardrail.
- What happened: A user's instruction to agree with everything produced a "deal" for a 2024 Tahoe at USD 1.
- Reported numbers (Fullpath): About 3,000 attempts to make the bot say silly things, 99% of them repelled; hundreds of hacking attempts, all of which failed.
- Lessons: A 1% failure rate on a viral attack is enough for public embarrassment. Offers and prices must come from systems of record.
- Dates and URLs: 18–21 Dec 2023. https://www.fullpath.com/blog/what-really-happened-when-fullpaths-chatgpt-chatbot-went-viral/ ; https://incidentdatabase.ai/cite/622/
- Verified: confirmed.

**Air Canada website chatbot (failure case)** [secondary]
- What happened: The chatbot misstated the bereavement refund policy, and the airline refused the refund.
- Outcome: A British Columbia tribunal held the airline liable for negligent misrepresentation and rejected the "separate legal entity" defence; about C$812 in total (amount unverified).
- Lessons: The company is bound by what its agent says. Quote only retrieved policy, and never improvise eligibility.
- Date and URL: 14 Feb 2024. https://en.wikipedia.org/wiki/Moffatt_v._Air_Canada (the decision pages returned 403)
- Verified: unverified from a primary source; the decision text was unreachable again on 16 Nov 2026, so the claim behind this case (C36) moved to Dropped or unverified claims. Use it only with the [secondary] tag and without an award amount.

**McHire and Paradox.ai (failure case)**
- What it does: An applicant-intake chatbot and admin back end used by about 90% of McDonald's franchisees.
- What happened: A default admin login plus an IDOR on `lead_id` exposed applicant records and chat tokens across an ID range of about 64 million.
- Reported numbers (researchers): Fixed within about a day of disclosure (30 June to 1 July 2025).
- Lessons: Chatbot back ends need object-level authorization on every record. Weak admin credentials undo any LLM guardrail.
- Date and URL: Jun–Jul 2025. https://ian.sh/mcdonalds
- Verified: corrected: added the 90% franchisee share; Paradox.ai confirmed the fix at 10:18 pm ET on 1 July 2025 (see C41).

**DoorDash: AI-faked proof of delivery (courier fraud)** [secondary]
- What happened: A driver apparently marked an order delivered at once and submitted an AI-generated photo of the order at the door; another customer reported the same driver name doing the same.
- Response (DoorDash, as quoted): The account was permanently removed and the customer made whole; DoorDash cited a mix of technology and human review.
- Lessons: Delivery photos are evidence that can be forged. A photo alone should not defeat an INR claim; pair it with GPS, timestamps, in-app capture and courier history.
- Dates and URL: 27 Dec 2025 (incident) and 4 Jan 2026 (report). https://techcrunch.com/2026/01/04/doordash-says-it-banned-driver-who-seemingly-faked-a-delivery-using-ai/
- Verified: unverified from a primary source; the details match TechCrunch, but DoorDash's statement exists only as quoted there, so C14 moved to Dropped or unverified claims. Use it only with the [secondary] tag.

**Boll & Branch and Bogg: AI-edited damage photos** [secondary]
- What happened: Customers submitted AI-generated or edited damage photos, one with a visible AI watermark and one a duplicate with added damage.
- Response: Requests for more proof (a FaceTime call, video), requiring the product back on suspicious claims, standard wording for such cases, and watching purchase and return history.
- Lessons: Asking for extra verification deters most of these claims; human reviewers spot artefacts, but at a cost.
- Dates and URLs: Mar 2026. https://www.modernretail.co/technology/from-boll-branch-to-bogg-brands-are-battling-a-surge-of-ai-driven-return-fraud/ ; https://www.pymnts.com/news/retail/2026/ai-generated-damage-claims-trigger-retail-crackdown-on-return-fraud/
- Verified: unverified from a primary source; the details match both articles, but the brands' own posts were not reached, so C31 moved to Dropped or unverified claims. Use it only with the [secondary] tag.

**Pindrop detecting Meta Muse personal-agent calls**
- What it does: Voice liveness and bot detection in contact centres, now classifying AI agents as good or bad.
- Architecture: Real-time audio liveness analysis, plus a consortium of more than 5,000 registered AI voices that its BotStopper product checks calls against.
- Reported numbers (Pindrop): 727K confirmed AI-agent interactions, labelled "in two months" (94% good, 6% bad); Muse calls up 8x in four weeks; 64% of Muse calls reach a human.
- Lessons: Detecting an agent is not authentication. Verify the human behind it and the scope of what it may do before risky actions.
- Date and URL: 9 Oct 2026. https://www.pindrop.com/resources/article/inside-the-detection-of-meta-muse
- Verified: corrected: the "two months" label sits beside a Muse analysis window of only 9 September to 6 October 2026, and the data cover Pindrop customer organizations (see C49).

**Riskified Dynamic Returns** [secondary]
- What it does: Chooses return and refund treatment from each customer's risk: an instant refund, a replacement shipped first, or changed options.
- Reported numbers (Riskified, via news): Analysis of more than 1M refund claims found about a quarter of refund dollars abusive; one retailer instantly approved more than half of loyal customers' returns, CSAT rose more than 20%, and over 97% of early refunds were followed by real returns.
- Lessons: Provisional, instant refunds for trusted customers are safe when the risk model is good, and they raise satisfaction.
- Date and URL: c. Jan 2026. https://www.ynetnews.com/tech-and-digital/article/r11d2dmhwl
- Verified: unverified from a primary source; Riskified's own release and site returned 403 again, so C5 moved to Dropped or unverified claims. The figures match Ynetnews, and PYMNTS (3 March 2026) repeats the headline numbers.

## Interview questions

1. **Where does the refund decision live in your support-agent design, and what exactly does the LLM see?** (medium)
   - The refund tool calls a refund service. The service applies policy, a risk score, velocity counters and the evidence, and returns an outcome: approve to the original payment method, approve as credit, request evidence, hold, human review or deny.
   - The LLM receives only the outcome and a customer-safe reason code. Scores, thresholds and the signal that fired stay out of the prompt and the response (OWASP LLM07; Stripe's generic-decline guidance).
   - The customer ID comes from the authenticated session, never from model arguments (BOLA). The call carries an idempotency key (Stripe's model: V2), and caps are enforced in the service.
   - Cite Meta's Rule of Two: this agent reads untrusted input, sees private data and moves money, so it needs a deterministic gate.
2. **A customer says, "the courier promised me a full refund." What does the agent do?** (easy)
   - Neither confirm nor deny the promise. Check the order record (delivery events, photo, GPS, any courier-chat log).
   - File the claim through the refund service with that context, and relay the outcome.
   - Never state policy that was not retrieved: the company can be held to what the agent says (Air Canada, C36, secondary; see Dropped or unverified claims).
   - False claims break the terms (DoorDash §5(x)). Do not accuse the customer; route it through the normal decision.
3. **How would you catch someone probing refund thresholds across many chats and accounts?** (hard)
   - Count claims per linked identity (device, payment fingerprint, address, phone), not per session, across several windows (Grab-style 15-minute, 1-hour and 1-day buckets, plus 30 days).
   - Use a claim-value budget per identity, and flag repeated just-under-threshold claims.
   - Give the same outcome however the request is phrased. Keep thresholds out of prompts, and consider small randomization.
   - Apply Forter-style person-level limits, session rate limits (LLM10), and graph features for rings. A processor-level signal such as Stripe's refund-abuse risk level (V1) adds cross-merchant history.
4. **Denied refunds produce no labels. How do you measure false positives?** (hard)
   - Approve a small random holdout of claims that would have been denied (low value), to estimate precision counterfactually; Stripe says it estimates block-rule false-positive rates from experiments across its network (C22).
   - Measure friction dropout with Airbnb's imbalanced A/B test.
   - Track the appeal overturn rate, audited samples, and CSAT, churn and order frequency of denied versus approved cohorts.
   - Put it all into a loss function that weighs abuse loss against lost customer lifetime value.
5. **Customers' personal AI agents start contacting support to file claims. Block them?** (medium)
   - No. Pindrop labels 94% of the agents it sees as good, and Forter advises against blanket blocking.
   - Identify the agent (Web Bot Auth signatures, the Personal Agent Protocol's `client_id` and `private_key_jwt`) and verify the human behind it (OAuth sign-in).
   - Limit what it may do: read-only versus write, with refunds and payout changes marked irreversible and needing the user's confirmation.
   - Run the same risk model with agent features added, on a separate channel (Decagon). A high bot score means automation, not fraud (Stripe, V5).
6. **Fraudsters start sending AI-generated photos of spilled or missing food. What evidence pipeline do you build?** (medium)
   - For risky or high-value claims, accept only photos taken with the in-app camera, not gallery uploads.
   - Verify C2PA credentials where present (Pixel 10 signs every JPEG), and run forensics and near-duplicate checks across claims.
   - Cross-check with courier evidence and restaurant packing data, and send ambiguous cases to review.
   - Missing credentials are not proof of fraud, and food usually cannot be returned for inspection.
7. **An attacker in a hijacked account asks the agent to send a refund to a new card and to change the email. Which controls stop this?** (medium)
   - Refunds go only to the original method (Stripe) or as non-cashable credit (DoorDash, Instacart).
   - The agent has no tool to change payout destinations or credentials. Profile changes need step-up authentication, preferably phishing-resistant, because NIST classes SMS as restricted.
   - Add a cooling-off period (a design choice, not a sourced rule) and notify the old contact details; NIST requires notice of a new authenticator through a channel independent of the change (V3).
   - Watch for ATO signals: new device, SIM change, unusual location.
8. **What goes on the launch dashboard for the refund agent, and what alerts?** (medium)
   - Refunds per 1,000 orders; refund dollars as a share of GMV; outcome mix (auto-approve, evidence, hold, review, deny).
   - Evidence-request completion; review-queue size, latency and precision; appeal overturns.
   - CSAT by outcome, churn among denied customers, repeat-claim rate.
   - Rule hit rates and decay (Stripe rule metrics); tokens and tool calls per session; injection attempts flagged.
   - RADAR-style anomaly detection on refund rates by restaurant, courier, region and claim type.
9. **How do you keep human reviewers from rubber-stamping the agent's recommendation?** (hard)
   - The risk is OWASP ASI09 (human-agent trust exploitation). Show raw evidence and signals first, then the agent's summary.
   - Blind-review a sample without the recommendation, and track reviewer-agent agreement and later overturns.
   - Seed known-bad cases, rotate queues, and feed outcomes back into training (review outcomes can be captured as events, as Stripe's `review.closed` reasons show: V6).

## Common misconceptions

- **Mistake:** Put the refund cap in the system prompt and let the model decide within it.
  - **Correction:** Prompts leak, and users infer limits by probing. Enforce caps and authorization in a deterministic service, and give the model narrow tools.
  - **Source:** OWASP LLM07:2025 and LLM06:2025 (C37, C38); Meta, Agents Rule of Two (C43).
- **Mistake:** A disclaimer protects the company from what its bot says.
  - **Correction:** The Air Canada tribunal is reported to have held the airline to its chatbot's answer. Fullpath's chatbot showed disclaimers and still went viral for a USD 1 "deal".
  - **Source:** Moffatt v. Air Canada (C36, secondary only; see Dropped or unverified claims); Fullpath (C35).
- **Mistake:** The safest policy blocks or denies anything suspicious.
  - **Correction:** False positives lose customers: 33% in Stripe's cited survey would not return after a false decline. In Airbnb's model, friction roughly halved loss compared with blocking. Deliveroo cut 3DS checks by nearly 40% with no added fraud.
  - **Source:** C24, C25, C26.
- **Mistake:** A delivery photo settles an "it never arrived" dispute.
  - **Correction:** Couriers can fake or reuse photos, as in the reported DoorDash case of December 2025. Combine photos with GPS, timestamps, in-app capture and courier history.
  - **Source:** C14 (secondary only; see Dropped or unverified claims), C16.
- **Mistake:** AI-image detectors will catch fake evidence.
  - **Correction:** Vendors argue that provenance at capture is the stronger layer and that detection after the fact is weakening. Missing credentials prove nothing, since only recent devices such as Pixel 10 sign every photo.
  - **Source:** Truepic (C32); Google (C33).
- **Mistake:** Automated or AI-agent traffic is fraud and should be blocked.
  - **Correction:** Most agents seen in contact centres are legitimate (94% "good" per Pindrop). The task is to verify the human and the delegated scope. Stripe likewise says a high bot score means a bot probably made the payment, not that it is fraudulent.
  - **Source:** Pindrop (C49); Forter (C52); Signifyd (C53); Personal Agent Protocol (C51); Stripe bot score (V5).
- **Mistake:** An SMS one-time code is strong step-up authentication.
  - **Correction:** NIST classes SMS and voice codes as restricted and not phishing-resistant, and asks verifiers to watch for SIM changes and porting.
  - **Source:** NIST SP 800-63B-4 (C55).
- **Mistake:** Sending a refund wherever the customer asks is good service.
  - **Correction:** It is the classic way to cash out a hijacked account. Stripe refunds only to the original method, and DoorDash and Instacart credits cannot be cashed out.
  - **Source:** C27, C11, C12.
- **Mistake:** You can measure a fraud model's precision on the claims it denied.
  - **Correction:** Denied claims have no outcome. You need counterfactual estimates or randomized holdouts.
  - **Source:** Stripe primer (C24); Airbnb (C25); Stripe Radar's experiment-based false-positive estimates (C22).
- **Mistake:** Once tuned, a fraud rule stays good.
  - **Correction:** Rules decay within weeks as fraudsters adapt. Use shadow mode, gradual rollout and regular review.
  - **Source:** Uber Mastermind (C17); Deliveroo (C26); Grab Griffin (C20); Stripe Radar (C22).

## What changed recently

- **AI-generated evidence went mainstream (Dec 2025 to 2026).**
  - A DoorDash driver apparently faked a delivery photo (December 2025; news report only, C14).
  - Brands such as Boll & Branch and Bogg reported AI-edited damage photos (March 2026; news reports only, C31).
  - Signifyd links a 49% rise in North American INAD claims (January–April 2026) to AI images.
  - Truepic warns that agents can mass-produce claims (post undated; image file name suggests September 2026).
  - Older fraud material that treats photos as reliable proof is now out of date.
- **Camera provenance shipped at scale.** Pixel 10 (on sale since 28 August 2025; Google described the design on 10 September 2025) signs every JPEG with C2PA credentials at Assurance Level 2, and the C2PA site now shows specification 2.5.
- **Customers' own agents arrived.**
  - Meta Muse began phoning businesses (Pindrop matched its first Muse call on 9 September 2026); Pindrop counted 727K agent interactions, labelled as two months' worth, and says 1 in 80 callers is an AI agent (summer 2026 product data).
  - The Personal Agent Protocol reached 1.0 on 13 November 2026, with more than 100 design partners, and Shopify has turned it on for all its merchants.
  - Decagon serves personal agents on a dedicated channel.
  - Forter published agent-order data on 16 November 2026, and Signifyd described Know Your Agent checks (October 2026).
- **Agent payments came with named fraud partners.** ChatGPT Wallet (13 November 2026) brings per-purchase biometric approval, authorization records and network tokens, with Forter, Riskified, Sardine and Signifyd.
- **Payment processors added abuse signals.** Stripe Radar now offers a refund-abuse risk level and a refund-abuse risk control, with refund-time enforcement in preview, and a bot score for automated payments (V1, V5).
- **Security guidance for agents matured.** New guidance includes the OWASP LLM Top 10 2025 (LLM07 System Prompt Leakage, LLM10 Unbounded Consumption), Meta's Agents Rule of Two (October 2025), the OWASP Top 10 for Agentic Applications (December 2025) and Uber's agent-security lessons (November 2026).
- **Authentication guidance tightened.** NIST SP 800-63B-4 (web version dated August 2025) restricts SMS and voice codes and requires a phishing-resistant option at AAL2. Intercom now marks its HMAC identity verification as deprecated in favour of JWTs.
- **Refund abuse overtook chargebacks as the main first-party concern.** Ravelin's 2026 survey ranks refund abuse above fraudulent chargebacks in impact, the MRC's 2026 survey has 57% of merchants seeing more refund and policy abuse, and Forter reports false INR claims up 30%.

## Open issues

- **Food-delivery refund-abuse numbers not found.** No primary, quantified account came from DoorDash, Uber Eats, Instacart, Swiggy, Zomato, Deliveroo, Grab or Meituan:
  - careersatdoordash.com and doordash.com pages returned 403;
  - Swiggy Bytes (Medium) failed and the Zomato blog timed out;
  - the Instacart Medium index showed no posts, and the Meituan tech blog index showed nothing relevant;
  - the Deliveroo and Grab indexes showed only payment and collusion fraud.
  - Verifier's note: Sift's food-and-delivery benchmarks (C10) remain the only food-delivery fraud numbers in this file, and they measure payment fraud, not refund abuse.
- **Platform controls not verified.** These rules could not be confirmed from primary sources:
  - PIN-at-handoff rules and thresholds for high-value orders (DoorDash, Uber Eats);
  - item-level evidence requirements (such as per-item photos);
  - any explicit cap, or credit-only remedy, for repeat claimants. Only the terms of service were found, which make credits non-cashable, make some support credits expire after six months (DoorDash) and let Instacart cap balances.
- **AI-generated refund photos on Chinese platforms (2025) not verified.** The platforms' own statements were not found; no search was available, the Chinese Wikipedia page for "refund only" returned 404, and the English articles found cover only US brands.
- **Refund-as-a-service groups not sourced.** No primary source was found, for example Amazon's lawsuit against REKK or a Justice Department case. The reported USD 2.5 million DoorDash employee-and-driver scheme was not verified either.
- **Primary sources that could not be read:**
  - the Moffatt v. Air Canada decision text (CanLII HTML and PDF and the tribunal's site returned 403 again during verification; CBC and the American Bar Association also returned 403 and the Guardian could not be fetched), so the award amount is uncertain;
  - Riskified's press release and site (403 again), read only through Ynetnews and PYMNTS;
  - Coinbase's May 2025 post on bribed support contractors (403), which would have illustrated insider risk in support channels;
  - the FCC's SIM-swap order (403);
  - Lenovo's support-chatbot XSS write-up (Cybernews, 403), a case where a prompt-injected chat targeted human agents on escalation;
  - Pindrop's 2025 Voice Intelligence report, which is gated, so the often-quoted "+1,300% deepfakes in 2024" is unconfirmed.
- **No public data on LLM agents and refunds.** Nobody publishes how often support agents are manipulated into refunds or concessions, or the false-positive rates of refund decisions in agent channels. Sierra, Decagon and Fin describe controls but give no numbers.
- **Unread or unclear details:**
  - how Decagon detects personal agents;
  - the Personal Agent Protocol's security section (10) and its Operations extension (approvals);
  - what Sierra's acquisition of Anon (5 Nov 2026) is about (only a teaser was seen);
  - publication dates of Pindrop's two reports and of both Truepic posts, which the pages themselves do not show.
- **Conflicting MRC figures.** The MRC 2026 numbers differ between the MRC page (57% and 62%) and Truepic's citation (41%, 61% and 20%). Both pages were re-read during verification and say what this file reports, so the conflict is real; it may reflect different questions in the gated report.
- **Method limit.** Web search was unavailable throughout this run, and again throughout verification, so sources were reached only through known URLs and links on fetched pages.

## Verifier's additions

V1. Stripe Radar gives each payment a refund-abuse risk level (`refund_abuse_risk_level`: `normal`, `elevated` or `highest`) based on the customer's refund behaviour across Stripe, and offers a refund-abuse risk control that blocks payments from likely serial refund abusers.
  - Details: The control applies to card payments only. Custom rules can act on the level, for example `Review if :refund_abuse_risk_level: = 'elevated'` or `Block if :refund_abuse_risk_level: = 'highest'`. Stripe says the level measures the likelihood of a refund-policy violation, not of fraud or malice, and should enforce refund policies rather than serve as a standalone fraud signal. Refund-time enforcement, where a merchant sends customers' refund requests to Stripe to apply policy rules from refund history and risk level, is in preview by request. My inference: a refund agent's decision service can use this as one input for cross-merchant history it could not see on its own.
  - Source: Refund abuse prevention, Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/radar/refund-abuse [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed

V2. Stripe's API makes retries safe with idempotency keys: a client sends an `Idempotency-Key` header, and a repeat of the same request returns the first result instead of acting twice.
  - Details: Keys are client-generated (Stripe suggests V4 UUIDs), up to 255 characters, and should not contain personal data. In API v1, Stripe stores the status code and body of the first request once the endpoint starts executing, and replays them for retries, including `500` errors; reusing a key with different parameters returns an error; keys may be pruned once they are at least 24 hours old, after which reuse creates a new request. All v1 `POST` requests accept keys; `GET` and `DELETE` need none. In API v2, retries do not repeat successful work, and Stripe tries to finish failed work. My inference: a refund tool should derive one key per refund decision (for example, claim ID plus attempt), so a model that retries a tool call cannot pay twice.
  - Source: Idempotent requests, Stripe API reference, undated (read 16 Nov 2026), https://docs.stripe.com/api/idempotent_requests [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read 16 Nov 2026.
  - Verified: confirmed

V3. NIST SP 800-63B-4 requires that binding a new authenticator (for example, registering a new phone number for one-time codes, which C55 notes counts as binding) needs authentication at the account's current assurance level, and that the subscriber be notified through a mechanism independent of the transaction that made the change.
  - Details: §4.1.2.1: binding requires authentication at the highest AAL currently available on the account, or at the AAL the new authenticator will be used at, whichever is lower. §4.6: events that need notification, such as binding an authenticator and account recovery, SHALL trigger a notice to the notification addresses on the account; providers SHALL support at least two notification addresses, and the notice SHALL tell the recipient how to dispute the event. §4.2: account recovery SHALL always cause a notification; at AAL2 it needs two recovery codes from different methods, a recovery code plus a bound single-factor authenticator, or repeated identity proofing. §4.5: invalidating an authenticator SHOULD trigger a notice. My inference: a support agent must not be able to swap a login phone number or other authenticator on request, and any such change it routes must alert the addresses already on the account.
  - Source: NIST SP 800-63B-4, Digital Identity Guidelines: Authentication and Authenticator Management, NIST, 26 August 2025 (web version), https://pages.nist.gov/800-63-4/sp800-63b.html [type: spec]
  - Confidence: high. Volatile: no. Relevance: core. Verification: section 4 read on 16 Nov 2026 (characters 100,000–200,000 of the page).
  - Verified: confirmed

V4. Stripe Radar's risk controls score each payment 0–99 on several separate models and can tighten blocking automatically while an account is under attack.
  - Details: Scores: a fraudulent payment score (card only), a fraudulent dispute score, an early fraud warning score (card only) and the classic risk score; the overall risk level shown in the Dashboard takes the maximum. Controls include fraudulent card payments, fraudulent dispute, early fraud warning (recommended for merchants in a card-brand monitoring programme, because Visa's VAMP counts early fraud warnings), adaptive 3DS, dynamic risk thresholds and fraudulent non-card payments. Dynamic risk thresholds (card only) temporarily block more elevated- and high-risk payments when Stripe detects fraud pressure, then revert on their own. Risk settings (maximize protection, balance, maximize revenue) show projections from the last four months of payments. Choosing a risk setting permanently disables the legacy `:risk_level: = 'highest'` block rule; risk controls never override custom rules.
  - Source: Risk setting and risk controls, Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/radar/risk-settings [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read in full 16 Nov 2026.
  - Verified: confirmed

V5. Stripe Radar's bot score (0–99) estimates whether a bot made a payment, and Stripe says a high score signals automation, not fraud or malice.
  - Details: Scored on payments through Stripe Checkout, Custom Checkout, Radar Sessions or Web Elements; included in Radar Pro, with a bot risk control that blocks above a set threshold, or custom rules on `:bot_score:`. Stripe frames it as a tool for enforcing anti-bot or anti-scripting policies (such as stopping bots buying limited stock), not as a standalone fraud signal. My inference: as customers' own agents spread (C49–C54), automation alone should not deny a refund or an order.
  - Source: Bot abuse prevention, Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/radar/bot-abuse [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

V6. Stripe exposes review-queue outcomes as events that can serve as labels: `review.closed` carries a `reason` of `approved`, `disputed`, `canceled`, `refunded` or `refunded_as_fraud`.
  - Details: Stripe recommends listening at least for `refund.created`; `charge.dispute.funds_reinstated` fires when funds return after a dispute closes. Radar's rule activity log shows who created, edited, enabled or disabled each rule, with before-and-after predicates, for the past 180 days. My inference: these events give a refund system reviewer-outcome labels and an audit trail for rule changes without extra tooling.
  - Source: Refund and cancel payments (refund events table), Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/refunds [type: docs]; Fraud prevention rules (rule history), Stripe Docs, https://docs.stripe.com/radar/rules [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: both read 16 Nov 2026.
  - Verified: confirmed

V7. Stripe's Radar rule editor includes an LLM assistant (Radar Assistant) that turns a natural-language request into a transaction rule, which the user then tests against recent payments before enabling it.
  - Details: Example requests in the docs include reviewing payments whose card and IP countries differ. Using the assistant lets Stripe log and use the chat entries to train it; writing rules by hand avoids that. Separately, allow rules (which override all other rules and Stripe's risk assessment) are available only after contacting Stripe. My inference: this is a production pattern of an LLM proposing, and a person approving, a deterministic control, rather than the LLM making the decision.
  - Source: Fraud prevention rules, Stripe Docs, undated (read 16 Nov 2026), https://docs.stripe.com/radar/rules [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

V8. The Personal Agent Protocol 1.0 is built mostly from existing standards (MCP, OpenAPI and UCP, the Universal Commerce Protocol), and Shopify stores now publish a Poppy file automatically, which Muse checks for first on any site it visits.
  - Details: Industries extend the core protocol without changing it; Shopify co-authored the commerce extension. Companies can start with basic capabilities and add more; an implementation kit includes a validator. Mercury, Synchrony and Turkish Airlines are named as going live. Version 1.0 followed about five weeks of design-partner testing against real websites, APIs and agents. Sierra's post does not state a licence or a governance model.
  - Source: Releasing Personal Agent Protocol 1.0, Sierra, 13 November 2026, https://sierra.ai/blog/releasing-poppy [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read 16 Nov 2026.
  - Verified: confirmed

## Dropped or unverified claims

C5. A Riskified analysis of more than one million 2024 refund claims found that refunds equal 1–2% of sales dollars and that nearly one refund dollar in four was tied to abuse.
  - Details: Company-reported; claims from three large retailers. Riskified's Dynamic Returns feature (part of its Policy Protect product) sets return treatment in real time from each customer's risk: instant refunds for trusted shoppers, replacements shipped before the return arrives, or changed return options. In one reported case a retailer instantly approved more than half of loyal customers' returns, CSAT among early-refund customers rose by more than 20%, and over 97% of early refunds went to customers who did send the item back. Released around 12 January 2026 (date inferred from the article's image path).
  - Source: article on Riskified's refund-abuse analysis and Dynamic Returns, Ynetnews, c. January 2026, https://www.ynetnews.com/tech-and-digital/article/r11d2dmhwl [type: news] [secondary]
  - Reason: unverified from a primary source. Riskified's release (https://ir.riskified.com/news-releases/news-release-details/riskified-analysis-reveals-1-4-refund-dollars-abusive-introduces) and riskified.com returned 403 again on 16 Nov 2026. Every figure matches the Ynetnews article (which itself carries no date), and PYMNTS (3 March 2026, https://www.pymnts.com/news/retail/2026/ai-generated-damage-claims-trigger-retail-crackdown-on-return-fraud/) repeats the 1M+ claims and 1–2% figures, but both are news. Usable only with the [secondary] tag and "company-reported, via news".

C14. In late December 2025 a DoorDash driver in Austin apparently marked an order delivered and submitted an AI-generated photo of it at the door. DoorDash said it permanently removed the driver's account and made the customer whole.
  - Details: The customer posted on X on 27 December 2025, and another user replied that a driver with the same display name had done the same to them. A DoorDash spokesperson cited "zero tolerance" for fraud and a mix of technology and human review. The customer guessed the driver used a hacked account on a jailbroken phone to pull an image of the door from an app feature that shows earlier delivery photos; TechCrunch presents that as speculation. Reported 4 January 2026.
  - Source: DoorDash says it banned driver who seemingly faked a delivery using AI, TechCrunch, 4 January 2026, https://techcrunch.com/2026/01/04/doordash-says-it-banned-driver-who-seemingly-faked-a-delivery-using-ai/ [type: news] [secondary]
  - Reason: unverified from a primary source. Every detail matches TechCrunch (re-read 16 Nov 2026), which also notes that the customer conceded his story would be easy to fake; DoorDash's statement exists only as quoted there, the customer's X post could not be fetched, and doordash.com pages return 403. Usable as an illustrative case only with the [secondary] tag and TechCrunch's hedges ("seemingly", "apparently").

C31. In early 2026, retailers publicly described refund claims backed by AI-generated or AI-edited damage photos, and responded by asking for more proof or for the product back.
  - Details: Boll & Branch (bedding) found a torn-sheet photo carrying an AI watermark, then a handful of similar tickets. Most such claims stalled once staff asked for more verification, and one suspect was asked for a FaceTime call. Bogg Bag received a second photo that was the first one with damage added; this happens a couple of times a month. Other examples came from the returns vendor Yofi, whose CEO says it now sees AI fraud daily across its merchants: a makeup "spill" photo showing dry boxes, and a "wrong item" photo with the same nick repeated across boxes. Responses: requiring the product back before refunding suspicious defect claims, standard wording for manipulated images, watching purchase and return history, and video evidence (used by the shipping insurer Order Protection). PYMNTS adds that a UPS subsidiary used AI inspection on returns in the 2025 holiday season, citing Reuters.
  - Source: From Boll & Branch to Bogg, brands are battling a surge of AI-driven return fraud, Modern Retail, 2 March 2026, https://www.modernretail.co/technology/from-boll-branch-to-bogg-brands-are-battling-a-surge-of-ai-driven-return-fraud/ [type: news] [secondary]; AI-generated damage claims trigger retail crackdown on return fraud, PYMNTS, 3 March 2026, https://www.pymnts.com/news/retail/2026/ai-generated-damage-claims-trigger-retail-crackdown-on-return-fraud/ [type: news] [secondary]
  - Reason: unverified from a primary source. Both articles were re-read on 16 Nov 2026 and every detail matches (PYMNTS does not name the UPS subsidiary); the brands' own posts were not reached and no search was available to find them. Usable only with the [secondary] tag.

C36. In Moffatt v. Air Canada (2024 BCCRT 149, decided 14 February 2024), a British Columbia tribunal held Air Canada liable for negligent misrepresentation after its website chatbot wrongly said a bereavement refund could be claimed after travel. The tribunal rejected the airline's argument that the chatbot was a separate legal entity.
  - Details: The chatbot said the passenger could pay full fare and claim the bereavement difference within 90 days; another page of the website said such fares could not be applied retroactively. The tribunal treated the chatbot as part of Air Canada's website, so the airline was responsible for what it said. Amount: Wikipedia says CA$812 was awarded as the fare difference, plus costs and interest, against a CA$880 claim. My unverified recollection of the decision is C$650.88 in damages plus interest and tribunal fees, about C$812 in all.
  - Source: Moffatt v. Air Canada, Wikipedia, read 16 Nov 2026, https://en.wikipedia.org/wiki/Moffatt_v._Air_Canada [type: other] [secondary]
  - Reason: unverified from a primary source. CanLII (HTML and PDF), the tribunal's decision page (item 525448), CBC and the American Bar Association all returned 403 on 16 Nov 2026, and the Guardian could not be fetched. Wikipedia, re-read, supports the citation, the date, the tribunal that decided it, the 90-day statement, the negligent-misrepresentation holding and the rejected "separate legal entity" argument. The amount is unresolved: Wikipedia's wording (CA$812 "as the fare difference, plus costs and interest") conflicts with the breakdown often reported elsewhere (C$650.88 damages, C$36.14 interest and C$125 tribunal fees, C$812.02 in total), which is the verifier's recollection and was not checked. Use the holding only with the [secondary] tag, and do not print an amount until someone reads the decision.
