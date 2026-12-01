# Evaluation — practice bank s4-a (course-builder) — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s4-a.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items), plus brief Amendment 1
- Source of truth used: sources/exam-guide-v1.1.txt (section 8 and section 9 samples Q2 and Q6, task statements), research/claude-code-configuration-workflows.md (3.1 /memory, @import, .claude/rules, 3.3 paths and glob concepts, 3.5), research/agentic-architecture-orchestration.md as read in round 1. No external URLs used as evidence.
- Repeat round: yes (round 1 verdict: practice-bank-s4a-round-1.md, REWORK)
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct | PASS | All 30 keys re-read. Multi items 04 [0,3], 09 [1,2], 15 [1,4], 19 [0,2], 23 [2,3] each have exactly two defensible options. s4a-25 key is index 3, `k8s/**/*.yaml`. The research file (3.3 concepts) shows `**` spanning directory depth, as in `src/api/**/*.ts` and `terraform/**/*`. Of the distractors, `k8s/*` is direct children only, `**/*.yaml` also hits CI and app-config YAML (the stem forbids that), and `*.yaml` has no directory part (root only). Exactly one option fits. s4a-10 key (rename plus scoped descriptions) is the only one that fixes identical descriptions at the source. The wrapper, call-both and keyword-rule options are not defensible. In the changed-option items I found no distractor that became defensible. |
| 2 | Facts faithful, no invented features | PASS | Claims match the guide and the research files: stop_reason, tool_result append, Task in allowedTools, PostToolUse, hooks, fork_session, tool_choice any/forced/auto, Grep/Glob/Edit/Read+Write, project vs user CLAUDE.md, .claude/rules, @import, paths frontmatter, interview pattern, structured error context, stratified sampling. The Grep "replace option" in s4a-18 is a distractor, and its whyWrong ("Grep only searches") is correct. The whyWrong hedges in s4a-25 ("normally matches only...") are accurate. |
| 3 | Fit scenario and tagged task/domain | PASS | s4a-10 (2.1, D2) is tool description and naming. s4a-25 (3.3, D3) is a path-scoped glob in the dev-productivity setting. Other tags unchanged from round 1 and still fit. |
| 4 | Difficulty/style, no length or wording giveaway | PASS | Round-1 length giveaway is resolved. Re-read items 29, 30, 10, 13, 14 and 28: the key is no longer visibly the longest or noticeably more detailed, and options are of similar length with a reason clause. The orchestrator's mechanical Amendment 1 checks (both directions) passed. No trick wording seen. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every incorrect index has a whyWrong entry. s4a-11 whyWrong[1] now reads "descriptions were already clear. The cause is the prompt line" and matches its option and the key. No whyWrong contradicts its option text in the changed items. |
| 6 | No two items test same idea in same situation | PASS | s4a-10 versus guide Q2: Q2 has minimal descriptions on get_customer and lookup_order, with options few-shot, keyword router, merge, expand descriptions. The new item has identical descriptions on check_file and lint_file, with options keyword rule, wrapper, call-both, rename plus scope. The situation and distractors differ, and call-both is new. The theme (clearer descriptions beat routing and merging) is shared, which the task statement requires, but it is no longer a re-skin. s4a-25 versus guide Q6: Q6 is about conventions for test files spread across directories, with options rules, root CLAUDE.md, skills, per-dir CLAUDE.md. The new item is glob-syntax selection with all four options being globs, so it is a different decision. s4a-14 vs s4a-15 (advisory from round 1): different situations (onboarding metadata first call vs scaffolding generator step). s4a-14 compares forced-by-name against prompt, few-shot and 'any'. s4a-15 adds the case where 'any' is right for a choice among three generators. Overlapping but distinct decisions, so not a duplicate. |
| 7 | source "exam-guide" items verbatim | PASS (n/a) | All 30 items are "source": "original". The brief assigns the samples to the s1/s2/s3/s5 files. |

## Persisting issues

None. Round-1 issues (s4a-10 and s4a-25 re-skins, s4a-29 and s4a-30 length giveaway, advisory 13, 14, 28) are not present in the round-2 file.

## Advisory (not defects, no rework required)

- s4a-05: option 2 (rewrite each MCP server to a common format) is a heavy but real alternative. The stem asks for the "most reliable" fix and does not say the servers are not yours. The hook is still the guide's 1.5 answer and the whyWrong covers it. Do not change unless the owner wants tighter wording.
- s4a-22: the explanation says /memory "shows exactly which ones are active". The research file says /memory lists locations and /context shows what loaded. The guide's 3.1 skill names /memory as the diagnostic, so the key stands.

## Not checked

- Only the D3 and D1 research files were opened (D1 in round 1). D2/D5 claims were checked against the guide only, and nothing in them goes beyond the guide's bullets.
- Mechanical checks (schema, quotas, length rules) were taken from the orchestrator's validate_bank.py and keydiff.py results, not re-run. I judged length by eye only.
