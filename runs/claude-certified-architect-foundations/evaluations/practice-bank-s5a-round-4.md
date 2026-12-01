# Evaluation — practice bank s5-a fact-check (course-builder) — round 4

- Output evaluated: /home/user/claude-certified-architect-foundations/practice-app/questions/s5-a.json (30 items)
- Checklist: runs/claude-certified-architect-foundations/dispatch/practice-bank-factcheck-checklist.md, with Amendment 2 of runs/claude-certified-architect-foundations/dispatch/practice-bank-brief.md for s5a-03
- Source of truth used:
  - https://code.claude.com/docs/en/memory (fetched in full: "View and edit with /memory", "Troubleshoot memory issues", "Set up a project CLAUDE.md")
  - https://code.claude.com/docs/en/sub-agents (fetched, first 100,000 of about 114,000 characters: "what loads at startup" content)
  - runs/claude-certified-architect-foundations/evaluations/practice-bank-s5a-round-3.md (earlier verdict; the 28 other items passed there)
- Repeat round: yes (round 3 raised s5a-03 as WRONG and s5a-26 as advisory)
- Verdict: PASS

Scope: this round re-checks only s5a-03 and s5a-26, the two items the orchestrator reports as changed since round 3. The other 28 items keep their round 3 OK results. I could not diff the file against round 3 (the directory is not a git repository), so I rely on the orchestrator's mechanical check that nothing else changed.

## Checklist results

| # | id | type | claim(s) checked | source(s) used | result | note |
|---|----|------|------------------|----------------|--------|------|
| 1 | s5a-03 | product-detail | Stem asks for "the most direct way to check which memory files are in use for the developer's session and where they live". Key (option 3) is `/memory`. Explanation: "/memory lists the memory files in use and where they live ... In current Claude Code, /context shows exactly which memory files loaded." | Docs memory page, "View and edit with /memory": `/memory` "lists your CLAUDE.md, CLAUDE.local.md, and other memory file locations across user and project scopes". The same page says "To check whether Claude read your AGENTS.md, run /memory and look for its path in the list", and "run /context all ... under Memory files" for confirming what loaded. | OK | Amendment 2 is met. (a) The key follows the guide's `/memory`. (b) The wording is guide-faithful, and "actually loaded" is gone from the stem, key and explanation. (c) Nothing in the item is false per the docs, since `/memory` does list the files and where they live. (d) `/context` is not an option, so the guide's answer and the docs' answer do not compete. (e) The nuance sentence about `/context` is in the explanation. (f) No other option is defensible. Option 0, `/compact`, shrinks the conversation and does not list memory files. Option 1 (reworded) runs `claude -p` in the CI job, not the developer's session, and relies on the model reciting its system prompt. That is unreliable and does not target the developer's session, and the docs note that CLAUDE.md is delivered as a user message after the system prompt, not as part of it, so a system-prompt recital would not reliably show the files. Option 2, git history, shows file changes and not which files a session uses. whyWrong 0-2 are accurate. The round 3 defect is resolved. |
| 2 | s5a-26 | product-detail | Subagents do not inherit the coordinator's conversation. A subagent "starts with its own system prompt, the project CLAUDE.md, and whatever the coordinator puts in its prompt". A missing `Task` in allowedTools means no subagent is spawned. | Sub-agents docs: a subagent "doesn't see your conversation history ... Claude composes a delegation message"; it receives its system prompt plus environment details; a non-fork subagent's initial context includes the CLAUDE.md hierarchy. Round 3 research references: D1 1.2 "Subagent Context Isolation", 1.3 "Explicit Context Passing". | OK | The revised explanation now matches the docs on all three parts (no inherited conversation, own system prompt, project CLAUDE.md). The conclusion that the missing diff leaves nothing to review is sound. Advisory only, not a defect: whyWrong 1 says "Subagents do not share memory between invocations". The docs let a subagent opt into its own persistent memory directory through the `memory` field. That is per-agent and opt-in, and it does not make two subagents overwrite each other in the stem's setup, so option 1 stays wrong. |

Other 28 items: not re-checked this round. Round 3 recorded them as OK (round 3 totals: OK 29, WRONG 1: s5a-03). They are unchanged per the orchestrator.

Counts for this round's scope: OK 2, WRONG 0, UNVERIFIABLE 0, AMBIGUOUS 0.

## Persisting issues

- s5a-03 (/memory vs /context, first raised in round 1 as an advisory and as WRONG in round 3): no longer present. The item is now worded and keyed per Amendment 2.
- s5a-26 (round 3 advisory about the explanation's "only what its prompt gives it"): resolved by the reworded explanation.
- No issue persists.

## Not checked

- The final 14,000 characters of the sub-agents docs page were not read. The startup-context content needed for s5a-26 was in the part I read.
- The other 28 items were not re-fetched or re-verified this round, and no file diff was possible. I rely on the orchestrator's mechanical check and the round 3 results.
- Length balance and the validator are outside this checklist. I did not re-run them and rely on the orchestrator's report.
