import json, re, subprocess, html as H, os
W = '/home/claude/work'
secs = json.load(open(W + '/sections.json'))
papers = {s['pid']: s for s in secs if s['pid'] != 'report'}
from official import OFFICIAL
CSS = open(W + '/site_style.css').read()

SUBJ = [
 dict(sid='cnm', abbr='CNM', name='Computer Networks and Management', code='45125C02', cat='CC-C', ltpc='3 0 0 3', kind='theory',
      outcomes=['Learn the fundamentals of Frame Relay networks and the ATM protocol architecture, logical connection and cell.', 'Learn queuing analysis and congestion control concepts.', 'Learn TCP congestion control, performance of TCP over ATM, ABR rate control and GFR traffic management.', 'Learn queuing disciplines FQ, PS, BRFQ, GPS and WFQ.', 'Learn protocols for QoS support and their architecture.'],
      books=['Text: William Stallings, High Speed Networks and Internet, Pearson, 2nd ed., 2002.', 'Ref: Walrand & Varaiya, High Performance Communication Networks, 2nd ed., 2001.', 'Ref: Pepelnjak, Guichard & Apcar, MPLS and VPN Architecture, Cisco Press, 2003.']),
 dict(sid='dsa', abbr='DSA', name='Data Structures and Algorithms', code='45125C03', cat='CC-C', ltpc='3 0 0 3', kind='theory',
      outcomes=['Complexity analysis and elementary data structures.', 'Leftist, binomial and Fibonacci heaps.', 'Various tree types.', 'Greedy and divide-and-conquer.', 'Multistage graphs, knapsack by DP, 8-queens, graph colouring.'],
      books=['Horowitz, Sahni & Mehta, Fundamentals of Data Structures in C++, 1999.', 'Horowitz, Sahni & Rajasekaran, Computer Algorithms/C++, 1999.', 'Drozdek, Data Structures and Algorithms in C++, 2nd ed., 2001.', 'Brassard & Bratley, Algorithmics: Theory and Practice, 1988.', 'Cormen, Leiserson & Rivest, Introduction to Algorithms, 2nd ed., 2003.', 'S. Sridhar, Design and Analysis of Algorithms, Oxford, 2014.']),
 dict(sid='iot', abbr='IoT', name='IoT Architecture', code='45125C09', cat='CC-C', ltpc='3 0 0 3', kind='theory',
      outcomes=['Interpret the vision of IoT from a global context.', 'Determine the market perspective of IoT.', 'Implement state-of-the-art architecture in IoT.', 'Illustrate IoT in industrial automation and identify real-world design constraints.', 'Illustrate IoT in commercial building automation and identify real-world design constraints.'],
      books=['Text: Holler, Tsiatsis, Mulligan, Avesand, Karnouskos & Boyle, From Machine-to-Machine to the Internet of Things, Academic Press, 2014.', 'Ref: Khan & Yuce (eds.), Internet of Things (IoT): Systems and Applications, 2019.', 'Ref: Bahga & Madisetti, Internet of Things: A Hands-on Approach, 2014.', 'Ref: daCosta, Rethinking the Internet of Things, Apress, 2013.']),
 dict(sid='pca', abbr='PCA', name='Parallel Computing Architecture', code='45125C04', cat='CC-C', ltpc='3 0 0 3', kind='theory',
      outcomes=['Fundamentals of machine instructions and addressing modes.', 'ILP with dynamic approaches.', 'ILP with software approaches.', 'Multiprocessor and multicore architectures.', 'Memory and I/O in architectures.'],
      books=['Hennessy & Patterson, Computer Architecture: A Quantitative Approach, 4th ed., 2007.', 'Culler & Singh, Parallel Computer Architecture, 1997.', 'Stallings, Computer Organization and Architecture, 7th ed., 2006.', 'Parhami, Computer Architecture, Oxford, 2006.']),
 dict(sid='oose', abbr='OOSE', name='Object-Oriented Software Engineering', code='45125C01', cat='CC-C', ltpc='3 0 0 3', kind='theory',
      outcomes=['Use UML notations and use case notations.', 'Apply the Unified Process in software development.', 'Use object-oriented concepts to build OO programs.', 'Use design patterns for class and object composition.', 'Understand model refinement and diagrams.'],
      books=['Craig Larman, Applying UML and Patterns, Pearson, 2005.', 'Satzinger, Jackson & Burd, Object-Oriented Analysis & Design with the Unified Process, 2007.', 'Martin Fowler, UML Distilled, 3rd ed., 2003.', 'Freeman et al., Head First Design Patterns, 2004.', 'Eriksson, Penker, Lyons & Fado, UML 2 Toolkit, 2003.']),
 dict(sid='or', abbr='OR', name='Operations Research', code='45125B01', cat='FC-BS', ltpc='2 1 0 3', kind='theory',
      outcomes=['Formulate and solve linear programming problems.', 'Build and solve transportation and assignment problems.', 'Solve project management problems using CPM and PERT.', 'Solve dynamic programming problems.', 'Choose the best course of action using game theory and sequencing models.'],
      books=['Text: H.A. Taha, Operations Research: An Introduction, 7th ed., PHI.', 'Text: Kanti Swarup, P.K. Gupta & Man Mohan, Operations Research, Sultan Chand, 2014.', 'Ref: J.K. Sharma, Operations Research, 6th ed., 2016.', 'Ref: Gupta & Hira, Problems in Operations Research, 2007.', 'Ref: Paneerselvam, Operations Research, 2008.']),
 dict(sid='adslab', abbr='ADS Lab', name='Algorithmic Design and Data Structures Lab', code='45125C81', cat='CC-C', ltpc='0 0 4 2', kind='lab',
      outcomes=['Develop algorithms for data-structure concepts.', 'Apply searching and sorting techniques.', 'Implement ADTs with suitable data structures.', 'Assess data structures by time and space complexity.', 'Implement algorithms that use sorting/searching as sub-procedures.'], books=[]),
 dict(sid='nplab', abbr='NP Lab', name='Network Protocols Lab', code='45125C82', cat='CC-C', ltpc='0 0 4 2', kind='lab',
      outcomes=['Develop programs using UDP and TCP.', 'Simulate the sliding window protocol.', 'Implement routing protocols.', 'Implement network management protocols.', 'Use network simulator packages.'], books=[]),
]
from official2 import OFFICIAL2, SUBJ2
OFFICIAL.update(OFFICIAL2); SUBJ += SUBJ2
PREF = {'c1': 'cat-i', 'c2': 'cat-ii', 'a1': 'a-i', 'a2': 'a-ii', 'a3': 'a-iii', 'e': 'ese', 'e2': 'ese2'}
PLAB = {'cat-i': 'CAT-I', 'cat-ii': 'CAT-II', 'a-i': 'Asg I', 'a-ii': 'Asg II', 'a-iii': 'Asg III', 'ese': 'Jan 2026 exam', 'ese2': 'Dec 2026 exam'}

def md2html(md):
    import diag; md = diag.preprocess(md)
    return subprocess.run(['pandoc', '-f', 'markdown+pipe_tables+raw_html-smart', '-t', 'html5'], input=md.encode(), capture_output=True).stdout.decode()

def qslug(label):
    return 'q-' + re.sub(r'[^a-z0-9]+', '-', label.lower()).strip('-')

# give every paper question a stable id
for pid, p in papers.items():
    def rep(m):
        inner = m.group(1)
        txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', inner))
        label = txt.split('.', 1)[0].strip()
        return f'<h3 id="{qslug(label)}" data-q="{H.escape(label)}">{inner}</h3>'
    p['html'] = re.sub(r'<h3[^>]*>(.*?)</h3>', rep, p['html'], flags=re.S)
    p['qs'] = re.findall(r'data-q="([^"]+)"', p['html'])

missing = []
for s in SUBJ:
    src = open(f"{W}/notes/{s['sid']}.md").read()
    units = []
    for blk in re.split(r'^@unit ', src, flags=re.M)[1:]:
        title, rest = blk.split('\n', 1)
        topics = []
        for tb in re.split(r'^@topic ', rest, flags=re.M)[1:]:
            head, body = tb.split('\n', 1)
            name, _, refs = head.partition('|')
            links = []
            for r in [x.strip() for x in refs.split(';') if x.strip()]:
                k, lab = r.split(':', 1)
                pid = f"{s['sid']}-{PREF[k]}"
                if pid not in papers or lab not in papers[pid]['qs']:
                    missing.append((s['sid'], r)); continue
                links.append(dict(lab=lab, pid=pid, id=qslug(lab), t=f"{PLAB[PREF[k]]} {lab.replace('A-I ','').replace('A-II ','').replace('A-III ','').replace('A1 ','').replace('A2 ','').replace('A3 ','')}"))
            import abbr
            topics.append(dict(name=name.strip(), html=abbr.expand(s['sid'], re.sub(r'<p><strong>Exam tip',"<p class='tip'><strong>Exam tip",md2html(body.strip()))), links=links))
        units.append(dict(title=title.strip().title().replace('Iot', 'IoT').replace('Ilp', 'ILP').replace('Pert', 'PERT').replace('Cpm', 'CPM').replace('Qos', 'QoS').replace('Tcp', 'TCP').replace('Atm', 'ATM').replace('M2M To', 'M2M to').replace('And', 'and').replace('Of', 'of').replace('By', 'by').replace('In ', 'in ').replace('With', 'with').replace('For', 'for').replace('I/O', 'I/O').replace('Uml', 'UML').replace('Nosql', 'NoSQL').replace('Mapreduce', 'MapReduce'), topics=topics))
    s['units'] = units
    s['papers'] = [dict(pid=pid, label=papers[pid]['label'], pdf=papers[pid]['pdf'], qs=papers[pid]['qs']) for pid in papers if pid.startswith(s['sid'] + '-')]
print('missing refs:', missing)

# ---------- syllabus page and notes page (shared by site and PDF) ----------
def unit_label(s, ui):
    return f"Unit {ui+1}: " if s['kind'] == 'theory' else ''

def syl_html(s, for_pdf=False):
    # experiments carry their own numbers
    TL, TS = ('ul', ' style="list-style:none;padding-left:0"') if s['kind'] == 'lab' else ('ol', '')
    O = OFFICIAL[s['sid']]
    e = H.escape
    o = [f"<h2>{e(s['name'])} ({s['code']}) - Syllabus</h2>",
         f"<div class='paper'>Category {s['cat']} · L T P C: {s['ltpc']} · {'Laboratory course' if s['kind']=='lab' else 'Practice course' if s['ltpc'].startswith('0') else 'Theory course'} · {'After Semester I' if s.get('nx') else 'Semester I, 2026–27'} · Prerequisite: {e(O['prereq'])}</div>"]
    info = [f"<h4>Preamble</h4><p>{e(O['preamble'])}</p>",
            '<h4>Course objectives</h4><ol>' + ''.join(f'<li>{e(x)}</li>' for x in O['objectives']) + '</ol>',
            "<h4>Course outcomes</h4><p class='small'>On successful completion of the course, students will be able to:</p>"
            "<table class='syltab'><thead><tr><th>CO</th><th>Outcome</th><th>Level</th></tr></thead><tbody>" +
            ''.join(f'<tr><td>CO{i+1}</td><td>{e(c)}</td><td>{e(l)}</td></tr>' for i, (c, l) in enumerate(O['outcomes'])) + '</tbody></table>',
            "<h4>Mapping with programme outcomes (PO) and programme specific outcomes (PSO)</h4>"
            "<table class='syltab map'><thead><tr><th>CO</th><th>PO1</th><th>PO2</th><th>PO3</th><th>PSO1</th><th>PSO2</th><th>PSO3</th></tr></thead><tbody>" +
            ''.join(f'<tr><td>CO{i+1}</td>' + ''.join(f'<td>{v}</td>' for v in r) + '</tr>' for i, r in enumerate(O['mapping'])) +
            "</tbody></table><p class='small'>S - Strong · M - Medium · L - Low · - not mapped</p>"]
    if for_pdf:
        o.append("<h3 class='unit'>Course information</h3>" + ''.join(info))
    else:
        o.append("<details class='cinfo' open><summary>Course information - objectives, outcomes, CO-PO mapping</summary>" + ''.join(info) + '</details>')
    o.append("<h3 class='notes-h'>" + ('List of experiments' if s['kind'] == 'lab' else 'Syllabus, unit by unit') + "</h3>")
    for ui, u in enumerate(s['units']):
        o.append(f"<h3 class='unit'>{unit_label(s, ui)}{e(u['title'])}</h3>")
        if s['kind'] == 'theory' and ui < len(O['units']):
            o.append("<p class='syl'>" + e(O['units'][ui][1]) + '</p>')
        if for_pdf:
            o.append(f'<{TL} class="tlist"{TS}>' + ''.join(f"<li>{e(t['name'])}</li>" for t in u['topics']) + f'</{TL}>')
        else:
            o.append('<p class="small tl-h">Topics in the notes:</p>' + f'<{TL} class="tlist"{TS}>' + ''.join(
                f"<li><a href='#{s['sid']}-notes' data-go='n-{ui}-{ti}'>{e(t['name'])}</a></li>" for ti, t in enumerate(u['topics'])) + f'</{TL}>')
    if O['text'] or O['refs']:
        o.append('<h3 class="unit">Books</h3>')
        if O['text']: o.append('<h4>Text books</h4><ol>' + ''.join(f'<li>{e(b)}</li>' for b in O['text']) + '</ol>')
        if O['refs']: o.append('<h4>Reference books</h4><ol>' + ''.join(f'<li>{e(b)}</li>' for b in O['refs']) + '</ol>')
    if O['designers']: o.append("<h4>Course designers</h4><table class='syltab'><thead><tr><th>#</th><th>Name</th><th>Designation &amp; department</th><th>College</th></tr></thead><tbody>" +
             ''.join(f'<tr><td>{i+1}</td><td>{e(n)}</td><td>{e(d)}</td><td>{c}</td></tr>' for i, (n, d, c) in enumerate(O['designers'])) + '</tbody></table>')
    return '\n'.join(o)

def notes_html(s, for_pdf=False, only=None):
    O = OFFICIAL[s['sid']]
    e = H.escape
    nt = sum(len(u['topics']) for u in s['units'])
    o = [f"<h2>{e(s['name'])} ({s['code']}) - " + ('Lab manual' if s['kind'] == 'lab' else 'Class notes') + "</h2>",
         f"<div class='paper'>{nt} {'experiments' if s['kind']=='lab' else 'topics'} · " +
         ('aim, concept, algorithm, tested program, sample output and viva questions for each experiment' if s['kind'] == 'lab'
          else 'each topic explained with worked examples and an exam tip') + "</div>"]
    for ui, u in enumerate(s['units']):
        if only is not None and ui != only: continue
        o.append(f"<h3 class='unit'>{unit_label(s, ui)}{e(u['title'])}</h3>")
        if s['kind'] == 'theory' and ui < len(O['units']):
            o.append("<p class='small syl'><b>Official syllabus:</b> " + e(O['units'][ui][1]) + '</p>')
        for ti, t in enumerate(u['topics']):
            key = f"{s['sid']}:{ui}:{ti}"
            chk = '' if for_pdf else f"<input type='checkbox' class='tk' data-k='{key}' aria-label='Mark revised'>"
            o.append(f"<div class='topic' id='n-{ui}-{ti}'><h4>{chk}{e(t['name'])}</h4>{t['html']}")
            if t['links']:
                if for_pdf:
                    o.append("<p class='small'>Practise: " + ', '.join(l['t'] for l in t['links']) + '</p>')
                else:
                    o.append("<p class='prac'>Practise: " + ' '.join(f"<a href='#{l['pid']}' data-go='{l['id']}'>{e(l['t'])}</a>" for l in t['links']) + '</p>')
            o.append('</div>')
    return '\n'.join(o)

EXTRA = '.ab{font-weight:400;font-style:normal;color:#445}.abk{font-size:9pt;color:#445;margin:2px 0 10px}.tip{background:#fff8e1;border-left:5px solid #f0b429;padding:8px 12px}.syltab{border-collapse:collapse;width:100%;margin:6px 0;font-size:10pt}.syltab th,.syltab td{border:1px solid #c9d5e3;padding:4px 7px;text-align:left;vertical-align:top}.syltab th{background:#eef3f9}.map td,.map th{text-align:center}.glance li{margin:3px 0}.unit{background:#0b3d6e!important;color:#fff!important;border:0!important}.topic h4{font-size:11pt}.syl{background:#f4f7fb;padding:6px 10px;border:1px solid #d3dfec}pre{white-space:pre-wrap;page-break-inside:auto}.topic{page-break-inside:auto}.tlist li{margin:2px 0}'
def to_pdf(html, name, fn):
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head><body class="print">{html}</body></html>'
    open(f'{W}/tmp_{name}.html', 'w').write(doc)
    subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={W}/site/pdf/{fn}', f'{W}/tmp_{name}.html'], capture_output=True)

for s in SUBJ:
    s['syl'] = syl_html(s); s['notes'] = notes_html(s)
    ab = s['abbr'].replace(' ', '_')
    s['sylpdf'] = f"{ab}_Syllabus.pdf"; s['notespdf'] = f"{ab}_{'Manual' if s['kind']=='lab' else 'Notes'}.pdf"
    to_pdf(syl_html(s, True), f"syl_{s['sid']}", s['sylpdf'])
    to_pdf(notes_html(s, True), f"notes_{s['sid']}", s['notespdf'])
    if s['kind'] == 'theory':
        for i in range(len(s['units'])): to_pdf(notes_html(s, True, i).replace(' topics · each', ' topics in the subject · each', 1), f"unit_{s['sid']}{i+1}", f"{ab}_Unit_{i+1}_Notes.pdf")

# combined PDF
order = []
for s in SUBJ:
    if s.get('nx'): continue
    order.append(f"{W}/site/pdf/{s['sylpdf']}"); order.append(f"{W}/site/pdf/{s['notespdf']}")
    order += [f"{W}/site/pdf/{p['pdf']}" for p in s['papers']]
subprocess.run(['pdfunite'] + order + [f'{W}/site/pdf/All_Papers.pdf'], check=True)
# the notes download starts with the syllabus (done after All_Papers so it is not repeated there)
for s in SUBJ:
    n = f"{W}/site/pdf/{s['notespdf']}"
    subprocess.run(['pdfunite', f"{W}/site/pdf/{s['sylpdf']}", n, n + '.tmp'], check=True); os.replace(n + '.tmp', n)

def pack(s):
    return {k: s[k] for k in ('sid', 'abbr', 'name', 'code', 'kind', 'sylpdf', 'notespdf', 'papers')} | (dict(nx=1) if s.get('nx') else {}) | dict(units=[dict(title=u['title'], n=len(u['topics']), names=[t['name'] for t in u['topics']], links=[[[l['pid'], l['lab']] for l in t['links']] for t in u['topics']]) for u in s['units']])
data = dict(sems=[dict(id='s1', name='Semester I (2026–27)', subjects=[pack(s) for s in SUBJ if not s.get('nx')]), dict(id='s2', name='Later semesters', subjects=[pack(s) for s in SUBJ if s.get('nx')])],
            syl={s['sid']: s['syl'] for s in SUBJ}, notes={s['sid']: s['notes'] for s in SUBJ}, papers={pid: p['html'] for pid, p in papers.items()})
json.dump(data, open(W + '/data3.json', 'w'))
print('ok', os.path.getsize(W + '/data3.json'))
