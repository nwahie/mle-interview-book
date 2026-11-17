# Human handoff, approval queues and contact-center integration for chat and voice
Researched 16 November 2026. Fact-checked 16 November 2026: every numbered claim was re-read against its cited primary source (or a better primary source, named in its Verified line).

## What a candidate must know

Escalation is a designed path with three problems: reaching a human queue with the right routing and context, doing it on a live call, and staying safe and honest when people or models are unavailable. (When to escalate is covered in round one.)

**Into the human queue.** Contact-center platforms treat the AI agent as one step in a routing flow. The agent finishes with a structured outcome: Amazon Connect's Escalate tool, an end message with handoffData in Twilio ConversationRelay, Zendesk's passControl with metadata, Fin's Hand over, or an "agent" disposition in ASAPP. Deterministic routing then sets queue, skills, language and priority, and passes context (attributes plus transcript) that the human's desktop shows as a screen pop. Know the queue mechanics:
- skill requirements that relax over time (routing-step expiry, TaskRouter target timeouts, skills timeouts);
- priority and routing-age boosts;
- service level: in Amazon Connect, the share of contacts removed from the queue (answered, abandoned or switched to a callback) within X seconds, so use "contacts answered in X seconds" or average queue answer time when you mean speed to a human;
- estimated wait time (EWT) and position in queue;
- callbacks that keep their place in line;
- what happens at the maximum wait or when the queue is full (voicemail, a closing greeting, an overflow number, a fast-busy tone).

Zendesk starts SLA clocks only at escalation, so measure time to a human from the customer's first message.

**Voice.** A cold (blind) transfer is a SIP REFER: the AI drops off and loses sight of the call, so a voicemail pickup counts as success. A warm (attended) transfer holds the caller, dials the human, briefs them, then bridges or moves them. Alternatively the AI bridges with its own INVITE and stays on, which costs more but keeps transcribing. Context rides in X- headers or the User-to-User (UUI) header. Larger payloads are either pushed into the contact center's own script (PolyAI calling the NICE CXone Signal API) or fetched by key when the desktop needs them (PolyAI's Handoff API). Card numbers must never reach the LLM, transcripts or handoff payloads. Collect them by keypad in a PCI-scoped component (Twilio `<Pay>`, Connect's encrypted Store customer input, an ASAPP payment session) and pass back only a token and the last four digits.

**Approval queues.** An action above the agent's authority, such as a refund over the cap, becomes an approval item in a specialist queue. It holds the proposed action, evidence, policy and an expiry. The agent tells the customer what happens next; the action runs idempotently only after approval; the customer is notified asynchronously; every step is logged on a case. Shipped examples: Fin's Ask for input, ASAPP's human-in-the-loop agent (HILA), Connect Resolutions, Copilot Studio multistage approvals. Durable waits such as Step Functions task tokens with heartbeat timeouts keep the agent from blocking. For money, timeouts should fail closed (my inference). Vendor defaults often fail open: ASAPP auto-accepts message approvals after 30 seconds, and Copilot Studio passes an AI stage that can't decide on to the next stage.

**Degraded modes.** When staff are saturated (dinner peaks) or off shift, give an honest EWT (Connect returns none when it isn't confident), offer a callback or asynchronous follow-up, widen the skill pool after a timeout, and credit customers for time already spent with the AI. When the LLM provider fails, use multi-vendor failover (Fin), LiveKit's fallback adapters or Pipecat's ServiceSwitcher failover, and route the flow's error branch straight to people or a deterministic IVR.

**After the handoff.** Agent assist keeps helping the human with suggested replies, knowledge, next-best actions and automatic summaries. Brynjolfsson, Li and Raymond (Quarterly Journal of Economics, 2025) found 14% more issues resolved per hour on average: 34% for novices, little change for experienced agents. Measure handoff quality by handoff rate, time to reach a person, resolution after handoff, repeat contacts and context fidelity.

**Vocabulary:** ACD (automatic call distributor), routing profile, proficiency, containment versus resolution, ACW (after-contact work), whisper, screen pop, REFER/INVITE/BYE, UUI, DTMF, PCI scope, HITL (human in the loop).

## Claims

C1. Amazon Connect Customer's agentic self-service hands a conversation back to the deterministic contact flow through "Return to Control" tools. The default SelfServiceOrchestrator agent ships with `Complete` and `Escalate`, and the flow routes on whichever one was called.
  - Details: You build an orchestrator AI agent by copying `SelfServiceOrchestrator` (default prompt `SelfServiceOrchestration`). It reasons over several steps and calls MCP tools without returning to the flow. Calling a Return to Control tool works like this: The AI conversation ends. The tool name and its inputs are stored as Amazon Lex session attributes. A Check contact attributes block (namespace Lex, Session attributes, key `Tool`) branches: `Complete` goes to Disconnect, and `Escalate` goes to Set working queue and then Transfer to queue. Agent replies must be wrapped in `<message>` tags or customers see nothing. In the older "legacy" self-service, control returned to the flow whenever any custom tool was selected.
  - Source: Use agentic self-service, AWS (Amazon Connect Customer Administrator Guide), undated (MCP support dated 30 Nov 2025 in the document history), https://docs.aws.amazon.com/connect/latest/adminguide/agentic-self-service.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: full page text read on 16 Nov 2026.
  - Verified: confirmed (every name, block setting and branch matches the page; the 30 Nov 2025 date is the "Connect Model Context Protocol support" entry in https://docs.aws.amazon.com/connect/latest/adminguide/doc-history.html).

C2. Connect's documentation shows how to replace the default Escalate tool with one whose JSON input schema forces a structured handoff package. The flow then copies the fields into contact attributes and can show them to the human agent on accept.
  - Details: The example schema fields are all required: `customerIntent`: string. `sentiment`: enum of positive, neutral, frustrated. `escalationSummary`: string, maxLength 500, covering what the customer asked for, what was attempted and why escalation is needed. `escalationReason`: enum of complex_request, technical_issue, customer_frustration, policy_exception, out_of_scope, other. A Set contact attributes block copies the fields from the Lex session attributes. An optional Set event flow block with the event "Default flow for agent UI" shows the summary, reason and sentiment when the agent accepts. The suggested escalation instructions list five triggers: the request needs specialized expertise; several tools fail or return errors repeatedly; the customer is frustrated or asks for a human; the request needs complex coordination across several services; the agent can't help with the tools it has.
  - Source: Use agentic self-service, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/agentic-self-service.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: schema read on the page.
  - Verified: corrected: the schema is exact, but the original listed "out-of-scope requests" as a suggested trigger; the page's five triggers are the ones now listed (the closest to out-of-scope is "can't help with the available tools"). The Set event flow step is marked optional.

C3. Connect AI agents reach back-end systems through MCP tools that have a hard 30-second limit per invocation. The same security profiles that govern human agents decide which tools an AI agent may use.
  - Details: Tool types: out-of-the-box tools (for example, update contact attributes or retrieve case information); flow modules converted into MCP tools; third-party MCP servers registered through an Amazon Bedrock AgentCore Gateway. Governance: per-tool instructions, input-value overrides and output filtering. Timeout: a tool call that runs past 30 seconds fails. Inference: a slow refund call should return a pending status and finish asynchronously.
  - Source: Enable AI agents to retrieve information and complete actions with MCP tools, AWS, undated (feature dated 30 Nov 2025 in the document history), https://docs.aws.amazon.com/connect/latest/adminguide/ai-agent-mcp-tools.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page text read.
  - Verified: confirmed (the page says a call past 30 seconds times out and doesn't complete; the async-refund point remains the researcher's inference).

C4. Connect's routing criteria express skill and language requirements as ordered routing steps that expire and relax. An escalated contact can therefore wait briefly for a best-matched agent and then fall back to a wider pool.
  - Details: A requirement is a predefined attribute, a value and a proficiency level from 1 to 5 (operator `>=` or a range), for example Language:English >= 4. A step allows up to 8 attributes joined by AND and up to 3 OR groups. OR and NOT are only available when the criteria are set dynamically from Lambda. Every step except the last must have `Expiry.DurationInSeconds`. When all steps expire, the contact goes to the longest-available agent whose routing profile includes the queue. A step can target up to 10 preferred agents, such as the last agent via Customer Profiles `$.Customer.CalculatedAttributes._last_agent_id`. Warnings in the docs: preferred-agent steps can breach queue SLAs, and very short expiries can compete with queue-based routing. Step statuses: Inactive, Active, Expired, Joined, Interrupted, Deactivated.
  - Source: Flow block in Connect Customer: Set routing criteria, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/set-routing-criteria.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: page text read, including the Lambda JSON examples.
  - Verified: confirmed (also: a step without an expiry never expires, and routing criteria don't apply if the contact is transferred into an agent queue).

C5. A Connect flow can move an escalated contact up the queue by raising its priority or by making it look older. This is one way to credit the time a customer already spent with the AI.
  - Details: The Change routing priority / age block offers two options: Set priority: the default for new contacts is 5; the range is 1 (highest) to 9223372036854775807. Adjust by time: adds or subtracts seconds or minutes from the contact's time in queue. Routing within a priority is first come, first served, so this changes the contact's position. For contacts already in queue, a change takes at least 60 seconds to apply. Set priority before Transfer to queue for an immediate effect. Using this to credit time spent with the AI is my design inference, not an AWS recommendation.
  - Source: Flow block in Connect Customer: Change routing priority / age, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/change-routing-priority.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: page text read.
  - Verified: confirmed.

C6. Connect's queued callbacks let customers hang up without losing their place in line. A callback in a separate queue keeps the original call's start time if that queue has the same routing-profile priority.
  - Details: Example settings: Initial delay 99 s; Maximum number of retries 2 (three attempts in all); Minimum time between attempts 10 min. Callbacks wait up to 7 days before automatic removal. A callback answered by voicemail counts as connected and is not retried. Callbacks count toward queue size limits. An optional callback creation flow can drop duplicates or already-resolved issues. Dial modes: agent-first (default) or customer-first. An agent whisper can brief the agent. Chat, task and email contacts, for example after hours, can request a voice callback.
  - Source: Set up queued callback by creating flows, queues, and routing profiles in Connect Customer, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/setup-queued-cb.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: page text read.
  - Verified: confirmed (the docs' example: a call that arrived at 10:00 and asked for a callback at 10:05 is ordered by 10:00; what happens when the queue is full is in A2).

C7. Connect gives flows a per-contact estimated wait time and queue position, and leaves the EWT empty when the prediction isn't confident. That makes honest wait messages possible.
  - Details: Get metrics block: near-real-time data with a 5-10 s delay. It returns queue EWT for a single channel and, with Get contact metrics turned on, `$.Metrics.Contact.EstimatedWaitTime` and `$.Metrics.Contact.PositionInQueue`. EWT, in seconds, is computed from queue position, the rate at which contacts connect or abandon, and a self-correcting factor. It is available at queue, routing-step and contact level, and is empty when confidence is low. The GetContactMetrics API (`POSITION_IN_QUEUE`, `ESTIMATED_WAIT_TIME`) arrived on 8 Aug 2025. Service level X = contacts removed from queue within X seconds ÷ contacts queued × 100, with X one of 15, 20, 25, 30, 45, 60, 90, 120, 180, 240, 300 or 600. Custom service levels can use minutes, hours or days.
  - Source: Flow block in Connect Customer: Get metrics, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/get-queue-metrics.html ; Metric definitions in Connect Customer, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/metrics-definitions.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: definitions extracted from the raw page text.
  - Verified: confirmed (contact-level EWT needs the next-generation Connect Customer instance; custom service levels max out at 7 days and 10 per report; position in queue counts only the active routing step; see A1 for what "removed from queue" includes).

C8. Connect's agent-to-agent (A2A) collaboration lets an external AI agent either work behind the scenes or take over the conversation. When it is done it hands back with FINISH (COMPLETE or ESCALATE), and the main Connect AI agent can then escalate through the flow.
  - Details: Protocol: the server implements A2A protocol v1.0 with Connect extensions, over wss:// or https://. Audio uses wss:// only, as 16-bit linear PCM, mono, at 8, 16 or 24 kHz. Context: INIT_SESSION carries the conversation so far, so the customer doesn't have to repeat their request. Custom contact attributes are not sent. Hand-back: an ESCALATE finish leads the main agent to its Escalate tool and the flow's Escalate path. Failure: a failed, cancelled or rejected task ends the collaboration and sends the contact to the flow's Error branch, where the admin configures a fallback. Reconnects: one per voice session. Tracing: TRACING_SPAN events are mandatory, or the endpoint is disabled. The documentation was reorganized on 6 Oct 2026.
  - Source: Build an external AI agent server, AWS, undated (document history entry 6 Oct 2026), https://docs.aws.amazon.com/connect/latest/adminguide/a2a-external-server.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: full page text read.
  - Verified: confirmed (FINISH exists only in talk-to-the-customer mode; after it, the main agent may also just continue or call another collaborator; reconnects happen only on voice over WebSocket, chat never reconnects; an audio-streaming external agent must be the only collaborator on its Connect AI agent).

C9. Amazon Connect "Resolutions", documented on 16 Nov 2026, turns a standard operating procedure into a Work plan that AI agents execute end to end. Approvals and exceptions go to human specialists as Tasks, and the Case is the audit record.
  - Details: Target work includes refund requests, disputes, fraud investigations, claims and loan applications. An AI assistant asks the author about exceptions, decision rules and approval thresholds, then generates Phases and Steps. Steps can extract data from emails and attachments, call business applications through flow modules (External tool block), email customers for missing information, and route approvals to a specialist queue. A published Work plan version is immutable; to change it you clone it. Each request becomes a Resolutions Case that records every action and decision. Task templates capture reviews, approvals, decisions and exceptions. An example edge case it prompts for: what to do if a customer hasn't replied after 2 days.
  - Source: Resolve operational work with Resolutions in Amazon Connect Customer; How Resolutions works, AWS, 16 Nov 2026 (document history), https://docs.aws.amazon.com/connect/latest/adminguide/resolutions.html and https://docs.aws.amazon.com/connect/latest/adminguide/resolutions-how-it-works.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: both pages read in full.
  - Verified: confirmed (the doc-history entry is dated 16 Nov 2026; the pages state no preview label or Region list; intake details are in A10).

C10. Connect Tasks, the unit Resolutions uses for human approvals, last up to 7 days by default and up to 90 days through a task template. Their service levels can be measured in hours or days.
  - Details: A task ends when an agent completes it, a flow disconnects it, it reaches the 7-day default, it hits the template's Expiry Duration In Minutes, or StopContact is called. Tasks are routed, prioritized and reported like calls. StartTaskContact links a task to an existing contact with `PreviousContactId` or `RelatedContactId` (not both). A Contact Expiry setting exists on the Create task block.
  - Source: The task channel in Connect Customer, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/tasks.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: page text read.
  - Verified: confirmed (sending both IDs returns an InvalidRequestException with status 400).

C11. Connect's agent assist (renamed from Amazon Q in Connect in August 2026) detects intent during live calls, chats, tasks and emails. It offers generative answers, suggested actions and article links, and it can also complete actions and summarize cases.
  - Details: It runs in the agent workspace or through an API, so it can be embedded in a CRM. It integrates with step-by-step guides and has customizable prompts, guardrails and AI agents. Dates from the document history: 30 Nov 2025: agentic assistance launched. 4 Aug 2026: renames, Amazon Q in Connect to agent assist and Contact Lens to conversational analytics. 12 Oct 2026: guides prefilled from the contact summary and extracted information. 13 Nov 2026: interactive cards and carousels in agent assist.
  - Source: Use Connect Customer agentic assistance, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/agentic-assistance.html ; Document history, AWS, entries 30 Nov 2025 to 16 Nov 2026, https://docs.aws.amazon.com/connect/latest/adminguide/doc-history.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: both pages read.
  - Verified: confirmed (the 4 Aug 2026 entry cites July 2026 naming guidance; the 12 Oct 2026 prefill uses the contact summary and information extracted by conversational analytics; see A7 for old names that persist in the API).

C12. Connect's generative post-contact summaries reach the agent during after-contact work, one per contact. A summary can be withheld when the guardrails trip on unredacted PII.
  - Details: Channels: voice, chat and email. Setup: Set recording and analytics behavior, then Generative AI capabilities, then Post-contact summary. Agents see a "Generating summary" banner during after-contact work. Supervisors see summaries on Contact details and Contact search. Summaries are also available through APIs and Kinesis. Failure ReasonCodes: `QUOTA_EXCEEDED`; `INSUFFICIENT_CONVERSATION_CONTENT` (needs at least one utterance from each side); `INVALID_ANALYSIS_CONFIGURATION`; `FAILED_SAFETY_GUIDELINES` (Bedrock refuses when unredacted PII is present); `INTERNAL_ERROR`. Granular redaction isn't supported; PII is replaced with [PII].
  - Source: View generative AI-powered post-contact summaries in Connect Customer, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/view-generative-ai-contact-summaries.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page text read.
  - Verified: confirmed (for chat, only text/plain and text/markdown messages count toward the one-message-per-side minimum).

C13. Connect's AI Agent performance dashboard defines a self-service "Handoff rate", plus goal-success, faithfulness and multi-agent "context fidelity" scores. Together they give a vendor vocabulary for measuring handoff quality.
  - Details: Handoff rate: the share of self-service contacts handled by AI agents that were marked as needing more support, from humans or otherwise. Goal success rate, Faithfulness and Completeness: scores from 0 to 1. Tool selection, tool parameter and tool use accuracy. AI agent selection accuracy. Context fidelity score: whether an agent passed accurate and complete context downstream. Thumbs-up and thumbs-down counts. Filters: Repeat caller and Lifetime value. Time range: from 15 minutes up to 3 months.
  - Source: AI Agent performance dashboard, AWS, undated (added 30 Nov 2025), https://docs.aws.amazon.com/connect/latest/adminguide/ai-agent-performance-dashboard.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: full page read.
  - Verified: confirmed (the default view is the last week; the Lifetime value and Repeat caller filters need the Customer segments - View permission).

C14. In Connect, the Store customer input block can capture DTMF input encrypted. AWS's sample flow puts the human agent on hold while the caller keys in card data.
  - Details: Block options: Encrypt entry; Maximum Digits; Timeout before first entry; Timeout in between each entry (default 5 s, range 1-20 s); a custom terminating keypress of up to 5 characters; Disable cancel key. The block is voice only; other channels take the Error branch. Sample flow: conference the agent and customer, play a prompt, put the agent on hold with Hold customer or agent, store the input encrypted with a key uploaded as .pem, then Conference All. AWS recommends encryption rather than hold-only for production. Outbound voice support for these blocks was added on 2 Oct 2025.
  - Source: Flow block in Connect Customer: Store customer input, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/store-customer-input.html ; Sample secure customer data entry input in a call with a contact center agent, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/sample-secure-input-with-agent.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: both pages read.
  - Verified: confirmed (the terminating keypress may use #, * and 0-9; using * requires Disable cancel key; a call with no input takes the Success branch with the value `Timeout`).

C15. In Zendesk messaging, a bot hands a conversation to human agents by calling the switchboard's passControl action. The Agent Workspace then creates an assignable ticket with recent history and any metadata supplied.
  - Details: Control: one switchboard integration is active per conversation and the others are on standby. `passControl` targets "next" or an integration's id, name or integrationType (for example `zd-agentWorkspace`) and is the recommended action. Zendesk doesn't use `offerControl` and `acceptControl`, and an offer to `zd:agentWorkspace` is never accepted. `releaseControl` clears control. Metadata keys: `dataCapture.ticketField.<id>` (first escalation only), `dataCapture.systemField.<name>` (priority, organization_id, group_id, assignee_id, tags, brand_id, requester.name, requester.email; requester.name is processed only on the user's first escalated conversation and requester.email may not always be processed), `first_message_id` (where history injection starts) and `origin_source_type`. `nextSwitchboardIntegrationId` defines the "next" target. Integration-scoped credentials make "next" calls idempotent; with app-scoped credentials repeated calls can pass control several times. A "next" call from an integration that isn't in control returns 400 `switchboard_invalid_action_not_in_control`.
  - Source: Switchboard (Zendesk messaging platform developer documentation), Zendesk, undated, https://developer.zendesk.com/documentation/conversations/messaging-platform/programmable-conversations/switchboard/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: page read.
  - Verified: corrected: the systemField list was incomplete (organization_id, assignee_id and brand_id added, with the requester-field caveats); the app-scoped and 400-error behaviour were added from the same page.

C16. Zendesk doesn't apply SLAs, omnichannel routing, skills, ticket assignment, or ticket triggers and automations to an AI agent ticket until a human takes it over or it is escalated; messaging triggers still run. Voice AI agent tickets have no pass or release control at all.
  - Details: AI agent tickets come from AI agents, legacy AI agents, third-party bots or default messaging responses. On escalation the ticket becomes a regular ticket: status changes from Open to New, messaging history is backfilled, and passControl metadata is mapped. Admins, or agents in custom roles with permission, can take over at any time. Voice: the ticket is created when the call connects, always becomes a regular ticket after the AI agent finishes, and is never auto-resolved. The only automation that acts on AI agent tickets closes them 4 days after they are solved. Inference: platform SLA clocks start at escalation, so you must measure time to a human from first contact yourself.
  - Source: Understanding AI agent tickets for AI agent–only conversations (Zendesk Help Center article 9204149016346), Zendesk, undated, https://support.zendesk.com/hc/en-us/articles/9204149016346 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: corrected: the original said triggers don't apply; the article says messaging triggers do work on AI agent tickets, while ticket triggers and automations don't (except the 4-day close). Takeover rights and the article title were made exact.

C17. Zendesk omnichannel routing orders escalated work by age, SLA breach or priority, depending on plan, and matches skills with an optional timeout that lets tickets overflow. Zendesk Talk sends callers who reach the maximum queue wait to voicemail, or, with voicemail off, plays a greeting and ends the call; an overflow number applies when the queue is full.
  - Details: Ordering by plan: Suite Team takes the oldest first; Growth and up can choose oldest or soonest SLA breach; Professional and up can also choose highest priority, then oldest. Assignment: highest spare capacity or round robin. Messaging and calls need agents to be Online. Skills timeout overflows tickets to agents without the optional skills. Custom queues (Professional and up) use primary groups, then secondary fallback groups. Defaults: messaging reassignment 30 s; call offer time 30 s. Talk: maximum queue wait is 1-20 min (1-60 min on Enterprise); it is ignored after a call is transferred and takes precedence over call offering time. Callers can press 1 for voicemail (if voicemail is on). Maximum queue size sets how many callers wait, on hold or in the callback queue, before going to voicemail, or to an overflow number if one is configured and voicemail is off. Talk queue-size caps: 15 (Team) and 50 (Professional/Enterprise) without omnichannel routing; 750 and 1,500 with it.
  - Source: About omnichannel routing, Zendesk, undated, https://support.zendesk.com/hc/en-us/articles/4409149119514-About-omnichannel-routing ; Activating the voice channel and configuring general settings (Zendesk Help Center article 4408838035866), Zendesk, undated, https://support.zendesk.com/hc/en-us/articles/4408838035866 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: both pages read.
  - Verified: corrected: the original put the overflow number among the outcomes of the maximum queue wait; the article ties it to the maximum queue size. Added the transfer and precedence rules and the Talk article's title.

C18. With Twilio ConversationRelay, the AI application ends the session by sending an `end` message with optional `handoffData`. Twilio then calls the `<Connect>` action URL with `HandoffData`, and that handler routes the call to people.
  - Details: Message: `{"type":"end","handoffData":"..."}`. A JSON-encoded string is recommended; Twilio's example carries a reasonCode and a reason. The action callback carries `HandoffData`, `SessionStatus` (for example ended, failed or completed), `SessionDuration`, `CallSid`, `SessionId`, and on failure `ErrorCode` (for example 39001, a WebSocket failure). Twilio says not to put PCI data in handoffData, welcomeGreeting, hints or `<Parameter>`, and not to use turnDetection in PCI or HIPAA workflows. Other messages: inbound `interrupt` (utteranceUntilInterrupt, durationUntilInterruptMs), inbound `dtmf` (with `dtmfDetection="true"`), outbound `sendDigits`. Errors: invalid messages return error 64107; the connection closes after 10 consecutive invalid messages. Defaults: ttsProvider ElevenLabs; transcriptionProvider Deepgram (Google for accounts that used the service before 12 Sep 2025).
  - Source: ConversationRelay WebSocket messages, Twilio, undated, https://www.twilio.com/docs/voice/conversationrelay/websocket-messages ; TwiML Voice: <ConversationRelay>, Twilio, page modified 13 Nov 2026, https://www.twilio.com/docs/voice/twiml/connect/conversationrelay [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: both reference pages read. A Twilio-authored Flex handoff tutorial was not found.
  - Verified: confirmed (SessionStatus values and error 39001 appear only in example payloads, not a code table; the WebSocket page's error-handling section also describes the 10-message closure as status 1007 with error 64105, which it doesn't reconcile with the 64107 row; turn detection is described as neither PCI compliant nor HIPAA eligible; dateModified 2026-11-13).

C19. On Twilio the human side is TaskRouter. `<Enqueue workflowSid>` creates a task whose JSON attributes drive skill and language matching, and its targets cascade on timeout. `<Enqueue>`'s waitUrl request carries queue-position and wait fields, but Twilio doesn't say whether they're populated for TaskRouter-managed queues.
  - Details: TwiML: `<Enqueue workflowSid="WW..."><Task>{json}</Task></Enqueue>`. Workflow structure: `task_routing.filters[]`, each with an `expression` on task attributes and `targets[]` with `queue`, `priority`, `timeout` (seconds) and an `expression` such as `task.required_language IN worker.spoken_languages`; plus a `default_filter`. Evaluation: the first matching filter wins. On timeout the task moves to the next target, which can change queue or priority. With no targets left, the task is canceled. waitUrl requests receive `QueuePosition`, `QueueSid`, `QueueTime` (this caller's wait so far), `AvgQueueTime` (the average time current callers have been waiting, not a forecast), `CurrentQueueSize` and `MaxQueueSize`. The default maximum queue length is 1000 and can be changed through the REST API. Twilio's TaskRouter TwiML guide uses waitUrl with workflowSid for custom hold music, and warns that TaskRouter creates its voice queues internally and that changing them through the REST API can cause unpredictable results.
  - Source: TwiML Voice: <Enqueue>, Twilio, undated, https://www.twilio.com/docs/voice/twiml/enqueue ; TaskRouter workflow configuration, Twilio, undated, https://www.twilio.com/docs/taskrouter/workflow-configuration [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: both pages read.
  - Verified: corrected: AvgQueueTime is an average of current callers' waits, not a "typical wait"; QueueSid was missing; neither the Enqueue page nor the TaskRouter TwiML guide (https://www.twilio.com/docs/taskrouter/twiml-queue-calls) says position fields are meaningful under TaskRouter, so the original's "can tell callers their position" was softened.

C20. Twilio's `<Pay>` verb captures card or ACH data by keypad only and returns a token or confirmation, so the AI application never handles card digits.
  - Details: Input: `input` is DTMF only. Modes: charge (`chargeAmount` > 0) or tokenize (0 or omitted; `tokenType` one-time, reusable, or payment-method for Stripe). Redaction: digits are removed from logs; SecurityCode is fully redacted and the card number is shown as the last 4 only. Results: the action callback returns PaymentToken, ProfileId or PaymentConfirmationCode. Pressing `*` ends the session. Connectors include Base Commerce, Braintree, CardConnect, Chase Paymentech, Generic Pay Connector and Shuttle (regional list), plus ACI and Stripe. The page says nothing about ConversationRelay. Pausing the relay, running `<Pay>` and reconnecting is my inference.
  - Source: TwiML Voice: <Pay>, Twilio, undated, https://www.twilio.com/docs/voice/twiml/pay [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: page read.
  - Verified: confirmed (reusable is the default tokenType; expiry date and postal code aren't redacted; for ACH all but the last two account digits are redacted).

C21. Intercom Fin separates escalation guidance (natural-language instructions about when to escalate or offer it) from escalation rules (conditions on attributes). Either can "Hand over" to the team or "Ask for input" from a teammate while Fin keeps the conversation.
  - Details: Guidance lives under Train > Escalations, with up to 100 active items; one item applies per reply. Rules use Fin attributes such as Sentiment and Issue Type, plus customer, company, conversation, ticket and custom attributes. Neither can pick a teammate or inbox; workflow Branches on the Escalation condition do the assignment, for example to a team inbox. By default Fin posts a short handoff message; if that is disabled, Fin sends nothing. Rules created before 20 Oct 2026 apply to Fin Voice only if Voice is added to the Channel condition. Fin automatically hands off on high-risk content, such as self-harm, harm involving minors, jailbreak attempts, and high-risk medical, legal or financial advice, when handing off is the safest option for the customer. Fin Procedures (presented as the evolution of Fin Tasks, with a migration guide) end on escalation and route to a team or workflow. Their Python code steps can enforce strict eligibility rules.
  - Source: Manage Fin AI Agent's escalation guidance and rules; Fin AI Agent explained; Fin Procedures explained, Intercom, undated, https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules , https://www.intercom.com/help/en/articles/7120684-fin-ai-agent-explained , https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: all three pages read.
  - Verified: corrected: the high-risk handoff is conditional ("when that is the safest option"), and it comes from the Fin AI Agent explained page; Procedures are described as an evolution of Tasks rather than an explicit replacement. New rules with no channel selected apply to all channels, including Voice.

C22. Fin's "Ask for input" is a published human-in-the-loop approval queue. Fin drafts a reply, holds it, and asks a teammate, with configurable threshold, priority, review cycle and timeout.
  - Details: Threshold: how confident Fin must be before asking; the highest setting means always ask. Teammate to ask: a teammate, a team or All teammates (the default). Priority (None, Low, Medium, High or Urgent) orders the "Needs teammate input" queue. Review cycle: send right after the teammate answers, or show the teammate a new draft to approve. Timeout, set in hours and minutes: wait indefinitely, continue the conversation, or hand off to a default assignee, workflow, team or teammate. Approved replies show a "Reviewed by" label with the teammate's first name in the web Messenger (including phone browsers) and a footer note in email, but not yet in the iOS or Android in-app Messenger. A teammate takeover is reported as escalated ("Teammate took over") and is not billed as a resolution. Availability: email and chat (beta); not in AU workspaces.
  - Source: Manage Fin AI Agent's escalation guidance and rules, Intercom, undated, https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: corrected: the timeout option is "Continue the conversation", not "continue with the latest draft"; added the priority levels, the default teammate setting and where the "Reviewed by" label doesn't yet appear.

C23. Fin Voice escalations can transfer to a team, forward to a number, offer a callback or hand over to a phone workflow, with separate settings inside and outside office hours. The human sees Fin's AI summary while the call rings.
  - Details: Options: End the call; Transfer to teammate (optional voicemail fallback); Offer a callback; Stay on the call; Handover to workflow (Fin passes context to a reusable phone workflow; with category detection you branch on the category there); Forward the call (for third-party telephony). Telephony: native Intercom Phone; call forwarding from Amazon Connect, Talkdesk, CXone, Aircall, Dialpad, Twilio Flex, Zoom Phone, Genesys, Five9 and others; SIP deployments, with vendor-specific availability, enabled by the account team. Context: the AI summary appears on the ringing modal; the Inbox holds the transcript, recording, AI summary and call outcome; with AI Inbox Translation, the teammate sees the summary in their own language. Limits: calls are capped at 29.5 minutes; Intercom suggests starting the rollout at 5-10% of calls. Metrics cover calls from 11 Jun 2025: Resolution rate = Assumed + Confirmed; Deflection % = 100 − Routed to team.
  - Source: Deploy Fin Voice (Intercom Help article 10697275), Intercom, undated, https://www.intercom.com/help/en/articles/10697275-fin-voice-coming-soon [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read; the URL slug is older than its content.
  - Verified: corrected: AI Inbox Translation is described for the AI summary, not a "handover note"; the article's title is "Deploy Fin Voice"; SIP support is vendor-specific rather than "by arrangement".

C24. Intercom runs every Fin model across several vendors and regions, with automatic failover and fallback to a different model. The motivation: an AI outage would push a large share of conversations onto human teams at once.
  - Details: Vendors: Anthropic models via AWS Bedrock, GCP Vertex or Anthropic itself; OpenAI models via Azure or OpenAI. Routing: routes are set per model, environment and region. Latency-based routing saves several seconds per request, and traffic can be split by percentage. Incident: on 10 Jun 2025, during an OpenAI outage, traffic moved to Anthropic models. Capacity: dedicated capacity pools and headroom for 2-3× normal Fin traffic. Company-reported: a monthly uptime target of 99.8%; Fin resolves up to 70% of conversations. The post doesn't describe what customers see during an outage or how they fall back to humans.
  - Source: Fin: Running a Reliable Service over Unreliable Parts, Intercom (fin.ai research), 8 Aug 2025, https://fin.ai/research/fin-running-a-reliable-service-over-unreliable-parts [type: company-blog]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: post read.
  - Verified: confirmed (the post says the fastest route "can mean" several seconds per request and gives no split percentages; its stated worry is that an outage can overwhelm customers' support teams; the 99.8% target is backed by an SLA; lower-priority workloads can't borrow Fin's capacity pool).

C25. In Google's Dialogflow CX, a "Live agent handoff" response is only a signal with free-form metadata. Dialogflow marks the conversation for measurement, and the integration or contact-center software performs the actual transfer.
  - Details: Semantics: no schema is imposed, and session state doesn't change. "Conversation success" metadata works the same way, for measurement only. "Telephony call transfer" works only with the Dialogflow CX Phone Gateway; some telephony integrations let you name a US number, and agent handling is suspended after the transfer. Google now places these products inside "Gemini Enterprise for CX", whose overview lists five components: CX Agent Studio, Agent Assist, Customer Experience Insights, Commerce agents and AI Commerce Search. The CX Agent Studio page says it is built on the Agent Development Kit and represents the evolution of Dialogflow CX, and it files Dialogflow CX/ES under "Legacy conversational agents".
  - Source: Fulfillment (Dialogflow CX documentation), Google Cloud, undated, https://docs.cloud.google.com/dialogflow/cx/docs/concept/fulfillment ; CX Agent Studio overview, undated, https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio.md.txt ; Gemini Enterprise for CX, undated, https://docs.cloud.google.com/gemini-enterprise-cx [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: pages read. CX Agent Studio's own handoff mechanism was not found.
  - Verified: corrected: the US-number limit applies to "some telephony integrations", not all transfers; the ADK, "evolution" and legacy statements come from the CX Agent Studio page (the Gemini Enterprise for CX overview doesn't mention Dialogflow), and the overview's component list was added.

C26. Google Agent Assist models one conversation moving from a virtual agent to a human. Participants have the roles END_USER, AUTOMATED_AGENT and HUMAN_AGENT, and the documented stages are connection, virtual agent, handoff, Agent Assist and termination.
  - Details: Conversations are created from a conversation profile, which sets the suggestions and can include a virtual agent. Listed features: Smart Reply, generative knowledge assist, summarization, live translation, a bidirectional streaming API, Pub/Sub notifications and a "Hand off a conversation" feature. The handoff and summarization pages returned HTTP 404, so the API mechanics and when summaries are generated are not verified.
  - Source: Agent Assist basics, Google Cloud, undated, https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/basics ; Agent Assist how-to index, undated, https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/how-to.md.txt [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: basics page read; feature pages 404.
  - Verified: confirmed (roles and stages are on the basics page; "Bidirectional API", "Enable Cloud Pub/Sub notifications" and "Hand off a conversation" are on the how-to index; Smart Reply, generative knowledge assist, summarization and live translation come from https://docs.cloud.google.com/gemini-enterprise-cx; the handoff page, https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/handoff, still returned 404 on 16 Nov 2026 in HTML and .md.txt form).

C27. Salesforce made Agentforce Contact Center generally available on 10 Mar 2026. It is an add-on for Agentforce Service customers in the US and Canada that unifies native voice, digital channels, CRM data and AI agents. The announcement says routing rules stay consistent for AI and human teams, and its image caption shows a visual "Route Work" flow builder.
  - Details: The announcement says the human gets the full transcript and customer history on escalation. Telephony partners remain available through AppExchange. Early adopters are named, but no metrics are given; outcomes such as higher first-touch resolution are framed as goals. The product page claims customers needn't repeat themselves, which is marketing. It also lists real-time supervisor tools (agent status, queues, skills), automatic QA over all human and AI interactions, and a Contact Center Voice add-on (Max Edition only). List prices on the product page, in USD per user per month and subject to change: Contact Center $125, Contact Center Plus $250, Contact Center Voice $75, Workforce Management $50, Quality Management $50. The Omni-Channel and escalation-flow mechanics could not be verified, because Salesforce's help and developer docs blocked the fetch.
  - Source: Introducing the Agentic Contact Center: AI, Channels, CRM All in One, Salesforce, 10 Mar 2026, https://www.salesforce.com/news/stories/agentforce-contact-center-announcement/ ; Agentforce Contact Center product page, Salesforce, undated, https://www.salesforce.com/service/contact-center/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: announcement and product page read; product docs inaccessible.
  - Verified: corrected: the original called "Route Work" one builder for both AI and human routing; the article names it only in an image caption, and the body says only that routing rules stay consistent across AI and human teams. Pricing was added from the product page.

C28. PolyAI's documented Genesys Cloud integration returns a call to Genesys with context through a SIP REFER. The Refer-To URI carries a hex-encoded User-to-User value, after the Genesys conversation ID arrived in the inbound INVITE.
  - Details: Trunk: BYOC Cloud (BYOC Premises needs the generic SIP path), SIP over TLS on port 5061 with SRTP. Inbound headers: `x-inin-cnv` (the Genesys conversation ID) and `X-User-to-User` (format `{data};encoding=ascii`), read from `conv.sip_headers`. On the Genesys trunk, enable UUI passthrough with protocol `X-User-to-User` and encoding `Ascii`. Handback: `Refer-To: <sip:{route}@{ip}?User-to-User={pd}{data}%3Bencoding%3Dhex>`, where `{pd}` is a two-digit hex protocol discriminator and `{data}` is hex-encoded. For a screen pop, Genesys can fetch the saved handoff data from PolyAI's Handoff API, using an API key created in Agent Studio. Genesys's own Architect documentation was not readable.
  - Source: Genesys (PolyAI integration docs), PolyAI, undated, https://docs.poly.ai/integrations/voice/sip/genesys.md [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: page read; it is primary for PolyAI's integration and secondary for Genesys behavior.
  - Verified: corrected: the page doesn't call the Handoff API screen pop "richer"; it is simply the documented screen-pop path. Inbound header format and the BYOC Premises caveat were added.

C29. ASAPP's Genesys AudioConnector integration keeps the call inside Genesys Cloud. It returns a disposition that the Architect flow routes on: "system" (task finished) or "agent" (send to a human queue), with bounded retries and a fallback queue on failure.
  - Details: Setup: an Audio Connector module (Bot group) with a Connector ID and session variables (`customerId`, `taskName`; any others pass as input variables). Outcomes: Success or Failure, plus `ASAPP_Disposition` = `system` (with output variables from the system transfer function) or `agent`. A Success with no disposition is an error: retry 1-2 times, then send to a human. Failure goes to an alternate queue or a non-ASAPP flow.
  - Source: Genesys AudioConnector for GenerativeAgent, ASAPP, undated, https://docs.asapp.com/generativeagent/integrate/genesys-audiohook.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: confirmed (the Connector ID is optional but recommended for versioning; the fallback is "normally" a human agent queue; the page contradicts itself on whether to retry a Failure, so confirm with ASAPP before building).

C30. Genesys Agent Copilot provides real-time intent detection with next-best actions, knowledge highlighting and checklists. After the call it produces summaries (reason and resolution) and suggested wrap-up codes, with summaries configurable in AI Studio and token-based metering.
  - Details: Real-time: intent, next best actions, answer highlighting, knowledge-article segment filtering, agent checklists, intent health monitoring. Post-call: summaries, wrap-up code suggestions, email generation. Setup requires licensing, permissions, NLU, rules and queue configuration. The page doesn't list channels or languages.
  - Source: About Genesys Agent Copilot, Genesys, undated (2026 copyright), https://help.genesys.cloud/articles/about-genesys-agent-copilot/ [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: read through a summarizing fetch; other Genesys help pages rendered empty.
  - Verified: confirmed (re-read on 16 Nov 2026; the page has an FAQ on why summaries fail to generate, and points to separate FAQs for channels and languages).

C31. PolyAI's documented NICE CXone integration returns a call to CXone by calling the CXone Signal API with a JSON handoff object in parameter p1. The parent Studio script parses it and routes the caller to a queue (or hangs up).
  - Details: Trunk: a shared DEVone SIP trunk that PolyAI already holds with NICE, on which NICE allocates pseudo numbers. Call path: a parent inbound Studio script runs a Spawn action (passing the dialed number); the child script dials a PolyAI pseudo number. Calls must arrive at the parent. PolyAI reads the CXone contact ID from SIP headers: `X-InContact-ContactId` for the child, `X-inc-master-id` for the parent. Handback: PolyAI calls the Signal API (parameters p1-p9; only p1 is used by default) with keys such as `PolyHandoffReason`, `PolySummary` and `PolyHandoffDestination`. The parent script reads p1 as JSON and branches on its fields. The Handoff API supplies screen-pop data that doesn't fit in the Signal parameters. Handback needs the CXone access key ID and secret plus the NICE client ID and secret (all four or none).
  - Source: NICE CXone (PolyAI integration docs), PolyAI, undated, https://docs.poly.ai/integrations/voice/sip/NICECXone.md [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: page read; CXone's own help site was not fetchable.
  - Verified: corrected: the routing description says queue or hangup; "skill" appears only in the page's AI-assistant prompt section, so "queue or skill" was narrowed.

C32. Cognigy's (NiCE) "Handover to Agent" node sends a chat to a contact-center provider. The customer gets an acceptance message, which can be resent if they write while waiting in the queue, and a cancel intent or button. The human returns control with a `/bot` command.
  - Details: Providers on the node page: Live Agent, Salesforce, Salesforce Enhanced Chat, NiCE CXone, Genesys Cloud Open Messaging or Genesys Cloud Guest Chat, 8x8 and RingCentral Engage. The overview page lists ten providers, adding storm and Chatwoot, and describes the NiCE CXone provider as covering environments integrated at the platform level or not. Settings: Handover acceptance message; Repeat handover acceptance message; Cancel intent and Cancel button label; Flow continuation on resolve (Next node, the default, or Current agent inject entrypoint); Send resolve event to agent (on by default); Send queue event and Send active event. The Handover Status token (`completed`, `cancelled`, `error`) lets the flow branch on the outcome; an error carries a reason (`unsupported` or `error`) and a message.
  - Source: Handover to Human Agent node; Handover Providers Overview, Cognigy (NiCE), undated, https://docs.cognigy.com/ai/build/node-reference/service/handover-to-agent/ and https://docs.cognigy.com/ai/escalate/handover-reference/overview [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: both pages read.
  - Verified: corrected: the repeat is triggered when the user writes while queued, not on a timer; the node page lists one "NiCE CXone" provider rather than separate Integrated and Non-integrated entries.

C33. Cognigy's voice Transfer node offers Refer, which forwards the existing call, or Dial, which places a new outbound leg with a timeout, answering-machine detection and post-transfer transcription. It can also put a copilot context key into the User-to-User header for Genesys.
  - Details: Common settings: Reason (logged), Target (E.164 or SIP URI), Transfer SIP Headers as JSON (for example X-Request-ID). Dial settings: Caller ID; Dial Music; duration limit (default 600 s); Timeout (default 60 s, after which the flow gets a `NO_ANSWER` event); Media Path (Full, Partial (default) or No Media); answering-machine detection with redirect. Transcribe settings send interim and final transcripts of the caller, the callee or both to a webhook. Enable Copilot builds a UUIValue and sends it in the header named by Copilot Headers Key (`User-to-User` for Genesys). A 487 response means the callee didn't answer within the Timeout.
  - Source: Transfer node (Voice Gateway), Cognigy (NiCE), undated, https://docs.cognigy.com/ai/build/node-reference/voice/voice-gateway/transfer/ [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: page read.
  - Verified: confirmed (No Media sends audio directly between the caller's SBC and the far end, which the page suggests for keeping card data out of recordings; Enable Copilot needs a configured Voice Copilot endpoint).

C34. In SIP, a basic (blind) transfer is a REFER after which the transferor can hang up. An attended (consultative) transfer calls the target first and then completes with a REFER whose Refer-To URI carries a Replaces header pointing at the consultation call.
  - Details: Roles: Transferor, Transferee and Transfer Target. REFER asks the transferee to INVITE the target. A successful REFER doesn't end the original session, so a BYE is needed; keeping the session open allows recovery if the target is unreachable. Replaces identifies an existing dialog by Call-ID and tags. Target-Dialog (RFC 4538) helps match a REFER to its dialog. Status: Best Current Practice (BCP 149).
  - Source: Session Initiation Protocol (SIP) Call Control - Transfer (RFC 5589), IETF, June 2009, https://www.rfc-editor.org/rfc/rfc5589 [type: spec]
  - Confidence: high. Volatile: no. Relevance: core. Verification: RFC read.
  - Verified: confirmed (the tags are the To-tag and From-tag, per RFC 3891).

C35. The SIP User-to-User header (RFC 7433) is the standard way to carry contact-center context, such as a case key, across calls and transfers. SIP treats it as opaque; it is hex-encoded and should stay small.
  - Details: Parameters: purpose, content and encoding; hex is the only defined encoding. Placement: it can go inside Contact or Refer-To URIs. For an attended transfer, the UUI goes in the triggered INVITE. Size: elements of at least 129 octets are easy to carry; large values are discouraged. Receivers ignore packages or encodings they don't understand. Security: the RFC describes end-to-end protection, no protection, and trusted-domain models, and warns UUI can be a covert channel. Status: Proposed Standard.
  - Source: A Mechanism for Transporting User-to-User Call Control Information in SIP (RFC 7433), IETF, January 2015, https://www.rfc-editor.org/rfc/rfc7433 [type: spec]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: RFC read.
  - Verified: confirmed (Contact is used for redirection and Refer-To for referral; with no purpose parameter the ISDN UUI package applies; the RFC sets no fixed size limit and leaves limits to each package).

C36. LiveKit's cold transfer is a SIP REFER issued through TransferSIPParticipant. After a successful transfer LiveKit can't see the call, so a voicemail, IVR or conference answering still counts as success.
  - Details: API: `TransferSIPParticipant` (Python `transfer_sip_participant`, Node `transferSipParticipant`, CLI `lk sip participant transfer`). Parameters: room, participant identity, `transfer_to` (a tel: or sip: URI), `play_dialtone` and `ringing_timeout` (default 30 s). Set `media_timeout` above the ringing timeout if long rings are expected. The call must already be answered, or the transfer fails with `failed_precondition`. Trunk requirements: on Twilio, enable call transfer and PSTN transfer; Plivo supports it by default with a special URI format; Telnyx needs "Confirm blind transfer" for status updates. Caller ID is set on the trunk, not per transfer. Failure reasons: STR_REJECTED, STR_RINGING_TIMEOUT, STR_CALL_ENDED, STR_SUBSCRIPTION_TERMINATED, STR_UNSPECIFIED. The transfer closes the caller's LiveKit session.
  - Source: Cold transfer (LiveKit SIP docs), LiveKit, undated, https://docs.livekit.io/sip/transfer-cold/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: confirmed (Plivo's URI form is `sip:<number>@<trunk-id>.zt.plivo.com`; the page presents Telnyx's setting as an example option for status updates rather than a hard requirement; the media-timeout trap is in A5).

C37. LiveKit's warm transfer holds the caller and dials the human into a private consultation room, where a second agent briefs them from the chat history. It then moves the human into the caller's room and lets the AI leave. A prebuilt WarmTransferTask (Python, beta) packages this flow.
  - Details: WarmTransferTask parameters: `sip_call_to`; `sip_connection` (SIPOutboundConfig) or `sip_trunk_id`; `chat_ctx`; `dtmf` (extension digits); `ringing_timeout`. There is no Node version yet. Manual version, step by step: (1) Silence the caller's session with `set_audio_enabled(False)` and optionally play hold music. (2) Create a consultation room. (3) Dial the human with `CreateSIPParticipant` and `wait_until_answered=True`. (4) A TransferAgent formats the history as Customer and Assistant lines and summarizes it for the human. (5) `MoveParticipant` brings the human into the caller's room. Release 1.8.9 fixed turn_handling in warm transfers.
  - Source: Warm transfer (LiveKit SIP docs), LiveKit, undated, https://docs.livekit.io/sip/transfer-warm/ ; Releases, LiveKit, 2026, https://github.com/livekit/agents/releases [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: confirmed (both input and output audio are disabled on hold; the TransferAgent's copy drops empty messages, instructions and function calls; 1.8.9 is dated 24 Oct 2026 on https://pypi.org/project/livekit-agents/#history, PR #7847).

C38. Pipecat documents call transfers for SIP and for Daily PSTN (phone calls carried through Daily's WebRTC transport), not for its plain WebSocket telephony serializers. Its warm-transfer example keeps the bot in the room bridging caller and specialist, unlike LiveKit's.
  - Details: The overview says the WebSocket connections (Twilio, Telnyx, Plivo and Exotel) lack advanced call-center features such as transfers or reconnects; SIP gives full call control including transfers. Daily PSTN cold transfer: push a non-interruptible `TTSSpeakFrame`, then `DailySIPTransferFrame(settings={"toEndPoint": ...})`; the bot then exits (the example queues `EndFrame()`). Daily PSTN warm transfer, step by step: (1) The LLM calls `initiate_warm_transfer` with a target and a summary. (2) The bot plays hold music (`MixerEnableFrame` on a SoundfileMixer) and gates the caller's audio (`CustomerHoldFrame`). (3) It calls `start_dialout`. (4) On `on_dialout_answered` it briefs the specialist, then releases the hold and bridges everyone. A `TransferCoordinator` FrameProcessor runs the transfer as a state machine; the bot ends with `EndWorkerFrame`.
  - Source: Telephony overview, Pipecat, undated, https://docs.pipecat.ai/guides/telephony/overview ; Daily PSTN, Pipecat, undated, https://docs.pipecat.ai/pipecat/telephony/daily-pstn.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: both pages read.
  - Verified: corrected: the overview names transfers for SIP and Daily PSTN; for generic WebRTC it says only "advanced, track-level control". The code for `initiate_warm_transfer` and `TransferCoordinator` lives in a linked example, not on the page.

C39. OpenAI's SIP call control for Realtime and GPT-Live sessions includes a refer endpoint. The target becomes the SIP Refer-To header, and OpenAI returns 200 OK once it has relayed the REFER to the SIP provider, which completes the transfer.
  - Details: Realtime: webhook `realtime.call.incoming`; `POST /v1/realtime/calls/{call_id}/accept|reject|refer|hangup`. Refer takes `target_uri` (tel: or sip:). Reject defaults to status 603 (for example, 486 means busy). Live API: webhook `live.transport.incoming` (`live.call.incoming` is deprecated); `POST /v1/live/sessions/{session_id}/accept|reject|refer|hangup`. Reject on the Live API needs a status from 300 to 699, and the first decision wins (`decision_already_made`). Outbound SIP calls start with `POST /v1/live/sessions` and `transport.type: sip`. A sideband connection attaches at `wss://api.openai.com/v1/live/sessions/{session_id}/attach`.
  - Source: Realtime API with SIP, OpenAI, undated, https://developers.openai.com/api/docs/guides/realtime-sip [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read through a summarizing fetch.
  - Verified: confirmed (re-read 16 Nov 2026; SIP calls on the Live webhook have `data.type: "sip"` and a `data.session_id`; handle both webhook names during migration; outbound calls also need an E.164 `transport.destination` and a `transport.trunk` object).

C40. PolyAI hands calls off in one of three ways: SIP REFER (the default; PolyAI drops off), SIP INVITE (PolyAI bridges and stays on; the only method with configurable encryption, and the one recommended when the pre-transfer message must be heard), or SIP BYE (the customer's session border controller takes over).
  - Details: Custom headers must start with `X-`. Values can use `$` variables such as `$caller_id`. `conv.call_handoff(sip_headers={...})` merges with the destination's headers, and the values passed in the call win. Each handoff logs a machine-readable reason (for example policy_violation) and a short utterance for QA; PolyAI presents these fields as the end of relying on LLM summaries alone. With REFER or BYE, PolyAI can't see whether the call was answered. There is no destination-side voicemail detection by default. Twilio locks the method to REFER.
  - Source: Handoff (PolyAI voice channel docs), PolyAI, undated, https://docs.poly.ai/voice-channel/handoffs.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: corrected: the page doesn't "recommend" structured fields over summaries; it says they remove reliance on LLM summaries alone. Header-precedence detail added.

C41. PolyAI's Handoff API lets the receiving contact center fetch the context the AI stored at handoff, for routing and screen pops. It is keyed by PolyAI's conversation ID or the customer's own shared ID.
  - Details: Call: `GET /v1/{account_id}/{project_id}/handoff_state` with `id` or `shared_id` (`shared_id` wins if both are given), authenticated with an `x-api-key` header. Base URLs are regional (US, UK, EUW). Response: `id`, `shared_id` and `data`, a free-form JSON object that can hold identifiers, reasons, routing hints, a summary and verification status. The fields are configured by PolyAI. If they aren't, the call returns 404 "conversation not found". Retention (TTL) is not documented.
  - Source: Handoff API introduction, PolyAI, undated, https://docs.poly.ai/api-reference/handoff/introduction.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: confirmed (base URLs are api.us-1, api.uk-1 and api.euw-1 under platform.polyai.app; keys are scoped to account, project and region; setup is not self-serve).

C42. ASAPP's voice agent returns calls with context in one of two ways: a SIP REFER whose Refer-To URI carries X-GA query parameters, or an INVITE in which ASAPP stays on the call to keep transcribing, at higher cost. All context is capped at 1,024 characters.
  - Details: Inbound headers: `X-GA-taskName`, `X-GA-extConversationId`, `X-GA-customerId`, `X-GA-iv-<name>`. Return parameters: `X-GA-extConId`; `X-GA-transfer` = AGENT or SYSTEM; `X-GA-rv-*` (reference variables); `X-GA-tv-*` (transfer variables). Cap: transfer variables are added first, then reference variables; anything past 1,024 characters is dropped. On a hang-up or internal error, no REFER or INVITE is sent. To resume, start a new transfer with the same `X-GA-extConversationId`.
  - Source: SIP Headers Transfer, ASAPP, undated, https://docs.asapp.com/generativeagent/integrate/sip-transfers-headers.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: confirmed (note the return name `X-GA-extConId` differs from the inbound `X-GA-extConversationId`; ASAPP says to agree INVITE's cost with its sales team first).

C43. ASAPP's voice payment collection captures card digits by keypad in a PCI-secure zone, outside the conversation. The LLM never sees card data; it gets only a masked summary (card brand and last four digits) to read back.
  - Details: The start connection sets amount, currency and fields; the AI never sets the amount. Collection runs a fixed loop through each field, with per-field retry limits and an inter-digit timeout. A cancel function ends the session. The success connection returns a masked outcome plus `transaction_id` or `token_id` (either may be null). The failure connection returns `failed_reason`. ASAPP isn't the payment processor. The docs advise always configuring failure handling: retry, transfer or a graceful exit.
  - Source: Voice Payment Collection, ASAPP, undated, https://docs.asapp.com/generativeagent/configuring/tasks-and-functions/start-payment-session.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: confirmed (the page says keypad entry without using the word DTMF; your provider and connection remain the system of record; the flow section also lists `last_error` on failure).

C44. LiveKit carries DTMF as RFC 4733 telephone-events and gives them to agents as room events. It provides a GetDtmfTask for collecting digits and an IVR-detection mode for navigating phone menus.
  - Details: Receive: `sip_dtmf_received` in Python (with `code` and `digit`); `RoomEvent.DtmfReceived` in Node. Send: `publish_dtmf(code, digit)`. `AgentSession(ivr_detection=True)` adds tools that detect IVRs and send tones. An answering-machine result of `machine-ivr` hands over to IVR navigation. GetDtmfTask accepts keypad or spoken digits. The page says nothing about PCI or keeping digits away from the LLM.
  - Source: DTMF (LiveKit SIP docs), LiveKit, undated, https://docs.livekit.io/sip/dtmf/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: confirmed (the page says DTMF travels over RTP as telephone-event/8000 and cites RFC 4733 for mapping * and #; the machine-ivr handoff is documented for Python).

C45. Pipecat's DTMFAggregator turns keypad presses into a finalized text transcription, such as "DTMF: 123#", that flows to the LLM. Digits are therefore not kept secret by default.
  - Details: Input: `InputDTMFFrame` (KeypadEntry ZERO-NINE, STAR, POUND). It flushes on the termination digit (default POUND), after an idle `timeout` (default 2.0 s), or on EndFrame. Output: a `TranscriptionFrame` with `prefix` "DTMF: " and `finalized=True`. The original frames still pass downstream. The page gives no guidance on sensitive data; the PCI implication is my inference.
  - Source: DTMFAggregator, Pipecat, undated, https://docs.pipecat.ai/api-reference/server/utilities/dtmf-aggregator.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: confirmed.

C46. The MCP specification (2026-07-28) forbids servers from asking for payment credentials, passwords or API keys through form-mode elicitation. They must use URL-mode elicitation, where the user completes the step outside the client and the data never passes through the client or the LLM.
  - Details: Modes: `form` (a flat JSON schema; the data is exposed to the client) and `url` (introduced in 2025-11-25). Responses: `accept`, `decline`, `cancel`. In URL mode, `accept` means consent, not completion. Clients must show the full URL and get consent, must not prefetch it, and must open it so the client and LLM can't inspect what the user types. Servers must bind each request to the user's identity and check that the same user completes the flow, to prevent phishing. In 2026-07-28, requests arrive inside an `InputRequiredResult`, and the client retries the original request with the responses (multi round-trip requests).
  - Source: Elicitation (Model Context Protocol specification, version 2026-07-28), Model Context Protocol, 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: full page text read.
  - Verified: confirmed (access tokens are also on the forbidden list; clients declare `elicitation` under `_meta.io.modelcontextprotocol/clientCapabilities` on each request; the server learns completion from the echoed `requestState` on the retry; further URL rules are in A4).

C47. ASAPP's human-in-the-loop agent (HILA) keeps the customer talking with the AI while a human answers the AI's question or approval request. The request arrives as a ticket in a dedicated HILA queue inside the existing agent desk.
  - Details: Triggers, set in the task instructions: an action that needs approval, no API to fetch the information, no knowledge-base content, or insufficient permissions for the AI to act alone. HILAs never talk to the customer directly. The HILA UI shows the Prompt (what help is needed), response controls (free text or structured options), Context (a summary), the Transcript and Customer details. A HILA handles several conversations at once and can transfer to a live agent. The conversation transfers automatically if no HILA is available, if the customer asks (when configured), or if a HILA tells the AI to transfer. A Ticket Assignment Timer tracks time since assignment.
  - Source: Human in the Loop Agent, ASAPP, undated, https://docs.asapp.com/generativeagent/human-in-the-loop [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: corrected: added the fourth trigger (insufficient permissions), the third transfer condition (HILA instruction) and the point that HILAs don't interact with customers.

C48. ASAPP's HILA Approver Mode has humans approve or edit the AI's outgoing messages. Its published defaults: if no approver is assigned within 60 seconds, the conversation escalates to a live agent; if the approver doesn't act within 30 seconds, the AI's message is auto-accepted.
  - Details: Both thresholds are configurable. Approver actions: Accept, Review and modify, Transfer, End. Task-level control decides which tasks need full supervision. Each approver correction becomes feedback that improves GenerativeAgent over time, mainly to align with brand voice. Approvers get real-time notifications; the customer gets a configurable escalation message if the approver escalates. It is enabled through the ASAPP account team and can't be tested in Previewer. Auto-accept suits message review. Recommending fail-closed defaults for money-moving actions is mine, not ASAPP's.
  - Source: Approver Mode, ASAPP, undated, https://docs.asapp.com/generativeagent/human-in-the-loop/approver-mode.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: corrected: the page says corrections improve the agent over time; it doesn't say "fine-tuning". Configurability of both defaults added.

C49. AWS Step Functions' callback pattern is a standard way to build a durable approval wait. A task pauses with a task token until the approver's system calls SendTaskSuccess or SendTaskFailure. A heartbeat timeout stops it from waiting up to the one-year limit.
  - Details: Use the resource suffix `.waitForTaskToken`; the token is at `$$.Task.Token`. Return calls: `SendTaskSuccess`, `SendTaskFailure`, `SendTaskHeartbeat`. `HeartbeatSeconds` (for example 600) raises `States.Timeout` if no token arrives in time. `TimeoutSeconds` also applies. Only Standard workflows support it, and tokens must come from the same AWS account. The docs name human approval as a use case.
  - Source: Discover service integration patterns in Step Functions, AWS, undated, https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: page text read.
  - Verified: confirmed (Express Workflows support only Request Response; a timed-out callback task gets a new random token).

C50. Microsoft Copilot Studio's multistage and AI approvals (in preview) chain AI and human approval stages, with conditions between them. For example, small amounts can be approved automatically and larger ones sent to a manager.
  - Details: Use the "Run a multistage approval" action in the Human review connector. Manual stages use First to respond or Everyone must approve. AI stages return Approve or Reject with a rationale, or "Analysis failed". Conditions can approve, reject, route or skip; the docs' example threshold is $5,000. Approvers respond in Teams, Outlook or Power Automate. The Approvals History tab shows the AI's decision and rationale. The same approver can't be assigned to several stages. Microsoft advises keeping a human stage for financial decisions.
  - Source: Multistage and AI approvals in agent flows, Microsoft (Microsoft Learn), 4 Sep 2025 (updated 15 Oct 2026), https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-advanced-approvals [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: full page read.
  - Verified: confirmed (ms.date 2025-09-04, updated_at 2026-10-15; the page now says it covers agents built on the "standard harness"; default routing for undecided AI stages is in A3).

C51. ASAPP's handoff configuration settles human availability before the AI runs. Each destination queue declares its hours, holidays, channels and languages, and the AI gets different instructions when agents are available than when they aren't (for example, offering a callback after hours).
  - Details: Destination JSON fields: `name`; `type` ("Agent_queue"); `enabled`; `open_24` or `weekly_hours`; `timezone`; `date_exceptions`; `transfer_function_name` (must reference a system transfer function); `supported_channel_types` (voice, chat); `supported_languages` (BCP 47 codes). A proxy function, `handoff_[handoff_name]`, is generated automatically. When agents are available, the instructions can transfer immediately, confirm first, or collect information first.
  - Source: Handoff, ASAPP, undated, https://docs.asapp.com/generativeagent/configuring/tasks-and-functions/handoff.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: page read.
  - Verified: confirmed (`timezone` is an IANA name; `weekly_hours` allows split shifts; omitting channels or languages means all; the page doesn't say how the callback itself is set up).

C52. LiveKit Agents ships fallback adapters for STT, TTS, LLMs and realtime models. They switch to a backup provider on errors; the Inference and Agent adapters probe the failed provider until it recovers, while the realtime adapter uses a cooldown. When no realtime model is left, the session gets an unrecoverable error that the application must handle.
  - Details: Adapters: the Inference Fallback Adapter (server-side in LiveKit Inference, via a `fallback` parameter on inference.STT and inference.TTS; it stops only when all configured models fail or the client disconnects); the Agent Fallback Adapter (in-process, for STT, TTS and LLMs); the Realtime Model Fallback Adapter (Python only; a failed model sits out a `cooldown`, default 10 s). Guards: TTS won't switch mid-utterance. An LLM raises an error if output was already streamed, unless `retry_on_chunk_sent=True`. Options: `sticky` (Python only); `regenerate_on_swap`. Events: `llm_availability_changed`, `stt_availability_changed`, `tts_availability_changed`, `realtime_availability_changed`; AgentSession also emits an error event when a fallback triggers. Transferring to a human when every provider fails is my recommendation; the page doesn't say so.
  - Source: Fallback strategies, LiveKit, undated, https://docs.livekit.io/agents/logic/fallback-strategies.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read.
  - Verified: corrected: probing is described only for the Inference and Agent adapters (the realtime adapter uses the cooldown), and the "unrecoverable error when no model is left" statement is made for the realtime adapter; the page doesn't say what the Agent adapter does when every provider fails.

C53. Pipecat's ServiceSwitcher has an automatic failover strategy that moves to the next usable service when the active one becomes unusable. It does not restore the failed service automatically.
  - Details: Usage: `ServiceSwitcher(services=[...], strategy_type=ServiceSwitcherStrategyFailover)`. The default is `ServiceSwitcherStrategyManual`, driven by `ManuallySwitchServiceFrame`. Recoverable errors are ignored. Unusable states, such as a rejected API key or an unknown model or voice, trigger a switch, wrapping around the list. Restore a failed service with `set_usable(True)`. Custom strategies override `handle_error`. An `on_service_switched` event fires on each switch.
  - Source: ServiceSwitcher, Pipecat, undated, https://docs.pipecat.ai/api-reference/server/composite-services/service-switcher.md [type: docs]
  - Confidence: high. Volatile: yes. Relevance: niche. Verification: page read.
  - Verified: confirmed (pass the strategy class, not an instance; a service that fails to connect at setup is skipped before the pipeline starts).

C54. In a study of 5,179 customer-support agents, staggered access to a generative AI assistant raised issues resolved per hour by 14% on average. Novice and low-skilled workers gained 34%; experienced, highly skilled workers saw minimal change.
  - Details: The NBER abstract also reports better customer sentiment and higher retention. The arXiv v2 abstract (6 Nov 2024) reports 5,172 agents and a 15% gain. It adds that customers were less likely to ask for a manager, and that the most skilled workers saw small quality declines. Publication: Quarterly Journal of Economics 140(2): 889-942 (2025), DOI 10.1093/qje/qjae044. The brief's "about 14%, larger for novices" is therefore verified, but the exact figures differ between paper versions.
  - Source: Generative AI at Work, Erik Brynjolfsson, Danielle Li and Lindsey R. Raymond (NBER Working Paper 31161, April 2023, revised November 2023; published in the Quarterly Journal of Economics 140(2), 2025), https://www.nber.org/papers/w31161 and https://arxiv.org/abs/2304.11771 [type: paper]
  - Confidence: high. Volatile: no. Relevance: core. Verification: NBER and arXiv abstracts read; the QJE landing page didn't render its abstract.
  - Verified: confirmed (both abstracts re-read; the retention gain is employee retention; the NBER PDF's introduction, https://www.nber.org/system/files/working_papers/w31161/w31161.pdf, also says the tool is built on OpenAI's GPT models and that quality may fall for the most skilled agents; see A8).

C55. Cresta's published Achieve customer story attributes a 75% cut in after-call work and about 3× ROI to its agentic assist, AI agent and auto-summary products. These numbers are company-reported.
  - Details: Achieve also reports about a 26% gain in measured cost productivity, and hold times "reduced to 50%" with no baseline given. No handle-time or containment figures are published. The story is undated. Other Cresta stories: Aqua Finance, 61% more dollars collected per hour and after-call work halved; Windstar Cruises, 2% more conversions and 70% of chats contained.
  - Source: Achieve customer story; Customers page, Cresta, undated, https://cresta.com/customers/achieve and https://cresta.com/customers/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: pages read; the vendor claims are unaudited.
  - Verified: confirmed (all Achieve figures are a customer executive's testimony on a vendor page, with no method or period; the page's product list is Agentic Assist, AI Agent and Conversation Intelligence, with summaries and coaching described in the body).

C56. Voice-AI vendors publish containment or automation rates, but rarely transfer rates. PolyAI reports 67% overall containment for PG&E's voice agent; Parloa reports, for example, GESOBAU with 66% of qualified calls resolved automatically. All of these are company-reported.
  - Details: PolyAI on PG&E: containment described as 6% higher than the legacy IVR; 35,000 labor hours saved; CSAT up 22% on outage calls; 15% containment on day one against a 3.5% ROI target; 25% less customer effort; about 16 million calls a year; no transfer rate. Other PolyAI headlines: Carter's, 60% less seasonal hiring; UniCredit, +14 NPS; Audibel, 44% lower abandonment. Parloa: MEG automates 42% of calls; HSE automates over 70% of 3 million calls a year; wait times down 33% at Württembergische Versicherung and 60% at orderbird. Parloa homepage aggregates, not tied to named customers: 30-70% lower cost per contact and 60-80% of inquiries automated.
  - Source: PG&E customer story and case studies page, PolyAI, undated, https://poly.ai/customers/pge and https://poly.ai/case-studies/ ; Customers, Parloa, undated, https://www.parloa.com/customers/ [type: other]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: pages read; the figures are vendor marketing.
  - Verified: confirmed (neither PolyAI page gives a transfer rate; "6% higher" isn't stated as points or percent; the Parloa aggregates also include 60-70% faster resolutions).

C57. OpenAI's GPT-Live (`gpt-live-1`) is a full-duplex voice model that handles the spoken conversation and delegates reasoning and tool use to a backend. It is available only on the Live API (`v1/live/sessions`) and costs $0.05 per minute, billed per second; backend usage is billed separately.
  - Details: Input and output: audio and text; no images or video. Knowledge cutoff: 31 Jul 2025. There is a single snapshot, `gpt-live-1`. The Chat Completions, Responses and Realtime endpoints are not supported. Transports: WebRTC (recommended), WebSocket and SIP, plus an optional server-side sideband connection. The pages give no release date. Listed partners: LiveKit, Twilio, Telnyx, Bandwidth, Daily/Pipecat.
  - Source: GPT-Live-1 model page, OpenAI, undated, https://developers.openai.com/api/docs/models/gpt-live-1 ; Get started with GPT-Live, OpenAI, undated, https://developers.openai.com/api/docs/guides/live [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: pages read through a summarizing fetch.
  - Verified: confirmed (re-read 16 Nov 2026; the transports and partners are on the guide page, not the model page; session time isn't rounded up to whole minutes; concurrency limits are in A6).

C58. GPT-Live delegation runs in one of two modes: "responses", where OpenAI calls a Responses model you configure, or "client", where your backend does the work and appends the results. Either way, your application stays responsible for permissions and confirmations, and should report success only after the backend confirms it.
  - Details: Configuration: `delegation.type` is "responses" or "client", fixed per session. `delegation.responses.model` is required; the docs' examples are `gpt-6-luna` and `gpt-6-sol`. Other settings: tools, `tool_choice`, `parallel_tool_calls`, `service_tier` (priority for Fast mode), `reasoning`. Responses-mode flow: `session.delegation.created`; then `response.event` envelopes; then tool results via `response.item.create` followed by `response.create`. Missing results trigger `tool_outputs_required`. MCP approvals: `mcp_approval_response` with `approval_request_id` and `approve`. Client-mode appends: `session.commentary.append` (spoken), `session.thinking.append` (silent) and `session.instructions.append`, each up to 500 tokens. `acknowledgement_delay_ms` controls the automatic spoken acknowledgment. The backend can finish without the user ever hearing the answer, so verify playback separately. The guide doesn't cover handing off to a human; the SIP refer endpoint (C39) is the documented transfer path.
  - Source: Configure delegation (GPT-Live guide), OpenAI, undated, https://developers.openai.com/api/docs/guides/live-delegation [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: read through a summarizing fetch; the model names postdate my training and need a direct check.
  - Verified: confirmed (re-read 16 Nov 2026: `gpt-6-luna` is the suggested starting point and `gpt-6-sol` the choice for harder backend tasks; `gpt-6-astra` does not appear; changing mode needs a new session, and trying fails with `immutable_field_update`; appending a result item alone doesn't resume the backend; commentary is paraphrased when spoken).

C59. LiveKit Agents added GPT-Live in release 1.8.8 (15 Oct 2026) as `openai/gpt-live-1` through LiveKit Inference. Release 1.8.12 (13 Nov 2026) added opt-in delegation recovery for caller answers that GPT-Live transcribed but never delegated.
  - Details: 1.8.8: `AgentSession(llm="openai/gpt-live-1")`, handled by `inference.DuplexModel`. The `cedar` voice replaces the unsupported `aster`. 1.8.7 (14 Oct) added `openai/gpt-live-transcribe` speech-to-text. 1.8.11 (5 Nov) added "GPT-Live Decisions support". 1.8.12: `GPTLiveModel(delegation_recovery=True)`. Breaking change: `delegation_created` listeners now also receive backend delegations (filter on `mode="responses"`). The release pages show only day and month; the year is inferred.
  - Source: Releases (livekit-agents@1.8.8, @1.8.11, @1.8.12), LiveKit, 15 Oct, 5 Nov and 13 Nov 2026, https://github.com/livekit/agents/releases [type: repo]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: release pages read.
  - Verified: confirmed (the 2026 dates are now confirmed on https://pypi.org/project/livekit-agents/#history; 1.8.8 lets GPT-Live run with LiveKit credentials instead of a separate OpenAI key; 1.8.6 on 9 Oct fixed GPT-Live mute state across reconnects).

C60. AWS's DoorDash case study describes a voice self-service assistant for couriers (Dashers), built on Claude 3 Haiku with Amazon Connect and Lex. It responds in 2.5 seconds or less and cut escalations to live agents by thousands per day; these figures are company-reported.
  - Details: Stack: Amazon Bedrock (Anthropic Claude 3 Haiku); Knowledge Bases for Amazon Bedrock doing retrieval over public help-center content; a SageMaker-based test and A/B evaluation framework. It was built with the AWS Generative AI Innovation Center in about 8 weeks. Volume: hundreds of thousands of Dasher calls per day. Timeline: tested successfully in early 2024, then rolled out to all Dashers. The 49% drop in agent transfers and 12% rise in first-contact resolution came from the earlier Lex IVR, not the generative AI. No escalation percentage is published.
  - Source: DoorDash case study (Amazon Bedrock and Amazon Connect), AWS, undated, https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/ [type: other]
  - Confidence: high. Volatile: no. Relevance: core. Verification: page read; DoorDash's own engineering blog returned HTTP 403.
  - Verified: confirmed (the page says DoorDash chose Anthropic's Claude models in Bedrock and reached the needed accuracy and speed with Claude 3 Haiku; the SageMaker framework raised testing capacity 50×; the page is undated, © 2026).

## Repositories and products

| name | URL | what it is | latest version and its date | license | GitHub stars, approximate, with the date you saw it | notes |
|---|---|---|---|---|---|---|
| LiveKit Agents | https://github.com/livekit/agents | Open-source Python/Node framework for realtime voice agents; SIP cold and warm transfer, DTMF, fallback adapters, GPT-Live support | livekit-agents 1.8.12, 13 Nov 2026 (year confirmed on PyPI); a 2.0.0b1 pre-release was published 12 Oct 2026 | Apache-2.0 | about 15.3k (16 Nov 2026) | WarmTransferTask is Python-only beta; cold transfer gives no post-REFER visibility. Verified 16 Nov 2026 (repo page, PyPI). |
| Pipecat | https://github.com/pipecat-ai/pipecat | Open-source Python framework for voice and multimodal agents; Daily SIP/PSTN transfers, DTMFAggregator, ServiceSwitcher failover; Flows built in | v1.16.0, 12 Nov 2026 (year confirmed on PyPI) | BSD-2-Clause | about 17.3k (16 Nov 2026) | WebSocket telephony transports lack transfers; v1.16.0 added Genesys audio-stream pause/resume request builders, and sessions opened with `start_paused=True` now resume once Genesys confirms. Verified 16 Nov 2026. |
| Twilio ConversationRelay and TaskRouter | https://www.twilio.com/docs/voice/twiml/connect/conversationrelay | Managed speech bridge for AI voice apps, plus Twilio's routing engine used by Flex | ConversationRelay reference modified 13 Nov 2026 | proprietary | n/a | Hand off with an `end` message carrying handoffData, then `<Enqueue workflowSid>`; `<Pay>` for card data. Verified. |
| Amazon Connect Customer | https://docs.aws.amazon.com/connect/latest/adminguide/what-is-amazon-connect.html | Contact-center-as-a-service (CCaaS) with agentic self-service, MCP tools, agent assist, A2A collaboration and Resolutions | Resolutions documented 16 Nov 2026 | proprietary | n/a | New name for Amazon Connect, which is now a set of agentic solutions; Q in Connect became agent assist (Aug 2026). Verified. |
| Zendesk messaging switchboard and omnichannel routing | https://developer.zendesk.com/documentation/conversations/messaging-platform/programmable-conversations/switchboard/ | Bot-to-human control transfer and ticket routing | undated docs | proprietary | n/a | Use passControl with metadata; SLAs start only after escalation. Verified. |
| Intercom Fin (incl. Fin Voice) | https://www.intercom.com/help/en/articles/7120684-fin-ai-agent-explained | AI agent with escalation guidance and rules, Ask for input approvals, Procedures, voice | Fin Voice rule migration cutoff 20 Oct 2026 | proprietary | n/a | Multi-vendor LLM failover; 99.8% monthly uptime target (company-reported). Verified. |
| ASAPP GenerativeAgent | https://docs.asapp.com/ | AI agent with HILA and Approver Mode, SIP transfers, voice payment sessions | undated docs | proprietary | n/a | X-GA- SIP context capped at 1,024 characters. Verified. |
| PolyAI Agent Studio | https://docs.poly.ai/ | Voice AI agent platform; REFER/INVITE/BYE handoffs, Handoff API, Genesys/NICE/Amazon Connect integrations | undated docs | proprietary | n/a | Structured handoff reason and utterance fields reduce reliance on LLM summaries. Verified (corrected wording). |
| Cognigy (NiCE) | https://docs.cognigy.com/ | AI agent platform with handover providers and a Voice Gateway transfer node | undated docs | proprietary | n/a | Its "NiCE CXone" handover provider covers platform-integrated and non-integrated CXone environments; the vendor site brands the product "NiCE Cognigy". Corrected: no separate "NiCE CXone (Integrated)" provider is listed. |
| OpenAI GPT-Live and Live API | https://developers.openai.com/api/docs/models/gpt-live-1 | Full-duplex voice model with backend delegation; SIP accept, refer and hangup | snapshot gpt-live-1 (no release date on page) | proprietary API | n/a | $0.05 per minute, billed per second; 50/300/500 concurrent sessions on the Build/Launch/Grow tiers. Verified. |
| Model Context Protocol specification | https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation | Open protocol; elicitation in form and URL modes | 2026-07-28 | MIT (stated on the spec repository, https://github.com/modelcontextprotocol/modelcontextprotocol) | about 9.7k for the spec repository (16 Nov 2026) | URL mode required for payment credentials. License and stars filled in by the verifier. |

## Case studies

**DoorDash, Dasher (courier) voice self-service (food delivery).**
- What it does: answers courier calls with a generative AI voice assistant layered on the existing IVR. Escalations still go to live agents through Amazon Connect.
- Architecture:
  - Amazon Connect and Amazon Lex for telephony and the IVR.
  - Amazon Bedrock with Anthropic Claude 3 Haiku.
  - Knowledge Bases for Amazon Bedrock, retrieving over public help-center content.
  - A SageMaker-based test and evaluation framework.
- Evaluation: A/B testing before rollout; AWS says the framework raised testing capacity 50×.
- Reported numbers (AWS/DoorDash): response latency of 2.5 s or less; hundreds of thousands of calls a day; escalations to live agents down by thousands a day. The earlier Lex IVR, before generative AI, had already cut agent transfers 49% and raised first-contact resolution 12%.
- Lessons: build on existing routing and escalation paths; keep voice latency within about 2.5 s; report escalation reductions with a baseline (here they are absolute counts with no percentage).
- Failures: none disclosed.
- Date: tested early 2024 (page undated).
- URL: https://aws.amazon.com/solutions/case-studies/doordash-bedrock-case-study/
- Verified: confirmed on 16 Nov 2026.

**Klarna, AI assistant for customer-service chat.**
- What it does: handles service chats in more than 35 languages across 23 markets, 24/7. Customers can still choose a live agent.
- Architecture: not described in the press release.
- Reported numbers (company-reported):
  - 2.3 million conversations in the first month, two-thirds of all service chats;
  - work equal to 700 full-time agents;
  - resolution time down from 11 minutes to under 2;
  - 25% fewer repeat inquiries;
  - CSAT on par with human agents;
  - an estimated $40 million profit improvement in 2024.
- Lessons: keep an explicit human option and track repeat inquiries, not only containment. Later reporting that Klarna re-emphasized human service in 2025 is secondary and was not verified here.
- Date: 27 Feb 2024.
- URL: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/
- Verified: confirmed on 16 Nov 2026 (the 2025 follow-up remains unverified; the verifier's search budget was exhausted).

**PG&E with PolyAI, utility voice agent.**
- What it does: answers customer calls, including outage calls, for a utility that receives about 16 million calls a year.
- Architecture: PolyAI voice agent integrated with Oracle, Cisco and in-house systems (the page header also lists Nuance, Kubra and MuleSoft). The transfer method isn't described in the story; PolyAI's docs offer REFER, INVITE or BYE plus a Handoff API.
- Evaluation: containment against the legacy IVR and customer effort scores.
- Reported numbers (PolyAI, company-reported):
  - 67% overall containment, described as 6% above the legacy IVR;
  - 15% containment on day one against a 3.5% ROI target;
  - 35,000 labor hours saved;
  - CSAT up 22% on outage calls;
  - 25% less customer effort.
- Lessons: containment can start low and ramp; publish transfer rates and resolution after transfer, not just containment (this story publishes neither).
- Date: undated.
- URL: https://poly.ai/customers/pge
- Verified: confirmed on 16 Nov 2026.

**Intercom Fin, escalation and reliability at scale.**
- What it does: an AI agent that resolves support conversations over chat, email and voice, handing off to human teams.
- Architecture:
  - A ModernBERT escalation classifier, trained on 4M examples, runs on every interaction. It handles about 90% of cases, with an LLM handling the rest (fin.ai, Sep 2025).
  - Escalation guidance and rules.
  - "Ask for input" human-in-the-loop with configurable timeouts.
  - Multi-vendor, multi-region LLM routing with fallback to a different model.
- Evaluation:
  - On the evaluation set: 97.4% escalation accuracy.
  - In an A/B test, the classifier lowered escalation-detection latency by 0.5 s and cost per resolution by about 3%, and raised resolution rate significantly (p < 0.01).
- Reported numbers (company-reported): 99.8% monthly uptime target; resolves up to 70% of conversations; on 10 Jun 2025, during an OpenAI outage, traffic moved to Anthropic models.
- Lessons: a model outage turns into a flood of human-queue traffic, so provider redundancy is part of escalation design. Teammate takeovers are counted as escalations, not resolutions.
- Dates: 8 Aug 2025 and 11 Sep 2025.
- URLs: https://fin.ai/research/fin-running-a-reliable-service-over-unreliable-parts and https://fin.ai/research/to-escalate-or-not-to-escalate-that-is-the-question
- Verified: confirmed on 16 Nov 2026 (more classifier numbers in A9).

**Fortune 500 software firm's support agents (Brynjolfsson, Li and Raymond).**
- What it does: a generative AI assistant gives real-time suggestions to human support agents, who stay responsible for the chat and can ignore suggestions.
- Architecture: a chat assistant built on OpenAI's GPT family, per the paper; the firm is a Fortune 500 seller of business process software, and the tool's vendor isn't named.
- Evaluation: a natural experiment from the staggered rollout across 5,179 agents.
- Reported numbers (academic):
  - 14% more issues resolved per hour on average;
  - 34% more for novice and low-skilled agents;
  - minimal effect for experienced agents;
  - treated agents with two months' tenure performed as well as untreated agents with more than six months;
  - better customer sentiment and employee retention;
  - fewer requests for a manager (arXiv version).
- Lessons: assist pays off most where human skill is lowest. It can slightly reduce quality for top performers.
- Date: 2023-2025.
- URL: https://www.nber.org/papers/w31161
- Verified: corrected: the original said the paper doesn't name the vendor; the paper says the tool is built on OpenAI's GPT models (the tool maker itself is unnamed). The tenure finding was added from the NBER PDF.

**Achieve with Cresta, agent assist and summaries.**
- What it does: real-time guidance, AI summaries and an AI agent for a consumer-finance support operation.
- Architecture: Cresta's agentic assist, AI agent, conversation intelligence and coaching products.
- Evaluation: before-and-after operational metrics.
- Reported numbers (company-reported): 75% less after-call work; about 3× ROI; about 26% better measured cost productivity.
- Lessons: automatic summaries cut after-call work quickly; no baselines or methods are published.
- Date: undated.
- URL: https://cresta.com/customers/achieve
- Verified: confirmed on 16 Nov 2026.

## Interview questions

1. Our food-delivery agent decides to escalate a missing-order refund dispute in chat. Walk me through everything until a human replies. (medium)
   - Outline:
     - The agent emits a structured escalation: reason enum, intent, sentiment, a summary of 500 characters or less, actions attempted and their results, order ID, customer tier.
     - The flow sets the queue (refund disputes), routing criteria (language, refund skill, with expiry), and a priority or routing-age bonus for time already spent with the bot.
     - Context travels as attributes or ticket fields; the transcript is backfilled (Zendesk passControl metadata, Connect contact attributes plus an agent UI event flow).
     - The customer sees a handoff message, a position or EWT only if confident, and an option to receive the answer asynchronously.
     - Handoffs are idempotent, the enqueue has a failure path, and SLA is measured from the first message.

2. Cold versus warm transfer on a phone call: which would you use for a high-value refund escalation, and how would you implement it? (medium)
   - Outline:
     - RFC 5589 definitions.
     - REFER hands the call away: no visibility afterwards, and voicemail counts as success.
     - A warm transfer holds the caller, dials the human on a consultation leg, briefs them, then moves or bridges them (LiveKit WarmTransferTask, Pipecat TransferCoordinator).
     - INVITE bridging keeps the AI on the media path for live transcripts and agent assist, at extra cost.
     - For high-value cases choose warm. On a ringing timeout, return to the AI and offer a callback.

3. The voice agent runs on one vendor and the contact center is Genesys or NICE. How does context reach the human's screen? (hard)
   - Outline:
     - Put a key in SIP X- headers or the hex-encoded User-to-User header, sized to fit (ASAPP caps context at 1,024 characters).
     - Enable UUI passthrough on the trunk.
     - On Genesys, hand back with a REFER whose Refer-To carries User-to-User. On NICE, call the Signal API with a JSON payload in p1.
     - The desktop fetches the full state by key (PolyAI Handoff API).
     - Test that headers survive carriers and session border controllers. Keep personal and card data out of headers.

4. Design the approval queue for refunds above the agent's cap. (hard)
   - Outline:
     - A policy engine checks eligibility.
     - The agent creates an approval item (action, amount, evidence, policy citation, customer context, expiry) and tells the customer the timeline.
     - The item goes to a specialist queue with a custom service level.
     - The workflow waits durably (task token, interrupt or saved state) with a heartbeat.
     - The approver can approve, modify or reject.
     - On approval, execute idempotently with an idempotency key and notify the customer through the original channel or push.
     - On expiry, fail closed into a human callback.
     - The audit trail lives on the case.
     - Metrics: approval latency p50/p90, approval rate, overturn rate.
     - Cite Fin Ask for input, ASAPP HILA and Connect Resolutions.

5. At 7 p.m. on a Friday the human queue is 25 minutes long. What should the AI do? (medium)
   - Outline:
     - Announce EWT only when confident; otherwise give position or a range.
     - Offer a callback that keeps the customer's place, or asynchronous follow-up.
     - Triage by urgency: food still missing now versus a refund later.
     - Keep the AI working during the wait, collecting evidence and resolving what policy allows.
     - Widen skills after a timeout and overflow to a partner queue.
     - Never suppress safety escalations to save capacity, and never promise "a moment" when the EWT says otherwise.

6. Your LLM provider goes down mid-dinner-rush. What happens to in-flight chats and calls? (medium)
   - Outline:
     - Multi-vendor routing and fallback to another model (Fin's design).
     - Framework fallback adapters (LiveKit) or a failover switcher (Pipecat).
     - Circuit breaker into a deterministic IVR or menu flow.
     - Route directly to human queues with an "AI unavailable" reason.
     - Expect the human queue to surge, since the AI normally resolves a large share; shed load with callbacks and asynchronous messages.
     - Show status messages, then run a postmortem.

7. How do you measure handoff quality? (medium)
   - Outline:
     - Handoff rate. The first research round found 1% can hide stuck customers.
     - Time to reach a person, measured from first contact.
     - Abandonment during transfer.
     - Resolution after handoff and repeat contacts within N days.
     - A "had to repeat" proxy: the human asks for data the payload already held.
     - Human rating of the context, and a context-fidelity score.
     - CSAT split into contained versus handed-off conversations.

8. A caller wants to update their saved card during a voice conversation with the AI. How do you keep PCI scope small? (hard)
   - Outline:
     - Never take card data by speech into the LLM.
     - Capture it by DTMF in a PCI-scoped component (Twilio `<Pay>`, Connect's encrypted Store customer input, an ASAPP payment session) and pause recording and transcription.
     - The AI receives only a token and the last four digits.
     - Don't feed digits through a generic DTMF-to-text aggregator.
     - In chat, use a hosted payment page; MCP requires URL-mode elicitation for payment credentials.

9. Does AI agent assist actually help human agents? (easy)
   - Outline:
     - Brynjolfsson, Li and Raymond: 14% on average, 34% for novices, minimal for experts, plus better sentiment and retention.
     - Summaries reduce after-call work; vendor claims such as Cresta's 75% are company-reported.
     - Caveats: vendor selection bias and quality trade-offs for top performers.

## Common misconceptions

- **Mistake:** a successful SIP REFER means the customer reached a human.
  - **Correction:** after a REFER the AI platform loses sight of the call; a voicemail, IVR or conference answering counts as success. Use a warm transfer or INVITE bridging when you need confirmation, and track the call downstream by contact ID.
  - **Source:** LiveKit cold transfer docs; PolyAI handoff docs.
- **Mistake:** in a warm transfer the AI always leaves after the introduction.
  - **Correction:** implementations differ. LiveKit moves the human into the caller's room and the AI leaves. Pipecat's example keeps the bot bridging for the whole call. INVITE-based handoffs (PolyAI, ASAPP) keep the AI on the media path.
  - **Source:** LiveKit warm transfer; Pipecat Daily PSTN; PolyAI and ASAPP SIP docs.
- **Mistake:** an LLM-written summary is enough context.
  - **Correction:** vendors push structured fields. Connect's custom Escalate schema uses enum reasons and a 500-character summary, and PolyAI's machine-readable reason and utterance fields exist so teams stop relying on LLM summaries alone. Summaries can also be withheld: Connect returns `FAILED_SAFETY_GUIDELINES` when unredacted PII is present.
  - **Source:** AWS agentic self-service and post-contact summaries; PolyAI handoffs.
- **Mistake:** escalation means the AI is done.
  - **Correction:** human-in-the-loop patterns keep the AI in the conversation while a human approves or advises (Fin Ask for input, ASAPP HILA). In Connect A2A, FINISH hands control back to the orchestrator, which can continue the conversation.
  - **Source:** Intercom, ASAPP and AWS A2A docs.
- **Mistake:** the platform's SLA report shows how long customers waited for a human.
  - **Correction:** Zendesk applies no SLAs or routing to AI agent tickets until escalation, and Connect's service level counts from the moment of queueing (and counts abandons and callback requests as "removed from queue"). End-to-end wait, including time with the bot, must be computed separately.
  - **Source:** Zendesk AI agent tickets; AWS metric definitions.
- **Mistake:** always announce an estimated wait.
  - **Correction:** Connect leaves EWT empty when it isn't confident. Use position in queue, Twilio's AvgQueueTime and position parameters, or a callback offer instead of a made-up number.
  - **Source:** AWS metric definitions; Twilio `<Enqueue>`.
- **Mistake:** choosing a callback puts you at the back of the line.
  - **Correction:** Connect keeps the original start time when the callback queue has the same routing-profile priority, and callbacks persist for up to 7 days.
  - **Source:** AWS queued callbacks.
- **Mistake:** you can redact card numbers from transcripts afterwards.
  - **Correction:** card data should never enter the LLM or the transcript. Twilio says not to put PCI data in handoffData, MCP forbids payment credentials in form-mode elicitation, and Pipecat's DTMFAggregator would pass digits to the LLM as text.
  - **Source:** Twilio ConversationRelay; MCP 2026-07-28 elicitation; Pipecat DTMFAggregator; ASAPP payment collection.
- **Mistake:** when GPT-Live's backend finishes a tool call, the caller has heard the result and the action is done.
  - **Correction:** OpenAI says backend completion and spoken playback are separate, and tells applications to report success only after the backend confirms the action.
  - **Source:** OpenAI GPT-Live delegation guide.
- **Mistake:** agent assist makes every agent about 14% faster.
  - **Correction:** 14% is an average. Novices gained 34% and experienced agents very little, and the arXiv version reports small quality declines for the most skilled.
  - **Source:** NBER w31161; arXiv 2304.11771.

## What changed recently

- **Amazon Connect.**
  - The product is now called Amazon Connect Customer; "Amazon Connect" is now a set of agentic AI solutions for different business functions.
  - 4 Aug 2026 renames (following July 2026 naming guidance): Amazon Q in Connect became agent assist; Contact Lens became conversational analytics; Forecasting, Capacity Planning, and Scheduling became forecasting and agent scheduling; Voice+ became Live Sync.
  - 30 Nov 2025: MCP support for self-service and agent-assist AI agents, agentic assistance, an AI agent performance dashboard, and third-party speech providers such as Deepgram and ElevenLabs.
  - 8 Aug 2025: GetContactMetrics API for position in queue.
  - 6 Oct 2026: A2A collaboration docs reorganized, with a new page on building an external agent server.
  - 12 Oct 2026: guides prefilled from the contact summary.
  - 13 Nov 2026: interactive agent-assist cards and carousels.
  - 16 Nov 2026: Resolutions.
  - Older material built around Lex-only bots, "Amazon Q in Connect" or "Contact Lens" is out of date, although some API names still use the old product names (A7).
- **Salesforce.** Agentforce Contact Center became generally available on 10 Mar 2026, as an add-on in the US and Canada; the announcement shows a visual Route Work flow builder and says routing rules stay consistent for AI and human teams.
- **Google.** Contact-center products now sit under Gemini Enterprise for CX. CX Agent Studio, built on the Agent Development Kit, is positioned as the evolution of Dialogflow CX; Dialogflow CX and ES are labeled legacy. Docs moved to docs.cloud.google.com.
- **Intercom.**
  - Escalation guidance and rules, with Ask for input (human in the loop, beta).
  - Procedures, presented as the evolution of Fin Tasks.
  - Sep 2025: the ModernBERT escalation classifier.
  - Aug 2025: the multi-vendor reliability design.
  - Fin Voice metrics are reported from 11 Jun 2025, and escalation rules created before 20 Oct 2026 were migrated as chat-and-email rules, so they reach Fin Voice only if Voice is added.
- **OpenAI.** GPT-Live (`gpt-live-1`) arrived with the Live API (`/v1/live/sessions`): full duplex, backend delegation, SIP accept, refer and hangup. It sits alongside Realtime SIP call control.
- **LiveKit Agents 1.8.x.**
  - 1.8.8 (15 Oct 2026): GPT-Live.
  - 1.8.9 (24 Oct 2026): a warm-transfer fix.
  - 1.8.12 (13 Nov 2026): delegation recovery.
  - WarmTransferTask (beta), and fallback adapters that now cover realtime models and LiveKit Inference.
  - A 2.0.0b1 pre-release appeared on PyPI on 12 Oct 2026; its tag page has no release notes.
- **Pipecat 1.x.** Currently v1.16.0 (12 Nov 2026), with Flows built into the core and a failover strategy in ServiceSwitcher.
- **MCP.** URL-mode elicitation arrived in 2025-11-25. The 2026-07-28 specification delivers elicitation through `InputRequiredResult` (multi round-trip requests).
- **Twilio ConversationRelay.** Defaults changed: transcription defaults to Deepgram, except for accounts that used ConversationRelay before 12 Sep 2025, which keep Google; reportInputDuringAgentSpeech has defaulted to none since May 2025 (it was any before).
- **Microsoft Copilot Studio.** Multistage and AI approvals in agent flows, in preview; the doc was updated 15 Oct 2026.
- **Cognigy.** Its docs and site now carry NiCE branding ("NiCE Cognigy"), and its NiCE CXone handover provider covers both platform-integrated and non-integrated CXone environments.

## Open issues

- **Search was unavailable.** WebSearch returned "budget used up" (a limit shared across agents) on the first query. Discovery therefore relied on known documentation URLs and links inside fetched pages, so some 2025-2026 announcements may be missing, especially from Genesys, NICE and Zendesk on voice AI. The verifier hit the same limit and checked claims by fetching the cited pages directly.
- **Salesforce.** Help and developer docs returned HTTP 403 or client-side errors. Agentforce's escalation mechanics (Omni-Channel flow, Route Work, skills, the summary shown to the rep) were not verified.
- **Genesys Cloud.** Help pages for Transfer to ACD, bullseye routing, estimated wait time, in-queue callbacks, secure flows, AI Guides and virtual agents rendered empty. Genesys is described through PolyAI, ASAPP and Cognigy integration docs and the Agent Copilot page only.
- **NICE CXone.** Native help pages could not be fetched; NICE mechanics come only from PolyAI and Cognigy docs. Cognigy's own site now brands the product "NiCE Cognigy" and calls it native inside NiCE CXone, but the acquisition and its date are still not confirmed from a primary source.
- **Google.** The Agent Assist summarization and handoff pages returned 404 (the handoff page still did on 16 Nov 2026). No CCAI Platform docs on virtual-agent escalation, queue SLAs or wait-time messaging were found, and CX Agent Studio's handoff mechanism is unknown.
- **Missing production numbers.** Airbnb's AI customer-service agent results (reportedly about 15% fewer guests needing a human, in 2025 earnings materials) were not verified. No ASAPP or Google Agent Assist production numbers were found, and Cresta's numbers come only from its own case pages.
- **Repeated information.** No primary measurement was found of how often customers must repeat themselves after a handoff; Salesforce's "no need to repeat" is a marketing claim.
- **Approval latency.** No published target latency for refund approvals in food delivery was found. ASAPP's 60 s and 30 s defaults and Fin's timeout options are the only published numbers.
- **Brynjolfsson figures.** The QJE landing page didn't render its abstract. The figures come from the NBER abstract (5,179 agents, 14%, 34%) and arXiv v2 (5,172 agents, 15%); the verifier also read the NBER PDF's introduction.
- **GPT-Live details.** The release or announcement date isn't stated. The delegation guide names two backend models, `gpt-6-luna` and `gpt-6-sol`; an earlier note here also listed `gpt-6-astra`, which the guide does not mention.
- **Release years.** Resolved: PyPI lists the LiveKit and Pipecat releases with 2026 dates.
- **Klarna 2025.** Klarna's 2025 statements about reinvesting in human service are known only from secondary press.
- **Zendesk wait messaging.** What Zendesk messaging customers see while waiting (queue position or estimated wait in the Web Widget) was not verified.
- **Twilio Flex tutorial.** No Twilio-authored ConversationRelay-to-Flex handoff tutorial was found; the ConversationRelay overview links none, and the mechanics above are assembled from reference pages.

## Verifier's additions

A1. Amazon Connect's "Service level X" counts a contact as removed from the queue when an agent answers it, the customer abandons, or the customer asks for a callback. Quick abandons therefore raise the metric, so it is not a pure speed-to-human measure.
  - Details: Formula: contacts removed from queue within X seconds ÷ contacts queued × 100. For answered-only speed, Connect has separate metrics: "Contacts answered in X seconds" (answered by an agent within X seconds of the enqueue timestamp) and "Average queue answer time" (also called average speed of answer).
  - Source: Metric definitions in Connect Customer, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/metrics-definitions.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: core. Verification: raw page text read on 16 Nov 2026.
  - Verified: confirmed.

A2. When a Connect queue that handles both callbacks and calls reaches its size limit, the next callback goes to the flow's Error branch and the next incoming call hears a fast-busy (reorder) tone. AWS suggests giving callbacks a lower priority than live calls so agents work them when call volume is low.
  - Details: Queued callbacks count toward the queue size limit. This is the failure mode to plan for at a dinner peak, when the AI is pushing escalations and callback offers into the same queue.
  - Source: Set up queued callback by creating flows, queues, and routing profiles in Connect Customer, AWS, undated, https://docs.aws.amazon.com/connect/latest/adminguide/setup-queued-cb.html [type: docs]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: page text read on 16 Nov 2026.
  - Verified: confirmed.

A3. In Copilot Studio multistage approvals, an AI stage that can't reach a decision passes the request on to the next stage by default. An AI approval also moves on to the next stage, and an AI rejection ends the approval as rejected. Without enough Copilot Credits in the environment, the approval stalls.
  - Details: The default routing is editable per AI stage ("Next step based on decision"). "Analysis failed" typically comes from contradictory or insufficient instructions; the docs' example asks the AI to approve under $500 and reject over $300, and a $400 expense fails. So a design that wants fail-closed behaviour must put a human or a reject step after every AI stage.
  - Source: Multistage and AI approvals in agent flows, Microsoft Learn, 4 Sep 2025 (updated 15 Oct 2026), https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-advanced-approvals [type: docs]
  - Confidence: high. Volatile: yes. Relevance: core. Verification: full page read on 16 Nov 2026.
  - Verified: confirmed.

A4. MCP's 2026-07-28 elicitation spec also constrains the URL itself. Servers must not put credentials or personal data in an elicitation URL, must not send a pre-authenticated URL, and should use HTTPS outside development. Clients must not prefetch the URL or open it without consent.
  - Details: Credentials gathered through URL mode must never be passed back to the MCP client, and the server holds the third-party tokens itself. For a payment or identity-check link sent during an agent conversation, the link must open a page where the server re-checks who the user is.
  - Source: Elicitation (MCP specification 2026-07-28), https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation [type: spec]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: full page text read on 16 Nov 2026.
  - Verified: confirmed.

A5. In a LiveKit cold transfer, some SIP providers stop sending audio as soon as they accept the REFER. LiveKit then ends the call after its media timeout, 15 seconds by default, unless you raise it. Set `media_timeout` above `ringing_timeout` when long rings are expected.
  - Details: A transfer of an unanswered call fails with `failed_precondition` and reason STR_UNSPECIFIED; a ringing timeout can also come back as a `canceled` error (HTTP 408) with no reason attached.
  - Source: Cold transfer (LiveKit SIP docs), https://docs.livekit.io/sip/transfer-cold/ [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read on 16 Nov 2026.
  - Verified: confirmed.

A6. GPT-Live's rate limits are counted in concurrent sessions: 50 on the Build tier, 300 on Launch and 500 on Grow, and the Free tier isn't supported. Concurrency, not tokens, caps how many dinner-peak calls one project can hold at once.
  - Details: Sessions cost $0.05 per minute, billed per second with no rounding up; backend Responses calls are billed at the configured model's normal prices.
  - Source: GPT-Live-1 model page, OpenAI, undated, https://developers.openai.com/api/docs/models/gpt-live-1 [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page re-read on 16 Nov 2026 with a request for the exact table.
  - Verified: confirmed.

A7. Connect's agent-assist renaming didn't reach every API surface. The agentic-assistance page still links its "AI agents API" to the Amazon Q Connect API operations, and a May 2026 doc-history entry updated the service-linked role for agent assist with `wisdom:*` permissions.
  - Details: Expect older names (Amazon Q Connect, Wisdom) in SDKs, IAM policies and code samples even though the console and guides say agent assist.
  - Source: Use Connect Customer agentic assistance, https://docs.aws.amazon.com/connect/latest/adminguide/agentic-assistance.html ; Document history (entry of 18 May 2026), https://docs.aws.amazon.com/connect/latest/adminguide/doc-history.html [type: docs]
  - Confidence: medium. Volatile: yes. Relevance: useful. Verification: the API link was read in the page's raw text; the `wisdom:*` entry was read through a summarizing fetch of the document history.
  - Verified: confirmed.

A8. In Brynjolfsson, Li and Raymond's study, AI help compressed the learning curve: treated agents with two months of tenure performed as well as untreated agents with more than six months. The tool was built on OpenAI's GPT models, deployed at a Fortune 500 business-process-software firm, and only suggested replies; agents could ignore them.
  - Details: The 14% average gain combines faster chat handling, more chats per hour and a small rise in resolution share. The working paper already flags possible quality declines for the most skilled agents.
  - Source: Generative AI at Work, NBER Working Paper 31161 (PDF), https://www.nber.org/system/files/working_papers/w31161/w31161.pdf [type: paper]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: introduction text extracted from the PDF on 16 Nov 2026.
  - Verified: confirmed.

A9. Intercom's escalation router makes a three-way decision on each interaction, and its fine-tuned ModernBERT model also classifies the escalation reason into 8 categories (97% accuracy) and cites the matching escalation guideline (AUC 98.7%). About 75% of traffic involves customer-written escalation guidelines.
  - Details: The custom model handles about 90% of cases with over 98% accuracy, and very long or complex inputs fall back to an LLM. Earlier attempts reached 97% with fine-tuned smaller LLMs on 100,000 multilingual examples. All figures are company-reported.
  - Source: To escalate or not to escalate, that is the question, Intercom (fin.ai research), 11 Sep 2025, https://fin.ai/research/to-escalate-or-not-to-escalate-that-is-the-question [type: company-blog]
  - Confidence: high. Volatile: no. Relevance: useful. Verification: post read on 16 Nov 2026.
  - Verified: confirmed.

A10. Connect Resolutions documents inbound email as the way to start a Work plan. An information extraction flow reads the email and attachments, fills Case fields, and creates or updates the Resolutions Case, but an administrator must add that flow to the inbound contact flow; Resolutions won't change existing flows.
  - Details: Each published Work plan version has its own flows, including its own extraction flow, so after publishing a new version you must repoint the inbound flow or new cases keep starting on the old version. A case can only rerun the version it first ran; to switch, create a new case and link it.
  - Source: Start Work plans from inbound email, AWS, 16 Nov 2026 (document history), https://docs.aws.amazon.com/connect/latest/adminguide/resolutions-start-work-plan.html [type: docs]
  - Confidence: high. Volatile: yes. Relevance: useful. Verification: page read on 16 Nov 2026.
  - Verified: confirmed.

## Dropped or unverified claims

No numbered claim was dropped: all 60 were found in a primary source, and 18 of them needed corrections (marked in their Verified lines).

Unnumbered statements elsewhere in the original file that were wrong and have been fixed above:
- "Deepgram transcription for accounts created after 12 Sep 2025" (What changed recently). Wrong: Twilio's rule is that accounts that used ConversationRelay before 12 Sep 2025 keep Google; everyone else defaults to Deepgram.
- "a 'NiCE CXone (Integrated)' handover provider" (What changed recently and the repositories table). Not on the page: Cognigy lists one NiCE CXone provider that covers both integrated and non-integrated environments.
- "gpt-6-astra" as a GPT-Live backend model (Open issues). Not in OpenAI's delegation guide, which names only gpt-6-luna and gpt-6-sol.
- "the paper doesn't name the vendor" (Brynjolfsson case study). Imprecise: the paper names OpenAI's GPT as the underlying model, though not the tool maker.
- "service level, the share of contacts answered within X seconds" (What a candidate must know). Imprecise for Connect, whose service level also counts abandons and callback requests (A1).
- "richer context sits behind a key the desktop resolves over an API (… the NICE CXone Signal API)" (What a candidate must know). The Signal API pushes the payload into the CXone script; only PolyAI's Handoff API is fetched by key.
- "framework fallback adapters (LiveKit, Pipecat)" (What a candidate must know). Pipecat's mechanism is ServiceSwitcher failover, not a fallback adapter.
