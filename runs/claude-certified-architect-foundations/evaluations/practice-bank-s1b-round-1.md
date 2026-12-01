# Evaluation — practice bank s1-b — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s1-b.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items), contract in dispatch/practice-bank-brief.md
- Source of truth used: runs/claude-certified-architect-foundations/domain-map.md (read in full; its K/S bullets state the feature facts: isError, errorCategory/isRetryable, retriable:false, .mcp.json env expansion, ~/.claude.json, MCP resources, community vs custom servers, scratchpad, manifest crash recovery, independent review instance, dates for temporal data, etc.). Exam guide §9 not needed for item 7 (no exam-guide items in this file). I did not open the research/*.md files individually (no directory listing or search tool in this session). Feature claims were checked against the domain map bullets, which quote the guide.
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible options | PASS | All 30 keys match the corresponding domain-map bullets (e.g. 05 -> 1.4-K2/S1 gate; 13 -> 2.2-S1; 14 -> 2.2-S2; 16 -> 2.2-S4; 17 -> 2.2-S3; 18 -> 2.4-S1/K2; 19 -> 2.4-S3; 20 -> 2.4-S5; 21 -> 2.4-S4; 22 -> 4.2-S1; 24 -> 4.6-K2; 25 -> 5.2-S2; 26 -> 5.2-S5; 27 -> 5.2-S4 plus no-progress trigger 5.2-K1; 28 -> 5.4-S2/K3; 29 -> 5.4-S4; 30 -> 5.6-K4). Multi items 07, 15, 21, 27, 28 each have exactly 2 defensible keys. No equally defensible alternative found. |
| 2 | Facts faithful; no invented features | PASS | No invented features found. isError / errorCategory / isRetryable, .mcp.json with ${VAR}, ~/.claude.json, MCP resources, scratchpad files, manifest-based recovery and "stale tool results" all appear in the domain map. Statements in whyWrong that "subagents do not share memory / do not inherit history" match 1.3-K2 / 1.2-K2. The 19-D whyWrong ("MCP servers cannot be turned into built-in tools") is a mild general claim, not a product feature claim, so I did not fail it. |
| 3 | Items fit scenario and tagged task/domain | PASS | Tags match content in all 30. Items 18-21 (2.4) lean on Claude Code dev setup but are framed as the support-agent project, so acceptable for S1. |
| 4 | Difficulty matches §9: concrete situation, one decision, 4 plausible options of similar length, no length giveaway | FAIL | Situations, decisions and distractor types are good. But option length is a systematic giveaway: in about 22 of 25 single-answer items the correct option is the longest, often 1.5-2x the distractors. Clearest cases: s1b-02, 05, 10, 12, 13, 14, 17, 18, 19, 22, 23, 24, 26, 29, 30 (also 01, 03, 04, 08, 09, 11, 16, 20). A test-taker could score well by picking the longest option. The brief states "similar length" and "no answer given away by length". |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | All explanations are short plain sentences and agree with the keys. Every incorrect option has a whyWrong entry (also validated mechanically). |
| 6 | No two items test the same idea in the same situation | PASS | Closest pairs: 04 vs 08 (multi-concern message: too-narrow decomposition vs parallel investigation) and 05 vs 07 (programmatic enforcement: specific gate vs which rules need it). They test different ideas or sit in different situations, so I did not fail them. |
| 7 | exam-guide source items verbatim | PASS (n/a) | All 30 items are `"source": "original"`, and none is an exam-guide item. |

## Defects requiring rework

- Item 4, option-length giveaway across the file (ids listed above). Rework means rebalancing option lengths so that correct options are not systematically the longest. This can be done by lengthening some distractors or shortening the keys. Keys and facts need not change.

## Persisting issues

None (round 1).

## Not checked

- research/*.md were not read individually (no directory listing or search tool available). Feature facts were checked against domain-map.md bullets, which are derived from the same guide. I found no feature claim in the file that goes beyond those bullets.
- Exam guide §9 sample wording was not needed because no exam-guide items are in this file.
