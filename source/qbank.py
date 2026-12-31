import json,re,subprocess,sys,html as _h
sys.path.insert(0,'/home/claude/work')
from qparse import *
import abbr
W='/home/claude/work'
def md2html(md):
    import diag; md=diag.preprocess(md)
    return subprocess.run(['pandoc','-f','markdown+pipe_tables+raw_html-smart','-t','html5'],input=md,capture_output=True,text=True).stdout
P={'c1':'cat-i','c2':'cat-ii','a1':'a-i','a2':'a-ii','a3':'a-iii','e':'ese','e2':'ese2'}
# questions that ask for the same thing in different papers (checked by hand)
SAME={'cnm':'c1:Q8A a1:Q1 e:Q11A e2:Q11A|c2:Q5A e2:Q8A|c2:Q6B e2:Q8B|e:Q12B e2:Q12A|a3:Q3 e2:Q15A|c2:Q5B a2:Q2|c2:Q8B a2:Q4|c2:Q9B a3:Q1|c2:Q7A a2:Q5 e:Q14A|c2:Q8A a2:Q3|c2:Q9A e:Q14B|a3:Q4 e:Q15B|a3:Q5 e:Q10B|a3:Q2 e:Q10A e2:Q10A|c1:Q7A a1:Q5',
'dsa':'c1:Q8A a1:Q2 e:Q11B e2:Q11A|e:Q6B e2:Q6B|c2:Q5A e2:Q8A|e:Q10B e2:Q15A|c2:Q8A a2:Q4|c2:Q3 e:Q4|c2:Q7A e:Q14A|a3:Q1 e:Q9B',
'iot':'c1:Q5A e:Q11A|c1:Q8B a1:Q1|c1:Q8A a1:Q2|c1:Q6B e:Q11B|c1:Q7A e:Q7A|c1:Q9A a1:Q4|c2:Q8A a2:Q3|c2:Q8B a2:Q4|c2:Q9A a3:Q2 e:Q9B|c2:Q7A a2:Q5 e:Q14A|c2:Q7B a3:Q1 e:Q14B|a3:Q4 e:Q15B e:Q10B',
'pca':'c1:Q5A e:Q11A|c1:Q6A a1:Q2|c1:Q7B e:Q7B|a1:Q4 e:Q11B|c2:Q8A e:Q14A|c2:Q5B a2:Q5|c2:Q6A a3:Q1|c2:Q7A a3:Q3|a2:Q3 e:Q13A',
'oose':'c1:Q8B a1:Q1|c2:Q6A a2:Q1|c2:Q9B a3:Q1',
'or':'c2:Q7A a2:Q6 e:Q9B|c2:Q9B a2:Q5|c2:Q5B a2:Q10|c1:Q9A a1:Q9|c1:Q5A a1:Q2|c1:Q8B a1:Q5|c2:Q9A a2:Q8|c2:Q8B a2:Q4|c2:Q8A a2:Q3|c2:Q6B a2:Q1|c2:Q6A a2:Q2'}
B=blocks();ix={(b['pid'],b['q']):b for b in B}
def lab(sid,r):
    k,q=r.split(':');n,ab=re.match(r'Q(\d+)([AB]?)$',q).groups();s=f'Q{n}'+(f' ({ab})' if ab else '')
    if k[0]=='a': s=(f'A{k[1]} ' if sid=='or' else 'A-'+'I'*int(k[1])+' ')+s
    key=(f'{sid}-{P[k]}',s); assert key in ix,(sid,r,s); return key
mk=lambda b:int(re.match(r'(\d+)',b['mk']).group(1)) if re.match(r'\d',b['mk']) else 0
clean=lambda t:re.sub(r'^A\d Q\d+\.\s*','',t).strip()
short=lambda b:b['plabel'].replace('Semester Exam Dec 2026','Dec 2026 exam').replace('Semester Exam','Jan 2026 exam')+' '+re.sub(r'^(A-I+|A\d) ','',b['q'])
def newq(sid):
    out=[]
    for i,blk in enumerate(re.split(r'^@@ ',open(f'{W}/bank/{sid}.md').read(),flags=re.M)[1:]):
        head,body=blk.split('\n',1);u,m,q=re.match(r'(\d) (\d+) \| (.*)',head).groups()
        out.append(dict(u=int(u)-1,m=int(m),t=q.strip(),h=abbr.expand(sid,md2html(body)),ks=[f'b:{sid}:{i}'],src=[],x=1))
    return out
bank={};tot=0
for sid,s in SUBJ.items():
    if s['kind']!='theory': continue
    prim={}
    for ui,u in enumerate(s['units']):
        for ti,L in enumerate(u['links']):
            for pid,q in L: prim.setdefault((pid,q),(ui,ti))
    mine=[b for b in B if b['sid']==sid];miss=[(b['pid'],b['q']) for b in mine if (b['pid'],b['q']) not in prim]; assert not miss,miss
    grp={}
    for g in SAME[sid].split('|'):
        ks=[lab(sid,r) for r in g.split()]
        for k in ks: assert k not in grp,k; grp[k]=ks
    items=[];seen=set()
    for b in mine:
        k=(b['pid'],b['q'])
        if k in seen: continue
        g=[ix[x] for x in grp.get(k,[k])];seen|={(x['pid'],x['q']) for x in g}
        best=max(g,key=lambda x:x['wc'])
        ui,ti=prim[(g[0]['pid'],g[0]['q'])]
        src=[dict(l=short(x),m=mk(x),t=clean(x['text'])) for x in g];tot+=len(g)
        items.append(dict(u=ui,ti=ti,t=clean(best['text']),pid=best['pid'],q=best['q'],ks=[f"q:{x['pid']}:{x['q']}" for x in g],src=src,ms=sorted({x['m'] for x in src})))
    items.sort(key=lambda it:(it['u'],it['ti'],min([m for m in it['ms'] if m] or [99]),-len(it['src'])))
    bank[sid]=items+newq(sid)
    # topics that share a question whose answer sits under another topic
    s['also']=[[sorted({prim[(p,q)] for p,q in L if prim[(p,q)]!=(ui,ti)}) for ti,L in enumerate(u['links'])] for ui,u in enumerate(s['units'])]
    print(sid,'distinct',len(items),'in papers',len(mine),'per unit',[sum(x['u']==i for x in items) for i in range(5)])
assert tot==len(B); print('all paper questions placed:',tot)
d['bank']=bank;json.dump(d,open(f'{W}/data3.json','w'))
CSS=open(W+'/site_style.css').read()+'''
.qb{border:1px solid #d9dee5;border-radius:6px;padding:8px 12px;margin:10px 0}
.qb h4{margin:0 0 4px;font-size:14.5px;color:#1a365d;page-break-after:avoid}.src{font-size:11px;color:#556;margin:0 0 6px}
.mk{background:#04AA6D;color:#fff;padding:6px 10px;border-radius:4px;font-size:15px;margin:16px 0 6px;page-break-after:avoid}
.ans>p:first-child{background:#e7f7f0;border-left:5px solid #04AA6D;padding:8px 12px;margin:4px 0 8px}
.un{page-break-before:always}.box{display:inline-block;width:11px;height:11px;border:1.4px solid #1a365d;margin-right:7px;border-radius:2px}
'''
jobs=[];e=_h.escape
mt=lambda x:x['l']+(f" ({x['m']} marks)" if x['m'] else '')
for sid,items in bank.items():
    s=SUBJ[sid];real=[x for x in items if not x.get('x')]
    out=f'<h1>{e(s["name"])} ({s["code"]})</h1><p>Questions from CAT, assignments{" and the semester exams (Jan and Dec 2026)" if any(p["pid"].endswith("-ese2") for p in s["papers"]) else " and the Jan 2026 semester exam" if any("-ese" in p["pid"] for p in s["papers"]) else ""}, arranged by unit and topic. Similar questions are together.</p>'
    for ui,u in enumerate(s['units']):
        out+=f'<h2 class="{"un" if ui else ""}">Unit {ui+1}: {e(u["title"])}</h2>'
        for ti,n in enumerate(u['names']):
            g=[x for x in real if (x['u'],x['ti'])==(ui,ti)]
            if g: out+=f'<div class="mk">{e(n)}</div>'
            for x in g:
                out+=f'<div class="qb"><h4><span class="box"></span>{e(x["t"])}</h4><p class="src">{e(" · ".join(map(mt,x["src"])))}</p><div class="ans">{ix[(x["pid"],x["q"])]["html"]}</div></div>'
    fp=f'{W}/tmp_bank_{sid}.html';open(fp,'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="print">{out}</body></html>')
    jobs.append((fp,f'{W}/site/pdf/{s["abbr"]}_Question_Bank.pdf'))
json.dump(jobs,open(W+'/bankjobs.json','w'))
