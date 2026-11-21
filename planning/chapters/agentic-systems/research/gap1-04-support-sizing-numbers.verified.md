# Real traffic, token and cost numbers to size the food-delivery support agent
Researched 16 November 2026. Verified 16 November 2026 by a second agent: every cited source was re-opened; the shared WebSearch budget was already used up, so all checks were made by fetching known URLs (SEC EDGAR, company IR pages, official docs, arXiv, GitHub) and by extracting PDF text locally.

## What a candidate must know

Sizing a support agent is a chain of multiplications, and the interviewer checks that each link has a number you can defend.

**Start from orders.** A large delivery platform now handles about 10–11 million orders a day: DoorDash did 993 million in Q3 2026 and Delivery Hero about a billion. A grocery platform such as Instacart handles about 1 million.

**Multiply by a contact rate.** Almost no platform publishes one, so triangulate:

- Zomato logs about 11 million tickets a month against roughly 62 million orders, about 18 per 100 orders. The case study does not say what a ticket covers; it lists restaurant and delivery-partner issues among its support work, and its automation figures imply that bot-resolved tickets are counted, so the customer-only rate is probably lower.
- Klarna's chats work out to 3–4 per 100 payments.

A base of 10 customer contacts per 100 orders, with a range, is defensible. A single number is not.

**Turn daily volume into a peak rate, and name the average you multiply.** In two real Grubhub city-days, the busiest clock hour carried 2.7–2.9 times the average hour of the 13-hour operating window. Against the 24-hour average (orders ÷ 86,400 seconds), it carried about 5 times, and the busiest rolling 60 minutes 5.4–5.7 times. So a factor of 3 on the 24-hour average under-provisions. Support also lags orders: "where is my order" during delivery, missing items after it. Bad weather and outages add spikes.

**Convert conversations into tokens.** An agent re-sends its whole context at every step, so input grows roughly with the square of the step count. Take 8 steps over a 6,000-token prefix that grows 850 tokens a step: that is about 72,000 input tokens per conversation. This matches τ-bench, a benchmark of simulated support tasks, where 96% of a gpt-4o agent's $0.38 per task went on input. Prompt caching is the main lever. With about 90% of tokens read from cache, a Haiku-class model costs about $0.002 per conversation and a Sonnet-class model about $0.036 at November 2026 prices.

**Check capacity, not just cost.** Rate limits apply per minute and per model. Anthropic's Scale tier allows 10 million uncached input tokens, 2 million output tokens and 13,000 requests a minute, and cache reads do not count. At 3× peak, a 10-million-order platform needs about 14.5 million, 2.5 million and 16,700 respectively. That means a custom tier, several models or providers, or reserved capacity (Azure PTUs, Bedrock Reserved, Google Provisioned Throughput). Monthly spend caps bind too: a Sonnet-class bill at this volume would use up the Scale tier's $200,000 monthly cap in under a week (V1). Three cautions:

- Quota is not capacity.
- Priority products change: Anthropic stopped selling Priority Tier, and OpenAI renamed Priority processing to Fast mode.
- Voice adds limits on concurrent calls.

**Compare against people.** Tokens are rarely the largest cost:

- US onshore chat costs about $4–5 a contact (median agent wage $21.53 an hour).
- Zomato's pre-AI support, run by outsourced agents, works out to under $1 a ticket.
- Vendor prices run from $0.99 per resolution (Fin) to $2 per conversation (Salesforce).

At a million contacts a day, one point of resolution rate is worth about the whole Sonnet-class token bill, and refund mistakes can cost as much again.

**Vocabulary interviewers expect:** contacts per order, deflection and resolution rate, average handle time (AHT), occupancy, concurrency (Little's law), ITPM, OTPM and RPM (input tokens, output tokens and requests per minute), cache hit rate, ramp limits, provisioned throughput and spillover, cost per resolution, refund leakage.

*Verifier's note on this section:* three sentences changed. The Zomato ticket count no longer says it includes restaurants, riders and bot sessions (the source does not say so; C9). The India cost line now says the agents were outsourced and drops "in India" (the source gives no location; C10). The peak paragraph adds the rolling-window figure (V6) and a 2.7–2.9 range (C17). The spend-cap sentence is new (V1).

## Claims

**C1.** DoorDash processed 3,172 million Total Orders in fiscal 2025, up from 2,583 million in 2024. The 2025 figure includes Deliveroo from its acquisition date of 2 October 2025.
  - Details: These are company-reported "Total Orders" key metrics, in millions. Quarterly 2025 figures were Q1 732, Q2 761, Q3 776 and Q4 903 (Q4 up 32% year on year against 685 in Q4 2024). By my arithmetic, that is about 8.7 million orders a day in 2025 and about 7.1 million a day in 2024 (2,583 ÷ 366).
  - Source: DoorDash, Inc. Form 10-K for fiscal 2025, DoorDash, Inc. (SEC EDGAR), filed 18 Feb 2026, https://www.sec.gov/Archives/edgar/data/1792789/000179278926000013/dash-20251231.htm [type: other]. The quarterly split and Deliveroo date come from the Q4 2025 press release (EX-99.1), filed 18 Feb 2026, https://www.sec.gov/Archives/edgar/data/1792789/000179278926000012/prodq4dashex991-pressrelea.htm [type: other]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read in the filing text on 16 Nov 2026; the four quarters sum to the annual figure.
  - Verified: confirmed. The 10-K MD&A gives 3,172M and 2,583M (+23%); the Q4 release gives the quarterly series and a footnote that metrics include Deliveroo from 2 October 2025, its acquisition date. Q4 2025 orders were +20% excluding Deliveroo. Filing dates were not re-checked.

**C2.** DoorDash's latest quarter, Q3 2026, had 993 million Total Orders, about 10.8 million a day. That is up 28% year on year, or 17% excluding Deliveroo.
  - Details: The series runs Q3 2025 776M, Q4 2025 903M, Q1 2026 933M, Q2 2026 970M and Q3 2026 993M. Marketplace GOV in Q3 2026 was $33,941M (+36%). Deliveroo contributed $365M of revenue in the quarter. By my arithmetic, orders over the trailing four quarters were 3,799M, and 993M ÷ 92 days = 10.79M a day.
  - Source: DoorDash Q3 2026 shareholder letter and press release (EX-99.1 to Form 8-K), DoorDash, Inc., filed 29 Oct 2026, https://www.sec.gov/Archives/edgar/data/1792789/000179278926000062/proddashex991-pressrelease.htm [type: other]
  - Confidence: high. Volatile: yes (the next quarter replaces it). Relevance: core. Verification: read in the filing on 16 Nov 2026.
  - Verified: confirmed. All five quarterly values, +28% (+17% excluding Deliveroo), Marketplace GOV $33,941M (+36%; +23% excluding Deliveroo) and Deliveroo revenue of $365M are in the release dated 29 October 2026. Still the latest DoorDash quarter on 16 Nov 2026.

**C3.** In December 2025 DoorDash had over 56 million monthly active users, and over 35 million DashPass, Wolt+ and Deliveroo Plus members (a count that includes paid, trial and partnership accounts), in more than 40 countries.
  - Details: A monthly active user is a consumer account that completed an order in the past month. These figures let you convert per-user rates to per-order rates. By my rough arithmetic, 3,172M orders ÷ 56M MAU is about 57 orders per user per year, but the MAU figure is for December only.
  - Source: as C1 [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read in the 10-K business section.
  - Verified: corrected: the original said "over 35 million paid members". The 10-K footnote says the 35M count includes paid, trial and partnership member accounts. The MAU figure, its definition (measured as of 31 December 2025) and "over 40 countries" are confirmed.

**C4.** Instacart (Maplebear Inc.) handled 338.8 million orders in 2025, up 15% from 294.0 million in 2024. It handled 91.4 million in Q3 2026 (+10%), about 1 million a day.
  - Details: Full-year 2025 GTV was $37,224M, and Q3 2026 GTV was $10,528M (+15%). Q4 2025 orders were 89.5M. By my arithmetic, that is about $115 of GTV per order in Q3 2026.
  - Source: Instacart Q4 2025 shareholder letter (EX-99.1), Maplebear Inc., filed 12 Feb 2026, https://www.sec.gov/Archives/edgar/data/1579091/000157909126000006/cartfourthquarter2025sha.htm [type: other]; Instacart Q3 2026 results (EX-99.1), Maplebear Inc., filed 29 Oct 2026, https://www.sec.gov/Archives/edgar/data/1579091/000119312526437014/d24470dex991.htm [type: other]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read in both filings.
  - Verified: confirmed. Q4 2025 orders were up 16% from 77.5M; the letter cites average order values of about $110 for 2025. The Q3 2026 release is dated 29 October 2026 and gives no average order value, so the $115 is GTV ÷ orders (GTV includes taxes, tips and fees).

**C5.** Delivery Hero reported about one billion orders in Q3 2026 (+11% year on year) and GMV of €13.9 billion. Its fiscal 2025 GMV was €49.2 billion.
  - Details: The deck's orders chart covers five quarters, with labels of 899, 908, 917, 981 and 1,001 million. That is my reading of the slide's extracted text, where the labels come out in scrambled order. The growth labels and the company headline that Q3 orders "hit one billion" imply Q3 2026 ≈ 1,001M, or about 10.9M a day by my arithmetic. The KPI table gives GMV of €13,934.6M in Q3 2026 (+14.4% reported, +13.6% like-for-like) and €49,196.8M for fiscal 2025.
  - Source: Q3 2026 Trading Update (presentation), Delivery Hero SE, 28 Oct 2026, https://ir.deliveryhero.com/media/document/75a92c45-41dd-486c-8ffd-accde4e06ba0/assets/Delivery_Hero_Q3_2026_Trading_Update.pdf [type: other]
  - Confidence: medium (order values are read from chart labels). Volatile: yes. Relevance: core. Verification: text extracted from the PDF; GMV comes from the KPI table; check the order count against the slide image before printing.
  - Verified: confirmed. The extracted labels are 899, 917, 981, 1,001 and 908. The slide's growth labels pair by quarter as (like-for-like, reported); Q3 2026 shows 11% reported growth, which fits only 1,001M against 899M a year earlier. Delivery Hero's IR news list has a 28 Oct 2026 headline saying Q3 orders hit one billion (https://ir.deliveryhero.com/). The headline order growth on the slide is +11% like-for-like. GMV figures confirmed in the KPI table.

**C6.** Uber does not disclose delivery orders separately. In Q3 2026 it reported 4,061 million total Trips, which combine rides and deliveries (+16%), and Delivery Gross Bookings of $28.5 billion (+22%).
  - Details: Mobility Gross Bookings were $29,512M (+18%), and monthly active platform consumers (MAPCs) were 215M (+14%). By my arithmetic, 4,061M ÷ 92 ≈ 44M trips a day, which cannot be split into deliveries.
  - Source: Uber Q3 2026 earnings press release (EX-99.1), Uber Technologies, Inc., filed 4 Nov 2026, https://www.sec.gov/Archives/edgar/data/1543151/000154315126000039/uberq326earningspressrelea.htm [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read in the filing.
  - Verified: confirmed. Trips rose from 3,512M; Delivery Gross Bookings were $28,539M (+22%, +23% constant currency); release dated 4 November 2026.

**C7.** In Q2 FY27 (July to September 2026), Swiggy's food-delivery GOV was INR 10,054 crore (+17.7% year on year), with 19.8 million food-delivery monthly transacting users. The press release gives no order count.
  - Details: Food-delivery adjusted EBITDA was INR 341 crore (3.4% of GOV), and Instamart GOV was INR 9,230 crore. Swiggy has 1,240 dark stores, more than 2.7 lakh restaurants, 7.6 lakh delivery partners and 750+ cities. Converting GOV to orders needs an average order value, which the release does not give.
  - Source: Press release Q2 FY2027, Swiggy Ltd, 22 Oct 2026, https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Press-release_Q2FY2027.pdf [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: text extracted from the PDF.
  - Verified: confirmed (PDF text extracted locally with PDFKit). Food-delivery MTUs grew 15.2%; the release is dated 22 October 2026 for the quarter ended 30 September 2026; no order count or average order value appears.

**C8.** Zomato (part of Eternal) handled roughly 750 million food-delivery orders in 2024, with 18.5 million monthly transacting users. This comes from Nugget, a support-AI platform branded "Nugget by Zomato", not from an Eternal filing.
  - Details: That is about 62.5M orders a month by my arithmetic. Zomato has 240,000+ restaurants and 400,000+ delivery partners. These figures are not from an Eternal filing.
  - Source: Zomato case study, Nugget (by Zomato), updated 27 Jul 2026, https://nugget.com/resources/zomato-case-study/ [type: company-blog]
  - Confidence: medium. Volatile: no. Relevance: useful. Verification: read on the case-study page; Eternal's annual report was not checked.
  - Verified: corrected: the original called Nugget "the support-platform business that Zomato spun out". Neither the case study nor Nugget's home page (https://nugget.com/) describes a spin-out; the case study calls it a Nugget–Zomato partnership and the logo reads "Nugget by Zomato". The page gives "three quarters of a billion" orders, 18.5M monthly transacting users and 240,000+ restaurants for 2024, and 400,000+ delivery partners without a year; it does not say "in India". Page updated 27 Jul 2026.

**C9.** Zomato's support platform handles about 11 million tickets a month, or about 18 tickets per 100 food-delivery orders. This is the only food-delivery contact rate found.
  - Details: By my derivation using C8, 11M ÷ 62.5M ≈ 0.176 tickets per order, or about 367,000 tickets a day. The page does not define a ticket or say whether the 11M includes restaurant and delivery-partner issues or sessions a bot resolved; it lists those issue types as support work, and its pre-AI figure of about 60% of tickets auto-resolved implies bot-resolved tickets are counted. Customer-only contacts per order are probably lower.
  - Source: as C8 [type: company-blog]
  - Confidence: medium. This is marketing from an affiliated vendor, the ticket definition is not given, and the orders are from 2024 while the ticket year is unstated. Volatile: yes. Relevance: core. Verification: the numbers were read on the page; the ratio is mine.
  - Verified: corrected: the original stated as fact that tickets include customer, restaurant and delivery-partner issues plus bot-resolved sessions. The page gives only the 11M monthly count ("now handles"), with no breakdown. The ratio is unchanged.

**C10.** Zomato reports these changes after adopting generative AI:
  - automation up from about 60% to 85% (the page's headline; its impact table says 80%+)
  - agents down from more than 4,000 outsourced agents to about 1,000
  - support cost down from about $20M to $9M (the $20M is an estimate that scales current order volume by the historical cost per resolution; no period is given)
  - handle time down from 13 to 9 minutes
  - up to 70% of refunds automated by checking photos
  - Details: CSAT rose 25% and AHT fell 30%. The image checks look for wrong items, spills, damaged packaging and stock-photo submissions. The chat agent can trigger a cancellation or refund directly. Zomato consolidated 8 to 10 tools. The page does not say over what period the $20M is spent. If it is annual, my derivation gives a pre-AI cost of about $0.15 per ticket and about $0.38 per human-handled ticket (40% of 132M tickets a year).
  - Source: as C8 [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: read on the page; the per-ticket figures are mine.
  - Verified: corrected: three qualifications added. The 85% headline conflicts with "80%+" in the page's own impact table. The 4,000+ agents were outsourced (country not stated). A footnote says the $20M baseline was scaled to current order numbers at the historical cost per resolution, so it is an estimate, not a past budget. All other figures are confirmed, including escalation, cancellation and refund actions by the chat agent and the named tools (Zendesk, Freshdesk, Zoho, Salesforce). Nugget's home page separately claims Zomato cut support cost by over $10M, consistent with $20M → $9M.

**C11.** In its first month, Klarna's AI assistant handled 2.3 million conversations, two-thirds of customer-service chats, and resolved them in under 2 minutes against 11 minutes previously. Klarna's stated 3.4 million transactions a day implies about 3 to 4 chats per 100 transactions.
  - Details: The assistant did work equal to 700 full-time agents, cut repeat inquiries by 25%, and ran in 23 markets and more than 35 languages. The $40M profit improvement for 2024 was a projection. By my derivation, total chats were about 3.45M a month, and 3.45M ÷ (3.4M × 30) ≈ 0.034 chats per transaction. These are payments, not food orders.
  - Source: Klarna AI assistant handles two-thirds of customer service chats in its first month, Klarna, 27 Feb 2024, https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ [type: company-blog]
  - Confidence: high for the stated figures; medium for the derived ratio. Volatile: no. Relevance: core. Verification: read on the page.
  - Verified: confirmed. The release compares under 2 minutes with 11 minutes "previously" (before the assistant), which the original paraphrased as "for people". The 3.4M transactions a day is in the release's company boilerplate.

**C12.** Klarna's "customer service and operations" cost was $58 million in Q2 2026, against $51 million a year earlier. At its stated 3.8 million transactions a day, that is about 17 cents per transaction.
  - Details: By my derivation, $58M ÷ (3.8M × 91) ≈ $0.168. The line also covers operations other than support. The 2026 release gives no figures for the AI assistant.
  - Source: Klarna Reports Second Quarter 2026 Results, Klarna, 18 Aug 2026, https://www.klarna.com/international/press/klarna-reports-second-quarter-2026-results/ [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: read on the page.
  - Verified: confirmed. The figures are in the release's reconciliation table (USD millions); 3.8M transactions a day is in the boilerplate; dated 18 August 2026.

**C13.** DoorDash's voice self-service for Dashers (its couriers) runs on Claude 3 Haiku through Amazon Bedrock and responds in 2.5 seconds or less. It serves "hundreds of thousands" of support calls a day. If that means 200,000 to 500,000 calls, it is about 3 to 7 Dasher calls per 100 orders at 2024 volume.
  - Details: The stack is Amazon Connect, Amazon Lex, Bedrock and Knowledge Bases for Bedrock, with SageMaker used for the test and evaluation framework. Escalations to live agents fell by thousands a day. An earlier Lex phone menu had already cut transfers to agents by 49%. The build took 8 weeks and was tested in early 2024; development time fell 50%. The ratio is my derivation: it uses the 2024 average of 7.06M orders a day (C1) and an assumed range for "hundreds of thousands".
  - Source: DoorDash case study (Amazon Bedrock), AWS, undated (page © 2026; work in early 2024), https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ [type: company-blog]
  - Confidence: high for the stated items; low for the ratio. Volatile: no. Relevance: core. Verification: read on the page.
  - Verified: confirmed. Extra details on the page: the SageMaker framework raised testing capacity 50×, and the 12% first-contact-resolution gain belongs to the earlier Lex IVR, not the generative system; no containment rate is given for the generative system.

**C14.** DoorDash's accounts book support as a cost of revenue and refunds and credits as a reduction of revenue. As a result, it discloses neither a support cost per order nor a refund rate.
  - Details: Platform costs include support for consumers, merchants and Dashers. Revenue is reported net of refunds, credits and promotions. Defective orders drive refunds and credits. Some support is outsourced to third parties. Dashers can reach support through the app, website, email, chat and phone.
  - Source: as C1 [type: other]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read in the 10-K risk factors and accounting-policy text.
  - Verified: confirmed. MD&A: cost of revenue has order-management, platform and personnel components, and platform costs include support for consumers, merchants and Dashers; revenue is commissions and fees less Dasher payout and refunds, credits and promotions. A risk factor links reducing defective orders to lower cost of revenue and lower refunds and credits; another says DoorDash relies on third parties for some support services.

**C15.** Instacart's "operations and support" expense was $274 million in 2025 (7% of revenue). That sets an upper bound of about 81 cents per order for customer and shopper support plus related costs.
  - Details: The line covers pay for operations staff, customer and shopper support, shopper onboarding, software and depreciation; it was $278M in 2024. By my derivation, $274M ÷ 338.8M orders = $0.81. Refunds and appeasement credits are not in this line; they reduce revenue.
  - Source: Maplebear Inc. Form 10-K for fiscal 2025, filed 26 Feb 2026, https://www.sec.gov/Archives/edgar/data/1579091/000157909126000018/cart-20251231.htm [type: other]
  - Confidence: high for the figures; medium for the interpretation. Volatile: yes. Relevance: useful. Verification: read in the 10-K.
  - Verified: confirmed. $274M (7% of revenue) in 2025 and $278M (8%) in 2024, a 2% decline; the 10-K says appeasement credits and refunds are direct reductions of transaction revenue. Filing date not re-checked.

**C16.** Intercom says its Fin agent resolves 76% of conversations on average across more than 12,000 customers, about 2 million resolutions a week. Fin now runs Intercom's own "Apex" models.
  - Details: Intercom says many customers exceed 85%. It offers a 99.8% uptime SLA and covers voice, chat, email, Slack and social channels. It claims "Apex for Procedures" achieves 15% more confirmed resolutions than Sonnet 5. By my arithmetic, 2M a week ≈ 286,000 a day ≈ 3.3 a second, averaged across all of Fin's customers.
  - Source: Fin homepage, Intercom, undated (cites a G2 report from summer 2026), https://fin.ai/ [type: company-blog]
  - Confidence: medium (vendor marketing). Volatile: yes. Relevance: core. Verification: read on the page.
  - Verified: confirmed. The models named are Apex 2.0, Apex Flash 2.0 and Apex for Procedures. The page links a G2 report but does not attribute the 76% to it, and gives no date for the 76% or the 2M figure. It also claims resolution rates rise about 1% a month (unsupported vendor claim).

**C17.** On one real Grubhub city-day (instance 0 in Grubhub's public delivery-routing dataset), the busiest clock hour had 109–110 of 505 orders. That is 2.8–2.9 times the average hour across the 13.1-hour operating span and 5.2 times the 24-hour average. The busiest fixed 15 minutes ran at 7.4 times the 24-hour average.
  - Details: Hourly counts from minute 0 were 9, 20, 25, 43, 28, 16, 9, 25, 70, 109, 82, 44, 23, 2 in the first reading (69 and 110 for the ninth and tenth hours in the verifier's reading). There is a smaller midday peak and a larger evening peak about six hours later. The dataset's documentation says time zero is the start of the day but gives no clock time. I computed these from the instance's order placement times (one city, one historical day, sampled; the documentation is dated February 2018 and does not give the data's year).
  - Source: Meal Delivery Routing: The Grubhub Instances, Georgia Tech and Grubhub, 25 Feb 2018, https://raw.githubusercontent.com/grubhub/mdrplib/master/MDRPInstances.pdf [type: paper]; data: https://raw.githubusercontent.com/grubhub/mdrplib/master/public_instances/0o100t100s1p100/orders.txt [type: repo]
  - Confidence: medium. Volatile: no. Relevance: core. Verification: the times were transcribed through WebFetch; the row count (505) matched an independent count, and the histogram was computed locally.
  - Verified: corrected: three changes. (1) An independent WebFetch transcription and local histogram gave 505 rows and hourly counts identical except 69 and 110 (not 70 and 109) for minutes 480–599, a one-order difference from transcription or bin edges; ratios stay at 2.8–2.9× and 5.2×, and the busiest fixed 15-minute bin (39 orders) is 7.4×. (2) "2018 data" removed: the PDF is dated 25 Feb 2018 and says each base instance derives from a single historical day, without a year. (3) The PDF says time zero represents the start of the day, so "does not say what minute 0 is" was softened. A rolling window gives higher peaks (V6).

**C18.** A second Grubhub city-day (instance 1) has the same shape. The peak hour had 109 of 538 orders: 2.7 times the operating-hour average and 4.9 times the 24-hour average. The evening peak was 2.5 to 3.4 times the midday peak across the two days.
  - Details: Hourly counts were 7, 20, 32, 29, 27, 19, 23, 30, 52, 109, 95, 62, 24, 9. The busiest 15 minutes ran at 6.6 times the 24-hour average. Midday peak against evening peak: 32 vs 109 (3.4×) here, and 43 vs 109 (2.5×) in instance 0.
  - Source: as C17; data: https://raw.githubusercontent.com/grubhub/mdrplib/master/public_instances/1o100t100s1p100/orders.txt [type: repo]
  - Confidence: medium. Volatile: no. Relevance: core. Verification: as C17 (the row count of 538 matched).
  - Verified: confirmed. An independent transcription and local histogram reproduced all 14 hourly counts exactly (538 rows, peak 109, 2.68× and 4.86×, busiest fixed 15-minute bin 37 orders = 6.6×).

**C19.** DoorDash says demand rises in cold or bad weather and falls in warm, sunny weather. Bad weather also shrinks courier supply and can close restaurants. It gives no magnitudes.
  - Details: The 10-K also notes campus seasonality tied to school terms, and says seasonality causes quarterly swings. It lists outages as a risk to its reputation. My inference: support spikes coincide with weather-driven order spikes and with courier shortages that make orders late.
  - Source: as C1 (risk factors) [type: other]
  - Confidence: high (qualitative). Volatile: no. Relevance: useful. Verification: read in the 10-K.
  - Verified: confirmed. The risk factors say demand generally rises in colder or more inclement weather, Dasher availability falls then (met with incentive pay), severe weather can close restaurants, academic calendars affect campus demand, seasonality will likely cause quarterly fluctuations, and site outages could harm its reputation.

**C20.** ASAPP's ABCD customer-service dataset averages 22.08 turns per dialogue, 9.17 tokens per turn and 3.73 policy-constrained actions per dialogue (training split), across 55 intents.
  - Details: The dataset has 10,042 human-to-human dialogues; the training split has 8,034 dialogues, 177,407 turns and 1,626,160 tokens. There are 30 action types, such as verify-identity, validate-purchase and offer-refund, grouped into 10 flows such as order issue, product defect, purchase dispute and shipping issue. The domain is online retail, and the "tokens" are words, not LLM tokens. The dialogues were collected through live chat between crowd workers; only 20% of applicants passed the quiz to act as agents.
  - Source: Action-Based Conversations Dataset (ABCD), ASAPP and Columbia University, NAACL 2021 (arXiv 1 Apr 2021), https://arxiv.org/abs/2104.00783 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core. Verification: Table 2 read from the PDF text.
  - Verified: confirmed (PDF text extracted locally from https://arxiv.org/pdf/2104.00783). Table 2's train-split column matches every number; Table 1 lists exactly 30 actions and 10 flows; the 20% pass rate is for a 20-question quiz with an 80% threshold; affiliations are ASAPP and Columbia; accepted at NAACL 2021.

**C21.** JD.com's JDDC corpus of real e-commerce customer-service chats has over 1 million dialogues, 20 million utterances and 150 million words. That is about 20 utterances per dialogue and about 7.5 words per utterance.
  - Details: The corpus is in Chinese and was published at LREC 2020. The ratios are my arithmetic from the abstract.
  - Source: The JDDC Corpus: A Large-Scale Multi-Turn Chinese Dialogue Dataset for E-commerce Customer Service, LREC 2020 (arXiv v4, 24 Mar 2020), https://arxiv.org/abs/1911.09969 [type: paper]
  - Confidence: high for the abstract figures; medium for the ratios. Volatile: no. Relevance: useful. Verification: abstract read.
  - Verified: confirmed (abstract figures, LREC 2020 acceptance, v4 dated 24 Mar 2020).

**C22.** On τ-bench's retail domain (115 tasks), a gpt-4o agent cost about $0.38 per task, 95.9% of it for input tokens. At gpt-4o's mid-2024 list price, that is roughly 73,000 input and 1,000 output tokens per task. This matches the per-step formula: 8 steps over a growing 6,000-token prefix give about 72,000 input tokens.
  - Details: The retail database has 500 users, 50 products and 1,000 orders. The airline domain has 50 tasks, 500 users, 300 flights and 2,000 reservations. Retail has 15 tools (7 of them write), airline 13 (6 write), and each task is capped at 30 agent actions. The gpt-4 user simulator cost about $0.23 per task. gpt-4o's pass^1 was 61.2% on retail and 35.2% on airline; retail pass^8 was below 25%. The token derivation assumes $5 per million input and $15 per million output tokens, gpt-4o's launch price in May 2024.
  - Source: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, Sierra Research, June 2024, https://arxiv.org/abs/2406.12045 [type: paper]
  - Confidence: high for the paper's figures; medium for the token derivation. Volatile: no. Relevance: core. Verification: read in the arXiv HTML.
  - Verified: confirmed. All paper figures match the arXiv HTML (v1, 17 June 2024; the user simulator is gpt-4-0613). The price assumption, previously from memory, is now checked: OpenAI's GPT-4o launch post says GPT-4o is half the API price of GPT-4 Turbo (https://openai.com/index/hello-gpt-4o/), and the DevDay post priced GPT-4 Turbo at $0.01/$0.03 per 1,000 tokens (https://openai.com/index/new-models-and-developer-products-announced-at-devday/), which gives $5/$15 per million. Caution: OpenAI's model page (https://developers.openai.com/api/docs/models/gpt-4o) now lists gpt-4o-2024-05-13 as shut down and today's gpt-4o at $2.50/$10, so re-deriving at today's price would roughly double the token estimate.

**C23.** τ²-bench (June 2025) adds a telecom domain in which the user also takes actions on a device. A gpt-4.1 agent cost about $0.086 per task. Its pass^1 was 34% on telecom, against 74% on retail and 56% on airline.
  - Details: Retail has 115 tasks and 13 agent tools (6 read, 7 write); airline has 50 tasks and 12 tools. Telecom has 114 tasks, subsampled from 2,285, with 13 agent tools and 30 user tools. Letting the user act as well (dual control) cut telecom pass^1 by 18 points for gpt-4.1 and by 25 points for o4-mini. The user simulator cost about $0.059 per task. By my derivation, at gpt-4.1's list price of $2/$8 per million tokens and an assumed 95% input share, $0.086 ≈ 41,000 input tokens per task.
  - Source: τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment, Sierra Research, 9 Jun 2025, https://arxiv.org/abs/2506.07982 [type: paper]
  - Confidence: high for the paper; low for the token derivation. Volatile: no. Relevance: useful. Verification: read in the arXiv HTML.
  - Verified: confirmed. Paper figures match (telecom user tools are 15 write and 15 read; airline tools 6 write and 6 read). The gpt-4.1 price of $2.00 input / $0.50 cached / $8.00 output per million tokens, previously from memory, is confirmed on OpenAI's pricing page (https://developers.openai.com/api/docs/pricing). The 95% input share remains an assumption.

**C24.** The τ-bench repository (sierra-research/tau2-bench) now presents "τ-bench 2.0", released as 2.0.0 on 19 Oct 2026. It adds τ-i18n (the same customer-service tasks in six languages, in text and full-duplex voice) and a new intake domain for exact entity capture on outbound calls; voice evaluation and the banking_knowledge domain arrived earlier, with τ³-bench (v1.0). It is MIT-licensed and has a public leaderboard.
  - Details: About 2,500 stars and 650 forks on 16 Nov 2026. Available domains are mock, airline, retail, telecom, banking_knowledge and intake. The CHANGELOG lists 2.0.0 (19 Oct 2026), 1.0.1 (15 Jul 2026, adding a flag to re-grade trajectories against current task definitions), and an Unreleased section. The README says 2.0 scores are not comparable with the 1.x leaderboard. The leaderboard is at taubench.com.
  - Source: sierra-research/tau2-bench, Sierra Research, accessed 16 Nov 2026, https://github.com/sierra-research/tau2-bench [type: repo]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: repo page read.
  - Verified: corrected: the original said the CHANGELOG's newest entry is 1.0.1 (15 Jul 2026) and that 2.0 brought voice and banking_knowledge. The CHANGELOG (https://raw.githubusercontent.com/sierra-research/tau2-bench/main/CHANGELOG.md) shows 2.0.0 dated 19 Oct 2026; the README credits voice full-duplex evaluation and banking_knowledge to τ³-bench and credits τ-i18n and the intake domain (200+ tasks) to 2.0. License, star and fork counts confirmed. The README was read through a WebFetch extract.

**C25.** The US median wage for customer service representatives was $21.53 an hour ($44,770 a year) in May 2025, across 2.67 million jobs. Employment is projected to fall 5% from 2025 to 2035 as tasks are automated.
  - Details: The projected loss is 141,800 jobs. BLS attributes it to self-service and automation, especially in retail.
  - Source: Occupational Outlook Handbook: Customer Service Representatives, U.S. Bureau of Labor Statistics, 2025 data, https://www.bls.gov/ooh/office-and-administrative-support/customer-service-representatives.htm [type: docs]
  - Confidence: high. Volatile: yes (updated annually). Relevance: core. Verification: read on the page.
  - Verified: confirmed (2,666,000 jobs in 2025; −5% and −141,800 jobs over 2025–35).

**C26.** Fin charges $0.99 per outcome. A resolution counts when the customer asks for no further help after Fin's last answer, and only one outcome is billed per conversation.
  - Details: Other outcomes billed at $0.99 are procedure handoff, disqualification and self-serve routing; qualification costs $9.99. Handoffs to a person with no outcome are free. With an existing helpdesk there is a minimum of 50 outcomes a month. Fin Voice is priced individually, and helpdesk seats cost $19 a month.
  - Source: Fin pricing, Intercom, undated (accessed 16 Nov 2026), https://fin.ai/pricing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read on the page.
  - Verified: confirmed. The 50-outcome minimum applies to Fin with a non-Intercom helpdesk; the $19 seat price applies with the Intercom helpdesk (other helpdesks have no seat costs); Fin Voice pricing comes through sales.

**C27.** Salesforce lists Agentforce at $2 per conversation. The alternative is Flex Credits at $500 per 100,000 credits: $0.10 for a standard action (20 credits) and $0.15 for a voice action (30 credits).
  - Details: Per-user add-ons cost $125 per user per month, for unmetered employee use. The Agentforce user license costs $5 per user per month plus credits. Max Edition starts at $550 per user per month. The page says the prices are for information only.
  - Source: Agentforce pricing, Salesforce, undated (accessed 16 Nov 2026), https://www.salesforce.com/agentforce/pricing/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: read on the page (one cell in the page's worked example looks mislabelled).
  - Verified: confirmed. Extra details: Industries add-ons cost $150 per user per month, and Max Edition includes 2.75M Flex Credits per org per year.

**C28.** Anthropic's support-agent guide suggests targets of 70–80% deflection, CSAT of at least 4 out of 5, and at least 95% on both query-comprehension accuracy and escalation accuracy. It presents Opus 5.5 as well suited to support chat in general, including complex multistep cases, and says Haiku 5.5 may suit latency-sensitive flows that chain several prompts (RAG, tool use or long context).
  - Details: Other targets are response relevance of at least 90%, topic adherence of 95%, 100% accuracy on introductory company and product information, and relevant sources in 80% of interactions that would benefit. The guide names the "low" effort setting as Haiku's fastest level, suited to chat and short tool tasks. These are targets, not measured results.
  - Source: Customer support agent (use-case guide), Anthropic, undated (accessed 16 Nov 2026), https://platform.claude.com/docs/en/about-claude/use-case-guides/customer-support-chat [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: read on the page.
  - Verified: corrected: the original said the guide suggests Opus 5.5 "for complex reasoning" and "recommends" Haiku 5.5. The guide's default is Opus 5.5 for support chat generally (balancing intelligence, latency and cost, including the hardest cases), and it says Haiku 5.5 "might be more suitable" for multi-prompt flows. The metric is named query comprehension accuracy, not intent accuracy. All numeric targets are confirmed.

**C29.** Anthropic's standard API tiers are Start, Build, Scale and Custom, with monthly spend caps of $500, $1,000 and $200,000 for the first three (Custom has no cap). On the Scale tier, Sonnet 5.5, Haiku 5.5 and Opus 5.5 each allow 13,000 requests, 10 million input tokens and 2 million output tokens per minute.
  - Details: For the 5.5 models, Start allows 4,000 RPM, 2M ITPM and 400k OTPM, and Build allows 10,000, 5M and 1M. Fable 5.2 has lower token limits (Scale: 4M ITPM, 800k OTPM). Older models share combined limits, for example all Opus 4.x versions. Limits apply per model class and are shared across inference regions. On Scale, the Batch API allows 4,000 RPM and 500,000 queued requests. Custom limits go through sales. New organizations may start on a lower Evaluation tier.
  - Source: Rate limits, Anthropic, undated (accessed 16 Nov 2026), https://platform.claude.com/docs/en/api/rate-limits [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: raw page text read.
  - Verified: confirmed (raw page text). The Opus 4.x bucket combines 4.8, 4.7, 4.6 and 4.5; Opus 5 and Sonnet 5 have lower RPM (10,000 on Scale); a batch may hold at most 100,000 requests; limits are shared across all inference_geo values.

**C30.** On Anthropic's API:
  - cache reads do not count toward the input-token rate limit
  - output limits count only tokens actually generated
  - limits refill continuously (a token bucket)
  - a separate ramp limit can return a 429 error when usage jumps
  - Details: The input limit counts uncached input tokens plus tokens written to the cache. The docs' example: a 2M ITPM limit with an 80% cache hit rate handles about 10M total input tokens a minute. max_tokens does not count against the output limit. The ramp limit is your recent peak usage plus one step per minute; it returns error_code ramp_limit_exceeded, and the Batch API is exempt. Hitting the monthly spend cap also returns 429, but with no retry-after header and error_code enforced_spend_limit_reached.
  - Source: as C29 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: raw page text read.
  - Verified: confirmed (raw page text). Extra details: ramp limits count input and output tokens separately, ignore cache reads, never fall below a starting amount, and can be triggered by a burst within a few seconds; at the spend cap, usage pauses until 00:00 UTC on the first of the next month.

**C31.** Anthropic's Priority Tier is now legacy: no new capacity commitments are sold. The newest models (Opus 5 and 5.5, Sonnet 5 and 5.5, Haiku 5.5, Fable 5.1 and 5.2) are not supported on it, and guaranteed capacity now goes through sales.
  - Details: Existing commitments cover a fixed ITPM and OTPM for one model version, over terms of 1, 3, 6 or 12 months, with a 99.5% uptime target; traffic above the commitment falls back to standard. Usage burns down commitment capacity at different rates: cache reads at 0.1, 5-minute cache writes at 1.25, 1-hour writes at 2.0, and US-only inference at 1.1 per token. The service_tier parameter takes "auto" (the default) or "standard_only". The response reports usage.service_tier and returns anthropic-priority-* headers.
  - Source: Service tiers, Anthropic, undated (accessed 16 Nov 2026), https://platform.claude.com/docs/en/api/service-tiers [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: raw page text read.
  - Verified: confirmed (raw page text). The page also excludes the Mythos models; the US-only 1.1 burndown applies to input and output on Claude 4.6 and later.

**C32.** Claude list prices per million tokens on 16 Nov 2026:
  - Haiku 5.5: $0.10 input, $0.50 output, $0.01 cache read, for prompts up to 100,000 tokens
  - Sonnet 5.5: $2 input, $10 output, $0.10 cache read
  - Opus 5.5: $4 input, $20 output, $0.20 cache read
  Models from Claude 4.7 onward use a tokenizer that produces about 30% more tokens for the same text.
  - Details: A 5-minute cache write costs 1.25× the base input price and a 1-hour write 2×. Cache reads cost 0.05× base on Opus and Sonnet 5.5, and 0.1× on other models. Haiku 5.5 costs $0.50/$2.50 for prompts above 100,000 tokens. The Batch API is 50% off, and US-only inference costs 1.1×. Using tools adds a 286-token system prompt on the 5.5 models (with tool_choice auto). Web search costs $10 per 1,000 searches. Managed Agents cost $0.08 per session-hour of running time, plus tokens. Sonnet 5's introductory $2/$10 price became permanent.
  - Source: Pricing, Anthropic, undated (accessed 16 Nov 2026), https://platform.claude.com/docs/en/about-claude/pricing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: raw page text read.
  - Verified: confirmed (raw page text). Write prices: Haiku 5.5 $0.125 (5-minute) and $0.20 (1-hour), Sonnet 5.5 $2.50 and $4, Opus 5.5 $5 and $8. The tokenizer note covers Claude 4.7 and later and Mythos Preview; Sonnet 4.6 and earlier use the old tokenizer, and the increase depends on content. US-only 1.1× applies to Claude 4.6 and later. Session runtime accrues only while a session is running. Sonnet 5's scheduled rise to $3/$15 on 1 Sep 2026 was cancelled. See V2 for the Haiku 5.5 long-prompt rule.

**C33.** OpenAI's API tiers are now Free, Build, Launch and Grow, with monthly usage limits of $100, $500, $5,000 and $200,000. On Grow, the GPT-6 Astra, Sol and Terra models allow 15,000 requests and 40 million tokens per minute, and Luna allows 30,000 requests and 180 million tokens.
  - Details: Build allows 5,000 RPM and 1M TPM (Luna 2M); Launch allows 10,000 RPM and 4M TPM (Luna 10M). Tiers unlock with cumulative credit purchases of $5, $100 and $500. OpenAI advises that once traffic passes 1M input TPM, you grow it by no more than 50% every 15 minutes. For predictable capacity, enterprise customers can consider Scale Tier on eligible models; for GPT-5.6 and later models the page points to a Reserved Tier instead. The extract did not say whether cached tokens count toward TPM.
  - Source: Rate limits, OpenAI, undated (accessed 16 Nov 2026), https://developers.openai.com/api/docs/guides/rate-limits [type: docs]
  - Confidence: medium (taken from a summarized extract). Volatile: yes. Relevance: core. Verification: page read through a WebFetch summary.
  - Verified: corrected: the original said enterprise customers "can buy a Scale Tier"; the page now sends GPT-5.6 and later models (which includes GPT-6) to a Reserved Tier. The page also describes a `slow_down` ramp-rate error (V4). The tables label models only as Astra, Sol, Terra and Luna; a listed model does not confirm access. The page still does not say whether cached tokens count toward TPM. Tier table and limits confirmed in two separate reads.

**C34.** OpenAI prices Standard, Batch, Flex and Priority processing separately. Priority was renamed "Fast mode" on 30 July 2026 and costs about 2× Standard; Batch and Flex cost 0.5×.
  - Details: Prices per million tokens (input / cached input / output) are gpt-6.1-terra $1.00/$0.05/$5.00, gpt-6.1-sol $2/$0.10/$10, gpt-6-luna $0.10/$0.01/$0.50, gpt-6-astra $10/$1/$50 and gpt-5.4-mini $0.75/$0.075/$4.50 (short-context rates, up to 272K tokens). Regional processing costs 10% more for models released on or after 5 March 2026. An "Ultrafast" tier, about 6× Standard by the listed prices, is offered only for gpt-6-astra and gpt-6.1-sol.
  - Source: Pricing, OpenAI, undated (accessed 16 Nov 2026), https://developers.openai.com/api/docs/pricing [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: taken from a summarized extract.
  - Verified: corrected: two qualifications. The 10% regional (data-residency) uplift applies to models released on or after 5 March 2026; the page also lists an Ultrafast tier. The 2× and 0.5× multipliers are not stated on the page; they follow from the listed prices (for example gpt-6-astra input $10 Standard, $20 Fast, $5 Batch). The Fast-mode rename date and all five price rows are confirmed in two separate reads.

**C35.** Google's Gemini API has a Free tier and Tiers 1 to 3, which depend on billing history. Priority requests cost 1.8× Standard and by default get 0.3× the standard rate limit; Batch and Flex cost 0.5×.
  - Details:
    - Tier 1 needs a linked billing account and has a $250 cap. Tier 2 needs $100 paid and 3 days, with a $2,000 cap. Tier 3 needs $1,000 and 30 days, with a cap of $20,000 to $100,000+.
    - Gemini 3.8 Flash costs $0.75 input, $3.75 output and $0.075 cached per million tokens until 31 Dec 2026, rising to $1.50, $7.50 and $0.15 on 1 Jan 2027.
    - Gemini 3.1 Pro Preview costs $2 input and $12 output for prompts up to 200,000 tokens.
    - Gemini 2.5 Pro is deprecated, and from 1 Dec 2026 its requests route to Gemini 3.8 Flash.
    - The rate-limits page lists only a few per-model limits; for most models it says limits are shown in AI Studio.
  - Source: Rate limits and Pricing, Google AI Studio (Gemini API), undated (accessed 16 Nov 2026), https://aistudio.google.com/docs/rate-limits and https://aistudio.google.com/docs/pricing [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: taken from a summarized extract.
  - Verified: corrected (minor): the original said the page listed no per-model RPM or TPM; it lists a few (for example Gemini Omni Flash and Gemini Decision 1, plus Batch enqueued-token limits) and points to AI Studio for the rest. The 1.8×, 0.5× multipliers follow from listed prices; the 0.3× default Priority rate limit is stated. Gemini 3.1 Pro Preview is $4/$18 above 200,000 tokens. All other figures confirmed.

**C36.** Azure sells provisioned throughput as PTUs (provisioned throughput units), which work with any supported model and are granted per region. They are billed hourly per PTU or through 1-month or 1-year reservations. Overflow requests that get a 429 can spill over to a standard deployment. Quota does not guarantee capacity.
  - Details:
    - Deployment types are Standard, Priority processing (pay per token with a per-model latency target), Provisioned and Batch.
    - Provisioned comes in Global, Data Zone and Regional versions: GlobalProvisionedManaged, DataZoneProvisionedManaged and ProvisionedManaged.
    - Sizing uses requests per minute, prompt and response sizes, an output-to-input ratio and the cache rate.
    - Cached input does not consume PTUs on models before GPT-6 Astra; for GPT-6 Astra, cache reads and writes count.
    - Spillover can be set per request with the x-ms-spillover-deployment header.
    - Reservations do not guarantee capacity either.
  - Source: Provisioned throughput for Foundry Models, Microsoft Learn, 15 Jul 2026, https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/provisioned-throughput [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: raw page text read.
  - Verified: confirmed (raw page text; page dated 15 Jul 2026). Quota is per subscription, per region and per deployment type. Spillover limits are in V8.

**C37.** Amazon Bedrock now has four service tiers: Reserved, Priority, Standard ("default") and Flex, chosen per request with service_tier. Reserved requires at least 100,000 input and 10,000 output tokens per minute for 1 or 3 months, and targets 99.5% uptime.
  - Details:
    - Reserved has a fixed monthly price per 1,000 tokens per minute and overflows to Standard. Its usage counts input tokens plus cache-write tokens.
    - Priority costs a premium and needs no reservation. Flex is discounted for work that can tolerate latency.
    - Priority, Standard and Flex share one on-demand quota.
    - CloudWatch reports the tier that actually served each request as ResolvedServiceTier.
    - The older Provisioned Throughput product sells model units billed hourly, with no commitment or 1-month or 6-month terms.
  - Source: Service tiers for optimizing performance and cost, AWS, undated (accessed 16 Nov 2026), https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html; Provisioned Throughput, AWS, undated, https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: raw page text read.
  - Verified: confirmed (raw page text). Extra details: Reserved access goes through the AWS account team and is billed until the reservation is deleted; the reserved capacity is separate from on-demand quota; the service_tier values are "reserved", "priority", "default" and "flex"; tier support varies by model.

**C38.** Google's Provisioned Throughput, now documented under the name "Gemini Enterprise Agent Platform", is a fixed-cost, fixed-term reservation sold at a monthly or weekly price, aimed at chatbots and agents that need steady throughput.
  - Details: The overview page fetched does not give unit sizes or token burndown rates.
  - Source: Provisioned Throughput overview, Google Cloud, undated (accessed 16 Nov 2026), https://docs.cloud.google.com/vertex-ai/generative-ai/docs/provisioned-throughput/overview [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: niche. Verification: taken from a summarized extract; the detail pages were not read.
  - Verified: confirmed. The page mentions "several term-lengths" with weekly and monthly prices, and "control of overages" without saying how overage traffic is handled.

**C39.** NVIDIA's TensorRT-LLM offline benchmark shows one H100 serving Llama 3.1 8B (FP8) at about 3,276 output tokens a second for requests of 2,048 input and 128 output tokens. That is about 25.6 requests or 52,000 input tokens a second. Two H100s serve Llama 3.3 70B (FP8) at 723 output tokens a second for the same request shape.
  - Details:
    - At 5,000 input and 500 output tokens: 8B gives 3,276 (H100) and 3,758 (H200); 70B on two GPUs gives 865.6 (H100) and 978.3 (H200).
    - 70B in FP4 on one B200 gives 1,330 at 2,048/128 and 1,427 at 5,000/500.
    - The metric is "Total Output Throughput". The runs use synthetic fixed-length data in maximum-throughput mode, with TensorRT-LLM v0.21; the page was last updated 15 Sep 2025.
    - By my derivation, both the 8B and 70B rows imply about 810–840 TFLOPS per GPU of prefill work, roughly 41–42% of the H100's dense FP8 peak. That also suggests the 70B figure covers both GPUs together.
  - Source: Performance Overview, NVIDIA TensorRT-LLM, 15 Sep 2025, https://nvidia.github.io/TensorRT-LLM/performance/perf-overview.html [type: docs]
  - Confidence: high for the numbers; medium for the per-GPU reading. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: confirmed. Exact values: 3,275.55 and 3,276.47 (8B, H100), 3,390.69 and 3,758.08 (H200), 723.40 and 865.55 (70B, H100 TP2), 747.55 and 978.28 (H200 TP2), 1,330.35 and 1,427.44 (B200 FP4 TP1). The page does not say whether figures are per GPU or per system. It is still the published page, but TensorRT-LLM's GitHub now shows a v1.4.0rc3 pre-release (6 Nov), so the v0.21 table is old. I re-ran the TFLOPS derivation: 839 TFLOPS (8B) and 810 TFLOPS per GPU (70B over two GPUs).

**C40.** An H100 SXM provides 3,958 TFLOPS in FP8 and 1,979 TFLOPS in BF16 with sparsity (half that dense), 80 GB of memory and 3.35 TB/s of memory bandwidth.
  - Details: The H100 NVL provides 3,341 and 1,671 TFLOPS with sparsity, 94 GB and 3.9 TB/s. Prefill compute is about 2 × active parameters × tokens, so a 30B dense model on a 6,150-token call needs about 369 TFLOP.
  - Source: NVIDIA H100 Tensor Core GPU, NVIDIA, undated, https://www.nvidia.com/en-us/data-center/h100/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: read on the page.
  - Verified: confirmed (specification table; tensor-core figures carry the "with sparsity" footnote).

**C41.** Qwen's own speed benchmark ran one request at a time on one H20 GPU, with 6,144 input and 2,048 output tokens on SGLang. Qwen3-30B-A3B, a mixture-of-experts model with about 3B parameters active per token, ran at 490 tokens a second in BF16 and 551 in FP8. The dense Qwen3-32B ran at 78 and 166.
  - Details: Speed is measured as (prompt + generated tokens) ÷ time, on SGLang 0.4.6.post1. Because it is a single request, it anchors latency rather than throughput. It shows the mixture-of-experts model is about 3 to 6 times faster.
  - Source: Speed Benchmark, Qwen team (Alibaba), undated (accessed 16 Nov 2026), https://qwen.readthedocs.io/en/latest/getting_started/speed_benchmark.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: confirmed (H20 96GB, batch size 1; exact values 490.10, 551.34, 77.82 and 165.71).

**C42.** SGLang's deployment of DeepSeek-V3 across 96 H100s, with the model's experts spread over many GPUs (expert parallelism), reached 52,300 input and 22,300 output tokens a second per 8-GPU node for 2,000-token inputs. That works out to about $0.20 per million output tokens.
  - Details: Prefill on 4 nodes (32-way expert parallelism) gave 57,700, 54,500 and 50,300 tokens a second per node at 1k, 2k and 4k input. Decode on 9 nodes (72-way), with batch size 256, gave 22,282 tokens a second per node. Prefill and decode ran on separate GPUs. By my arithmetic, that is about 6,500 input and 2,800 output tokens a second per GPU.
  - Source: Deploying DeepSeek with PD Disaggregation and Large-Scale Expert Parallelism on 96 H100 GPUs, LMSYS / SGLang team, 5 May 2025, https://lmsys.org/blog/2025-05-05-large-scale-ep/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: confirmed (exact prefill values 57,674, 54,543 and 50,302; 12 nodes; the $0.20 figure is the blog's own estimate for running the deployment, about a fifth of DeepSeek's official API price).

**C43.** vLLM's automatic prefix caching reuses stored attention (KV-cache) blocks when their chain of hashes matches. Each hash covers the parent block's hash, the block's tokens and extras such as LoRA IDs or a cache salt. Only full blocks are cached, and the least recently used blocks are evicted first. This is what makes re-sending an agent's prefix cheap on a self-hosted server.
  - Details: The default hash is sha256 as of v0.11, configurable with --prefix-caching-hash-algo. Partly filled blocks never hit: in the docs' example with 4-token blocks, a request sharing 10 tokens reuses only 8.
  - Source: Automatic Prefix Caching (design doc), vLLM project, undated (latest), https://docs.vllm.ai/en/latest/design/prefix_caching.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: confirmed. Other hash options are sha256_cbor (reproducible), xxhash and xxhash_cbor (faster, non-cryptographic, with a collision warning for multi-tenant use); the cache salt is mixed into the first block's hash; multimodal input hashes are also extras.

**C44.** Lambda's self-serve GPU prices in November 2026 are $4.59 per H100-hour and $7.69 per B200-hour on 8-GPU instances, slightly higher on smaller instances.
  - Details: A single H100 SXM costs $4.89 an hour and a single B200 $7.99. Reserved "1-Click Clusters" cost $5.54 to $6.16 per H100-hour for terms of 2 weeks to 1 year.
  - Source: Pricing, Lambda, undated (accessed 16 Nov 2026), https://lambda.com/pricing [type: docs]
  - Confidence: medium (the reader inferred which table belongs to which instance size). Volatile: yes. Relevance: useful. Verification: taken from a summarized extract.
  - Verified: confirmed, with the same caveat: my reader also mapped tables to sizes by tab order (H100 $4.59, $4.69, $4.79, $4.89 and B200 $7.69, $7.79, $7.89, $7.99 for 8×, 4×, 2×, 1×). H100 1-Click Clusters run $6.16 (16 GPUs), $5.85 (64) and $5.54 (256); B200 clusters $8.87–$9.86; terms over a year go through sales.

**C45.** Twilio's US voice prices as of October 2026, per minute:
  - $0.0085 to receive a call on a local number
  - $0.022 to receive a call on a toll-free number
  - $0.0040 over SIP or bring-your-own-carrier
  - $0.0044 to stream call audio to your own server (Media Streams)
  - $0.07 for ConversationRelay, which connects calls to your LLM
  - Details: Outbound US calls cost $0.014 a minute. Numbers cost $1.15 a month (local) and $2.15 (toll-free).
  - Source: Programmable Voice pricing (United States), Twilio, Oct 2026, https://www.twilio.com/en-us/voice/pricing/us [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: taken from a summarized extract.
  - Verified: confirmed (page states pricing is current as of October 2026; SIP and BYOC are $0.0040 inbound and outbound).

**C46.** Deepgram's pay-as-you-go prices:
  - streaming speech-to-text: $0.0048 a minute for Nova-3 (down from $0.0077) and $0.0065 for Flux English
  - Aura-2 text-to-speech: $0.030 per 1,000 characters
  - bundled Voice Agent API: $0.075 a minute
  - concurrency: 150 streams at once
  - Details: On the Growth plan, Nova-3 costs $0.0042, Flux $0.0057, Aura-2 $0.027 and the agent $0.068. Agent tiers where you supply your own LLM or TTS cost $0.050 to $0.065 a minute, and the Advanced tier $0.163. Growth allows 225 concurrent speech-to-text streams, and the Voice Agent allows 60 concurrent sessions in North America. Agents are billed on WebSocket connection time. The page's FAQ still showed the older hourly prices.
  - Source: Pricing, Deepgram, undated (accessed 16 Nov 2026), https://deepgram.com/pricing [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: taken from a summarized extract, which noted the FAQ mismatch.
  - Verified: confirmed. The Nova-3 figures are for monolingual streaming (multilingual $0.0058); Flux was previously $0.0077; the Growth Voice Agent limit is 60 sessions in North America and 45 in Europe, Australia and India, and no pay-as-you-go agent limit is stated; the FAQ's $0.46/hour matches the old per-minute rate.

**C47.** AssemblyAI bills streaming speech-to-text by WebSocket session time, idle time included. STT-3.7-Realtime costs $0.30 an hour and its voice-agent variant $0.45 an hour. The older Voice Agent API is being retired.
  - Details: Universal-Streaming, now replaced, cost $0.15 an hour. TTS-1 costs $15 per million characters. Pay-as-you-go allows 100 new streams a minute. Its LLM Gateway bills per token.
  - Source: Pricing, AssemblyAI, undated (accessed 16 Nov 2026), https://www.assemblyai.com/pricing [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: taken from a summarized extract.
  - Verified: confirmed. The page's example: a connection open 60 minutes with 30 minutes of audio is billed 60 minutes. The previous-generation Universal-3.6 Pro Realtime is $0.45/hour; the free tier allows 5 new streams a minute.

**C48.** ElevenLabs prices:
  - Flash/Turbo text-to-speech: $0.04 per 1,000 characters (v2 and v3: $0.08)
  - Scribe realtime speech-to-text: $0.22 an hour
  - Agents platform: $0.08 a minute (burst pricing $0.16 for connected audio above the concurrency limit), with 4 to 40 concurrent calls depending on plan; LLM usage is billed on top for the Realtime v1 agent models
  - Details: The Realtime v1 Mini model costs $0.20 input and $6.00 output per million tokens; v1 Max costs $1.80 and $9.00. Plans run from Starter at $6 a month to Business at $990.
  - Source: API pricing, ElevenLabs, undated (accessed 16 Nov 2026), https://elevenlabs.io/pricing/api [type: docs]
  - Confidence: medium (the reader inferred which figure belongs to which plan). Volatile: yes. Relevance: useful. Verification: taken from a summarized extract.
  - Verified: corrected (minor): the page shows "$0.08 + LLM usage" for the Realtime v1 models; for the agents' Speech Engine it gives $0.08 a minute without saying whether LLM usage is extra. The concurrency mapping (Free 4, Starter 6, Creator 10, Pro 20, Scale 30, Business 40) was again inferred from plan order. Scribe v3 Live and v2 Realtime are both $0.22 an hour.

**C49.** OpenAI's speech-to-speech models bill audio as tokens: 1 token per 100 ms of user audio (600 a minute) and 1 per 50 ms of model audio (1,200 a minute). The whole conversation is re-sent on every turn. gpt-realtime-2.1 costs $32 per million audio input tokens ($0.40 cached) and $64 per million audio output tokens. That is about $0.019 per minute of user speech and $0.077 per minute of model speech, before the re-sent context.
  - Details: gpt-realtime-2.1-mini costs $10 in and $20 out ($0.30 cached); text costs $4 in and $24 out. Truncation settings (retention_ratio, token_limits.post_instructions) cap the context. Transcription costs $0.006 a minute for gpt-4o-transcribe, $0.003 for gpt-4o-mini-transcribe and $0.0045 for gpt-transcribe. The per-minute figures are my arithmetic.
  - Source: Pricing and Realtime API costs guide, OpenAI, undated (accessed 16 Nov 2026), https://developers.openai.com/api/docs/pricing and https://developers.openai.com/api/docs/guides/realtime-costs [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: core. Verification: taken from a summarized extract.
  - Verified: confirmed. The $4/$24 text prices are for gpt-realtime-2.1; the mini's text prices are $0.60/$2.40. The full parameter name is session.truncation.retention_ratio. Prompt caching of earlier turns is best-effort (V10).

**C50.** Google's Gemini 3.8 Live speech-to-speech model costs $3.00 per million audio input tokens ($0.005 a minute) and $12.00 per million audio output tokens ($0.018 a minute). Text costs $0.75 in and $4.50 out.
  - Details: Gemini 3.1 Flash Live Preview has the same rates. Gemini 2.5 Flash Native Audio charges $3 for audio in and $12 for audio out.
  - Source: Pricing, Google AI Studio, undated (accessed 16 Nov 2026), https://aistudio.google.com/docs/pricing [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: taken from a summarized extract.
  - Verified: confirmed. Gemini 3.1 Flash Live Preview is listed in the same price table as 3.8 Live, so the same rates appear to apply; Gemini 2.5 Flash Native Audio text is $0.50 in and $2.00 out.

**C51.** Guidance from Zomato's Nugget puts a comfortable voice-agent response gap at about 0.5 to 1.2 seconds; people leave 200–300 ms between turns, and gaps over 1.5 seconds feel frozen. It argues that slow-tail latency at peak (P95 and P99) matters more than the average.
  - Details: One example averages 1.4 seconds, with 1 call in 20 taking 3.4 seconds. The post mentions 5× traffic spikes at e-commerce peaks without a source. An over-cautious system may wait for 800 ms of silence before deciding the caller has finished.
  - Source: Voice AI Latency: Why the Industry Is Measuring the Wrong Metric, Nugget, 28 Sep 2026, https://nugget.com/resources/voice-ai-latency/ [type: company-blog]
  - Confidence: low (opinion). Volatile: no. Relevance: useful. Verification: page read.
  - Verified: confirmed. The 200–300 ms human gap cites a PNAS study; the post also says replies under 500 ms feel rushed.

**C52.** Uber announced its intention to make a takeover offer for Delivery Hero on 16 July 2026. Acceptance periods run to 24 November 2026, and closing is expected in the second half of 2027. DoorDash completed its acquisition of Deliveroo on 2 October 2025.
  - Details: The companies operate independently until closing. The consequence for sizing work is that market-level order counts will sit in fewer, consolidated filings.
  - Source: Q3 2026 Trading Update (slide "Transaction timeline"), Delivery Hero SE, 28 Oct 2026 (URL as C5) [type: other]; the Deliveroo date is from the DoorDash Q4 2025 release (as C1)
  - Confidence: medium. Volatile: yes. Relevance: niche. Verification: slide text extracted.
  - Verified: confirmed (slide text extracted locally). Acceptance period 27 Aug–5 Nov 2026 and additional period 11–24 Nov 2026; offer document 27 Aug 2026; offer amended 21 Oct 2026. Delivery Hero's IR site (https://ir.deliveryhero.com/) names Uber as the bidder. The additional acceptance period was still open on 16 Nov 2026.

**C53.** DoorDash says it has shipped AI agents for consumers: Ask DoorDash (which suggests restaurants similar to a customer's usual orders), Text DoorDash (ordering by text outside the app), and an MCP server (a Model Context Protocol endpoint) that outside AI agents can use. None of the three is described as a support agent, but agent traffic from other companies may reach order and support tools too.
  - Details: The Q3 2026 letter gives no volumes. My inference: agent clients need their own authentication and rate limits.
  - Source: as C2 [type: other]
  - Confidence: high for the statement; low for the inference. Volatile: yes. Relevance: useful. Verification: read in the filing.
  - Verified: corrected: the release describes Ask DoorDash as a discovery agent and Text DoorDash as an ordering channel; it presents them as agents that solve customer problems, not as support agents. The original's "support traffic may start arriving from other companies' agents" remains the author's inference.

### Worked estimate (FoodCo support agent; every unsourced input is marked ASSUMPTION)

This estimate sizes a US-scale food-delivery app. All figures scale linearly with order volume.

| Step | Value | Basis |
|---|---|---|
| 1. Orders per day | 10.0 M | DoorDash Q3 2026: 993M ÷ 92 days = 10.8M a day (C2). Delivery Hero: ≈1.0B a quarter ≈ 10.9M a day (C5). Rounded down. For a grocery-scale app, use 1M a day (Instacart, C4). |
| 2. Contacts per order | 0.10 (range 0.04–0.18) | ASSUMPTION, triangulated from three figures: Zomato's 0.18 tickets per order, whose ticket mix the source does not define and which apparently includes bot-resolved tickets (C9); Klarna's 0.034 chats per payment (C11); and DoorDash's Dasher calls at roughly 0.03–0.07 per order (C13, an assumed range). |
| 3. Conversations per day | 1.0 M (80% chat, 20% voice) | Steps 1 × 2. The channel mix is an ASSUMPTION. |
| 4. Average arrival rate | 11.6 conversations a second | 1.0M ÷ 86,400 seconds. |
| 5. Peak arrival rate | 34.7 a second at ×3 (book convention); 57.9 a second at ×5 (stress case) | ×5 comes from Grubhub, where the peak clock hour is 4.9–5.2 times the 24-hour average (C17–C18), and the busiest rolling 60 minutes 5.4–5.7 times (V6). That support traffic peaks with orders is an ASSUMPTION: it really lags orders by 30–60 minutes and is more spread out. |
| 6. Model calls per conversation | 8 | From the first-round formula. ABCD's human-to-human chats average 22 turns and 3.7 actions (C20), and AI chats are shorter (Klarna: under 2 minutes against 11, C11). The value 8 is an ASSUMPTION. |
| 7. Peak model calls | 278 a second (×3); 463 a second (×5) | Steps 5 × 6. That is 16,700 or 27,800 requests a minute. |
| 8. Concurrent conversations | ≈8,300 (×3); ≈13,900 (×5) | Little's law: concurrent = arrival rate × duration. The 4-minute average duration is an ASSUMPTION. |
| 9. Tokens per conversation | 71,800 input, of which 64,850 are cache reads and 6,950 are uncached or cache writes; 1,200 output | The input is the sum over k = 0 to 7 of (6,000 + 850k). A 5,000-token block of system prompt and tool definitions shared by all conversations is an ASSUMPTION. The total matches the token use derived from τ-bench, about 73,000 (C22). If those figures were measured with an older tokenizer, multiply by about 1.3 for Claude 4.7+ (C32). |
| 10. Peak tokens (×3) | 2.49M input tokens a second (241,000 uncached, or 14.5M a minute); 41,700 output tokens a second (2.5M a minute) | Steps 5 × 9. |
| 11. Rate-limit check | Over all three Scale-tier limits for one model (10M ITPM, 2M OTPM, 13,000 RPM; C29–C30) | Options: the Custom tier, spreading traffic across models, regions or providers, or Bedrock Reserved, Azure PTUs or Google Provisioned Throughput (C36–C38). On OpenAI's Grow tier, Luna fits (180M TPM and 30,000 RPM). Terra does not: its 15,000 RPM is below the 16,700 needed whatever the cache rule, and its 40M TPM is too low if cached tokens count (not stated; C33). The Scale tier's $200,000 monthly spend cap also binds for a Sonnet-class model (V1). |
| 12. Model cost per conversation, with caching | Haiku 5.5 $0.0021; gpt-6-luna $0.0019; Gemini 3.8 Flash $0.0146; gpt-6.1-terra $0.0162; Sonnet 5.5 $0.0359; Opus 5.5 $0.0717 | List prices from C32, C34 and C35. Anthropic cache writes are priced as 5-minute writes (1.25×). OpenAI and Gemini cache writes are billed at base input price, an ASSUMPTION. Without caching: Haiku 5.5 $0.0078, Sonnet 5.5 $0.156. Gemini 3.8 Flash prices double on 1 Jan 2027 (C35). |
| 13. Model cost per day | Haiku 5.5 ≈ $2.1k (≈$2.8k with overhead); Sonnet 5.5 ≈ $35.9k (≈$46.6k with overhead) | Steps 3 × 12. The +30% overhead covers guardrail classifiers, LLM-judge sampling and retries, and is an ASSUMPTION. |
| 14. Voice cost per day | ≈$24k a day at $0.030 a minute; ≈$35k with toll-free numbers | Assumes 200,000 calls × 4 minutes = 800,000 minutes (ASSUMPTION). Per minute: Twilio local inbound $0.0085 + Media Streams $0.0044 (C45), Deepgram Nova-3 $0.0048 (C46), and Aura-2 at about 400 characters a minute ≈ $0.012 (character rate is an ASSUMPTION). A bundled agent at $0.075 a minute would cost about $60k a day. Peak concurrent calls ≈ 1,700 at ×3, far above Deepgram's 150 (pay-as-you-go) and ElevenLabs' 40 (plan), so enterprise contracts are needed. |
| 15. Human cost per contact | US onshore: $3.70–$4.93 per chat and $7.40–$9.87 per call (blended $4.44–$5.92). Zomato's outsourced agents (location not stated): about $0.38 per human-handled ticket. | Onshore: $21.53 an hour (C25) × a loaded-cost multiplier of 1.5–2.0 (ASSUMPTION), with an 11-minute handle time (Klarna's pre-assistant figure, C11), 80% occupancy (ASSUMPTION) and 2 chats at once (ASSUMPTION). Zomato figure from C10, if its $20M estimate is annual. |
| 16. All-human baseline per day | Onshore $4.4M–$5.9M; Zomato-style outsourced ≈$0.38M | 1.0M contacts × step 15. |
| 17. Hybrid: 70% resolved by AI | Remaining 300,000 human contacts cost $1.33M–$1.78M a day onshore, or ≈$0.11M at Zomato's outsourced rate | The 70% is an ASSUMPTION, set against Fin's 76% average (C16), Zomato's 80–85% automation (C10) and Anthropic's 70–80% target (C28). |
| 18. Vendor outcome pricing, same volume | Fin: $0.99 × 700,000 resolutions ≈ $0.69M a day. Salesforce: $2 × 1M conversations = $2.0M a day. | C26–C27. |
| 19. Self-hosting cross-check | ~30B dense model in FP8 on H100: ≈188 GPUs without prefix caching, ≈31 with it | A compute-bound prefill of ≈13,500 tokens a second per GPU, at 41% of the dense FP8 peak implied by C39–C40. Without prefix caching each call re-processes its whole prompt, which averages 71,800 ÷ 8 ≈ 8,975 input tokens plus 150 output, so ≈1.5 calls a second per GPU. With prefix caching, assumed at ≈9 calls a second per GPU (ASSUMPTION; C43). Holding these GPUs for 24 hours at $4.59 an hour (C44) costs ≈$20.7k a day without caching and ≈$3.4k with it, before redundancy. A mixture-of-experts model with ≈3B active parameters needs about 10 times less compute per token (C41). |

What the estimate shows:

- Tokens cost $2k to $47k a day. That is about 100 to 3,000 times less than an all-human onshore team ($4.4M–$5.9M a day), and about 15 to 1,000 times less than vendor outcome pricing ($0.69M–$2M a day). The smallest gap is against Zomato-style outsourced agents handling the 30% that AI leaves (about $0.11M a day): only about 2 to 50 times.
- One percentage point of resolution rate is 10,000 contacts a day. Onshore, that is worth $44k to $59k a day, about the size of the entire Sonnet-class token bill.
- Refund mistakes matter as much. Suppose 30% of contacts end in a credit averaging $10 (ASSUMPTION; no source found). Credits then total $3M a day, and a 1% error rate in refund decisions costs about $30k a day, the same order as the token bill. Enforcing refund policy in deterministic code, outside the model, is worth more than switching to a cheaper model.
- At this scale, a small API model with caching (about $2k to $3k a day) costs no more than self-hosting (about $3.4k to $20.7k a day before redundancy). Self-hosting makes sense for control, data residency or fine-tuned behaviour.

*Verifier's notes on the worked estimate:* I re-ran every step. Steps 4–10, 12–14, 16–18 and the first three conclusions are arithmetically right. Four steps changed:
- Step 11: the original checked only OpenAI's TPM. Terra's 15,000 RPM on Grow (C33) is also below the 16,700 RPM needed, so Terra fails at 3× peak whatever the cache rule. The spend-cap sentence is new (V1).
- Step 15: the original said "India in-house". The case study says the 4,000+ agents were outsourced and gives no location, and the $20M is itself an estimate (C10).
- Step 19: the original gave ≈126 GPUs and ≈$13.9k a day without prefix caching. That used a 6,150-token call (the first step's prefix). The estimate's own average call is ≈9,125 tokens, which gives ≈188 GPUs and ≈$20.7k a day. The with-caching figure is unchanged because it rests on an assumed rate.
- Step 5: the rolling-window figure was added (V6).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes |
|---|---|---|---|---|---|---|
| ABCD | https://github.com/asappresearch/abcd | ASAPP's customer-service dialogues with policy-constrained actions | no releases; paper at NAACL 2021 | MIT | 91 (16 Nov 2026); 31 forks | 10,042 dialogues; about 22 turns each (C20) |
| τ²-bench / τ-bench 2.0 | https://github.com/sierra-research/tau2-bench | Sierra's benchmark of agents talking to simulated users with tools: mock, airline, retail, telecom, banking_knowledge, intake; text and full-duplex voice; six languages since 2.0 | 2.0.0 on 19 Oct 2026 (CHANGELOG); no GitHub release entries | MIT | ~2.5k (16 Nov 2026); 650 forks | leaderboard at taubench.com; 2.0 scores not comparable with 1.x (C23–C24) |
| mdrplib | https://github.com/grubhub/mdrplib | Grubhub's 240 meal-delivery routing instances plus a solution checker | 3 commits; commit dates not shown; documentation PDF dated 25 Feb 2018 | none shown on page | 79 (16 Nov 2026); 25 forks | order placement times show a lunch and dinner shape; instances are sampled from single historical days (C17–C18, V6–V7) |
| vLLM | https://github.com/vllm-project/vllm | open-source inference server with automatic prefix caching | v0.34.0, released 16 Nov (year not shown on the page; taken as 2026) | Apache-2.0 | 97.1k (16 Nov 2026) | design doc in C43 |
| TensorRT-LLM | https://github.com/NVIDIA/TensorRT-LLM | NVIDIA's inference library and its published throughput tables | newest GitHub release v1.4.0rc3 (pre-release, 6 Nov; README badge 1.4.0rc4); perf tables still from v0.21, page updated 15 Sep 2025 | Apache-2.0 | 15.1k (16 Nov 2026) | C39 |
| SGLang | https://github.com/sgl-project/sglang | open-source inference server (prefix sharing; separate prefill and decode; expert parallelism) | v0.5.23, released 2 Nov (year not shown; taken as 2026) | Apache-2.0 | 39.0k (16 Nov 2026) | C42 |
| Fin (Intercom) | https://fin.ai/ | hosted customer-support agent | n/a (Apex 2.0 models) | proprietary | n/a | $0.99 per outcome; 76% average resolution, vendor-reported (C16, C26) |
| Agentforce (Salesforce) | https://www.salesforce.com/agentforce/pricing/ | hosted agent platform | n/a | proprietary | n/a | $2 per conversation or $0.10 per action (C27) |
| Nugget ("Nugget by Zomato") | https://nugget.com/ | conversational-AI support platform (chat, voice, evals, builder, insights, journeys) used by Zomato | n/a | proprietary | n/a | 11M tickets a month at Zomato (C9–C10); relationship to Zomato described only as a partnership and by branding |
| Deepgram Voice Agent API | https://deepgram.com/pricing | bundled speech-to-text, LLM and text-to-speech voice agent | n/a | proprietary | n/a | $0.075 a minute; billed on connection time (C46) |
| ElevenLabs Agents | https://elevenlabs.io/pricing/api | voice-agent platform | n/a | proprietary | n/a | $0.08 a minute; LLM extra on Realtime v1 models; 4 to 40 concurrent calls (C48) |
| Twilio ConversationRelay | https://www.twilio.com/en-us/voice/pricing/us | connects phone calls to your own LLM | n/a | proprietary | n/a | $0.07 a minute, plus carrier minutes (C45) |

*Verifier's notes on the table:* every row was re-opened on 16 Nov 2026. Changes: τ²-bench's latest version is 2.0.0 (19 Oct 2026), not 1.0.1, and its domain list now includes mock; mdrplib's "Feb 2018" is the documentation date, since commit dates are not shown; the vLLM, TensorRT-LLM and SGLang licenses (previously from memory) are confirmed as Apache-2.0, and their versions and stars were filled in from the repository and releases pages (https://github.com/vllm-project/vllm/releases, https://github.com/NVIDIA/TensorRT-LLM/releases, https://github.com/sgl-project/sglang/releases); Nugget's row no longer says it was spun out of Zomato.

## Case studies

**1. Zomato customer support on Nugget (India, food delivery and quick commerce), reported 2024–2026.**
- What it does: support for customers, restaurants and delivery partners. Named contact types are delayed orders, damaged packages, refund requests, restaurant queries and delivery-partner concerns.
- Architecture:
  - one workspace across chat, voice, social, in-app and internal channels
  - a multilingual chat agent that can trigger an escalation, cancellation or refund
  - image analysis that checks refund claims (wrong item, spills, damaged packaging, stock-photo fraud)
  - a co-pilot for human agents (customer profile, issue diagnosis, recommended resolutions)
  - 8–10 earlier tools (Zendesk, Freshdesk, Zoho, Salesforce and others) consolidated into one
- Evaluation: CSAT, average handle time and automation rate.
- Numbers (vendor-reported by Nugget, a platform branded "Nugget by Zomato"; the page calls it a partnership):
  - about 11M tickets a month, about 750M orders in 2024, and 18.5M monthly users
  - automation up from about 60% to 85% (the page's impact table says 80%+)
  - up to 70% of refunds automated
  - agents down from more than 4,000 outsourced agents to about 1,000
  - cost down from about $20M (an estimate at current order volume and historical cost per resolution) to $9M
  - handle time down from 13 to 9 minutes
  - CSAT up 25%
- Lessons: refund automation depends on checking evidence such as photos, not on the conversation alone. The "automation rate" is not defined, its two stated values disagree, and the case study is marketing.
- Date: updated 27 Jul 2026. URL: https://nugget.com/resources/zomato-case-study/
- Verified: corrected: architecture, contact types and metrics confirmed on the page; added that the agents were outsourced, that the automation figure appears as both 85% and 80%+, that the $20M is a scaled estimate, and that the page does not describe Nugget as Zomato's own product.

**2. DoorDash Dasher phone support (AWS case study), work done in early 2024.**
- What it does: self-service phone support for couriers.
- Architecture:
  - Amazon Connect for calls, Amazon Lex for speech
  - Claude 3 Haiku on Bedrock with RAG through Knowledge Bases for Bedrock
  - a test and evaluation framework on SageMaker (which raised testing capacity 50×)
- Numbers (AWS-reported):
  - hundreds of thousands of calls a day
  - responses in 2.5 seconds or less
  - escalations to people down by thousands a day
  - built in 8 weeks, with development time down 50%
  - an earlier Lex phone menu had already cut transfers by 49%
- Lessons: the latency budget drove the choice of the smallest model, and an evaluation harness came before rollout. The case study gives no resolution or containment percentage for the generative system.
- URL: https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/
- Verified: confirmed (the 12% first-contact-resolution figure on the page belongs to the earlier Lex IVR).

**3. Klarna AI assistant (payments), launched in 2024.**
- What it does: customer-service chat in 23 markets and more than 35 languages.
- Numbers (Klarna-reported):
  - 2.3M conversations in the first month, two-thirds of all chats
  - work equal to 700 full-time agents
  - resolution in under 2 minutes, against 11 minutes previously
  - 25% fewer repeat inquiries
  - a projected $40M profit improvement for 2024
- Later: the Q2 2026 results give customer service and operations cost as $58M (against $51M a year earlier) and make no AI-assistant claims.
- Lesson: track repeat-contact rate alongside deflection, so that cheap but wrong answers cannot pass for success.
- URLs: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ and https://www.klarna.com/international/press/klarna-reports-second-quarter-2026-results/
- Verified: confirmed.

**4. Intercom Fin (multi-tenant support agent vendor), 2026.**
- Architecture: Intercom's own Apex models, including Apex 2.0, Apex Flash 2.0 and Apex for Procedures, used for multi-step procedures. Fin plugs into any helpdesk and covers voice, chat, email and social channels.
- Numbers (Intercom-reported):
  - 76% average resolution rate across more than 12,000 customers
  - about 2M resolutions a week
  - a 99.8% uptime SLA
- Pricing: $0.99 per outcome, with one billable outcome per conversation and no charge for handoffs without an outcome.
- Lesson: outcome pricing makes the definition of "resolved" a contract term. Fin's definition is that no further help is requested after its last answer.
- URLs: https://fin.ai/ and https://fin.ai/pricing
- Verified: confirmed (Apex 2.0 claims +8.6% confirmed resolutions over Apex 1.0; Apex Flash 2.0 is described as a faster voice model).

**5. DoorDash consumer agents and MCP server, 2026.**
- DoorDash's Q3 2026 letter says it shipped Ask DoorDash (restaurant discovery), Text DoorDash (ordering by text) and an MCP server for outside AI agents. No architecture or volumes are given.
- Lesson: a support agent's tools such as order lookup and refunds may also be exposed to third-party agents, so they need authentication and rate limits per client.
- URL: https://www.sec.gov/Archives/edgar/data/1792789/000179278926000062/proddashex991-pressrelease.htm
- Verified: corrected: the release describes Ask DoorDash as a discovery agent and Text DoorDash as an ordering channel, not support agents (C53); the lesson is the author's inference.

## Interview questions

1. **"Size the model-serving capacity for a support agent at a food-delivery company doing 10M orders a day."** (medium)
   - Go orders → contacts per order (state a range) → conversations a day → average per second → peak.
   - Then peak × steps per conversation gives model calls a second, and × tokens per step gives tokens a second.
   - Check against RPM, ITPM and OTPM limits and the monthly spend cap, and use Little's law for concurrency.
   - Expected answer: about 1M conversations a day and about 35 a second at 3× peak. That is about 280 calls a second, 14.5M uncached input tokens a minute and 2.5M output tokens a minute.
2. **"Why does cost per conversation grow faster than linearly with steps, and what fixes it?"** (medium)
   - Each step re-sends the whole prefix, so total input = n·P + g·n(n−1)/2 for n steps, prefix P and growth g per step.
   - Fixes: prompt caching (reads at 0.05–0.1× the input price and excluded from Anthropic's ITPM), summarizing or truncating history, smaller tool outputs, and fewer steps through better tools.
   - Cite τ-bench: 96% of agent cost was input.
3. **"Your provider's top self-serve tier is 10M input and 2M output tokens a minute per model. Your peak needs 14.5M and 2.5M. What do you do?"** (hard)
   - Raise the cache hit rate.
   - Ask for a custom tier, or buy reserved capacity (Bedrock Reserved with its minimums, Azure PTUs with spillover, Google Provisioned Throughput).
   - Split traffic across models (route intent classification to a cheaper model) and across regions or providers.
   - Shed load gracefully: queue, or a fallback answer with a human handoff.
   - Respect ramp limits during launches (Anthropic's ramp_limit_exceeded, OpenAI's slow_down).
4. **"Compare the cost of an AI-resolved contact with a human one. What dominates the business case?"** (medium)
   - Tokens are about $0.002–0.07 per conversation. Humans cost about $4–10 per contact onshore and under $1 for Zomato's outsourced agents. Vendor outcome prices are $0.99–$2.
   - Resolution rate and wrong refunds dominate; model price does not.
   - Show the one-percentage-point arithmetic.
5. **"Which average do you multiply by the peak factor, and how do you justify the factor?"** (easy)
   - Name the base: the 24-hour average or the operating-hours average.
   - Grubhub data: the peak clock hour is about 2.8× the operating-hour average but about 5× the 24-hour average (5.4–5.7× for the busiest rolling hour), and the peak 15 minutes about 7–8×.
   - Support traffic lags orders and spikes with weather and outages.
6. **"Add a phone channel. What changes in sizing and cost?"** (hard)
   - Costs are per minute: carrier, media streaming, speech-to-text, text-to-speech and LLM (about $0.03–0.08 a minute), or a speech-to-speech model.
   - Concurrency is capped per plan (for example 150 streams on pay-as-you-go), and some vendors bill connection time including idle.
   - The latency budget is a response gap of about 0.5–1.2 seconds, with attention to the slow tail.
   - Speech-to-speech models re-bill the context every turn, and their caching is best-effort.
7. **"Would you self-host a 30B open model for this?"** (hard)
   - A 30B dense model in FP8 handles about 2 calls a second per H100 at 6k input tokens, or about 1.5 at this agent's average 9k-token call; prefix caching or a mixture-of-experts model raises that several times.
   - At peak that means about 30–190 GPUs, or $3k–$21k a day at $4.59 an hour, against about $2k a day for a small API model with caching.
   - Self-hosting pays off for control, data residency, fine-tuning or a very high, steady load, and you must plan for redundancy and autoscaling.
8. **"No company publishes contacts per order. How do you estimate it?"** (medium)
   - Triangulate: a platform's support tickets ÷ orders (Zomato ≈ 0.18, ticket mix undefined), chats per payment at another consumer platform (Klarna ≈ 0.034), and calls per order from courier support (DoorDash ≈ 0.03–0.07).
   - Separate customers from restaurants and riders, and bot-only sessions from human ones.
   - Give a range and a sensitivity table.
9. **"Which metrics stop you declaring success too early?"** (medium)
   - Resolution rate with a clear definition, repeat-contact rate within 24–72 hours, escalation precision and recall, refund accuracy and credits per order, CSAT, P95 latency and cost per resolution.

*Verifier's note:* questions 1, 3, 4, 5, 6, 7 and 8 were adjusted to match the corrected claims (spend caps, OpenAI slow_down, outsourced agents, rolling-window peaks, best-effort realtime caching, the corrected GPU count and the undefined Zomato ticket mix).

## Common misconceptions

- **Mistake:** "Tokens per conversation are the size of the final prompt."
  **Correction:** every agent step re-sends the context, so you must sum over the steps. Eight steps over a growing 6k prefix comes to about 72k input tokens, and in τ-bench input was 95.9% of agent cost.
  **Source:** τ-bench (C22).
- **Mistake:** "Orders per day ÷ 86,400 × 3 gives the peak."
  **Correction:** in real Grubhub city-days the peak hour is about 5× the 24-hour average (5.4–5.7× on a rolling window) and the peak 15 minutes about 7–8×. A factor of 3 only fits the average over operating hours.
  **Source:** mdrplib instances (C17–C18, V6).
- **Mistake:** "Rate limits and provisioned capacity count every input token."
  **Correction:** it differs by provider:
  - Anthropic leaves cache reads out of its input limit.
  - Azure leaves cached input out of PTU usage for models before GPT-6 Astra, but counts it for GPT-6 Astra.
  - Bedrock Reserved counts input plus cache-write tokens.
  **Source:** C30, C36, C37.
- **Mistake:** "Buying provisioned throughput or a reservation guarantees capacity."
  **Correction:** on Azure, neither quota nor a reservation guarantees capacity; you create the deployment first, then reserve. Bedrock Reserved overflows to Standard above the reserved rate.
  **Source:** C36, C37.
- **Mistake:** "Priority tiers are a stable product you can design around."
  **Correction:** Anthropic stopped selling Priority Tier commitments, and OpenAI renamed Priority processing to Fast mode on 30 July 2026 and points GPT-5.6+ capacity buyers to a Reserved Tier. Design for provider churn.
  **Source:** C31, C33, C34.
- **Mistake:** "Model price is the main lever on support cost."
  **Correction:** people cost about $4–10 per contact onshore and vendors charge $0.99–$2 per outcome, while tokens cost about $0.002–0.07. Resolution rate and refund accuracy dominate.
  **Source:** C25–C27, C32.
- **Mistake:** "Streaming speech-to-text is billed only for speech."
  **Correction:** AssemblyAI bills session time, idle included, and Deepgram's Voice Agent bills connection time. Close idle sockets.
  **Source:** C46, C47.
- **Mistake:** "Token counts carry over between model versions."
  **Correction:** Claude models from 4.7 onward produce about 30% more tokens for the same text. Re-measure before you reuse cost models.
  **Source:** C32.
- **Mistake:** "Only a small fraction of orders create support work, so support traffic is small."
  **Correction:** Zomato logs about 18 tickets per 100 orders (ticket mix undefined, bot-resolved tickets apparently included), and Klarna about 3–4 chats per 100 payments. At 10M orders a day, that is hundreds of thousands to over a million conversations a day, which exceeds Fin's whole network of about 286k resolutions a day.
  **Source:** C9, C11, C16.

## What changed recently

- **A new model generation and new tiers in 2026:**
  - Anthropic's limits are now Start, Build, Scale and Custom, with monthly spend caps and ramp limits (C29–C30). Its prices dropped (Haiku 5.5 at $0.10/$0.50, against $1/$5 for Haiku 4.5; cache reads at 0.05× on Opus and Sonnet 5.5) (C32).
  - OpenAI now sells GPT-6 Astra, Sol, Terra and Luna, with tiers renamed Free, Build, Launch and Grow, and a Reserved Tier for GPT-5.6 and later (C33–C34).
  - Google sells Gemini 3.x. Flash prices double on 1 Jan 2027, and Gemini 2.5 Pro requests route to 3.8 Flash from 1 Dec 2026 (C35).
- **Priority products moved:**
  - Anthropic's Priority Tier is legacy and no longer sold (C31).
  - OpenAI renamed Priority processing to "Fast mode" on 30 Jul 2026 (C34).
  - Bedrock added Reserved, Priority and Flex tiers alongside Standard (C37).
  - Azure added a priority-processing deployment type (C36).
- **Tokenizer change:** Claude models from 4.7 onward produce about 30% more tokens for the same text, so cost models built on older counts are off by about 1.3× (C32).
- **Voice got cheaper and is priced per minute:**
  - Deepgram Nova-3 fell from $0.0077 to $0.0048 a minute (C46).
  - AssemblyAI released its STT-3.7 models (C47).
  - OpenAI released realtime 2.x models (C49).
  - Gemini Live is now priced per minute (C50).
  - Twilio ConversationRelay costs $0.07 a minute (C45).
- **Vendors train their own models:** Intercom's Fin runs Apex 2.0 (C16), and Zomato's support runs on Nugget ("Nugget by Zomato"), which claims 80–85% automation (C10).
- **Industry consolidation:** DoorDash bought Deliveroo (closed 2 Oct 2025), and Uber made an offer for Delivery Hero (announced 16 Jul 2026, closing expected H2 2027) (C1, C52). Delivery Hero reached about 1B orders a quarter (C5).
- **Agents as clients:** DoorDash shipped consumer agents and an MCP server (C53).
- **Benchmarks:** τ³-bench (v1.0) added full-duplex voice evaluation and the banking_knowledge domain; τ-bench 2.0 (CHANGELOG 2.0.0, 19 Oct 2026) added τ-i18n in six languages and the intake domain (C24). Its dual-control telecom tasks show pass^1 falling sharply when the user also acts (C23).

*Verifier's note:* the Zomato bullet no longer says Zomato spun its support stack out; the benchmark bullet was corrected (the original credited voice and banking_knowledge to 2.0 and dated the change July 2026); OpenAI's Reserved Tier and the Haiku 4.5 comparison were added from pages read in verification.

## Open issues

- **Search budget.** The shared WebSearch budget for this workflow run was already used up when this task started. Every claim here comes from fetching URLs I already knew or found by following links, such as SEC EDGAR indexes, investor-relations pages and documentation. Some relevant sources may have been missed. A follow-up run with search could fill the gaps below. *Verifier:* the budget was also exhausted during verification (two attempted searches were refused), so verification also relied on known URLs.
- **Reader risk.** Several pages were read through an automated summarizer: OpenAI, Gemini, Twilio, Deepgram, AssemblyAI, ElevenLabs and Lambda. Their numbers (C33–C35, C44–C50) should be spot-checked on the live pages before printing. The Anthropic, Azure and Bedrock pages were read as raw text. *Verifier:* I re-read all of these pages, again through the summarizer, and every number matched the first reading; the OpenAI rate-limit and pricing pages were read twice with verbatim prompts. This lowers but does not remove the risk.
- **No primary contacts-per-order figure from any listed or major platform.** None was found for DoorDash, Uber Eats, Instacart, Swiggy, Delivery Hero or Meituan. The Zomato figure comes from the marketing of an affiliated vendor, with an undefined "ticket", an unknown mix of stakeholders and unclear years.
- **No primary contact-reason mix or refund share for food delivery.** That covers where-is-my-order, missing or wrong item, late or never delivered, cancellation, payment and account contacts. Zomato only names reason types, and ABCD and τ-bench are retail or airline ontologies. The refund share in the estimate is unsourced. *Verifier:* DoorDash's 10-K says credits and refunds fell as a share of Marketplace GOV in 2025 but gives no number (V5).
- **Missing order volumes.** Annual order counts for Meituan and Eternal were not obtained: Meituan's investor page returned 404, and Eternal reports GOV, so the Zomato order count came only through Nugget. The Swiggy shareholder letter exceeded the fetch size limit. Delivery Hero's order count is read from chart labels. *Verifier:* the Delivery Hero count is now backed by the company's own headline that Q3 orders hit one billion (C5).
- **No tokens-per-conversation figure for a production support agent.** Token use is derived from τ-bench and τ²-bench costs using historical list prices. *Verifier:* both prices are now checked: gpt-4.1 at $2/$8 on OpenAI's pricing page, and gpt-4o's launch price of $5/$15 from OpenAI's launch posts (C22–C23).
- **No vLLM or SGLang load benchmark for a ~30B model at about 6k input and 150 output tokens.** The self-hosting figures are derived from TensorRT-LLM's 8B and 70B rows, H100 peak specifications and assumed efficiency. The calls a second per GPU with prefix caching is a guess. *Verifier:* the without-caching GPU count was corrected to use the estimate's own average call size (worked estimate, step 19); TensorRT-LLM's tables are from v0.21 while the library is at 1.4 pre-releases.
- **No 2024–2026 human cost-per-contact benchmark was accessible.** Gartner returned 403, and ContactBabel and similar reports are gated. The onshore costs are derived from BLS wages with assumed loading, occupancy and concurrency. No offshore Philippines or BPO rate card was found.
- **No measured sizes for weather, outage or promotion spikes.** DoorDash's 10-K is qualitative, and the "5× e-commerce peak" in C51 is unsourced.
- **Thin provider details.** Gemini per-model RPM and TPM limits, Google Provisioned Throughput unit sizes and burndown, OpenAI Scale Tier and Reserved Tier terms and whether OpenAI's TPM counts cached tokens were not on the pages fetched.
- **Klarna since 2024.** Its 2025–2026 changes to the AI-assistant story, including reports of rehiring human agents, were not verified. The Q2 2026 release gives no AI metrics, and the 20-F exceeded the fetch size limit.
- **Peak data provenance (verifier).** The Grubhub instances are sampled, single-day, single-city data with perturbed locations and no stated data year (V7); treat their peak factors as an illustration.

## Verifier's additions

**V1.** Monthly spend caps bind before rate limits at this scale. Anthropic's Start, Build and Scale tiers cap monthly spend at $500, $1,000 and $200,000; OpenAI's Free, Build, Launch and Grow tiers allow $100, $500, $5,000 and $200,000 a month; Gemini's Tier 3 caps at $20,000 to $100,000+. A Sonnet 5.5-class bill of about $36k–$47k a day (worked estimate, step 13) would reach the $200,000 cap in about 4–6 days, while a Haiku 5.5-class bill of about $64k–$84k a month fits under it.
  - Details: On Anthropic, reaching the cap pauses API usage until 00:00 UTC on the first of the next month and returns a 429 with error_code enforced_spend_limit_reached and no retry-after header (C30); moving to a higher tier restores access. The days and monthly figures are my arithmetic: $200,000 ÷ $46.6k ≈ 4.3 days and ÷ $35.9k ≈ 5.6 days; $2.1k–$2.8k × 30 ≈ $64k–$84k.
  - Source: Rate limits, Anthropic, accessed 16 Nov 2026, https://platform.claude.com/docs/en/api/rate-limits; Rate limits, OpenAI, accessed 16 Nov 2026, https://developers.openai.com/api/docs/guides/rate-limits; Rate limits, Google AI Studio, accessed 16 Nov 2026, https://aistudio.google.com/docs/rate-limits [type: docs]
  - Confidence: high for the caps; medium for the derived days. Volatile: yes. Relevance: core. Verification: caps read on all three pages.
  - Verified: confirmed (Anthropic page read as raw text; OpenAI and Google through WebFetch extracts).

**V2.** Claude Haiku 5.5 is priced by prompt length. Any request whose prompt exceeds 100,000 tokens, counting cache reads and cache writes, pays $0.50 input, $2.50 output and $0.05 cache read per million tokens, five times the short-prompt rates, and each request is priced on its own. Other Claude 4.6+ models bill their full 1M-token context at standard rates.
  - Details: For an agent whose context keeps growing, calls past 100,000 tokens cost 5× more on Haiku 5.5 even when most of the prompt is a cache hit, so summarizing or trimming history to stay under the threshold matters. Batch prices above the threshold are $0.25/$1.25, and the 1.1× US-only multiplier applies to the higher prices too.
  - Source: Pricing (Long context pricing and model pricing table), Anthropic, accessed 16 Nov 2026, https://platform.claude.com/docs/en/about-claude/pricing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: raw page text read.
  - Verified: confirmed.

**V3.** Anthropic's fast mode runs the same model with up to 2.5× more output tokens per second at premium prices: Opus 5.5 at $8/$40 per million tokens (2× standard), Fable 5.2 at $16/$80, and Opus 5 and 4.8 at $10/$50. It has its own rate limits and ramp limits, is not available with the Batch API, and caching and data-residency multipliers apply on top.
  - Details: Fable 5.2, Mythos 5.2 and Opus 5.5 get a default fast-mode rate limit on the Start, Build and Scale tiers without an access request; fast mode is a research preview on Opus 5 and deprecated on Opus 4.8. For a latency-bound voice flow this is a lever that doubles the per-token price.
  - Source: Pricing (Fast mode pricing) and Rate limits (Fast mode rate limits; Ramp limits), Anthropic, accessed 16 Nov 2026, https://platform.claude.com/docs/en/about-claude/pricing and https://platform.claude.com/docs/en/api/rate-limits [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: raw page text read.
  - Verified: confirmed.

**V4.** OpenAI can return a `slow_down` error when a request rate rises too quickly, even while traffic is within its RPM and TPM limits. It advises reducing traffic and ramping gradually, by no more than 50% every 15 minutes once input passes 1M TPM. For predictable capacity it points eligible models to Scale Tier and GPT-5.6 and later models to a Reserved Tier.
  - Details: The point at which the ramp-rate limit applies varies by model and traffic conditions. A model's presence in the tier tables does not confirm that an organization has access to it.
  - Source: Rate limits, OpenAI, accessed 16 Nov 2026, https://developers.openai.com/api/docs/guides/rate-limits [type: docs]
  - Confidence: medium (read through a WebFetch extract, with quotes requested verbatim). Volatile: yes. Relevance: core. Verification: two separate reads agreed.
  - Verified: confirmed.

**V5.** DoorDash's fiscal 2025 10-K ties refunds to operations. It says revenue grew faster than Marketplace GOV partly because credits and refunds fell as a percentage of GOV, that its platform's cost-effectiveness depends on reducing defective orders and with them cost of revenue and refunds and credits, and that it has voluntarily credited consumers for late or cancelled orders.
  - Details: For a support agent, credits and refunds as a share of GOV is a business metric the agent moves directly; DoorDash publishes no value for it. This backs the estimate's point that refund accuracy can matter as much as the token bill.
  - Source: as C1 (MD&A and risk factors) [type: other]
  - Confidence: high. Volatile: no. Relevance: core. Verification: read in the 10-K text through WebFetch.
  - Verified: confirmed.

**V6.** Clock-hour bins understate the Grubhub peaks. On a rolling window, the busiest 60 minutes carried 114 orders on instance 0 and 127 on instance 1: 5.4× and 5.7× the 24-hour average, against 5.2× and 4.9× for the busiest clock hour. The busiest rolling 15 minutes carried 41 and 44 orders: 7.8× and 7.9× the 24-hour average.
  - Details: My computation from placement times transcribed through WebFetch (505 and 538 rows; the instance 1 histogram reproduced the original exactly). Rolling peaks are 4–17% above the clock-hour peaks for 60 minutes and 5–19% above the fixed 15-minute bins. Capacity planning should use a rolling window.
  - Source: mdrplib instances 0o100t100s1p100 and 1o100t100s1p100, Grubhub, data URLs as C17–C18 [type: repo]
  - Confidence: medium (transcription through an AI reader; one-order differences are possible). Volatile: no. Relevance: core. Verification: computed locally.
  - Verified: confirmed (computed).

**V7.** The Grubhub instances are crafted from historical data rather than raw logs. Each base instance comes from a single historical day; ten base instances come from different days and cities; each spawns 24 variants (240 in all) with 200 to 3,000 orders; half the variants sample orders and half sample restaurants; all locations are perturbed for anonymity; and times are integers with zero as the start of the day.
  - Details: The documentation is dated 25 Feb 2018 and gives no data year. The peak factors in C17–C18 and V6 therefore come from sampled single-day, single-city data and are an illustration, not a benchmark.
  - Source: Meal Delivery Routing: The Grubhub Instances, Georgia Tech and Grubhub, 25 Feb 2018, https://raw.githubusercontent.com/grubhub/mdrplib/master/MDRPInstances.pdf [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: PDF text extracted locally.
  - Verified: confirmed.

**V8.** Azure spillover works only for Azure OpenAI models that support provisioned throughput; Foundry models from other providers (Azure DeepSeek, Meta Llama) do not support it. Scaling a provisioned deployment down returns its capacity to the regional pool with no guarantee it can be taken back, so Microsoft advises against scaling PTUs up and down with traffic.
  - Details: Spillover sends requests to a standard deployment in the same resource when the provisioned deployment returns non-200 responses such as 429. Continuous hourly billing at high utilization typically costs more than a reservation.
  - Source: as C36 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: raw page text read.
  - Verified: confirmed.

**V9.** Anthropic's support-agent guide names two levers that fit the sizing chain: a separate intent classifier to route varied queries to specialized flows, and retrieval (RAG) instead of long contexts, which it says improves accuracy and reduces response time and API cost when context is large.
  - Details: The routing step lets an interview answer send intent classification to a cheaper model (Interview question 3).
  - Source: as C28 [type: docs]
  - Confidence: high (guidance, not measured results). Volatile: yes. Relevance: useful. Verification: raw page text read.
  - Verified: confirmed.

**V10.** OpenAI's Realtime guide says the whole conversation is sent for each response, so later turns cost more, and that prompt caching of earlier input is best-effort and not guaranteed. When a conversation exceeds the input limit, the oldest messages are dropped, governed by session.truncation.retention_ratio (default 1.0) and token_limits.post_instructions; setting truncation to disabled makes an over-long conversation return an error instead.
  - Details: A voice cost model should budget for some uncached re-billing instead of assuming full cache hits. A lower retention ratio cuts cost but also what the model remembers.
  - Source: Realtime API costs guide, OpenAI, accessed 16 Nov 2026, https://developers.openai.com/api/docs/guides/realtime-costs [type: docs]
  - Confidence: medium (read through a WebFetch extract). Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: confirmed.

## Dropped or unverified claims

No claim was dropped whole. The statements below were removed from kept claims or sections because they were wrong or could not be verified from a primary source; each kept claim's Verified line gives the replacement.

- **From C8 and "What changed recently": "Nugget, the support-platform business that Zomato spun out."** Unverified. Neither the Zomato case study nor Nugget's home page describes a spin-out; they show a partnership and "Nugget by Zomato" branding.
- **From C9 and "What a candidate must know": "That count includes restaurants, riders and bot-only sessions."** Unverified. The case study gives the 11M monthly ticket count with no definition or breakdown.
- **From C10, worked estimate steps 15–17 and "What the estimate shows": "India in-house" agent costs.** Wrong. The case study says the 4,000+ agents were outsourced and gives no location; the $20M baseline is a scaled estimate.
- **From C17: "2018 data" and "the dataset does not say what clock time minute 0 is."** Wrong or incomplete. The documentation is dated February 2018 but gives no data year, and it says time zero is the start of the day.
- **From C24 and "What changed recently": "The CHANGELOG's newest entry, 1.0.1, is dated 15 Jul 2026" and "τ-bench 2.0 added voice mode and banking_knowledge."** Wrong. The CHANGELOG's newest release is 2.0.0 (19 Oct 2026); voice and banking_knowledge came with τ³-bench (v1.0), and 2.0 added τ-i18n and the intake domain.
- **From C28: "The guide suggests Opus 5.5 for complex reasoning."** Mischaracterized. The guide presents Opus 5.5 as the general choice for support chat.
- **From C33: "Enterprise customers can buy a Scale Tier" (as the path for GPT-6).** Outdated. The page points GPT-5.6 and later models to a Reserved Tier.
- **From worked estimate step 19 and Interview question 7: "≈126 GPUs / ≈$13.9k a day without prefix caching" and "30–130 GPUs, $3k–$14k a day".** Internal arithmetic error. It used a 6,150-token call instead of the estimate's own ≈9,125-token average call; corrected to ≈188 GPUs, ≈$20.7k a day, and 30–190 GPUs, $3k–$21k a day.
