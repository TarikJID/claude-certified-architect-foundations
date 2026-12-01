# Evaluation — practice-bank s4-b fact-check — round 3

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s4-b.json (30 items, S4)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md, plus Amendment 2 of practice-bank-brief.md
- Source of truth used: research/agentic-architecture-orchestration.md (D1), tool-design-mcp-integration.md (D2), claude-code-configuration-workflows.md (D3), context-management-reliability.md (D5); official docs fetched: https://code.claude.com/docs/en/mcp (scopes, env expansion, approval; first 100k chars), https://code.claude.com/docs/en/skills (twice: allowed-tools, disallowed-tools, context: fork, argument-hint, skill locations/precedence; first 100k chars), https://code.claude.com/docs/en/cli-reference (output saved, only the -p / -c / -r table preview inspected)
- Repeat round: yes (rounds 1 and 2 PASS: practice-bank-s4b-round-1.md, practice-bank-s4b-round-2.md; both checked against the exam guide only, so this round's findings are new, not persisting)
- Verdict: REWORK

## Summary
- Counts: product-detail 14, judgement 16.
- Results: OK 28, WRONG 2 (s4b-21, s4b-22), UNVERIFIABLE 0, AMBIGUOUS 0.
- Root cause of both failures: the bank states that `allowed-tools` in SKILL.md frontmatter restricts which tools a skill can use. The current docs say it does the opposite. Quote from /docs/en/skills: "It does not restrict which tools are available: every tool remains callable, and your permission settings still govern tools that are not listed." `allowed-tools` only pre-approves tools for the invoking turn. Tool removal is done by `disallowed-tools` or deny rules. The D3 research file (concept "allowed-tools frontmatter") says the same. Amendment 2 requires the item to be worded so it is not false per the docs and to carry a one-sentence docs nuance in the explanation. Neither is done.
- The brief's session resume/fork check: no item in this file touches resume/fork commands.

## Checklist results

| id | type | claim(s) checked | source(s) used | result | note |
|----|------|------------------|----------------|--------|------|
| s4b-01 | judgement | Subagents have isolated context; coordinator passes findings in the prompt; no auto-inherit of history; same-turn spawn shares nothing | D1 research "Subagent Context Isolation", "Explicit Context Passing" | OK | Distractors are not valid alternatives. |
| s4b-02 | judgement | Coordinator selects subagents by query complexity | D1 "Coordinator Responsibilities... Dynamic Subagent Selection" | OK | |
| s4b-03 | judgement | Narrow decomposition is the root cause | D1 "Risks of Overly Narrow Task Decomposition" | OK | |
| s4b-04 | judgement | Programmatic gate beats prompt rules for required ordering | D1 "Programmatic Enforcement vs Prompt-Based Guidance", "Prerequisite Gates" | OK | |
| s4b-05 | judgement | Structured handoff summary for a human without transcript | D1 "Structured Handoff Summaries for Human Escalation" | OK | |
| s4b-06 | product-detail | A code gate and a PreToolUse-style hook intercepting Bash calls are deterministic; prompt rules, confidence self-rating are not | D1 "Programmatic Enforcement...", "PreToolUse Hooks for Compliance Interception"; D5 "Unreliable complexity proxies" | OK | Key [0,3] exactly the two deterministic options. Option 2 whyWrong (self-reported confidence poorly calibrated) matches D5. |
| s4b-07 | judgement | Map, rank by impact, adapt plan for open-ended work | D1 "Adaptive Investigation Planning" | OK | |
| s4b-08 | judgement | Per-file local pass plus cross-file integration pass | D1 "Per-File Local Analysis Plus Cross-File Integration Pass" | OK | whyWrong 2 "files already fit" is an inference from the stem (one pass completed). Acceptable. |
| s4b-09 | judgement | Fixed, predictable steps suit prompt chaining | D1 "Prompt Chaining" | OK | |
| s4b-10 | product-detail | isError flag; errorCategory, isRetryable, description as structured error metadata | D2 "MCP isError flag", "Structured error categorization taxonomy" | OK | `errorCategory`/`isRetryable` are the guide's convention carried in the result content, not MCP-spec fields. The item does not claim they are spec fields. |
| s4b-11 | product-detail | Failed lookup must be isError (transient); valid empty result stays a success | D2 "Distinguishing access failures from valid empty results"; D5 5.3-K2 | OK | |
| s4b-12 | product-detail | Business-rule violation: non-retryable, "retriable: false", plain explanation | D2 "Retryable vs non-retryable errors" (uses `retriable: false` verbatim) | OK | |
| s4b-13 | judgement | Local retry first; propagate unresolved errors with attempts and partial results | D2 "Local error recovery before escalation"; D5 "Local recovery before propagation" | OK | |
| s4b-14 | product-detail | validation errorCategory plus description plus isRetryable false are the useful elements | D2 taxonomy concept | OK | Key [1,4]. Other options are anti-patterns (generic message, bare code, empty success). |
| s4b-15 | product-detail | Permission error: isError, permission category, isRetryable false | D2 taxonomy concept | OK | |
| s4b-16 | product-detail | Project `.mcp.json` is committed and shared; `${VAR}` expansion keeps secrets out; `~/.claude.json` is user/local, not shared; CLAUDE.md does not define servers | D2 "MCP server scoping", "Environment variable expansion"; docs /mcp scope table (Project: `.mcp.json`, shared via version control; User: `~/.claude.json`, not shared; `${VAR}` and `${VAR:-default}` allowed in command, args, env, url, headers) | OK | Option 1 (paste into `~/.claude.json`, share token in chat) is not a valid alternative: it is not automatic on clone and leaks the token. No option states a false fact about scopes. |
| s4b-17 | product-detail | Personal/experimental server belongs in user scope `~/.claude.json`; not shared with teammates; tools still available together with project servers | D2 "MCP server scoping", "Tools from connected MCP servers available together"; docs /mcp scope table and precedence | OK | Docs also store local scope (the default) in `~/.claude.json`, so the keyed answer is correct either way. Local scope is not offered as a competitor. Option 0 (personal-branch `.mcp.json`) is not equivalent: it is a shared-config file. |
| s4b-18 | product-detail | Richer MCP tool description fixes preference for built-in Grep | D2 "Tool description quality vs built-in tool preference" | OK | |
| s4b-19 | judgement | Reuse community server for standard integrations | D2 "Community MCP servers vs custom implementations" | OK | |
| s4b-20 | product-detail | MCP resources expose catalogs (schemas) so the agent need not probe | D2 "MCP resources for content catalogs" | OK | The docs /mcp page text I could read does not detail resources (first 100k chars only). The research file cites the MCP spec for it. |
| s4b-21 | product-detail | `context: fork` isolates verbose output; whyWrong[2] says "allowed-tools limits which tools the skill can use" | D3 "context: fork frontmatter", "allowed-tools frontmatter"; docs /skills | WRONG | Key (option 1) is correct: docs say `context: fork` runs the skill in a forked subagent with output summarised back. But whyWrong["2"] states "allowed-tools limits which tools the skill can use", and option 2 text says "Restrict the skill to the Read tool using allowed-tools". Per docs allowed-tools only pre-approves ("does not restrict which tools are available"). The whyWrong rests on a false fact. Needs rewording per Amendment 2, e.g. that allowed-tools pre-approves tools and does not change where output lands. |
| s4b-22 | product-detail | "allowed-tools restricts which tools the skill may use. If Bash is not allowed, the skill cannot delete files that way." | D3 "allowed-tools frontmatter (pre-approving tool access for a skill)", docs /skills ("It does not restrict which tools are available"; `disallowed-tools` removes tools from the pool) | WRONG | The keyed option (set allowed-tools to file-writing tools only) would not stop Bash use. Bash would still be callable under normal permission settings, so the explanation states a false fact. Also the stem asks what "most directly limits that risk", which the docs answer with `disallowed-tools` or deny rules. Amendment 2 requires guide-faithful phrasing that is not false per docs, no guide-vs-docs competitors in one option set, and a one-sentence docs nuance. None is present. The D3 research file also flags this nuance, so the data was available to the builder. |
| s4b-23 | product-detail | Personal skills live in `~/.claude/skills/`, not shared; different name avoids a clash; project files are shared via VCS | D3 "Personal skill customization", "Project-scoped vs user-scoped"; docs /skills (personal at `~/.claude/skills/<name>/SKILL.md`; project `.claude/skills/` committed; personal wins over project when names collide) | OK | Option 2 (same-name skill in project folder) is wrong because it is shared via version control. Docs precedence (personal over project) does not make any distractor valid. |
| s4b-24 | judgement | Plan mode to explore and choose design, then direct execution | D3 "Plan mode for complex... tasks", "Combining plan mode for investigation with direct execution" | OK | |
| s4b-25 | judgement | Single-file, clear-cause fix suits direct execution | D3 "Direct execution for simple, well-scoped changes" | OK | |
| s4b-26 | product-detail | Explore is a built-in read-only subagent that returns a summary; /compact summarises history | D3 "Explore subagent for isolating verbose discovery"; D5 "Using /compact"; docs /sub-agents cited in research | OK | whyWrong 1 (compact after every call is heavy-handed) is a judgement claim, not a false fact. |
| s4b-27 | product-detail | `-p`/`--print` runs non-interactively; `--output-format` shapes output only; plan mode is not non-interactive | D3 "-p / --print flag", "--output-format json"; docs /cli-reference table (`claude -p "query"` query via SDK, then exit) | OK | |
| s4b-28 | judgement | Scratchpad file of findings counters context degradation | D5 "Scratchpad / progress files", "Context degradation in extended exploration" | OK | |
| s4b-29 | judgement | State export to known location plus coordinator-loaded manifest injected on resume | D5 "Structured state exports and manifests for crash recovery" | OK | Key [1,3] exact. |
| s4b-30 | judgement | Annotate conflicting values with source and date rather than pick one | D5 "Annotating conflicting statistics", "Temporal metadata" | OK | |

## Persisting issues

None. Rounds 1 and 2 raised no defects, so these two WRONG items are new findings. Those rounds checked against the exam guide only and did not open the D3 research file or the skills docs.

## Not checked

- https://code.claude.com/docs/en/mcp: only the first 100,000 of 187,227 characters were read. Scopes, env expansion and approval behaviour were confirmed there. MCP resources (s4b-20) were not found in that part, so s4b-20 rests on the D2 research file's citation of the MCP specification.
- https://code.claude.com/docs/en/skills: only the first 100,000 of 112,009 characters were read. allowed-tools, disallowed-tools, context: fork and precedence were all in the readable part.
- https://code.claude.com/docs/en/cli-reference: the fetch result was too large and was saved to a file. I used the `-p` / `-c` / `-r` table from the preview only. `--output-format` behaviour (s4b-27 whyWrong[1]) rests on the D3 research file.
- Hooks and sub-agents docs pages were not fetched. s4b-06 and s4b-26 rest on the D1/D3/D5 research files, which cite those pages.
- The exam guide's own wording of 3.2 (whether it says allowed-tools "restricts") was not re-read. It does not change the verdict, because Amendment 2 requires the item to avoid a docs-false statement either way.
- No item uses session resume/fork commands, so there was nothing to check there.
