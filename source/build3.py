import os
W = os.path.dirname(os.path.abspath(__file__))
import json, re, subprocess, html as H, os
secs = json.load(open(W + '/sections.json'))
papers = {s['pid']: s for s in secs if s['pid'] != 'report'}
report_html = [s for s in secs if s['pid'] == 'report'][0]['html']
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
PREF = {'c1': 'cat-i', 'c2': 'cat-ii', 'a1': 'a-i', 'a2': 'a-ii', 'a3': 'a-iii'}
PLAB = {'cat-i': 'CAT-I', 'cat-ii': 'CAT-II', 'a-i': 'Asg I', 'a-ii': 'Asg II', 'a-iii': 'Asg III'}

def md2html(md):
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
                links.append(dict(pid=pid, id=qslug(lab), t=f"{PLAB[PREF[k]]} {lab.replace('A-I ','').replace('A-II ','').replace('A-III ','').replace('A1 ','').replace('A2 ','').replace('A3 ','')}"))
            topics.append(dict(name=name.strip(), html=md2html(body.strip()), links=links))
        units.append(dict(title=title.strip().title().replace('Iot', 'IoT').replace('Ilp', 'ILP').replace('Pert', 'PERT').replace('Cpm', 'CPM').replace('Qos', 'QoS').replace('Tcp', 'TCP').replace('Atm', 'ATM').replace('M2M To', 'M2M to').replace('And', 'and').replace('Of', 'of').replace('By', 'by').replace('In ', 'in ').replace('With', 'with').replace('For', 'for').replace('I/O', 'I/O').replace('Uml', 'UML'), topics=topics))
    s['units'] = units
    s['papers'] = [dict(pid=pid, label=papers[pid]['label'], pdf=papers[pid]['pdf'], qs=papers[pid]['qs']) for pid in papers if pid.startswith(s['sid'] + '-')]
print('missing refs:', missing)

# ---------- syllabus HTML (shared by page and PDF) ----------
def syl_html(s, for_pdf=False):
    o = [f"<h2>{H.escape(s['name'])} ({s['code']}) — Syllabus &amp; class notes</h2>",
         f"<div class='paper'>Category {s['cat']} · L T P C: {s['ltpc']} · {'Laboratory course' if s['kind']=='lab' else 'Theory course'} · Semester I, 2026–27</div>",
         '<h4>Course outcomes</h4><ol>' + ''.join(f'<li>CO{i+1}: {H.escape(c)}</li>' for i, c in enumerate(s['outcomes'])) + '</ol>']
    for ui, u in enumerate(s['units']):
        lbl = f"Unit {ui+1}: " if s['kind'] == 'theory' else ''
        o.append(f"<h3 class='unit'>{lbl}{H.escape(u['title'])}</h3>")
        o.append("<p class='small syl'><b>Syllabus:</b> " + H.escape(' – '.join(t['name'] for t in u['topics'])) + '</p>')
        for ti, t in enumerate(u['topics']):
            key = f"{s['sid']}:{ui}:{ti}"
            chk = '' if for_pdf else f"<input type='checkbox' class='tk' data-k='{key}' aria-label='Mark revised'>"
            o.append(f"<div class='topic'><h4>{chk}{H.escape(t['name'])}</h4>{t['html']}")
            if t['links']:
                if for_pdf:
                    o.append("<p class='small'>Practise: " + ', '.join(l['t'] for l in t['links']) + '</p>')
                else:
                    o.append("<p class='prac'>Practise: " + ' '.join(f"<a href='#{l['pid']}' data-go='{l['id']}'>{H.escape(l['t'])}</a>" for l in t['links']) + '</p>')
            o.append('</div>')
    if s['books']:
        o.append('<h3 class="unit">Text books and references</h3><ul>' + ''.join(f'<li>{H.escape(b)}</li>' for b in s['books']) + '</ul>')
    if s['sid'] == 'nplab':
        o.append("<p class='small'>The official list skips experiment number 3; numbering kept as printed.</p>")
    return '\n'.join(o)

EXTRA = '.unit{background:#0b3d6e!important;color:#fff!important;border:0!important}.topic h4{font-size:11pt}.syl{background:#f4f7fb;padding:6px 10px;border:1px solid #d3dfec}'
for s in SUBJ:
    s['syl'] = syl_html(s)
    fn = f"{s['abbr'].replace(' ', '_')}_Syllabus_Notes.pdf"; s['sylpdf'] = fn
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA}</style></head><body class="print">{syl_html(s, True)}</body></html>'
    open(f'{W}/tmp_syl_{s["sid"]}.html', 'w').write(doc)
    subprocess.run([os.environ.get('CHROME', 'google-chrome'), '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={W}/../docs/pdf/{fn}', f'{W}/tmp_syl_{s["sid"]}.html'], capture_output=True)

# combined PDF
order = [f'{W}/../docs/pdf/Checking_Report.pdf']
for s in SUBJ:
    order.append(f"{W}/../docs/pdf/{s['sylpdf']}")
    order += [f"{W}/../docs/pdf/{p['pdf']}" for p in s['papers']]
subprocess.run(['pdfunite'] + order + [f'{W}/../docs/pdf/All_Papers.pdf'], check=True)

data = dict(sems=[dict(id='s1', name='Semester I (2026–27)', subjects=[{k: s[k] for k in ('sid', 'abbr', 'name', 'code', 'kind', 'sylpdf', 'papers')} | dict(units=[dict(title=u['title'], n=len(u['topics']), names=[t['name'] for t in u['topics']]) for u in s['units']]) for s in SUBJ])],
            syl={s['sid']: s['syl'] for s in SUBJ}, papers={pid: p['html'] for pid, p in papers.items()}, report=report_html)
json.dump(data, open(W + '/data3.json', 'w'))
print('ok', os.path.getsize(W + '/data3.json'))
