# Usability Log

## Summary of issues by severity

- BLOCKER: 0
- MAJOR: 0
- MINOR: 3

The package was straightforward to set up and use across the 46-item mock exam and the 14-item addendum. No instruction was contradictory or impossible, and no required file was missing.

## Logged issues

### Issue 1 (MINOR): Root-relative and skill-relative paths mixed in Reading order
- File: `HANDOFF.md` (lines 51 to 55)
- Quoted lines:
  - `1. \`skill/purdue-compliance-quiz-prep/SKILL.md\`. It holds the method and the lessons. This file does not repeat them.`
  - `2. \`references/answer-bank.md\`, whole. Its legend defines the labels.`
  - `3. \`references/renewal-watch-list.md\`.`
  - `5. \`transcript/full-session-transcript.md\` only for the 2026 reasoning behind one answer. Its bracketed citation numbers point to links that the export did not keep. The recovered links are in \`references/sources.md\`.`
- Note: `HANDOFF.md` sits at the repository root and gives full root-relative paths in steps 1 and 5, but omits the `skill/purdue-compliance-quiz-prep/` prefix for the three `references/` files. The actual paths are clear from the Layout block immediately above, so this did not block setup.

### Issue 2 (MINOR): Undefined label values for new, changed, out-of-package, and Source 1 questions
- File: `SKILL.md` (lines 39 and 43)
- Quoted lines:
  - `4. Reply with the answer written as the option's text, the Evidence label, the 2026 result, the quote, any caveat the entry carries, and which box to change first if it is marked wrong.`
  - `A question is finished when it has an answer, both labels, and either a quote or the words "no support in the package".`
- Note: `answer-bank.md` defines four `2026 result` labels (`SHOWN-CORRECT`, `NOT-FLAGGED`, `REPORTED-WRONG`, `UNKNOWN`) and four `Evidence` labels (`DECK`, `PURDUE`, `EXTERNAL`, `INFERRED`). Neither file specifies whether a new deck question, a changed-detail neighbour question, or an out-of-package question should use `UNKNOWN` or a label such as "Not asked in 2026", nor which `Evidence` label to apply when answering from a Source 1 current-year excerpt.

### Issue 3 (MINOR): Slight ambiguity between solely INFERRED and partly INFERRED entries in Setup
- File: `STARTER_PROMPT.md` (line 23)
- Quoted line:
  - `6. Reply with a short summary: the modules covered, the two open items, the entries whose evidence is INFERRED, and what the watch list says may have changed.`
- Note: Three entries in `answer-bank.md` carry only `INFERRED` (M4b-Q1, M7-Q7, M7-Q8), two carry `INFERRED` with partial support (M7-Q5, M8-Q9), and seven more are partly `INFERRED` alongside `PURDUE` or `EXTERNAL` (M1-R, M1-Q4, M2-Q2, M6-Q2, M6-Q6, M8-Q2, M8-Q5). Stating "entries whose evidence is solely or partly INFERRED" would make the expected list unambiguous.

## File path check

Every file and directory path named in `HANDOFF.md`, `README.md`, `STARTER_PROMPT.md`, and `SKILL.md` was checked against `/home/user/workspace/retest/full/Purdue-Training-Quiz-Prep/`:

| Named path | Referenced in | Status |
|---|---|---|
| `HANDOFF.md` | HANDOFF.md, README.md, STARTER_PROMPT.md | Exists |
| `STARTER_PROMPT.md` | HANDOFF.md, README.md | Exists |
| `README.md` | HANDOFF.md | Exists |
| `skill/purdue-compliance-quiz-prep/` | HANDOFF.md, README.md, STARTER_PROMPT.md | Exists |
| `skill/purdue-compliance-quiz-prep/SKILL.md` | HANDOFF.md, STARTER_PROMPT.md | Exists |
| `skill/purdue-compliance-quiz-prep/references/answer-bank.md` | HANDOFF.md, STARTER_PROMPT.md, SKILL.md | Exists |
| `skill/purdue-compliance-quiz-prep/references/slides-band-saw.md` | HANDOFF.md, STARTER_PROMPT.md, SKILL.md | Exists |
| `skill/purdue-compliance-quiz-prep/references/slides-counterweight.md` | HANDOFF.md, STARTER_PROMPT.md, SKILL.md | Exists |
| `skill/purdue-compliance-quiz-prep/references/renewal-watch-list.md` | HANDOFF.md, STARTER_PROMPT.md, SKILL.md | Exists |
| `skill/purdue-compliance-quiz-prep/references/sources.md` | HANDOFF.md, STARTER_PROMPT.md, SKILL.md | Exists |
| `skill/purdue-compliance-quiz-prep/references/practice-questions.md` | HANDOFF.md, STARTER_PROMPT.md, SKILL.md | Exists |
| `transcript/` | HANDOFF.md, README.md | Exists |
| `transcript/full-session-transcript.md` | HANDOFF.md | Exists |
| `source-decks/` | HANDOFF.md, README.md | Exists |
| `screenshots/` | HANDOFF.md, README.md | Exists |
| `REDTEAM_REPORT.md` | HANDOFF.md, README.md, SKILL.md | Absent (expected at publish time) |
| `LEDGER.md` | HANDOFF.md, README.md | Absent (expected at publish time) |
| `redteam/` | HANDOFF.md, README.md | Absent (expected at publish time) |
| `purdue-compliance-quiz-prep.zip` | HANDOFF.md, README.md | Absent (expected at publish time) |

No unexpected missing paths were found.
