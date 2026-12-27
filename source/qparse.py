import json,re
from bs4 import BeautifulSoup
d=json.load(open('data3.json'))
SUBJ={s['sid']:s for s in d['sems'][0]['subjects']}
def txt(h):
    s=BeautifulSoup(h,'lxml')
    for x in s.select('.diag,svg,style'): x.decompose()
    return s.get_text(' ')
def blocks():
    out=[]
    for s in SUBJ.values():
        for p in s['papers']:
            soup=BeautifulSoup(d['papers'][p['pid']],'lxml')
            for h in soup.select('h3[data-q]'):
                parts=[]
                for sib in h.next_siblings:
                    if getattr(sib,'name',None) in ('h3','h2') or (getattr(sib,'name',None)=='div' and 'part' in (sib.get('class') or [])): break
                    parts.append(str(sib))
                m=h.select_one('span.m');mk=re.sub(r'\s+',' ',m.get_text(' ',strip=True)) if m else ''
                ht=BeautifulSoup(str(h),'lxml').h3
                if ht.select_one('span.m'): ht.select_one('span.m').decompose()
                qt=re.sub(r'\s+',' ',ht.get_text(' ',strip=True))
                qt=re.sub(r'^(A-I+ )?Q\d+( \([AB]\))?\.\s*','',qt)
                body=''.join(parts)
                wc=len(txt(body).split())
                out.append(dict(sid=s['sid'],pid=p['pid'],plabel=p['label'],q=h['data-q'],mk=mk,text=qt,html=body,wc=wc))
    return out
def marks(b):
    m=re.match(r'(\d+)',b['mk'])
    if m: return int(m.group(1))
    return 6 if b['wc']<160 else 12

def units():
    U={}
    for sid,s in SUBJ.items():
        if s['kind']!='theory': continue
        soup=BeautifulSoup(d['notes'][sid],'lxml');cur=-1;docs=[]
        for el in soup.find_all(['h3','div','p']):
            if el.name=='h3' and 'unit' in (el.get('class') or []): cur+=1;docs.append(el.get_text(' ')+' ');continue
            if cur>=0 and el.name=='div' and 'topic' in (el.get('class') or []): docs[cur]+=el.get_text(' ')+' '+el.h4.get_text(' ')*3+' '
            elif cur>=0 and el.name=='p' and 'syl' in (el.get('class') or []): docs[cur]+=el.get_text(' ')*3
        U[sid]=docs
    return U

if __name__=='__main__':
    B=blocks();from statistics import median
    from collections import defaultdict
    g=defaultdict(list)
    for b in B: g[b['mk']].append(b['wc'])
    for k,v in g.items(): print(repr(k),len(v),median(v),min(v),max(v))
    print([b['text'][:80] for b in B if b['mk']=='Assignment'][:8])

def classify(B,U):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    for sid,docs in U.items():
        bs=[b for b in B if b['sid']==sid]
        qs=[(b['text']+' ')*3+txt(b['html'])[:1500] for b in bs]
        v=TfidfVectorizer(stop_words='english',sublinear_tf=True,ngram_range=(1,2),min_df=1).fit(docs+qs)
        S=cosine_similarity(v.transform(qs),v.transform(docs))
        for b,row in zip(bs,S): b['unit']=int(row.argmax());b['conf']=float(row.max())

def dedupe(B):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    keep=[]
    for sid in {b['sid'] for b in B if 'unit' in b}:
        bs=[b for b in B if b['sid']==sid and 'unit' in b]
        v=TfidfVectorizer(stop_words='english').fit([b['text'] for b in bs]);X=v.transform([b['text'] for b in bs]);S=cosine_similarity(X)
        used=set()
        for i,b in enumerate(bs):
            if i in used: continue
            grp=[j for j in range(len(bs)) if j not in used and (j==i or (S[i,j]>0.72 and marks(bs[j])==marks(b)))]
            used.update(grp)
            g=[bs[j] for j in grp]
            best=max(g,key=lambda x:x['wc'])
            best=dict(best);best['also']=[(x['pid'],x['plabel'],x['q']) for x in g if x is not None]
            keep.append(best)
    return keep
