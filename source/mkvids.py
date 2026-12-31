# Videos of the topics and of the questions. Rule: worked examples, animations and demos only, no slides being read out.
# Checked on YouTube on 30 Dec 2026: exists, plays inside other pages, and three pictures of each video were looked at.
#   vq/concepts.txt  what a topic or question needs   vq/picks2.txt  the videos chosen for it   vq/mins.txt  minutes, in the order of the first use
#   vq/videos_before.json  the older list, still used for the later subjects without the ones in vq/later_drop.txt, plus vq/later_add.txt
import json
W='/home/claude/work/'
T=json.load(open(W+'topics.json'));B=json.load(open(W+'data3.json'))['bank'];old=json.load(open(W+'vq/videos_before.json'))
blocked=set('NGkKxQo71hU ib0R_7VyP6k hWYU_Z7rZSM L9UCsQxuWmw'.split())
P={};M={};order=[]
for l in open(W+'vq/picks2.txt'):
    a=l.split()
    if not a: continue
    for x in a[1:]:
        i,*r=x.split(':')if x[11:12]==':' else (x[:11],)
        i=x[:11];r=x[12:].split(':')
        if i not in order: order.append(i)
        M[i]=[r[0],0,len(r)>1 and r[1]=='s']
    P[a[0]]=[x[:11] for x in a[1:] if x[:11] not in blocked]
for i,m in zip(order,open(W+'vq/mins.txt').read().split()): M[i][1]=int(m)
for i,m in {'1K9ebQJosvo':11,'xFv_Hl4B83A':14,'5IBxA-bZZH8':5,'_lHSawdgXpI':3}.items(): M[i][1]=m
C=[l.rstrip('\n').split('|') for l in open(W+'vq/concepts.txt') if l.strip() and l[0]!='#']
def mix(ks,n):
    L=[sorted(P.get(k,[]),key=lambda i:M[i][0]!='t') for k in ks];o=[] # Tamil first
    for j in range(6):
        for l in L:
            if j<len(l) and l[j] not in o: o.append(l[j])
    return o[:n]
V={};Q={}
for k in T:
    s,u,t=k.split(':');ks=[c[0] for c in C if c[0].split('.')[0]==s and f'{u}:{t}' in c[2].split(',')]
    if ks:
        o=mix(ks,4)
        if o: V[k]=o
for s in B:
    for i,x in enumerate(B[s]):
        if x.get('x'): continue
        mine={k[2:] for k in x['ks']};ks=[c for c in C if c[0].split('.')[0]==s and mine&set(c[3].split(';'))];tp=f"{x['u']}:{x['ti']}"
        ks.sort(key=lambda c:tp not in c[2].split(','))
        o=mix([c[0] for c in ks],4)
        if o: Q.setdefault(s,{})[i]=o
# the extra practice questions: one word for each, in their order in the bank ("-" = nothing good was found)
for l in open(W+'vq/extra.txt'):
    s,*a=l.split();ix=[i for i,x in enumerate(B[s]) if x.get('x')];assert len(ix)==len(a),(s,len(ix),len(a))
    for i,w in zip(ix,a):
        o=mix([s+'.'+k for k in w.split(',')],3) if w!='-' else []
        if o: Q[s][i]=o
gone=set(open(W+'vq/later_drop.txt').read().split());E=set(old['e'].split());S1={'cnm','dsa','iot','pca','oose','or','adslab','nplab'}
for k,v in old['v'].items():
    if k.split(':')[0] in S1: continue
    v=[x for x in v.split() if x not in gone]
    for x in v: M.setdefault(x,['e' if x in E else 't',0,False])
    if v: V[k]=v
for l in open(W+'vq/later_add.txt'):
    a=l.split();n=[]
    for x in a[1:]: i=x[:11];g,m=x[12:].split(':');M[i]=[g,int(m),False];n.append(i)
    V[a[0]]=(n+[x for x in V.get(a[0],[]) if x not in n])[:4]
assert all(k in T for k in V)
used={x for v in V.values() for x in v}|{x for s in Q.values() for v in s.values() for x in v}
assert all(len(x)==11 for x in used)
json.dump({'v':{k:' '.join(v) for k,v in V.items()},'q':{s:{str(i):' '.join(v) for i,v in q.items()} for s,q in Q.items()},'m':{i:','.join([M[i][0],str(M[i][1] or '')]+(['s'] if M[i][2] else [])).rstrip(',') for i in sorted(used)}},open(W+'videos.json','w'),separators=(',',':'))
S=lambda s:[k for k in T if k.split(':')[0]==s]
print(len(used),'videos;',len(V),'of',len(T),'topics;',{s:f"{len(Q[s])}/{len(B[s])}" for s in Q})
print('topics without:',[k for k in T if k not in V]);print('questions without:',{s:[i for i,x in enumerate(B[s]) if i not in Q[s]] for s in Q})
print('Tamil first:',sum(1 for v in V.values() if M[v[0]][0]=='t'),'topics,',sum(1 for q in Q.values() for v in q.values() if any(M[x][0]=='t' for x in v)),'questions with a Tamil video')
