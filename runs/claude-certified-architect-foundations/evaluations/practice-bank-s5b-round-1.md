# Evaluation — practice bank s5-b — round 1

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s5-b.json (30 items)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-eval-checklist.md (7 items)
- Source of truth used: dispatch/practice-bank-brief.md (contract); domain-map.md (read in full, bullets 3.6-K1..S5, 3.2, 3.4, 4.2, 4.4, 4.6, 1.2, 1.4, 1.6, 5.4 checked against the items); exam-guide-v1.1.txt and research/*.md were NOT opened (see Not checked)
- Repeat round: no
- Verdict: REWORK

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Every answer key correct / defensible | FAIL | s5b-09: keyed answer is D (personal copy under a different name). Option C (copy into ~/.claude/skills/ with the same name so the personal copy takes over) is equally defensible. A personal skill is not shared via version control, so teammates are unaffected, and in Claude Code a personal skill takes precedence over a project skill of the same name. The stem asks only for "a looser variant for their own experiments without changing what teammates get", so C meets it. whyWrong[2] ("unclear which version runs") is a preference, not a failure. All other keys check out: 01 B, 02 D, 03 A, 04 C, 05 {A,D}, 06 B, 07 C, 08 A, 10 B, 11 {B,C}, 12 A, 13 C, 14 D, 15 {A,C}, 16 B, 17 A, 18 C, 19 D, 20 B, 21 {B,D}, 22 A, 23 C, 24 D, 25 {C,E}, 26 B, 27 A, 28 C, 29 D, 30 B. |
| 2 | Facts faithful; no invented features presented as correct | PASS | CI facts match domain-map 3.6-K1/K2/K3/K4 and S1-S5: -p/--print (05), --output-format json plus --json-schema (02, 06), repo CLAUDE.md for standards/fixtures (04, 05), prior findings in context (01), existing tests in context (03), independent review instance (22, 25, 26). CLAUDE_NONINTERACTIVE appears only as distractor index 4 in s5b-05, and whyWrong[4] calls it "a misremembered feature". Skill facts (context: fork, allowed-tools, argument-hint, ~/.claude/skills) match 3.2-K2/K3/K4. Explore subagent matches 3.4-K4. detected_pattern and calculated_total/stated_total match 4.4-S3/S4. No invented feature is keyed. |
| 3 | Fit to scenario and tagged task/domain | PASS | Items 01-06 are tagged 3.6 and are CI review or test-generation decisions. 07-09 are 3.2 skills used by a CI-adjacent team. 10-11 are 3.4 and begin with a CI failure and a CI-script migration. 12-26 are D4 tags matching 4.2/4.4/4.6 bullets. 27, 28 and 29 fit 1.2, 1.4 and 1.6. 30 fits 5.4. Per-statement counts are within the 6-per-statement limit (3.6 = 6, 4.2 = 6). The mechanical validation of quotas and tags was accepted. Items 07-09 are weakly CI-specific but are plausible decisions for the S5 team. |
| 4 | Difficulty/style match the samples | PASS | Concrete situations with data (9 comments / 6 repeats, 1 run in 8, 40% duplicates, 4% of runs, 3 of 10 fixes). Each item has one decision. Distractors are real misconceptions: prompt-only fix, over-engineering, the wrong feature. No trick wording seen. Length balance was excluded from this review per the instruction. Repeated stem words that give the key away: none found. |
| 5 | Explanation and whyWrong plain, short, correct, agree with key | PASS | Every incorrect option has a whyWrong entry, and all agree with the key. The only questionable one is s5b-09 whyWrong[2], already noted under item 1. |
| 6 | No two items test the same idea in the same situation | PASS | Related items differ in situation. 02 (parse into PR comments) vs 06 (gate the build on severity). 22 (self-review bias), 25 (30-file refactor PR) and 26 (what to pass to the reviewer). 12/13/14/16/17 each use a different few-shot situation (format, false positives, branch gaps, generalization, extraction). 03 (duplicate test scenarios) vs 04 (test quality via CLAUDE.md). |
| 7 | source "exam-guide" items verbatim | PASS (n/a) | All 30 items have "source": "original". The guide's samples belong in s5-a. |

## Defects requiring rework

- s5b-09 (3.2): ambiguous key. Option C is equally defensible as D. Fix by making the same-name copy clearly wrong, or by reframing the stem so only the different-name copy satisfies it.

## Persisting issues

None (round 1).

## Not checked

- research/*.md and sources/exam-guide-v1.1.txt were not opened. I had no tool to list the research directory, and domain-map.md already carries the verbatim bullets I compared against. The claim that a same-name personal skill overrides a project skill comes from my general knowledge of Claude Code, not from a project source. It should be confirmed against the research files when s5b-09 is reworked.
- Answer-length balance (Amendment 1) was excluded by instruction.
