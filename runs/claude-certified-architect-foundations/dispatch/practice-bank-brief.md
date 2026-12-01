# Practice-exam question bank — builder brief

Purpose: a bank of 360 exam-style items (60 per scenario) for a training app that generates full 60-item
practice exams (4 of the 6 scenarios, 15 items each) and rotates questions between exams.

Source of truth: `runs/claude-certified-architect-foundations/sources/exam-guide-v1.1.txt` (Version 1.1, Nov
2026: §3 exam details, §5 the 6 scenarios, §6 task statements with knowledge/skill bullets, §9 the 12 sample
questions). Supporting: `runs/claude-certified-architect-foundations/domain-map.md` (bullet IDs) and
`runs/claude-certified-architect-foundations/research/*.md` (facts). Do not invent product features.

## The six scenarios (fixed by the guide — use these, not new ones)
| Id | Scenario | Primary domains |
|---|---|---|
| S1 | Customer Support Resolution Agent | D1, D2, D5 |
| S2 | Code Generation with Claude Code | D3, D5 |
| S3 | Multi-Agent Research System | D1, D2, D5 |
| S4 | Developer Productivity with Claude | D2, D3, D1 |
| S5 | Claude Code for Continuous Integration | D3, D4 |
| S6 | Structured Data Extraction | D4, D5 |

Every item in a scenario's file must be a decision someone building THAT scenario's system would face.

## Domain quotas per file (each file = 30 items)
| File | D1 | D2 | D3 | D4 | D5 |
|---|---|---|---|---|---|
| s1-a / s1-b | 12 / 12 | 9 / 9 | 0 / 0 | 3 / 3 | 6 / 6 |
| s2-a / s2-b | 5 / 5 | 0 / 0 | 18 / 18 | 3 / 3 | 4 / 4 |
| s3-a / s3-b | 16 / 16 | 6 / 6 | 0 / 0 | 3 / 3 | 5 / 5 |
| s4-a / s4-b | 9 / 9 | 11 / 11 | 7 / 7 | 0 / 0 | 3 / 3 |
| s5-a / s5-b | 3 / 3 | 0 / 0 | 11 / 11 | 15 / 15 | 1 / 1 |
| s6-a / s6-b | 3 / 3 | 7 / 6 | 0 / 0 | 12 / 13 | 8 / 8 |

Bank totals ≈ D1 96, D2 65, D3 72, D4 73, D5 54 (exam weights 27/18/20/20/15).

## Task-statement split between the two files of a scenario (avoids duplicates)
- `-a` files use task statements with an ODD second number (1.1, 1.3, 1.5, 1.7, 2.1, 2.3, 2.5, 3.1, 3.3, 3.5,
  4.1, 4.3, 4.5, 5.1, 5.3, 5.5).
- `-b` files use EVEN ones (1.2, 1.4, 1.6, 2.2, 2.4, 3.2, 3.4, 3.6, 4.2, 4.4, 4.6, 5.2, 5.4, 5.6).
- Spread items across all allowed task statements of each domain; no single statement more than 6 items in a file.
- Exception: the guide's sample questions (below) go in the `-a` file of their scenario whatever their task number.

## The guide's 12 sample questions (include verbatim, counted in the 30)
- s1-a: sample Q1–Q3 · s2-a: Q4–Q6 · s3-a: Q7–Q9 · s5-a: Q10–Q12.
- Copy stem and options exactly; correct answer and explanation from the guide; set `"source": "exam-guide"`.

## Difficulty and style (match §9 sample questions)
- Stem: a concrete production situation, often with data ("in 12% of cases…", "55% first-contact
  resolution"), ending in ONE decision ("What's the most effective first step…?", "Which approach…?").
- 4 options (A–D), all plausible things an engineer might do, similar length. The best answer is the
  proportionate fix for the root cause. Distractors come from real misconceptions: a prompt-only fix where a
  deterministic guarantee is needed; over-engineered infrastructure; a fix for a different problem; a valid
  idea that's too much effort for a "first step"; a misremembered feature.
- No "all of the above", no trick wording, no answer given away by length or by repeating stem words.
- ~15% of items (4–5 per file) are multiple-response: `"type": "multi"`, `"select": 2` (rarely 3), 5 options,
  exactly `select` correct ones; the stem ends with "(Select two.)".
- Exam-level vocabulary in stems and options is fine (the learner finished the course). The `explanation`
  and `whyWrong` texts must be in plain, short sentences.
- No two items in the bank test the same idea with the same situation. Vary the situations within a scenario.
- Do not copy from any third-party practice exam.

## Item schema (one JSON array per file)
```json
{
  "id": "s1a-01",
  "scenario": "S1",
  "domain": "D1",
  "task": "1.4",
  "type": "single",
  "select": 1,
  "stem": "…",
  "options": ["…", "…", "…", "…"],
  "correct": [0],
  "explanation": "Why the correct option is best (2–3 plain sentences).",
  "whyWrong": {"1": "…", "2": "…", "3": "…"},
  "source": "original"
}
```
`correct` holds 0-based option indexes; `whyWrong` has one entry per incorrect option. Ids: `s<N><a|b>-NN`, 01–30.
The file must be valid JSON (no comments, no trailing commas).

## Process rules
- Write to the exact path you are given. Read the file back after writing; earlier rounds lost edits because a
  write failed silently. Then report, from that re-read: item count, counts per domain, per task statement,
  multi-response count, and correct-index distribution (should be roughly even across 0–3).

## Amendment 1 (2026-12-01) — answer length must not give the answer away
Round-1 output showed the correct option was the longest one in ~78% of single-answer items across the bank
(random would be 25%), which trains "pick the longest" instead of reasoning. Measurable rule, now checked by
`practice-app/validate_bank.py`:
- Per file, among single-answer items, the correct option is the strictly longest in **at most 10 of them**
  (in the guide's own §9 samples, items with `"source": "exam-guide"` are exempt and not counted).
- Per file, the average ratio (correct length ÷ mean distractor length) is **at most 1.15**.
- Fix by making distractors as specific and complete as the key (same level of concrete detail, a plausible
  reason clause), or by tightening the key. Never change which option is correct, never weaken the idea tested.
- Symmetric limit (added same day, so an over-correction doesn't create the opposite tell): the correct option is
  strictly **shortest** in at most 10 single items per file, and the average ratio is **at least 0.85**.

## Amendment 2 (2026-12-01) — when the exam guide and the current product docs disagree
The bank prepares for the exam, which is written against the guide. Rule:
- Phrase the item and key it the way the guide's task statement does, but word it so it is not false per the docs
  (avoid absolutes like "actually loaded" that the docs contradict).
- Do not put the guide's answer and the docs' answer in the same option set as competitors.
- Add one plain sentence to the explanation giving the docs nuance.
Known case: guide 3.1 says `/memory` verifies which memory files are loaded; the docs say `/memory` lists and
edits memory files and `/context` shows what actually loaded. Items key `/memory` with guide-faithful wording
("check which memory files are in use / where they are"), never offer `/context` as an option, and note
`/context` in the explanation.
Known case 2: guide 3.2 describes `allowed-tools` frontmatter as restricting tool access during skill execution;
the skills docs say it pre-approves the listed tools and does not block others. Items may key `allowed-tools` as
the guide's mechanism for controlling a skill's tools, but must not claim it hard-blocks other tools; the
explanation notes "In current Claude Code, allowed-tools pre-approves the listed tools rather than blocking others."
