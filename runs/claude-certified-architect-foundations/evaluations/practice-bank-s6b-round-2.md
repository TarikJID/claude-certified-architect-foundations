# Evaluation — practice bank s6-b — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s6-b.json
- Checklist: practice-bank-eval-checklist.md (items 1-7), contract practice-bank-brief.md incl. Amendment 1
- Source of truth used: exam-guide-v1.1.txt (re-read §6 Task 5.2 at lines 1001-1029 and §7/§8 extraction exercise lines 1180-1299; §6 bullets for the other tasks were read in round 1). domain-map.md and research/*.md not opened.
- Repeat round: yes (round 1: practice-bank-s6b-round-1.md, verdict REWORK for length giveaway)
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible | PASS | s6b-23: A (explicit request for a human) and D (policy silent on the case) are the 5.2 triggers; B (legible after zoom), C (irritation on a routine fixable issue; guide says acknowledge and resolve), E (rules already handle DD/MM) are not escalation cases, so exactly two are defensible, key [0,3]. s6b-17: C (format mismatch) and D (value in the wrong field) are retry-fixable per the guide's exercise 3 (format mismatches resolvable, absent information not); A, B, E all lack the data in the source, so key [2,3] is exactly right. All 28 reworded items re-read: the key is still the single best answer and no distractor became defensible (01, 02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 14, 15, 16, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30). Closest calls, both still acceptable: 16 option B (drop older figure) loses history and does not fix the extraction output; 12 option D (regex parser) is more effort and brittle, as whyWrong says. |
| 2 | Facts faithful; no invented features | PASS | 23 matches the 5.2 bullets (explicit request, policy gap, sentiment unreliable, immediate honoring). Reworded options add no new product claims. No invented API/Claude Code behaviour seen. Option 08D ("Task" in allowedTools only lets the coordinator spawn subagents) and 10A/B/C (.mcp.json, ${VAR}, ~/.claude.json) are consistent with the guide. |
| 3 | Item fits scenario and tagged task/domain | PASS | 23 is now tagged 5.2 and its content (escalation triggers, policy gaps, explicit human request) is squarely 5.2 per the guide. The round-1 note about it borrowing 5.5 content is resolved. It is a plausible S6 intake situation. Other tags unchanged and correct. |
| 4 | Difficulty/style; no length or repeated-word giveaway | PASS | Round-1 length defect is resolved. Orchestrator's validate_bank.py passes both directions. Spot read confirms options in each item are now of comparable length and detail, and the key is often not the longest (e.g. 01, 05, 07, 12, 20, 27 keys are similar to or shorter than the longest distractor). Round-1 weak distractors in 23 (angry tone, 50 pages) are replaced by plausible ones. |
| 5 | explanation/whyWrong plain, short, correct, agree with key | PASS | whyWrong keys cover exactly the incorrect options in every item, including 17 (0, 1, 4) and 23 (1, 2, 4), and each text matches its option as currently written (checked 17B scanned image, 17E missing page, 23B/C/E). |
| 6 | No two items test the same idea in the same situation | PASS (with note) | Round-1 overlap fixed: 17 no longer has the PO-number-on-separate-schedule option. Remaining note: 17 distractor E (address on a page missing from the scan) is conceptually close to 09 (policy number on a schedule not uploaded), but it is a distractor in a multi item about which failures a retry can fix, in a different document and field. Not a defect. |
| 7 | source "exam-guide" items verbatim | PASS (n/a) | All 30 items have "source": "original". The -b file carries no guide samples. |

## Persisting issues

None. Round-1 blocking issue (systematic correct-is-longest giveaway) is resolved. Round-1 optional items (17 option B overlap with 09; weak distractors in 23) are also resolved.

## Not checked

- Sample Q7-Q12 of the guide (lines 1490+) not read; difficulty compared with Q1-Q6 only (as in round 1).
- domain-map.md and research/*.md not opened. Facts were checked against the exam guide only.
- Length metrics were not recomputed independently; I relied on the orchestrator's validate_bank.py result plus a manual spot read.
