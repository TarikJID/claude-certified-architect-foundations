# Evaluation — practice bank s1-b — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s1-b.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items), contract in dispatch/practice-bank-brief.md incl. Amendment 1
- Source of truth used: the file itself read in full this round, round-1 verdict (practice-bank-s1b-round-1.md), and the round-1 fact base (domain-map.md bullets). No web fetch needed. I did not open research/*.md individually. I had no diff of round 1 against round 2, so I re-read all 30 items' options against their keys, whyWrong and the sources. That covered every item whose options may have changed, not only the 25 the orchestrator named.
- Repeat round: yes
- Verdict: PASS

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Answer keys correct; multi items have exactly `select` defensible options | PASS | Keys are unchanged and each still matches the same source bullet as in round 1. Lengthened distractors do not compete with the keys. Examples: 02 (shared memory file and a "setting" are not valid ways to give a subagent context; only the prompt is), 05 (a second model call is still probabilistic, and only the gate guarantees order), 13 (blind retry and loop-ending exceptions are wrong), 18 (user-level ~/.claude.json is not shared with the team), 19 (removing Grep or banning it is not the root-cause fix), 22 (a longer description does not settle a judgment call when the stem says descriptions are already detailed), 24 (extended thinking stays in the same session), 30 (carrier-as-authoritative drops information). Two distractors are the closest to defensible and I judge them still clearly inferior: 26-A (pick the record with a blender order is still a guess, and the guide's disambiguation is to ask for an identifier) and 29-C (batch redo has no stated durable state or manifest, so it still repeats work). Multi items 07, 15, 21, 27, 28 still have exactly 2 defensible options each. |
| 2 | Facts faithful; no invented features | PASS | No distractor states a feature fact that is actually correct and thereby makes the key wrong. Product claims in the options (.mcp.json with ${VAR}, ~/.claude.json, MCP resources, isError / errorCategory / isRetryable, manifest recovery, scratchpad) are consistent with the domain-map bullets. Distractor 02-A ("a setting so the subagent reads the coordinator's history") is a false premise, and the whyWrong says so. 29-D (trusting stale tool results after resume) is wrong per the guide. |
| 3 | Items fit scenario and tagged task/domain | PASS | No tags changed. Round-1 finding stands (items 18-21 are framed as the support-agent project). |
| 4 | Difficulty matches §9: similar-length options, no giveaway by length | PASS | Round-1 defect resolved. By eye, correct options are no longer systematically the longest. Distractors now carry the same level of detail and a reason clause. In 06, 12, 25 and 05 the key is the shortest or middle length. In 01, 09, 14 and 20 it is mid-length. Longer keys (18, 29, 30) are matched by distractors of comparable length. Per the orchestrator, the mechanical limits (at most 10 strictly-longest keys, average ratio at most 1.15) already pass. I could not run the script myself. The by-eye result agrees. Stems still end in one decision, with no trick wording. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every whyWrong entry matches its option's current text. Spot-checked all 30 (e.g. 02-0 "no automatic inheritance" vs the "setting" option, 03-3 "free-for-all shared store", 10-2 "parallel but still fixed", 14-0 "calling it transient causes wasted retries", 16-2 "treating them the same is the current problem", 19-1 "blanket ban", 20-0 "another call after every message", 23-2 "moves work downstream", 29-2 "redoes up to nine charges"). Minor looseness that I do not count as a failure: 11-0 whyWrong says "a fixed list of categories assumes you already know the causes", while the option reads "classify each escalation, count by category". The criticism still applies to a fixed pipeline of this kind, and it is not a mismatch about facts. |
| 6 | No two items test the same idea in the same situation | PASS | Option rewrites did not create overlaps. Round-1 reasoning for 04/08 and 05/07 still holds. |
| 7 | exam-guide source items verbatim | PASS (n/a) | All 30 items have `"source": "original"`. |

## Persisting issues

None. The round-1 defect (option-length giveaway, item 4) is no longer present. Answer keys and stems were not altered and no new defect was introduced.

## Not checked

- research/*.md were not opened individually, as in round 1. Facts were checked against domain-map.md bullets.
- I could not run validate_bank.py or keydiff.py (no shell tool). I relied on the orchestrator's stated PASS for the mechanical checks and on my own by-eye reading for the length giveaway.
- I had no round-1 copy of the file to diff, so "which options changed" was covered by re-reading all items.
