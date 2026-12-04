# Changelog

All notable changes to this record are listed here. Dates are in the Pacific time zone.

## 2.0.1 (2026-12-04)

- Rewrote `README.md` to the standard of a public project page.
- Added this changelog.
- The repository became public. `HANDOFF.md` and `STARTER_PROMPT.md` now say so.

## 2.0 (2026-12-04)

Rewritten after a red team of thirteen agents, a retest and a confirmation test. See `REDTEAM_REPORT.md`.

### Changed

- Every answer bank entry now carries two labels: Evidence (`DECK`, `PURDUE`, `EXTERNAL`, `INFERRED`) and 2026 result (`SHOWN-CORRECT`, `NOT-FLAGGED`, `REPORTED-WRONG`, `UNKNOWN`). The label "CONFIRMED" from version 1.0 is gone.
- Entries have stable IDs such as `M10-Q25`, and answers are written as option text and not as letters or positions.
- Each question stem is marked VERBATIM or RECONSTRUCTED.
- `SKILL.md`, `STARTER_PROMPT.md` and `HANDOFF.md` were rewritten around one authority order.
- Both slide files were replaced with cross-checked extractions of the decks.

### Added

- `references/sources.md` with the source links and quotes behind the answers.
- `references/renewal-watch-list.md` with course names, where the material lives and rules that may change.
- `references/practice-questions.md` with 29 questions written from the decks.
- `REDTEAM_REPORT.md`, `LEDGER.md` and the `redteam/` working files.
- Rules for pasted excerpts, for questions the package does not cover, and for the `UNVERIFIED` marker.

### Removed

- The theory that a stray tick caused the wrong mark on `M10-Q25`, and the Bowline fallback for that question.
- The claim that three glove options failed on `M9-Q9`. Two were reported wrong and the third was never reported.

## 1.0 (2026-12-03)

- First package, built from the 49 recorded turns: skill, answer bank, deck text, handoff, starter prompt, transcript, decks and screenshots.
