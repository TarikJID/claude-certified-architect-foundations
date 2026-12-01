# Evaluation — practice-bank s4-b (course-builder) — round 2

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s4-b.json
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (items 1-7), with the round-2 focus on rewritten options (Amendment 1, answer length)
- Source of truth used: round-1 verdict (guide-traced keys, read only); exam-guide-v1.1.txt as already verified in round 1; no web fetch needed
- Repeat round: yes (round 1 PASS: practice-bank-s4b-round-1.md)
- Verdict: PASS

## Checklist results

I had no copy of the round-1 options, so I could not diff them. I re-read all 30 items and judged every option and whyWrong entry as it now stands. That covers the 20 rewritten items whichever they are.

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Keys correct and single best (multi: exactly the select options) | PASS | Keys are unchanged and match the round-1 guide trace. The lengthened distractors stay clearly worse than the keyed option. Examples: 07 opt 0 (fixed alphabetical chain plus coverage report) is still a fixed order that cannot prioritise. 10 opt 3 (blanket retry x3 with backoff) retries non-retryable errors. 11 opt 2 (Grep after every empty result) is a workaround, not a fix to the tool's signal. 13 opt 1 (propagate everything at once) skips local recovery. 18 opt 0 and 1 do not fix the thin description. 24 opt 0 (direct execution, pick the design as conflicts appear) is the rework risk the key avoids. 29 opts 0, 2 and 4 do not enable recovery. Multi items 06, 14, 16 and 29 still have exactly the two keyed options defensible. |
| 2 | No distractor states a fact that is actually correct; no invented features | PASS | Distractor claims are wrong or non-solutions, not true statements that make them keyable. Examples: 01 opt 0 (automatic history inheritance does not exist), 21 opt 2 (allowed-tools is true but does not isolate output, so it is not an answer to the stem), 27 opt 1 (--output-format does not stop the wait for input), 22 opt 1 (fork isolates context, not real file changes). The correct options use only guide features (isError, errorCategory, isRetryable, .mcp.json, ${VAR}, ~/.claude.json, MCP resources, context: fork, allowed-tools, plan mode, Explore, -p, manifest). |
| 3 | Fits scenario and tagged task/domain | PASS | Tags are unchanged from round 1 and the rewrites did not shift any stem or topic. |
| 4 | Difficulty / no giveaway by length or repeated stem words | PASS | Options are now of broadly similar length, and the correct option is not systematically the longest. Examples: 04, 05, 10, 13 and 28 have distractors as long as or longer than the key. No trick wording was introduced. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every whyWrong entry matches its option's current text, checked option by option. Examples: 07 opt 0 "fixed pipeline repeats the same problem", 10 opt 3 "blind retries", 11 opt 2 "adds work for every empty result", 12 opt 1 "name is well formed", 13 opt 1 "flooded with errors", 21 opt 3 "short output cuts the analysis", 24 opt 3 "plan mode is for investigation and design". Keys are covered for every wrong option and no entry contradicts its option. |
| 6 | No two items test the same idea in the same situation | PASS | The item set is unchanged. Round-1 reasoning still holds. |
| 7 | source "exam-guide" items verbatim | PASS | All 30 items have source "original", so this does not apply. |

## Persisting issues

None. Round 1 raised no defects.

## Not checked

- I could not see the pre-amendment option text, so I did not confirm which 20 items were rewritten. I judged all 30 instead.
- I did not reopen domain-map.md or research/*.md. I relied on the round-1 trace to guide section 6, and the rewrites did not add feature claims beyond it.
