# Evaluation — practice bank s3-a (Multi-Agent Research System) — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s3-a.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items), plus brief Amendment 1
- Source of truth used: sources/exam-guide-v1.1.txt (section 9 Q7-Q9, lines 1506-1582), research/agentic-architecture-orchestration.md (1.5 hook concepts, permission order, 1.1/1.3/1.7 concepts), round-1 verdict file. Round-1 checks of tool-design and context-management facts were not repeated for items whose facts did not change.
- Repeat round: yes
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible options | PASS | New s3a-15 (multi, [0,2]): options 0 (PostToolUse redaction) and 2 (interception hook blocking out-of-/reports path) are the deterministic fixes. Options 1 (stricter prompt), 3 (few-shot) and 4 (reviewer subagent) are probabilistic or after the fact, so none is defensible as a guarantee. The stem says "guarantee compliance". Re-read items with rewritten options (04-14, 16-23, 26-28, 30): each key is still the single best answer. In s3a-08 option 0 (shared memory store) is a plausible but heavier idea, and the guide's explicit-context-passing principle makes option 1 the best. In s3a-26 options 1-3 each state something false about the Batches API, so none became defensible. Minor carry-over from round 1: s3a-19 option 4 (merge) is "valid but more work", and the stem says "best". |
| 2 | Facts faithful to sources; no invented features | PASS | s3a-15: the research file says PostToolUse fires after a tool returns and before the result reaches the model, and can rewrite it (updatedToolOutput). Redaction is a rewrite, so it is within the mechanism. It says PreToolUse can deny with a reason that steers Claude to an alternative, which matches "blocks ... and names the allowed path". Hooks are deterministic and run before other permission checks. No invented features anywhere else; Task/allowedTools, stop_reason, fork_session, --resume and parallel Task calls all match the research. |
| 3 | Each item fits its scenario and its tagged task statement/domain | PASS | s3a-15 is tagged 1.5 / D1 and tests PostToolUse and interception hooks, which is the 1.5 content, in an S3 research setting (scraped pages, report-writer tool). Other tags are unchanged from round 1, where they passed. |
| 4 | Difficulty matches section 9; concrete situation, similar-length options, no giveaway | PASS | Round-1 length defects resolved. Approximate word counts, correct option first. s3a-24: key 17 vs 16-24 for the distractors, with the first distractor now the longest. s3a-26: key 16 vs 17-18. s3a-28: key 15 vs 14-19. s3a-08: key 16 vs 15-19. The orchestrator's validate_bank.py already passed the Amendment 1 limits in both directions. s3a-15 now has a concrete situation (a security review, emails in published reports, writes outside /reports) and its options are of similar length. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | s3a-15 whyWrong covers 1, 3 and 4 and matches the options. Spot checks on items with changed options (08, 24, 26, 28) show whyWrong keys line up with the rewritten options, and no whyWrong contradicts its option. |
| 6 | No two items test the same idea in the same situation | PASS | s3a-15 now combines PII redaction in tool results with path-blocking on the report writer. s3a-12 is date and status normalization and s3a-13 is a domain blocklist on fetch. The mechanism is shared, but the situations differ. Round-1 overlap resolved. |
| 7 | source "exam-guide" items verbatim | PASS | s3a-01, 02 and 03 stems and options were compared against guide lines 1506-1582 and match exactly. Keys are B, A, A, which is [1], [0], [0]. Explanations match the guide, with the per-option text in whyWrong. |

## Persisting issues

None. Both round-1 defects are resolved: the length giveaways (s3a-24, 26, 28, 08) and the s3a-15 overlap and abstract stem.

## Not checked

- Mechanical checks (schema, quotas, Amendment 1 ratios) were taken from the orchestrator's validate_bank.py and keydiff.py results. The word counts above are my own approximations.
- Items whose options and facts did not change since round 1 were not re-verified in depth against the tool-design, context-management and prompt-engineering research files. They passed in round 1.
