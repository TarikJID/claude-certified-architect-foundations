# Evaluation — practice bank s1-b fact-check — round 3

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s1-b.json (30 items, S1)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md, plus Amendment 2 of dispatch/practice-bank-brief.md. Strict AMBIGUOUS rule applied: a "wrong" option must not be a valid alternative that also satisfies the stem, and a whyWrong must not rest on an unsupported or false fact.
- Source of truth used: research/agentic-architecture-orchestration.md (D1), research/tool-design-mcp-integration.md (D2), research/prompt-engineering-structured-output.md (D4), research/context-management-reliability.md (D5), all read in full. Official docs fetched: https://code.claude.com/docs/en/sub-agents, https://code.claude.com/docs/en/agent-sdk/subagents, https://code.claude.com/docs/en/mcp (sections on .mcp.json, env expansion, user scope, MCP resources). Rounds 1 and 2 read for context only.
- Repeat round: yes (rounds 1 and 2 checked style and keys against the domain map only)
- Verdict: REWORK

Counts: product-detail 9 (2, 13, 14, 15, 16, 18, 19, 20, 29), judgement 21. OK 27, WRONG 1, AMBIGUOUS 2, UNVERIFIABLE 0.
Non-OK ids: s1b-02 (WRONG), s1b-29 (AMBIGUOUS), s1b-30 (AMBIGUOUS).

## Per-item table

| id | type | claim(s) checked | source(s) | result | note |
|---|---|---|---|---|---|
| s1b-01 | judgement | Coordinator picks only needed subagents; caching and single-agent options inferior | D1 research, "Coordinator Responsibilities"; D2 "Tool-set size" | OK | Matches 1.2-K3. |
| s1b-02 | product-detail | Subagents get only the prompt; "No such automatic inheritance exists"; "Subagents do not share memory between invocations" | D1 "Explicit Context Passing" (notes "unless a fork or explicit resume is used"); docs sub-agents + agent-sdk/subagents ("What subagents inherit", "Forked subagents", `memory` field, CLAUDE.md loaded) | WRONG | Key (put facts in the prompt) is right per guide and docs. But whyWrong[0] says no automatic inheritance exists. Per the docs a fork copies the parent conversation, and from v2.1.302 Claude can start forks with nothing configured. whyWrong[2] says subagents share no memory across invocations. Per the docs, subagents load CLAUDE.md and have a persistent `memory` field. Both distractors describe real features, and both whyWrong statements are false per the docs. Amendment 2 requires the item not to be false per the docs. Rework: reword the distractors and whyWrongs to "not the way the coordinator hands over case facts" without absolute claims. Add a docs nuance sentence about forks. |
| s1b-03 | judgement | Hub-and-spoke: all communication via coordinator | D1 "Hub-and-Spoke" | OK | Shared-DB distractor is described as free-for-all, so it is not equally defensible. |
| s1b-04 | judgement | Narrow decomposition is the root cause | D1 "Risks of Overly Narrow Task Decomposition" | OK | |
| s1b-05 | judgement | Programmatic prerequisite gate beats prompt wording, few-shot or a second model call | D1 "Programmatic Enforcement", "Prerequisite Gates" | OK | |
| s1b-06 | judgement | Structured handoff: customer ID, root cause, amount, recommended action | D1 "Structured Handoff Summaries" | OK | Matches the guide wording. |
| s1b-07 | judgement | Money and identity rules need deterministic enforcement (multi) | D1 "Programmatic Enforcement vs Prompt-Based Guidance" | OK | Exactly two defensible options (B, E). |
| s1b-08 | judgement | Decompose a multi-concern message, investigate in parallel with shared context, synthesize | D1 "Multi-Concern Request Decomposition" | OK | |
| s1b-09 | judgement | Per-item pass plus cross-item integration pass for attention dilution | D1 "Per-File Local Analysis Plus Cross-File Integration Pass"; D4 4.6 multi-pass | OK | Research example is code files. The transcript audit is a straightforward analogue. |
| s1b-10 | judgement | Dynamic decomposition for open-ended investigation | D1 "Dynamic Adaptive Decomposition" | OK | |
| s1b-11 | judgement | Map, find high-impact areas, then adaptive prioritized plan | D1 "Adaptive Investigation Planning" | OK | Minor looseness. whyWrong[0] says "fixed list of categories", while the option says "classify, count by category". The fixed-pipeline criticism still holds. |
| s1b-12 | judgement | Known, fixed aspects call for a fixed prompt chain | D1 "Prompt Chaining" | OK | |
| s1b-13 | product-detail | Return isError with errorCategory, isRetryable and a description | D2 "MCP isError flag", "Structured error categorization taxonomy"; MCP spec; docs mcp (`isError: true` text reaches Claude) | OK | Field names follow the guide convention. The docs do not contradict them. |
| s1b-14 | product-detail | Business-rule error is non-retryable and has a customer-friendly explanation | D2 "Retryable vs non-retryable errors" | OK | |
| s1b-15 | product-detail | Transient is retryable, business is explained, validation and permission are not retried (multi) | D2 error taxonomy | OK | Exactly two defensible options (A, C). |
| s1b-16 | product-detail | Access failure vs valid empty result | D2 "Distinguishing access failures from valid empty results"; D5 5.3-K2 | OK | |
| s1b-17 | judgement | Local retry in the subagent, then propagate with attempts and partial results | D2 "Local error recovery before escalation"; D5 "Local recovery before propagation" | OK | |
| s1b-18 | product-detail | Project .mcp.json with ${VAR} expansion; user scope in ~/.claude.json is personal | D2 "MCP server scoping", "Environment variable expansion"; docs mcp (Project scope, expansion in command/args/env/url/headers, user scope stored in ~/.claude.json) | OK | Option C (user-level file) is the same as the current practice in the stem and is not shared, so it is not a valid alternative. |
| s1b-19 | product-detail | Richer MCP tool description fixes preference for built-in Grep | D2 "Tool description quality vs built-in tool preference" | OK | Minor: whyWrong[3] ("MCP servers cannot be turned into built-in tools, load order is not the problem") is not in the research. It is consistent with the docs, which have no mechanism for user-defined built-ins, so I did not fail it. Option A's "allowed tools" wording is loose, since allowed tools only pre-approve, but that option is wrong either way. |
| s1b-20 | product-detail | MCP resources expose a content catalog and cut exploratory calls | D2 "MCP resources for content catalogs"; docs mcp "Use MCP resources" | OK | Docs nuance for the orchestrator. Per the docs, Claude Code exposes resources through @-mentions and an automatically provided list/read tool. The agent does not automatically have the catalog in context. "Sees what exists up front" follows the guide and research wording and is not contradicted outright. The explanation has no docs-nuance sentence, which Amendment 2 expects only where the guide and docs disagree. |
| s1b-21 | judgement | Community server for Jira, custom server for the proprietary ledger (multi) | D2 "Community MCP servers vs custom implementations" | OK | Exactly two defensible options (A, D). |
| s1b-22 | judgement | Two to four targeted few-shot examples for ambiguous tool choice | D4 4.2 "Few-shot examples for ambiguous-case handling" | OK | Stem rules out the "more description" distractor (descriptions already detailed). |
| s1b-23 | judgement | Retry with the specific error for format problems, not for absent information | D4 4.4 "Retry-with-error-feedback", "Limits of retry" | OK | Option C (parse downstream) is weaker, since it drops the check that caught the problem. It is not a handling of failed summaries. Noted as the closest distractor, not failed. |
| s1b-24 | judgement | Independent review instance beats same-session self-review and extended thinking | D4 4.6 "Independent review instances", prerequisite "Extended thinking" | OK | |
| s1b-25 | judgement | Explicit request for a human means escalate immediately | D5 "Immediate escalation on explicit request", "Unreliable complexity proxies" | OK | |
| s1b-26 | judgement | Multiple matches: ask for an additional identifier | D5 "Clarification over heuristic disambiguation" | OK | |
| s1b-27 | judgement | Escalate on policy silence and on no progress (multi) | D5 "Escalation trigger taxonomy", "Escalation on policy silence" | OK | Exactly two defensible options (C, E). |
| s1b-28 | judgement | Scratchpad file plus subagent delegation address context degradation (multi) | D5 5.4-K1/K2/K3 | OK | Stem symptom ("typical return timelines") matches 5.4-K1. |
| s1b-29 | product-detail | Manifest plus exported state is the recovery design. whyWrong[1] "A crash loses the conversation". whyWrong[3] resume is unsafe because of stale results | D5 "Structured state exports and manifests"; D1 prerequisite "Session identifiers and transcript storage" (transcripts persisted to disk automatically, resumable) and "Fresh Session vs Resuming" (resume is a judgement call) | AMBIGUOUS | Key follows 5.4-K4/S4. whyWrong[1] states a crash loses the conversation. The D1 research says session transcripts persist to disk and can be resumed, so the claim is unsupported or false for Claude Code and the Agent SDK. Option D (resume from stored transcript) is a documented valid recovery. Only its "trust earlier results as current" clause is unsound, and whyWrong[3] hedges with "may be stale", so it is not equally defensible as written. Option C (batches of ten, redo an interrupted batch) is a real checkpoint pattern. whyWrong[2] "does not keep partial findings" is not stated in the option. Rework: make the distractors unambiguously weaker, and drop or qualify the absolute "a crash loses the conversation". |
| s1b-30 | judgement | Temporal metadata: collection dates let the synthesis read differences as change over time | D5 "Temporal metadata to prevent false contradictions" (5.6-K4/S4); "Annotating conflicting statistics" (5.6-K3) | AMBIGUOUS | The stem already says each status is "dated March 4" and "dated March 6". The key says to require each subagent to include the collection date. As written, the fix is already satisfied, so the key is vacuous or the stem leaks it. The failure in the stem is that the synthesis step ignored dates that exist. Option A (carrier is authoritative, drop the warehouse value) is also a defensible practice, since the later and more authoritative source wins. Its whyWrong ("drops information") is a judgement, not a fact. Rework: state in the stem that the subagent outputs carry no dates, and make option A clearly worse. |

## Checklist results

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Classify every item as product-detail or judgement | PASS | 9 product-detail, 21 judgement (see the table). |
| 2 | Product-detail claims confirmed in the research files or official docs, with the source recorded per item | FAIL | Recorded for all 30. Not confirmed for item 2 (contradicted by the docs). Item 29 whyWrong[1] is not supported (the D1 research says transcripts persist). |
| 3 | Judgement keys follow the guide or research principle, and no distractor is equally defensible | FAIL | Item 30: the key is vacuous against the stem, and option A is defensible. Item 29: options C and D are arguably valid. |
| 4 | No accidentally true distractor, and no explanation or whyWrong stating a false fact | FAIL | Item 2 whyWrong[0] and [2] contradict the docs. Item 29 whyWrong[1] is unsupported or false. |
| 5 | Amendment 2 (the guide keyed, not false per the docs, answers not set against each other) | FAIL | Item 2 keys the guide's isolation model but states docs-false absolutes. Item 20 is borderline and noted. |

## Persisting issues

None. The only defect from rounds 1 and 2 (option-length giveaway) is not re-examined here. The three non-OK items are new findings that the earlier rounds could not catch, because they checked only against the domain map.

## Not checked

- Docs for 5.x behaviour (session persistence, /compact) were not fetched. Item 29 relies on the D1 research file's session-persistence concept.
- The docs MCP page was read in two chunks. The first 100,000 characters (scopes, expansion) and the later section (resources) were both seen. The truncated middle portion was not needed.
- practice-bank-eval-checklist.md and the keydiff and validate scripts were not run. They are outside this checklist.
