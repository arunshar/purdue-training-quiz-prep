# Integrity Audit of Candidate References (Modules 4 and 5)

Audited on 2026-12-03. Candidate files were read only and not edited.

## Summary of Checks

1. URL check on `candidate/Purdue-Training-Quiz-Prep/skill/purdue-compliance-quiz-prep/references/sources.md`: 146 URL occurrences (69 unique URLs) checked by script against the three red-team verifier files and `references/renewal-watch-list.md`. Zero missing or invented URLs. One URL (`https://www.youtube.com/watch?v=Svom3LqJtqY`, Module 9) comes from `renewal-watch-list.md` and the verified band saw deck. All other 68 unique URLs appear verbatim in the three verifier files.
2. Quote and ID check on Modules 4 and 5 of candidate `sources.md`: all 25 rows checked by script against `redteam/sevp_regulation_verifier/sources.md`. Zero diffs in URL, Verbatim quote, or Verdict. Mapping is exact: verifier Module 4 Q1 to Q6 map to `M4a-Q1` to `M4a-Q6`, Q7 to Q13 map to `M4b-Q1` to `M4b-Q7`, Module 5 Q1 to Q11 map to `M5-Q1` to `M5-Q11`, and Module 5 Q12 maps to `M5-A1`.
3. Neighbouring facts audit on `M4a`, `M4b`, and `M5` of `candidate/.../references/answer-bank.md`: all 12 Neighbouring facts lines checked against primary regulations and guidance. Every number (21 days, 30 days, 10 days, three years, five years, two years) is factually correct. Two citation precision issues were found (both MINOR, listed below).
4. Federal Register citation discrepancies:
   - OPT fee proposed rule (`2026-20660`, Oct 8, 2026): `91 FR 64566` is the document's official citation and start page (pages 64566 to 64600, per `https://www.federalregister.gov/api/v1/documents/2026-20660.json`). `91 FR 64577` is the internal page of paragraph `p-187` (`/d/2026-20660/p-187`), where the detailed $70,000 initial and $30,000 subsequent OPT fee rules appear.
   - Form I-17 e-signature final rule (`2024-06657`, Apr 3, 2024): `89 FR 22903` is the document's official citation and start page (pages 22903 to 22912, per `https://www.federalregister.gov/api/v1/documents/2024-06657.json` and the opening text `printed page 22903)` of `https://www.federalregister.gov/documents/full_text/html/2024/04/03/2024-06657.html`). `89 FR 22899` is wrong and does not appear in this document.

## Counts by Severity

- BLOCKER: 0
- MAJOR: 1
- MINOR: 3

## Findings

### MAJOR 1. Wrong Federal Register citation for Form I-17 final rule

- File: `candidate/Purdue-Training-Quiz-Prep/skill/purdue-compliance-quiz-prep/references/renewal-watch-list.md`
- Line: 61
- Current text:
  `| 4 | Form I-17 e-signature final rule, effective May 3, 2024 | https://www.federalregister.gov/documents/full_text/html/2024/04/03/2024-06657.html | The title is "Removal of Obsolete Procedures and Requirements Related to F, J, and M Nonimmigrants". The page shows 89 FR 22899. The SEVP verifier file cites 89 FR 22903, which may be the page of the e-signature passage. | VERIFIED on 2026-12-03 |`
- Quoted evidence: Federal Register API (`https://www.federalregister.gov/api/v1/documents/2024-06657.json`) gives `"citation":"89 FR 22903"`, `"start_page":22903`, `"end_page":22912`. The linked HTML page itself begins with `printed page 22903)`. Page 22899 is not part of this document.
- Exact replacement text:
  `| 4 | Form I-17 e-signature final rule, effective May 3, 2024 | https://www.federalregister.gov/documents/full_text/html/2024/04/03/2024-06657.html | The title is "Removal of Obsolete Procedures and Requirements Related to F, J, and M Nonimmigrants". The official citation and start page is 89 FR 22903 (pages 22903 to 22912). | VERIFIED on 2026-12-03 |`

### MINOR 1. Wrong CFR section cited for the 10-day student address-reporting rule

- File: `candidate/Purdue-Training-Quiz-Prep/skill/purdue-compliance-quiz-prep/references/answer-bank.md`
- Line: 193 (`M4a-Q1`)
- Current text:
  `- Neighbouring facts: most changes are due in SEVIS within 21 days, and term registration is reported within 30 days (EXTERNAL, 8 CFR 214.3(g)(2)). A student tells the DSO of an address change within 10 days (EXTERNAL, verifier note on 8 CFR 214.3).`
- Quoted evidence: `8 CFR 214.3` governs schools, not student reporting deadlines. The 10-day student rule is in `8 CFR 214.2(f)(17)` (`https://www.ecfr.gov/current/title-8/section-214.2`): `"A student must inform DHS and the DSO of any legal changes to the student's name or of any change of address, within 10 days of the change, in a manner prescribed by the school. A student can satisfy the requirement in 8 CFR 265.1 of notifying DHS by providing a notice of a change of address within 10 days to the DSO, and the DSO in turn must enter the information in SEVIS within 21 days of notification by the student."`
- Exact replacement text:
  `- Neighbouring facts: most changes are due in SEVIS within 21 days, and term registration is reported within 30 days (EXTERNAL, 8 CFR 214.3(g)(2)). A student tells the DSO of an address change within 10 days (EXTERNAL, 8 CFR 214.2(f)(17)).`

### MINOR 2. Imprecise CFR paragraph citation for PDSO two-year recertification

- File: `candidate/Purdue-Training-Quiz-Prep/skill/purdue-compliance-quiz-prep/references/answer-bank.md`
- Line: 281 (`M4b-Q4`)
- Current text:
  `- Neighbouring facts: the PDSO petitions for recertification every two years (EXTERNAL, 8 CFR 214.3(e)(2)). Only the main-campus PDSO submits Form I-17 for recertification (EXTERNAL, 8 CFR 214.3(l)(1)(ii)).`
- Quoted evidence: `8 CFR 214.3(e)(2)` (`https://www.ecfr.gov/current/title-8/section-214.3`) says `"The certification must be recertified every two years and may be subject to out-of-cycle review at any time."` It does not mention the PDSO. The PDSO submission rule is in `8 CFR 214.3(l)(1)(ii)`.
- Exact replacement text:
  `- Neighbouring facts: SEVP certification must be recertified every two years (EXTERNAL, 8 CFR 214.3(e)(2)). Only the main-campus PDSO submits Form I-17 for recertification (EXTERNAL, 8 CFR 214.3(l)(1)(ii)).`

### MINOR 3. Uncertain pinpoint explanation for OPT fee proposed rule

- File: `candidate/Purdue-Training-Quiz-Prep/skill/purdue-compliance-quiz-prep/references/renewal-watch-list.md`
- Line: 60
- Current text:
  `| 4 | DHS proposed OPT fee rule, published October 8, 2026 | https://www.federalregister.gov/d/2026-20660/p-187 | The proposed fees are $70,000 for initial OPT and $30,000 for any subsequent OPT. This is a "Proposed Rule". The page shows the citation 91 FR 64566. The SEVP verifier file cites 91 FR 64577, which may be the page of that paragraph. Check whether a final rule was issued in 2027. | VERIFIED on 2026-12-03 |`
- Quoted evidence: Federal Register API (`https://www.federalregister.gov/api/v1/documents/2026-20660.json`) gives `"citation":"91 FR 64566"`, `"start_page":64566`, `"end_page":64600`. On `https://www.federalregister.gov/d/2026-20660`, printed page 64577 contains the detailed $70,000 initial and $30,000 subsequent OPT fee structure at paragraph `p-187`.
- Exact replacement text:
  `| 4 | DHS proposed OPT fee rule, published October 8, 2026 | https://www.federalregister.gov/d/2026-20660/p-187 | The proposed fees are $70,000 for initial OPT and $30,000 for any subsequent OPT. This is a "Proposed Rule". The official citation and start page is 91 FR 64566 (pages 64566 to 64600), and page 64577 is the pinpoint page for the detailed fee structure at paragraph p-187. Check whether a final rule was issued in 2027. | VERIFIED on 2026-12-03 |`
