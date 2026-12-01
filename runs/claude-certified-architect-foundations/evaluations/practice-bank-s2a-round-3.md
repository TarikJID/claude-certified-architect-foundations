# Evaluation — practice bank s2-a (fact-check) — round 3

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s2-a.json (30 items, scenario S2)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md
- Source of truth used: research files D3 (claude-code-configuration-workflows.md), D1 (agentic-architecture-orchestration.md), D4 (prompt-engineering-structured-output.md), D5 (context-management-reliability.md); sources/exam-guide-v1.1.txt (§6 task 3.1 lines 570-602; §9 Q4-Q6 lines 1428-1499); official docs fetched: https://code.claude.com/docs/en/memory and https://platform.claude.com/docs/en/build-with-claude/batch-processing
- Repeat round: yes (rounds 1 and 2 checked style, keys and guide fidelity, not product facts against the research files; round 1 verdict REWORK on length cues, round 2 PASS)
- Verdict: REWORK

## Summary

- Product-detail items: 18 (01-07, 09-13, 19, 20, 21, 23, 25, 26). Judgement items: 12 (08, 14-18, 22, 24, 27-30).
- Results: OK 28, WRONG 1 (s2a-03), AMBIGUOUS 1 (s2a-04), UNVERIFIABLE 0.
- Non-OK ids: s2a-03, s2a-04.
- Reason for REWORK: both items state that `/memory` shows which memory files were (actually) loaded. The D3 research file (concept "/memory command for inspecting loaded memory files") and the official memory doc say otherwise: `/memory` lists memory-file locations, including files that do not exist yet. What actually loaded is confirmed with `/context` (the doc says `/context all`, "Memory files" list). Rounds 1 and 2 passed this because exam guide §6 3.1 skills bullet (line 601) uses the same phrasing ("Using the /memory command to verify which memory files are loaded..."). The guide and the product docs disagree, so the orchestrator may decide how to reconcile. The bank's text goes further than the guide in s2a-03 ("actually loaded").
- Samples s2a-07, 08, 09: re-compared with guide §9 Q4, Q5, Q6 (lines 1430-1499). Stems, options, key A, and explanation/whyWrong content still match.

## Per-item table

| id | type | claim(s) checked | source(s) | result | note |
|----|------|------------------|-----------|--------|------|
| s2a-01 | product-detail | ~/.claude/CLAUDE.md is user-only, not shared via VCS; project CLAUDE.md is committed and shared | D3 "User-level CLAUDE.md is personal"; memory doc scope table ("Only you" vs "Team members via source control") | OK | Distractors (manual copy, paste prompt, post-gen script) are not equally good fixes. |
| s2a-02 | product-detail | @import pulls in files; package-level CLAUDE.md; user-level not shared; skills on demand | D3 "@import syntax"; memory doc "Import additional files", "How CLAUDE.md files load" | OK | Subdirectory CLAUDE.md loads on demand (doc), so "unrelated conventions not loaded" holds for the keyed design. |
| s2a-03 | product-detail | "/memory ... to see which memory files were actually loaded"; explanation "/memory shows which memory files are loaded"; .claude/rules/ split | D3 "/memory command" concept; memory doc "View and edit with /memory" and "Claude isn't following my CLAUDE.md"; guide §6 3.1 line 601 | WRONG | Keyed option 3 and the explanation misstate the command. Research and docs: /memory lists locations (including non-existent files) and opens them; `/context` shows what actually loaded. Rules split (key 0) is correct (D3 ".claude/rules/ directory"). Other options not accidentally true. Guide wording is looser than the docs. |
| s2a-04 | product-detail | "/memory lists the memory files loaded in a session; comparing the two lists shows whether one developer is missing a file" | Same as s2a-03 | AMBIGUOUS | Matches the guide's phrasing, but the docs say /memory lists all locations incl. non-existent files, so it cannot show a "missing" file; /context is the documented loaded-files check. Other options are clearly weaker, so the diagnostic intent is right; the command attribution is not supported by research/docs. |
| s2a-05 | product-detail | Directory-level CLAUDE.md scopes to subdirectory; shared via VCS; user-level personal; skills on demand | D3 hierarchy concept; memory doc "How CLAUDE.md files load" (subdirectory files load on demand) | OK | |
| s2a-06 | product-detail | User-level for personal preference; project CLAUDE.md, repo rules, and .claude/commands/ are shared | D3 hierarchy/user-level concepts; D3 "Project-scoped vs user-scoped commands" | OK | Distractors all genuinely shared, so correctly wrong for a non-agreed preference. |
| s2a-07 | product-detail | Guide sample Q4 | exam-guide-v1.1.txt §9 lines 1430-1447 | OK | Verbatim match; key A. |
| s2a-08 | judgement | Guide sample Q5 | exam-guide-v1.1.txt §9 lines 1449-1474 | OK | Verbatim match; key A. |
| s2a-09 | product-detail | Guide sample Q6 | exam-guide-v1.1.txt §9 lines 1476-1499 | OK | Verbatim match; key A. |
| s2a-10 | product-detail | paths: ["terraform/**/*"] frontmatter scopes a rule; loads only on matching files; root CLAUDE.md always loaded; user-level not shared | D3 "Path-specific rules" and "Path-scoped conditional loading" (example is the same glob); memory doc "Path-specific rules" | OK | |
| s2a-11 | product-detail | Glob in paths matches by type/name anywhere; one source vs many copies; user-level not shared | D3 "Glob patterns for conventions spanning multiple directories"; memory doc glob table | OK | |
| s2a-12 | product-detail | **/migrations/*.sql glob covers all services; directory-level CLAUDE.md is directory-bound; rule loads only when matching files touched; user-level personal | D3 glob and "Choosing path-specific rules" concepts; memory doc ("A path-scoped rule loads when Claude uses the Read, Write, or Edit tool on a matching file") | OK | Option 2 says "edited"; docs say read/write/edit. Narrower wording, not false for the stated situation. |
| s2a-13 | product-detail | src/components/*.test.tsx matches only direct children; **/*.test.tsx matches any depth | Memory doc glob table (`src/components/*.tsx` "directly in ... not in subfolders", `**/*.ts` anywhere); D3 glob concept | OK | |
| s2a-14 | judgement | Concrete input/output examples fix inconsistent prose interpretation; 2-3 examples | D3 "Concrete input/output examples" (3.5-K1) | OK | Plan mode and more prose are weaker under that principle. |
| s2a-15 | judgement | Tests first, iterate on failures | D3 "Test-driven iteration" (3.5-K2) | OK | |
| s2a-16 | judgement | Interview pattern for unfamiliar domains | D3 "The interview pattern" (3.5-K3), caching example | OK | |
| s2a-17 | judgement | Specific null test cases with expected output; run tests and share failures (two keys) | D3 "Concrete input/output examples" (null edge case example) and "Test-driven iteration" | OK | Exactly two defensible options. |
| s2a-18 | judgement | Interacting issues in one detailed message; independent ones sequentially | D3 "Single-message batching vs sequential fixes" (3.5-K4/S5) | OK | Source for this rule is the exam guide wording only (the research file states no product doc covers it). Fine for a judgement item. whyWrong for option 2 ("Separate sessions cannot see each other's changes") is read as isolated copies, which the option's "then merge" implies. |
| s2a-19 | product-detail | Loop continues on stop_reason "tool_use", ends on "end_turn"; text-presence and phrase checks and iteration cap are anti-patterns | D1 "Agentic Loop Lifecycle" and "Termination Anti-Patterns" | OK | Option 3 matches anti-pattern 3; option 0 matches anti-pattern 2. |
| s2a-20 | product-detail | Subagents do not inherit coordinator context or share memory between invocations; must pass findings in the prompt | D1 "Subagent Context Isolation", "Explicit Context Passing"; D3 "Subagents and isolated context" | OK | |
| s2a-21 | product-detail | Hook intercepting tool calls blocks the write deterministically; prompt/few-shot probabilistic; post-run review does not prevent | D1 "Programmatic Enforcement vs Prompt-Based Guidance", "PreToolUse Hooks" (deny with reason); memory doc ("To block an action regardless of what Claude decides, use a PreToolUse hook") | OK | |
| s2a-22 | judgement | 40 of 45 analyzed files changed: new session with structured summary beats resume or fork | D1 "Fresh Session with Structured Summary vs Resuming with Stale Tool Results" (1.7-K4: resume when mostly valid, fresh when not) and "Informing Resumed Sessions About File Changes" | OK | Option 1 (resume + list changes) is the principle for a few changed files; whyWrong states that qualifier, and 40/45 is mostly stale. Closest distractor but not equally defensible. |
| s2a-23 | product-detail | fork_session creates independent branches from a shared baseline; resume continues one conversation | D1 "Session Forking" and "Named Session Resumption" | OK | |
| s2a-24 | judgement | Explicit categorical criteria; temporarily disable noisy categories; "be conservative" and self-rated confidence are weak filters | D4 4.1 concepts (explicit criteria, limits of confidence filtering, false positive rate and trust) | OK | Run-twice consensus option (2) is not a documented technique and does not remove consistent style complaints; whyWrong is a reasoned judgement, not a false fact. |
| s2a-25 | product-detail | Tool with JSON schema, forced via tool_choice, read from tool_use input; eliminates syntax errors; examples do not guarantee valid syntax | D4 "Tool use with JSON schemas", "tool_choice options", "Semantic vs syntax errors" | OK | |
| s2a-26 | product-detail | Batches API 50% discount, up to 24h, no latency guarantee; blocking pre-merge needs synchronous API | D4 "Message Batches API fundamentals", "Batch-appropriate workloads"; batch-processing doc ("50 percent", "most batches ... within 1 hour", "Batches expire if processing does not complete within 24 hours") | OK | The docs do not use the phrase "no SLA"; they give the 24-hour expiry and no completion guarantee, which supports the whyWrong. |
| s2a-27 | judgement | Persistent facts block outside summarized history; summarizer must preserve exact values; lost-in-the-middle; model cannot restate what is lost | D5 5.1-K1, 5.1-K2, 5.1-S1 | OK | Exactly two keys. |
| s2a-28 | judgement | Trim tool output to relevant fields before it enters context | D5 "Tool-result context bloat" and "Tool-result clearing / trimming to relevant fields" (5.1-K3/S3) | OK | |
| s2a-29 | judgement | Local retry then structured error context (failure type, attempts, partial results, alternatives); silent success and whole-run restart are anti-patterns | D5 "Structured error context", "Anti-patterns", "Local recovery before propagation" (5.3) | OK | Grammar slip in option 3 ("have finished its work") noted in round 2; cosmetic, not factual. |
| s2a-30 | judgement | 97% aggregate can mask weak segments; validate by type and area; stratified sampling incl. high-confidence; raw confidence uncalibrated | D5 "Aggregate accuracy metrics masking segment-level failures", "Stratified random sampling", "Field-level confidence scores calibrated" (5.5) | OK | Guide scenario is extraction; applying it to generated tests follows the same principle. |

## Persisting issues

None carried over from round 1 (length cue, resolved in round 2). The /memory finding is new in round 3; it was not examined in rounds 1-2 against the research file (round 1 noted the research nuance but accepted it as matching the guide bullet).

## Not checked

- Official docs for hooks, sessions/fork_session, subagent isolation and tool_choice were not re-fetched. Those claims rest on the D1/D4 research files, which cite those docs, and the research files were not contradicted by anything I read.
- The exam guide text for 3.5-K4/S5 and domain 4/5 bullets was not opened; those items rely on the research files' verbatim citations of the guide.
- Character lengths and JSON schema validity were not re-checked (out of scope for this checklist).
