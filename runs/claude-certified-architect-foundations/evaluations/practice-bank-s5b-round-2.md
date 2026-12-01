# Evaluation — practice bank s5-b — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s5-b.json (30 items)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items)
- Source of truth used: research/claude-code-configuration-workflows.md (read in full: concepts "Project-scoped vs user-scoped", "SKILL.md frontmatter", "context: fork", "allowed-tools", "argument-hint", "Personal skill customization", 3.4, 3.6 concepts); round-1 verdict file; checklist. The round-1 review already compared against domain-map.md. exam-guide-v1.1.txt not re-opened (see Not checked).
- Repeat round: yes
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Every answer key correct / defensible | PASS | s5b-09: the stem now says "without reusing the team skill's name", so option C (same name, personal copy takes over) violates the stated constraint. A (edit shared file) and B (CLAUDE.md, shared) affect teammates. Only D (personal copy under ~/.claude/skills/ with a different name) fits. This matches the research concept "Personal skill customization in ~/.claude/skills/": a different name so it does not collide with or override the team skill, and it is invisible to teammates. Keys are unchanged from round 1, and the remaining round-1 keys were re-read against their changed options with no second defensible answer found (01 B, 02 D, 03 A, 04 C, 05 {A,D}, 06 B, 07 C, 08 A, 10 B, 11 {B,C}, 12 A, 13 C, 14 D, 15 {A,C}, 16 B, 17 A, 18 C, 19 D, 20 B, 21 {B,D}, 22 A, 23 C, 24 D, 25 {C,E}, 26 B, 27 A, 28 C, 29 D, 30 B). |
| 2 | Facts faithful; no invented features presented as correct | PASS | s5b-07 and s5b-08 use "scopes" for allowed-tools. The research says allowed-tools pre-approves the listed tools for the invoking turn, does not itself block other tools, and that scoping the set steers the skill toward the intended operations. 07 whyWrong[0] ("scopes which tools the skill uses") and 08 explanation ("scopes which tools the skill is granted... steers it away from the destructive options") agree with that. context: fork matches the research (isolated subagent, only the summary returns). argument-hint matches (display-only hint). Rewritten distractors state no true fact as wrong, and invent no feature that is keyed. CLAUDE_NONINTERACTIVE remains a labelled misremembered distractor (05). |
| 3 | Fit to scenario and tagged task/domain | PASS | Unchanged from round 1. Tags still match their bullets, and the option rewrites kept each item on its tagged statement. |
| 4 | Difficulty/style match the samples | PASS | The rewritten options are concrete and similar in kind. Each remains a real misconception: prompt-only fix, over-engineering, wrong feature, brittle matching. No trick wording or stem-word giveaway found. Length balance was already checked mechanically (Amendment 1) and accepted. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every whyWrong entry was matched to its rewritten option. s5b-09 whyWrong[2] now says the engineer was told not to reuse the name, so a same-name copy would collide. This matches option C and the stem. The round-1 concern about a preference being presented as a failure is resolved. 08 whyWrong[3] and 07 whyWrong[1] and [3] match their options. |
| 6 | No two items test the same idea in the same situation | PASS | No change in situation overlap from round 1. |
| 7 | source "exam-guide" items verbatim | PASS (n/a) | All 30 items have "source": "original". |

## Persisting issues

None. The round-1 defect (s5b-09 ambiguous key between C and D) is resolved. The stem excludes the same-name copy, and the research file's different-name guidance supports D alone.

## Not checked

- exam-guide-v1.1.txt was not re-opened. Facts were checked against the research file and the round-1 comparison with domain-map.md.
- Observation only, not a defect. The research says allowed-tools does not itself block other tools. s5b-08 stem says "limited to writing files", and whyWrong[1] says nothing "enforces" a prose instruction. The keyed option remains the best answer per the guide's 3.2 skill-configuration bullet, and the item's own wording ("scopes", "steers") stays inside what the research states. No other option is more defensible.
