# Evaluation — practice bank s1-a (S1 Customer Support Resolution Agent) — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s1-a.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items), contract runs/.../dispatch/practice-bank-brief.md incl. Amendment 1
- Source of truth used: runs/.../sources/exam-guide-v1.1.txt (section 9 Q1-Q3 re-read for verbatim comparison; section 6 bullets for 5.2, 5.3, 5.5, 2.5 re-read). Round-1 verdict read for context.
- Repeat round: yes (round 1 verdict: REWORK, for option-length giveaway only)
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible options | PASS | Keys unchanged since round 1. I re-read all 30 items' rewritten options for defensibility. No lengthened distractor became defensible. Spot reasoning: 06 (raised cap of 50 is still an arbitrary main stop; only D uses end_turn plus a backstop); 14 (full restart, silent resume and fork-without-telling all fail to name the changed records; only B does); 16 (retry wrapper still leaves the vague tool); 22 (Glob cannot find text, so C is not a valid anchor approach); 23 (A and C are both vague wording changes, D is a top-10% quota; only B gives criteria); 29 (A and D are the anti-patterns in 5.3, B is the generic-status anti-pattern); 30 (C, a month of full review, does not segment by case type). Multi items 08 (1,3), 12 (0,3), 20 (2,4), 25 (0,2) each still have exactly two defensible options. |
| 2 | Facts faithful; no invented features | PASS | No distractor states a fact that is actually correct. The false facts sit in the distractors and match the guide's anti-patterns: 08 option 0 (subagents inherit history, false), 18 option 2 (a classifier that still exposes all 18 tools), 22 option 2 (Glob matches paths, not file content). Feature claims (stop_reason, Task/allowedTools, PostToolUse and outgoing-call hooks, --resume, fork_session, tool_choice any, Read+Write fallback for Edit, Grep on exported names, Message Batches, nullable fields) match guide section 6. |
| 3 | Items fit scenario and tagged task/domain | PASS | Tags and stems unchanged since round 1; the rewrites keep each item on its tagged idea. |
| 4 | Difficulty/style: similar-length options, no giveaway by length or repeated stem words | PASS | By eye, the round-1 giveaway is gone. Round-1 worst cases are now balanced: 29 (all four options are one clause of roughly 90-110 chars, and the key lists failure type/query/partial results/alternatives without being far longer), 26 (D no longer stands out against A-C, which now carry equal reason clauses), 23 (A-D all about 95-110 chars). 11, 16, 18, 21, 30 and 06 also read balanced. Distractors now have the same level of concrete detail and a plausible reason clause. No stem-word echo that identifies the key. Item 17 A mentions "order-age boundary", which echoes the stem's policy only mildly and does not single out the key. The orchestrator's validate_bank.py length limits (Amendment 1) were reported PASS; I did not recompute them. |
| 5 | Explanation and whyWrong plain, short, correct, agree with the key | PASS | Checked each whyWrong entry against its option's new text in the 23 rewritten items. They still match. 06[0] (cap raised, still an arbitrary main stop), 11[1] (nightly reversal), 13[2] (asks the customer to confirm), 17[3] (forced tool_choice), 18[3] (alphabetical sort as "most used first"), 23[0/2/3] (more conservative, certain wording, top 10% of scores), 26[1/2] (customer restates, full transcript re-read), 27[1-3], 29[0-3], 30[1/2]. Each entry has one for every incorrect option and all are plain and short. |
| 6 | No two items test the same idea in the same situation | PASS | Situations unchanged; rewrites did not create overlaps. |
| 7 | source "exam-guide" items verbatim from section 9 | PASS | s1a-01, 02 and 03 stems and all four options re-compared word for word against guide Q1, Q2 and Q3; keys A, B, A match. Explanations are paraphrases of the guide rationale and agree with it. |

## Persisting issues

None. The round-1 issue (correct option visibly the longest, in items 29, 26, 23, 11, 16, 18, 21, 30, 06) is no longer present.

## Not checked

- research/*.md files were not opened (I only compared feature claims against the exam guide). The guide covers every feature the items use. This was also noted in round 1.
- Option lengths were judged by eye. Strict-longest counts and mean ratio were not recomputed. I relied on the orchestrator's validate_bank.py result for those.
- I did not diff against the round-1 file, so which 23 items changed was taken from the orchestrator's note. I reviewed all 30 items' options regardless.
