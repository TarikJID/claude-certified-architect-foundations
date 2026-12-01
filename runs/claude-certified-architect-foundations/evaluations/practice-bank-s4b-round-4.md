# Evaluation — practice-bank s4-b fact-check — round 4

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s4-b.json (30 items, S4)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md, plus Amendment 2 (known case 2) of practice-bank-brief.md
- Source of truth used: https://code.claude.com/docs/en/skills (fetched this round; first 100k of 112k chars: allowed-tools, disallowed-tools, context: fork); Amendment 2 known case 2; round-3 verdict practice-bank-s4b-round-3.md (read only)
- Repeat round: yes (round 3 raised s4b-21 and s4b-22; both resolved, see below)
- Verdict: PASS

## Scope
Per the orchestrator's mechanical check, only s4b-21 and s4b-22 changed since round 3 (keys unchanged, validator PASS). I re-checked those two in full. The other 28 items were OK in round 3 and I did not re-verify them. I did read the whole file and saw no change that would affect them.

## Checklist results

| id | type | claim(s) checked | source(s) used | result | note |
|----|------|------------------|----------------|--------|------|
| s4b-21 | product-detail | Key (option 1): context: fork runs the skill in an isolated sub-agent context. Option 2: "Pre-approve only the Read tool through allowed-tools ... fewer prompts". whyWrong[2]: "allowed-tools pre-approves the tools it lists. It does not change where the skill's output lands." | docs /skills: context: fork "run in a forked subagent context ... doesn't see your conversation history"; allowed-tools "Tools Claude can use without asking permission during the turn"; "does not restrict which tools are available" | OK | Key is uniquely right. Option 0 (CLAUDE.md) adds always-loaded content. Option 3 (ask for under 50 lines) does not isolate context, and its whyWrong is a judgement claim. Option 2 now describes allowed-tools as pre-approval, which matches the docs. whyWrong[2] states no false fact. No hard-block claim anywhere. |
| s4b-22 | product-detail | New stem: the skill's configuration should declare which tools it is meant to use. Key (option 3): set allowed-tools to file-writing tools only. Explanation, whyWrong[0..2]. | docs /skills (allowed-tools field, pre-approve section); Amendment 2 known case 2 | OK | Exactly one option (3) is a setting that lists a skill's tools. Option 0 is prose, option 1 (context: fork) isolates context, option 2 (argument-hint) is a parameter hint. No option is an enforcement claim. The explanation contains the required nuance sentence, near-verbatim: "In current Claude Code, allowed-tools pre-approves the listed tools rather than blocking others." No whyWrong or explanation says allowed-tools blocks or restricts other tools. The item is worded in the guide's terms (declaring tools) without claiming a hard block. disallowed-tools is not offered, so there is no guide-vs-docs competitor in the option set. |

Items s4b-01 to s4b-20 and s4b-23 to s4b-30: not re-checked this round (unchanged, OK in round 3).

## Persisting issues
None. The round-3 defect (allowed-tools claimed to limit or block tools in s4b-21 and s4b-22) is no longer present in either item. A text search of the file's allowed-tools mentions found only pre-approval or declaration wording.

## Not checked
- The docs page was read only up to 100,000 of 112,009 characters. The allowed-tools and context: fork sections were in the readable part.
- Items other than s4b-21 and s4b-22 rely on the round-3 verdict and the orchestrator's mechanical diff showing no change.
- The exam guide's 3.2 wording was not re-read. It does not affect this verdict, because Amendment 2 requires only that the item is not false per the docs and carries the nuance sentence.
