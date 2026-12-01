# Evaluation — practice bank s5-a (course-builder) — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s5-a.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items), contract: dispatch/practice-bank-brief.md
- Source of truth used: sources/exam-guide-v1.1.txt (sections 6 and 9, read in full); research/claude-code-configuration-workflows.md; domain-map.md (header only); https://code.claude.com/docs/en/memory (fetched to verify glob semantics for s5a-06 and the /memory claim)
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Every answer key correct / defensible | PASS | All 30 keys checked against the guide and research. No second option is equally defensible. s5a-06: the Claude docs glob table says `src/components/*.tsx` matches files "directly in ... not in subfolders" and the guide's Exercise 2 uses `src/api/**/*`, so `src/api/*` missing `orders/v2/handler.ts` is right and `src/api/**/*` is the fix. s5a-22: 4+24=28 <= 30 and 8+24=32 > 30 (also matches guide 4.5-S2). s5a-21: 8000-240=7760 and 240/8000=3% are both correct. Multi items s5a-05 [0,2], s5a-15 [0,2], s5a-19 [2,4] and s5a-21 [0,3] each have exactly 2 defensible options. |
| 2 | Facts faithful; no invented features | PASS | Concrete claims match the guide (3.1, 3.3, 3.5, 4.1, 4.3, 4.5, 1.3, 1.5, 1.7, 5.1) and the D3 research file. The invented `.claude/config.json` and `reviewCriteria` in s5a-01 appear only as a wrong option, and the whyWrong says so. Advisory only, not a defect: s5a-03 follows guide bullet 3.1-S4 ("/memory ... verify which memory files are loaded"). The research file says `/context` is what shows which files actually loaded. The key follows the guide, which is the exam authority, and no option offers /context. |
| 3 | Fits scenario and tagged task/domain | PASS | Tags match content. s5a-24, 25, 26 (D1: 1.7, 1.5, 1.3) and s5a-27 (D5: 5.1) are framed inside CI review or test-investigation settings. Counts: D1 3, D3 11, D4 15, D5 1. Odd task statements only, plus the sample 3.6 and 4.6. |
| 4 | Difficulty/style matches section 9: similar-length options, no giveaway by length | FAIL | Systematic length giveaway. In about 20 of the 27 original single-answer items, the correct option is clearly the longest, often 40-100% longer than the distractors. Examples: s5a-02 C (~170 chars vs ~85-100), s5a-27 D (~120 vs ~45-55), s5a-23 C, s5a-26 C, s5a-17 D, s5a-11 B, s5a-09 A, s5a-24 A, s5a-12 D, s5a-13 C. Also s5a-03, 07, 08, 14, 16, 20, 25. The brief says "similar length" and "no answer given away by length". The guide samples s5a-28 to 30 are exempt as verbatim. Otherwise the stems are concrete and carry data, and the distractors reflect real misconceptions. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every item has an explanation and one whyWrong per incorrect index (e.g. s5a-06 whyWrong 0/1/3, s5a-21 1/2/4). Texts are short plain sentences and agree with the keys. |
| 6 | No two items test same idea in same situation | PASS | Items are distinct. Advisory only: s5a-11, s5a-13 and s5a-15 overlap thematically. s5a-15 combines "explicit report/skip criteria" (s5a-11) with "code example per severity level" (s5a-13), and repeats the "only report when confident" distractor. s5a-15 has no concrete data in its stem. This is not enough on its own for REWORK. |
| 7 | source "exam-guide" items verbatim | PASS | s5a-28/29/30 stems and all four options match section 9 Q10/Q11/Q12 exactly. Keys are A, A, A, as in the guide. Explanations are the guide's text, condensed. whyWrong entries paraphrase the guide's per-option reasons. |

## Persisting issues

None (round 1).

## Not checked

- Only research/claude-code-configuration-workflows.md was read. Other research files were not opened (I could not list the directory). D4/D5/D1 claims were verified against the exam guide, which states each of those facts explicitly.
- Whether the length bias also exists in the other banks was out of scope.

## Rework scope (ids)

Item 4 only. Rebalance option lengths so the correct option is not systematically the longest. Affected: s5a-02, 03, 07, 08, 09, 11, 12, 13, 14, 16, 17, 20, 23, 24, 25, 26, 27. Keys must not change meaning.
