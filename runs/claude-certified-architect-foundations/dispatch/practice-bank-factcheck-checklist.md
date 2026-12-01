# Practice bank — fact-check round (all 12 files)

Why this round exists: in rounds 1–2 most evaluators could not open the research files (they were pointed at
`research/*.md`, a pattern they had no tool to expand) and checked facts against the exam guide or domain map
only. The guide states objectives, not exact product behaviour. This round re-checks every factual claim
against named sources.

## Sources (open them by these exact paths)
- `runs/claude-certified-architect-foundations/research/agentic-architecture-orchestration.md` (D1)
- `runs/claude-certified-architect-foundations/research/tool-design-mcp-integration.md` (D2)
- `runs/claude-certified-architect-foundations/research/claude-code-configuration-workflows.md` (D3)
- `runs/claude-certified-architect-foundations/research/prompt-engineering-structured-output.md` (D4)
- `runs/claude-certified-architect-foundations/research/context-management-reliability.md` (D5)
- `runs/claude-certified-architect-foundations/sources/exam-guide-v1.1.txt` (§6 task statements, §9 samples)
- Official Anthropic documentation on the web (docs.claude.com / docs.anthropic.com / code.claude.com /
  platform.claude.com, modelcontextprotocol.io): use it to confirm product-detail claims; cite the URL you read.

Open the research file for every domain that appears in the file you are checking.

## What to check, per item
1. Classify the item: **product-detail** (depends on an exact behaviour: a command or flag name, a config file
   or path, settings scope or precedence, hook names and timing, tool_choice values, API fields, MCP config,
   batch API limits, CLI behaviour) or **judgement** (which approach is most proportionate/effective).
2. Product-detail items: every factual claim in the stem, the keyed option(s), the explanation, and any
   distractor whose wrongness depends on a fact must be confirmed in the research file or official docs.
   Record the source (file + heading, or URL) per item.
3. Judgement items: confirm the keyed answer follows the principle stated in the guide / research for that
   task statement, and that no distractor is equally defensible under that principle.
4. A distractor must not be accidentally true. An explanation or whyWrong must not state a false fact.

## Verdict file must contain
- A table with one row per item (all 30): id · type (product-detail / judgement) · claim(s) checked ·
  source(s) used · result (OK / WRONG / UNVERIFIABLE / AMBIGUOUS) · note.
- REWORK if any item is WRONG or AMBIGUOUS. UNVERIFIABLE alone is not REWORK, but list those items: they
  are claims nothing we hold can confirm, and the orchestrator decides on them.
- A "Not checked" section stating anything you could not open.
