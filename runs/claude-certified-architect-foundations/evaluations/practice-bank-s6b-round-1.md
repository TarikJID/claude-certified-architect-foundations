# Evaluation — practice bank s6-b — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s6-b.json
- Checklist: course-builder practice-bank brief (runs/claude-certified-architect-foundations/dispatch/practice-bank-brief.md), judgement items 1-6 as given by the orchestrator
- Source of truth used: runs/claude-certified-architect-foundations/sources/exam-guide-v1.1.txt (read lines 1-1489: §3, §5 scenario 6, §6 all task statements, §9 sample Q1-Q6 for difficulty). Lines 1490+ (sample Q7-Q12) not read. domain-map.md and research/*.md not opened; fact checks were made against the §6 task-statement bullets.
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Every answer key correct; multi items have exactly `select` defensible options | PASS | All 30 keys match the §6 bullets. 4.2 items (01, 12, 19, 27): few-shot is the guide's answer. 4.4 (02, 09, 17, 22, 28): retry with error feedback, limits of retry, detected_pattern, calculated_total/stated_total and conflict_detected. 4.6 (03, 13, 24): independent instance, per-document pass plus integration pass, confidence routing. 5.x (04, 07, 11, 16, 18, 29, 30): conflict annotation, scratchpad, ask for identifiers, dates, manifest, subagent delegation, claim-source mappings. 2.2/2.4/1.x (05, 08, 10, 14, 15, 20, 21, 25, 26): structured errors, isolated subagent context, .mcp.json with env expansion, programmatic gate, MCP resources, community server. Multi items 06 [0,3], 13 [1,4], 17 [2,3], 23 [0,2] each have exactly two defensible options. Minor, not a defect: 23 option E (high self-confidence, spot check every field) is weakly related to the guide's stratified sampling of high-confidence extractions, but "every field" is not defensible. |
| 2 | Facts faithful to sources; no invented features | PASS | Each fact traces to a §6 bullet. isError, isRetryable and error category, .mcp.json with ${VAR}, ~/.claude.json, MCP resources for schemas, "Task" in allowedTools, detected_pattern, calculated_total/stated_total/conflict_detected, and scratchpad/manifest all appear in the guide. No invented API, SDK or Claude Code behaviour found. |
| 3 | Each item fits S6 and its tagged task statement/domain | PASS (with note) | Tags match content for all items. Item 23 is tagged 5.2, but the "route contradictory or ambiguous cases to human review under limited capacity" content is the §6 5.5 bullet, which is not allowed in a -b file. 5.2 is defensible through the multiple-matches bullet, so not a defect. Items 08, 20, 21, 26 and 29 are generic but still plausible for an extraction system. |
| 4 | Difficulty matches §9: realistic stem, one decision, 4 plausible similar-length options, no giveaways | FAIL | Systemic length giveaway. In nearly every single-answer item the correct option is the longest or clearly the most detailed and qualified one: 02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 14, 15, 16, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, about 25 of 26 singles. Only 01 breaks the pattern (its longest option is a distractor). The brief explicitly forbids answers given away by length, and "pick the longest" would score about 95% on the singles. Also, 23's options B (angry tone) and D (more than 50 pages) are weak, obvious distractors, though these are not blocking. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | All are short plain sentences, consistent with the keys, and whyWrong keys cover each wrong option. |
| 6 | No two items test the same idea in the same situation | PASS (with note) | Items 09 and 17 overlap: 09 has a policy_number only on a separate, un-uploaded schedule, and 17 option B has a PO number only on a separate, un-uploaded schedule. Both test "retry cannot recover absent information". They use different framings (one single item and one distractor in a multi item), and 17's option B is nearly the same scenario as 09. Optional to vary. The five few-shot items (01, 06, 12, 19, 27) and three 2.2 items (05, 15, 25) use distinct situations. |

## Required rework (item ids)

- Item 4 failure: rebalance option lengths so the correct option is not systematically the longest. Affected items: 02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 14, 15, 16, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30. Either shorten or generalise the correct option, or lengthen and qualify the distractors. Keys, tags and facts need not change.
- Optional (not blocking): vary 17 option B so it does not duplicate 09's situation. Strengthen 23 options B and D.

## Persisting issues

None (round 1).

## Not checked

- Sample questions Q7-Q12 (guide lines 1490+) were not read. Difficulty was compared against Q1-Q6 only.
- domain-map.md and research/*.md were not opened. Facts were checked against the exam guide §6 only. No fact looked beyond the guide.
