# Evaluation — practice bank s1-a (S1 Customer Support Resolution Agent) — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s1-a.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items), contract runs/.../dispatch/practice-bank-brief.md
- Source of truth used: runs/.../sources/exam-guide-v1.1.txt (sections 6 and 9 read in full), domain-map.md (header and bullet convention only)
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible options | PASS | Each key traced to a guide bullet. Examples: 04 stop_reason (1.1); 05 append tool_use/tool_result (1.1); 07 "Task" in allowedTools (1.3); 08 parallel Task calls plus explicit context (1.3-S3, K2); 10 and 12 PostToolUse and outgoing-call hooks (1.5); 13 and 14 fresh summary vs resume with changes named (1.7); 19 tool_choice "any" (2.3); 20 scoped tools plus a narrow cross-role tool (2.3); 21 wrapper exports (2.5-S5); 22 Read+Write fallback (2.5); 24 nullable field (4.3); 25 batch suits audit and weekly report, not blocking or mid-request tools (4.5); 26 case-facts block; 27 trimming; 28 summary up front with headers (5.1); 29 structured error context (5.3); 30 stratified sampling (5.5). No other option is equally defensible in any item. |
| 2 | Facts faithful; no invented features | PASS | Every concrete feature claim (Task/allowedTools, AgentDefinition, PostToolUse hook, --resume, fork_session, tool_choice auto/any/forced, Edit/Read/Write/Grep/Glob, Message Batches limits, stop_reason) appears in the exam guide section 6. Invented policy numbers in 17, 30 and the 5%/$500 figures sit in stems as scenario data, not product facts. See "Not checked" for the research files. |
| 3 | Items fit scenario and tagged task/domain | PASS | Tags match content. 03 is tagged 5.2 and 02 is tagged 2.1, as in the guide. 2.5 items are framed as engineers using Claude Code on the agent's codebase, which is acceptable. 23 and 24 (D4) are framed as triage and intake steps of the support agent. |
| 4 | Difficulty/style: similar-length options, no giveaway by length or repeated stem words | FAIL | The correct option is the longest by a wide margin in several items. 29: C (about 270 chars) vs 45-70 chars for the others. 26: D (about 190) vs 40-75. 23: B (about 165) vs about 80. Milder but consistent in 11 (D), 16 (D), 18 (B), 21 (D), 30 (D) and 06 (D). Stem-word echo: 26 D "summarized history", 17 A repeats "boundary/policy", 25 option 4 mirrors the stem. Across the file the longest-option-is-correct pattern lets a test-taker score without the content. Stems otherwise are concrete, end in one decision, and distractors map to real misconceptions. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every item has whyWrong keys for all incorrect options. Texts agree with the keys and are short and plain. Checked 08, 12, 20 and 25 (multi) against their selected pairs. |
| 6 | No two items test the same idea in the same situation | PASS (note) | Items 04/05/06 all sit in 1.1 but test different failure modes. 02 vs 17 vs 15 are all description fixes but in different situations. Note only: 12 (multi) restates the refund-limit hook of 11 and the status-code normalization of 10 as options. It is a classification question, not a repeat of the same situation, so it is not counted as a defect. |
| 7 | source "exam-guide" items verbatim from section 9 | PASS | s1a-01, 02 and 03 stems and all four options match guide Q1, Q2 and Q3 word for word. Keys A, B and A match. Explanations are condensed paraphrases of the guide rationale and agree with it. |

## Defects requiring rework (item ids)

- s1a-29, s1a-26, s1a-23: clear length giveaway (correct option far longer than distractors). Rebalance option lengths.
- s1a-11, s1a-16, s1a-18, s1a-21, s1a-30, s1a-06: correct option is the longest and visibly more elaborate. Rebalance lengths so the key is not identifiable by size.
- Optionally review whether the file as a whole has other items where the correct option is the longest.

## Persisting issues

None (round 1).

## Not checked

- The research/*.md files could not be listed or searched with the tools available (read-only file reads, no directory listing or grep). Concrete feature claims were verified against the exam guide (section 6), which contains every feature the items use. I found no claim that goes beyond the guide, so research-specific nuances were not separately confirmed.
- Option-length measurements are approximate character counts read by eye, not computed.
