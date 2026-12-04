import re
R='/home/user/workspace/redteam/'
def tables(path):
    """return list of (section_title, rows[cells])"""
    out=[];cur=None;hdr=None
    for l in open(path,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('## '): cur=l[3:].strip()
        if l.startswith('|') and not l.startswith('|---'):
            cells=[c.strip() for c in l.strip().strip('|').split(' | ')]
            if cells[0] in ('Q','Q#'): hdr=cells; continue
            out.append((cur,dict(zip(hdr,cells)),len(cells),len(hdr)))
    return out
def esc(x): return x.replace('|','\\|')
def ren(v): return v.replace('CONFIRMED-BY-QUIZ','BY QUIZ FEEDBACK')
rows={}
hr=tables(R+'hr_policy_verifier/sources.md')
sevp=tables(R+'sevp_regulation_verifier/sources.md')
shop=tables(R+'shop_and_data_verifier/sources.md')
for t in (hr,sevp,shop):
    for sec,d,n,h in t: assert n==h,(sec,d)
def qn(d): return int(re.match(r'\d+',d.get('Q',d.get('Q#'))).group())
for sec,d,_,_ in hr:
    q=qn(d)
    if sec.startswith('Module 1'): eid={1:'M1-R',2:'M1-Q1',3:'M1-Q2',4:'M1-Q3',5:'M1-Q4'}[q]
    elif sec.startswith('Module 2'): eid='M2-Q%d'%q
    else: eid='M3-A1'
    rows.setdefault(eid[:2] if not eid.startswith('M1') else 'M1',[]).append((eid,d['URL'],d['Verbatim quote'],ren(d['Verdict'])))
for sec,d,_,_ in sevp:
    q=qn(d)
    if sec.startswith('Module 4'):
        eid='M4a-Q%d'%q if q<=6 else 'M4b-Q%d'%(q-6); k='M4'
    else:
        eid='M5-Q%d'%q if q<=11 else 'M5-A1'; k='M5'
    rows.setdefault(k,[]).append((eid,d['Primary Source URL'],d['Verbatim Quote'],ren(d['Verdict'])))
for sec,d,_,_ in shop:
    m=re.match(r'Module (\d+)',sec).group(1); q=qn(d)
    rows.setdefault('M'+m,[]).append(('M%s-Q%d'%(m,q),d['URL'],d['Verbatim Quote'],ren(d['Verdict'])))
# deck rows from bank
B='/home/user/workspace/candidate/Purdue-Training-Quiz-Prep/skill/purdue-compliance-quiz-prep/references/answer-bank.md'
bank=open(B,encoding='utf-8').read()
deck={}
for m in re.finditer(r'^### (M(9|10)-Q\d+)\..*?(?=^### |^## |\Z)',bank,flags=re.M|re.S):
    eid=m.group(1); body=m.group(0)
    ev=re.search(r'^- Evidence: (.*)$',body,flags=re.M).group(1)
    why=re.search(r'^- Why: (.*)$',body,flags=re.M)
    quotes=re.findall(r'"([^"]+)"',why.group(1)) if why else []
    deck.setdefault('M'+m.group(2),[]).append((eid,ev,quotes))
import json
json.dump({'rows':rows,'deck':deck},open(R+'transcript_fidelity_auditor/src.json','w'),indent=1,ensure_ascii=False)
for k,v in rows.items(): print(k,len(v),[e for e,*_ in v])
for k,v in deck.items(): print(k,len(v))
