# Evaluation — practice bank s2-b (course-builder) — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s2-b.json
- Checklist: orchestrator's judgement checklist (6 items) built on the "Done when" in runs/claude-certified-architect-foundations/dispatch/practice-bank-brief.md
- Source of truth used: runs/claude-certified-architect-foundations/sources/exam-guide-v1.1.txt (read lines 1-1489: §5 scenarios, §6 all task statements, §9 samples Q1-Q6). domain-map.md and research/*.md were not opened; the guide's §6 text covered every fact tested. No web fetches.
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible options | PASS | All 30 keys match §6. 3.2 items (01-06) match context: fork, allowed-tools, argument-hint, ~/.claude/skills with a different name, and skills vs CLAUDE.md. 3.4 items (07-12) match direct execution vs plan mode vs Explore. 3.6 items (13-18) match -p, --output-format json with --json-schema, independent review, prior findings, existing tests in context, and CLAUDE.md standards plus fixtures. D1, D4 and D5 keys match 1.2, 1.4, 1.6, 4.2, 4.4, 4.6, 5.2, 5.4 and 5.6. The multi items (06, 12, 18, 26, 29) each have exactly two defensible options. No item has an equally defensible alternative. |
| 2 | Facts faithful; no invented features | PASS | Only features named in §6 are used: context: fork, allowed-tools, argument-hint, -p, --output-format json, --json-schema, detected_pattern, /compact, Explore subagent, scratchpad. Nothing invented. Item 02's "keep rebasing" is reasoning, not a product claim. |
| 3 | Each item fits S2 and its tagged task and domain | PASS (note) | Tags match the content. Note: items 13, 14, 16, 17 and 18 are explicitly CI-pipeline situations, which is S5's scenario text rather than S2's. The brief's quotas force 18 D3 items from only 3.2, 3.4 and 3.6, with at most 6 each, so this is brief-driven and not marked as a defect. Items 19-21 use an Agent SDK coordinator, which is a stretch for S2 but acceptable. |
| 4 | Difficulty matches §9: concrete situation, one decision, plausible similar-length options, no giveaways | FAIL | s2b-23: the correct option 0 ("Map the code structure first, identify high-impact areas, and build a prioritized plan that adapts as dependencies appear") is about twice as long as the three distractors, and it is near-verbatim from the guide. This is a clear length giveaway. Minor, not blocking: s2b-18 options 1 (personal editor settings) and 3 (CI login credentials) are not plausible distractors, which makes the multi item easy. s2b-20 option 3 and s2b-07 option 1 are also weak. |
| 5 | Explanation and whyWrong plain, short, correct, and agree with the key | PASS | Every whyWrong key set matches the wrong options. Texts are short and plain and consistent with the keys. In s2b-03, "option B" in whyWrong[3] correctly refers to index 1. |
| 6 | No two items test the same idea in the same situation | FAIL | s2b-26 combines the ideas of s2b-15 (independent review instance vs same-session self-review) and s2b-22 (per-file passes plus a cross-file pass for a 12-14 file multi-file review). It is a near-duplicate of both. s2b-29 (subagents isolate verbose exploration output, large-codebase discovery filling the main context) repeats the idea of s2b-09 (Explore subagent isolating verbose discovery on a large codebase). The remaining overlaps (07/11/12 direct vs plan, 01/06 fork) use different situations and are acceptable. |

## Items to rework
- s2b-23: option lengths are unbalanced, with the correct option far longer. Rebalance the lengths.
- s2b-26: duplicates s2b-15 and s2b-22. Replace it with a different 4.6 idea or a different situation. For example, use the verification pass where the model self-reports confidence per finding, which is in §6 4.6, or make it a clearly distinct scenario.
- s2b-29: duplicates the s2b-09 idea. Change the situation or the tested idea. For example, use a scratchpad or summary-injection handoff between exploration phases, or crash-recovery manifests (5.4).
- Optional, non-blocking: strengthen the weak distractors in s2b-18.

## Persisting issues
Not applicable (round 1).

## Not checked
domain-map.md and research/*.md were not opened. The §6 text of the exam guide was sufficient for every fact in the file. The guide's §9 Q7-Q12 were not read, since only the scenario 2 samples (Q4-Q6) were needed for the difficulty comparison. The mechanical checks (counts, schema, quotas) were skipped as instructed.
