# Evaluation — practice bank s2-b (course-builder), fact-check — round 4

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s2-b.json (30 items; scope of this round: s2b-02, s2b-03, s2b-06)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md, plus brief Amendment 2 including Known case 2 (read directly from the end of practice-bank-brief.md this round)
- Source of truth used: https://code.claude.com/docs/en/skills (allowed-tools section, skill locations, precedence, personal skills and teammates; text read to character 100000 of 112009); round-3 verdict file; brief Amendment 2
- Repeat round: yes
- Verdict: PASS

## Checklist results (the three changed items)

| id | type | claim(s) checked | source(s) | result | note |
|---|---|---|---|---|---|
| s2b-02 | PD | Stem now requires: available in every project, no effect on teammates. Key: personal variant in ~/.claude/skills/ with a different name. Distractor 0 edits the shared file (changes it for all). Distractor 1 unmerged branch: whyWrong says a branch lives only in this one repo, so the variant is not available in her other projects. Distractor 3 project CLAUDE.md is shared with the team. Explanation: personal skills are not shared via version control, are available across her projects, a different name avoids a clash. | docs /skills Locations table (Personal: "All your projects on this machine"; Project: "Sessions in this repository"); "Personal skills and teammates" (across projects yes, teammates no); Precedence (personal overrides project on same name, so a different name is a sound choice) | OK | The new "every project" constraint rules out the unmerged branch, since a branch exists only in one repository. Only option 2 meets both constraints. Every whyWrong is factual. Round-3 ambiguity resolved. Research D3 "Personal skill customization" was not re-opened this round (see Not checked). |
| s2b-03 | PD | Stem no longer demands a "guarantee". It asks which change makes the skill itself declare its tools. Key: allowed-tools in frontmatter. Explanation: "where a skill declares which tools it is meant to use", plus the exact nuance sentence "In current Claude Code, allowed-tools pre-approves the listed tools rather than blocking others." whyWrong: body sentence is an instruction, not a declaration; moving the skill changes who can run it; root CLAUDE.md warning is prompt-only and loads every session. | docs /skills allowed-tools ("only pre-approves... does not restrict which tools are available"; frontmatter field); Known case 2 | OK | No hard-block or guarantee claim remains in the stem, key, explanation or whyWrong. Nuance sentence present verbatim. The key is the guide's mechanism, as Known case 2 allows. No distractor declares tools in frontmatter. |
| s2b-06 | PD | Stem: skill should "declare in its own SKILL.md that it is meant to use only read-only tools". Key (multi): context: fork plus allowed-tools set to the read-only tools. Explanation uses "declares which tools it is meant to use" and the nuance sentence. whyWrong 1, 3, 4 checked. | docs /skills (context: fork isolates; allowed-tools frontmatter; CLAUDE.md is always-loaded context; personal commands not shared) | OK | The block/stop-writes claim is gone. Nuance sentence present verbatim. Exactly two defensible options (0, 2). whyWrong[4] says a personal command is not shared, does not isolate, and does not declare tools. As the option is worded (a move only), this is not false. |

## Other 27 items

s2b-01, 04, 05, 07 to 30 were marked OK in round 3 (/home/user/claude-certified-architect-foundations/runs/claude-certified-architect-foundations/evaluations/practice-bank-s2b-round-3.md). The orchestrator's mechanical check reports they are unchanged since then and that the keys are unchanged. I did not re-verify them this round. I read the full JSON and saw no change of substance that would contradict that report.

## Counts

- Changed items re-checked: 3. OK 3, WRONG 0, UNVERIFIABLE 0, AMBIGUOUS 0.
- Whole file (carrying round-3 results for the other 27): OK 30, WRONG 0, UNVERIFIABLE 0, AMBIGUOUS 0.

## Persisting issues

None. s2b-03 and s2b-06 (allowed-tools described as blocking or guaranteeing) first raised in round 3, now resolved. s2b-02 (unmerged-branch option ambiguity) first raised in round 3, now resolved.

## Not checked

- Research file D3 (claude-code-configuration-workflows.md) was not re-opened this round. s2b-02 was checked against the official skills docs, which cover the same scope claims. Round 3 had already cited D3 "Personal skill customization" as consistent.
- The final 12009 characters of the skills docs page were not read. The sections relied on were all within the range read.
- Length-balance validation was taken from the orchestrator's report, not re-run.
