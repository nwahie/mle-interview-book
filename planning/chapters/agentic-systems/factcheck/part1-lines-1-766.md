# Fact-check part 1: chapters/agentic-systems.qmd lines 1–766 (17 Nov 2026)

checked 87 claims: 82 confirmed, 1 wrong or outdated, 4 unverifiable

No volatile number in lines 1–766 is out of date. The one wrong claim is an overgeneralization at line 655. The other problems are claims that are true but cite a source that doesn't say them, plus some small bib metadata gaps.

## Problems, most serious first

1. Line 655: "Anthropic's newest models reject forced tool use (`any` or a named tool) with an HTTP 400" is too broad.
   - Evidence: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools ("Forcing tool use" table) lists only Claude Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1 and Mythos 5.1 as returning 400. The same page says models with thinking on by default, "such as Claude Opus 5 and Claude Haiku 5.5, accept it"; on those models a forced call skips thinking. The pricing table on the tool-use overview page agrees (any/tool overhead of 406 tokens for Haiku 5.5, none for Opus 5.5 or Sonnet 5.5).
   - Fix: "most of Anthropic's newest models (Opus 5.5, Sonnet 5.5, and the Fable and Mythos 5.1 and 5.2 models) reject forced tool use with an HTTP 400; Haiku 5.5 and Opus 5 still accept it." Line 884 already says this correctly.

2. Line 649 (table row and its caption at 651) and line 657: the cited Gemini source (@google2026functioncalling) doesn't support the generateContent details (now legacy; functionCall/functionResponse parts; a follow-up without the thought signature fails with HTTP 400; on Gemini 3 "the request fails"). Its URL now 301-redirects to https://aistudio.google.com/docs/function-calling, which covers only the Interactions API.
   - The facts are true: https://aistudio.google.com/docs/interactions-overview (Interactions API GA and recommended as of June 2026; generateContent "is now considered legacy"); https://aistudio.google.com/docs/thought-signatures?generate-content=true (on Gemini 3, missing signatures "will result in a 400 error").
   - Fix: add @google2026geminidocs and @google2026thoughtsignatures (both already in the bib, used at line 884) to the caption and line 657; update the google2026functioncalling URL to the aistudio.google.com address.

3. Line 656: the BFCL counts (1,053 multiple-function vs 16 parallel) cite the ICML paper (@patil2025bfcl), whose text doesn't contain them. They are in the BFCL team's post "BFCL V2 • Live Dataset" (Mao, Ji, Yan, Zhang, Patil; last updated 2024-08-19): https://gorilla.cs.berkeley.edu/blogs/12_bfcl_v2_live.html (258 simple, 1,053 multiple, 16 parallel, 24 parallel multiple, 882 irrelevance, 18 relevance).
   - Fix: add a bib entry for that post and cite it for the counts; the paper stays for irrelevance detection at line 715.

4. Lines 640, 647 and 705: @openai2026function is cited for two things the function-calling guide doesn't say.
   - "Arguments may not be valid JSON" (647, 705): the warning is in OpenAI's Chat Completions API reference for `function.arguments` ("the model does not always generate valid JSON, and may hallucinate parameters… Validate the arguments"); the official SDK carries the same text.
   - "The API is stateless" (640): the guide doesn't say it, though its examples resend the full input list.
   - Fix: cite the API reference for the invalid-JSON warning. Both claims are true.

5. Line 390: the SDK versions are the Python packages, but only Microsoft Agent Framework is labelled "for Python". npm packages have different numbers (@anthropic-ai/claude-agent-sdk 0.3.327, @openai/agents 0.22.0, @langchain/langgraph 1.7.5, @google/adk 2.5.0). Fix: say they are all Python packages. Note: openai-agents 0.25.0 and claude-agent-sdk 0.2.184 were uploaded to PyPI on 2026-11-18 UTC.

6. Bib vllm2026docs: note says "latest, v0.33.0" (accessed 5 Nov); vLLM 0.34.0 shipped 16 Nov 2026 (PyPI). The `--tool-call-parser` flag is still documented. Fix: update the version and access date, or drop the version.

7. Line 763: @salesforce2026agentscript points to a recipes repo that doesn't describe Agent Script. Salesforce's developer guide does: https://developer.salesforce.com/docs/ai/agentforce/guide/agent-script.html. Fix: cite the developer guide. (Decagon "Agent Operating Procedures" and Fin "Procedures" both exist as described.)

8. Minor bib metadata:
   - grab2025sop: seven authors (Fujiao Liu, Shuqi Wang, Wenhui Wu, Muqi Li, Jia Chen, Haitao Bao, Meichen Lu); the note names only Fujiao Liu.
   - uber2026agentic: byline is Uday Kiran Medisetty, not just "Uber Engineering".
   - swiggy2026dedost: the post credits a co-author, Rishabh Patil (from a fetch summary only; check).
   - ramp2026inspect: page headline "@Inspect Where's the bottleneck now?", byline Karim Atiyeh.
   - Five living-doc entries have no `year` field (anthropic2026tooluse, openai2026function, google2026functioncalling, smolagents2026agents, vllm2026docs); other doc entries use year 2026, so these may render as "n.d.".

## Could not verify
- Lines 386, 389, 499: candidate-reported interview trends have no source.
- Line 571: that Fin, Sierra, Decagon and Salesforce's own help site run customer-facing agents (uncited; Decagon and Fin products confirmed, Sierra and the Salesforce help site not checked).
- From memory only (stable claims): Willard & Louf (707); Tam et al. (711, title/venue verified); plan-and-execute, ReWOO, LLMCompiler (747; LLMCompiler metadata verified); Tree of Thoughts and LATS (749; LATS metadata verified); Agentless (756).

## Volatile claims confirmed today
Line 390 (API version 2026-10-21; GPT-6.2 Astra and Sol released 17 Nov 2026; LangGraph 1.2.22; OpenAI Agents SDK 0.25.0; Claude Agent SDK 0.2.184; ADK 2.14.1; Agent Framework 1.26.0; MCP 2026-07-28; A2A 1.0 and 1.0.1); lines 41–48 (tier prices, cache multipliers); 320, 589, 662 (286-token hidden prompt; $2 mid tier; cache reads at 1/20 of input); METR at 562 and 567; tool-call mechanics at 646, 649, 655, 656, 658, 660; structured outputs at 707, 709, 713; company figures at 755, 760.
