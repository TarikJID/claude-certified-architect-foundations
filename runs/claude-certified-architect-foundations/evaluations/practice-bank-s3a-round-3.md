# Evaluation — practice bank s3-a (Multi-Agent Research System) — fact-check round 3

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s3-a.json (30 items)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md
- Source of truth used (all opened by exact path):
  - research/agentic-architecture-orchestration.md (D1)
  - research/tool-design-mcp-integration.md (D2)
  - research/prompt-engineering-structured-output.md (D4)
  - research/context-management-reliability.md (D5)
  - sources/exam-guide-v1.1.txt (section 9, lines 1504-1582, Q7-Q9)
  - Official docs fetched to confirm product-detail claims:
    - https://code.claude.com/docs/en/tools-reference (Glob and Grep behaviour, Agent tool name)
    - https://code.claude.com/docs/en/agent-sdk/hooks (PostToolUse `updatedToolOutput`, PreToolUse deny)
    - https://platform.claude.com/docs/en/build-with-claude/batch-processing (50% discount, independent requests, 24h expiry)
  - Rounds 1 and 2 verdict files were read for context only.
- Repeat round: yes (rounds 1-2 were REWORK then PASS on style and keys. This round checks claims against the research files.)
- Verdict: REWORK

## Summary

- Product-detail items: 19. Judgement items: 11.
- Results: OK 29, WRONG 0, UNVERIFIABLE 0, AMBIGUOUS 1.
- Non-OK: s3a-29 (AMBIGUOUS).
- s3a-01, 02, 03: stems, options and keys match section 9 Q7, Q8 and Q9 (lines 1506-1582). Keys B, A, A map to [1], [0], [0]. The explanations match the guide, with the per-option text moved into whyWrong.

## Per-item results

| id | type | claim(s) checked | source(s) | result | note |
|----|------|------------------|-----------|--------|------|
| s3a-01 | judgement | Root cause is the coordinator's narrow decomposition. Stem and options are verbatim. | Guide section 9 Q7, D1 research "Risks of Overly Narrow Task Decomposition" | OK | Matches guide verbatim. |
| s3a-02 | judgement | Structured error context beats generic status, silent suppression and full termination. | Guide section 9 Q8, D5 research 5.3 (structured error context; anti-patterns) | OK | Matches guide verbatim. |
| s3a-03 | judgement | A scoped verify_fact tool for the 85% simple case. | Guide section 9 Q9, D2 research "Scoped tool access with limited cross-role tools" | OK | Matches guide verbatim. |
| s3a-04 | product-detail | Exiting on "any text" is an anti-pattern. Text can accompany tool_use. The correct control is stop_reason tool_use vs end_turn. The completion phrase and the iteration cap are anti-patterns. | D1 research "Agentic Loop Termination Anti-Patterns" and "Agentic Loop Lifecycle" | OK | The stem is nearly the research's own example. All three distractors match the listed anti-patterns. |
| s3a-05 | product-detail | An iteration cap should be a backstop, not the primary stop. A fixed sequence replaces model-driven control. | D1 research "Termination Anti-Patterns" and "Model-Driven vs Pre-configured Decision Trees" | OK | |
| s3a-06 | product-detail | The API is stateless. The assistant turn with tool_use and then the tool_result must be appended. The full history is sent every request. A prompt line or a cap does not fix this. | D1 research prerequisite "Messages API request/response" and "Appending Tool Results"; D5 research "Full conversation history and stateless Messages API" | OK | Minor: the stem's "original question plus newest tool result" would in a real API call lack the matching tool_use block, which the API requires (D5 prerequisite). The stem is a plausible simplification and nothing in an option is false. |
| s3a-07 | product-detail | Subagents are spawned through the Task tool. If it is absent from allowedTools, the coordinator cannot spawn. Subagent prompt length and ordering rules are not constraints. | D1 research "The Task/Agent Tool and the allowedTools Requirement"; tools-reference docs | OK | Current docs and the SDK name the tool `Agent`. The research notes "Task" in the guide and in older SDKs, and says code should match either. The stem uses the guide's term, so this is not false. |
| s3a-08 | product-detail | Subagents do not inherit history and share no memory. The coordinator must put full findings into the prompt. | D1 research "Subagent Context Isolation" and "Explicit Context Passing" | OK | whyWrong 0 ("do not automatically share memory") matches the research. |
| s3a-09 | product-detail | Several Task calls in one response run in parallel. Subagents communicate via the coordinator. | D1 research "Parallel Subagent Spawning" and "Hub-and-Spoke" | OK | whyWrong 1 matches the research on hub-and-spoke observability and error handling. |
| s3a-10 | judgement | A goal and quality criteria beat rigid steps. | D1 research "Goal-Oriented Coordinator Prompts" | OK | Option 3 is partial, because it still locks in the steps. Option 0 is clearly best. |
| s3a-11 | product-detail | AgentDefinition has a description, a prompt and tools. Clear descriptions and scoped tools fix routing. Subagents do not inherit coordinator history. | D1 research "AgentDefinition Configuration" and "Subagent Context Isolation" | OK | Keys [0,2]. Options 1, 3 and 4 are each wrong on the research. |
| s3a-12 | product-detail | A PostToolUse hook runs after the tool returns and before the model sees the result. It can rewrite the output and normalize formats. Prompt tables and few-shot examples are probabilistic. | D1 research "PostToolUse Hooks"; hooks docs ("To replace the tool's output before Claude sees it, set updatedToolOutput, which works for built-in and MCP tools in both SDKs") | OK | |
| s3a-13 | product-detail | A PreToolUse hook can deny with a reason that steers to an alternative. Hooks run before other permission checks. | D1 research "PreToolUse Hooks" and "Permission evaluation order"; hooks docs (permissionDecision deny and reason) | OK | whyWrong 2 ("the fetch has already happened") is true of a post-hoc reviewer. |
| s3a-14 | product-detail | An interception hook can block calls above a threshold and route them to a human. The research example is the $500 refund. | D1 research "PreToolUse Hooks for Compliance Interception" | OK | |
| s3a-15 | product-detail | PostToolUse redacts before the model sees the result. A PreToolUse deny blocks the out-of-/reports path and names the allowed path. A stricter prompt, few-shot examples and a reviewer subagent are not guarantees. | D1 research "PostToolUse" and "PreToolUse" and "Programmatic Enforcement vs Prompt-Based Guidance"; hooks docs | OK | Keys [0,2] are correct. Docs note that a crashing hook callback lets the call proceed by default, so the guarantee assumes a working hook. This does not affect the keyed options. |
| s3a-16 | product-detail | With stale tool results, start a fresh session with a structured summary. Resume continues from stale context. A fork copies the stale history. | D1 research "Fresh Session with Structured Summary vs Resuming" and "Session Forking" | OK | whyWrong 3 (the model cannot reliably discount stale results) is consistent with the research's "hoping the model correctly discounts outdated tool output". |
| s3a-17 | product-detail | Resume the named session with --resume and tell Claude which file changed. A session persists the conversation, not the filesystem. | D1 research "Named Session Resumption" and "Informing Resumed Sessions About File Changes" | OK | |
| s3a-18 | product-detail | fork_session creates independent branches from a shared baseline, and neither affects the other. | D1 research "Session Forking for Divergent Exploration" | OK | |
| s3a-19 | judgement | Rename plus a clearer description is the fix for overlapping tool descriptions. A routing layer is over-engineered. Few-shot examples do not fix unclear descriptions. | D2 research "Tool description ambiguity/overlap and the rename/split fix" and "Tool description as the primary tool-selection signal"; guide Q2 reasoning as cited in rounds 1-2 | OK | Weakest distractor: option 4 (merge). whyWrong calls it "a valid design, but more work than needed". The guide's own Q2 treats consolidation the same way. The stem asks for the "best" two, and the research's recommended direction is rename or split. Option 4 is less defensible than the two keys. |
| s3a-20 | judgement | System prompt keyword wording can bias tool selection and override good descriptions. Fix the wording. | D2 research "System prompt keyword sensitivity and tool selection" | OK | |
| s3a-21 | product-detail | 18 tools hurts selection reliability. Tools outside the role invite misuse. Scope to 4-5 role tools. tool_choice "any" only forces a tool call. | D2 research "Tool-set size", "Tool misuse outside an agent's specialization" and "tool_choice configuration" | OK | whyWrong 3 ("nine tools each is still too many") goes slightly past the research, which gives 4-5 vs 18 as illustrative. It is not contradicted. |
| s3a-22 | product-detail | tool_choice "any" guarantees a tool call and the model chooses which. "auto" may return text. A forced named tool removes the choice. | D2 research "tool_choice configuration"; D4 research "tool_choice options" and "tool_choice any for guaranteed extraction" | OK | |
| s3a-23 | product-detail | Glob matches file names and Grep searches contents. Reading or concatenating everything fills the context. Grepping for "2025" does not filter on file name. | D2 research "Glob for file path pattern matching" and "Grep for content search"; tools-reference docs | OK | Docs say Glob is capped at 100 files per call with a truncation flag, and Claude can narrow the pattern. The stem says "find every transcript" among 500, so the cap could matter. The key still holds, because the truncation is flagged. The docs also say Grep takes a `glob` filter, so a single Grep is another valid route. The keyed option is a defensible best answer. |
| s3a-24 | judgement | Explicit categories beat "be conservative" and confidence-based language. Self-reported confidence is poorly calibrated. | D4 research "Explicit criteria over vague instructions" and "Limits of confidence-based filtering language"; D5 research "Unreliable complexity proxies" | OK | |
| s3a-25 | product-detail | A tool with an input_schema yields schema-compliant output read from tool_use. A prompt request is not a guarantee. Regex cleanup cannot fix broken content. Retries give no guarantee. | D4 research "Tool use with JSON schemas for guaranteed structured output" and "Semantic vs syntax errors" | OK | |
| s3a-26 | product-detail | The Batches API is cheaper (50%). Each request is independent and asynchronous. A tool loop cannot run inside one batch request. custom_id only correlates requests and results. | D4 research "Message Batches API fundamentals", "Batch API's lack of mid-request multi-turn tool calling" and "custom_id"; batch-processing docs ("each request handled independently", 50% cost reduction) | OK | All three wrong options state false facts, and whyWrong says so correctly. |
| s3a-27 | judgement | Lost-in-the-middle. Put a key-findings summary at the top and use section headers. | D5 research "Context rot and lost in the middle" and "Positional structuring" | OK | whyWrong 0 ("reading twice does not fix the position effect") is not in the research but is consistent with it. |
| s3a-28 | judgement | An upstream agent should return structured facts, citations and relevance scores, not verbose reasoning. | D5 research "Structured data over verbose reasoning for context-constrained downstream agents" | OK | |
| s3a-29 | judgement | An access failure and a valid empty result must be reported differently. Keys: a successful empty result, and a structured error with failure type, query and partial results. | D5 research "Distinguishing access failures from valid empty results", "Generic error statuses" and "Structured error context" | AMBIGUOUS | The keys are correct. The problem is distractor option 1 ("return an empty list for both cases and write the cause to a log file"). whyWrong 1 states as fact "The coordinator cannot read a log file". The research does not say this. The same file's s3a-07 gives the coordinator a Read tool, which contradicts it. Option 1's wrongness therefore rests on an unstated assumption. As written, it is not clearly wrong on its own terms: the cause is available out of band. The whyWrong may state a false fact, and the distractor may be arguably true. |
| s3a-30 | judgement | An aggregate accuracy figure can mask segment failures. Validate by document type and field with stratified samples, including high-confidence extractions. | D5 research "Aggregate accuracy metrics masking segment-level failures", "Stratified random sampling" and "Validating accuracy by document type and field segment" | OK | |

## Persisting issues

None carried over. Rounds 1 and 2 raised length giveaways (24, 26, 28, 08) and the s3a-15 overlap. Both were resolved in round 2 and are not re-raised here. The s3a-29 finding is new in this round. Rounds 1 and 2 checked option shape and keys, not the factual claims inside whyWrong text.

## Not checked

- I did not re-derive s3a-01 to 03 beyond comparing them to section 9 Q7-Q9, as instructed.
- Mechanical checks (schema, quotas, option-length ratios) were not re-run.
- Batch behaviour that a loop cannot continue mid-request rests on the D4 research file (guide 4.5-K3) plus the batch docs' "each request handled independently". I did not find a docs sentence that states it in those words.
- The `custom_id` ordering and correlation claims rest on the D4 research file. I did not locate the specific docs lines in the part of the batch page I read.
- No source was unreachable.
