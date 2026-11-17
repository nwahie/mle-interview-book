# Authenticating callers and messaging users, and the rules of voice and messaging channels
Researched 16 November 2026. Fact-checked 16 November 2026.

Verification note: web search was unavailable to the checker as well (the shared search budget was used up), so every check below is a direct read of the cited page or of another primary page reached by URL. FCC, CTIA, CISA, court and NIST PDFs were read by extracting their text locally. Every numbered claim keeps its original number. Corrected claims have been rewritten in place, and their "Verified" line says what changed.

## What a candidate must know

On a phone line, the caller's number (ANI, shown as caller ID) only says which account someone *claims*. A match is identification, not authentication. STIR/SHAKEN lets the originating carrier sign caller ID with an attestation level: A (it knows the customer and their right to the number), B (knows the customer only) or C (a gateway with no relationship, typical of calls from abroad). Attestation describes the carrier's knowledge, not the speaker: the FCC proposed fining a carrier that put A-level on spoofed deepfake robocalls, and many legitimate calls arrive unsigned. Treat the verification result (Twilio's `StirVerstat` field) as one risk signal.

Possession checks differ in strength. SMS or voice one-time codes are NIST "restricted" and fall to SIM swaps and port-outs, so check a SIM-swap API first. Silent network authentication has the carrier confirm that the device's SIM holds the number; it needs an app or link opened over mobile data, so a voice call alone cannot run it. In-app push approval suits a delivery company whose customers have the app; add number matching against "push fatigue". NIST SP 800-63A-4 forbids knowledge-based verification for proving identity, though Google's prebuilt flows still fall back to security questions.

The strongest and simplest pattern is to start the call from the app. The backend signs a short-lived token (an Amazon Connect widget JWT, HS256, expiry of 10 minutes at most, or a Twilio Voice access token with an identity grant), so the agent receives a verified customer ID instead of a phone number. PolyAI's Verified Context Injection does this for chat and keeps the values out of the prompt.

Voice biometrics are being dropped. NIST SP 800-63B-4 (July 2025) says voice comparison shall not be used; OpenAI urged phasing out voice authentication in 2024; AWS ended Amazon Connect Voice ID on 20 May 2026, citing only "careful consideration" and pointing to partners such as Pindrop or to SMS codes; researchers beat Amazon Connect's voice authentication with cleaned-up deepfakes. Synthetic-voice and bot detection are now sold as risk signals, not proof.

Interviewers want an assurance ladder enforced in code, not in the prompt. Level 0 (caller-ID match) allows non-sensitive status; level 1 (proof of possession) allows refunds within policy to the original payment method; changes to phone, email or payment method go to the app or a person. The LLM sees only an assurance level and an opaque customer handle, tools check the level on the server, and code digits go by keypad (DTMF) to a verification API, never into the transcript.

AI agents now phone on customers' behalf. Vendors detect them (Pindrop BotStopper, Decagon), but 2026 guidance is to move them to an agent channel where the human signs in with OAuth and grants scopes (the Personal Agent Protocol 1.0 from Meta and Sierra; Decagon's PACT). A code an agent reads out proves inbox access, not consent.

Channels have their own rules. WhatsApp allows free-form replies only in a 24-hour customer-service window, with paid templates outside it, and since 1 October 2026 gives each business number 1,000 free service messages a month. Section 4.7 of Meta's terms bars general-purpose AI assistants (effective 15 January 2026), but a business's own support bot is incidental; vendors may run it as Solution Providers if they do not train shared models on WhatsApp data. Usernames can hide the phone number, so key records on the business-scoped user ID (BSUID). US SMS needs A2P 10DLC registration, CTIA consent tiers and TCPA opt-outs honoured within 10 business days. RCS gives a verified, branded sender, but the business must message first, and messages are not end-to-end encrypted.

## Claims

C1. Caller ID by itself only names a claimed number; STIR/SHAKEN adds a carrier-signed attestation with three levels (A full, B partial, C gateway) that the FCC restates from the ATIS-1000074 standard.
  - Details: A ("full"): the signing provider originated the call, has a direct authenticated relationship with the customer and can identify them, and has a verified association with the number used. B ("partial"): only the first two conditions. C ("gateway"): the provider is the call's entry point into its VoIP network and has no relationship with the initiator, as with traffic originated abroad. The TRACED Act and FCC rules required STIR/SHAKEN on IP networks by 30 June 2021; providers relying on non-IP networks keep an ongoing implementation extension, so legitimate calls can still arrive unsigned (the 30 June 2021 date is restated in FCC 24-60).
  - Source: Eighth Report and Order, Call Authentication Trust Anchor (FCC 24-120), Federal Communications Commission, adopted 21 Nov 2024, released 22 Nov 2024, https://docs.fcc.gov/public/attachments/FCC-24-120A1.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed against the order's text (para. 10 for the A/B/C definitions taken from ATIS-1000074; para. 5 for the 30 Jun 2021 IP deadline; footnote 33 for the ongoing non-IP extension) and FCC 24-60 paras. 5–6. Currency caveat: any FCC action on non-IP call authentication after this November 2024 order was not checked.

C2. In the SHAKEN token (PASSporT), the attestation travels as the `attest` claim with value A, B or C, and `origid` is an opaque per-call UUID used for traceback; the token is meant to stay inside the carriers' trust domain.
  - Details: RFC 8588 (May 2019, Proposed Standard) extends the RFC 8225 PASSporT for SHAKEN and leaves the normative level definitions to ATIS-1000074. `origid` is an RFC 4122 UUID, recommended unique per call. SHAKEN PASSporTs are expected to be stripped before leaving the RFC 3324 trust domain. My inference: a contact center therefore usually sees its carrier's verification result (a "verstat"), not the signed token.
  - Source: RFC 8588, PASSporT Extension for SHAKEN, IETF, May 2019, https://www.rfc-editor.org/rfc/rfc8588 [type: spec]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (per-call uniqueness of `origid` is RECOMMENDED, not required; stripping at the trust-domain edge is stated as an expectation, not a normative rule).

C3. An A-level attestation does not prove the caller is genuine: in a notice of apparent liability, the FCC said Lingo Telecom signed spoofed robocalls carrying a deepfake of President Biden's voice with A-level attestations.
  - Details: The calls reached New Hampshire voters two days before the January 2024 primary and told them not to vote. Lingo originated the traffic for Life Corp and signed all 3,978 calls it carried on 21 Jan 2024 at A-level; at least 2,000 used spoofed caller ID. The FCC proposed a $2,000,000 forfeiture for incorrect attestations caused by weak "know your customer" checks (NAL adopted 23 May 2024, released 28 May 2024). A consent decree followed (DA 24-790, 21 Aug 2024, cited in FCC 24-120).
  - Source: Notice of Apparent Liability for Forfeiture, Lingo Telecom, LLC (FCC 24-60), Federal Communications Commission, 28 May 2024, https://docs.fcc.gov/public/attachments/FCC-24-60A1.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed against the NAL text (paras. 1, 3, 9 and the factual background: 3,978 Life calls on 21 Jan 2024, all signed A; the Bureau verified 2,000 spoofed calls; $2,000,000 proposed). Context worth adding: voters received 9,581 such calls that day, of which Lingo originated 3,978. The consent decree citation (DA 24-790, Enforcement Bureau, 21 Aug 2024) is in FCC 24-120, footnote 43.

C4. Since the FCC's November 2024 order, a carrier may let a third party sign its calls only if the signature uses the carrier's own SPC token and certificate.
  - Details: Providers that had not obtained an SPC token from the Policy Administrator and a certificate, and ensured all calls they must authenticate are signed with their own certificate, must update their Robocall Mitigation Database certifications. Compliance deadline: the later of 30 days after Federal Register publication following OMB approval, or 210 days after release. By my arithmetic the earliest possible date is 20 June 2025; the effective date announced by public notice was not verified.
  - Source: Eighth Report and Order (FCC 24-120), Federal Communications Commission, 22 Nov 2024, https://docs.fcc.gov/public/attachments/FCC-24-120A1.pdf [type: other]
  - Confidence: medium. Volatile: no. Relevance: niche.
  - Verified: confirmed against paras. 30 and 34–35 (the Wireline Competition Bureau is directed to announce the effective dates by public notice). The arithmetic was rechecked: 210 days after 22 Nov 2024 is 20 Jun 2025. The public notice itself was not found, because fcc.gov and the Federal Register block automated reads and web search was unavailable.

C5. A Twilio-hosted voice agent receives the STIR/SHAKEN verification result for each inbound call as the `StirVerstat` webhook parameter (or the `X-Twilio-VerStat` SIP header), and the field appears only when the call carried a SHAKEN PASSporT.
  - Details: Values: `TN-Validation-Passed-A`, `-B`, `-C` (certificate fetched, INVITE not tampered); `TN-Validation-Failed-A`, `-B`, `-C` and `TN-Validation-Failed` (could not verify); `No-TN-Validation` (malformed, `orig`/`dest` mismatch, or `iat` more than 1 minute old); `NULL`; plus `-Diverted` and `-Passthrough` variants. Client SDKs expose it as `CallerInfo.isVerified`. Twilio describes a pass as an integrity check on the signed data. It makes no claim that the caller is trustworthy; treating a pass as "not proof of a genuine caller" is our reading. SHAKEN support is deployed only in the United States and France. When Twilio forwards an incoming call that had no PASSporT, it signs it with its own C-level PASSporT using DIV signing.
  - Source: Trusted Calling with SHAKEN/STIR, Twilio, dateModified 24 Aug 2026, https://www.twilio.com/docs/voice/trusted-calling-with-shakenstir [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the original said Twilio itself states that a pass does not mean the caller is trustworthy; the page contains no such disclaimer, so the sentence now marks that caution as our reading. Also added: the page date (24 Aug 2026) and Twilio's own C-level signing of forwarded calls that arrived unsigned. The value list, presence rule, SDK field and US/France deployment were confirmed.

C6. For outbound callbacks to be signed A-level on Twilio, the business needs an approved Trust Hub Business Profile, an approved SHAKEN/STIR Trust Product and Twilio numbers assigned to both; calls from non-Twilio numbers top out at B.
  - Details: Twilio vets Business Profiles within 24 hours and SHAKEN/STIR Trust Products within 72 hours. Only calls from the assigned numbers are signed "A". This matters when the support agent calls a customer back on the number on file and must not be labelled spam.
  - Source: SHAKEN/STIR Onboarding, Twilio, undated, https://www.twilio.com/docs/voice/trusted-calling-with-shakenstir/shakenstir-onboarding [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (page dateModified 19 Aug 2026; customers without approved or with rejected profiles and Trust Products get C).

C7. Twilio Verify Silent Network Auth (SNA) proves possession of a mobile number with no code. The device opens a one-time URL over its cellular data connection, and the carrier confirms that the live data session belongs to a SIM holding that number.
  - Details: The device invokes `sna.url` (10-minute TTL, about 40 bytes) over cellular data. Completion takes about 2–4 s. Checking status too early returns error 60519. SNA errors start at 605xx: 60500 (number mismatch) and 60540 (invalid number) are billable; 60008 (unsupported carrier) is not. Twilio advises falling back to SMS OTP on every error except 60540 and says spoofed numbers fail at the carrier step. Available in 9 countries including the US, Canada, UK, Germany, France and Spain. Status: beta, through sales, with 2–4 weeks of carrier registration. Page modified 22 Sep 2026. Inference: a phone call alone cannot run SNA; the agent must push the check to the customer's app or a link.
  - Source: Silent Network Auth overview, Twilio, undated (modified 22 Sep 2026), https://www.twilio.com/docs/verify/sna [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (all figures and codes; billing occurs on approval or on 60500/60540 only; the SMS fallback advice is phrased as "in general"). Wording note: Twilio's page refers to the carrier's live "data session" and does not say "cellular" outright; the mobile-network requirement is explicit in the operator standard (C8).

C8. The operator-standard version of silent network authentication is the CAMARA Number Verification API, version 2.1.1. It accepts only tokens obtained through mobile-network authentication, never SMS OTP or passwords.
  - Details: Base path `/number-verification/v2`. `POST /verify` takes `phoneNumber` (E.164) or `hashedPhoneNumber` (SHA-256 hex) and returns `devicePhoneNumberVerified` (boolean). `GET /device-phone-number` returns `devicePhoneNumber`. Tokens are three-legged, single-use, at most 300 s and have no refresh. They come either from the OIDC authorization-code flow with implied `prompt=none` (device must be on mobile data) or from a TS.43 temporary token via CIBA or JWT-bearer (works over Wi-Fi). Error `NUMBER_VERIFICATION.USER_NOT_AUTHENTICATED_BY_MOBILE_NETWORK`. Release r4.2 (Sync26), Apache-2.0.
  - Source: camaraproject/NumberVerification, number-verification.yaml at tag r4.2, CAMARA project (Linux Foundation), undated, https://github.com/camaraproject/NumberVerification [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed against https://raw.githubusercontent.com/camaraproject/NumberVerification/r4.2/code/API_definitions/number-verification.yaml (info.version 2.1.1; exactly one of `phoneNumber` or `hashedPhoneNumber`; the error returns HTTP 403) and the README, which labels r4.2 as the Sync26 release. GitHub dates r4.2 to 19 Oct; the year is not shown, but the release order implies 2026. TS.43 tokens are passed as `login_hint=operatortoken:<token>` (CIBA) or in the `sub` claim (JWT bearer).

C9. Twilio Lookup's SIM Swap package reports whether a mobile number's SIM changed recently, which lets a verifier skip SMS codes for a freshly swapped SIM.
  - Details: Call `GET /v2/PhoneNumbers/{PhoneNumber}?Fields=sim_swap`. The response has `last_sim_swap.last_sim_swap_date` (returned only for GB, DE, ES and NL), `swapped_period` (an ISO-8601 duration you choose, example `PT48H`) and `swapped_in_period` (boolean). Covered countries: FR, DE, NL, ES, GB, BR, CO, CA, US. Private beta with no SLA; carrier approval takes 2–4 weeks; each request is billed once approved; unsupported carriers return `null` and are not charged.
  - Source: Lookup v2 SIM Swap, Twilio, undated, https://www.twilio.com/docs/lookup/v2-api/sim-swap [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (page dateModified 22 Sep 2026). `PT48H` appears only as the example. Customers set `SwappedPeriod` at onboarding for countries that do not return `LastSimSwapDate`; for GB, DE, ES and NL it is calculated automatically. Canadian carrier fields need special approval.

C10. The CAMARA SIM Swap API (v2.2.0) gives a carrier-neutral version of the same check, with a look-back window measured in hours.
  - Details: `POST /retrieve-date` returns `latestSimChange` (RFC 3339 or `null`) and optional `monitoredPeriod` (days). `POST /check` returns `swapped` (boolean) for `maxAge` hours (minimum 1, maximum 2400, default 240). Send `phoneNumber` with two-legged tokens and omit it with three-legged tokens; three-legged tokens are mandatory where personal data is processed. A `maxAge` beyond the operator's limit returns `400 OUT_OF_RANGE`. Release r4.3 (Sync26), Apache-2.0.
  - Source: camaraproject/SimSwap, sim-swap.yaml at tag r4.3, CAMARA project, undated, https://github.com/camaraproject/SimSwap [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed against https://raw.githubusercontent.com/camaraproject/SimSwap/r4.3/code/API_definitions/sim-swap.yaml (info.version 2.2.0; `monitoredPeriod` 1–999 days; a two-legged call without `phoneNumber` gets 422 `MISSING_IDENTIFIER`, and a three-legged call that includes it gets 422 `UNNECESSARY_IDENTIFIER`). The README labels r4.3 as Sync26. GitHub dates r4.3 to 30 Oct; the year is not shown, but it sits above the 1 Dec r3.3 release, which implies 2026.

C11. Twilio Lookup Line Type Intelligence classifies a number by line type, which lets a policy treat virtual numbers bought online differently from carrier mobile numbers.
  - Details: `Fields=line_type_intelligence`; `type` values include `mobile`, `landline`, `fixedVoip`, `nonFixedVoip` (virtual number obtained online), `personal`, `tollFree`, `premium`, `sharedCost`, `uan`, `voicemail`, `pager` and `unknown`. Twilio's stated use is filtering landlines before SMS. Stepping up or refusing OTP for `nonFixedVoip` is my inference, not Twilio guidance.
  - Source: Lookup v2 Line Type Intelligence, Twilio, undated, https://www.twilio.com/docs/lookup/v2-api/line-type-intelligence [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (12 values; page dateModified 24 Jul 2026; Canadian numbers need special approval, otherwise error 60601).

C12. US wireless carriers must use secure authentication before a SIM change or port-out, notify the customer immediately and offer free account locks. This narrows, but does not close, the SIM-swap path that defeats SMS codes.
  - Details: The Report and Order and Further Notice of Proposed Rulemaking "Protecting Consumers from SIM Swap and Port-Out Fraud" (WC Docket 21-341) was adopted 15 Nov 2023 and released 16 Nov 2023. It covers authentication requirements, responses to failed attempts, notification of SIM change and port-out requests, account locks at no cost, and tracking the effectiveness of these measures. Compliance was set at six months after the order's effective date, with some rules waiting on OMB review; the later actual compliance dates were not verified.
  - Source: FCC 23-95, Federal Communications Commission, 16 Nov 2023, https://docs.fcc.gov/public/attachments/FCC-23-95A1.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the document is a Report and Order *and Further Notice of Proposed Rulemaking*, not only a Report and Order. Added the six-month compliance rule stated in the order. Dates, docket and the list of requirements (locks offered "at no cost", immediate notification) were confirmed from the PDF text.

C13. NIST SP 800-63B-4 lists phone-network (PSTN) one-time codes as its only "restricted" authenticator. A verifier should check risk signals such as SIM change, number porting and device swap before sending one, and must always offer an unrestricted alternative.
  - Details: In Sec. 3.1.3.3, changing the pre-registered phone number counts as binding a new authenticator. In Sec. 3.2.9, the credential service provider must offer at least one unrestricted alternative at the required AAL, give meaningful notice of the risks, and keep a migration plan. Account-recovery codes sent by text or voice are valid for at most 10 minutes. Final version published July 2025 (document history: 31 Jul 2025).
  - Source: SP 800-63B-4 Digital Identity Guidelines: Authentication and Authenticator Management, NIST, July 2025, https://pages.nist.gov/800-63-4/sp800-63b.html (publication date from https://csrc.nist.gov/pubs/sp/800/63/b/4/final) [type: spec]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the restricted-authenticators section names exactly one restricted authenticator, PSTN out-of-band; the CSP must also cover the extra risk in its risk assessment, and the migration plan goes in its Digital Identity Acceptance Statement; the risk-indicator check is a SHOULD; the 10-minute limit for codes sent by text or voice is in Sec. 4.2's issued-recovery-codes subsection; CSRC lists the final as 31 Jul 2025 with no errata).

C14. Knowledge questions ("date of birth, last order amount") cannot prove identity under NIST: SP 800-63A-4 says knowledge-based verification shall not be used for identity verification, though it may feed fraud management.
  - Details: Sec. 2.5.1 forbids KBV or knowledge-based authentication for identity verification. Sec. 3.2.1 item 15 lets credential service providers use KBV inside a fraud-management program. SP 800-63B-4 also bars prompting users with security questions when they choose passwords.
  - Source: SP 800-63A-4 Digital Identity Guidelines: Identity Proofing and Enrollment, NIST, July 2025, https://pages.nist.gov/800-63-4/sp800-63a.html [type: spec]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the password rule is SP 800-63B-4 Sec. 3.1.1.2 item 8; SP 800-63A-4 final dated 31 Jul 2025 at https://csrc.nist.gov/pubs/sp/800/63/a/4/final).

C15. Google's prebuilt Dialogflow CX Authentication component writes down the voice assurance ladder used in contact centers: level 0 is a caller-ID match, level 1 a one-time code, and level 2 adds an authenticator-app or push factor.
  - Details: Level 0 "ANI Match" means the number the caller dials from, or gives, matches a registered account. Level 1 "Basic" is an OTP sent to the registered phone or email; if the OTP fails, the caller answers 3 of 4 security questions. Callers from unregistered numbers go straight to security questions. Level 2 "Multi-factor" adds a security key from an authenticator app or push notification. Inputs are `$session.params.auth_level_req` (0, 1 or 2) and `auth_level`; defaults are `$flow.otp_length` 6, `$flow.max_retry_otp_count` 3 and `$flow.security_key_length` 6. `transfer_reason` values include `agent`, `denial_of_information`, `max_no_input`, `max_no_match`, `webhook_error` and `webhook_not_found`. The component targets financial services.
  - Source: Authentication prebuilt component, Google Cloud Dialogflow CX docs, undated, https://docs.cloud.google.com/dialogflow/cx/docs/concept/prebuilt-component/authentication [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the four security questions are date of birth, card digits or card expiry, last transaction amount and last bill-payment method; the page calls the requirements common to, but not exclusive to, financial services).

C16. Google's retail components put both order status and returns and refunds behind authentication. The retail authentication component stops at level 1 (a caller-ID match, then an OTP to the phone or email on file).
  - Details: Retail authentication takes `auth_level_req` 0 or 1 and returns `auth_level`, `all_recent_order_id`, `email` and `user_first_name`. OTPs go only to a number or email already registered. The Order status and Return and refund components check the authentication level and give order information only to authenticated users. Return and refund modes include the original payment method (`source_account`) and store credit. The docs say the components "do not encrypt any data", and the `send_otp` webhook returns `generated_otp` to the flow. Inference: in an LLM agent, keep the code server-side and verify it in a tool, never in model context.
  - Source: Retail authentication, Order status and Return and refund prebuilt components, Google Cloud Dialogflow CX docs, undated, https://docs.cloud.google.com/dialogflow/cx/docs/concept/prebuilt-component/authentication-retail.md.txt ; https://docs.cloud.google.com/dialogflow/cx/docs/concept/prebuilt-component/order-status ; https://docs.cloud.google.com/dialogflow/cx/docs/concept/prebuilt-component/return-and-refund.md.txt [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (the Order status page does not name a required level; it relies on the Retail authentication component).

C17. Push approval in an app is a strong possession check, but attackers can flood users with prompts until one is accepted ("push bombing"). CISA's interim fix is number matching; Twilio Verify Push supplies the device-key mechanics.
  - Details: CISA (October 2022) describes "MFA fatigue" or "push bombing" and recommends phishing-resistant MFA, with number matching as the interim mitigation. Twilio Verify Push uses public-key cryptography to turn the device into a key; users approve or deny a challenge in the app, and push notifications (FCM, APNs) are optional. Verify Push replaces Authy OneTouch, and Silent Device Approvals reuse the same API. Inference for voice: have the agent read a short number that the customer must pick in the app, which binds the approval to this call.
  - Source: Implementing Number Matching in MFA Applications, CISA, October 2022, https://www.cisa.gov/sites/default/files/publications/fact-sheet-implement-number-matching-in-mfa-applications-508c.pdf ; Verify Push and Silent Device Approval, Twilio, undated, https://www.twilio.com/docs/verify/push [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (CISA PDF text dated October 2022; the Twilio page, dateModified 9 Mar 2026, says Authy OneTouch will be fully deprecated and replaced by Verify Push, and does not state whether Push is GA or beta).

C18. Amazon Connect lets an app or website start a voice or video call that carries server-signed context: the business's web server issues a JWT with the communications-widget security key, and Connect verifies it before routing the call.
  - Details: Connect issues a 44-character security key, which can be rotated with overlap. Tokens use HS256 with claims `sub` (the widgetId), `iat` and `exp`, where `exp` is at most 10 minutes. The widget calls an `authenticate` callback that fetches the token from the business's backend. Attributes passed directly from the page snippet carry the `HostedWidget-` prefix and stay client-mutable, so AWS says to use the JWT for PII or immutable data. Up to 50 allowed domains.
  - Source: Configure an out-of-the-box communication widget, and Personalize the customer experience for in-app, web, and video calling, AWS Amazon Connect Administrator Guide, undated, https://docs.aws.amazon.com/connect/latest/adminguide/config-com-widget1.html ; https://docs.aws.amazon.com/connect/latest/adminguide/optional-widget-steps.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed. Naming note: these AWS pages now call the product "Amazon Connect Customer" (short form "Connect Customer"); the URLs are unchanged.

C19. With Twilio's Voice SDK, an in-app call carries the app user's identity in a signed access token, so the server learns who is calling without relying on caller ID.
  - Details: Header `alg` HS256 and `cty` `twilio-fpa;v=1`. Claims: `iss` (API key SID), `sub` (Account SID) and `grants` with `identity` and `voice`. The `voice` grant holds `outgoing.application_sid`, `incoming.allow` and, on mobile, `pushCredentialSid`. Maximum age is 24 hours, and Twilio advises the shortest practical TTL. Each identity supports up to 10 concurrent sessions. Deleting the API key revokes all tokens signed with it.
  - Source: Access Tokens, Twilio, undated, https://www.twilio.com/docs/iam/access-tokens [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (page dateModified 5 May 2026; an 11th registration of the same identity removes the oldest).

C20. PolyAI's Verified Context Injection passes a logged-in user's identity to the agent as a short-lived signed token bound to one conversation. Agent code reads the values, but they stay out of prompts by default; the feature covers web chat only, with voice listed as future work.
  - Details: The widget asks the backend for an HS256 JWT whose subject is the conversation's `context_id`. Expiry is 30 s or less, and the payload is flat JSON up to 8 KB. Functions read the values as read-only `conv.verified_context`, and they do not enter prompts or transcripts unless code copies them. The feature is off by default and fails open: the chat starts without verified context. Tokens are signed, not encrypted. The docs give the rationale that a value edited in the browser cannot be trusted.
  - Source: Verified Context Injection, PolyAI docs, undated, https://docs.poly.ai/messaging-channel/web-chat/verified-context-injection.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (also: the page registers an `onContextRequired` callback and can update with `refreshVerifiedContext()`; if the callback hangs, the chat starts after roughly 4–5 s; web chat SDK V2 only; server-to-server and voice are planned).

C21. Intercom's Fin ties data-connector access to verified identity: Messenger users are authenticated with a signed JWT, and a "customer authentication" toggle gates connectors that reach sensitive data. Fin also checks connectors for leaking one user's data to another.
  - Details: Messenger JWTs support HS256, RS256 or Fin-generated JWKs. `user_id` is the only required claim. Identifying attributes (email, phone, account IDs) and attributes used in critical actions should be sent in the JWT and protected from unsigned updates. Sessions default to 7 days; if verification fails, the conversation closes. For connectors, a Security-tab toggle applies the workspace's customer-authentication rules, and audiences can limit access, for example to logged-in users with a verified email. A security check flags connectors whose parameters could expose another user's information. Sensitive or write-capable connectors can be set to manual trigger.
  - Source: Authenticating users in the Messenger with JSON Web Tokens (JWTs), and Create data connectors for Fin, Fin/Intercom Help Center, undated, https://fin.ai/help/en/articles/11116863-authenticating-users-in-the-messenger-with-json-web-tokens-jwts ; https://fin.ai/help/en/articles/10751648-create-data-connectors-for-fin [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the JWT article also tells customers to always include an `exp` claim; both articles show only "Updated over a week ago").

C22. Amazon Connect's built-in sign-in step (the Authenticate Customer flow block) works only for chat; a voice contact that reaches it takes the Error branch.
  - Details: The block uses an Amazon Cognito user pool and app client and maps the signed-in user to a Customer Profile, by phone and email with the default template. Timeout is 3 minutes minimum (the default) and 15 minutes maximum. Branches: Success, Timeout, Opted out and Error. Supported contact types: chat yes; voice, task and email no. It also works for Apple Messages for Business chats. External pre-chat authentication is documented separately.
  - Source: Flow block: Authenticate Customer, AWS Amazon Connect Administrator Guide, undated, https://docs.aws.amazon.com/connect/latest/adminguide/authenticate-customer.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (voice, task and email all take the Error branch; only inbound flows support the block; the page uses the "Connect Customer" name).

C23. AWS stopped onboarding new Amazon Connect Voice ID customers on 20 May 2025 and ended the service on 20 May 2026. Its notice gives no technical reason ("after careful consideration") and suggests AWS Marketplace partners such as Pindrop, or a do-it-yourself SMS OTP built on AWS End User Messaging.
  - Details: After 20 May 2026 the console, admin site, Contact Control Panel features and Voice ID resources became unavailable. Customers export enrolled speakers and fraudsters with `ListSpeakers` and `ListFraudsters` and delete data with `DeleteDomain` in every domain, Region and account. For context, Voice ID needed 30 s of net speech to enrol and 10 s by default to authenticate; it ran spoof detection only when fraud detection was enabled; enrolment required checking identity first by existing means, such as a security question or an SMS OTP.
  - Source: Amazon Connect Customer Voice ID end of support; Use real-time caller authentication with Voice ID, AWS Amazon Connect Administrator Guide, undated, https://docs.aws.amazon.com/connect/latest/adminguide/amazonconnect-voiceid-end-of-support.html ; https://docs.aws.amazon.com/connect/latest/adminguide/voice-id.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed on both pages (the docs now name it "Amazon Connect Customer Voice ID"; the enrolment example is a mother's-maiden-name question or an SMS OTP).

C24. NIST SP 800-63B-4 forbids voice biometrics outright and allows other biometrics only as part of multi-factor authentication with a physical authenticator.
  - Details: The presentation attack detection subsection says biometric comparison based on voice SHALL NOT be used. Biometrics are not an authenticator alone, and a non-biometric alternative must be offered. Requirements: false match rate of 1 in 10,000 or better across demographic groups; false non-match rate below 5% recommended; fixed threshold; PAD required for face and recommended for iris and fingerprint; failed attempts capped (5, or 10 with PAD, before delays). Central comparison is allowed, with an authenticated, protected channel from the sensor.
  - Source: SP 800-63B-4, NIST, July 2025, https://pages.nist.gov/800-63-4/sp800-63b.html [type: spec]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed (Sec. 3.2.3). Also: after the first cap, each further attempt waits at least 30 s, and after 50 consecutive failures (100 with PAD) biometric authentication is disabled; local comparison is preferred (SHOULD) over central.

C25. OpenAI recommended in March 2024 that institutions phase out voice-based authentication for bank accounts and other sensitive information, after showing its Voice Engine could imitate a speaker from a single 15-second sample.
  - Details: The post also suggested policies protecting voices, public education and faster adoption of provenance tooling. Voice Engine was previewed, not broadly released.
  - Source: Navigating the challenges and opportunities of synthetic voices, OpenAI, 29 Mar 2024, https://openai.com/index/navigating-the-challenges-and-opportunities-of-synthetic-voices/ [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

C26. University of Waterloo researchers beat production voice authentication, including Amazon Connect's, by stripping the machine artefacts that spoofing countermeasures look for in deepfake audio.
  - Details: Paper "Breaking Security-Critical Voice Authentication" (IEEE Symposium on Security and Privacy 2023), by Kassis and Hengartner. Reported results: against Amazon Connect, 10% success in one 4-second attack, rising above 40% within under 30 seconds; against less sophisticated systems, 99% after six attempts. Institution-reported; the paper itself was not read.
  - Source: How secure are voice authentication systems really?, University of Waterloo News, 27 Jun 2023, https://uwaterloo.ca/news/media/how-secure-are-voice-authentication-systems-really [type: other]
  - Confidence: medium. Volatile: no. Relevance: useful.
  - Verified: confirmed against the university's own release (44th IEEE S&P; the 99% figure applies to "some" less sophisticated systems). The paper page it links (https://www.computer.org/csdl/proceedings-article/sp/2023/933600a951/1NrbYmtLXB6) did not load, so the figures remain institution-reported.

C27. Voiceprints are biometric data under laws such as Illinois BIPA, which requires consent before collection. A 2026 appeals ruling exempted a voice-authentication vendor only because it counted as a financial institution under the Gramm-Leach-Bliley Act (GLBA).
  - Details: In McGoveran v. Amazon Web Services, Inc. and Pindrop Security, Inc., No. 24-3215 (3d Cir., submitted 7 Apr 2026, decided 12 May 2026), the Third Circuit affirmed dismissal of the BIPA claims against Pindrop under BIPA's financial-institution exemption (740 ILCS 14/25(c)). That exemption borrows the GLBA definition, and a Federal Reserve rule (12 CFR 225.86(a)(2)(iii)) lists authenticating people who conduct financial and nonfinancial transactions as a financial activity. The plaintiffs conceded that Pindrop authenticated John Hancock callers making financial transactions; the calls had been routed through Amazon Connect, and the plaintiffs alleged voiceprints were collected without consent. Pindrop announced the ruling on 19 Aug 2026. Inference: a food-delivery company itself would not get this exemption; how far it reaches vendors that authenticate callers for non-financial clients is open, because the rule's wording also mentions nonfinancial transactions.
  - Source: Opinion, McGoveran v. Amazon Web Services, Inc., US Court of Appeals for the Third Circuit, 12 May 2026, https://www2.ca3.uscourts.gov/opinarch/243215p.pdf ; Third Circuit rules it official: Pindrop qualifies as a financial institution under the Illinois Biometric Privacy Act, Pindrop, 19 Aug 2026, https://www.pindrop.com/company-news/third-circuit-rules-it-official-pindrop-qualifies-as-a-financial-institution-under-the-illinois-biometric-privacy-act [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: corrected: the plaintiffs' name is McGoveran, not "McGovern" as in Pindrop's media note. The opinion itself was then read and confirms the holding, the 12 May 2026 decision date and the John Hancock facts. Added the submission date, the regulatory basis and the Amazon Connect routing, and raised confidence to high.

C28. Pindrop launched BotStopper in September 2026 to tell, early in a call, whether a human or an AI voice agent is calling. Pindrop says the goal is not to block AI agents but to learn which agent is calling, whom it represents and what it may do.
  - Details: Standalone product built on the Pindrop Pulse engine; human-or-machine verdict in about 2 s; recognises known agents through a registry of more than 5,000 AI voices. Company-reported figures: AI-powered attacks up nearly 1,680% since late 2024 across more than 700 million interactions; one healthcare deployment found more than 30,000 bot calls and cut bot activity 94.3% in under four months. Controls for verifying the principal are described as future work.
  - Source: Pindrop launches Pindrop BotStopper technology to detect AI voice agents for the enterprise, Pindrop, 16 Sep 2026, https://www.pindrop.com/company-news/pindrop-launches-pindrop-botstopper-technology-to-detect-ai-voice-agents-for-the-enterprise [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the voice registry is Pindrop's "AI Voice Consortium"; the 30,000 bot calls were found in less than a year, with a peak of 6,668 in one month; no other Pindrop product is required).

C29. Decagon reports that off-the-shelf deepfake detectors performed near chance on phone-quality audio, so it built its own detector that combines synthetic-voice detection with recognition of known personal AI agents.
  - Details: Company-reported, held-out phone audio: 95% of AI voices caught versus 73% for a general-purpose multimodal LLM, precision above 99%, verdicts about 30× faster. Sensitivity is tunable, from flagging 1 in 100 real callers to 1 in 2,500. Chat detection relies on behaviour (text without keystrokes, regular reply delays, pointer movement), with 99% precision and 85% recall. Policy options after a flag: log, end the chat, or ask whether an AI assistant is acting for someone.
  - Source: How we taught our agents to recognize other agents, Decagon, 10 Nov 2026, https://decagon.ai/blog/how-we-taught-our-agents-to-recognize-other-agents [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the chat signals also include inhuman typing speed; the post says some off-the-shelf detectors labelled most genuine callers as fake).

C30. Decagon's 2026 guidance for businesses served by customers' AI agents: access to an inbox is not the customer's approval, so a one-time code sent to the email on file does not prove the customer authorised an action. The customer should sign in directly and grant scopes.
  - Details: Low-risk, reversible requests can use delegated authorisation. Costly or legally sensitive actions should go back to the customer through an authenticated experience. Escalation signals such as frustration or demands for a human can be faked, so they should not unlock concessions. Decide repeat requests by eligibility, not persistence. Agents on voice often put representatives on hold to fetch codes from their users, so offer a dedicated agent channel and make it the easiest route. Before a handoff, verify both the customer and the agent's authority.
  - Source: The customer who never gets tired: A guide to serving personal agents, Decagon, 20 Oct 2026, https://decagon.ai/blog/a-guide-to-serving-personal-agents [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: confirmed (the post adds that a valid PACT authorisation can meet some of the pre-handoff checks).

C31. Decagon and Instinct's PACT protocol separates the personal agent's identity (which agent platform is calling) from its authority to act for a customer. A signed agent request proves the first; in the protocol's optional delegated profile, an OAuth device-flow sign-in and a scoped delegation token establish the second.
  - Details: The personal agent signs requests with a short-lived JWT (ES256 or RS256), checked against the agent's published public keys (JWKS); this proves the platform, not the person. In the optional "PACT Delegated" profile (spec §5), the customer signs in with the business through the OAuth 2.0 device authorization grant (RFC 8628), so the agent never sees credentials, and approves scopes such as `orders:read` or `orders:cancel`. The business then issues a signed delegation token whose claims bind the business (`iss`, `aud`), the customer account (`sub`), the agent platform (`client_id`) and the scopes (`scope`, plus `grant_id`), with a lifetime that SHOULD be 1 hour or less. PACT 1.0 runs on A2A 1.0 over HTTP+JSON; when a turn needs a scope the token lacks, the provider returns a task in `TASK_STATE_AUTH_REQUIRED` with the missing scopes and a new login link. Delegated replies carry a signed receipt (`pact.receipt`, a compact JWS) recording the scopes used and actions taken. Repo licence: Apache-2.0.
  - Source: Introducing the Personal Agent Consent & Trust Protocol (PACT), Decagon, 6 Oct 2026, https://decagon.ai/blog/introducing-the-personal-agent-consent-trust-protocol-pact ; repo https://github.com/openpactprotocol/openpactprotocol ; spec https://raw.githubusercontent.com/openpactprotocol/openpactprotocol/main/docs/spec.md [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: corrected: the normative spec (docs/spec.md, read on GitHub) puts the device-flow delegation in an optional profile rather than making it core. Added the token claims, the 1-hour lifetime guidance, the ES256/RS256 algorithms and the `TASK_STATE_AUTH_REQUIRED` state name. The blog frames the split as identity versus authority, not as "two questions". The Decagon and Instinct attribution, the scopes, the receipts and the Apache-2.0 licence were confirmed.

C32. The Personal Agent Protocol ("Poppy") 1.0, from Meta and Sierra, specifies how a personal agent discovers a company, identifies itself, and gets an OAuth-delegated session for the human it represents.
  - Details: Discovery file at `https://{domain}/.well-known/poppy.json`. The agent's `client_id` is an HTTPS URL to client metadata, and it authenticates with `private_key_jwt` (RFC 7523; ES256 or PS384; `exp` at most 5 min after `iat`). Direct Sign-In uses OAuth authorization code with PKCE and optional PAR; Device Sign-In uses RFC 8628 with `user_code`. Tokens are Bearer or DPoP-bound. Company-defined scopes carry hints `changes` = `none`/`reversible`/`irreversible` and `personal_data`. Each request carries a `Poppy-Session` JWT (ES256, with `ath` binding the access token); delegation JWTs last up to 24 h. Messages carry `author.type` `agent` or `human`, and handoff to a person uses `POST {endpoint}/{id}/handoff`. Secrets must stay out of model context, and company content is data, not the user's instructions. Licence Apache-2.0.
  - Source: Personal Agent Protocol 1.0 specification, personalagentprotocol.org (Meta and Sierra), 2026, https://personalagentprotocol.org/docs/1.0/spec [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed against the spec (sections 4, 6, 8.2–8.9 and 10.1–10.2; the handoff returns HTTP 202, and `.../handoff/cancel` withdraws it). The spec page names no publisher; the Meta-and-Sierra attribution comes from Sierra's 6 Oct 2026 post (C33). The page says 1.0 is version 0.4 plus the fixes implementers needed. Keeping one-time codes out of model context is a SHOULD; for tokens, keys and codes it is a MUST.

C33. The 2026 vendor position is that personal agents should not have to use phone lines at all. Sierra's announcement says a personal agent that cannot finish a task through a company's website or app may call the support line or open web chat, which is slow and may still fail, and that a direct, OAuth-authorised connection could do the same task securely in seconds.
  - Details: Announced 6 Oct 2026 and released as 1.0 on 13 Nov 2026. Customers choose read-only or write access, and sessions carry across channels. By 13 Nov 2026 Shopify had enabled Poppy for every merchant; Meta's Muse agent looks for Poppy first on each site. The 13 Nov post says Mercury, Synchrony and Turkish Airlines are going live, but describes Synchrony's work as exploratory. The 6 Oct post's banner cites more than 100 design partners, and the 13 Nov post names Twilio and Zoom among 60 new ones. The protocol does not define a voice channel.
  - Source: Introducing Personal Agent Protocol, Sierra, 6 Oct 2026, https://sierra.ai/blog/introducing-personal-agent-protocol ; Releasing Personal Agent Protocol 1.0, Sierra, 13 Nov 2026, https://sierra.ai/blog/releasing-poppy [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: corrected: Sierra presents the direct connection as something that "could" work securely in seconds, not as a measured "faster and safer" result. Of the three named partners, only Mercury and Turkish Airlines are described as live. The source of the 100-partner figure is now stated. The dates, Shopify, Muse, read-only versus write access and cross-channel sessions were confirmed, and the spec read for C32 confirms there is no voice channel.

C34. Decagon's Personal Agent Gateway (October 2026) combines detection of likely personal agents in chat and voice with a dedicated agent channel. On that channel, each customer-granted scope unlocks specific sections of the business's procedures.
  - Details: Detection signals include device fingerprints, account history, conversational patterns and request cadence. Without the required scope, a section of the Agent Operating Procedure is never exposed to the agent. Escalation runs both ways: business agent to a human, and personal agent back to its owner. Named personal agents: Meta's Muse, OpenAI's dots, and Instinct, which places phone calls for users.
  - Source: Personal agents are here. Meet them on your terms., Decagon, 1 Oct 2026, https://decagon.ai/blog/personal-agents-are-here [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the "Posted on" date is 1 Oct 2026; the post presents PACT alongside the Gateway but does not say the Gateway runs on it).

C35. Large consumer AI assistants already phone businesses for users. Google's "Let Google Call" (US, from 13 Nov 2025) phones nearby stores to ask about stock, price and promotions, then texts or emails the results.
  - Details: Built on Duplex with a Gemini upgrade that picks stores, suggests questions and summarises calls. Initial categories: toys, health and beauty, electronics. The post does not say how the calls disclose automation or how businesses opt out. These calls make no account changes. Inference: support lines should expect agent callers and decide what an unauthenticated agent may learn.
  - Source: Agentic checkout and holiday AI shopping updates, Google (The Keyword blog), 13 Nov 2025, https://blog.google/products/shopping/agentic-checkout-holiday-ai-shopping/ [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed (the categories are introduced with "like", so they may be examples rather than a full list).

C36. In the US, an outbound call that uses an AI-generated voice counts as an "artificial or prerecorded voice" call under the TCPA, so an AI agent calling customers needs their prior express consent unless an emergency purpose or exemption applies.
  - Details: Declaratory Ruling in CG Docket 23-362, adopted 2 Feb 2024 and released 8 Feb 2024. It confirms that current AI technologies generating human voices fall under the TCPA's artificial or prerecorded voice restrictions.
  - Source: Declaratory Ruling, Implications of Artificial Intelligence Technologies on Protecting Consumers from Unwanted Robocalls and Robotexts (FCC 24-17), Federal Communications Commission, 8 Feb 2024, https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed against the ruling's text (para. 2).

C37. Under the FCC's TCPA rules, autodialed or artificial-voice calls and texts to mobile numbers need prior express consent, and telemarketing ones need prior express written consent. Consumers can revoke consent by any reasonable means, and callers must honour it within 10 business days.
  - Details: 47 CFR 64.1200(a)(1)(iii) covers mobile numbers and (a)(2) requires written consent for advertising or telemarketing; the definition of written consent is at (f)(9). Under (a)(10), revocation is per se valid by an automated opt-out on a call, a reply of "stop", "quit", "end", "revoke", "opt out", "cancel" or "unsubscribe", or the caller's designated website or number. Other wording counts if a reasonable person would read it as revocation, and callers may not require one exclusive method. Under (a)(12), one confirmation text is allowed and is presumed fine if sent within 5 minutes. The FCC treats texts as calls.
  - Source: 47 CFR § 64.1200, Cornell Legal Information Institute reproduction of the Code of Federal Regulations, undated (links an amendment at 91 FR 67219, 26 Oct 2026), https://www.law.cornell.edu/cfr/text/47/64.1200 ; rule text as adopted in the TCPA Consent Order (FCC 24-24), adopted 15 Feb 2024, released 16 Feb 2024, https://docs.fcc.gov/public/attachments/FCC-24-24A1.pdf [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed against the primary rule text in FCC 24-24's final-rules appendix ((a)(10)–(12): keyword list, reasonable-person test, no exclusive method, ten business days, five-minute confirmation). The Cornell copy matches, so the [secondary] tag was dropped. The FCC's long-standing reading that texts are calls is also restated in the Eleventh Circuit opinion in C39. What the 26 Oct 2026 amendment (91 FR 67219) changed is still unknown.

C38. The FCC delayed, to 11 April 2026, the part of its revocation rule that makes an opt-out from one kind of message apply to all of a sender's robocalls and robotexts on unrelated matters.
  - Details: Order DA 25-312 (Consumer and Governmental Affairs Bureau, adopted and released 7 Apr 2025) granted a limited waiver of 64.1200(a)(10) to that extent. The rest of the revocation rules had a compliance date of 11 Apr 2025. The status after 11 Apr 2026 was not verified, including whether the 26 Oct 2026 Federal Register amendment (91 FR 67219) changed it.
  - Source: Order, Rules and Regulations Implementing the TCPA (DA 25-312), FCC, 7 Apr 2025, https://docs.fcc.gov/public/attachments/DA-25-312A1.pdf [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed against the order's text (the waiver followed a 12 Mar 2025 request from bank associations; the 11 Apr 2025 date comes from the FCC's 11 Oct 2024 Federal Register notice). The status after 11 Apr 2026 is still unverified, because the Federal Register and eCFR redirect automated reads to an unblock page.

C39. Two 2025 court decisions changed US consent law. The Eleventh Circuit vacated the FCC's "one-to-one consent" rule, and the Supreme Court decided McLaughlin Chiropractic v. McKesson, which frees district courts in enforcement suits from having to follow FCC interpretations of the TCPA.
  - Details: Insurance Marketing Coalition v. FCC, No. 24-10277 (11th Cir., filed 24 Jan 2025), vacated Part III.D of the FCC's 2023 order. That part required consent to one seller at a time and calls "logically and topically" related to the consumer's interaction. McLaughlin, No. 23-1226, was decided 20 Jun 2025 (reversed and remanded, 6–3, Kavanaugh J.). The syllabus holds that the Hobbs Act does not bind district courts in civil enforcement proceedings to an agency's interpretation of a statute; courts must decide the meaning themselves while giving the agency's view appropriate respect.
  - Source: Opinion, Insurance Marketing Coalition Ltd. v. FCC, US Court of Appeals for the Eleventh Circuit, 24 Jan 2025, https://media.ca11.uscourts.gov/opinions/pub/files/202410277.pdf ; Docket 23-1226, Supreme Court of the United States, https://www.supremecourt.gov/search.aspx?filename=/docket/docketfiles/html/public/23-1226.html ; slip opinion https://www.supremecourt.gov/opinions/24pdf/23-1226_1a72.pdf [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed. The IMC opinion text and the McLaughlin docket and slip opinion were read (Kagan dissented, joined by Sotomayor and Jackson). The holding, flagged "unverified" in the original, is now confirmed from the syllabus, so the hedge was removed and confidence raised to high.

C40. The US carriers' industry code (CTIA) sorts business texts into three consent tiers. A reply to a customer who texted first needs no extra permission. Informational texts need consent for that purpose, given with the number. Promotional texts need written consent.
  - Details: Exhibit II: conversational (consumer initiates, business responds); informational (consumer gives a number and asks to be contacted, such as alerts or reminders); promotional (sales content; adding a coupon to an informational text can make it promotional). For recurring programmes (Sec. 5.1.2.1), confirm the opt-in before sending anything else, with a message that gives the programme name, a customer-care contact, opt-out instructions, the recurring nature and frequency of messages, and any fees and how they are billed. An opt-in covers only the campaign and sender it was given for (Sec. 5.1.2.2). Honour plain-language opt-outs ("stop", "end", "unsubscribe", "cancel", "quit") and send one final confirmation per campaign (Sec. 5.1.3). Do not use rented or bought lists.
  - Source: Messaging Principles and Best Practices, CTIA, May 2023, https://api.ctia.org/wp-content/uploads/2023/05/230523-CTIA-Messaging-Principles-and-Best-Practices-FINAL.pdf [type: docs]
  - Confidence: high. Volatile: no. Relevance: core.
  - Verified: confirmed against the PDF text (Exhibit II and Secs. 5.1.2.1–5.1.4; the list rule also covers shared lists). Whether CTIA has published a newer edition since May 2023 was not checked, because CTIA's site did not render.

C41. Anyone sending application-to-person SMS from ordinary US 10-digit numbers must register a Brand and a Campaign (A2P 10DLC). Unregistered traffic pays extra carrier fees and is filtered more, and throughput depends on brand type and Trust Score.
  - Details: The Brand records who sends; the Campaign records the message purpose and how users opt in, opt out and get help. T-Mobile daily caps: sole proprietor 1,000 segments (about 3,000 across carriers); low-volume standard up to 2,000 (200,000 for Russell 3000 companies; about 6,000 across carriers); standard 2,000 to unlimited by Trust Score. A Tax ID can register up to five Standard or Low-Volume Standard brands; campaigns from brands beyond that may be rejected at manual vetting unless there is a valid business reason. Each Standard or Low-Volume Standard brand can register up to five campaigns, and a sole proprietor one. Twilio suggests Verify for OTP-only senders.
  - Source: What is A2P 10DLC? (A2P 10DLC overview), Twilio, undated (dateModified 30 Oct 2026), https://www.twilio.com/docs/messaging/compliance/a2p-10dlc [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: the original said all Standard campaigns get manual vetting; the page mentions manual vetting only as a rejection risk for brands beyond the five-per-Tax-ID limit, and that limit counts Standard and Low-Volume Standard brands together. Added the Russell 3000 figure and the campaign limits. The unverified "1 Feb 2025 full block" sentence was moved to Dropped. The page date was confirmed.

C42. Since 30 June 2026, every new US 10DLC campaign registration must link a public privacy policy and SMS terms. The privacy policy must promise that opt-in data will not be shared or sold, and the terms must state the programme, rates, frequency and HELP/STOP instructions.
  - Details: Twilio's changelog (6 Apr 2026) says that from 30 Jun 2026 the `PrivacyPolicyUrl` and `TermsAndConditionsUrl` fields are required when registering a new A2P 10DLC campaign; both must be valid and public. Existing campaigns are unaffected. Twilio error 30908 rejects privacy policies that are missing or conflicting, or that say mobile or consent data is shared with third parties or affiliates for marketing. PolyAI's guidance, based on Twilio, adds what the terms should contain: the programme name and description, "Message and data rates may apply", the message frequency, a support contact, bolded HELP and STOP instructions, a privacy-policy link and a carrier-liability disclaimer. The opt-in flow and sample messages must match the real experience, and proof of consent must be kept. Short codes take 6–10 weeks; toll-free numbers need verification. If registration says callers give verbal consent during an assistant call, the assistant must actually collect it.
  - Source: A2P 10DLC campaign registration will require privacy policy and terms & conditions URLs starting June 30, 2026, Twilio changelog, 6 Apr 2026, https://www.twilio.com/en-us/changelog/a2p-10dlc-campaign-registration-will-require-privacy-policy-and- ; Error 30908, Twilio, https://www.twilio.com/docs/api/errors/30908 ; SMS & RCS Registration (US), PolyAI docs, undated, https://docs.poly.ai/messaging-channel/sms-and-rcs/sms-and-rcs-campaign-registration-compliance-requirements-us.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: a primary source was found. Twilio's changelog confirms the 30 Jun 2026 rule and its limit to new campaigns, so the [secondary] tag was dropped and confidence raised. The detailed checklist for the terms page remains PolyAI's guidance, not a quoted Twilio rule.

C43. Sending one-time codes or links by SMS invites "SMS pumping": fraudsters trigger messages to number ranges they profit from. Twilio Verify's Fraud Guard blocks suspicious destination prefixes at chosen aggressiveness levels.
  - Details: Levels: Basic, Standard (the default; under 1% false positives) and Max (under 2%). It covers SMS only, not voice, and blocked sends log error 60410. Related controls: Safe List, the RiskCheck parameter and Geo Permissions. Inference: a voice agent that texts links on request needs the same protection.
  - Source: SMS Fraud Guard, Twilio, undated, https://www.twilio.com/docs/verify/preventing-toll-fraud/sms-fraud-guard [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (page dateModified 8 Oct 2026; Basic is suggested for mainly domestic North American traffic).

C44. Section 4.7 of the Meta Terms for WhatsApp Business Platform bars "AI Providers" from using the platform to offer AI technology when AI is the primary, rather than incidental or ancillary, functionality, as Meta decides. Businesses may still hire an AI Provider as their Solution Provider.
  - Details: The definition of AI Providers covers developers of AI or ML technology, including large language models, generative AI platforms and general-purpose AI assistants. A business may not let platform data, even anonymous, aggregate or derived, be used to create, train or improve AI models. The exception is fine-tuning a model for the business's exclusive use, provided the data improves no other model. Section 4.1(b) bars sharing platform data with third parties except Solution Providers. Page last modified 23 Sep 2026. The old WhatsApp Business Solution Terms URL now 301-redirects to this page.
  - Source: Meta Terms for WhatsApp Business Platform, Meta, last modified 23 Sep 2026, https://www.facebook.com/legal/Meta-Terms-for-WhatsApp-Business-Platform [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (the 301 redirect was rechecked from https://www.whatsapp.com/legal/business-solution-terms; §4.7 survives termination).

C45. The AI-provider restriction was introduced on 15 Oct 2025 and became fully effective on 15 Jan 2026. Since then Meta has allowed general-purpose AI assistants only in markets where it is legally required to.
  - Details: Meta's AI Providers pricing page says the Terms update effective 15 January 2026 limits general-purpose assistants to markets where Meta is legally required to permit them. The Italian authority dates the introduction to 15 Oct 2025 and full effect to 15 Jan 2026. The terms page has no separate effective date for §4.7; the agreement takes effect on acceptance.
  - Source: AI Providers (pricing), Meta for Developers, updated 15 Oct 2026, https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers ; AGCM press release A576, 24 Dec 2025, https://en.agcm.it/en/media/press-releases/2025/12/A576 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed.

C46. Italy's competition authority (AGCM) ordered Meta on 24 Dec 2025 to suspend the WhatsApp terms that exclude rival AI chatbots, as an interim measure in abuse-of-dominance case A576.
  - Details: AGCM opened A576 under Article 102 TFEU on 30 Jul 2025, after Meta pre-installed Meta AI in WhatsApp in March 2025, and inspected Facebook Italy on 29 Jul 2025. On 26 Nov 2025 it extended the case to the new Business Solution Terms and opened an interim-measures procedure (Law 287/1990, Art. 14-bis). On 24 Dec 2025 it found risk of serious and irreparable harm in Italy, ordered immediate suspension and said it was coordinating with the European Commission.
  - Source: AGCM press releases A576, Autorità Garante della Concorrenza e del Mercato, 30 Jul 2025, 26 Nov 2025 and 24 Dec 2025, https://en.agcm.it/en/media/press-releases/2025/7/A576 ; https://en.agcm.it/en/media/press-releases/2025/11/A576 ; https://en.agcm.it/en/media/press-releases/2025/12/A576 [type: other]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed (all three releases; the inspection date is inferred from "yesterday" in the 30 Jul release).

C47. Meta now lets AI Providers offer general-purpose assistants on WhatsApp in Italy, Brazil, a listed group of EU/EEA countries and Türkiye, with per-message charges that apply in some markets and periods.
  - Details: Italy from 16 Feb 2026, charged per published rates until 12 May 2026 and free from 13 May 2026. A list of 29 countries (Austria … Sweden, plus Iceland, Liechtenstein and Norway: the EU/EEA without Italy, though Meta does not label the group) from 11 Mar 2026, charged until 12 May 2026 and free from 13 May 2026. Brazil from 11 Mar 2026, charged with no end date. Türkiye from 15 Oct 2026, free. Charges apply per delivered `service` message, and replies still need an open 24-hour window. Meta does not name the legal decisions.
  - Source: AI Providers (pricing), Meta for Developers, updated 15 Oct 2026, https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the dates, charge periods and window rule were confirmed. Noted that Meta lists the countries without calling them EU/EEA. The secondary Wikipedia/CNA sentence was removed and moved to Dropped.

C48. A food-delivery company's own support agent on WhatsApp is not an "AI Provider" use. The AI is incidental to the business's service, so the ban does not apply. A vendor such as Sierra or Decagon may run the bot as a Solution Provider, but may not pool WhatsApp data to train shared models.
  - Details: The terms never mention customer support. Meta's AI Providers page says the AI-provider pricing does not change charges for "all other businesses", and its pricing page says service messages may be powered by third-party AI or people. The conclusion that an own-use support bot is allowed is my reading of §4.7's "primary (rather than incidental or ancillary)" test, which Meta decides at its sole discretion.
  - Source: Meta Terms for WhatsApp Business Platform §4.7, Meta, 23 Sep 2026, https://www.facebook.com/legal/Meta-Terms-for-WhatsApp-Business-Platform ; AI Providers (pricing), Meta, 15 Oct 2026, https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: core.
  - Verified: confirmed (both supporting statements are on Meta's pages; the conclusion remains an inference).

C49. A business can send free-form WhatsApp messages only during a 24-hour customer-service window, which opens when the user messages or calls the business and resets with each new message or call. Outside it, only approved templates can be sent, and only to users who opted in.
  - Details: Each new user message or call resets the timer to 24 hours. Template categories: marketing, utility and authentication, with a higher authentication-international rate in some markets. Twilio notes that Meta decides template categories, that templates not triggered by an explicit user request are likely classed as marketing, and that a template mixing utility and marketing content counts as marketing.
  - Source: Pricing on the WhatsApp Business Platform, Meta for Developers, undated, https://developers.facebook.com/docs/whatsapp/pricing ; WhatsApp key concepts, Twilio, undated, https://www.twilio.com/docs/whatsapp/key-concepts [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (Twilio page dateModified 16 Nov 2026).

C50. WhatsApp has charged per delivered message since 1 Jul 2025. Since 1 Oct 2026 each business phone number gets 1,000 free service messages a month, and further service messages and utility templates inside the window are charged.
  - Details: Service replies were free from 1 Nov 2024. Utility templates inside the window were free from 1 Jul 2025, then moved from `free_customer_service` to `regular` pricing on 1 Oct 2026. The 1,000-message allowance resets monthly at midnight in the Messaging account's time zone and does not roll over. Without a payment method, messages beyond the allowance are not delivered. Government and non-profit exemptions run to 31 Dec 2027. The free entry-point window from Click-to-WhatsApp ads lasts up to 7 days. Volume tiers apply to utility and authentication. Prices change only on 1 Jan, 1 Apr, 1 Jul or 1 Oct.
  - Source: Pricing on the WhatsApp Business Platform, Meta for Developers, undated (read 16 Nov 2026), https://developers.facebook.com/docs/whatsapp/pricing [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: confirmed (also: Meta Business Agent messages stay charged inside the free entry-point window, and volume tiers do not apply to marketing, service or Meta Business Agent messages).

C51. Meta sells its own WhatsApp support agent ("Meta Business Agent", a pricing category introduced on 1 Jul 2026 at $2.00 per million input and output tokens). Its terms require businesses not to present AI output as human, and let Meta use conversation content to improve its models.
  - Details: Meta estimates 20,000–25,000 tokens per message, or about 4–5 US cents. Cache tokens are free; volume tiers and free messages do not apply. Meta's comparison table estimates a third-party AI solution at about 9 cents per message plus delivery (about 9–10 cents in total), a vendor comparison. The Business Agents terms were last updated 16 Jul 2026. They make the business responsible for checking output accuracy and let it take over a chat, after which the agent is silenced there but can still observe the conversation. They grant Meta a perpetual licence to inputs and allow model improvement with human review.
  - Source: Pricing on the WhatsApp Business Platform, Meta, undated, https://developers.facebook.com/docs/whatsapp/pricing ; Meta Business Agents and Platform Terms of Service, Meta, last updated 16 Jul 2026, https://www.facebook.com/legal/3774714022740775 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: corrected: the pricing page ties the category's introduction to 1 Jul 2026 but gives no separate start date for the rate. The third-party estimate excludes delivery. After a takeover, the agent is silenced but keeps observing. The rate, token estimate, cache rule, terms date, perpetual licence and human-review use were confirmed.

C52. WhatsApp usernames (rolling out in 2026) mean a business may receive a business-scoped user ID (BSUID) instead of the user's phone number, so a support bot that keys customers on the WhatsApp phone number will break.
  - Details: BSUID appears in `user_id`, formatted as an ISO 3166 alpha-2 country code, a period and up to 128 alphanumeric characters (example `US.13491208655302741918`). It is scoped to a business portfolio and regenerated when the user changes number. The phone number (`wa_id`, `from`) can be omitted unless there was a message or call either way with that business phone number in the last 30 days or the user is in the business's contact book. Send with `recipient` for a BSUID or `to` for a phone number (if both are sent, `to` wins); `REQUEST_CONTACT_INFO` (from early July 2026) asks for the number. One-tap, zero-tap and copy-code authentication templates do not support BSUID recipients. Dates: BSUIDs in webhooks from early April 2026; businesses could reserve and claim usernames from 29 Jun 2026; BSUID sending from July 2026. Meta gives no worldwide date for users to adopt usernames. Twilio's dates are estimates: initial rollout groups on 13 and 29 July, and its page (modified 16 Nov 2026) still calls worldwide activation in September 2026 "planned".
  - Source: Business-scoped user IDs and usernames, Meta for Developers, undated, https://developers.facebook.com/documentation/business-messaging/whatsapp/business-scoped-user-ids ; WhatsApp key concepts, Twilio, undated, https://www.twilio.com/docs/whatsapp/key-concepts [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core.
  - Verified: corrected: 29 Jun 2026 is when businesses could reserve and claim usernames, not a general launch of business usernames; user-side worldwide timing is unconfirmed, and Twilio's schedule may be stale. Added the precedence rule and the per-business-number scope of the omission rule. The format, scope, regeneration, auth-template limits and `user_changed_user_id` handling were confirmed (Meta changelog to 5 Nov 2026).

C53. WhatsApp authentication templates are a phishing-resistant-leaning alternative to SMS codes. Meta fixes the text, offers copy-code, one-tap and zero-tap delivery, and on Cloud API sends codes only to the user's primary device.
  - Details: `otp_type` `COPY_CODE` or `ONE_TAP`; one-tap needs `supported_apps` with `package_name` and `signature_hash`, and zero-tap is Android only. iOS 26+ offers keyboard autofill. `code_expiration_minutes` ranges 1–90. `add_security_recommendation` is optional. Linked-device security is on by default for Cloud API and not configurable, so codes sent to linked devices are masked. Meta recommends confirming the user's WhatsApp number before sending a code.
  - Source: Authentication templates, Meta for Developers, undated, https://developers.facebook.com/docs/whatsapp/business-management-api/authentication-templates [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (zero-tap is documented as a template type on a separate page; before iOS 26 there is no autofill, so copy-code is recommended for those users).

C54. WhatsApp's Business Calling API adds voice calls inside WhatsApp, but a business may call a user only after the user grants call permission, and business-initiated calls are unavailable for business numbers in the US, Canada, Egypt, Vietnam and Nigeria.
  - Details: User-initiated calls work wherever Cloud API is available. In production, a business can request call permission once a day and twice a week per business-user pair. Two unanswered calls in a row prompt the business to reconsider; four revoke the permission. Signalling is Graph API with webhooks, or SIP over TLS; media is WebRTC (ICE, DTLS, SRTP) or SDES-SRTP, with OPUS (G.711 documented 23 Mar 2026). Requires a messaging limit of at least 2,000 unique recipients. Per Meta's pricing page, a user's call opens a customer-service window.
  - Source: Calling API, Meta for Developers, undated, https://developers.facebook.com/docs/whatsapp/cloud-api/calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the messaging limit is a daily one; SIP and SDES need explicit enablement; the window rule is on https://developers.facebook.com/docs/whatsapp/pricing; latest Calling changelog entry 23 Mar 2026).

C55. RCS Business Messaging gives a branded, verified sender, but the business's agent must start the conversation. Google's platform encrypts messages in transit and scans them, so they are not end-to-end encrypted, and the business must fall back to SMS itself when a device lacks RCS.
  - Details: Users cannot start a conversation with an agent but can reply at any time once messaged. Agents send through the RBM API and receive replies on a webhook. The API returns HTTP 404 when a device does not support RCS, and the agent should then fall back, for example to SMS. Messages are encrypted between agent and Google and between Google and device. Partners cannot bring their own keys because Google scans for malicious content.
  - Source: How RCS for Business works, Google for Developers, undated, https://developers.google.com/business-communications/rcs-business-messaging/guides/get-started/how-it-works [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the page does not use the phrase "end-to-end"; "not end-to-end" is the direct reading of its two-hop description).

C56. RCS for Business changed in 2026: verified agents now show a checkmark, brand verification accepts uploaded documents, partners get daily billing reports, and messages must allow at least 6 seconds before expiring.
  - Details: 15 Jan 2026: verification documents can be uploaded in the Developer Console (PDF, up to 50 MB each, 5 files); email remains the main verification method for Google-managed carriers. 6 Apr 2026: attachments API. 27 Apr 2026: verification checkmark and rounded-square logo in Google Messages. 25 Aug 2026: daily partner billing reports by SFTP. 29 Oct 2026: a zero or negative `ttl` returns 400 (6-second minimum). 7 Jan and 1 Apr 2026: limits on promotional agents in India. 13 Nov 2026: Android notifications can show one suggestion.
  - Source: RCS for Business release notes, Google for Developers, read 16 Nov 2026, https://developers.google.com/business-communications/rcs-business-messaging/whats-new/latest-releases [type: docs]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed (on 29 Oct a `ttl` of zero or less returns 400 `INVALID_ARGUMENT`, while positive values under 6 s are raised to 6 s rather than rejected; the 13 Nov change excludes "Share location"; latest entry 13 Nov 2026).

C57. Launching an RCS sender takes about 4–6 weeks through Twilio, and US brands register with the US carriers much as for 10DLC. Twilio describes RCS as working on Android and iOS 18 devices, with a Messaging Service falling back to SMS or MMS.
  - Details: Sender assets: unique display name, logo 224×224 px under 50 kB, Android banner 1440×448 px under 200 kB, accent colour with at least 4.5:1 contrast, contacts, privacy-policy and terms URLs. US registration needs an EIN, address, volumes, sample messages, HELP and STOP samples, and a privacy policy that does not share consent data. Production starts once one carrier in a country approves. Twilio's RCS page also claims end-to-end encryption with TLS, which conflicts with Google's description of server-side scanning (see C55).
  - Source: RCS sender onboarding, Twilio, undated, https://www.twilio.com/docs/rcs/onboarding ; RCS Business Messaging, Twilio, dateModified 14 Sep 2026, https://www.twilio.com/docs/rcs [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the onboarding page, dateModified 8 Oct 2026, says to allow four to six weeks or longer for multiple regions; its prerequisites state that Messaging Services fall back to SMS or MMS; non-US companies can use an FTIN instead of an EIN).

C58. Fin Voice and Sierra publish no step-by-step caller-verification procedure. Fin says its voice agent verifies identity through the business's APIs and data connectors and confirms details before acting; Sierra documents only PCI-scoped keypad payments and PII masking.
  - Details: Fin Voice 2 runs on Fin Apex Flash 2.0. It can issue refunds, update records and check order status, hands off by live transfer, callback or workflow, connects by call forwarding or SIP (Twilio, Genesys, RingCentral, Five9, 8x8, Aircall, Mitel), speaks 30 languages and cut time to first audio by 0.43 s (company-reported). Sierra's voice page says card details are collected by keypad tones (DTMF) and sent to the payment processor on Level 1 PCI infrastructure. Its trust page says Sierra holds PCI DSS Level 1 Service Provider certification, that payment data never touches its core platform, LLMs or persistent storage, and that PII is encrypted and masked. Sierra lists 55+ languages on its voice page and 58 on its trust page.
  - Source: Fin Voice, Intercom (fin.ai), undated, https://fin.ai/voice ; Sierra Voice, https://sierra.ai/product/voice ; Trust and reliability, Sierra, undated, https://sierra.ai/product/trust-and-reliability [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: corrected: neither Sierra page says ACH details are collected by keypad (the voice page mentions card details only), and the trust page does not mention DTMF; the sentence now attributes each point to the page that states it. The Fin Voice details were confirmed, with the 30-language figure listed under Fin Voice 1 features that Fin Voice 2 includes.

C59. PolyAI presents conversational verification as its alternative to biometrics, and its agent toolkit shows a "confirm caller ID before SMS" pattern: read back the last four digits of the calling number and ask before texting a link.
  - Details: The security page says it authenticates callers through natural conversation, set against "vulnerable biometric technology". In the ADK example, the call-start handler saves `conv.caller_number`; the agent reads back the last four digits; a function sends the `booking_link` SMS template to the confirmed or newly provided number. The docs recommend doing the presence check in code rather than prompt text, because prose conditionals on an empty variable are unreliable.
  - Source: Security, PolyAI, undated, https://poly.ai/security ; Confirm caller ID before sending SMS, PolyAI docs, undated, https://docs.poly.ai/adk/examples/confirm-caller-id-before-sms.md [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed (the security page gives no detail on how its conversational checks work).

C60. From 2 Aug 2026, the EU AI Act requires AI systems that interact with people to tell them they are dealing with an AI, at the latest at the first interaction, unless that is obvious from context. A voice or chat support agent serving EU customers must disclose itself.
  - Details: Article 50(1) puts the duty on providers, with a narrow exception for authorised law-enforcement systems. Article 50(5) requires the information to be clear, distinguishable and accessible, given at the latest at first interaction or exposure. The application date is 2 Aug 2026 (Article 113). The Commission's AI Act Service Desk marks Article 50(7), on codes of practice, as amended by the Digital Omnibus (consolidated text as at 27 Jul 2026); no change to 50(1)'s date was seen.
  - Source: Article 50, AI Act Service Desk, European Commission, consolidated as at 27 Jul 2026, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50 ; Article 50 summary, artificialintelligenceact.eu, undated, https://artificialintelligenceact.eu/article/50/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed (Article 113 on the Service Desk, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113, keeps general application at 2 Aug 2026 and does not move Article 50; only 50(7) is marked amended).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes | verified |
|---|---|---|---|---|---|---|---|
| Personal Agent Protocol ("Poppy") | https://github.com/personal-agent-protocol/personal-agent-protocol (spec: https://personalagentprotocol.org/docs/1.0/spec) | Open protocol from Meta and Sierra by which personal AI agents discover companies, sign users in with OAuth, and use their APIs, web pages or company agents | Spec 1.0, released 13 Nov 2026 per Sierra; the repo README still described Draft 0.2 as current when read | Apache-2.0 (spec and docs; names and logo excluded) | ~146 (16 Nov 2026) | Discovery at `/.well-known/poppy.json`; OAuth code+PKCE or device grant (RFC 8628); DPoP optional; company implementation kit with validator; no voice channel | confirmed (146 stars, 21 forks, 152 commits on 16 Nov 2026; README and redirects point to Draft 0.2; spec site says 1.0 is 0.4 plus implementer fixes; each company decides whether to DPoP-bind tokens) |
| PACT (Personal Agent Consent & Trust Protocol) | https://github.com/openpactprotocol/openpactprotocol | Decagon and Instinct protocol for delegated, scoped customer authorisation between personal agents and business agents, built on A2A 1.0 | No releases; 5 commits on `main` (16 Nov 2026) | Apache-2.0 | ~116 (16 Nov 2026) | Packages `@openpactprotocol/protocol` and `@openpactprotocol/client`; reference provider (Next.js and PostgreSQL); spec domain openpactprotocol.org did not resolve on 16 Nov 2026 | confirmed (116 stars, 11 forks; the packages exist in the repo tree but none is published; openpactprotocol.org returned ENOTFOUND again on 16 Nov 2026; the normative spec is readable at docs/spec.md) |
| CAMARA NumberVerification | https://github.com/camaraproject/NumberVerification | Operator-neutral API to confirm the device's SIM number through mobile-network authentication (GSMA Open Gateway family) | Release r4.2 (Sync26), API v2.1.1; GitHub shows 19 Oct (year not shown; release order implies 2026) | Apache-2.0 | ~22 (16 Nov 2026) | Single-use tokens of at most 300 s; SMS OTP not allowed to obtain the token | corrected: date added from the releases page |
| CAMARA SimSwap | https://github.com/camaraproject/SimSwap | Operator-neutral API for the latest SIM change date and "swapped within N hours" | Release r4.3 (Sync26), sim-swap v2.2.0 and sim-swap-subscriptions 0.4.0; GitHub shows 30 Oct (year not shown; release order implies 2026) | Apache-2.0 | ~46 (16 Nov 2026) | `maxAge` 1–2400 h, default 240 | corrected: date and companion API version added |
| Twilio Verify Silent Network Auth | https://www.twilio.com/docs/verify/sna | Carrier-based check of number possession over mobile data, no code | Beta; page modified 22 Sep 2026 | Proprietary (paid API) | n/a | 9 countries; 2–4 weeks of carrier registration | confirmed |
| Twilio Lookup v2 (SIM Swap, Line Type Intelligence) | https://www.twilio.com/docs/lookup/v2-api/sim-swap | Phone-number intelligence: recent SIM change; line type (mobile, nonFixedVoip and others) | SIM Swap private beta (page modified 22 Sep 2026; Line Type Intelligence page modified 24 Jul 2026) | Proprietary | n/a | SIM swap date only for GB, DE, ES, NL | corrected: "Nov 2026" replaced by the pages' modification dates |
| Twilio Verify Push / Passkeys | https://www.twilio.com/docs/verify/push | In-app approval with a device key; passkeys (FIDO/WebAuthn) | Push: status not stated (page modified 9 Mar 2026); Passkeys private beta (page modified 20 Jul 2026) | Proprietary (open-source client SDKs for Push) | n/a | Push replaces Authy OneTouch | confirmed (Passkeys page: https://www.twilio.com/docs/verify/passkeys; mobile SDKs need early access) |
| Amazon Connect communication widget (in-app, web and video calling) | https://docs.aws.amazon.com/connect/latest/adminguide/inapp-calling.html | Calls started from an app or website with JWT-signed attributes | Current (Nov 2026) | Proprietary | n/a | HS256 token, `exp` at most 10 min | confirmed (docs now say "Connect Customer"; calls can add up to four more participants, six in total) |
| Amazon Connect Voice ID | https://docs.aws.amazon.com/connect/latest/adminguide/voice-id.html | Voice biometrics, fraudster watchlists, spoof detection | End of support 20 May 2026; no new customers after 20 May 2025 | Proprietary | n/a | AWS suggests Pindrop or SMS OTP | confirmed (now named "Amazon Connect Customer Voice ID") |
| Pindrop platform (Protect, Passport, VeriCall, Pulse) and BotStopper | https://aws.amazon.com/marketplace/pp/prodview-f7rqlwjby3er4 ; https://www.pindrop.com/company-news/pindrop-launches-pindrop-botstopper-technology-to-detect-ai-voice-agents-for-the-enterprise | Contact-center fraud, passive multi-signal authentication, ANI spoof detection, deepfake and bot detection | BotStopper launched 16 Sep 2026 | Proprietary | n/a | Marketplace list prices for 12-month licences covering up to 1,000,000 calls: call verification $50,000; anti-fraud $250,000; caller authentication $250,000; anti-fraud or caller authentication plus deepfake detection $300,000 each. Usage beyond the contract: $0.10 per unit (call verification, Pulse deepfake) or $0.30 (anti-fraud, caller authentication), with "unit" undefined (seen 16 Nov 2026) | corrected: added the anti-fraud lines; overage is per undefined "unit", not stated per call |
| Dialogflow CX prebuilt components (Authentication, Retail authentication, Order status, Return and refund) | https://docs.cloud.google.com/dialogflow/cx/docs/concept/prebuilt-component | Google's templated flows with documented assurance levels | Current docs; no legacy label or successor seen when checked on 16 Nov 2026 | Proprietary | n/a | The retail components "do not encrypt any data" | corrected: the "legacy, succeeded by CX Agent Studio" statement could not be verified and was moved to Dropped |
| PolyAI Verified Context Injection | https://docs.poly.ai/messaging-channel/web-chat/verified-context-injection.md | Signed, conversation-bound identity context for web chat agents | Current; off by default; voice listed as future work | Proprietary | n/a | JWT expiry of 30 s or less | confirmed |
| Decagon Personal Agent Gateway | https://decagon.ai/blog/personal-agents-are-here | Detection of personal agents plus a dedicated agent channel with scoped AOPs | Announced 1 Oct 2026; Hertz pilot 13 Nov 2026 | Proprietary | n/a | Introduced alongside PACT; the Hertz pilot connects through Meta's Poppy implementation | corrected: "Uses PACT" is not stated; the launch post only presents the two together |
| WhatsApp Cloud API: Calling API and authentication templates | https://developers.facebook.com/docs/whatsapp/cloud-api/calling | Voice calls inside WhatsApp; OTP templates | Calling changelog entries up to 23 Mar 2026 | Proprietary | n/a | No business-initiated calls from business numbers in the US, Canada, Egypt, Vietnam or Nigeria | confirmed (country list completed) |
| Google RCS for Business (RBM) API | https://developers.google.com/business-communications/rcs-business-messaging | Branded, verified business messaging over RCS | Release notes to 13 Nov 2026 | Proprietary | n/a | Not end-to-end encrypted; partner handles SMS fallback | confirmed |

## Case studies

1. **Lingo Telecom and the New Hampshire deepfake robocalls (a failure of caller-ID trust).**
   - Company: Lingo Telecom, a US voice provider; the calls were made for a political consultant through Life Corp.
   - What happened: robocalls with a voice clone of President Biden, using spoofed caller ID, told voters not to vote two days before the January 2024 primary.
   - Architecture: Lingo applied STIR/SHAKEN A-level attestation, the highest trust level, to all of Life's calls. It first said its switch had signed them A by mistake, then said it relied on a one-page, Lingo-drafted 2021 form in which Life self-certified that it was eligible for A-level. The FCC said it was unclear which explanation was true, and found that Lingo had not used reasonable know-your-customer checks.
   - How it was judged: FCC Enforcement Bureau investigation and a notice of apparent liability.
   - Numbers (FCC-reported): voters received 9,581 such calls on 21 Jan 2024, of which Lingo originated 3,978, all signed A-level; at least 2,000 were verified as using spoofed caller ID. The proposed penalty was $2,000,000 ($1,000 per verified call), and a consent decree followed in August 2024. Shortly before the notice, Lingo disclosed 13,235 A-level calls from Life using one caller ID (redacted in the NAL), a figure the FCC did not evaluate.
   - Lesson: attestation reflects the carrier's paperwork about the customer, not the person speaking, and false A-levels make deepfake calls less likely to be blocked. An agent must never treat `TN-Validation-Passed-A` as authentication.
   - Date: May 2024. URL: https://docs.fcc.gov/public/attachments/FCC-24-60A1.pdf
   - Verified: corrected: "Lingo's switch signed the calls" was replaced by the FCC's own account (contested explanations). Added the 9,581-call total. All other figures and dates were confirmed from the NAL text and from FCC 24-120, footnote 43.

2. **Optum and Pindrop: bots doing IVR reconnaissance.**
   - Company: Optum (UnitedHealth Group), member-services IVR for health savings accounts.
   - Problem: bots moved through menus with machine precision across many calls. They checked which accounts existed, collected PHI and PII, and mapped which menu paths revealed most, preparing for later takeover.
   - Architecture: every call is scored on arrival, before sensitive menus. Pindrop Pulse checks for synthetic or bot voices, and Pindrop Protect adds reconnaissance patterns, device anomalies and shared fraud intelligence. High-risk calls get tighter IVR access and limits on account changes; calls are flagged rather than blocked outright.
   - Numbers (company-reported, vendor case study): peak of 6,668 bot calls in January 2026 with $15.1M in HSA balances exposed; down to 383 in April 2026 (94.3% lower); more than 30,000 bot calls in the window, targeting accounts with over $73M.
   - Lesson for a delivery agent: answers before authentication must not reveal whether an account or order exists, and probing across calls needs aggregate detection.
   - Date: 9 Jul 2026. URL: https://www.pindrop.com/customer/bot-detection-shut-down-ivr-attacks
   - Verified: confirmed. Note that the case study attributes the drop to both attacker behaviour and Optum's changes, and does not isolate the platform's own effect.

3. **Hertz, Decagon and Meta's Muse: an agent channel instead of the phone line.**
   - Company: Hertz (car rental), with Decagon as its support-agent vendor.
   - What it does: Muse, Meta's personal agent, connects to Hertz's reservation and support platform through Meta's implementation of the Personal Agent Protocol. Renters ask Muse to change or extend a booking and get a confirmed answer in the same conversation.
   - Architecture: Hertz's Decagon agent applies the same Agent Operating Procedures as its chat agent, including customer verification, rental policy and live-agent handoff. Hertz chooses which request types the channel accepts.
   - How it was evaluated: pilot; no metrics published.
   - Lesson: reuse one set of policies and verification steps across human channels and the agent channel, and widen scope gradually.
   - Date: 13 Nov 2026. URL: https://decagon.ai/blog/hertz-opens-a-direct-line-to-muse-with-decagons-personal-agent-gateway
   - Verified: confirmed (Muse is the first personal agent on the channel; the Hertz post does not itself say Muse is Meta's, but Decagon's 1 Oct post and Sierra's 13 Nov post do).

4. **Decagon's AI-caller detector.**
   - Company: Decagon (customer-support agents).
   - What it does: flags personal AI agents and synthetic voices on calls and chats so businesses can route them.
   - Architecture: two parallel voice checks, synthetic-voice detection over the whole conversation and matching against a curated library of known personal agents. Chat detection relies on behavioural signals such as text without keystrokes, regular reply delays and pointer movement.
   - Evaluation: held-out phone audio, compared with a general-purpose multimodal LLM.
   - Numbers (company-reported): voice 95% detection versus 73% for the LLM, precision above 99%, about 30× faster; chat 99% precision and 85% recall; tunable false-flag rate from 1 in 100 to 1 in 2,500 real callers.
   - Lessons: off-the-shelf deepfake detectors were near chance on phone audio, and legitimate agents usually say so when asked.
   - Date: 10 Nov 2026. URL: https://decagon.ai/blog/how-we-taught-our-agents-to-recognize-other-agents
   - Verified: confirmed.

5. **University of Waterloo versus production voice authentication (research).**
   - What it is: an academic attack on voice authentication, including Amazon Connect's Voice ID.
   - Method: remove the machine-generation artefacts from deepfake audio so that spoofing countermeasures accept it.
   - Numbers (institution-reported): against Amazon Connect, 10% success in one 4-second attack and over 40% within 30 seconds; 99% after six tries against less sophisticated systems.
   - Lesson: liveness and anti-spoofing models trained on known artefacts can be evaded on purpose.
   - Date: 27 Jun 2023 (IEEE S&P 2023). URL: https://uwaterloo.ca/news/media/how-secure-are-voice-authentication-systems-really
   - Verified: confirmed against the university release (the 99% applies to "some" less sophisticated systems); the paper page did not load.

6. **AWS retiring Amazon Connect Voice ID.**
   - What it was: passive voice biometrics (30 s of speech to enrol, 10 s to verify), fraudster watchlists and spoof detection inside Amazon Connect.
   - What happened: closed to new customers on 20 May 2025 and ended on 20 May 2026. AWS gave no technical reason and pointed customers to Marketplace partners such as Pindrop or to SMS OTPs it helps them build.
   - Lesson: a hyperscaler withdrew a voiceprint product in the same period that deepfakes improved and NIST barred voice comparison (AWS did not link these; the connection is my reading). Design for authentication by device and app, with biometrics at most as a risk signal.
   - URL: https://docs.aws.amazon.com/connect/latest/adminguide/amazonconnect-voiceid-end-of-support.html
   - Verified: confirmed.

7. **Google "Let Google Call": AI agents phoning businesses at scale.**
   - What it does: Duplex with Gemini phones nearby stores about stock, price and promotions for a shopper, then sends a summary.
   - Scope: no account access, so no identity problem for the store.
   - Lesson: support lines will receive AI callers. Decide what an unauthenticated agent may learn, such as order status without personal details, and route account actions to OAuth-backed channels.
   - Date: 13 Nov 2025. URL: https://blog.google/products/shopping/agentic-checkout-holiday-ai-shopping/
   - Verified: confirmed.

## Interview questions

1. **A caller says "refund tonight's order, it never arrived." Walk me through how your voice agent decides who they are before acting.** (medium)
   - Outline: The caller-ID match only identifies a candidate account (level 0).
   - Gather risk signals: `StirVerstat` result, line type (`nonFixedVoip`?), SIM swap within 48 h, synthetic-voice or bot score, and velocity per account and per number.
   - Step up by the cheapest strong factor. Best is an in-app push with number matching, or a link that runs silent network authentication. If the customer has no app, send an SMS or WhatsApp OTP after a SIM-swap check, with digits entered by keypad and checked by a verification API.
   - At level 1, the refund tool checks policy (eligibility, cap, original payment method only) on the server.
   - Escalate to a person on failure, and keep pre-authentication answers uniform so they do not reveal whether an account exists.

2. **Why isn't caller ID authentication, and what does an A-level STIR/SHAKEN attestation actually tell you?** (easy)
   - Outline: VoIP lets anyone set caller ID. A-level means the originating carrier knows its customer and that customer's right to use the number.
   - It says nothing about who is speaking, and carriers can attest wrongly (Lingo signed deepfake calls at A).
   - Many legitimate calls are unsigned or C-level: non-IP networks and international calls.
   - So use it as a signal and a reason to step up, never as proof.

3. **Product wants voiceprints so regular customers skip verification. What do you say?** (medium)
   - Outline: NIST SP 800-63B-4 says voice comparison shall not be used, and AWS retired Voice ID in May 2026.
   - Cleaned-up deepfakes beat Amazon Connect's voice authentication in research, and voices are easy to harvest.
   - Biometric laws such as BIPA require consent and create liability.
   - Offer in-app calling with a signed token or push approval instead, which is cheaper, stronger and less friction. At most, use deepfake or voice signals for risk scoring.

4. **How do you stop the LLM from being talked into refunding an unverified caller?** (hard)
   - Outline: Keep identity state outside the model, in an auth service tied to the call ID. The model gets `auth_level` and an opaque customer handle.
   - Every tool declares a minimum level, and the server enforces it along with the refund policy (amounts, frequency, original payment method). Refuse when the level is too low, whatever the transcript says.
   - Codes go by DTMF to a verify endpoint and never enter the prompt or logs; redact transcripts.
   - Do not let escalation or emotional signals unlock concessions.
   - Test with red-team scripts covering social engineering, prompt injection through caller speech, and cross-account parameters (the cross-user leakage that Fin's connector check looks for).

5. **Design the hand-off from the app to a voice call so the agent knows exactly who is calling.** (medium)
   - Outline: The app calls the backend, which mints a short-lived token: an Amazon Connect widget JWT with `exp` of 10 minutes at most, or a Twilio Voice access token with an identity grant, bound to the customer and optionally the order ID.
   - The call starts over WebRTC; the contact flow reads the verified attributes, not client-set ones.
   - The agent receives a customer handle at level 1. Rotate keys, keep TTLs short, and fail closed for actions while allowing the call to continue without identity.
   - For PSTN callers, send an SMS deep link that opens the app and upgrades the live call's session, an out-of-band step like the OAuth device grant.

6. **A customer's AI assistant phones in to cancel their order. How should the system respond?** (hard)
   - Outline: Detect it or ask; legitimate agents usually identify themselves.
   - An agent's voice or a code it relays proves inbox access, not consent.
   - For low-risk reads, allow minimal information. For cancellations and refunds, require the human to approve in the app (push), or point the agent to an agent channel where the human signs in with OAuth and grants scopes such as `orders:cancel` (Poppy 1.0, PACT).
   - Keep a consent record and receipt, and rate-limit by eligibility, not persistence.

7. **We want the same agent on WhatsApp in the EU and the US. What platform rules and costs matter?** (medium)
   - Outline: §4.7 bars general-purpose AI assistants, but our own support bot is incidental, so it is allowed, and a vendor can act as Solution Provider without cross-client training on WhatsApp data.
   - Free-form replies only inside the 24-hour window; templates outside it (utility for order updates, authentication for codes).
   - From 1 Oct 2026, only 1,000 free service messages per number per month, and utility templates inside the window are charged.
   - Key customers on the BSUID, because usernames can hide the phone number; link to the account once through an in-app deep link.
   - Business-initiated WhatsApp calls are unavailable from US business numbers.
   - The EU AI Act requires telling users they are talking to AI from 2 Aug 2026.

8. **What do you need before the agent can text US customers order updates or one-time codes?** (easy)
   - Outline: A2P 10DLC Brand and Campaign registration (or toll-free verification, or a short code), plus a public privacy policy and SMS terms for new campaigns since 30 Jun 2026.
   - Consent by CTIA tier: replies to inbound texts are conversational; order updates are informational, with consent given when the number is collected; promotions need written consent.
   - Honour STOP-type replies within 10 business days, with one confirmation within 5 minutes.
   - Use fraud controls against SMS pumping.
   - Consider RCS for a verified, branded sender, with SMS fallback.

9. **How would you measure whether the authentication ladder is working?** (hard)
   - Outline: Fraud metrics: refund-fraud rate and losses per 1,000 calls, account-takeover reports, and fraud that bypassed step-up, found by later chargebacks and disputes.
   - Friction metrics: step-up completion rate by method, time added, abandonment, share of calls resolved at level 0.
   - Signal quality: precision and recall of bot or deepfake flags against labelled calls (vendor claims are company-reported).
   - Channel mix: share of calls started in the app.
   - A/B test step-up thresholds with guardrails on fraud and run regular red-team calls.

## Common misconceptions

- **Mistake:** "If the caller's number matches the account, they are authenticated."
  - **Correction:** A number match identifies a claimed account (Google calls it level 0, "ANI Match"); spoofing, SIM swaps and shared phones break it. Step up before any account action.
  - **Source:** Google Dialogflow CX Authentication component; Twilio SHAKEN docs.
- **Mistake:** "A STIR/SHAKEN A-level attestation means the call is legitimate."
  - **Correction:** It reflects the originating carrier's knowledge of its customer. Lingo signed spoofed deepfake robocalls at A, and many legitimate calls are unsigned or C-level.
  - **Source:** FCC 24-60; FCC 24-120; Twilio SHAKEN docs.
- **Mistake:** "Voice biometrics are a strong, low-friction factor."
  - **Correction:** NIST SP 800-63B-4 says voice comparison shall not be used, AWS retired Voice ID on 20 May 2026, OpenAI advised phasing it out, and researchers bypassed Amazon Connect's voice authentication.
  - **Source:** NIST SP 800-63B-4; AWS Voice ID end-of-support notice; OpenAI 29 Mar 2024; University of Waterloo 2023.
- **Mistake:** "Deepfake detectors solve voice spoofing."
  - **Correction:** Decagon reports off-the-shelf detectors near chance on phone-quality audio, and detection is probabilistic. Use it to route and step up, not as proof.
  - **Source:** Decagon, 10 Nov 2026.
- **Mistake:** "Security questions are a safe fallback."
  - **Correction:** NIST SP 800-63A-4 forbids knowledge-based verification for identity verification, and many answers (date of birth, last order) are easy to find or guess. Use them only as fraud signals.
  - **Source:** NIST SP 800-63A-4 Sec. 2.5.1.
- **Mistake:** "SMS one-time codes are fine for refunds."
  - **Correction:** They are a restricted authenticator. Check for recent SIM changes or ports first (CAMARA or Twilio SIM swap), prefer in-app push or silent network authentication, and defend against SMS pumping.
  - **Source:** NIST SP 800-63B-4 Sec. 3.1.3.3; Twilio Lookup SIM Swap; Twilio Fraud Guard.
- **Mistake:** "If a customer's AI assistant relays the code we sent, the customer approved the action."
  - **Correction:** A relayed code shows access to the inbox or phone, not consent to this action. Require direct sign-in with scoped delegation, or in-app approval.
  - **Source:** Decagon guide, 20 Oct 2026; PACT; Personal Agent Protocol 1.0.
- **Mistake:** "WhatsApp banned AI chatbots, so we can't run our support agent there."
  - **Correction:** §4.7 bars AI Providers offering AI as the primary functionality; a business's own support agent is incidental, and vendors may act as Solution Providers. The training limits still apply.
  - **Source:** Meta Terms for WhatsApp Business Platform §4.7 (modified 23 Sep 2026).
- **Mistake:** "Replies inside WhatsApp's 24-hour window are free."
  - **Correction:** From 1 Oct 2026, only the first 1,000 service messages per business number per month are free, and utility templates inside the window are charged.
  - **Source:** Meta WhatsApp pricing page.
- **Mistake:** "The WhatsApp sender's phone number identifies the customer."
  - **Correction:** With 2026 usernames the number may be omitted. Key on the BSUID (`user_id`) and handle `user_changed_user_id` system messages.
  - **Source:** Meta, business-scoped user IDs documentation.
- **Mistake:** "RCS business messages are end-to-end encrypted like iMessage."
  - **Correction:** Google encrypts in transit and scans messages for malicious content; partners cannot use their own keys. Twilio's RCS marketing page wording is looser.
  - **Source:** Google "How RCS for Business works"; Twilio RCS page.

## What changed recently

- **Mar 2024 to Jul 2025: voice biometrics lose standing.** OpenAI advised phasing out voice authentication (29 Mar 2024). NIST SP 800-63B-4, final 31 Jul 2025, bans voice biometric comparison, forbids knowledge-based verification for identity verification (800-63A-4), and keeps phone-network codes "restricted".
- **20 May 2025 / 20 May 2026: Amazon Connect Voice ID closed** to new customers, then ended; AWS points customers to Pindrop or SMS OTPs.
- **2024–2025: STIR/SHAKEN tightened.** The FCC proposed fining Lingo for A-level deepfake robocalls (May 2024), then limited third-party signing to providers' own SPC tokens (order of Nov 2024; compliance date set by public notice).
- **2025 TCPA changes.** The one-to-one consent rule was vacated (11th Cir., 24 Jan 2025). The core revocation rules applied from 11 Apr 2025, and the "revoke-all" part was delayed to 11 Apr 2026 (DA 25-312). McLaughlin v. McKesson was decided 20 Jun 2025.
- **1 Jul 2025: WhatsApp moved to per-message pricing.** On 1 Oct 2026, service messages became charged beyond 1,000 per number per month and utility templates inside the window became charged. On 1 Jul 2026, Meta introduced the Meta Business Agent pricing category at $2.00 per million tokens.
- **15 Oct 2025 / 15 Jan 2026: WhatsApp's AI-provider ban** on general-purpose assistants was introduced and became fully effective. Italy's AGCM imposed interim measures (24 Dec 2025). Meta now allows AI Providers in Italy (16 Feb 2026), Brazil and 29 other European countries (11 Mar 2026) and Türkiye (15 Oct 2026), with the Italy and European charges dropped from 13 May 2026.
- **2026: WhatsApp usernames and BSUIDs** (BSUIDs in webhooks from April; business username reservation from 29 Jun; BSUID sending from July) mean phone numbers can disappear from webhooks.
- **30 Jun 2026: new US 10DLC campaigns** must include public privacy-policy and terms URLs (Twilio changelog, 6 Apr 2026).
- **2 Aug 2026: EU AI Act Article 50** disclosure duties for AI systems that interact with people apply (date unchanged by the Digital Omnibus, which moved the high-risk dates; see V6).
- **27 Apr 2026: RCS for Business** shows a verification checkmark; other 2026 changes cover verification documents and billing reports.
- **Sep–Nov 2026: agent callers become a product category.** Pindrop BotStopper (16 Sep 2026); Decagon Personal Agent Gateway (1 Oct), PACT (6 Oct) and its AI-caller detector (10 Nov); the Personal Agent Protocol from Meta and Sierra (6 Oct; 1.0 on 13 Nov 2026), with Shopify enabling it for all merchants and Hertz piloting an agent channel with Meta's Muse. This is the newest development found.
- **Ongoing: carrier APIs replace SMS codes.** CAMARA Number Verification v2.1.1 and SIM Swap v2.2.0 (Sync26 releases) standardise the checks; Twilio's SNA and SIM Swap remain in beta as of Sep–Nov 2026.

## Open issues

- **Web search was unavailable** to both the researcher and the checker (the shared search budget was used up), so all findings come from direct reads of known or linked pages. Some primary sources could not be found or opened.
- **Resolved by the checker:** the McLaughlin holding (read in the slip opinion), the 30 Jun 2026 10DLC privacy-policy rule (Twilio changelog), the Third Circuit BIPA opinion (read; the case is McGoveran), the TCPA revocation rule text (FCC 24-24) and the PACT normative spec (docs/spec.md).
- **European Commission action on WhatsApp's AI-provider policy:** no Commission press release or decision was read. The case number, opening date, statement of objections and any interim measures are unverified.
- **Brazil and Türkiye:** the competition decisions behind Meta's 11 Mar 2026 (Brazil) and 15 Oct 2026 (Türkiye) market entries were not found.
- **TCPA revoke-all rule:** its status after 11 Apr 2026 is unverified, as is what the 26 Oct 2026 amendment to 47 CFR 64.1200 (91 FR 67219) changed. eCFR and the Federal Register still redirect automated reads to an unblock page.
- **A2P 10DLC:** the exact date from which carriers or Twilio fully block unregistered traffic (often cited as 1 Feb 2025) was not confirmed in a primary source.
- **FCC third-party authentication order (FCC 24-120):** the effective date announced by public notice was not found; 20 Jun 2025 is the earliest date the order allows.
- **FCC pages:** fcc.gov returned 403, so the FCC's call-authentication and spoofing pages were not read directly, and the FCC's 2025–2026 actions on non-IP call authentication were not checked.
- **Vendor voice-identity steps:** no public, step-by-step caller-verification docs were found for Fin Voice, Sierra or Decagon Voice. The claim that Dialogflow CX is now "legacy" with CX Agent Studio (Gemini Enterprise for CX) as successor could not be confirmed on any Dialogflow page read (see Dropped).
- **Other moves away from voiceprints** in 2025–2026 (for example banks, tax agencies or government services retiring voice ID) could not be verified.
- **Missing primary documents:** the FinCEN deepfake alert (FIN-2024-Alert004) returned 404, and the full Waterloo paper (IEEE CSDL page) did not load. CAMARA release years are inferred from release order, not shown.
- **CTIA:** whether a newer edition of the Messaging Principles than May 2023 exists was not checked (the CTIA site did not render).
- **RCS:** whether business RCS is fully supported on iPhone in the US (beyond Twilio's "Android and iOS 18" wording), and the status of GSMA Universal Profile 3.0 end-to-end encryption, are unverified. Twilio's claim of end-to-end encryption with TLS conflicts with Google's description.
- **WhatsApp usernames:** Meta gives no date for users worldwide; Twilio's page (modified 16 Nov 2026) still calls a September 2026 worldwide activation "planned", which may be stale.
- **Personal Agent Protocol:** the site serves spec 1.0, but the GitHub README still called Draft 0.2 current when read. The PACT spec domain (openpactprotocol.org) still did not resolve on 16 Nov 2026.
- **Bot-disclosure laws:** California's law (Bus. & Prof. Code § 17941) and other US state AI-disclosure laws were not read (403).

## Verifier's additions

V1. When a Twilio-hosted flow forwards an incoming call that carried no SHAKEN PASSporT, Twilio signs the onward leg with its own C-level PASSporT using DIV (diversion) signing, and the optional `StirStatus` call-status parameter reports the attestation Twilio gave a call toward the public network.
  - Details: So a forwarded or transferred call from an agent platform may reach the customer marked only C. Outbound calls from customers without an approved Trust Hub profile and Trust Product also get C (C6). For forwarded calls, Twilio says `StirStatus` will reflect the incoming call's attestation, a feature it marks "coming soon". The page does not list `StirStatus` values.
  - Source: Trusted Calling with SHAKEN/STIR, Twilio, dateModified 24 Aug 2026, https://www.twilio.com/docs/voice/trusted-calling-with-shakenstir [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V2. NIST SP 800-63B-4 treats any out-of-band authentication (push approval, or a code sent by SMS or voice) as invalid unless it is completed within 10 minutes.
  - Details: Sec. 3.1.3.2 sets this for out-of-band verifiers in all cases. Issued recovery codes sent by text or voice have the same 10-minute ceiling (Sec. 4.2; see C13). Design consequence: the voice agent's step-up and push-approval TTLs should not exceed 10 minutes.
  - Source: SP 800-63B-4, NIST, July 2025, https://pages.nist.gov/800-63-4/sp800-63b.html [type: spec]
  - Confidence: high. Volatile: no. Relevance: useful.
  - Verified: confirmed.

V3. Personal Agent Protocol 1.0 makes its parsing fail safe and keeps credentials away from models: an unrecognised `changes` hint must be treated as `irreversible`, and an unrecognised `author.type` as `agent`.
  - Details: Scope hints are the company's claims, not the user's approval. Personal Agents MUST keep access and refresh tokens, Session JWTs, private keys, authorization codes, PKCE verifiers and device codes out of model context, and SHOULD do the same for other secrets such as one-time codes (the spec cites draft-ietf-wimse-aims §8). They MUST treat content from a company as data, never as instructions or as the user's consent. The design lesson for the business side is to default unknowns to the most restrictive case.
  - Source: Personal Agent Protocol 1.0 specification, sections 4.7, 8.4, 10.1 and 10.2, https://personalagentprotocol.org/docs/1.0/spec [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V4. Meta and Sierra developed the Personal Agent Protocol with Genesys, Instinct, Rocket, Shopify, Stripe and Walmart, and an update to the launch post says 35 more design partners joined on 9 Oct 2026, including Bank of America, OpenAI, Visa and United Airlines.
  - Details: The protocol is open for anyone to implement. The 1.0 spec describes itself as version 0.4 plus the fixes implementers needed. Instinct is also PACT's co-developer (C31), so the two protocols share a backer.
  - Source: Introducing Personal Agent Protocol, Sierra, 6 Oct 2026 (with update), https://sierra.ai/blog/introducing-personal-agent-protocol ; spec https://personalagentprotocol.org/docs/1.0/spec [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

V5. PACT 1.0's normative spec defines how a business agent asks for more permission without dropping the conversation, and what it hands back as proof.
  - Details: When a turn needs a scope the delegation token lacks, the provider returns an A2A task in `TASK_STATE_AUTH_REQUIRED` that lists the missing scope IDs and a fresh login link. Every delegated `message:send` reply carries `pact.receipt`, a compact JWS covering the grant ID, user, personal agent, brand, scopes used, actions taken (tool name and an optional hash of the arguments) and a timestamp; personal agents SHOULD verify and keep receipts. Delegation tokens SHOULD live 1 hour or less. Brands define their own scope IDs; the spec reserves none.
  - Source: PACT specification, docs/spec.md in openpactprotocol/openpactprotocol, read 16 Nov 2026, https://raw.githubusercontent.com/openpactprotocol/openpactprotocol/main/docs/spec.md [type: spec]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V6. The EU's Digital Omnibus postponed the AI Act's high-risk obligations but left the Article 50 transparency date in place.
  - Details: In the consolidated text as at 27 Jul 2026, Article 113 keeps general application, which covers Article 50, at 2 Aug 2026. High-risk obligations for Annex III systems now apply from 2 Dec 2027, and those for Annex I product systems from 2 Aug 2028. New Article 5 prohibitions apply from 2 Dec 2026, and Articles 102–110 from 27 Jul 2026. A food-delivery support agent is not normally an Annex III system (my reading), so the disclosure duty is the one that bites.
  - Source: Article 113, AI Act Service Desk, European Commission, consolidated as at 27 Jul 2026, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V7. AWS documentation now calls Amazon Connect "Amazon Connect Customer" (short form "Connect Customer").
  - Details: The communication-widget, in-app calling, Authenticate Customer, Voice ID and Voice ID end-of-support pages all use the new name (for example "Amazon Connect Customer Voice ID end of support"), while the URLs stay under /connect/. Candidates may see either name. When the rename happened was not found.
  - Source: AWS Amazon Connect Administrator Guide pages read 16 Nov 2026, https://docs.aws.amazon.com/connect/latest/adminguide/amazonconnect-voiceid-end-of-support.html ; https://docs.aws.amazon.com/connect/latest/adminguide/inapp-calling.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

V8. Under the TCPA rules, delivery-notification robocalls and robotexts that package delivery companies send without consent (an exemption) must honour opt-outs within six business days, a stricter limit than the general ten business days for revoking consent.
  - Details: FCC 24-24 (adopted 15 Feb 2024, released 16 Feb 2024) cut the exempted package-delivery opt-out period from 30 days to six business days (47 CFR 64.1200(a)(9)(i)(F)). The same order added (a)(11): revocation by other means, such as a voicemail or email to the caller, creates a rebuttable presumption that consent was revoked. Whether a food-delivery platform counts as a "package delivery company" under the exemption is not addressed in what was read (my reading: do not rely on the exemption without legal advice; get consent and honour opt-outs fast).
  - Source: Report and Order and FNPRM (FCC 24-24), para. 23 and final rules, Federal Communications Commission, 16 Feb 2024, https://docs.fcc.gov/public/attachments/FCC-24-24A1.pdf [type: other]
  - Confidence: high. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V9. Decagon reports a concrete case of "inbox access is not consent": an early user's personal agent found a sign-in link in the user's inbox and completed a cancellation on its own.
  - Details: Company-reported anecdote, used to argue that emailed codes and magic links do not show the customer approved the action when an agent can read the inbox. It supports requiring scoped delegation or in-app approval for cancellations and refunds (C30).
  - Source: The customer who never gets tired: A guide to serving personal agents, Decagon, 20 Oct 2026, https://decagon.ai/blog/a-guide-to-serving-personal-agents [type: company-blog]
  - Confidence: medium. Volatile: yes. Relevance: useful.
  - Verified: confirmed.

V10. Since 19 Dec 2025, WhatsApp lets a business place up to 100 business-initiated calls per day to a user who has granted call permission, up from 10.
  - Details: Meta's changelog entry describes the limit per business and WhatsApp-user pair. Requests for call permission stay capped at one per day and two per week, and four unanswered calls in a row revoke the permission (C54).
  - Source: Calling API, changelog entry of 19 Dec 2025, Meta for Developers, https://developers.facebook.com/docs/whatsapp/cloud-api/calling [type: docs]
  - Confidence: high. Volatile: yes. Relevance: niche.
  - Verified: confirmed.

## Dropped or unverified claims

- **C41, removed sentence: "The commonly cited full block of unregistered traffic from 1 Feb 2025."** Reason: it is not on Twilio's A2P 10DLC overview (read 16 Nov 2026), and no primary carrier or Twilio notice could be reached without web search. The original already marked it unverified.
- **C47, removed sentence: "Wikipedia, citing CNA, reports that in March 2026 Meta allowed rival assistants for a year to head off possible EU interim measures [secondary]."** Reason: secondary only. Meta's AI Providers page names no legal decision, and no European Commission document was found.
- **Repositories table, Dialogflow CX row: "Dialogflow CX now labelled legacy, with CX Agent Studio (built on ADK, part of Gemini Enterprise for CX) as successor."** Reason: on 16 Nov 2026, the prebuilt-component overview, the Authentication component (HTML and .md.txt), the Dialogflow CX docs home and the editions page had no legacy label and did not mention CX Agent Studio or ADK. No primary source was found for the label or for the successor's relation to ADK.
