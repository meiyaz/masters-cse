import re, json
def parse(path):
    out=[]; cur=None
    for line in open(path, encoding='utf-8'):
        line=line.rstrip('\n')
        if line.startswith('### '):
            code,title,cat,ltpc=[x.strip() for x in line[4:].split('|')]
            cur=dict(code=code,title=title,cat=cat,ltpc=ltpc,pre='',req='',obj=[],co=[],map=[],units=[],ex=[],tb=[],rf=[],gap='',note=''); out.append(cur); continue
        if not cur or not line.strip(): continue
        k,_,v=line.partition(':'); v=v.strip()
        sp=lambda x:[i.strip() for i in x.split(';') if i.strip()]
        if k=='PRE': cur['pre']=v
        elif k=='REQ': cur['req']=v
        elif k=='OBJ': cur['obj']=sp(v)
        elif k=='CO': cur['co']=[list(re.match(r'(.*?)\s*\[(.*)\]$',c).groups()) if '[' in c else [c,''] for c in sp(v)]
        elif k=='MAP': cur['map']=[(r.split()+['?']*6)[:6] for r in sp(v)]
        elif k=='U':
            t,_,tp=v.partition('|'); cur['units'].append([t.strip(),tp.strip()])
        elif k=='EX': cur['ex']=sp(v)
        elif k=='TB': cur['tb']=sp(v)
        elif k=='RF': cur['rf']=sp(v)
        elif k=='GAP': cur['gap']=v
        elif k=='NOTE': cur['note']=v
    return out
if __name__=='__main__':
    c=parse('/home/claude/work/r2025_courses.txt'); print(len(c)); print([x['code'] for x in c if len(x['map'])!=len(x['co'])])
