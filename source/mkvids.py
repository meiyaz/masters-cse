# topic -> videos (Tamil first). Checked on YouTube on 27 Dec 2026: exists, plays inside other pages, language.
import json
M={}
for f in ('vids_src.txt','vids_new.txt','vids_later.txt'):
    for l in open(f):
        a=l.split()
        if a: M[a[0]]=[x.replace('b=','') for x in a[1:]]
drop=set('yXUFhDK4pAM qPpX8akb2tg 9c3sk-LZqLQ VaP2jdyI4ZQ 6_w1vcoNjPM hNBSJlfs17s 7nSniy13BNg 2I3Wlfjtnwc FVx3ycslUs0 OHJ9NT8aPcA V9XC71mlK9w cZid4wE1BjI Q48 Q49 b0b9zp8-168 9jz2uP_svbU'.split())
drop|=set('dgMuWmm-aVA zJ2yyRfIkXo B68miYOVcW0 FtMzl6cmjkc -82Wd64fxtw ZN2Z2EITFC4 6keisGJpUXM mJEooLJdDZw KJVQeyLQKbc XC_Aj4XhPPQ 5bqEIP99LxU s5Jnk1Y2dP0 9Z0CbCfCHSQ yAkyEUyKhd8 JEKkv2DGxDs 701HfezXtE4 hbf_h8Ytv04 NXdRkwE6nx0'.split())
E=set(open('vids_en.txt').read().split())
T=json.load(open('topics.json'));O={}
for k,v in M.items():
    v=[x for x in v if x not in drop];v=(sorted(v,key=lambda x:x in E))[:3]
    if v: O[k]=v
assert all(k in T for k in O) and all(len(x)==11 for v in O.values() for x in v)
used={x for v in O.values() for x in v}
json.dump({'v':{k:' '.join(v) for k,v in O.items()},'e':' '.join(sorted(E&used))},open('videos.json','w'),separators=(',',':'))
ta=[k for k,v in O.items() if v[0] not in E]
print(len(T),'topics;',len(O),'with video;',len(ta),'with a Tamil video;',len(O)-len(ta),'English only; none:',[k for k in T if k not in O])
print('English only:',[k for k in O if k not in ta])
from collections import Counter
print(Counter(k.split(':')[0] for k in ta))
