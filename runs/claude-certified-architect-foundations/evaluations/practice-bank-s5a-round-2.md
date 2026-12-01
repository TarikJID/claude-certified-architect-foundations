# Evaluation — practice bank s5-a (course-builder) — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s5-a.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items); contract dispatch/practice-bank-brief.md incl. Amendment 1
- Source of truth used: sources/exam-guide-v1.1.txt (section 9 Q10-Q12 re-read, lines 1589-1656); research/claude-code-configuration-workflows.md (3.1, 3.3, 3.5, 3.6 concepts, incl. the /memory vs /context note); round-1 verdict; web search on Claude Code memory docs (/memory and /context)
- Repeat round: yes
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Every answer key correct / single best | PASS | Keys unchanged from round 1 and re-checked against the rewritten options. In all 21 changed items the key is still the one best answer and no rewritten distractor became defensible. Examples: s5a-04 (the "apply only to Terraform" line in root CLAUDE.md still loads every time), s5a-13 (confidence score or keyword lookup does not define severity levels), s5a-23 (20 smaller batches still run the bad prompt), s5a-20 (custom_id and follow-up turns are not supported inside a batch request). Multi items s5a-05 [0,2], 15 [0,2], 19 [2,4], 21 [0,3] each have exactly two defensible options. s5a-03: key /memory is kept. The research file says /memory lists memory-file locations and /context confirms what actually loaded. The guide bullet 3.1-S4 and the Claude docs both name /memory for viewing loaded memory files. No option offers /context, and the other three (/compact, asking the model to recite its prompt, git history) are clearly wrong. So the item is correct and unambiguous. Advisory only: the stem's word "actually loaded" and the explanation "shows which memory files are loaded" are slightly looser than the research note. This is not a defect. |
| 2 | Facts faithful; no invented features | PASS | Concrete claims match the guide and research (glob semantics, path-scoped loading, @import, interview pattern, input/output examples, batch limits, -p flag). The invented `.claude/config.json` / `reviewCriteria` (s5a-01) and the `--batch` / `CLAUDE_HEADLESS` options (sample s5a-28) appear only as wrong options and whyWrong says so. Rewritten distractors (/compact, tool_choice auto, PostToolUse hook, fork_session, custom_id) are real features used accurately. |
| 3 | Fits scenario and tagged task/domain | PASS | Unchanged from round 1 (D1 3, D3 11, D4 15, D5 1). The s5a-15 stem now carries data ("About 40%...") and stays on task 4.1. |
| 4 | Difficulty/style: similar length, no giveaway | PASS | The orchestrator's validate_bank.py already passes the Amendment 1 limits in both directions. I eyeballed the rewritten items and the round-1 pattern, where the key is clearly the longest by 40-100%, is gone. Distractors now carry comparable concrete detail and reason clauses (e.g. s5a-02, 07, 09, 11, 12, 13, 17, 23, 26, 27). Stems are concrete with data, one decision each, and distractors reflect real misconceptions. Minor observation, not a defect: s5a-14 distractors B/C/D all begin "Check that comments are accurate" while the key does not. That makes the key the odd one out, but it does not point at the key through length or reused stem words. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Each item has one whyWrong per incorrect index. The whyWrong texts match the rewritten options (checked the 21 changed items, e.g. s5a-04 option 1 "user-level file loads for every session", s5a-12 option 2, s5a-20 options 2 and 3). All agree with the keys. |
| 6 | No two items test same idea in same situation | PASS | Items are distinct. s5a-11, 13 and 15 overlap thematically as noted in round 1, but s5a-15 now has its own situation data and is a multi item. Not a defect. |
| 7 | source "exam-guide" items verbatim | PASS | s5a-28, 29, 30 stems and all four options re-compared against section 9 Q10, Q11, Q12 (guide lines 1589-1656). They match exactly, keys are A/A/A, and explanations and whyWrong are the guide's text, condensed. |

## Persisting issues

None. The only round-1 defect (item 4, correct option systematically longest) is resolved. It is confirmed by the orchestrator's mechanical check and by my spot check of the rewritten options. The round-1 advisory on s5a-03 (/memory vs /context) was reviewed as asked and judged acceptable. The round-1 advisory on s5a-15 (no concrete data in stem) is also fixed.

## Not checked

- I did not recount option lengths for all 30 items myself. I relied on validate_bank.py (orchestrator-reported PASS) for the exact Amendment 1 thresholds and spot-checked by eye.
- Only the D3 research file was opened. D4, D1 and D5 facts were verified against the exam guide, which states each of them explicitly.
