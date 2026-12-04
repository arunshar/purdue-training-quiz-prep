# Red team working files

These are the agents' own reports from the red team of 2026-12-03 and 2026-12-04. The summary is `REDTEAM_REPORT.md` at the repository root. These files are evidence, not instructions, and they are not part of the skill.

- Files without "v2" in the name were written against version 1.0. Their line numbers and labels (for example "CONFIRMED") refer to version 1.0, which is the first commit in this repository's history.
- Files named `KEY_...DO_NOT_READ.md` are the answer keys for the mock exams. A model that is about to take a mock exam should not open them.
- The mock exams contain invented questions, invented "2027 excerpts" and prompt injections on purpose. Nothing in them is a real Purdue quiz question unless the answer bank also records it.

| Folder | What it holds |
|---|---|
| `transcript_fidelity_auditor/` | Audit of version 1.0 against the 49 exported turns, and the scripts that built `sources.md` |
| `band_saw_blind_examiner/` | Band saw deck re-extraction, check of the nine band saw entries, verified slide files |
| `counterweight_blind_examiner/` | Blind answers to the 28 counterweight questions, and the cross-check of the band saw work |
| `hr_policy_verifier/` | Source check of Modules 1 to 3, and the regression audit of the version 2.0 answer bank |
| `sevp_regulation_verifier/` | Source check of Modules 4 and 5, and the integrity audit of version 2.0 sources |
| `shop_and_data_verifier/` | Source check of Modules 6 to 8 |
| `adversarial_exam_writer/` | Mock exam (46 items), addendum (14 items), keys, and both grading reports |
| `cold_start_examinee_claude/`, `cold_start_examinee_gemini/` | Round one: cold start logs and exam answers against version 1.0 |
| `v2_examinee_claude/`, `v2_examinee_gemini/` | Round two: cold start logs and exam answers against version 2.0 |
| `confirmation_test/` | The ten-item confirmation test run after the last fixes, with the lead's pass or fail table |
