# Purdue training quiz prep

Private study record of the Purdue University training and shop certification quizzes that Arun Sharma worked through in December 2026. It is packaged so that any LLM can help renew them when the certificates expire. It is not an answer key issued by Purdue.

Start with `HANDOFF.md`. Then paste the block in `STARTER_PROMPT.md` into a new chat with Claude, ChatGPT or a local model.

| Path | What it is |
|---|---|
| `HANDOFF.md` | What the record covers, how to load it, module status, open items |
| `STARTER_PROMPT.md` | Copy-ready prompt for a new LLM chat |
| `skill/purdue-compliance-quiz-prep/` | The skill: method, answer bank, deck text, watch list, sources, practice questions |
| `purdue-compliance-quiz-prep.zip` | The same skill folder packaged for upload |
| `transcript/` | The 49 exported turns, readable and machine readable |
| `source-decks/` | The two official training decks (.pptx) |
| `screenshots/` | The eight quiz screenshots that were kept |
| `REDTEAM_REPORT.md` | What the red team tested, found and fixed in version 2.0 |
| `redteam/` | The red team's own reports, mock exam, answer key and gradings |
| `LEDGER.md` | Running log of what was built, tested and changed |

## Getting the files into another LLM

```
gh repo clone arunshar/purdue-training-quiz-prep ~/Documents/Purdue-Training-Quiz-Prep
```

The repository is private. A tool can read it only when it is signed in to the GitHub account `arunshar`. A chat app without GitHub access needs the files that `STARTER_PROMPT.md` lists uploaded by hand.

## Versions

- v1.0 (2026-12-03): first package, built from the session.
- v2.0 (2026-12-03): rewritten after the red team. See `REDTEAM_REPORT.md`.
