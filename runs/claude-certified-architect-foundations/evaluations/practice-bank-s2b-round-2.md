# Evaluation — practice bank s2-b (course-builder) — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s2-b.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items; item 7 not applicable, no exam-guide items in an -b file) plus brief Amendment 1 (mechanical, already passed by orchestrator)
- Source of truth used: runs/claude-certified-architect-foundations/sources/exam-guide-v1.1.txt (§6 task statements 4.1-4.6, 5.1-5.6 re-read this round, incl. 4.6 verification passes with self-reported confidence and 5.4 manifests/scratchpad/subagent isolation; §6 3.x and §9 read in round 1). domain-map.md and research/*.md not opened; the guide's §6 text covers every fact tested. No web fetches used for verification.
- Repeat round: yes
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct / multi has exactly `select` defensible | PASS | Replaced s2b-26 key [2,4]: guide 4.6 "verification passes where the model self-reports confidence alongside each finding to enable calibrated review routing" = options 2 and 4; options 0 (self-rating, merge unreviewed), 1 (hard cap discards findings), 3 (flat list) are not defensible. Replaced s2b-29 key [0,3]: guide 5.4 "each agent exports state to a known location, coordinator loads a manifest on resume" and "injects into agent prompts" = options 0 and 3; options 1, 2, 4 are clearly wrong. Re-read all 19 items with rewritten options (01-18 range, 19-23 etc.): each key remains the single best answer; no distractor now states a correct fact or became defensible (e.g. 02 unmerged branch, 03 root CLAUDE.md warning, 13 "--output-format json switches out of interactive mode" is a false claim, 17 name-matching script, 23 alternatives). |
| 2 | Facts faithful, no invented features | PASS | Features used are all in §6: context: fork, allowed-tools, argument-hint, -p, --output-format json, --json-schema, detected_pattern, scratchpad, Explore subagent, manifests. s2b-29 option 4 / whyWrong "subagents do not keep memory between invocations" is consistent with isolated subagent context (1.2). |
| 3 | Fit to scenario, task statement and domain | PASS | s2b-26 tagged D4/4.6, s2b-29 tagged D5/5.4; content matches. Quota still 5 D1 / 18 D3 / 3 D4 / 4 D5. Note carried from round 1 (not a defect): several 3.6 items are CI-flavoured, brief-driven. |
| 4 | Difficulty / style, no giveaway by length or repeated stem words | PASS | Round-1 defect s2b-23 resolved: correct option now ~107 chars vs distractors ~85-95; no longer about twice as long. Amendment 1 length limits already passed mechanically. s2b-26 and s2b-29 are concrete, one decision, 5 options, ends "(Select two.)". Minor non-blocking carry-over: s2b-18 options 1 (editor settings) and 3 (CI credentials) remain weak distractors (optional in round 1). |
| 5 | Explanation / whyWrong plain, short, correct, agree with key | PASS | whyWrong key sets match the incorrect indexes in every item (26: 0,1,3; 29: 1,2,4; 03: 1,2,3). s2b-03 explanation reworded and still agrees with key 0; whyWrong[3] no longer refers to a stale option letter. Texts are short and plain. |
| 6 | No two items test the same idea in the same situation | PASS | s2b-26 (confidence-routed human review after a verification pass) no longer duplicates s2b-15 (independent reviewer instance vs self-review) or s2b-22 (per-file plus cross-file passes). s2b-29 (crash recovery by state export + manifest on resume) no longer duplicates s2b-09 (Explore subagent isolating verbose discovery) or s2b-28 (scratchpad for context degradation). Round-1 duplicate flags resolved. |
| 7 | exam-guide source items verbatim | PASS (n/a) | File contains only "source": "original" items; sample questions live in s2-a. |

## Persisting issues
None. Round-1 issues (s2b-23 length giveaway; s2b-26 and s2b-29 duplicates) are all resolved. The optional s2b-18 distractor remark was non-blocking in round 1 and is still present as a minor note only.

## Not checked
- domain-map.md and research/*.md were not opened; the exam guide §6 text was sufficient for every fact in the file.
- Non-blocking observation, not a defect: s2b-25's whyWrong[2] says self-reported confidence is "poorly calibrated", while s2b-26's key uses self-reported confidence for routing. The guide itself contains both positions (4.6 "calibrated review routing"; 5.2 unreliable as a proxy for complexity), and s2b-26 never claims the raw confidence is reliable, so I did not treat it as a conflict.
- Mechanical checks (schema, quotas, length limits, key diff) were taken from the orchestrator's report, not re-run.
