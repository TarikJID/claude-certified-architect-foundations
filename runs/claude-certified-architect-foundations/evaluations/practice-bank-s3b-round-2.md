# Evaluation — practice bank s3-b (course-builder) — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s3-b.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items), plus brief Amendment 1
- Source of truth used: practice-bank-brief.md, the round-1 verdict, and the task-statement bullets as restated in domain-map.md. The orchestrator's mechanical checks (schema, quotas, length limits both ways, keys unchanged) were taken as given. I read the whole file again, with extra attention to the changed items.
- Repeat round: yes (round 1 PASS, see practice-bank-s3b-round-1.md)
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Keys correct; multi items have exactly `select` defensible options | PASS | The four multi items still have exactly two defensible options. s3b-05 [0,2] are the hub-and-spoke benefits of observability, consistent error handling and controlled information flow. Options 1, 3 and 4 are false. s3b-11 [1,3], s3b-16 [2,4] and s3b-19 [0,3] are unchanged and sound. In the single items I found no rewritten distractor that became equally defensible. One borderline case is noted below (s3b-02 option 2). |
| 2 | Facts faithful; no invented features | PASS | Concrete claims are unchanged and trace to the domain-map bullets (isRetryable/errorCategory, .mcp.json vs ~/.claude.json, ${ENV} expansion, MCP resources, calculated_total/conflict_detected, manifest recovery, isolated subagent context). In s3b-05, option 3 ("Agent SDK blocks subagents from exchanging information") is false, but it is a distractor and its whyWrong says so. No rewritten distractor states a true fact that contradicts its whyWrong. |
| 3 | Fits scenario and tagged task/domain | PASS | s3b-05's new stem is a research-system incident (an unlogged direct handoff, inconsistent failure handling) and asks why to keep routing through the coordinator. That is 1.2 hub-and-spoke in S3. s3b-16's new stem asks which recurring jobs to hard-code as a prompt chain versus a dynamic coordinator, which is 1.6 in S3. Both ask one decision with exactly two correct choices, so they are still single best-pair items. The other tags are unchanged. |
| 4 | Difficulty/style: concrete, one decision, similar-length plausible options, no giveaways | PASS | The round-1 notes are resolved. Absolute wording is gone from s3b-05, 09 and 12, with no "any", "in any configuration" or "always invent". Option lengths are now comparable across the file. The two multi stems are more situational. s3b-16 is still a "which workloads" list, which the brief allows. |
| 5 | Explanation and whyWrong plain, short, correct, match key and option | PASS | I re-read every whyWrong against its rewritten option, and each still matches. For example s3b-18 option 1 ("run twice") says "Two timeouts still look like two empty lists", and s3b-23 option 2 ("rerun the same prompt unchanged") says "Rerunning the same prompt tends to give the same result". One loose fit is noted below. |
| 6 | No two items test the same idea in the same situation | PASS | Same pairs as round 1 (s3b-12 and s3b-16, s3b-07 and s3b-10, s3b-28 and s3b-29). They use different situations, and the s3b-16 rewrite does not move it closer to s3b-12. |
| 7 | `source: exam-guide` items verbatim | PASS (N/A) | All 30 items have `"source":"original"`. |

## Notes (not rework-worthy)

- s3b-02, option 2 ("run sequentially and ask the second subagent to avoid URLs seen in the first one's output"): after the lengthening it is a fairly credible mitigation. Its whyWrong ("relies on the second agent's memory of an overlapping assignment") fits loosely. The key (the coordinator assigns distinct scopes) is still the most direct fix, because the stem's root cause is the identical assignment. I judge it still the single best answer, so this is not a defect.

## Persisting issues

None. Both round-1 minor notes (absolute wording in s3b-05, 09 and 12, and the abstract stems of s3b-05 and s3b-16) are resolved.

## Not checked

- The research/*.md files were not opened individually. Fact checks used domain-map bullets, as in round 1. No claim in the file goes beyond them.
- I did not diff against the round-1 text myself. I relied on the orchestrator's keydiff for "keys unchanged" and judged each current option on its own merits.
