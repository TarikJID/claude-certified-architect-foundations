# Evaluation — practice bank s3-a (Multi-Agent Research System) — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s3-a.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items)
- Source of truth used: sources/exam-guide-v1.1.txt (section 9 Q7-Q9, section 6 task statements, 4.5/5.1/5.3/5.5 bullets), domain-map.md, research/agentic-architecture-orchestration.md, research/tool-design-mcp-integration.md, research/context-management-reliability.md. No web fetch needed. The prompt-engineering research file was not opened. Items 24 and 25 (4.1, 4.3) were checked against the guide bullets and the domain map only.
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible options | PASS | Every key agrees with the guide bullets and research. Multi items: 06 [1,3], 11 [0,2], 15 [1,4], 19 [2,3], 29 [0,3] each have exactly 2 defensible options. Minor: s3a-19 option 4 (merge into one tool) is a "valid but more effort" idea per the guide's own Q2 reasoning. It is still a defensible distractor, because the stem says "best". s3a-06 options 1 and 3 overlap in substance but are both needed. |
| 2 | Facts faithful to sources; no invented features | PASS | Task/allowedTools (1.3-K1), AgentDefinition (K3), parallel Task calls (S3), PostToolUse and PreToolUse interception hooks, --resume and fork_session, stop_reason, tool_choice any/auto/forced, Glob (names) vs Grep (contents), batch API no mid-request tool execution and custom_id, lost-in-the-middle, and stratified sampling all match the research files. No invented flags or APIs found. |
| 3 | Each item fits its scenario and its tagged task statement/domain | PASS | Tags match the bullets. s3a-01 is tagged 1.2 as the allowed sample exception. s3a-23 (2.5) is acceptable: a document-analysis subagent over a transcript folder, and Glob vs Grep is 2.5-K1/K2. s3a-26 (4.5) is acceptable: a manager proposes batching the coordinator's tool loop, which is 4.5-K3. s3a-30 (5.5) is a loose but acceptable fit, since it is claim extraction in the research pipeline. |
| 4 | Difficulty matches section 9: concrete situation, one decision, similar-length options, real-misconception distractors, no length/word giveaway | FAIL | Length giveaways. s3a-24: the correct option C is about 30 words against 13-17 for the others. s3a-26: the correct option A is about 33 words against about 14 for the others. Weaker cases: s3a-28 (B about 25 vs 10-16) and s3a-08 (B about 22 vs 12-14). The correct option is also the longest in roughly 9 of the 25 original items (04, 08, 10, 13, 21, 24, 26, 28, 30). Also s3a-15 has an abstract stem with no concrete production situation or data, unlike the section 9 samples. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every item has whyWrong keys for exactly the incorrect options, in plain short sentences, consistent with the keys. The sample items' guide explanations are split correctly into explanation and whyWrong. |
| 6 | No two items test the same idea in the same situation | FAIL | s3a-15 (multi) repeats two earlier items as its correct options. Option 1 (blocklist of fetch domains) is the situation of s3a-13. Option 4 (dates from three tools converted to one format) is the situation of s3a-12. Other similar pairs differ enough in situation: 04/05 (loop exit), 13/14 (hook blocking), 16/17/18 (session handling). |
| 7 | source "exam-guide" items verbatim from section 9, with key and explanation matching | PASS | s3a-01/02/03 stems and options are character-for-character the same as Q7/Q8/Q9 (checked against lines 1506-1582 of the guide). Keys are B/A/A, which is 1/0/0 zero-based. Explanations match the guide, with the per-option text moved into whyWrong. |

## Defects requiring rework (ids)

- s3a-24 and s3a-26: the correct option is clearly the longest (2x or more), a length giveaway. Rebalance option lengths. s3a-28 and s3a-08 are borderline and could be rebalanced in the same pass. Consider the correct-is-longest pattern across the file.
- s3a-15: it duplicates the situations of s3a-12 and s3a-13 and has no concrete production situation. Replace it, or reframe it with a different situation.

## Persisting issues

None (round 1).

## Not checked

- Mechanical checks (schema, quotas, index spread) were taken as done by validate_bank.py, per the orchestrator.
- I did not open the prompt-engineering research file. s3a-24 and s3a-25 were checked against the exam guide 4.1/4.3 bullets and the domain map only. Both agree with those bullets.
