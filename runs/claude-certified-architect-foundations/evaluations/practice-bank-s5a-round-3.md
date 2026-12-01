# Evaluation — practice bank s5-a fact-check (course-builder) — round 3

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s5-a.json (30 items)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md
- Source of truth used:
  - research/claude-code-configuration-workflows.md (D3), research/prompt-engineering-structured-output.md (D4), research/agentic-architecture-orchestration.md (D1), research/context-management-reliability.md (D5), all under runs/claude-certified-architect-foundations/
  - sources/exam-guide-v1.1.txt section 9 (Q10-Q12, lines 1589-1656) for s5a-28..30
  - https://code.claude.com/docs/en/memory (fetched in full this round: /memory, /context all, path-scoped rule glob table, @import, rules discovery, troubleshooting)
  - https://code.claude.com/docs/en/commands (fetched; the page was too large for the summary, so I relied on the memory page for command behaviour)
- Repeat round: yes (rounds 1 and 2 are in evaluations/practice-bank-s5a-round-1.md and -round-2.md)
- Verdict: REWORK

Counts: product-detail 17, judgement 13. OK 29, WRONG 1, UNVERIFIABLE 0, AMBIGUOUS 0.
Non-OK item: s5a-03.

## The s5a-03 finding (settled against the official docs)

The stem asks for "the most direct way to see which memory files the developer's session actually loaded". The key is `/memory`. The explanation says "The /memory command shows which memory files are loaded in the current session."

The official docs (https://code.claude.com/docs/en/memory) say otherwise:
- "The `/memory` command lists your CLAUDE.md, CLAUDE.local.md, and other memory file locations across user and project scopes. The list includes user and project CLAUDE.md entries for files that don't exist yet." It is a list of locations plus an editor and an auto-memory toggle. It does not report what loaded.
- "To confirm the file loaded, run `/context all` in a session and check the list under **Memory files**." The troubleshooting section repeats this: "Run `/context all` and check the list under Memory files to verify the CLAUDE.md and CLAUDE.local.md files that should load at launch... Use `/memory` to open and edit the files."

The D3 research file says the same: `/memory` lists locations (including files that do not exist), and `/context` is the command that shows what actually loaded.

So the stem's "actually loaded" asks for `/context`. The keyed option and the explanation attribute that behaviour to `/memory`, which is a false product-detail claim. No option offers `/context`, so the item has no correct answer as worded. This is a different finding from the round 1 and round 2 advisories, which compared the key to the guide's bullet 3.1-S4 and to a web search. Neither read the docs section that separates the two commands.

The guide's bullet does name `/memory`. The checklist rule is that a keyed claim and an explanation must not state a false fact, and that product-detail claims must be confirmed by the research file or official docs. Both of those sources contradict the claim. The fix is the builder's, not mine. I am only recording that the item as written fails the checklist.

## Per-item results

| id | type | claim(s) checked | source(s) used | result | note |
|----|------|------------------|----------------|--------|------|
| s5a-01 | product-detail | User-level ~/.claude/CLAUDE.md applies to one person and is not shared via version control. Project ./CLAUDE.md or ./.claude/CLAUDE.md is committed and loaded on every checkout, including CI. `.claude/config.json` with a `reviewCriteria` array does not exist. | D3 research (hierarchy; user-level concept; CLAUDE.md for CI context). Docs memory page, "Choose where to put CLAUDE.md files" table. | OK | The invented config option appears only as a wrong option, and the whyWrong says so. |
| s5a-02 | product-detail | `@path` imports in CLAUDE.md; per-package files import only the relevant topic files. Copying standards into each package creates duplicates. A summary at the top does not shrink what is loaded. | D3 research (@import concept). Docs: "Imported files are expanded and loaded into context alongside the CLAUDE.md that references them." | OK | The explanation claim that each package loads only the standards it imports is true, because only that package's file's imports load. Docs advisory, not a defect: imports do not reduce the cost of the importing file. The keyed option makes each package file import only its own topics, so this does not bite. |
| s5a-03 | product-detail | `/memory` "lists the memory files [the session] loaded"; /compact does not list files. | D3 research (/memory concept); docs memory page, "View and edit with /memory" and "Troubleshoot memory issues". | WRONG | See the s5a-03 finding above. `/memory` lists locations, including files that do not exist, and opens them for editing. `/context all` shows what actually loaded. The stem asks for "actually loaded", and no option offers `/context`. The explanation states the false behaviour. Distractors /compact, asking the model to recite its prompt, and git history are correctly wrong. First raised as an advisory in round 1; not a pure repeat, see below. |
| s5a-04 | product-detail | `.claude/rules/terraform.md` with `paths: ["terraform/**/*"]` loads only when matching files are involved. A user-level file loads every session and is not team-shared. A skill must be invoked. A line in root CLAUDE.md saying "apply only to Terraform" still loads on every PR. | D3 research (path-specific rules; reduces context). Docs, "Path-specific rules". | OK | Pattern text matches the docs and research example. |
| s5a-05 | product-detail | `paths: ["**/*.test.ts"]` matches anywhere. Rule files need no listing in CLAUDE.md. Path-scoped rules load only when matching files are used. Patterns are globs, not single directories. No slash command is needed. | D3 research (glob patterns; conditional loading). Docs glob table: `**/*.ts` matches ".ts files anywhere under the base directory"; rules are "discovered recursively". | OK | Keys 0 and 2 are true. Options 1, 3 and 4 are false per docs and cannot be accidentally true. Docs say a rule loads on Read, Write or Edit of a matching file, so the test-writing scenario holds. |
| s5a-06 | product-detail | `src/api/*` matches only files directly in that folder. `src/api/**/*` reaches nested folders. | Docs glob table: `src/components/*.tsx` is ".tsx files directly in ... src/components/, not in subfolders"; `src/**/*` matches all files under src. D3 research example `src/api/**/*.ts`. | OK | Matches the stem: index.ts is matched, orders/v2/handler.ts is not. |
| s5a-07 | judgement | 2-3 concrete input/output examples fix inconsistently read prose. | D3 research 3.5 "Concrete input/output examples" (2-3 example pairs). | OK | Other options (more prose, three generations, rename step) do not define the style; none is equally defensible. |
| s5a-08 | judgement | Interview pattern surfaces considerations in an unfamiliar area before code. | D3 research 3.5 "The interview pattern". | OK | Cache invalidation and failure modes match the research example. |
| s5a-09 | judgement | Give a null-row example with expected output, then iterate on test failures. | D3 research 3.5 K1 and K2 (null-value edge case is the research's own example). | OK | The catch-all handler option drops data silently and cannot be equally good. |
| s5a-10 | judgement | Interacting problems go in one detailed message; independent ones are fixed sequentially. | D3 research 3.5 "Single-message batching vs sequential fixes". | OK | The three problems in the stem are stated as interacting. whyWrong "separate sessions cannot see each other's changes" is a reasonable judgement and not a product fact that conflicts with any source. |
| s5a-11 | judgement | Explicit report/skip categories beat "be conservative" or confidence thresholds. | D4 research 4.1 (explicit criteria; limits of confidence-based language). | OK | |
| s5a-12 | judgement | Disable the high-FP category temporarily to protect trust in the others while fixing the prompt. | D4 research 4.1 "False positive rate and developer trust". | OK | |
| s5a-13 | judgement | Explicit severity criteria with a code example per level. | D4 research 4.1 "Explicit severity criteria with concrete code examples". | OK | whyWrong "self-reported scores are poorly calibrated" is supported by D5 research 5.2-K3 and 5.5-K3. |
| s5a-14 | judgement | Flag a comment only when its claimed behaviour contradicts what the code does. | D4 research 4.1 (the guide's own contrast, quoted). | OK | |
| s5a-15 | judgement | Keys: report/skip lists plus a code example per severity level. "Highly confident" wording, "be thorough" wording and a five-finding cap do not improve precision. | D4 research 4.1. | OK | Exactly two options match the principle. |
| s5a-16 | product-detail | Tool with JSON schema, read the `tool_use` block's input, removes JSON syntax errors. Temperature 0 does not guarantee valid JSON. Few-shot examples give no guarantee. | D4 research 4.3 "Tool use with JSON schemas" (tool_use block `input` is the output). | OK | |
| s5a-17 | product-detail | Schema stops syntax errors, not semantic ones. `tool_choice: "auto"` lets the model skip the tool. Required fields do not make values correct. | D4 research 4.3 "Semantic vs syntax errors" and tool_choice concept. | OK | |
| s5a-18 | product-detail | `tool_choice: "any"` forces a tool call and lets the model pick. `auto` can return text. A named tool forces one specific tool. | D4 research 4.3 "tool_choice options" and "tool_choice any for guaranteed extraction". | OK | Option D (merge into one tool, keep auto) is correctly wrong because auto still allows prose. |
| s5a-19 | judgement | Nullable `suggested_fix`; enum with `"other"` plus a detail string. Required fields force fabrication. Forcing a tool does not change field content. | D4 research 4.3 "Schema design", "Optional/nullable fields prevent fabrication". | OK | Free-text category is the weaker pattern per the research; not equally defensible. |
| s5a-20 | product-detail | Batch requests cannot run a tool mid-request; gather the output first. `custom_id` only correlates requests to results. Batch pricing is 50% less. | D4 research 4.5 "lack of mid-request multi-turn tool calling", "custom_id". | OK | |
| s5a-21 | product-detail | `custom_id` identifies failed requests; chunk only the failed ones and resubmit. 8,000 - 240 = 7,760; 240/8,000 = 3%. Higher max_tokens does not fix oversize input. | D4 research 4.5 "custom_id" concept (same chunking example). | OK | Arithmetic is correct. |
| s5a-22 | product-detail | 24 h max batch time, no SLA. For a 30 h limit: 4 + 24 = 28 <= 30; 8 + 24 = 32 > 30. | D4 research 4.5 "Calculating batch submission frequency"; guide 4.5 sample figure of 4 hours. | OK | The research's own rule gives a maximum interval of 6 h, so 4 is the only option at or under it. The keyed explanation arithmetic is correct. |
| s5a-23 | judgement | Refine the prompt on a small representative sample before the full batch. | D4 research 4.5 "Prompt refinement on a sample before batch-scale submission". | OK | |
| s5a-24 | product-detail | Resume a named session with `--resume`, tell it which files changed. Start fresh only when most results are stale. `fork_session` is for divergent exploration. | D1 research 1.7 (named resumption; informing resumed sessions; forking; fresh vs stale). | OK | Advisory only: `fork_session` is the SDK option name (the CLI flag is spelled `--fork-session`). It appears only in a wrong option and does not change its wrongness. |
| s5a-25 | product-detail | An intercepting (PreToolUse) hook blocks a call deterministically. A PostToolUse hook runs after the call and cannot stop it. Temperature and prompt wording are not guarantees. | D1 research 1.4/1.5 (prompt vs programmatic enforcement; PreToolUse deny; PostToolUse timing). Docs memory page notes that a PreToolUse hook is the way to block an action. | OK | |
| s5a-26 | product-detail | Subagents do not inherit coordinator context; put the diff and findings in the prompt. If `Task` were missing from `allowedTools` no subagent would spawn. No shared memory between invocations. | D1 research 1.2 "Subagent Context Isolation", 1.3 "The Task/Agent Tool and allowedTools" and "Explicit Context Passing". | OK | Minor looseness, not a defect: the explanation says a subagent starts with "only what its prompt gives it". The research adds its own system prompt and project CLAUDE.md. The conclusion (no diff, so nothing to review) still holds. |
| s5a-27 | judgement | Put a key-findings summary first and group details under per-file headers to counter lost-in-the-middle. | D5 research 5.1 "Context rot" and "Positional structuring". | OK | |
| s5a-28 | product-detail | Guide sample Q10: stem, four options, key A. | exam-guide-v1.1.txt lines 1589-1605. | OK | Stem and options match section 9 exactly. The explanation and whyWrong are the guide's text, condensed. Key A. |
| s5a-29 | product-detail | Guide sample Q11: stem, four options, key A. | exam-guide-v1.1.txt lines 1607-1628. | OK | Matches exactly. Key A. |
| s5a-30 | judgement | Guide sample Q12: stem, four options, key A. | exam-guide-v1.1.txt lines 1633-1656. | OK | Matches exactly. Key A. |

## Persisting issues

- s5a-03 (/memory vs /context): first raised as an advisory in round 1 and re-reviewed as acceptable in round 2. It was not treated as a defect then because the guide's bullet 3.1-S4 names `/memory`, and no option offered `/context`. This round the official docs page was read: it states that `/memory` lists locations (including files that do not exist) and that `/context all` is how you confirm what loaded. The stem asks for what was "actually loaded", so the item is now recorded as WRONG. It is the same item, now with a source that settles it.
- No other earlier-round issue persists. The round 1 length-bias defect (item 4 of the old checklist) is not part of this checklist and I did not re-check it.

## Not checked

- Only the memory docs page was fetched in full. The other product-detail claims (tool_choice values, batch limits, `--resume`, hook timing, Task/allowedTools) were confirmed against the four research files, which cite official Anthropic pages, and not re-fetched from the live docs.
- https://code.claude.com/docs/en/commands was fetched but returned too large to read; I did not read its /memory and /context entries directly. The memory page's statements on both commands were enough to decide s5a-03.
- Option-length balance and style were not re-checked; they are outside this checklist.
