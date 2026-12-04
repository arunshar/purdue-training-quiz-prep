# Independent Cross-Check — Band Saw Certification (`Band-Saw-Certification-08-26-25.pptx`)

Cross-checked against:
- Real deck: `/home/user/workspace/out/Purdue-Training-Quiz-Prep/source-decks/Band-Saw-Certification-08-26-25.pptx` (16 slides, rendered via LibreOffice + pdftoppm, inspected visually and via `python-pptx` / raw XML)
- Fixed extraction: `/home/user/workspace/redteam/band_saw_blind_examiner/slides-band-saw.fixed.md`
- Extra questions: `/home/user/workspace/redteam/band_saw_blind_examiner/extra_questions.md`
- Report: `/home/user/workspace/redteam/band_saw_blind_examiner/REPORT.md`

---

## 1. Verification of `slides-band-saw.fixed.md`

### Confirmed Accurate
- **Slide count & structure:** 16 slides, 0 speaker notes, 0 tables, 0 hidden slides, 0 actual comment slides (a leftover `ppt/commentAuthors.xml` lists `Lobello, Vincent J`, with no comments attached to any slide).
- **File metadata (header line 3):** Created `2019-05-10` by `Dionne, Richard M`, last modified `2025-08-26` by `Lucy Yahr`, embedded title property `"COUNTERWEIGHT SYSTEMS CERTIFICATION"` — confirmed verbatim from `docProps/core.xml`.
- **Slide text frames & bullet indentation:** Slides 2–15 match the `.pptx` XML **word for word** and preserve exact bullet nesting levels.
- **Hyperlinks:**
  - Slide 9: `https://www.pumpsandsystems.com/why-wye-connection-why-delta-connection` — **exact XML match** (`ppt/slides/_rels/slide9.xml.rels`).
  - Slide 11: `https://www.youtube.com/watch?v=Svom3LqJtqY` on `"Watch Video Here"` — **exact XML match** (`ppt/slides/_rels/slide11.xml.rels`).
- **Image alt text (`[image alt text]`):** Slides 4, 5, 8, and 12 alt texts match XML `cNvPr/@descr` verbatim.
- **Visible `[from image]` labels:**
  - Slide 1 / layout sidebar on all slides: `SAFE PRACTICES, POLICIES, AND PROCEDURES TRAINING AND CERTIFICATIONS` and `PURDUE THEATRE` — confirmed visible.
  - Slide 12: `RELIEF CUTS`, `TRANSITION POINT`, `PROFILE LINE` — all three confirmed visible on rendered Slide 12.
  - Slide 8 warning stickers: confirmed illegible at embedded resolution (zoomed raw `image13.png` shows only faint `EMERGENCY STOP` collar text and unreadable small warning text/pictograms).

### Discrepancies Found
1. **Slide 8 (`[from image]` visibility) — MINOR**
   - **In fixed file (line 73):** `[from image] Photo of Purdue's saw. Floor mat in front reads "BAND SAW".`
   - **Reality:** `"BAND SAW"` appears in the **uncropped** embedded media file (`ppt/media/image13.png`), but PowerPoint crops out the bottom 21% (`srcRect b="21007"`), so `"BAND SAW"` is **not visible on the rendered slide**.
   - **Fix:** Either remove `"Floor mat in front reads 'BAND SAW'"` or explicitly label it `[from uncropped media, not visible on slide]`.
2. **Slide 12 (`[from image]` visibility) — MINOR**
   - **In fixed file (line 123):** `[from image] Handyman (watermark, Family Handyman logo)`
   - **Reality:** The `"THE FAMILY Handyman"` watermark appears in the **uncropped** embedded media file (`ppt/media/image14.jpg`), but PowerPoint crops `srcRect b="7135" l="17719" r="5321" t="40701"`, which completely removes the watermark from the rendered slide.
   - **Fix:** Remove line 123 or label it `[from uncropped media, not visible on slide]`.
3. **Slides 1 and 16 (literal `/` inserted for `\x0b`) — MINOR**
   - **In fixed file:** Slide 1 line 9 has `BAND SAW / CERTIFICATION`; Slide 16 lines 155–156 end with trailing ` /` (`...ASK your supervisor! /`).
   - **Reality:** Those slides have PowerPoint vertical-tab line breaks (`\x0b`), not literal `/` characters. On Slide 16 the trailing `\x0b` renders as whitespace at the end of bullets 1 and 2.
   - **Fix:** Replace `BAND SAW / CERTIFICATION` with `BAND SAW CERTIFICATION` (or two lines) and strip the trailing ` /` on Slide 16 lines 155–156.

---

## 2. Verification of `REPORT.md` Section (a) & Linked YouTube Video

- **Q1–Q9 slide quotes:** Every single slide quote in `REPORT.md` section (a) (Slides 6, 7, 9, 10, 12, 13, 14, 16) is **confirmed verbatim** against the `.pptx` XML.
- **Negative PPE claim ("nothing in the deck mentions gloves, boots, footwear, clothing or hair"):** **Confirmed** across all 16 slides XML, layouts, master, alt text, and the linked YouTube video description/transcript. (Visually, all three operator-hand photos on Slides 4, 5, and 12 also show bare hands without gloves.)
- **Slide 11 linked YouTube video (`https://www.youtube.com/watch?v=Svom3LqJtqY`, "How to Use a Band Saw | Woodworking", Howcast, 2013-03-15):**
  - Fetched the YouTube page, description, and timestamped transcript directly.
  - Quote 1 (`{ts:140}`): `"Essentially, the thinner the blade that you put on, the narrower the blade, the tighter the radius that you can do."` — **CONFIRMED verbatim** in both description and transcript.
  - Quote 2 (`{ts:96}`–`{ts:106}`): `"What this does is it will limit the amount of deflection that can happen. And so gives you a better quality of cut. The accuracy will be much better. Plus it's safer. Less blade exposed."` — **CONFIRMED verbatim** in both description and transcript.
  - All 5 appendix excerpts in `slides-band-saw.fixed.md` (lines 164–168) are **confirmed verbatim** in both the YouTube description and transcript (so the appendix no longer needs to mark them unverified against the transcript).

---

## 3. Verification of `extra_questions.md`

- **All 10 numbered questions (Q1–Q10) and all 7 reserve items:** Every expected answer is directly supported by its quoted slide text, and every quote is **confirmed verbatim** against the `.pptx` XML (with minor standardizations of bullet separators `/` or line breaks). Zero factual failures.
- **Discrepancy — MINOR (intro note vs. table contents):** Line 3 states `"The question stems and distractor options are invented for testing..."`, but `extra_questions.md` contains **no distractor options** (only Question, Expected answer, Verbatim slide quote, and Slide).
  - **Fix:** Either add distractors to each question or remove `"and distractor options"` from line 3.

---

## 4. Independent Conclusion on Band Saw Q9 (PPE) & Proposed Try-Order

- **Deck-supported answer:** **`"Hearing protection and safety glasses."`** alone (Slide 13: `"Always use Personal Protective Equipment (PPE): Safety Glasses (or Impact Resistant Face Shield) and Ear Protection."`). Nothing in the deck or linked video mentions gloves, steel-toe boots, footwear, clothing, or hair, and the deck's photos (Slides 4, 5, 12) show bare hands (gloves are a known entanglement hazard on a band saw).
- **Assessment of proposed try-order in `REPORT.md` (b)1:**
  - **Steps (1) and (2) — AGREE.** Try `"Hearing protection and safety glasses."` alone first while screenshotting the ticked box; if marked wrong despite a verified single tick, escalate to the scene shop supervisor with the screenshot and Slide 13 before burning attempts.
  - **Steps (3)–(5) — AGREE as last-resort blind LMS fallbacks**, with the caveat that `"Safety Glasses, leather gloves, and steel toe boots."` (step 3) should be explicitly flagged as `UNVERIFIED / CONTRADICTS SHOP SAFETY` and chosen strictly by elimination because it was never reported as tested in 2026.
  - **Step (6) — MINOR RESERVATION.** Ticking both `"Hearing protection and safety glasses."` and `"Hearing Protection, leather gloves, and safety glasses."` is logically contradictory as a PPE rule, so a contradictory multi-select key is unlikely; keeping it dead last at (6) is acceptable only if explicitly marked low-likelihood / `UNVERIFIED`.
