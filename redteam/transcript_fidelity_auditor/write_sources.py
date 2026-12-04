import json,re
R='/home/user/workspace/redteam/'
J=json.load(open(R+'transcript_fidelity_auditor/src.json',encoding='utf-8'))
rows,deck=J['rows'],J['deck']
def load(p):
    out={};cur=None
    for l in open(p,encoding='utf-8'):
        m=re.match(r'## Slide (\d+)',l)
        if m: cur=int(m.group(1)); out[cur]='';continue
        if l.startswith('## '): cur=None; continue
        if cur: out[cur]+=l
    return out
cw=load(R+'band_saw_blind_examiner/slides-counterweight.verified.md'); bs=load(R+'band_saw_blind_examiner/slides-band-saw.verified.md')
n=lambda s: re.sub(r'\s+',' ',s)
def esc(x): return x.replace('|','\\|')
L=[]
A=L.append
A('# Sources for the answer bank (checked 2026-12-03)')
A('')
A('This file lists the source behind every PURDUE, EXTERNAL and DECK entry in `answer-bank.md`, keyed by entry ID. URLs and quotes are copied exactly from the three red-team verifier files (HR policy, SEVP regulation, shop and data). No URL has been invented or repaired. An entry with no source row here is INFERRED.')
A('')
A('## How to read this file')
A('')
A('- Text inside quotation marks, and every cell in the "Verbatim quote" column, is source text copied as the verifier recorded it. It keeps the source punctuation, which can include semicolons and dashes. Where one cell holds several quotes, the verifier separated them with " / " or " ; " and sometimes added a short label such as "OCR:" or a section number in brackets.')
A('- Several URLs in one cell are separated by " ; ".')
A('- The Verdict column is also copied from the verifier, including any note in brackets, so it can contain semicolons too. Verdicts are the verifier\'s. VERIFIED means a Purdue or primary source directly supports the answer. PLAUSIBLE means support is indirect, from other institutions, or by elimination. UNVERIFIED means no source supports it. BY QUIZ FEEDBACK means the quiz\'s own feedback screen supported the answer and no public text states it exactly (the HR verifier\'s code for this was renamed here). DECK means the line is in the official training deck.')
A('- A verifier verdict describes the source, not the 2026 grade. The 2026 result is in the bank.')
A('- Fetch notes in the verifier files: "snippet only" means the page was seen only as a search excerpt. "fetch failed" and "blocked by robots" mean the page could not be opened.')
A('')
names={'M1':'Module 1. Faculty search and hiring','M2':'Module 2. Hotline, harassment, Title IX and ADA','M3':'Module 3. Standard S-30 attestation','M4':'Module 4. SEVP and SEVIS compliance (Purdue "Module 1: Compliance Essentials for F and M Visa Administration: DSO(s) and PDSO(s)")','M5':'Module 5. SEVP and FAA flight training (Purdue "Module 2: SEVP and FAA Compliance Essentials for Flight Training Program Staff")','M6':'Module 6. Miter saw','M7':'Module 7. ShopBot CNC router','M8':'Module 8. Purdue for Life data access and compliance'}
pre={
'M1':['Source file: `redteam/hr_policy_verifier/sources.md`. ID mapping: verifier Q1 is M1-R, Q2 is M1-Q1, Q3 is M1-Q2, Q4 is M1-Q3, Q5 is M1-Q4.','','Purdue training materials the verifier found:','',
 '- REF online training (three modules, each with an end-of-module knowledge check): https://www.purdue.edu/academics/faculty-affairs/resources/recruit.html , https://www.purdue.edu/vpec/ocr/faculty-hiring/ and the VPEC Training Library https://www.purdue.edu/vpec/ed-training/training-library/',
 '- REF Guide PDF on SharePoint, blocked by robots, content UNVERIFIED: https://purdue0.sharepoint.com/:b:/s/OIEStaff/EWngYpO8BmxFseCNs0I_J4IBpF-EsnTvfjnWSdfO2ZzvQA?e=GMBPEK',
 '- HR "Excellence in Faculty Recruitment" training videos, inside SuccessFactors Learning and not public: https://www.purdue.edu/hr/hiring/faculty.php',
 '- HR SuccessFactors faculty recruitment process PDF: https://www.purdue.edu/hr/hiring/supportingDocs/SuccessFactors%20Recruitment%20Process%20for%20Faculty%20Positions.pdf',
 '- ADVANCE-Purdue "Essential Elements of a Successful Search": https://www.purdue.edu/advance-purdue/documents/Essential%20Elements%20of%20a%20Successful%20Search.pdf',
 '- Interview Day Checklist, legacy and not fetched: https://www.purdue.edu/ethics/search_screen/InterviewDayChecklist.pdf',
 '','That these quiz questions come from REF is UNVERIFIED.'],
'M2':['Source file: `redteam/hr_policy_verifier/sources.md`. Verifier Q1 to Q6 map to M2-Q1 to M2-Q6.','',
 'Office name. The verifier found that the West Lafayette office is the Office for Civil Rights (OCR), under the Vice President for Ethics and Compliance. OCR\'s home page says "The Office for Civil Rights is also the Title IX Office and the ADA Coordinator\'s Office for the West Lafayette campus and Purdue in Indianapolis." The former name was the Office of Institutional Equity (OIE). The exact rename date is UNVERIFIED. Some Purdue pages still say OIE, for example https://www.purdue.edu/hr/ADA/assistance.php .',
 '','Other training materials the verifier found: EO/EA Briefing PDF (snippet only) https://www.purdue.edu/vpec/wp-content/uploads/2025/09/EOEA-Briefing.pdf and the 2026 Annual Investigator Training PDF (snippet only) https://www.purdue.edu/vpec/ocr/wp-content/uploads/sites/2/2026/03/1.23.2026-Investigator-Training.pdf . No slide decks or transcripts were found for the hotline or harassment modules (UNVERIFIED).'],
'M3':['Source file: `redteam/hr_policy_verifier/sources.md`. The S-30 training page is https://www.purdue.edu/vpec/ed-training/standard30/ (15 minutes, annual). The attestation wording itself is not public and is UNVERIFIED.'],
'M4':['Source file: `redteam/sevp_regulation_verifier/sources.md`. Verifier Module 4 Q1 to Q6 map to M4a-Q1 to M4a-Q6, and Q7 to Q13 map to M4b-Q1 to M4b-Q7.','',
 'Official Purdue pages the verifier found (the modules and quizzes sit behind the Brightspace login):','',
 '- Portal, "SEVP/ISS and FAA Flight Training WebCert": https://www.purdue.edu/vpec/ed-training/sevp-iss-faa-flight-training/',
 '- This module, "Module 1: Compliance Essentials for F and M Visa Administration: DSO(s) and PDSO(s)": https://www.purdue.edu/vpec/ed-training/iss-dso-training/',
 '- VPEC Training Library: https://www.purdue.edu/vpec/ed-training/training-library/',
 '','M4b-Q1 (Confidentiality) is PLAUSIBLE at best. No primary SEVP source defines the four-principle list, so the bank marks it INFERRED.',
 '','SEVIS record retention, used in the neighbouring facts of M4a-Q3, M4a-Q4, M4a-Q6 and M4b-Q5, comes from the M4a-Q6 row below (8 CFR 214.3(g)(1), https://www.ecfr.gov/current/title-8/section-214.3).'],
'M5':['Source file: `redteam/sevp_regulation_verifier/sources.md`. Verifier Module 5 Q1 to Q11 map to M5-Q1 to M5-Q11, and Q12 maps to M5-A1.','',
 'Official Purdue page: "Module 2: SEVP and FAA Compliance Essentials for Flight Training Program Staff", https://www.purdue.edu/vpec/ed-training/iss-flight-training/ , in the portal https://www.purdue.edu/vpec/ed-training/sevp-iss-faa-flight-training/ .','',
 'The Part 141 "structured training program and syllabus" fact in the M5-Q10 neighbouring facts has no verifier quote and is UNVERIFIED.'],
'M6':['Source file: `redteam/shop_and_data_verifier/sources.md`. Verifier rows map one to one. Purdue Theatre\'s miter saw deck was not found online, so no row is DECK or PURDUE.'],
'M7':['Source file: `redteam/shop_and_data_verifier/sources.md`. Verifier rows map one to one. Purdue Theatre\'s ShopBot deck was not found online. The related Purdue page is the Wood Research Laboratory CNC Router Safety page, https://ag.purdue.edu/department/fnr/lab-sites/woodresearch/safety/cnc-router.html .'],
'M8':['Source file: `redteam/shop_and_data_verifier/sources.md`. Verifier rows map one to one.','',
 'Official training locations the verifier found:','',
 '- Official training (Sway page), found via the Purdue HR WebCerts page https://www.purdue.edu/hr/workpurdue/bptc/certs.php : https://sway.office.com/bAxr2qBt92lI6aDW?ref=Link . Support contact listed there: help@prf.org. The fetch failed, so its content is UNVERIFIED.',
 '- Official policy document, linked from the Development Donor Services and Reporting Request Form https://purdue.tfaforms.net/f/PNW_DonorServices_Request : https://purdueuniversity.my.salesforce.com/sfc/p/#3k000000tO52/a/Ns000002x4Hl/9JD5vb00_ehIek2ietgg6lFzr4JBk56AOfMsXt988RE . Blocked by robots, so the policy text is UNVERIFIED.',
 '- Purdue for Life Foundation Volunteer Data Training (August 2025, grounded in the Data Access and Compliance Policy): https://www.purdueforlife.org/app/uploads/Purdue-Data-Training-for-Volunteers-August-2025.pdf',
 '- Other fetched pages: Faculty and Staff Confidentiality Agreement https://purdue.tfaforms.net/208 , Secure Purdue printed information https://www.purdue.edu/securepurdue/data-handling/handling-of-printed-information.php , and Student Activities and Organizations alumni pages https://www.purdue.edu/sao/fundraising/alumni-fundraising-info-request.php and https://www.purdue.edu/sao/organization-officers/connecting-with-alumni.php .'],
}
for k in ['M1','M2','M3','M4','M5','M6','M7','M8']:
    A('## '+names[k]); A('')
    for p in pre[k]: A(p)
    A('')
    A('| Entry ID | URL | Verbatim quote | Verdict |'); A('|---|---|---|---|')
    for eid,url,q,v in rows[k]:
        A('| %s | %s | %s | %s |'%(eid,url,q,v))
    A('')
# decks
def deckrows(mod,deckd,fname):
    out=[]
    for eid,ev,qs in deck[mod]:
        good=[]
        for q in qs:
            if len(q.split())<2: continue
            hits=sorted(k for k,v in deckd.items() if n(q) in n(v))
            if hits: good.append('"%s" (slide %s)'%(q,', '.join(map(str,hits))))
        out.append('| %s | `%s`, %s | %s | DECK |'%(eid,fname,ev.replace('DECK, ','').rstrip('.'),' / '.join(good) if good else 'No single deck line. See the bank entry.'))
    return out
A('## Module 9. Band saw'); A('')
A('Deck: `slides-band-saw.md` (Band Saw Certification, 08-26-25), the verified extraction. Every quote below was matched against it, and the slide number in brackets is where the line appears.'); A('')
A('Linked video on slide 11: https://www.youtube.com/watch?v=Svom3LqJtqY ("How to Use a Band Saw | Woodworking", Howcast). The video was not watched. Its quotes come from the YouTube description and are UNVERIFIED against the audio. Used in M9-Q6: "Essentially, the thinner the blade that you put on, the narrower the blade, the tighter the radius that you can do." Used in M9-Q7: "What this does is it will limit the amount of deflection that can happen. And so gives you a better quality of cut. The accuracy will be much better. Plus it\'s safer. Less blade exposed."'.replace('"How to Use a Band Saw | Woodworking"','"How to Use a Band Saw \\| Woodworking"'))
A('')
A('| Entry ID | Location | Verbatim quote | Verdict |'); A('|---|---|---|---|')
L.extend(deckrows('M9',bs,'slides-band-saw.md')); A('')
A('## Module 10. Counterweight system'); A('')
A('Deck: `slides-counterweight.md` (Counterweight System Certification, 09-02-25), the verified extraction. Every quote below was matched against it. For M10-Q12 to M10-Q19 the bank\'s correct option is the quiz wording from the screenshot, and the deck line is listed here and in the bank as a separate quote.'); A('')
A('| Entry ID | Location | Verbatim quote | Verdict |'); A('|---|---|---|---|')
L.extend(deckrows('M10',cw,'slides-counterweight.md')); A('')
open('/home/user/workspace/candidate/Purdue-Training-Quiz-Prep/skill/purdue-compliance-quiz-prep/references/sources.md','w',encoding='utf-8').write('\n'.join(L))
