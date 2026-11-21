# Food-delivery support contacts: how often, why, and what an order-lookup tool can return
Researched 16 November 2026. Verified 16 November 2026.

Note on method: the shared web-search budget for this run was already used up when this task started, so no web searches were run. Every source below was reached by direct page reads (SEC EDGAR filing indexes, company investor-relations pages, developer docs, engineering blogs). Large PDFs saved by WebFetch were text-extracted locally with macOS PDFKit. Numbers marked "derived" are my own arithmetic.

Verifier's note: every cited URL was reopened by a direct page read on 16 November 2026. The web-search budget was also exhausted for the verifier (the one search tried was refused), so currency checks relied on direct reads of known pages. The talabat deck and offering memorandum, the Instacart release, the Delivery Hero deck and the Whitt and Koole PDFs were text-extracted locally with PDFKit; talabat slides 42 and 53, Delivery Hero slides 16 and 26 and Whitt pages 2, 7 and 8 were rendered and read as images. All queueing numbers (C36, C39 to C42) were recomputed with the verifier's own Erlang C and Erlang A code and match. Summary changes: DoorDash webhooks are not HMAC-signed (they use a registered Authorization header or OAuth); Nugget does not say its $20M and $9M costs are annual; talabat does not say its delay compensation is automatic; the Deliveroo contact rate is unverified.

## What a candidate must know

**Contact rate sizes everything else, and its definition matters as much as its value.** State it as contacts per 100 orders and say what is counted. Talabat counts customer-initiated contacts over paid, non-abandoned orders and drops contacts unrelated to an order. Nugget's Zomato figure counts undefined "tickets" that likely include restaurant and courier issues (Nugget says its workflows cover customer, delivery-partner and restaurant support). Public anchors are few. Zomato: about 11 million tickets a month on about 750 million orders a year, about 17.6 per 100 orders (derived; an upper bound). Deliveroo: 28 million calls and chats over an unstated period. Talabat: its indexed contact rate fell 43% from 2020 to H1 2024 while on-time delivery rose from about 67% to 78%. A defensible design states a range, such as 5 to 18 per 100 orders, with its definition.

**Reason mix.** No food-delivery company I could read publishes contact shares by reason (where-is-my-order, "WISMO"; missing or wrong items; late or never delivered; cancellations; payment; account). What is public is the taxonomy built into delivery APIs. Uber Direct's refund reasons are never received, entire order wrong, missing items, damaged, delivered late, had to prepare again, return-trip issue, never picked up and safety, each tagged with the party at fault. DoorDash Drive has 23 cancellation reasons and refund reasons such as delivered_late and missing_incorrect_item. Sort intents into three buckets: status and ETA questions a deterministic lookup answers; policy-bounded remedies (missing item, late order) where the model gathers facts and a deterministic calculator decides; and sensitive cases (safety, fraud, repeat refunders, legal threats) that go to people. Zomato's vendor reports about 60% automation with pre-LLM bots and 80–85% after, so fixed flows absorb most traffic and the agent loop adds the next 20–25 points.

**Prevention beats deflection.** Accurate ETAs, live tracking, proof of delivery (DoorDash says contactless drop-off cuts never-delivered cases) and compensation for long delays (talabat offers it; whether it is automatic, and its triggers, are not disclosed) reduce contacts. Uber's field experiment found a coupon beats an apology alone, and repeated apologies can backfire.

**Order-lookup tool.** Turn the delivery event stream into a small, stable record: status timeline with estimated and actual pickup and drop-off times; courier state and last location; proof of delivery (photo URL, signature, PIN entered, ID or minimum-age check, completion location); cancellation reason and initiator; items with prices; refunds already issued (reason, party at fault, amount in minor units); support reference. Know the API behaviour: webhooks are retried (DoorDash sends each up to three times; Uber retries HTTP 500, 502, 503 and 504, timeouts and network errors with backoff); Uber signs its webhooks with HMAC-SHA256, while DoorDash authenticates with an Authorization header or OAuth token that the integrator registers; empty fields are omitted; statuses can repeat; proof-of-delivery media expire (Uber: 30 days via API); and DoorDash allows API cancellation only before a courier is assigned.

**Human queue.** Size it with Erlang C (Whitt's formula) against Koole's "industry standard" of 80% answered within 20 seconds. Erlang C ignores abandonment and assumes Poisson arrivals and one conversation per agent, so use Erlang A or X, or simulation, when customers give up or agents run concurrent chats. Convert to headcount with shrinkage (Koole: 40% is not exceptional). Keep handle time apart from resolution time (Klarna's 11 minutes is resolution time). Large queues run at higher occupancy than small ones, and incidents can multiply traffic tenfold (Deliveroo).

**Tokens.** OpenRouter's late-2025 average prompt exceeded 6,000 tokens (programming 20,000+), so about 9,000 input tokens per agent call is plausible. A full delivery payload is roughly 700–900 tokens; a projected view about 150 (derived).

## Claims

C1. Nugget, a support-automation vendor built by Zomato, says Zomato handles about 11 million support tickets a month through its platform, against about 750 million food-delivery orders in 2024, and it does not define a ticket.
  - Details: Derived ratio 11M × 12 / 750M ≈ 17.6 tickets per 100 orders. The page lists delayed orders, damaged packages, refund requests, restaurant queries and delivery-partner concerns among handled issues, and a Zomato executive quoted on the page says the custom workflows cover customer, delivery-partner and restaurant support, so the ratio probably includes non-customer tickets (my inference) and is an upper bound for customer contacts. The page gives orders as "three quarters of a billion" in 2024. Other scale figures: 18.5M monthly transacting users, 240,000+ restaurants, 400,000+ delivery partners. Vendor-reported. Nugget's About page says the product began inside Zomato and later spread to Hyperpure and Blinkit; the case study itself frames it as a Nugget and Zomato partnership, and the logo file is named "NuggetByZomato".
  - Source: How Nugget Reduced Zomato's Support Costs by $10M+ (homepage card: "Zomato cut support cost by over $10M"), Nugget, last updated 27 Jul 2026, https://www.nugget.com/resources/zomato-case-study/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: confirmed; the Zomato origin was checked at https://www.nugget.com/about, and the page's own title differs slightly from the one first recorded.

C2. The same case study reports that Zomato's automation rose from about 60% with pre-generative-AI bots to 80%+ in its impact table (85% in the headline), human agents (the 4,000+ are described as outsourced) fell to about 1,000, handle time fell from 13 to 9 minutes (the table labels this "agent efficiency"; the headline claims a 30% cut in AHT), support cost fell from about $20M to about $9M (period not stated), and CSAT rose 25%.
  - Details: A footnote says the $20M baseline is scaled to current order volume at historical cost per resolution; the page does not give the baseline year or call either figure annual. Bot CSAT lagged human agents before generative AI. Image analysis is said to automate up to 70% of refunds; 100% of AI chats are audited. Channels: chat, voice, social, in-app and internal in one workspace. Architecture: text, vision and speech models, with several LLMs run in parallel for accuracy at low cost per ticket, real-time intent detection, plus a co-pilot for human agents (profile, diagnosis, recommended resolution, summary); escalation, cancellation and refund are available actions. Vendor-reported, not independently audited.
  - Source: How Nugget Reduced Zomato's Support Costs by $10M+, Nugget, last updated 27 Jul 2026, https://www.nugget.com/resources/zomato-case-study/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: corrected: the page does not say the $20M and $9M are annual (the original said "annual support cost"); it describes the 4,000+ agents as outsourced; and the 13-to-9-minute row is labelled "agent efficiency", with a separate headline claim of 30% lower AHT.

C3. Nugget's Zomato figures only reconcile if human agents work several chats at once or automation is near the 85% headline (derived).
  - Details: At 80% automation, humans handle 11M × 0.20 = 2.2M tickets a month; at 9 minutes each that is 19.8M minutes, or 330,000 handle-hours, about 330 hours per agent for about 1,000 agents (about 248 hours at 85% automation). A full-time agent on a 48-hour week (an assumption) is paid for about 208 hours a month, or about 125–146 productive hours after 30–40% shrinkage. The gap implies chat concurrency of about 1.7–2.6 (1.7–2.0 at 85% automation, 2.3–2.6 at 80%), or handle time measured per chat while chats overlap (my inference).
  - Source: Own calculation from C2 inputs and Koole's shrinkage range (C38) [type: other] (derived)
  - Confidence: low. Volatile: yes. Relevance: useful.
  - Verified: corrected: the arithmetic checks, but the implied concurrency is about 1.7–2.6, not "about 2–3" (330 or 248 hours divided by 125–146 hours).

C4. Talabat defines customer contact rate as contacts initiated by customers divided by gross orders, where gross orders exclude incomplete and abandoned orders (payment succeeded), and it excludes contacts not related to an order.
  - Details: The definition is a footnote on slides 42 and 53. On slide 53 (the partner slide) a decreasing customer contact rate is listed as a customer-experience benefit for restaurants; the analytics metrics named on that slide are sales performance, order rejections, customer conversion, ROAS, order delay, preparation time, customer complaints and menu strength, and a "Customer Contacts" tile appears in the tStar partner-programme screenshot (V4).
  - Source: talabat Capital Markets Event, talabat (Delivery Hero group), October 2024 (updated 7 Nov 2024), https://ir.talabat.com/wp-content/uploads/2024/12/October-2024_Capital-Markets-Day_talabat.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the definition is confirmed on both slides; the slide-53 detail was imprecise, since contact rate is not one of the eight labelled analytics metrics but a listed benefit plus a tile in a dashboard screenshot.

C5. Talabat's customer contact rate, indexed to 100 in 2020, fell to 88 (2021), 81 (2022), 64 (2023) and 57 (H1 2024), a 43% drop, while average delivery time fell from about 37 to about 31 minutes and orders delivered within ±10 minutes of the promised time rose from about 67% to about 78%.
  - Details: The absolute contact rate is not disclosed. The company frames the decline as the result of better customer experience; the causal link is its claim. Delivery metrics cover only orders delivered by talabat riders ("TGO"). The coverage-area index went 100, 100, 103, 110, 115 over the same years. The slide labels the delivery-time and on-time changes as about 17% and 16% improvements. Values read from the rendered slide 42.
  - Source: talabat Capital Markets Event, talabat, October 2024 (updated 7 Nov 2024), https://ir.talabat.com/wp-content/uploads/2024/12/October-2024_Capital-Markets-Day_talabat.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (slide 42 rendered and read).

C6. Talabat employed 517 people in its in-house contact centre out of 6,642 employees as of 29 September 2024.
  - Details: Other headcounts: fleet management 894, sales 1,232, product and tech 481, support functions 1,522, tMart and kitchens 1,369, tPatrollers and riders 627 (the 627 are in Qatar, Bahrain and Kuwait); the rows sum to 6,642. The contact centre is about 7.8% of staff (derived). The memorandum does not say how much care work is outsourced; Delivery Hero refers to BPO agents (C15), so in-house headcount is probably not the whole care workforce (my inference). The table is in the Employees section, document p. 117.
  - Source: talabat Holding plc International Offering Memorandum, talabat Holding plc, 19 Nov 2024, https://ir.talabat.com/wp-content/uploads/2024/11/Talabat-Holding-plc_International-Offering-Memorandum.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C7. For orders it delivers itself, talabat says it provides its own tracking, rider and customer support, and compensation for experience disruptions such as long delays, through the app and online.
  - Details: talabat says it delivers the vast majority of its orders with its own delivery service, mainly using riders supplied by third-party logistics providers. No compensation amounts, triggers or effect on contact volume are disclosed, nor whether compensation is automatic. The memorandum also says customer service follows standard operating procedures for post-delivery concerns in groceries (document p. 121).
  - Source: talabat Holding plc International Offering Memorandum (Business section, document p. 104), talabat Holding plc, 19 Nov 2024, https://ir.talabat.com/wp-content/uploads/2024/11/Talabat-Holding-plc_International-Offering-Memorandum.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the passage is on document p. 104 (PDF p. 127), not p. 103; added that riders are mainly supplied by third-party logistics firms and that compensation is offered through the app and online.

C8. Deliveroo's care engineering team described systems that handled 28 million calls and chats, supporting about 2,500 staff across 12 markets in 7 languages, and said care traffic must absorb a tenfold jump during incidents.
  - Details: The talk was titled "Building Care systems for 28 million contacts is as hard as you think". The period for the 28M is not stated (talk August 2022, post 24 Jan 2023), so no contact rate can be derived from it without an order count for the same period. Care also builds live chat and call tools between riders and customers.
  - Source: Care takeover at the Roo Talks, Deliveroo Engineering, 24 Jan 2023, https://deliveroo.engineering/2023/01/24/roo-talks-care-august.html [type: company-blog]
  - Confidence: high (figures as reported; period unstated). Volatile: no. Relevance: core.
  - Verified: corrected: the reported figures are confirmed; the derived rate of about 9–10 contacts per 100 orders was removed and moved to the dropped section because its order count is unverified.

C9. In 2018 Uber reported hundreds of thousands of support tickets a day across 400+ cities, five contact channels, thousands of possible issue types and over 1,000 possible solutions, and a machine-learning ticket assistant (COTA) covering more than 90% of inbound tickets.
  - Details: COTA suggests the three most likely issue types and solutions. It began as random-forest ranking on TF-IDF and LSA similarity features, then a CNN about 10% more accurate (a more accurate but slower CNN plus RNN design was not chosen); ranking was 25% more accurate than multi-class classification and cut training time 70%. Reported impact: resolution time down more than 10%, handle time about 10% lower in A/B tests, CSAT up a few points, savings of tens of millions of dollars a year. The data are from a ride-hailing-heavy period.
  - Source: COTA: Improving Uber Customer Care with NLP & Machine Learning, Uber Engineering, 3 Jan 2018, https://www.uber.com/blog/cota/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C10. Klarna reported that in its first month its AI assistant held 2.3 million conversations (about two-thirds of its customer-service chats), did work equivalent to 700 full-time agents, cut resolution time from 11 minutes to under 2 minutes, and reduced repeat inquiries by 25%.
  - Details: 23 markets, more than 35 languages; CSAT said to be on par with humans (no number); estimated $40M profit improvement in 2024. The 11 minutes is resolution (elapsed) time, not agent handle time. Derived: total chats that month ≈ 2.3M / (2/3) ≈ 3.45M.
  - Source: Klarna AI assistant handles two-thirds of customer service chats in its first month, Klarna, 27 Feb 2024, https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. Later Klarna statements about the assistant could not be checked (no search; Klarna's press listing shows no newer customer-service release in the part that loaded), so present these as February 2024 launch figures.

C11. Instacart reported operations and support expense of $70M on 91.4M orders in Q3 2026 (0.7% of GTV), about $0.77 per order (derived), versus $62M on 83.4M orders in Q3 2025 (about $0.74).
  - Details: Quarterly series Q3 2025 to Q3 2026: $62M, $71M, $74M, $74M, $70M, each 0.7% of GTV (adjusted series $58M, $67M, $70M, $68M, $65M). The line covers more than customer care, so $0.77 is an upper bound on care cost per order (my reading; the line's definition was not re-read). Q3 2026 GTV was $10,528M.
  - Source: Instacart Announces Third Quarter 2026 Financial Results, Instacart (Maplebear Inc.), 29 Oct 2026, https://s25.q4cdn.com/251036341/files/doc_financials/2026/q3/CART-Q3-26-Earnings-Results-and-DoorDash-Acquisition-Press-Release.pdf [type: other]
  - Confidence: high for reported values; medium for the per-order reading. Volatile: yes. Relevance: useful.
  - Verified: confirmed (income statement and GAAP to non-GAAP reconciliation read).

C12. Instacart's 2023 IPO prospectus reported operations and support expense of $324M (2020), $262M (2021) and $252M (2022), and said it regularly gives dissatisfied customers appeasement credits and refunds that are booked as reductions of transaction revenue.
  - Details: $130M in 1H 2022 and $128M in 1H 2023. Named causes of dissatisfaction: shoppers picking the wrong item or a poor replacement, out-of-stock items and shopper delays, which lead to cancellations and redeliveries. Dissatisfaction with customer support is listed as a risk. No contact rates in the portions read; the tool's text conversion stopped at the start of MD&A.
  - Source: Maplebear Inc. Form S-1, Maplebear Inc., 25 Aug 2023, https://www.sec.gov/Archives/edgar/data/1579091/000119312523221345/d55348ds1.htm [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (summary financial data and risk factors).

C13. DoorDash's IPO prospectus disclosed voluntary credits to consumers of under $1 million in 2018 and $12 million in 2019 to compensate for systems failures and similar events, including late or cancelled orders.
  - Details: Disclosed in the risk factor on system failures; the company said it may provide similar credits in the future.
  - Source: DoorDash, Inc. Form S-1, DoorDash, Inc., 13 Nov 2020, https://www.sec.gov/Archives/edgar/data/1792789/000119312520292381/d752207ds1.htm [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C14. The same prospectus says DoorDash issues refunds and credits for problems such as late deliveries or missing items, counts support for consumers, merchants and Dashers within platform costs in cost of revenue, relies partly on third-party support providers, and aims to reduce defective orders and improve item accuracy.
  - Details: Missing or incorrect items, inaccurate orders and cancelled orders are listed as reputational risks; support in languages other than English is named as an international challenge. No contact volumes or reason shares appear in the text read, which stopped at MD&A p. 121 because of the tool's text cap; the Business section was not read.
  - Source: DoorDash, Inc. Form S-1, DoorDash, Inc., 13 Nov 2020, https://www.sec.gov/Archives/edgar/data/1792789/000119312520292381/d752207ds1.htm [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C15. Delivery Hero's November 2026 company presentation lists reduced reliance on outsourced (BPO) agents in customer service, rider support and vendor service as an operational saving from AI, and presents deep integration with tracking and refunds as a defence against third-party agentic interfaces.
  - Details: Slide 26 ("Delivery Hero's AI Play") lists transaction-layer integration (tracking, refunds) under AI defensibility and says agentic interfaces lag the experience of its own apps and that high-frequency purchases reduce agentic-search risk. No numbers are given. The cover says November 2026; the file is named 26-11-09, so the date of 9 Nov 2026 is inferred from the name.
  - Source: Company Presentation, Delivery Hero SE, Nov 2026, https://ir.deliveryhero.com/media/document/c3b3cce7-9a8c-467b-8e57-1f4c35108e92/assets/26-11-09_Company_Presentation.pdf [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (slide 26 text extracted and rendered).

C16. None of the primary documents read for this note disclose food-delivery contact shares by reason (order status or WISMO, missing or wrong items, late or never delivered, cancellations, payment, account).
  - Details: Checked: DoorDash S-1 (to p. 121) and Q4 2023 shareholder letter; Maplebear S-1 (to the start of MD&A); talabat capital-markets slides and offering memorandum; Delivery Hero Nov 2026 presentation; Swiggy Q4 FY26 and Q2 FY27 earnings-call transcripts and Nov 2025 corporate deck; Nugget's Zomato case study; Deliveroo and Grab engineering posts. Nugget and talabat name issue types without shares.
  - Source: Documents cited in C1–C15 and C43–C44 [type: other]
  - Confidence: medium (parts of the two S-1s could not be read). Volatile: no. Relevance: core.
  - Verified: confirmed for the documents re-read (Nugget case study; talabat deck and memorandum by full-text search; Delivery Hero deck by full-text search; DoorDash and Maplebear S-1 sections; Deliveroo and the three Grab posts); the Swiggy documents and the DoorDash Q4 2023 letter were not re-read. This is an absence claim about what was read, not proof that no source exists.

C17. Uber Direct's refund webhook classifies each refunded line by reason and by party at fault (UBER or PARTNER), using nine issue reasons (never received order, entire order wrong, missing items, damaged item, delivered late, had to prepare order again, return-trip issue, never picked up, safety issue) plus REFUND_REJECTED.
  - Details: Reason values carry the party as a prefix, for example UBER_MISSING_ITEMS or PARTNER_ORDER_DELIVERED_LATE (19 enum values in all). The event type is event.refund_request. The data object holds total_partner_refund and total_uber_refund (cents); refund_fees[] with fee_code UBER_DELIVERY_FEE, PARTNER_FEE or PARTNER_TAX and category DELIVERY or TAX; and refund_order_items[] with reason, party_at_fault, partner_refund_amount, uber_refund_amount and refund_items[] (name, quantity). This webhook must be verified with the x-uber-signature header.
  - Source: Refund Webhook reference, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/daas/references/api/webhooks/refund-webhook [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed; the x-uber-signature requirement is stated in the webhooks guide, https://developer.uber.com/docs/deliveries/guides/webhooks, not on the refund reference page.

C18. DoorDash Drive's refund webhooks report refunds initiated by DoorDash, the merchant or developer, the customer, or the Dasher, as either an amount or a percentage at order or item level, with reasons such as delivered_late and missing_incorrect_item.
  - Details: event_data fields: reason (samples include item_level_refund and delivered_late); reason_comments (sample order_ready_dasher_late_time_period_1); amount; currency_code; amount_details with order_value, tip, delivery_charge, additional_amount and items[] (name, barcode, quantity, external_id, amount, reason, reason_comment); customer_refund_details for support-as-a-service merchants only. Percentage samples use order_value_percent 15 (also tip_percent and delivery_charge_percent). Item-level refunds need an items list on the delivery. Access needs approval by DoorDash's integrations team. Amount units are not stated (samples are integers).
  - Source: Webhooks for refunds, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/reference/webhooks-refunds [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C19. DoorDash Drive reports 23 cancellation_reason values that attribute a cancellation to DoorDash support, the merchant, the order placer, the customer, the Dasher, stock, address, fraud or logistics.
  - Details: Values: cancel_by_dispatch, cancel_by_merchant, cancel_by_order_placer, customer_requested_other, dasher_cannot_fulfill_other, dasher_not_responding, drive_order_picked_up_by_customer, duplicate_order, fraudulent_order, items_temp_unavailable, no_available_dashers, nontablet_protocol_issue, other, picked_up_by_other_dasher, store_cannot_fulfill_other, store_closed, test_order, too_busy, too_late, wrong_delivery_address, package_needs_redelivery, package_never_received, package_lost_at_facility. cancel_by_dispatch means cancelled by DoorDash support; the three package_ values concern DashMart handling and redelivery. A failed return-to-pickup also produces DELIVERY_CANCELLED with reason failed_to_return, which is the only case that carries cancellation_reason_message.
  - Source: Webhooks reference, Cancellation reasons, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/reference/webhooks#cancellation-reasons [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (23 values counted).

C20. Uber's Quality Guarantee for delivery orders showing its badge covers only item issues (missing or incorrect items, expired items, incorrect replacements), pays a refund or credit capped at what the user paid for the affected items, and requires the user to report in the app with evidence such as photos.
  - Details: Uber alone decides eligibility and whether evidence suffices; claims can be denied for fraud or abuse; credits can only be used on a future order and follow Uber's credit terms. There is no on-time component and no reporting deadline is stated. Page last modified 3 Nov 2022.
  - Source: Quality Guarantee Terms and Conditions, Uber, last modified 3 Nov 2022, https://www.uber.com/us/en/legal/quality-guarantee-terms-and-conditions/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C21. Uber's US Uber One page, as seen on 16 Nov 2026, lists fee, discount and credit benefits for delivery but no late-arrival credit or on-time guarantee for Uber Eats.
  - Details: $9.99 a month; $0 delivery fee on eligible orders above a minimum; up to 10% off; credits expire after 60 days. Absence from this page does not prove the app has no such programme.
  - Source: Uber One, Uber, undated (© 2026), https://www.uber.com/us/en/u/uber-one/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

C22. The DoorDash Drive API (v2) exposes nine delivery_status values (created, confirmed, enroute_to_pickup, arrived_at_pickup, picked_up, enroute_to_dropoff, arrived_at_dropoff, delivered, cancelled), and a delivery can return to created more than once if a Dasher unassigns before pickup.
  - Details: The status reflects the latest state reached, and integrators must pass it to customer and store. The page does not mark terminal states; delivered and cancelled appear terminal (my reading).
  - Source: Delivery statuses, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/reference/delivery_statuses [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C23. DoorDash Drive sends six webhook events for every delivery (DASHER_CONFIRMED, DASHER_CONFIRMED_PICKUP_ARRIVAL, DASHER_PICKED_UP, DASHER_CONFIRMED_DROPOFF_ARRIVAL, DASHER_DROPPED_OFF, DELIVERY_CANCELLED), with further events for returns, batching and opt-in courier tracking.
  - Details: Return events: DELIVERY_RETURN_INITIALIZED, DASHER_CONFIRMED_RETURN_ARRIVAL, DELIVERY_RETURNED. Batching: DELIVERY_BATCHED with force_batch_id, sent before a Dasher is assigned for stores that pre-stage batches. Opt-in tracking events (dasher_enroute_to_pickup, dasher_enroute_to_dropoff, dasher_enroute_to_return) need a support request to enable and send location every 30 seconds, starting 15 minutes before pickup or drop-off.
  - Source: Webhooks reference, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/reference/webhooks [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C24. DoorDash Drive webhook payloads carry the identifiers, Dasher details, estimated and actual times, verification and signature images, cancellation reason and tracking URL that a support lookup needs, and fields that are empty are omitted from the body.
  - Details: Identifiers: event_name, external_delivery_id, support_reference, created_at, updated_at. Dasher: dasher_id, dasher_name, dasher_location (lat/lng), dasher_dropoff_phone_number, vehicle make/model/year. Times: pickup_time_estimated/actual, dropoff_time_estimated/actual and return times, all ISO-8601 UTC; estimates (and dasher_location) are listed for every event, actuals only from the matching event onward. Evidence: dropoff_verification_image_url (from DASHER_DROPPED_OFF), pickup_verification_image_url (from DASHER_PICKED_UP, peer-to-peer orders only), dropoff_signature_image_url (if applicable). Money: order_value, fee, tip in cents, with currency. Other: contactless, cancellation_reason, cancellation_reason_message, tracking_url (a Merchant Portal link).
  - Source: Webhooks reference, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/reference/webhooks [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C25. DoorDash attempts each Drive webhook up to three times, retrying on any response other than 200 OK or on no response; the sender is authenticated not by a body signature but by credentials the integrator registers with the endpoint, either a fixed Authorization header value (Basic Auth) or OAuth.
  - Details: The webhooks reference page says nothing about authentication; the setup guide covers it (V1), and allows one webhook endpoint per environment. Neither page states a response timeout or says events can arrive out of order. A consumer should be idempotent (key on delivery ID plus event name) and tolerate missing fields (my design inference). JWTs are documented separately for API calls.
  - Source: Webhooks reference, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/reference/webhooks ; Set up webhooks, https://developer.doordash.com/en-US/docs/drive/how_to/webhooks [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the original said only that the reference page does not describe sender authentication; DoorDash's webhook setup guide (https://developer.doordash.com/en-US/docs/drive/how_to/webhooks) documents Basic Auth or OAuth, so DoorDash webhooks are authenticated but not HMAC-signed.

C26. DoorDash Drive's Create Delivery request sets proof of delivery and restricted-item handling: contactless_dropoff prompts a drop-off photo, dropoff_requires_signature asks for a signature, dropoff_options accepts signature: required, id_verification: required and proof_of_delivery: photo_required or pin_code, and a PIN needs dropoff_pin_code_verification_metadata.
  - Details: PIN metadata fields are pin_code_type and pin_code_value (sample type customer_phone_number with value 1234; returns use return_pin_code_verification_metadata with type merchant_provided_number). PINs work only for deliveries that are neither contactless nor unattended, and DoorDash must enable them for the business. dropoff_options samples also show catering_setup: required. Restricted-item flags (order_contains): alcohol, pharmacy_items, age_restricted_pharmacy_items, tobacco, hemp, otc. action_if_undeliverable takes return_to_pickup or dispose. API reference version 2.1.59 when read (no date shown).
  - Source: Drive API reference, DoorDash Developer, undated (v2.1.59), https://developer.doordash.com/en-US/api/drive [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (version still 2.1.59 on 16 Nov 2026).

C27. DoorDash Drive's cancellation API works only until a Dasher is assigned, after which the integrator must contact DoorDash support, and cancelling a delivery that is not active returns HTTP 409.
  - Details: Restaurants must have a cancellation workflow: API before assignment, Merchant Portal before assignment, or DoorDash Support at any point. 409 is also the usual response to creating a delivery with a duplicate ID (V7). Rate limiting appears only as HTTP 429, with no published limits. Logical validation failures, such as an address outside coverage, return 422.
  - Source: Build for Restaurants guide, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/how_to/build_for_restaurants/ ; Error codes, https://developer.doordash.com/en-US/docs/drive/reference/errors [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C28. DoorDash requires Drive integrators to show customers the tracking URL, latest status, drop-off time, order ID and restaurant phone unless DoorDash's own SMS updates are on (the default), and says that item lists improve missing or incorrect item support and that contactless drop-off reduces never-delivered cases.
  - Details: Support routing: all delivery and Dasher issues go to DoorDash Merchant Support; live deliveries by phone; past deliveries (for example a refund for a late delivery) by email; technical issues through the Developer Portal. The support_reference integer, also called Delivery ID, is required for every contact. DoorDash recommends sending dropoff_contact_send_notifications as true when its SMS notifications are used. Item lists are required for restricted items.
  - Source: Build for Restaurants guide and Support page, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/how_to/build_for_restaurants/ ; https://developer.doordash.com/en-US/docs/drive/support [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C29. Uber Direct's delivery-status webhook fires when the status or the courier_imminent flag changes, with statuses pending, pickup, pickup_complete, dropoff, delivered, canceled, returned and shopping_completed (Pick & Pack only).
  - Details: courier_imminent turns true (set from GPS) when the courier is about 1 minute from pickup or drop-off. Statuses usually progress pending → pickup → pickup_complete → dropoff → delivered. The canceled and returned events are not guaranteed to be sent.
  - Source: Delivery Status Webhook reference, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/daas/references/api/webhooks/delivery-status-webhook [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C30. Uber Direct's delivery payload includes pickup and drop-off time windows, fees and tip in cents, tracking URL, undeliverable and cancellation reasons, an item manifest, courier details, and per-waypoint proof of delivery.
  - Details: Windows: pickup_eta, pickup_ready, pickup_deadline and the same three for dropoff. Failure fields: undeliverable_action, undeliverable_reason, cancelation_reason (primary_reason, secondary_reason; see V2 for values). Manifest: manifest.reference, total_value; manifest_items[] with name, quantity, size, price (cents), weight (grams), dimensions (cm). Courier: name, vehicle_type, phone_number, location, img_href, public_phone_info including a pin_code (see V3 for masking). Waypoint verification: signature (image_url, signer_name, signer_relationship), barcodes[] with scan_result, picture.image_url, pin_code.entered, identification.min_age_verified, completion_location. The delivered event omits courier location and vehicle details.
  - Source: Delivery Status Webhook reference, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/daas/references/api/webhooks/delivery-status-webhook [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C31. In Uber Direct a return is a new delivery: the original (ID prefix del_) shows canceled then returned, the return leg (prefix ret_) is linked through related_deliveries and runs pickup → pickup_complete → dropoff → delivered, and a courier cancelling on the way to pickup triggers reassignment with a new batch_id.
  - Details: An order-lookup tool therefore has to follow related deliveries and must not treat a changed batch or courier as a new order (my design inference).
  - Source: Delivery Status Webhook reference, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/daas/references/api/webhooks/delivery-status-webhook [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C32. Uber Direct sets proof-of-delivery requirements per stage using signature, barcodes, picture, identification (minimum age) and pincode, and keeps signature images for 30 days and pictures for 7 days in the Dashboard and 30 days via the API.
  - Details: Picture is switched on automatically for leave-at-door, and the merchant must show the photo to its customer. Identification: the courier photographs a government ID; required for alcohol, tobacco and prescriptions; drop-off only and not with leave-at-door or on return trips; flags the order as containing alcohol and turns on a sobriety check by default; a failed ID check starts a return trip. Barcodes can be edited until courier_imminent.
  - Source: Proof of Delivery guide, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/guides/proof-of-delivery [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C33. Uber Direct's pincode option makes the courier obtain a 4-digit PIN from the customer before completing drop-off; it is enabled with dropoff_verification.pincode.enabled = true, cannot be removed after creation, and is incompatible with leave-at-door.
  - Details: The PIN is returned as verification_requirements.pincode.value in create, get and update responses and in status webhooks, and is sent to the customer by SMS at several points (not in the delivery-completed SMS). If the courier cannot get it, the courier is sent to in-app help or support.
  - Source: Pincode guide, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/guides/pincode [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C34. Uber Direct webhooks (event.delivery_status, event.courier_update, event.refund_request, event.shopping_progress, direct.organization) are signed with an x-uber-signature header computed as HMAC-SHA256 with a per-webhook signing key, and are retried on HTTP 500, 502, 503 or 504, timeouts and network errors.
  - Details: First retry after 10 seconds, then backoff of 30, 60 and 120 seconds; sending stops after a response or after three sends with no response. For other status codes Uber suggests polling Get Delivery. Verify against the raw body: Uber warns that some JSON parsers turn Unicode escape sequences (for example the escape for an ampersand) into literal characters, which would break the signature check. x-postmates-signature is accepted only for status and courier webhooks; refund webhooks need x-uber-signature. No response timeout is stated.
  - Source: Webhooks guide, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/guides/webhooks [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the refund event type is event.refund_request (the guide's step list also calls it event.refund; the refund reference uses event.refund_request); added that the key is a per-webhook shared signing secret.

C35. The Erlang C probability that an arriving contact must wait in an M/M/s queue is C(s,a) = [a^s / (s!(1−ρ))] / [Σ_{k=0}^{s−1} a^k/k! + a^s / (s!(1−ρ))], with offered load a = λ/μ and traffic intensity ρ = a/s < 1, and the mean queue length is EQ = C·ρ/(1−ρ), so the mean wait is EW = EQ/λ by Little's law.
  - Details: These are Whitt's equations (2.2)–(2.5), with a and ρ defined in his (1.1)–(1.2); he also writes C in terms of Erlang B, in his (2.6), as C = [ρB(s−1,a)/(1−ρ)] / [1 + ρB(s−1,a)/(1−ρ)]. I used the standard M/M/s service level P(W ≤ t) = 1 − C(s,a)·e^{−(sμ−λ)t}; it is not on the pages read, but my implementation reproduces Koole's worked example (C36).
  - Source: IEOR 6707 Homework 1e: Solutions for the Erlang B and C Formulas, Ward Whitt (Columbia University), Fall 2002, http://www.columbia.edu/~ww2040/ErlangBandCFormulas.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (PDF pages 2, 7 and 8 rendered and read).

C36. Koole describes 80% of calls answered within 20 seconds as the "industry standard" service level, and his worked example (100 calls in a 15-minute interval, average handle time 3:30, offered load 23.33) shows 24 agents answering only about 21% within 20 seconds and 28 agents needed to reach at least 80%.
  - Details: Erlang C relates forecast, handle time, agent count and service level, computed per 15- or 30-minute interval. My Python implementation of C35 reproduces 20.6% at 24 agents and 83.0% at 28 (derived check; the verifier's independent code gives the same). An example SLA in the book combines abandonment of at most 5%, 80/20 and a first-contact-resolution rate of at least 90%.
  - Source: Call Center Optimization (first chapters), Ger Koole, MG books, 2013, https://www.gerkoole.com/CCO/downloads/CCO_Koole_first_chapters.pdf [type: book]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (example in section 1.2, p. 4; "industry standard" on p. 20).

C37. Koole warns that Erlang C ignores customers who abandon the queue, which can cause large prediction errors, points to the Erlang X model that includes abandonment, and warns that estimating patience only from abandoned contacts is biased because served contacts only show that their patience exceeded their wait.
  - Details: His example: 5% of callers have patience under 30 seconds, the rest over 2 minutes, and waits are about 1 minute; measured abandonment is about 5% with average patience under 30 seconds among abandoners, yet patience across all callers is 2 minutes or more. He recommends a Kaplan–Meier estimate that uses both abandoned and connected calls. The same censoring problem applies to chat queues (my inference).
  - Source: Call Center Optimization (first chapters, sections 1.2 and 2.2), Ger Koole, MG books, 2013, https://www.gerkoole.com/CCO/downloads/CCO_Koole_first_chapters.pdf [type: book]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: corrected: the patience example is in section 2.2 ("Customer behavior"), not 2.4 (2.4 covers how abandonment enters service-level definitions); added the Kaplan–Meier method he names.

C38. Koole says shrinkage (the share of paid time when agents cannot take contacts because of absence, training, coaching or breaks) of 40% is not exceptional, and that occupancy near 100% is sustainable only for short periods.
  - Details: Occupancy = handling time / (handling time + idle time). In his example one agent's occupancy is 82%, 72% or 58% depending on whether breaks and absence are counted.
  - Source: Call Center Optimization (first chapters, section 2.5), Ger Koole, MG books, 2013, https://www.gerkoole.com/CCO/downloads/CCO_Koole_first_chapters.pdf [type: book]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed.

C39. In a worked example for a mid-sized market (derived), 50,000 orders a day at 10 contacts per 100 orders, with 25% escalated to humans and 10% of the day's contacts in the peak hour, gives 125 escalations an hour (λ ≈ 2.08 per minute); at a 9-minute handle time the offered load is 18.75 and meeting 80/20 takes 24 agents at 78% occupancy, with an average wait to answer of about 18 seconds.
  - Details: At an 11-minute handle time (load 22.9) the need is 28 agents; at 13 minutes (load 27.1), 33. Peak-hour scheduled headcount at 35% shrinkage: 37, 44 and 51. Square-root staffing check: s ≈ a + β√a with β ≈ 1.21 at 24 agents. All inputs are assumptions: the contact rate is the book's central estimate, the escalation share fits C2 and C10, and the handle times come from C2 and C10 (Klarna's 11 minutes is a resolution time, used only as a sensitivity case).
  - Source: Own calculation (Python implementation of C35, validated against C36) [type: other] (derived)
  - Confidence: medium (method); low (inputs). Volatile: yes. Relevance: core.
  - Verified: confirmed (recomputed: 24 agents give 85.2% within 20 s and an 18.5 s average wait; 28 and 33 agents for 11 and 13 minutes).

C40. With abandonment modelled as Erlang A (M/M/s+M, mean patience 3 minutes, the C39 inputs at a 9-minute handle time), 22 agents give a 20% chance of waiting, 4.7% abandonment and an 8.5-second average wait, whereas Erlang C predicts a 37% chance of waiting and an 80/20 service level of only 67% for the same 22 agents (derived).
  - Details: Model: birth–death chain with death rate min(n,s)·μ + max(n−s,0)·θ, solved numerically. At 19 agents Erlang A gives a 39% chance of waiting and 10.9% abandonment, while Erlang C gives 93%. Erlang C overstates waiting when customers give up, but the agents it "saves" show up as lost customers. Patience is an assumption; measure it with the censoring correction in C37.
  - Source: Own calculation; model concept from Koole's Erlang X discussion (C37) [type: other] (derived)
  - Confidence: medium (method); low (inputs). Volatile: yes. Relevance: useful.
  - Verified: confirmed (recomputed independently; the 8.5 s is the mean wait over all arrivals, including those who abandon).

C41. Scaling the same assumptions to 1,000,000 orders a day (2,500 escalations at peak, about 41.7 per minute, load 375 at 9 minutes) needs 390 agents for 80/20 at 96% occupancy (β ≈ 0.77), versus 78% occupancy in the small market of C39, which shows the economies of scale of pooled queues (derived).
  - Details: At 11 minutes, 476 agents; at 13 minutes, 561. Scheduled at 35% shrinkage: 600, 733 and 864. Koole's point that near-100% occupancy is unsustainable (C38) means a real plan caps occupancy at around 85–90%, above what Erlang C alone gives (my recommendation, not sourced).
  - Source: Own calculation (C35 implementation) [type: other] (derived)
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (recomputed independently).

C42. Amazon's contact-centre product, which the current AWS admin guide calls "Connect Customer", lets one agent handle up to 10 chats, tasks or emails at once, and the guide's routing example uses a chat concurrency of 2.
  - Details: Routing profiles set channels, queues, priorities and delays; cross-channel concurrency can be "no other channels" or "allow other channels"; task and email capacity can also be set per workload type (1–10 each, up to 5 types per channel, summing to no more than 10). Derived approximation: if two overlapping chats stretch each chat to 1.5 × 9 = 13.5 minutes elapsed, the C41 market needs about 575 chat slots, or 288 agents, for 80% answered within 60 seconds, against 384 single-chat agents, about 25% fewer. The 1.5× stretch is an assumption.
  - Source: Create a routing profile, AWS documentation (Amazon Connect admin guide), undated, https://docs.aws.amazon.com/connect/latest/adminguide/routing-profiles.html [type: docs]
  - Confidence: high (limits); low (derived saving). Volatile: yes. Relevance: useful.
  - Verified: confirmed (page title reads "Create a routing profile in Connect Customer to link queues to agents"; derived numbers recomputed: 575 slots, 384 single-chat agents).

C43. Grab's live-chat support caps its queue dynamically, using Little's law to forecast how many users can be served within a reasonable wait and sending users beyond that limit to a backup channel, and routes each chat by skills, occupancy and issue priority.
  - Details: Reported effects: the queue limit cut average chat waiting time by about 30% and unresponsive users by about 7%; chat timers, nudges and colour-coded indicators cut average chat time by 22%; an ML typing-suggestion model (SmartChat, a bidirectional-GRU encoder with a GRU decoder and greedy decoding, predictions under 100 ms within a 200 ms bound) cut chat time by 12% at launch, saved about 20% of characters typed and raised agent efficiency by 12%. Before it, 85% of agent messages were typed freely.
  - Source: Reshaping Chat Support for Our Users, Grab Tech, 7 Jul 2021, https://engineering.grab.com/reshaping-chat-support ; How We Improved Agent Chat Efficiency with Machine Learning, Grab Tech, 19 Apr 2021, https://engineering.grab.com/how-we-improved-agent-chat-efficiency-with-ml [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (the 12% chat-time cut is in the July post; the 20% and 12% efficiency figures are in the April post).

C44. Grab's chat routing gives each agent an eligibility score from online status, proficiency, current and maximum concurrency, and time of last allocation, uses expiring locks so no agent exceeds the maximum, and re-queues transferred or unaccepted chats at higher priority.
  - Details: Priority queues are drained in weighted time slices with a 100 ms cooldown before moving to a different queue. Maximum concurrency is set per agent group; no values are published. Load-tested at 10 times expected traffic; the messaging layer supports 12,000 concurrent connections.
  - Source: Customer Support Workforce Routing, Grab Tech, 5 Feb 2021, https://engineering.grab.com/customer-support-workforce-routing [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C45. In a nationwide field experiment with 1.5 million Uber riders who had late trips, the way an apology was made determined whether it worked: an apology with a coupon worked best, and some apologies, especially repeated ones, were worse than sending nothing.
  - Details: NBER Working Paper 25676 (March 2019); published in The Economic Journal 132(641):273–298 (2022). Only the abstract page was read, not the effect sizes. Relevant to designing proactive late-order credits (my application).
  - Source: Toward an Understanding of the Economics of Apologies: Evidence from a Large-Scale Natural Field Experiment, Halperin, Ho, List and Muir (NBER), Mar 2019, https://www.nber.org/papers/w25676 [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C46. OpenRouter and a16z's study of more than 100 trillion tokens of request metadata found the average prompt grew from about 1,500 tokens in early 2024 to more than 6,000 by late 2025, while completions grew from about 150 to about 400 tokens.
  - Details: Prompt plus completion per request rose from under 2,000 tokens (late 2023) to more than 5,400 (late 2025). Programming prompts routinely exceed 20,000 input tokens. The share of tokens from requests ending in a tool call trended upward, but no values are given. Reasoning models went from negligible in early 2025 to more than 50% of tokens by late 2025. The data cover a rolling 13 months ending November 2025 (model-level analyses 3 Nov 2024 to 30 Nov 2025); the authors had no prompt text. On this basis about 9,000 input tokens per support-agent call is plausible, above the overall mean and well below programming (my comparison).
  - Source: State of AI: An Empirical 100 Trillion Token Study with OpenRouter, a16z and OpenRouter, Dec 2025, https://openrouter.ai/state-of-ai [type: paper]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

C47. Anthropic's September 2025 Economic Index sampled 1 million first-party API transcripts from August 2025 and reports input and output lengths only as indices, finding that a 1% longer input goes with only a 0.38% longer output and that 77% of API transcripts show automation patterns.
  - Details: No raw token counts or tool-use statistics. Usage is concentrated (Gini 0.86; the bottom 80% of tasks are 10.5% of usage). Cost elasticity after controls is −0.29. Published 15 Sep 2025. A newer report ("Economic primitives", 15 Jan 2026) analysed 1 million first-party API transcripts sampled 13–20 Nov 2025: about three-quarters of API interactions were classed as automation (under half on Claude.ai), 74% were work-related (46% on Claude.ai), and it again gives no token-length or tool-use statistics.
  - Source: Anthropic Economic Index report (September 2025), Anthropic, 15 Sep 2025, https://www.anthropic.com/research/anthropic-economic-index-september-2025-report [type: paper]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: corrected: the September 2025 figures are confirmed, but the report is no longer the latest; the 15 Jan 2026 report was checked at https://www.anthropic.com/research/anthropic-economic-index-january-2026-report. Later reports may exist (the index page shows "last updated 26 June 2026" but did not list reports).

C48. A delivery-status payload shaped like Uber Direct's webhook is about 2,750 characters of compact JSON, roughly 700–900 tokens, while a projected support view of the same order is about 520 characters, roughly 130–175 tokens, so projection cuts tokens per lookup by about 80% (derived).
  - Details: The payload uses C30's field names with invented values, four items and two waypoints; tokens are estimated at 3–4 characters per token, so counts are rough. The projected view keeps order_id, status, placed_at, promised_by, delivered_at, minutes_late, items, total, a proof-of-delivery summary, prior refunds and open contacts.
  - Source: Own calculation [type: other] (derived)
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed (arithmetic only: 2,750/4 to 2,750/3 is 688–917 tokens, 520/4 to 520/3 is 130–173, and 520/2,750 means an 81% cut; the payload itself is invented, so the character counts could not be checked).

C49. On 29 Oct 2026 Instacart announced a definitive agreement to be acquired by DoorDash in a cash-and-stock deal valuing Instacart's equity at about $17 billion, and it cancelled its earnings call and suspended guidance.
  - Details: The cancelled call had been scheduled for 5 Nov 2026, and previously issued long-term guidance was withdrawn. Instacart's Q3 2026: 91.4M orders (+10% year on year), GTV $10.53B (+15%), revenue $1.095B (+17%). Delivery Hero's Nov 2026 deck footnotes DoorDash's countries-served figure as including Wolt and Deliveroo (slide 16). Support stacks across these brands may be consolidated (my inference).
  - Source: Instacart Announces Third Quarter 2026 Financial Results, Instacart (Maplebear Inc.), 29 Oct 2026, https://s25.q4cdn.com/251036341/files/doc_financials/2026/q3/CART-Q3-26-Earnings-Results-and-DoorDash-Acquisition-Press-Release.pdf [type: other]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

C50. Grab's Jarvis Pro, an internal assistant for account managers, routes every request with an LLM classifier against a written routing guide before answering, loads only that route's context, caps tool calls, shows unavailable values as N/A instead of looping, and refuses or hands off out-of-scope requests.
  - Details: Offline evaluation only: 99.4% of 351 labelled prompts reached the expected safe route, and on a 150-case subset the average answer score rose from 78.5 to 91.0 on a 0–100 rubric; no production metrics. The tool-call cap is not given as a number. Lessons: evaluate each layer separately and check data freshness and metric definitions before blaming the model. Not customer-facing, but it is the same pattern as routing simple support intents to fixed flows (my application).
  - Source: Building Jarvis Pro: Route first, answer later, Grab Tech, 21 Aug 2026, https://engineering.grab.com/jarvis-pro-route-firsr-answer-later [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the URL's "firsr" spelling is Grab's own and resolves).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified |
|---|---|---|---|---|---|---|---|
| DoorDash Drive API (v2) | https://developer.doordash.com/en-US/api/drive | Last-mile delivery API: quotes, deliveries, status webhooks, proof of delivery, refund webhooks | 2.1.59 (no release date shown; seen 16 Nov 2026) | Proprietary | n/a (not a repository) | 9 statuses, 23 cancellation reasons; signature, photo and PIN options; refund webhooks need approval; webhooks authenticated by Basic Auth or OAuth | confirmed (version 2.1.59 on 16 Nov 2026; webhook auth added from the setup guide) |
| Uber Direct (Deliveries / DaaS) API | https://developer.uber.com/docs/deliveries/overview | Delivery-as-a-service API with status, courier, refund and shopping webhooks | No version shown; docs © 2026 (seen 16 Nov 2026) | Proprietary | n/a | HMAC-signed webhooks; per-stage proof of delivery; refund reasons with party at fault | confirmed (overview also lists a billing-policy webhook and a Refund API) |
| Nugget (by Zomato) | https://www.nugget.com/ | Chat and voice AI-agent platform for support, sales and collections | Zomato case study last updated 27 Jul 2026 | Proprietary | n/a | Affiliated with Zomato; source of the 11M tickets a month figure | confirmed (About page says it began inside Zomato; homepage lists chat and voice agents for sales, support, recovery and onboarding) |
| Amazon Connect routing profiles ("Connect Customer" in the current guide) | https://docs.aws.amazon.com/connect/latest/adminguide/routing-profiles.html | Contact-centre routing with per-channel concurrency | Doc undated (seen 16 Nov 2026) | Proprietary | n/a | Up to 10 concurrent chats, tasks or emails per agent | confirmed |
| Call Center Optimization calculators (Erlang C, Erlang X) | https://www.gerkoole.com/CCO | Web calculators that accompany Koole's 2013 book | Book © 2013; calculator versions not shown | Not stated | n/a | Useful to cross-check hand-built Erlang numbers | confirmed (page lists Erlang C, Erlang X, Erlang Profit, 1-skill and 2-skill simulators and a blending calculator; no Erlang A) |
| OpenRouter | https://openrouter.ai/state-of-ai | LLM routing marketplace and publisher of the 100-trillion-token usage study | Study Dec 2025 | Proprietary service; study free to read | n/a | Metadata-only study; no prompt-length breakdown for tool-calling requests | confirmed |

## Case studies

**Zomato with Nugget (India, food delivery).** What it does: automates customer support over chat, voice, social and in-app channels. Architecture: text, vision and speech LLMs chosen by cost and precision; real-time intent detection; image analysis of complaint photos; actions such as escalation, cancellation and refund; a co-pilot for human agents (profile, diagnosis, recommended resolution, summary); custom workflows spanning customer, delivery-partner and restaurant support. Evaluation: 100% of AI chats audited. Reported numbers (vendor): about 11M tickets a month; automation from about 60% to 80–85%; handle time 13 → 9 minutes (labelled agent efficiency); agents 4,000+ (outsourced) → about 1,000; support cost about $20M → $9M (period not stated; the $20M is scaled to current order volume); CSAT +25%; up to 70% of refunds automated through image analysis. Lesson: pre-LLM bots already automated about 60% but trailed humans on CSAT; LLMs added quality and a further 20–25 points of coverage. Date: last updated 27 Jul 2026. URL: https://www.nugget.com/resources/zomato-case-study/ Verified: corrected (cost period not stated, not "a year"; agents described as outsourced; workflow scope added).

**Talabat (Middle East and North Africa, Delivery Hero group).** What it does: food and grocery delivery, delivering the vast majority of orders itself (riders mainly supplied by third-party logistics firms), tracking contact rate per gross order. Architecture: not disclosed; own tracking, rider and customer support; in-house contact centre of 517 people (Sep 2024); compensation for long delays through the app and online. Reported numbers (company): contact-rate index 100 → 57 from 2020 to H1 2024; on-time within ±10 minutes about 67% → 78%; delivery time about 37 → 31 minutes. Lesson: fewer contacts came with better delivery reliability, so prevention is a lever as large as automation (causality is the company's framing). Dates: Oct–Nov 2024. URLs: https://ir.talabat.com/wp-content/uploads/2024/12/October-2024_Capital-Markets-Day_talabat.pdf ; https://ir.talabat.com/wp-content/uploads/2024/11/Talabat-Holding-plc_International-Offering-Memorandum.pdf Verified: corrected ("mostly with its own fleet" changed: deliveries are talabat-run but riders are mainly third-party supplied).

**Deliveroo Care platform (UK and Europe).** What it does: real-time care systems connecting customers, riders, restaurants and agents, including rider–customer live chat and calls. Reported numbers: 28M calls and chats (period unstated); about 2,500 staff; 12 markets; 7 languages; designed for 10x traffic during incidents. Lesson: support load is bursty and tied to incidents, so capacity and fallbacks must be planned for spikes. Date: talk Aug 2022, post 24 Jan 2023. URL: https://deliveroo.engineering/2023/01/24/roo-talks-care-august.html Verified: confirmed.

**Grab live-chat support (Southeast Asia, including GrabFood).** What it does: in-house chat platform for consumers and driver-partners. Architecture: routing by skill, occupancy and priority; per-agent maximum concurrency enforced with locks; a dynamic queue cap based on Little's law with overflow to a backup channel; an ML typing-suggestion model (GRU sequence-to-sequence, under 100 ms). Evaluation: before/after and experiment comparisons. Reported numbers (company): waiting time −30%, unresponsive users −7%, chat time −22% from interface nudges and −12% from autocomplete. Date: 2021. URLs: https://engineering.grab.com/reshaping-chat-support ; https://engineering.grab.com/customer-support-workforce-routing ; https://engineering.grab.com/how-we-improved-agent-chat-efficiency-with-ml Verified: confirmed.

**Grab Jarvis Pro (internal, Aug 2026).** Route-first assistant for account managers: classify the request, load only that route's context, cap tool calls, refuse or hand off. Evaluation: offline routing set of 351 prompts (99.4% safe route) and an answer-quality suite of 501 cases. Lesson: evaluate the router, the data and the answer separately. URL: https://engineering.grab.com/jarvis-pro-route-firsr-answer-later Verified: confirmed.

**Uber COTA (2018).** ML ticket assistant suggesting the top three issue types and solutions to agents; TF-IDF and LSA features into random-forest ranking, then a CNN. Reported numbers (company): covers more than 90% of inbound tickets; resolution time −10%+; handle time about −10% in A/B tests. Lesson: ranking beat multi-class classification on a very large label space. URL: https://www.uber.com/blog/cota/ Verified: confirmed.

**Klarna AI assistant (fintech; cross-industry benchmark).** Reported numbers (company): in the first month, 2.3M conversations, two-thirds of chats, equivalent to 700 full-time agents; resolution time 11 → under 2 minutes; repeat inquiries −25%. Date: 27 Feb 2024. URL: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ Verified: confirmed (launch figures; later updates not checked).

**Delivery Hero (global).** Reported: AI is reducing reliance on BPO agents in customer service, rider support and vendor service; deep integration with tracking and refunds is presented as a defence against outside agents. No numbers. Date: Nov 2026. URL: https://ir.deliveryhero.com/media/document/c3b3cce7-9a8c-467b-8e57-1f4c35108e92/assets/26-11-09_Company_Presentation.pdf Verified: confirmed (slide 26).

## Interview questions

1. **Estimate support traffic and human agents at dinner peak for a delivery app with 1M orders a day. (medium)** Outline: give a contact-rate range with its definition (Zomato about 17.6 tickets per 100 orders as an upper bound; Talabat shows the rate falls as reliability improves); split into deterministic share (about 60% at Zomato before LLMs), LLM-agent share (up to 80–85%) and human share; apply a peak-hour share and a 9–13 minute handle time; run Erlang C at 80/20 (about 390 agents at load 375) and add shrinkage for headcount; then discuss concurrency, abandonment, an occupancy cap and sensitivity to each input.
2. **Design the get_order tool your support agent calls. What does it return? (medium)** Outline: scope it to the authenticated customer (order_id plus session); return a projected, versioned schema with status and timeline (estimated and actual), courier state and last location, proof of delivery (photo, signature, PIN, ID, completion location), cancellation reason and initiator, items with prices, prior refunds (reason, party at fault, minor units), open contacts and support reference; build it from authenticated (Uber: HMAC-signed; DoorDash: registered Authorization header or OAuth), idempotent webhook ingestion with polling fallback; tolerate omitted fields, repeated statuses and linked return deliveries; mask PII and respect media retention.
3. **Which intents should never go through the open-ended LLM loop? (medium)** Outline: status and ETA (deterministic lookup); cancellation before courier assignment (deterministic API; afterwards a support process); refunds within policy (the LLM gathers facts, a deterministic calculator decides with caps such as Uber's item-value cap); safety, fraud, legal threats and repeat refunders go to people; measure each per intent.
4. **Why can Erlang C mislead you when sizing the human escalation queue? (hard)** Outline: no abandonment (use Erlang A or X and estimate patience with censoring in mind); chat concurrency breaks the one-contact-per-server assumption; incident surges of up to 10x are not Poisson; multi-skill routing; resolution time versus handle time; pooling gives economies of scale but occupancy limits apply; validate with simulation as Koole recommends.
5. **A vendor says a big platform handles 11M tickets a month. What do you ask before using that number? (easy)** Outline: what counts as a ticket (reopens, duplicates, bot-only sessions); who contacts (customers, restaurants, couriers); which channels; which period and denominator (orders in the same period); the vendor's affiliation with the platform.
6. **How do you decide a "never delivered" or "missing item" claim automatically? (medium)** Outline: evidence from proof-of-delivery photo, PIN entered, signature and completion location versus address; the item list and refunds already given; the customer's refund history and risk score; photo evidence (Uber's guarantee can require it) and an image model (Nugget claims up to 70% of refunds automated); attribute fault (merchant or platform) so the cost is charged correctly; route ambiguous or high-value cases to people.
7. **How would you cut contacts rather than deflect them? (medium)** Outline: proactive status and tracking (DoorDash requires a tracking URL unless its own SMS updates are on); better ETA accuracy (Talabat's contact rate fell as on-time rose); PIN or photo proof of delivery to cut never-delivered cases; automatic credits for long delays; avoid repeated apologies (Uber's experiment).
8. **A payments outage triples contacts within minutes. What should the support system do? (hard)** Outline: incident banner and proactive broadcast; a pre-written answer for the incident intent; a dynamic queue cap with overflow (Grab); load shedding and fallbacks in the LLM tier; a higher bar for human escalation and acceptance that abandonment will rise; compensation applied in bulk afterwards rather than ticket by ticket.
9. **Estimate tokens per support conversation and how to cut them. (medium)** Outline: system prompt, policy and tool schemas (several thousand tokens), growing transcript and tool results (a full payload about 0.7–0.9K tokens, projected about 0.15K); 3–5 calls per conversation make about 9K input tokens per call plausible next to OpenRouter's average of more than 6K; cut with prompt caching, field projection, summarizing earlier turns, and routing simple intents away from the LLM.

## Common misconceptions

- **Mistake:** "About half of food-delivery contacts are 'where is my order'." **Correction:** no primary food-delivery source I could read publishes reason shares; treat any WISMO share as a hypothesis to measure, and size the design from event data and refund or cancellation reason codes. **Source:** C16 (documents checked).
- **Mistake:** "Published contact rates can be compared across companies." **Correction:** definitions differ: Talabat counts customer-initiated, order-related contacts over paid orders, while Nugget's Zomato "tickets" are undefined and include restaurant and courier issues; normalize definitions first. **Source:** C1, C4.
- **Mistake:** "Klarna's 11 minutes, or any resolution time, is the handle time to use in Erlang C." **Correction:** Erlang C needs agent handle time (talk or chat plus wrap-up) per contact; elapsed resolution time includes waiting and, in chat, overlap with other chats. **Source:** C10, C35–C36.
- **Mistake:** "Erlang C is conservative, so it is safe for chat queues." **Correction:** Erlang C ignores abandonment, which can cause large errors, and assumes one contact per agent; Erlang A gives different waits and an explicit abandonment rate, and concurrency changes the effective service rate. **Source:** C37, C40, C42.
- **Mistake:** "Doubling volume doubles the agents needed." **Correction:** pooled queues gain from scale (78% occupancy at load about 19 versus 96% at 375 in the worked examples), but near-100% occupancy is unsustainable, so cap it. **Source:** C38, C39, C41.
- **Mistake:** "Proactive apologies and credits always help." **Correction:** Uber's experiment found money beats words and repeated apologies can be worse than nothing. **Source:** C45.
- **Mistake:** "Hand the raw webhook or API payload to the model." **Correction:** DoorDash omits empty fields, Uber's fields vary by status, returns are separate linked deliveries, and a full payload costs about 0.7–0.9K tokens; project to a small, stable schema. **Source:** C24, C30, C31, C48.
- **Mistake:** "The agent can cancel any order through the delivery API." **Correction:** DoorDash Drive allows API cancellation only until a Dasher is assigned; after that it is a support process, and inactive deliveries return 409. **Source:** C27.
- **Mistake:** "Proof of delivery is always there to check." **Correction:** Uber keeps API photos and signatures for 30 days, PINs do not work with leave-at-door, and DoorDash sends pickup photos only for peer-to-peer orders and only after the matching event. **Source:** C24, C32, C33.
- **Mistake:** "A refund is just an amount." **Correction:** delivery APIs carry a reason, the party at fault, item lines and fee components, and can express refunds as percentages; policy logic and cost attribution depend on these fields. **Source:** C17, C18.
- **Mistake (added by verifier):** "Every delivery platform signs its webhooks, so verify an HMAC." **Correction:** Uber Direct signs with HMAC-SHA256 (x-uber-signature), but DoorDash Drive sends a registered Authorization header value or uses OAuth, with no body signature; the verification code differs per provider. **Source:** C25, C34, V1.

## What changed recently

- **29 Oct 2026:** Instacart agreed to be acquired by DoorDash (about $17B equity value). Delivery Hero's Nov 2026 deck already counts DoorDash as including Wolt and Deliveroo, and Deliveroo's corporate investor site no longer resolves (observed 16 Nov 2026; the verifier got a DNS lookup failure the same day), which makes its 2021 prospectus and annual reports hard to reach (C49).
- **9 Nov 2026 (date inferred from the file name; the cover says November 2026):** Delivery Hero's company presentation says AI is reducing reliance on BPO agents in customer service, rider support and vendor service, and presents deep tracking and refund integration as a defence against third-party agents (C15).
- **27 Jul 2026:** Nugget's updated Zomato case study reports 85% automation, about 1,000 human agents (from 4,000+ outsourced agents) and support cost of about $9M (period not stated) (C1–C2).
- **21 Aug 2026:** Grab published its route-first agent design with layered offline evaluation (C50).
- **15 Jan 2026 (added by verifier):** Anthropic's "Economic primitives" Economic Index report replaced the September 2025 API sample with one from November 2025 (about three-quarters automation; still no token counts) (C47).
- **December 2025:** the OpenRouter/a16z token study showed average prompts roughly quadrupling since early 2024 to more than 6K tokens, with reasoning-model tokens passing 50% of traffic, so older per-call token assumptions are low (C46).
- **2026 documentation:** Uber Direct documents a refund webhook with fault attribution and reason codes, and per-stage verification including PIN and ID (C17, C32–C33). AWS's current admin guide calls its contact-centre product "Connect Customer" and supports concurrency per workload type (C42).
- **October–November 2024:** talabat's IPO materials gave the clearest public definition and trend of a food-delivery contact rate (C4–C5).

## Open issues

- The web-search budget was exhausted before this task started, so discovery relied on known URLs and site navigation; vendor case studies and less-known filings could not be found. The same was true for verification: currency checks used direct page reads only.
- No primary source gave a food-delivery contact-reason mix (WISMO, missing or wrong items, late or never delivered, cancellations, payment, account). The share deterministic flows absorb is inferred only from automation rates (C2, C10).
- Unreadable because the PDFs exceed WebFetch's 10 MB limit: Swiggy's 2024 DRHP, RHP and prospectus; its FY2024 and FY2025 annual reports (which contain BRSR consumer-complaint data); its 2026 Capital Markets Day deck; its shareholder letters.
- Eternal's (Zomato's) investor pages render only with JavaScript and BSE returned 403, so Zomato's 2021 DRHP and RHP, shareholder letters, earnings-call transcripts and BRSR complaint data were not read.
- Deliveroo's 2021 prospectus could not be read because its corporate site does not resolve; Just Eat Takeaway.com's annual reports were not listed on its investor pages.
- The DoorDash and Maplebear S-1s were read only up to the tool's text cap (about 477K and 526K characters); their Business sections and later MD&A were not read. Instacart's definition of the operations and support line was therefore not re-read, so the per-order reading in C11 rests on the researcher's interpretation.
- Vendor case studies with food-delivery intent breakdowns (Sprinklr, Yellow.ai, Haptik, Ada, Zendesk/Ultimate, Kore.ai, Netomi) were not found; listing pages were JavaScript-only, image-only or returned 404.
- Proactive late-order guarantees at DoorDash, Uber One, Grubhub and Instacart were not verified. Uber's Quality Guarantee covers items only and is claim-based. No published effect of a proactive programme on contact volume was found beyond talabat's correlation.
- Deliveroo's 28M contacts has no stated period, and Deliveroo's order counts were not re-verified, so its contact rate is uncertain (the derived rate is now in the dropped section).
- Nugget's "ticket" is undefined; it is unclear whether the 11M includes Blinkit, restaurant or courier tickets. Nugget's About page says the product spread from Zomato to Hyperpure and Blinkit, so cross-business tickets are possible.
- The Erlang A primary papers (Garnett, Mandelbaum and Reiman 2002; Mandelbaum and Zeltyn) were unreachable (HTTP 403 and connection refused); the Erlang A numbers are my own computation (independently recomputed by the verifier).
- No primary benchmark was found for typical chat concurrency, chat service-level targets or how much concurrency stretches handle time; only product limits (up to 10) and examples (2).
- There is no source for support-agent-specific tokens per call; OpenRouter gives only overall and programming averages, with no prompt lengths for tool-calling requests.
- DoorDash's engineering blog (careersatdoordash.com) returned 403, Zomato's blog timed out, and Swiggy's engineering blog (Bytes) failed to load; these may hold intent data.
- Later Klarna figures on its assistant (after February 2024) were not checked.

## Verifier's additions

V1. DoorDash Drive authenticates its webhook calls with credentials the integrator registers in the Developer Portal: either Basic Auth (DoorDash sends the configured value in the HTTP Authorization header) or OAuth (DoorDash requests a token using a client ID, client secret and token URL, with an optional scope); the endpoint must use HTTPS, and each environment (sandbox or production) allows only one webhook endpoint.
  - Details: A production webhook needs production access first. No HMAC body signature is documented, unlike Uber Direct (C34), so a receiver checks the header or token rather than a signature over the body (my comparison). Retry behaviour is on the reference page (C25); this guide gives no timeout or IP allowlist.
  - Source: Set up webhooks (how-to guide), DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/how_to/webhooks [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (read 16 Nov 2026).

V2. Uber Direct's cancellation object records who cancelled: primary_reason is always "#Uber", and secondary_reason is one of CUSTOMER_CANCEL, COURIER_CANCEL, MERCHANT_CANCEL or UBER_CANCEL.
  - Details: A delivery can be canceled through the CancelDelivery endpoint, the Direct Dashboard or for an internal reason. An order-lookup tool can map secondary_reason to a "cancelled by" field (my design inference).
  - Source: Delivery Status Webhook reference, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/daas/references/api/webhooks/delivery-status-webhook [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

V3. Uber Direct limits the courier data it returns: the courier name is first name plus last initial, phone_number is a masked number that accepts calls or SMS only from the drop-off contact's number, vehicle_license_plate gives only the last four digits, and the rating field is deprecated.
  - Details: public_phone_info carries a formatted number, an anonymized number and a pin_code for that line. The delivered event drops courier location and vehicle details (C30). A support agent should pass on no more courier data than this (my design inference).
  - Source: Delivery Status Webhook reference, Uber Developers, undated (© 2026), https://developer.uber.com/docs/deliveries/daas/references/api/webhooks/delivery-status-webhook [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V4. talabat scores restaurants on customer contacts: the tStar partner-programme screen shown on slide 53 of its October 2024 capital-markets deck sets monthly restaurant goals for order delay, customer contacts, customer rating, order rejection rate, fair menu pricing and order count.
  - Details: The values on the screen (for example customer contacts 0.24% and order delay 12.64% for a sample restaurant's September review) come from a product screenshot, not reported metrics. It shows a platform pushing contact rate down to merchants as a scored target (my reading).
  - Source: talabat Capital Markets Event, slide 53, talabat, Oct 2024 (updated 7 Nov 2024), https://ir.talabat.com/wp-content/uploads/2024/12/October-2024_Capital-Markets-Day_talabat.pdf [type: other]
  - Confidence: medium (read from a rendered screenshot). Volatile: no. Relevance: useful.
  - Verified: confirmed (slide rendered at high resolution and read).

V5. Koole warns that Erlang C reports one steady-state number with no error band, although real 15- or 30-minute intervals with identical inputs still differ in service level, and he recommends simulation to measure that variability and to include features such as abandonment.
  - Details: In a simulation, any two runs differ even with the same inputs, so service level becomes a distribution rather than a point; his companion site offers 1-skill and 2-skill simulators.
  - Source: Call Center Optimization (first chapters, sections 1.2–1.3, pp. 5–6), Ger Koole, MG books, 2013, https://www.gerkoole.com/CCO/downloads/CCO_Koole_first_chapters.pdf [type: book]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

V6. Grab's SmartChat shows agents one completion suggestion rather than three, because a top-3 design slowed agents in testing; it requests a prediction at each space character and caches it until the agent's typing diverges from it.
  - Details: The encoder is a single-layer bidirectional GRU and the decoder a single-layer unidirectional GRU, trained with teacher forcing; attention-only models were rejected as too heavy for the latency budget (C43).
  - Source: How We Improved Agent Chat Efficiency with Machine Learning, Grab Tech, 19 Apr 2021, https://engineering.grab.com/how-we-improved-agent-chat-efficiency-with-ml [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

V7. DoorDash Drive returns HTTP 409 most often when a create call reuses an existing delivery ID, as well as when cancelling a delivery that is not active, so the integrator-chosen external_delivery_id works as an idempotency key for create calls.
  - Details: The idempotency reading is mine; the error page states only the cause. 401 signals a bad or expired JWT, and 5xx errors are temporary and should be retried later.
  - Source: Error codes, DoorDash Developer, undated, https://developer.doordash.com/en-US/docs/drive/reference/errors [type: docs]
  - Confidence: high (behaviour); medium (idempotency reading). Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V8. Delivery Hero's November 2026 company presentation charts orders of 3.5 billion for Delivery Hero, about 3.2 billion for DoorDash and about 0.9 billion for Just Eat Takeaway, and marks DoorDash's countries-served figure (about 45) as including Wolt and Deliveroo.
  - Details: The chart does not state the period and cites public filings, FactSet and management estimates. At 3.5 billion a year, Delivery Hero averages about 9.6 million orders a day (derived), roughly ten times the 1M-orders-a-day market in C41.
  - Source: Company Presentation, slide 16, Delivery Hero SE, Nov 2026, https://ir.deliveryhero.com/media/document/c3b3cce7-9a8c-467b-8e57-1f4c35108e92/assets/26-11-09_Company_Presentation.pdf [type: other]
  - Confidence: high (as charted); low (period). Volatile: yes. Relevance: useful.
  - Verified: confirmed (slide rendered and read).

## Dropped or unverified claims

- **C8, derived sub-claim (removed from C8's details):** "If annual, and if Deliveroo handled roughly 290–300M orders a year, that is about 9–10 contacts per 100 orders." Reason: the order count came from the researcher's memory and was never checked; Deliveroo's investor site no longer resolves (DNS lookup failure on 16 Nov 2026), web search was unavailable to find another primary copy, and the blog post gives no period for the 28M contacts. The rate cannot be verified, so it should not be quoted. The rest of C8 is kept.
