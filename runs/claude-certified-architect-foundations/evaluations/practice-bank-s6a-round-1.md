# Evaluation — practice bank s6-a — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s6-a.json
- Checklist: course-builder practice-bank brief (judgement items 1-6), /home/user/claude-certified-architect-foundations/runs/claude-certified-architect-foundations/dispatch/practice-bank-brief.md
- Source of truth used: exam-guide-v1.1.txt (read §1-§6 task statements 1.1, 1.3, 1.5, 2.1, 2.3, 2.5, 4.1, 4.3, 4.4, 4.5, 5.1, 5.3, 5.5, §5 scenario 6, and §9 samples Q1-Q6 for style). domain-map.md and research/*.md were not opened; every fact checked was already stated in the guide's own knowledge/skill bullets.
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Every answer key correct; multi items have exactly `select` defensible options | PASS | All 30 keys match the guide bullets. Single items 01-08, 10-16, 18-21, 23-26, 28-30 each have one defensible option. Multi items: 09 [1,3] (scoped tool set, plus a scoped cross-role tool with complex cases routed through the coordinator, per 2.3), 17 [0,2] (calculated_total vs stated_total per 4.4, plus a code-level sum check), 22 [0,3] (custom_id, and no mid-request tool calls in batch per 4.5), 27 [1,4] (local recovery of transient errors, structured error upward per 5.3). The wrong options in each are clearly wrong. s6a-20: only the 4-hour option guarantees 30 hours (4+24=28; 8+24=32; 12+24=36; 24+24=48), which matches the guide's 4.5 skill, so it has one defensible answer. |
| 2 | Facts faithful to sources; no invented features | PASS | stop_reason "tool_use"/"end_turn", allowedTools "Task", PostToolUse normalization, tool_choice auto/any/forced, Grep vs Glob, the 50% / 24-hour / no-SLA batch facts, custom_id, no multi-turn tool calling in batch, "other"+detail and "unclear" enums, nullable fields, format normalization, lost-in-the-middle, case-facts block, trimming 40+ fields to 5, stratified sampling, and field-level confidence calibrated on a labeled set all match the guide. No invented API, SDK or Claude Code features found. |
| 3 | Each item fits S6 and its tagged task statement/domain | PASS | Tags match content for all 30. Weaker S6 fit but acceptable: s6a-10 (Claude Code rename in a repo), s6a-02 and s6a-08 (coordinator/subagent and 18-tool framing in an extraction system), s6a-24 ("analyst review session"). I did not treat these as defects. |
| 4 | Difficulty matches §9: concrete situation, one decision, 4 plausible options of similar length, no giveaway by length or repeated stem words | FAIL | Systematic length giveaway. In almost every single-answer item the correct option is the longest, often by 2x or more, while the distractors are short one-clause options. Worst cases: s6a-05 (correct is about 150 chars, others 55-95), s6a-07, s6a-11 (correct about 190 chars vs about 55 for the others), s6a-21, s6a-24, s6a-26, s6a-28, s6a-29, s6a-30 (correct about 190 chars vs about 75). Also clearly longest: s6a-01, s6a-12, s6a-15, s6a-16. A test-taker could score well by always picking the longest option. Minor stem-word echoes: s6a-07 (correct option repeats extract_metadata and tool_choice), s6a-26 ("OCR call attempted"). Situations, stems and distractor quality are otherwise good (misconceptions, over-engineering, wrong-problem fixes). |
| 5 | Explanation and whyWrong plain, short, correct, agree with the key | PASS | All explanations are 2-3 plain sentences. Each whyWrong key matches an incorrect option and agrees with the key. No contradictions found. Minor wording nit, not a defect: s6a-15 option 2 says "regular expression that rejects numbers not in your PO database", which is a database lookup, not a regex. |
| 6 | No two items test the same idea in the same situation | FAIL | s6a-26 and s6a-27 test the same idea in the same situation: an OCR-using subagent hits timeouts, and the answer is to return a structured error with failure type, attempted action and partial results rather than a generic "extraction unavailable" status or an empty-success result. Both contain a generic "extraction unavailable" distractor and an empty-list-as-success distractor. s6a-27 adds only the local-retry point. All other pairs (08/09, 06/07, 11/12/13, 28/29/30, 19/21/22) differ in situation or idea. |

## Defects requiring rework (ids)

- Length giveaway (correct option systematically the longest): strongest in s6a-05, 07, 11, 21, 24, 26, 28, 29, 30. Also present in 01, 12, 15, 16. Options need to be balanced in length across the file.
- Duplicate idea and situation: s6a-26 and s6a-27. One should be given a different situation or tested idea.

## Persisting issues

Not applicable (round 1).

## Not checked

- domain-map.md and research/*.md were not opened. The guide was sufficient for every fact in this file.
- Guide §9 Q7-Q12 (lines 1490 onward) were not read. Q1-Q6 were enough to judge style and difficulty.
- Duplication against the other bank files (s6-b and other scenarios) was out of scope for this round. Only within-file duplication was checked.
