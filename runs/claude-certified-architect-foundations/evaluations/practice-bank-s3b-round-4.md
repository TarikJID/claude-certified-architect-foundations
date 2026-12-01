# Evaluation — practice bank s3-b (course-builder), fact-check round — round 4

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s3-b.json (30 items, S3)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md
- Source of truth used: runs/claude-certified-architect-foundations/research/agentic-architecture-orchestration.md (D1), opened by exact path. Headings used for s3b-02: "Hub-and-Spoke Coordinator Architecture", "Risks of Overly Narrow Task Decomposition", "Partitioning Research Scope Across Subagents to Minimize Duplication", "Explicit Context Passing to Subagents", "Parallel Subagent Spawning in a Single Turn". No web fetch needed this round.
- Repeat round: yes (round 3 file: practice-bank-s3b-round-3.md; its only non-OK item was s3b-02)
- Verdict: PASS

## Scope of this round

The orchestrator reports only s3b-02 changed since round 3. This round re-judges s3b-02 in full. The other 29 items are carried forward from the round 3 verdicts. I re-read the whole JSON file and saw nothing that contradicts those verdicts, but I could not diff it against the round 3 version because the repo is not a git repository.

## s3b-02 detailed check

Revised stem constraints: the two subagents must keep running at the same time to stay inside a two-minute budget, and all agent communication must go through the coordinator.

| Option | Verdict under the new constraints | Check |
|---|---|---|
| 0 (coordinator assigns distinct subtopics or source types) | Only defensible option (key) | Matches D1 "Partitioning Research Scope", which assigns each subagent a distinct, non-overlapping subtopic, source type or time period. It runs in parallel and stays coordinator-mediated. The stem's "most directly reduces" fits. |
| 1 (subagents message each other) | Excluded by the stem | The stem forbids non-coordinator communication. D1 "Hub-and-Spoke" says subagents communicate only with the coordinator. |
| 2 (run sequentially, second skips first's URLs) | Excluded by the stem | The stem requires simultaneous running. The mechanism would work, and D1 "Explicit Context Passing" supports putting the URLs in the second prompt. D1 "Parallel Subagent Spawning" supports the cost of losing parallelism. |
| 3 (report-generation subagent dedupes after the draft) | Clearly worse | The stem says duplicates waste tokens in the synthesis step, which comes before the report draft. Late cleanup does not stop that spend and does not fix the overlapping assignments. |

Per-whyWrong correctness:
- Option 1: "breaks the rule that all communication goes through the coordinator... loses central control of information flow." Supported by the stem and D1 Hub-and-Spoke. Correct.
- Option 2: "breaks the parallel, two-minute budget. Passing the first run's URLs would reduce overlap, but it costs the speed the system needs." This fixes the round 3 defect. The unsupported "relies on the second agent's memory" claim is gone. The reason is now the stem's own constraint, and the concession is true. Correct.
- Option 3: "happens after the tokens were already spent. It does not fix the overlapping assignments." Consistent with the stem and D1. Correct.
- Explanation: "Duplication starts when two agents get the same assignment... works in parallel and keeps the coordinator in control." Matches D1 "Risks of Overly Narrow Task Decomposition" (duplicated work comes from vague, overlapping assignments). Correct.

Does the key truly prevent the duplicate sources? Yes. The stem's cause is that both agents got the identical assignment "research renewable energy storage". D1 names this exact cause and the exact fix, and scopes that do not overlap remove the shared target. Distinct subtopics or source types are the research file's own listed partition axes. The stem asks which change "most directly reduces" duplication, not eliminates it, so residual URL overlap across subtopics does not undermine the key.

No distractor is now equally defensible. Result for s3b-02: OK.

## Per-item table (all 30)

| id | type | claim(s) checked | source(s) | result | note |
|---|---|---|---|---|---|
| s3b-01 | judgement | Narrow decomposition is the root cause | D1 Risks of Narrow Decomposition (round 3) | OK | carried forward |
| s3b-02 | judgement | Partition scope; option 2 now excluded by the parallel constraint, option 1 by the coordinator-only constraint | D1 Partitioning, Hub-and-Spoke, Risks of Narrow Decomposition, Explicit Context Passing, Parallel Spawning | OK | re-verified this round; see above |
| s3b-03 | judgement | Select subagents by query complexity | D1 Coordinator Responsibilities (round 3) | OK | carried forward |
| s3b-04 | judgement | Coordinator gap-check and re-delegation loop | D1 Iterative Refinement Loop (round 3) | OK | carried forward |
| s3b-05 | product-detail | Hub-and-spoke benefits; context isolation | D1; subagents doc (round 3) | OK | carried forward |
| s3b-06 | product-detail | Subagent input is the prompt only | D1 Subagent Context Isolation; subagents doc (round 3) | OK | carried forward |
| s3b-07 | judgement | Programmatic gate over prompt rules | D1 Programmatic Enforcement (round 3) | OK | carried forward |
| s3b-08 | judgement | Decompose and run in parallel | D1 Multi-Concern Decomposition (round 3) | OK | carried forward |
| s3b-09 | judgement | Gate the approval rule only | D1 Programmatic Enforcement (round 3) | OK | carried forward |
| s3b-10 | judgement | Redaction as a prerequisite gate | D1 Prerequisite Gates (round 3) | OK | carried forward |
| s3b-11 | judgement | Structured handoff contents | D1 Structured Handoff Summaries (round 3) | OK | carried forward |
| s3b-12 | judgement | Fixed pipeline for a known sequence | D1 Prompt Chaining (round 3) | OK | carried forward |
| s3b-13 | judgement | Dynamic decomposition for open-ended work | D1 Dynamic Adaptive Decomposition (round 3) | OK | carried forward |
| s3b-14 | judgement | Per-document passes plus an integration pass | D1; D4 (round 3) | OK | carried forward |
| s3b-15 | judgement | Adaptive prioritized plan | D1 Adaptive Investigation Planning (round 3) | OK | carried forward |
| s3b-16 | judgement | Fixed pipeline for predictable work | D1 (round 3) | OK | carried forward |
| s3b-17 | judgement | Structured error metadata | D2 (round 3) | OK | carried forward |
| s3b-18 | product-detail | Access failure vs valid empty result | D2; D5 (round 3) | OK | carried forward |
| s3b-19 | judgement | Local retry; propagate only unresolved errors | D2; D5 (round 3) | OK | carried forward |
| s3b-20 | product-detail | `.mcp.json` with `${VAR}` expansion | D2; MCP docs (round 3) | OK | carried forward |
| s3b-21 | product-detail | `~/.claude.json` for personal servers | D2; MCP docs (round 3) | OK | carried forward |
| s3b-22 | product-detail | MCP resource as a content catalog | D2 (round 3) | OK | carried forward |
| s3b-23 | judgement | Few-shot examples for varied citation structure | D4 (round 3) | OK | carried forward |
| s3b-24 | product-detail | Schema checks syntax, not semantics | D4 (round 3) | OK | carried forward |
| s3b-25 | judgement | Independent review instance | D4 (round 3) | OK | carried forward |
| s3b-26 | judgement | Clarify instead of guessing | D5 (round 3) | OK | carried forward |
| s3b-27 | judgement | State export and manifest | D5 (round 3) | OK | carried forward |
| s3b-28 | judgement | Annotate conflicting values | D5 (round 3) | OK | carried forward |
| s3b-29 | judgement | Temporal metadata | D5 (round 3) | OK | carried forward |
| s3b-30 | judgement | Claim-source mappings | D5 (round 3) | OK | carried forward |

Summary: OK 30, WRONG 0, AMBIGUOUS 0, UNVERIFIABLE 0.

## Persisting issues

None. The s3b-02 issue first raised in round 3 (option 2 a valid alternative with an unsupported whyWrong) is resolved. The stem now excludes option 2 by its own constraint, and the whyWrong gives that supported reason.

## Not checked

- The other 29 items were not re-verified against sources this round. They rest on the round 3 verdicts and the orchestrator's mechanical check that only s3b-02 changed. I could not diff the file because the repo is not a git repository.
- D3 research and the exam guide were not opened. No s3-b item is a D3 item.
- Answer-length balance and style are outside this checklist.
