# Evaluation — practice bank s2-a — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s2-a.json
- Checklist: practice-bank-eval-checklist.md (7 judgement items)
- Source of truth used: runs/claude-certified-architect-foundations/sources/exam-guide-v1.1.txt (sections 6 and 9, Q4-Q6), runs/claude-certified-architect-foundations/domain-map.md, research/claude-code-configuration-workflows.md (Domain 3 facts), and the brief runs/.../dispatch/practice-bank-brief.md. No web fetches were needed.
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct and defensible | PASS | All 30 keys agree with the guide bullets and research. Spot checks: 01 (user-level not shared, 3.1-K2), 02 (@import, 3.1-S2), 03 (rules/ split plus /memory, 3.1-S3/S4), 10 (paths: terraform glob, 3.3-S1), 12 (glob rule plus load-only-on-match, 3.3-K2/K3), 13 (**/*.test.tsx), 17 (3.5-S4 plus 3.5-K2), 19 (stop_reason, 1.1-S1), 22 (stale results, new session with summary, 1.7-K4), 23 (fork_session, 1.7-S2), 24 (4.1-S1 and S2), 26 (4.5-S1), 27 (5.1-S1 plus summary preserving values), 29 (5.3-S1/S3), 30 (5.5-K1/K2/S2). No distractor is equally defensible. Multi items 03, 12, 17, 24, 27 each have exactly 2 defensible keys. |
| 2 | Facts faithful, no invented features | PASS | Commands, skills, .claude/rules paths frontmatter, @import, directory-level CLAUDE.md, plan mode, fork_session, --resume, stop_reason, hooks, tool_use schema, Batches API 50%/24h all match the guide and research. Note only: items 03 and 04 say /memory shows which memory files are loaded. This matches guide bullet 3.1-S4 verbatim. The research file adds that /memory lists locations and /context shows what actually loaded. Not an invented feature, so not a defect. |
| 3 | Fits scenario and tagged task/domain | PASS | All items are decisions a Claude Code code-generation team faces. Tags match the bullets (e.g. 05 = 3.1 directory-level, 13 = 3.3, 16 = 3.5-S3, 21 = 1.5, 28 = 5.1-S3). Samples 07, 08, 09 carry their own guide task numbers (3.2, 3.4, 3.3), allowed by the brief. |
| 4 | Difficulty/style match: similar length, no giveaway | FAIL | The correct option is far longer than the distractors in several items, which is a test-taking cue the brief forbids ("no answer given away by length"). Clear cases: s2a-25 (correct about 145 chars vs about 70-80 for the others), s2a-29 (about 190 vs about 90-100), s2a-30 (about 190 vs about 85-90). Milder, same pattern: s2a-10, s2a-15, s2a-16, s2a-21, s2a-22. Otherwise stems are concrete with a single decision, 4 plausible distractors from real misconceptions, and no trick wording. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | All explanations and whyWrong entries agree with the keys, are plain, and have one entry per incorrect option. |
| 6 | No duplicate idea+situation | PASS | Near neighbours differ in situation: glob items 09/10/11/12/13 (tests, Terraform, GraphQL, migrations, glob depth); 14/15/17 (examples, tests-first, null cases); 22/23 (stale resume vs fork). |
| 7 | exam-guide items verbatim | PASS | s2a-07 (Q4), s2a-08 (Q5), s2a-09 (Q6): stems and options match guide section 9 exactly, keys A match, explanation and whyWrong content match the guide (Q6 text split from the guide's run-on layout into explanation and whyWrong). |

## Items to rework (checklist item 4 only)

- s2a-25, s2a-29, s2a-30: correct option is about 2x the length of each distractor. Needs length-balanced options.
- Lesser instances to balance at the same time: s2a-10, s2a-15, s2a-16, s2a-21, s2a-22.
- No change needed to keys, facts, tags, or the three guide samples.

## Persisting issues

None (round 1).

## Not checked

- Claude Code product docs were not re-fetched; Domain 3 facts were checked against the research file, which cites those docs.
- Mechanical checks (schema, quotas, spread) were taken as already verified by validate_bank.py.
