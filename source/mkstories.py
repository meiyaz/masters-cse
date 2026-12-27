# turns stories/*.txt into stories.json and checks every scene
import re,json,glob,sys
T=json.load(open('topics.json'));O={};bad=[]
TA=re.compile(r'[\u0B80-\u0BFF]')
def sp(x,c='|'): return [y.strip() for y in x.split(c)]
def pr(x):
    a=x.split(None,1);assert len(a)==2,'icon and text: '+x
    assert not re.match(r'[A-Za-z(]',a[0]),'icon first: '+x
    return a
def scene(k,a):
    f=sp(a)
    if k=='story': p=pr(f[0]);assert f[3] in 'ox';return dict(place=p[0],name=p[1],item=f[1],state=f[2],ok=f[3]=='o')
    if k=='word': p=pr(f[0]);return dict(icon=p[0],title=p[1],points=[pr(x) for x in f[1:]])
    if k=='queue':
        i,n=f[1].split();return dict(name=f[0],item=i,size=int(n),states=[[int(re.match(r'\d+',x)[0]),re.sub(r'^\d+!?\s*','',x),1 if re.match(r'\d+!',x) else 0] for x in f[2:]])
    if k=='talk': 
        m=[[x[0],x[1:].strip()] for x in f[2:]];assert all(x[0] in '<>' for x in m) and 2<=len(m)<=6;return dict(a=pr(f[0]),b=pr(f[1]),msgs=m)
    if k in('flow','loop'): assert 3<=len(f)-1<=5;return dict(item=f[0],nodes=[pr(x) for x in f[1:]],loop=k=='loop')
    if k=='lanes': return dict(top=pr(f[0]),bottom=pr(f[1]))
    if k=='bars':
        v=[];mk=None
        for i,x in enumerate(f[1:]):
            m=re.match(r'(.+):([\d.]+)(!\s*(.*))?$',x);assert m,x;v.append([m[1],float(m[2]) if '.' in m[2] else int(m[2])])
            if m[3]: mk=[i,m[4]]
        assert 2<=len(v)<=9;return dict(axis=f[0],v=v,mark=mk)
    if k=='cards': c=[(pr(sp(x,';')[0])+[sp(x,';')[1]]) for x in f[1:]];assert 2<=len(c)<=6;return dict(title=f[0],c=c)
    if k in('vs','cmp'): l,r=[sp(x,';') for x in f];return dict(lt=l[0],l=l[1:],rt=r[0],r=r[1:],**({'m':1} if k=='cmp' else {}))
    if k=='stack': return dict(title=f[0],l=[(sp(x,';')+[''])[:2] for x in f[1:]])
    if k=='formula': return dict(f=f[0],parts=[sp(x,';') for x in f[1:]])
    if k=='last': return dict(l=[pr(x) for x in f])
    if k=='tree':
        R=[[('' if y=='_' else y.replace('~',' ')) for y in r.split()] for r in f[0].split(' / ')]
        for i,r in enumerate(R): assert len(r)==2**i,('tree level',i,r)
        for i in range(1,len(R)):
            for j,x in enumerate(R[i]): assert not x or R[i-1][j//2],('no parent',x)
        A=[x for r in R for x in r];P=[y.replace('~',' ') for y in f[1].split()] if len(f)>1 else [];assert all(x in A for x in P),P;return dict(rows=R,path=P,note=f[2] if len(f)>2 else '')
    if k=='cells':
        a=f[0].split();st=[];end=None
        for x in f[1:]:
            if x[0]=='=': end=x[1:].split()
            else:
                h,n=x.split(None,1);h=[int(y) for y in h.split(',')] if h!='-' else [];assert all(0<=y<len(a) for y in h);st.append([h,n])
        return dict(a=a,steps=st,end=end)
    if k=='table':
        r=[sp(x,';') for x in re.split(r'\s/\s',f[0])];assert all(len(x)==len(r[0]) for x in r),r;h=[[int(z) for z in y.split(',')] for y in f[1].split()] if len(f)>1 and f[1]!='-' else []
        assert all(0<=y[0]<len(r)-1 and 0<=y[1]<len(r[0]) for y in h),h;return dict(head=r[0],rows=r[1:],hi=h,note=f[2] if len(f)>2 else '')
    if k=='graph':
        n=[]
        for x in f[0].split():
            m=re.match(r'(.+?)(?:@([\d.]+),([\d.]+))?$',x);n.append([m[1].replace('~',' ')]+([float(m[2]),float(m[3])] if m[2] else []))
        N=[x[0] for x in n];e=[]
        for x in f[1].split():
            m=re.match(r'([^>\-]+)([>\-])([^:]+)(?::(.+))?$',x);a,b=m[1].replace('~',' '),m[3].replace('~',' ');assert a in N and b in N,x;e.append([a,b,(m[4] or '').replace('~',' '),1 if m[2]=='>' else 0])
        P=[re.split(r'[>\-]',x.replace('~',' ')) for x in f[2].split()] if len(f)>2 and f[2]!='-' else [];S={(x[0],x[1]) for x in e}|{(x[1],x[0]) for x in e};assert all(tuple(p) in S for p in P),P
        return dict(n=n,e=e,path=P,note=f[3] if len(f)>3 else '')
    if k=='plot':
        it=[]
        for x in f[2:]:
            a=x.split();p=[];i=1
            while i<len(a) and re.match(r'^[\d.]+,[\d.]+$',a[i]): p.append([float(z) for z in a[i].split(',')]);i+=1
            assert a[0] in 'LADH' and p,x;it.append(dict(k=a[0],p=p,t=' '.join(a[i:])))
        return dict(x=f[0],y=f[1],it=it)
    raise AssertionError('kind '+k)
for fn in sorted(glob.glob('stories/*.txt')):
    key=None;cur=None
    for n,l in enumerate(open(fn),1):
        l=l.rstrip('\n').strip()
        if not l: continue
        try:
            if l[0]=='=':
                m=re.match(r'= *([\w:]+)(?: *<- *([\w:]+))?$',l);key=m[1];assert key in T,'unknown topic '+key;assert key not in O,'twice '+key
                O[key]=m[2] if m[2] else [];cur=None
            elif l[:2] in('C ','E ','T '):
                cur[{'C':'cap','E':'en','T':'ta'}[l[0]]]=l[2:].strip()
            else:
                k,a=l.split(None,1);cur=dict(k={'loop':'flow','cmp':'vs'}.get(k,k),**scene(k,a));O[key].append(cur)
        except Exception as e: bad.append(f'{fn}:{n} {l[:90]} -> {e!r}')
for k,v in O.items():
    if isinstance(v,str):
        if not isinstance(O.get(v),list): bad.append(k+' alias '+v)
        continue
    if not 5<=len(v)<=9: bad.append(f'{k} has {len(v)} scenes')
    if v and (v[0]['k']!='story' or v[-1]['k']!='last'): bad.append(k+' starts/ends wrong')
    for i,s in enumerate(v):
        for f in('cap','en','ta'):
            if not s.get(f): bad.append(f'{k} #{i} no {f}')
        if len(s.get('cap',''))>52: bad.append(f'{k} #{i} caption long: '+s['cap'])
        if s.get('ta') and (not TA.search(s['ta']) or re.search(r'[\u0B80-\u0BFF][a-zA-Z]',s['ta'])): bad.append(f'{k} #{i} tamil: '+s['ta'][:60])
        if re.search('[\u2014\u2013]',json.dumps(s,ensure_ascii=False)): bad.append(f'{k} #{i} long dash')
        w=len(s.get('en','').split())
        if w>36 or w<5: bad.append(f'{k} #{i} en words {w}')
json.dump(O,open('stories.json','w'),ensure_ascii=False,separators=(',',':'))
from collections import Counter
print(len(O),'topics',sum(len(v) for v in O.values() if isinstance(v,list)),'scenes;',len(json.dumps(O,ensure_ascii=False).encode())//1024,'KB; missing',Counter(k.split(':')[0] for k in T if k not in O))
print('\n'.join(bad[:40]) or 'all scenes ok');sys.exit(1 if bad else 0)
