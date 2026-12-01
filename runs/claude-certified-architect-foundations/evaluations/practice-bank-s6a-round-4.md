# Evaluation — practice bank s6-a fact-check (s6a-07 only) — round 4

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s6-a.json (item s6a-07 only)
- Checklist: /home/user/claude-certified-architect-foundations/runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md
- Source of truth used:
  - research/agentic-architecture-orchestration.md (D1): "Programmatic Enforcement vs Prompt-Based Guidance for Workflow Ordering", "Programmatic Prerequisite Gates" (1.4-S1)
  - research/tool-design-mcp-integration.md (D2): "tool_choice configuration (auto / any / tool / none)" (2.3-K4/S4/S5)
  - Earlier verdict read: evaluations/practice-bank-s6a-round-3.md (s6a-07 AMBIGUOUS, the only non-OK item; the other 29 were OK)
  - No web fetch this round. The claims were checkable against the research files, which cite the official docs.
- Repeat round: yes (last allowed rework round)
- Verdict: PASS

## Checklist results (s6a-07)

| # | Checklist item | Result | Evidence or issue |
|---|----------------|--------|-------------------|
| 1 | Classified as product-detail; stem, keyed option, explanation and fact-dependent distractors confirmed against research or docs | PASS | The stem asks which approach "guarantees the order". D2 tool_choice concept: `tool` forces a named tool, "useful for ensuring a particular step (e.g., an extraction or metadata step) always runs first in a pipeline; subsequent steps are then driven in follow-up turns". Its example uses `extract_metadata` itself. Keyed option 3 and the explanation match this. |
| 2 | Exactly one option guarantees the stated order | PASS | Option 3 (force extract_metadata via tool_choice on the first request) is the only guarantee. Option 0 ("any") guarantees only some tool call. D2: "leaves the choice of which tool up to the model". Option 1 (capitalised prompt emphasis) is prompt-based guidance. D1: "non-zero failure rate". Option 2 (few-shot examples) is likewise prompt-based, and its wording does not describe a code-level gate. |
| 3 | The new option 2 (few-shot examples) is a genuine non-guarantee | PASS | Option 2 reads "Add three few-shot examples to the prompt in which extract_metadata is always called before match_to_catalog." Examples are in-context guidance and run no code outside the model. They fall under D1's "Programmatic Enforcement vs Prompt-Based Guidance" (prompt instructions "can occasionally skip, misorder, or forget"). The round-3 defect is gone. The withholding/prerequisite-gate wording that matched D1 1.4-S1 has been removed. |
| 4 | No other option (0, 1) is now equally defensible | PASS | Option 0 does not choose which tool, so match_to_catalog could still be called first (D2). Option 1 is emphasis only. Neither is a deterministic ordering mechanism, so neither is accidentally true. |
| 5 | Each whyWrong gives a correct reason | PASS | 0: "'any' guarantees some tool call, not which one. It could still be match_to_catalog." Correct per D2. 1: "Emphasis in a prompt can still be ignored in some runs." Correct per D1. 2: "Examples make the right order more likely, but the model can still skip the step in some runs." Correct per D1. The explanation ("Forced tool selection makes the model call a specific named tool... on the first turn guarantees the metadata step comes first. Later turns can then use the enrichment tools.") matches D2. |
| 6 | Option 2 and its whyWrong do not misstate a fact | PASS | No false factual claim in either. The orchestrator reports the validator's length-balance check passed. I did not re-run it. |

## Persisting issues

None. The round-3 issue (s6a-07: option 2 equally defensible as a programmatic gate) is resolved. Option 2 is now a few-shot prompt, which is a non-guarantee.

## Not checked

- The other 29 items were not re-checked. The orchestrator reports no change since round 3, and round 3 rated them OK. I did not diff the file against the round-3 version.
- The validator's length-balance result was taken from the orchestrator, not re-run.
- Carried-over caveat from round 3, not a defect: current platform docs say tool_choice "any" and "tool" are rejected on some newest models and with manual extended thinking. s6a-07 states the general mechanism that matches the exam guide and D2, so it is not marked WRONG. The orchestrator can decide whether the bank should mention this.
