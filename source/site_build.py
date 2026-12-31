import re, os, subprocess, json, html
MD = '/home/claude/work/md'
OUT = '/home/claude/work/site'
os.makedirs(OUT + '/pdf', exist_ok=True)

SUBJ = {
 '1': ('cnm', 'Computer Networks and Management', 'CNM', '45125C02'),
 '2': ('dsa', 'Data Structures and Algorithms', 'DSA', '45125C03'),
 '3': ('iot', 'IoT Architecture', 'IoT', '45125C09'),
 '4': ('pca', 'Parallel Computing Architecture', 'PCA', '45125C04'),
 '5': ('oose', 'Object-Oriented Software Engineering', 'OOSE', '45125C01'),
 '6': ('or', 'Operations Research', 'OR', '45125B01'),
}

def paper_key(h2):
    if 'Semester Exam Dec 2026' in h2: return 'ESE2'
    if 'Semester Exam' in h2: return 'ESE'
    if re.search(r'CAT-II', h2): return 'CAT-II'
    if re.search(r'CAT-I\b', h2): return 'CAT-I'
    m = re.search(r'Assignment[- ](I{1,3}|\d)\b', h2)
    if m:
        r = {'1': 'I', '2': 'II', '3': 'III'}.get(m.group(1), m.group(1))
        return 'A-' + r
    raise ValueError(h2)

# ---------- split into papers ----------
papers = []   # dicts: subj, key, md
for fn in sorted(os.listdir(MD)):
    if fn.startswith('00'): continue
    s = open(os.path.join(MD, fn)).read()
    sid = fn[0]
    for chunk in s.split('<div class="pb"></div>'):
        chunk = chunk.strip()
        if not chunk: continue
        chunk = re.sub(r'^# \d\..*\n', '', chunk).strip()
        h2 = chunk.split('\n', 1)[0]
        papers.append(dict(subj=sid, key=paper_key(h2), md=chunk, h2=h2))

# ---------- question bodies ----------
qre_cat = re.compile(r'^### (Q\d+(?: \([AB]\))?)\. (.*?)\s*<span')
qre_as = re.compile(r'^### (A-[IV]+ Q\d+|A\d Q\d+)\. (.*?)\s*<span')
Q = {}
for p in papers:
    lines = p['md'].split('\n'); cur = None
    for ln in lines:
        m = qre_cat.match(ln) or qre_as.match(ln)
        if m:
            cur = (p['subj'], p['key'], m.group(1)); Q[cur] = {'title': m.group(2), 'body': []}; continue
        if ln.startswith('<div class="part">') or ln.startswith('## '):
            cur = None; continue
        if cur: Q[cur]['body'].append(ln)

def clean(body):
    out = [l for l in body if not (l.startswith('<div class="fix">') or l.startswith('<div class="ok">'))]
    return '\n'.join(out).strip()

def split_sections(text, mode, which):
    lines = text.split('\n')
    if mode == 'num': pat = re.compile(r'^\*\*(\d+)\. ')
    else: pat = re.compile(r'^\*\*([AB])\. ')
    chunks = [('pre', [])]
    for l in lines:
        m = pat.match(l)
        if m: chunks.append((m.group(1), []))
        chunks[-1][1].append(l)
    keep = []
    first = sorted(which)[0]
    for k, ls in chunks:
        if k == 'pre':
            if first in ('1', 'A'): keep += ls
        elif k in which: keep += ls
    return '\n'.join(keep).strip()

def get_body(subj, key, qid, qual):
    q = Q.get((subj, key, qid))
    if not q: raise KeyError((subj, key, qid))
    t = clean(q['body'])
    if qual:
        m = re.search(r'sections? (\d+)(?:\s*(?:–|-|and)\s*(\d+))?', qual)
        if m:
            a = int(m.group(1)); b = int(m.group(2) or a)
            t = split_sections(t, 'num', [str(i) for i in range(a, b + 1)])
        elif re.search(r'part A', qual): t = split_sections(t, 'ab', ['A'])
        elif re.search(r'part B|DiffServ part', qual): t = split_sections(t, 'ab', ['B'])
        elif 'first part' in qual: t = t.split('**Main memory performance**')[0].strip()
        elif 'second part' in qual: t = '**Main memory performance**' + t.split('**Main memory performance**')[1]
    return q['title'], t

refre = re.compile(r'<b>((?:CAT-I{1,2} |Jan 2026 )?Q\d+(?: \([AB]\))?(?: \+ Q\d+(?: \([AB]\))?)?)</b>')

def expand_ref(p, line):
    inner = re.sub(r'^<div class="ref">|</div>\s*$', '', line)
    parts = []; last_paper = None; pos = 0
    for m in refre.finditer(inner):
        before = inner[pos:m.start()]; after = inner[m.end():m.end() + 20]
        pos = m.end()
        txt = m.group(1)
        mm = re.match(r'(CAT-I{1,2}|Jan 2026) (.*)', txt)
        if mm: last_paper, rest = mm.group(1).replace('Jan 2026', 'ESE'), mm.group(2)
        else: rest = txt
        qual = ''
        q1 = re.search(r'(part [AB]|sections? [\d–\- and]+|first part|second part|DiffServ part) of\s*$', before)
        if q1: qual = q1.group(1)
        q2 = re.match(r'\s*(sections? \d+(?:–\d+)?)', after)
        if q2: qual = q2.group(1)
        for qid in [x.strip() for x in rest.split('+')]:
            parts.append((last_paper, qid, qual))
    if not parts: return line
    out = ['<div class="ref">This part also appears in ' +
           ', '.join(f'{pp} {q}'.replace('ESE', 'Jan 2026 exam') for pp, q, _ in parts) + ' - repeated here so this paper is complete.</div>', '']
    seen = set()
    for pp, qid, qual in parts:
        if (pp, qid, qual) in seen: continue
        seen.add((pp, qid, qual))
        title, body = get_body(p['subj'], pp, qid, qual)
        out += ([f'#### {title}', ''] if not qual and not (p['key'] == 'ESE2' and len(parts) == 1) else []) + [body, '']
    return '\n'.join(out)

for p in papers:
    if p['key'].startswith('A-') or p['key'].startswith('ESE'):
        p['md'] = '\n'.join(expand_ref(p, l) if l.startswith('<div class="ref">') else l for l in p['md'].split('\n'))

# ---------- render ----------
def md2html(md):
    import diag; md = diag.preprocess(md)
    r = subprocess.run(['pandoc', '-f', 'markdown+pipe_tables+raw_html+hard_line_breaks-smart', '-t', 'html5'], input=md.encode(), capture_output=True)
    return r.stdout.decode()

PAPER_LABEL = {'CAT-I': 'CAT-I', 'CAT-II': 'CAT-II', 'A-I': 'Assignment I', 'A-II': 'Assignment II', 'A-III': 'Assignment III', 'ESE': 'Semester Exam', 'ESE2': 'Semester Exam Dec 2026'}
CSS = open('/home/claude/work/site_style.css').read()

nav = []; sections = []; pdfjobs = []
for p in papers:
    sid, sname, sabbr, scode = SUBJ[p['subj']]
    pid = f"{sid}-{p['key'].lower()}"
    label = PAPER_LABEL[p['key']]
    # retitle the h2 to a clean, consistent header
    body_md = p['md'].split('\n', 1)[1]
    head = f"## {sname}{' (' + scode + ')' if scode else ''} - {'Semester Exam Jan 2026' if label == 'Semester Exam' else label}"
    h = md2html(head + '\n\n' + body_md)
    import abbr; h = ''.join(abbr.expand(sid, x) for x in re.split(r'(?=<h3)', h))
    h = re.sub(r'generalised\s+processor\s+sharing;\s+(?=Global\s+Positioning)', '', h)  # one question is about the satellite system
    fname = f"{sabbr}_{label.replace(' ', '_')}.pdf"
    p.update(pid=pid, label=label, html=h, pdf=fname, sname=sname, sabbr=sabbr)
    sections.append(p)
    # standalone html for pdf
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{sabbr} {label}</title><style>{CSS}</style></head><body class="print">{h}</body></html>'
    fp = f'/home/claude/work/tmp_{pid}.html'; open(fp, 'w').write(doc); pdfjobs.append((fp, f'{OUT}/pdf/{fname}'))

# corrections report
intro = open(MD + '/00_intro.md').read().split('<div class="pb"></div>')[1]
rep_html = md2html(intro)
doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Checking report</title><style>{CSS}</style></head><body class="print">{rep_html}</body></html>'
open('/home/claude/work/tmp_report.html', 'w').write(doc); pdfjobs.append(('/home/claude/work/tmp_report.html', f'{OUT}/pdf/Checking_Report.pdf'))

json.dump([(a, b) for a, b in pdfjobs], open('/home/claude/work/pdfjobs.json', 'w'))
json.dump([dict(pid=p['pid'], sid=SUBJ[p['subj']][0], sname=p['sname'], sabbr=p['sabbr'], label=p['label'], pdf=p['pdf'], html=p['html']) for p in sections] + [dict(pid='report', html=rep_html)], open('/home/claude/work/sections.json', 'w'))
print(len(sections), 'papers')
for p in sections: print(p['pid'], p['pdf'], len(p['html']))
