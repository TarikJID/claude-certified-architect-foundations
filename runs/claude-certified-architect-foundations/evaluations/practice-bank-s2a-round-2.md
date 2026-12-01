# Evaluation — practice bank s2-a — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s2-a.json
- Checklist: practice-bank-eval-checklist.md (7 judgement items)
- Source of truth used: runs/claude-certified-architect-foundations/sources/exam-guide-v1.1.txt (task statements 3.1-3.5, 1.7, 5.3, 5.5; section 9 Q4-Q6), the round-1 verdict, and the brief. No web fetches.
- Repeat round: yes (round 1 verdict: practice-bank-s2a-round-1.md, REWORK on item 4 only)
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct and defensible | PASS | Keys unchanged from round 1. Re-read every rewritten option set, esp. 10, 15, 16, 21, 22, 25, 29, 30. In each, the key is still the single best answer. 25: regex-strip-and-retry, few-shot JSON and a repair call are each weaker than a forced tool with schema. 29: local retry plus structured error context (5.3) beats fake-success, restart-all and read-log-afterwards. 30: stratified, per-segment measurement (5.5) beats dropping review, a 90% self-reported threshold, and re-rating twice. 21: hook beats stronger prompt, few-shot and post-run reviewer. 22: new session with summary beats resume (with or without a changed-file list) and fork. No lengthened distractor became defensible. Multi items 03, 12, 17, 24, 27 still have exactly 2 defensible keys. |
| 2 | Facts faithful, no invented features | PASS | No lengthened distractor states a correct fact that undermines the key. Distractor additions (for example 30-B "re-check accuracy after a month", 29-C "restart all four", 21-D "reviewer subagent after run") are wrong approaches, not true-but-different claims. Feature claims (paths globs, @import, /memory, fork_session, --resume, stop_reason, hooks, tool_use schema, Batches 50%/24h) match the guide. |
| 3 | Fits scenario and tagged task/domain | PASS | Tags unchanged and still match the bullets. Samples 07/08/09 keep their guide task numbers (3.2, 3.4, 3.3). |
| 4 | Difficulty/style match: similar length, no giveaway | PASS | Round-1 giveaway resolved. s2a-25 options now about 95-105 chars each (was about 145 vs 70-80). s2a-29 about 105-135 (was about 190 vs 90-100), with the correct option no longer a clear outlier. s2a-30 about 100-115 (was about 190 vs 85-90). Lesser items 10, 15, 16, 21, 22 are also balanced; in 01, 02, 04 and 26 the correct option is not the longest. No repeated-stem-word or trick-wording issues seen. Builder-reported grammar slip in s2a-29 D ("all four subagents have finished its work"): a number/pronoun mismatch in a distractor. It is cosmetic, does not point to the key, and is not a giveaway or a factual defect. Not a REWORK ground. Optional polish only. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | whyWrong re-matched against each rewritten option: 25 (0 strip/retry, 1 examples, 3 repair call), 29 (1 hidden failure, 2 wasted work, 3 post-hoc log), 30 (0 aggregate masks, 1 uncalibrated confidence, 3 re-rating), 21 (0/2/3), 22 (0/1/3), 10, 15, 16 all correspond to their options. One entry per incorrect option. |
| 6 | No duplicate idea+situation | PASS | Unchanged from round 1; rewrites did not collapse any two items into the same situation. |
| 7 | exam-guide items verbatim | PASS | Re-compared s2a-07, 08, 09 stems, options, keys, explanations and whyWrong with guide section 9 Q4, Q5, Q6 (lines 1430-1489+). Stems and all four options match exactly. Key A matches. Content of explanation and whyWrong matches. |

## Persisting issues

None. The round-1 issue (correct option noticeably longer in s2a-25, 29, 30, and milder in 10, 15, 16, 21, 22) is resolved.

## Not checked

- Claude Code product docs not re-fetched; Domain 3 facts rely on the guide and the research file as in round 1.
- Character counts are my estimates by reading; the orchestrator's validate_bank.py length check was taken as already passed.
- Round-1 option text was not re-read (no copy available to me); I judged the current text on its merits and by the orchestrator's keydiff statement that keys and stems are unchanged.
