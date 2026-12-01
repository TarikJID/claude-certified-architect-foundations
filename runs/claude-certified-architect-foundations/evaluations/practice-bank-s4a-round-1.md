# Evaluation — practice bank s4-a (course-builder) — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s4-a.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items)
- Source of truth used: sources/exam-guide-v1.1.txt (task statements 1.x-5.x, section 9 samples Q1-Q6), research/agentic-architecture-orchestration.md (D1 facts: stop_reason, tool results, Task/allowedTools, context passing, parallel spawn, PostToolUse, PreToolUse, --resume, fork_session, stale-session handling), domain-map.md header. No external URLs fetched.
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct | PASS | All 30 keys agree with the guide and research. Multi items 04 [0,3], 09 [1,2], 15 [1,4], 19 [0,2], 23 [2,3] have exactly two defensible answers each. No item has a rival option that is equally or more defensible. |
| 2 | Facts faithful, no invented features | PASS | D1 items match the research file: stop_reason tool_use/end_turn (01), tool_result appended (02), Task in allowedTools (03), parallel Task calls and explicit context (04), PostToolUse normalization (05), hooks as deterministic enforcement (06), --resume, fork_session and fresh-session-with-summary (07-09). D2/D3/D5 claims match guide section 6 (2.1, 2.3 tool_choice, 2.5 Grep/Glob/Edit/Read+Write fallback, 3.1 /memory, @import, .claude/rules, 3.3 paths glob, 3.5, 5.1, 5.3, 5.5). No invented flags or features found. |
| 3 | Fit scenario and tagged task/domain | PASS | All items are dev-productivity situations (code exploration, legacy code, onboarding, scaffolding). Tags match content. Items 29 and 30 sit slightly outside the "developer" setting but are valid S4 decisions tagged 5.3 and 5.5. |
| 4 | Difficulty/style: no length or wording giveaway | FAIL | The correct option is clearly the longest, with a more detailed list-style wording, in 29 (about 150 chars vs about 60 for the others, and it echoes the stem's own error vocabulary), 30 (about 140 vs about 50), 10, 13, 14, 28 and, to a lesser degree, 02, 06 and 07. Items 29 and 30 are clear giveaways. The rest of the checklist item (concrete situation, one decision, plausible distractors, no trick wording) is met. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every item has an explanation and a whyWrong entry for each incorrect index. All are short, plain and consistent with the key. |
| 6 | No two items test same idea in same situation | FAIL | s4a-10 re-skins guide Q2 (in the bank as s1-a). The stem opens the same way, ends with the same decision ("most effective first step"), and the four options map one to one (few-shot 5-8 / keyword router / merge tools / expand descriptions). The whyWrong text paraphrases the guide's explanation. s4a-25 re-skins guide Q6 (in the bank as s2-a) the same way. The options map one to one (per-directory CLAUDE.md / root CLAUDE.md inference / skills / glob rules), and the idea is the same (glob rules for files spread across directories). The situations differ only in naming. A generated exam that draws S1 or S2 together with S4 could show the same question twice. Minor, not a defect on its own: 14 and 15 both test "force a named tool first". |
| 7 | source "exam-guide" items verbatim | PASS (n/a) | All 30 items are "source": "original". The brief assigns samples Q1-Q12 to s1/s2/s3/s5 files only, so none belong in s4-a. |

## Items requiring rework
- s4a-10 (near-duplicate of guide Q2; also correct option is longest)
- s4a-25 (near-duplicate of guide Q6)
- s4a-29 (correct option much longer and echoes the stem; length giveaway)
- s4a-30 (correct option much longer; length giveaway)
- Advisory only, fix while reworking if convenient: s4a-13, 14, 28 (correct option noticeably longest).

## Persisting issues
None (round 1).

## Not checked
- research files for D2, D3 and D5 were not opened (only the D1 file was read). D2/D3/D5 facts were checked against the exam guide section 6 only. I found no claim in those items that goes beyond the guide's task-statement bullets.
- The research directory could not be listed (no listing tool), so file names beyond the D1 file are unconfirmed.
- Mechanical checks (schema, quotas, index spread) were taken as already verified by validate_bank.py.
