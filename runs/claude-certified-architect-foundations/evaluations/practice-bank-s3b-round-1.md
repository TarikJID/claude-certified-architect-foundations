# Evaluation — practice bank s3-b (course-builder) — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s3-b.json
- Checklist: runs/.../dispatch/practice-bank-eval-checklist.md (7 items)
- Source of truth used: runs/.../domain-map.md (bullet text for 1.2, 1.4, 1.6, 2.2, 2.4, 4.2, 4.4, 4.6, 5.2, 5.4, 5.6), brief practice-bank-brief.md. Concrete feature claims (isRetryable/errorCategory, .mcp.json vs ~/.claude.json, ${ENV} expansion, MCP resources, calculated_total/conflict_detected, manifest crash recovery, isolated subagent context) were checked against the domain-map bullets.
- Repeat round: no
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible options | PASS | All 30 keys match the source bullets. Multi: s3b-05 (0,2 = 1.2-S4 benefits; 1, 3 and 4 are false), s3b-11 (1,3 = 1.4-S3 handoff content), s3b-16 (2,4 = 1.6-S1 predictable work), s3b-19 (0,3 = 2.2-S3 local recovery plus propagating context). No second option is equally defensible in any item. |
| 2 | Facts faithful; no invented features | PASS | No invented features. Every concrete claim traces to a domain-map bullet: 2.2-S1 (errorCategory, isRetryable), 2.2-S4 (access failure vs empty), 2.4-K1/K2/K4/S5, 4.4-S4 (calculated_total, conflict_detected), 4.3-K3, 4.6-K1/K2, 5.4-K4/S4, 5.6-K1 to K4. Subagent isolation (s3b-06, s3b-05) matches 1.2-K2. |
| 3 | Fits scenario and tagged task/domain | PASS | All items are S3 research-system decisions. Tags match the content: 1.2 (01-06), 1.4 (07-11), 1.6 (12-16), 2.2 (17-19), 2.4 (20-22), 4.2/4.4/4.6 (23-25), 5.2/5.4/5.6 (26-30). s3b-19 sits between 2.2 and 5.3 but is covered by 2.2-S3. s3b-26 (Apex lookup) is thinly tied to S3 but is a plausible research-agent decision. |
| 4 | Difficulty/style: concrete situation, one decision, plausible options, no giveaways | PASS (minor notes) | Most stems are concrete with data (7%, 40%, 5%, 3%). Minor, not rework-worthy: s3b-05, s3b-09 (opt 0) and s3b-12 (opt 1) use absolute wording ("any", "in any configuration", "always invent") in distractors, which is a mild tell. s3b-05 and s3b-16 are abstract "which reasons/workloads" stems rather than a production situation. The brief allows this. Length balance not judged, per instruction. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Each item has explanation plus one whyWrong per incorrect option (keys verified by the mechanical script). Texts are short and agree with the keys. |
| 6 | No two items test the same idea in the same situation | PASS | s3b-12 and s3b-16 both cover the fixed-pipeline idea, but in different situations (a weekly pricing digest vs a pick-two workload list). s3b-07 and s3b-10 both use programmatic gates, but for different situations (report ordering vs PII redaction). s3b-28 and s3b-29 cover conflicting stats (annotate vs dates) with different root causes. |
| 7 | `source: exam-guide` items verbatim | PASS (N/A) | All 30 items are `"source":"original"`. This is the -b file, so it holds no guide samples. |

## Persisting issues

None (round 1).

## Not checked

- Answer-length balance (Amendment 1), per instruction. It is handled separately.
- The research/*.md files were not opened individually. Fact checks used the domain-map bullets, which restate the guide. I found no claim in the file that goes beyond them.
