# Evaluation — practice bank s2-a (fact-check, s2a-03 and s2a-04 re-check) — round 4

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s2-a.json (30 items, scenario S2)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md, plus Amendment 2 of runs/claude-certified-architect-foundations/dispatch/practice-bank-brief.md (guide-vs-docs rule)
- Source of truth used: round 3 verdict (practice-bank-s2a-round-3.md, read only); official memory doc https://code.claude.com/docs/en/memory (fetched this round: sections "View and edit with /memory", "Claude isn't following my CLAUDE.md", "My AGENTS.md isn't loading", "Set up a project CLAUDE.md"); the brief's Amendment 2.
- Repeat round: yes (round 3 REWORK: s2a-03 WRONG, s2a-04 AMBIGUOUS, both on the /memory "actually loaded" claim)
- Verdict: PASS

## Scope

Only s2a-03 and s2a-04 were re-checked, as instructed. The orchestrator's mechanical check says no other item changed since round 3. I did not diff the other 28 items against the round 3 file (no earlier copy was available to me). Their round 3 OK results are carried over on the orchestrator's word.

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Every product-detail claim in stem, key, explanation and fact-dependent distractors confirmed in research or official docs (s2a-03) | PASS | Option 3 reads "Run /memory in the inconsistent sessions to check which memory files are in use and where they live". The docs say /memory "lists your CLAUDE.md, CLAUDE.local.md, and other memory file locations across user and project scopes", and the AGENTS.md troubleshooting says "run /memory and look for its path in the list". The wording is not false and it is the brief's sanctioned phrasing. The .claude/rules/ split (key option 0) is confirmed by the docs section "Organize rules with .claude/rules/". The "not shared through version control" claim for ~/.claude/CLAUDE.md is confirmed by the docs scope table. |
| 2 | Same for s2a-04 | PASS | Option 3 and the explanation ("/memory command lists the memory files in use and where they live. Comparing the two developers' lists points to a file that differs between them, such as a user-level one") are consistent with the docs. Docs also say a conflicting or differing file across scopes is a real cause of inconsistent adherence. |
| 3 | Amendment 2: follow the guide's /memory, and nothing false per the docs (no "actually loaded" absolutes) | PASS | "actually loaded" no longer appears in s2a-03 or s2a-04. Wording is now "in use" and "where they live", which matches guide §6 3.1 and the docs. |
| 4 | Amendment 2: do not set the guide's answer and the docs' answer against each other | PASS | /context appears in neither option set. s2a-03 options: rules split, user-level files, delete examples, /memory, "read carefully" line. s2a-04 options: delete and recreate, emphasis, plan mode, /memory. /memory is the only diagnostic option in each. |
| 5 | Amendment 2: one plain sentence with the docs nuance in the explanation | PASS | Both explanations end: "In current Claude Code, /context shows exactly which memory files loaded." The docs confirm /context all lists loaded memory files under "Memory files". |
| 6 | Distractors not accidentally true; whyWrong states no false fact | PASS | s2a-03 whyWrong 1 (user-level not shared, true), 2 (cuts content without fixing conflicts or inconsistency, judgement), 4 (an instruction cannot fix an unexamined setup, judgement). s2a-04 whyWrong 0 (recreate is a guess), 1 (emphasis does not help if the instruction is not reaching the session), 2 (plan mode does not show which memory files are in use, true). |
| 7 | Keys exactly right and whyWrong keys cover exactly the incorrect options | PASS | s2a-03: type multi, select 2, correct [0,3]; whyWrong keys 1, 2, 4. s2a-04: type single, correct [3]; whyWrong keys 0, 1, 2. Option 3 in each is the /memory check, and option 0 in s2a-03 is the rules split. |

## Notes (not failures)

- The nuance sentence says "shows exactly which memory files loaded". The docs say /context all lists the files loaded at launch, and subdirectory CLAUDE.md files load on demand and do not appear under "Memory files". "Exactly" is therefore a slight overstatement for on-demand files. It does not contradict any claim in the items and is not an "actually loaded" absolute about /memory, so I recorded it as a note and not a fail.
- The docs say /memory's list includes entries for files that do not yet exist. "Memory files in use" is the guide-faithful phrasing the brief sanctions, and the nuance sentence covers the difference.

## Persisting issues

None. The round 3 issues (the /memory "actually loaded" claim in s2a-03, and the /memory attribution in s2a-04) are no longer present.

## Not checked

- The other 28 items were not re-verified this round. I relied on the orchestrator's statement that they are unchanged, and on the round 3 results (all OK).
- Research file D3 was not re-opened. The official docs fetched this round were sufficient for these two items.
