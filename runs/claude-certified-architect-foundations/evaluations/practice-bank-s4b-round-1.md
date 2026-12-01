# Evaluation — practice-bank s4-b (course-builder) — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s4-b.json
- Checklist: judgement items 1-6 from the orchestrator's brief (builder contract: runs/claude-certified-architect-foundations/dispatch/practice-bank-brief.md)
- Source of truth used: runs/claude-certified-architect-foundations/sources/exam-guide-v1.1.txt (sections 5, 6 task statements 1.2, 1.4, 1.6, 2.2, 2.4, 3.2, 3.4, 3.6, 5.4, 5.6, and section 9 samples 1-6 read). No web fetch needed.
- Repeat round: no
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Every answer key correct / multi items defensible | PASS | Each key traced to a guide bullet: 01 isolated context (1.2); 02 select subagents by complexity (1.2); 03 narrow decomposition (1.2); 04 programmatic prerequisite (1.4); 05 structured handoff (1.4); 06 gate plus interception hook, [0,3] (1.4/1.5); 07 map, prioritise, adapt (1.6); 08 per-file plus integration pass (1.6); 09 prompt chaining for fixed steps (1.6); 10 errorCategory/isRetryable (2.2); 11 access failure vs valid empty (2.2); 12 business error, retriable false (2.2); 13 local recovery, propagate unresolved with partials (2.2); 14 [1,4] category plus description/isRetryable (2.2); 15 permission, non-retryable (2.2); 16 [0,2] .mcp.json plus ${GITHUB_TOKEN} (2.4); 17 ~/.claude.json (2.4); 18 richer tool description (2.4); 19 community Jira server (2.4); 20 MCP resource for schema (2.4); 21 context: fork (3.2); 22 allowed-tools (3.2); 23 personal skill, different name (3.2); 24 plan then direct execute (3.4); 25 direct execution for clear single-file fix (3.4); 26 Explore subagent (3.4); 27 -p flag (3.6); 28 scratchpad (5.4); 29 [1,3] state export plus manifest (5.4); 30 annotate conflict with attribution (5.6). No item found where another option is equally or more defensible. |
| 2 | Facts faithful; no invented features | PASS | Every concrete feature used (isError, errorCategory, isRetryable, retriable false, .mcp.json, ${VAR} expansion, ~/.claude.json, MCP resources, context: fork, allowed-tools, argument-hint, ~/.claude/skills/, plan mode, Explore subagent, -p, --output-format json, /compact, manifest) appears in guide section 6. Distractor claims (e.g. 01 "this feature does not exist", 27 "output-format does not stop waiting") are consistent with the guide. Nothing invented. |
| 3 | Fits S4 and tagged task/domain | PASS | All tags match the guide's task statements (01-03 = 1.2, 04-06 = 1.4, 07-09 = 1.6, 10-15 = 2.2, 16-20 = 2.4, 21-23 = 3.2, 24-26 = 3.4, 27 = 3.6, 28-29 = 5.4, 30 = 5.6). Situations are codebase exploration, legacy systems, boilerplate and automation, which is S4. Item 27 (nightly changelog script) is mildly CI-flavoured but is an automation task within S4's "automate repetitive tasks". |
| 4 | Difficulty matches section 9 | PASS | Concrete situations, one decision each, four options of broadly similar length, distractors are real misconceptions (prompt-only fix, over-engineering, wrong-problem fix). No trick wording. Minor note, not a defect: the correct option is often the longest and most specific (e.g. 04, 05, 10, 13, 18, 28), but the section 9 samples show the same pattern and no stem words are repeated into the key. |
| 5 | Explanation/whyWrong plain, short, correct, agree with key | PASS | All are short plain sentences and consistent with the keys. whyWrong keys cover every wrong option. No contradictions with the guide found. |
| 6 | No two items test the same idea in the same situation | PASS | 04 and 06 both cover deterministic enforcement but use different situations (migration validation vs destructive-action cleanup agent) and 06 adds hook interception. 10 and 15 both cover error metadata but one is a generic error and the other a 403 permission case. 21 and 26 both isolate verbose output but via a skill versus the Explore subagent. Acceptable variation. |

## Persisting issues

None (round 1).

## Not checked

- domain-map.md and runs/.../research/*.md were not opened (my toolset has no search or listing tool, and the feature facts are all covered by the exam guide). Every feature behaviour used was checked against guide section 6 instead. Nothing in the items goes beyond what the guide states.
