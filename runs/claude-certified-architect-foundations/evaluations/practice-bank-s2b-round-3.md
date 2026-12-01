# Evaluation — practice bank s2-b (course-builder), fact-check — round 3

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s2-b.json (30 items)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md, plus brief Amendment 2 (guide-vs-docs) and the coordinator's added "Known case 2" (allowed-tools pre-approves, does not hard-block), plus the strict AMBIGUOUS rule
- Source of truth used: research files D1 (agentic-architecture-orchestration.md), D3 (claude-code-configuration-workflows.md), D4 (prompt-engineering-structured-output.md), D5 (context-management-reliability.md); exam-guide-v1.1.txt (3.2 at lines 604-635, 3.4, 3.6); official docs read: https://code.claude.com/docs/en/skills, /cli-reference, /sub-agents, /memory
- Repeat round: yes (rounds 1 and 2 checked style, keys and the guide only; not product facts against docs)
- Verdict: REWORK

## Key findings

1. s2b-03 and s2b-06 state that allowed-tools restricts or blocks tools. The guide (3.2 skills bullet) says "restrict tool access", but the skills docs and research file D3 ("allowed-tools frontmatter") say it only pre-approves the listed tools for the invoking turn. Other tools stay callable under normal permission settings. Blocking is done by `disallowed-tools` (docs). Both items break Amendment 2 and Known case 2.
2. s2b-02 has a wrong option (unmerged branch) that also satisfies the stem.

## Per-item table

PD = product-detail, J = judgement.

| id | type | claim(s) checked | source(s) | result | note |
|---|---|---|---|---|---|
| s2b-01 | PD | context: fork runs the skill in an isolated subagent and only the result returns; moving a skill between scopes does not change output location | D3 "context: fork"; docs /skills ("What context: fork does") | OK | Distractors are truly wrong. |
| s2b-02 | PD | Personal ~/.claude/skills with a different name does not affect teammates; project CLAUDE.md is shared | D3 "Personal skill customization"; docs /skills (Locations, Sharing) | AMBIGUOUS | Key is right. Option 1 (unmerged branch with the edited skill) also keeps the shared version unchanged and satisfies the stem literally. The whyWrong ("forces her to keep rebasing", "no proper home") rests on opinion, not a fact that makes it wrong. Strict rule: a valid alternative. |
| s2b-03 | PD | "allowed-tools restricts which tools a skill can use while it runs... limits destructive actions by configuration"; stem demands "a guarantee the skill cannot take these actions" | D3 "allowed-tools frontmatter"; docs /skills ("`allowed-tools` pre-approves; it does not restrict... To restrict tools, use `disallowed-tools`") | WRONG | Explanation and stem frame allowed-tools as a hard guarantee, which the docs contradict. Per Known case 2, the item may key allowed-tools as the guide's mechanism but must not claim it hard-blocks other tools. Needs rewording so the guarantee/blocking claim is gone. |
| s2b-04 | PD | argument-hint shows expected parameters when the skill is invoked without arguments | D3 "argument-hint"; docs /skills (autocomplete hint); guide 3.2 | OK | Wording ("tells developers which parameters the skill expects") is not false per docs. |
| s2b-05 | J | Task-specific workflows go in on-demand skills; universal standards go in CLAUDE.md | D3 "Choosing between skills and CLAUDE.md"; docs /memory (CLAUDE.md loaded every session) | OK | |
| s2b-06 | PD | Key option 2: "Set allowed-tools to read-only operations so that the skill cannot write or delete files"; explanation: "stops the skill from changing files" | D3 "allowed-tools"; docs /skills | WRONG | Same defect as 03. Per the docs, allowed-tools read-only would not prevent writes (writes would just prompt as usual). The keyed option and explanation assert hard blocking. Option 0 (context: fork) is correct. |
| s2b-07 | J | Single-file fix with clear stack trace gets direct execution | guide 3.4; D3 "Direct execution" | OK | |
| s2b-08 | J | Library migration across 45+ files: plan mode, then direct execution | guide 3.4; D3 "Combining plan mode..." | OK | |
| s2b-09 | PD | Explore subagent isolates verbose discovery and returns a summary | D3 "Explore subagent"; docs /sub-agents (read-only built-in, separate context) | OK | |
| s2b-10 | J | Several approaches with different infrastructure: plan mode | guide 3.4 skills bullet | OK | |
| s2b-11 | J | One-conditional change: direct execution | guide 3.4; D3 | OK | |
| s2b-12 | J | Multi: typo fix direct; multi-file architectural restructuring plan mode | guide 3.4 | OK | Exactly two defensible options (1, 3). |
| s2b-13 | PD | -p/--print runs non-interactively; --output-format json does not itself switch modes | D3 "-p / --print"; docs /cli-reference (`--print` row; `--output-format`: "format for print mode") | OK | Option 3's false claim is correctly marked wrong. |
| s2b-14 | PD | --output-format json plus --json-schema for machine-parseable findings | D3 "--output-format json and --json-schema"; docs /cli-reference (`--json-schema`, print mode) | OK | |
| s2b-15 | J | Independent review instance beats same-session self-review | guide 3.6 knowledge bullet; D3 "Session context isolation"; D4 4.6 | OK | |
| s2b-16 | J | Include prior findings, report only new/unaddressed | guide 3.6 skills bullet; D3 | OK | |
| s2b-17 | J | Provide existing test files in context | guide 3.6 skills bullet; D3 | OK | |
| s2b-18 | PD | Multi: CI-invoked Claude Code reads CLAUDE.md for project context; testing standards and fixtures belong there | D3 "CLAUDE.md as the mechanism for CI-invoked project context"; docs /cli-reference (--bare skips CLAUDE.md, so default `-p` loads it) | OK | Exactly two defensible options (0, 4). |
| s2b-19 | PD | Subagents do not inherit coordinator history; context must be passed in the prompt; hub-and-spoke routing | D1 "Subagent Context Isolation", "Explicit Context Passing", "Hub-and-Spoke"; docs /sub-agents (no history by default) | OK | Docs note that subagents with SendMessage can message others, but in the stem the refactoring subagent has already finished, so option 1 is not a valid alternative. |
| s2b-20 | J | Coordinator selects subagents per request | D1 "Coordinator Responsibilities" | OK | |
| s2b-21 | J | Programmatic gate beats prompt-only enforcement | D1 "Programmatic Enforcement vs Prompt-Based Guidance" | OK | |
| s2b-22 | J | Per-file passes plus cross-file pass | D1 "Per-File Local Analysis"; D4 4.6 | OK | |
| s2b-23 | J | Adaptive decomposition for an open-ended legacy task | D1 "Adaptive Investigation Planning" | OK | |
| s2b-24 | J | Few-shot examples fix inconsistent format | D4 4.2 | OK | |
| s2b-25 | J | detected_pattern field supports false-positive analysis; self-reported confidence is not a reliable calibrated signal | D4 4.4 "Feedback loop design with detected_pattern"; D5 5.2-K3, 5.5-K3 | OK | Note: whyWrong[2] ("poorly calibrated") and s2b-26's key (route by reported confidence) coexist in one file. Both are supported by the guide and research, so not a defect. |
| s2b-26 | J | Multi: verification pass reports confidence per finding, route reviewer attention by it | D4 4.6 "Confidence self-reporting for calibrated review routing" | OK | Exactly two defensible options (2, 4). |
| s2b-27 | J | Ask for clarification on multiple matches rather than guess | D5 5.2 "Clarification over heuristic disambiguation" | OK | |
| s2b-28 | J | Scratchpad file counters context degradation | D5 5.4 "Context degradation", "Scratchpad / progress files" | OK | |
| s2b-29 | J | Multi: export state to a known location; coordinator loads manifest and injects state on resume | D5 5.4 "Structured state exports and manifests" | OK | whyWrong[4] "subagents do not keep memory between invocations" is true by default per docs /sub-agents (resume or memory field is opt-in). |
| s2b-30 | J | Conflicting sources: show all values with sources and dates, flag the conflict | D5 5.6 "Annotating conflicting statistics" | OK | |

## Counts

- Product-detail: 10 (01, 02, 03, 04, 06, 09, 13, 14, 18, 19). Judgement: 20.
- OK 27, WRONG 2, UNVERIFIABLE 0, AMBIGUOUS 1.
- Product-detail only: OK 7, WRONG 2, AMBIGUOUS 1. Judgement only: OK 20.

## Items needing rework

- s2b-03 WRONG (allowed-tools described as a guarantee/restriction against the docs).
- s2b-06 WRONG (allowed-tools "read-only" claimed to stop file changes).
- s2b-02 AMBIGUOUS (unmerged-branch option is a valid alternative).

## Persisting issues

None carried over. Rounds 1 and 2 did not check these product facts against the docs, so the above are new findings, not persisting ones.

## Not checked

- Known case 2 text was taken from the coordinator's message. I did not re-open the brief's Amendment 2 tail to read it after it was added.
- The skills docs page was read only to character 100000 of 112009. The allowed-tools, context: fork, locations and sharing sections were all within that range.
- /sub-agents and /memory were read only through summarised answers, not in full. No claim in the file depended on text outside what was returned.
- /hooks and /commands were not opened because no item depends on them.
