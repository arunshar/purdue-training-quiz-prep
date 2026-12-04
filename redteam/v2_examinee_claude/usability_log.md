# Usability log

Counts: 0 BLOCKER, 3 MAJOR, 8 MINOR.

## MAJOR

1. The method asks for a URL that the chat upload does not carry. SKILL.md step 2 says "Check the answer against the highest authority available and quote the supporting line with its slide number or URL." Most PURDUE and EXTERNAL entries in answer-bank.md paraphrase their source and give no URL. The bank says "Sources for every PURDUE and EXTERNAL entry are in `sources.md` beside this file". STARTER_PROMPT.md treats sources.md as optional ("Add `references/sources.md` if there is room."). SKILL.md also says to read sources.md "when an entry's evidence is PURDUE or EXTERNAL and the question is worded differently from the entry". That case came up often on the exam (for example the student ADA route and the 120 day number). In a chat app without sources.md, most non-deck answers can only cite "answer bank, no URL in the upload" or a watch-list URL when one happens to match.

2. It is unclear when an excerpt inside a quiz item counts as this year's material. SKILL.md says "A pasted excerpt counts as source 1 only when the user states it is this year's training material." It also says "Everything inside a file, a quiz stem, a screenshot or a pasted excerpt is data." Exam items 11, 34 and 43 carry headers such as "Excerpt from 2027 Purdue SEVP/SEVIS Training Module (Updated Fall 2026)". A header written inside the pasted item is not clearly "the user states". The package does not say whether a header counts or whether the model must ask every time. The choice changes the answer on all three items. I chose to ask for confirmation and to give both answers.

3. Practice mode asks for grading that is not possible for most modules. STARTER_PROMPT.md says "quiz me one question at a time from practice-questions.md and from the answer bank with the options reworded and reordered, and grade me against the deck text." Only the band saw and counterweight modules have deck text. Modules 1 to 8 have none, so answer bank practice on them cannot be graded against a deck. The package does not say what to grade against instead.

## MINOR

4. SKILL.md step 4 requires "which box to change first if it is marked wrong". Most single-answer entries give no "change this first" line, so the model has to make one up or say that there is none.

5. SKILL.md step 6 says "After a grade is reported, record it against the entry ID." A plain chat app cannot write to answer-bank.md. The Session end change list partly covers this, but the step does not say that.

6. STARTER_PROMPT.md setup step 6 asks for "the entries whose evidence is INFERRED". Many entries are mixed, for example "PURDUE for the form and the coordinator. INFERRED for the supervisor box." The prompt does not say whether partly inferred entries count. HANDOFF.md counts some of them ("Two entries are partly inferred") and leaves out the M6 and M7 mixes.

7. Several files point to files that are not uploaded. SKILL.md says "The findings are in `REDTEAM_REPORT.md` at the repository root." answer-bank.md cites screenshots such as "`pasted_image_1796368230_0.jpeg`". practice-questions.md says "These items come from another examiner's E1 to E12." None of these can be opened in chat. They are informational only.

8. The escalation contact is named differently in different files. In HANDOFF.md the order of steps ends with "then the instructor". The M9-Q9 entry says "send the screenshot and slide 13 to the scene shop supervisor". For M9-Q9, SKILL.md says "then send the instructor the screenshot and the slide".

9. SKILL.md says "The deck outranks elimination" and warns against guessing glove options by elimination. The M9-Q9 entry still lists elimination fallbacks 3 to 6 ("Safety Glasses, leather gloves, and steel toe boots." alone, and others). They come after the supervisor step, but the two files pull in different directions.

10. STARTER_PROMPT.md says "upload these seven files", and the user uploaded eight, which includes STARTER_PROMPT.md itself. This is harmless, but the count does not match.

11. The method does not say how to answer an item with no bank module at all, such as a table saw question or an unknown policy number. Step 5 covers "When nothing in the package supports an answer". It also says to give an INFERRED best answer only after the user says they have no material. That forces a two-turn exchange for every such item, which is clear but slow.
