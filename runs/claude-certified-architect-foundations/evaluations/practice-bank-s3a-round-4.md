# Evaluation — practice bank s3-a — fact-check round 4 (s3a-06 and s3a-29 only)

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s3-a.json (items s3a-06, s3a-29, as scoped by the orchestrator)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md
- Source of truth used:
  - runs/claude-certified-architect-foundations/research/context-management-reliability.md (D5), opened and read through task 5.3 and beyond
  - Round 3 verdict (runs/claude-certified-architect-foundations/evaluations/practice-bank-s3a-round-3.md), read only, not modified
  - The D1 research file (agentic-architecture-orchestration.md) was not re-opened this round. The s3a-06 checks rest on the D5 file, which carries the same stateless-API and tool_use/tool_result facts. Round 3 had already marked the D1 mapping OK.
  - No web sources were fetched. The two items need no external product docs beyond what the D5 research states.
- Repeat round: yes (round 3 flagged s3a-29 AMBIGUOUS and s3a-06 as an advisory note)
- Verdict: PASS

## Checklist results

| id | type | claim(s) checked | source(s) | result | note |
|----|------|------------------|-----------|--------|------|
| s3a-29 | judgement | Keys [0,3] are exactly the two defensible options. Option 1's whyWrong now reads: "The result the coordinator receives would still look the same in both cases. The failure signal must be in the returned result itself, not in a side channel." | D5 research 5.3: "Distinguishing access failures from valid empty results" (the access failure and the valid empty result must be reported differently, and collapsing both into one "no results" response removes the information the coordinator needs). "Structured error context" (the failure type, the attempt and partial results are returned to the coordinator). "tool_result / is_error mechanics" (the failure is reported in the returned tool_result). | OK | The round 3 problem was the unsupported claim that the coordinator cannot read a log file. That claim is gone. The new reason is supported: option 1 returns an identical empty list for both cases, so the coordinator's input is still ambiguous. The "not in a side channel" sentence matches the research's framing that the distinction lives in the returned result. It adds no outside fact and does not contradict the research. Option 0 is the research's `status: success, result_count: 0` pattern. Option 3 is the structured-error pattern. Option 2 is the generic-status anti-pattern (5.3-K3). Option 4 is the full-termination anti-pattern (5.3-K4). Only 0 and 3 are defensible. |
| s3a-06 | product-detail | The new stem says the loop "rebuilds each request from only the original question and the latest round's tool calls and results, and it drops all earlier rounds". The stem must be accurate, because tool calls travel with their results. Keys [1,3] must remain exactly right. | D5 research "Full conversation history and the stateless Messages API" (every request must carry the full history; the API is stateless). D5 prerequisite "Messages API request/response structure" (a tool_result block must immediately follow the tool_use block it answers). | OK | The round 3 note was that the old stem ("original question plus newest tool result") lacked the matching tool_use block, which the API requires. The new stem includes "tool calls and results", so it is now consistent with the API structure. Key 1 (append the assistant turn with its tool calls, then the tool results) matches the tool_use/tool_result rule. Key 3 (send the full accumulated history every request) matches the stateless-API concept. Option 0 (a prompt line cannot supply missing history), option 2 (a cap hides the symptom) and option 4 (a fixed sequence abandons model-driven control) are each wrong and none is accidentally true. Keys [1,3] are exactly right. |

## Mechanical confirmation

- The JSON file's current text for both items was read directly. The s3a-06 stem and the s3a-29 option 1 whyWrong match the changed text described by the orchestrator. Keys are [1,3] and [0,3], unchanged.
- The explanations in both items were read. Neither states a false fact.

## Persisting issues

None. The round 3 finding on s3a-29 (the whyWrong for option 1 asserting that the coordinator cannot read a log file) is resolved. The round 3 advisory on s3a-06 (the stem implying a result without its tool call) is resolved.

## Not checked

- Items other than s3a-06 and s3a-29 were not re-evaluated. Their round 3 results (OK) stand on the orchestrator's mechanical check that nothing else changed. I did not diff the rest of the file myself.
- I did not re-run the validator or the length-balance check. I relied on the orchestrator's report of PASS.
- I did not re-open the D1 research file this round, as noted above.
