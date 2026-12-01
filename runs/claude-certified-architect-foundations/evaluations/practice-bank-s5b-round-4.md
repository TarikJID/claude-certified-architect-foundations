# Evaluation — practice bank s5-b (fact-check) — round 4

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s5-b.json (30 items)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md, plus Amendment 2 known case 2 in practice-bank-brief.md
- Source of truth used: https://code.claude.com/docs/en/skills (allowed-tools "pre-approves", "does not restrict which tools are available: every tool remains callable"; `disallowed-tools` removes tools; `context: fork` runs in a subagent that does not see the conversation, result returns to the conversation). Research files and the other 27 items were verified in round 3 and are carried forward because the orchestrator's mechanical check shows only s5b-07, 08 and 20 changed (I re-read the whole file and saw nothing else that conflicts).
- Repeat round: yes (round 3 raised s5b-08 AMBIGUOUS; see practice-bank-s5b-round-3.md)
- Verdict: PASS

## Re-checked items (changed since round 3)

| id | type | claim(s) checked | source(s) | result | note |
|----|------|------------------|-----------|--------|------|
| s5b-07 | product-detail | Key: `context: fork` isolates verbose output from the main conversation. Option 0 now reads "Add an allowed-tools list naming only read operations to the skill while it scans the repository" and makes no enforcement claim. whyWrong[0]: "allowed-tools is about which tools the skill uses. It does not keep its output out of the main conversation." | skills page (fork; allowed-tools) | OK | Option 0 no longer says it limits or blocks anything, and whyWrong[0] makes no enforcement claim. The stem's problem (output pollutes the main conversation) is solved only by option 2. Option 0 does nothing about output. Option 1 (CLAUDE.md) adds always-loaded context. Option 3 (argument-hint) is a prompt for a parameter only. Key [2] is uniquely right. |
| s5b-08 | product-detail | New stem: "You want the skill itself to declare which tools it is meant to use, instead of relying on a prose request." Key A scopes allowed-tools frontmatter. The explanation says it is "the mechanism for declaring which tools a skill is meant to use" and includes the exact nuance sentence. | skills page; Amendment 2 known case 2 | OK | Exactly one option meets the requirement. Option 0 declares tools in frontmatter. Option 1 is a prose request, which the stem excludes. Option 2 (fork) isolates context and declares no tools. Option 3 (folder move) concerns visibility only. Nothing claims a hard block: the key and explanation say "declare" and "meant to use". The nuance sentence is present verbatim: "In current Claude Code, allowed-tools pre-approves the listed tools rather than blocking others." The whyWrong texts are accurate. The round-3 defect is resolved. |
| s5b-20 | judgement | whyWrong[3] now reads: "The description holds no team name, so sending it again changes nothing. The name lives only in the wiki, which the job never sees." | D4 "Limits of retry" (4.4-K2, S2), as in round 3 | OK | Consistent with the stem ("only recorded in an internal wiki that the job never sees"). It no longer asserts anything beyond the stem. The key is still uniquely right: a nullable field plus lookup or human step. Minor, not a defect: option 0 says "from two to five" retries, a number the stem does not state. It sits in an option, not an explanation, and does not affect the key. |

## Carried forward from round 3 (unchanged files, all OK)

s5b-01 through s5b-06, 09 through 19, and 21 through 30: OK as recorded in practice-bank-s5b-round-3.md (29 OK, 1 AMBIGUOUS then; the AMBIGUOUS is now cleared). No WRONG, AMBIGUOUS or UNVERIFIABLE items remain.

## Persisting issues

None. The only issue raised in a prior round (s5b-08 AMBIGUOUS, round 3) is resolved. The minor s5b-20 whyWrong[3] note from round 3 is also resolved.

## Not checked

- The last 12,009 characters of the skills page were not returned by the fetch, as in round 3. None of the three claims depends on them.
- The 27 unchanged items were not re-verified against sources this round. I relied on round 3 and the orchestrator's mechanical diff (I did not diff the file myself, because no earlier copy was available to me).
- The validator result was taken from the orchestrator and not re-run.
