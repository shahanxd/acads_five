"""All Software Engineering syllabus diagrams, one PDF: 'Software Engineering/Endsem RUN/All Diagrams.pdf'."""
import math, pathlib, sys, html as H
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from diagrams import *
import diagrams_se as old

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'Software Engineering' / 'Endsem RUN'

def box(cx, cy, w, h, t, size=12, r=6, fill='#fff', bold=False):
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="#111" stroke-width="1.4"/>'
            + text(cx, cy, t, size, bold=bold))

def arrow(x1, y1, x2, y2, dash=False, both=False):
    return line([(x1, y1), (x2, y2)], dash=dash, both=both)

def vflow(x, ys, labels, w=260, h=40, size=12):
    b = ''
    for y, t in zip(ys, labels):
        b += box(x, y, w, h, t, size)
    for y1, y2 in zip(ys, ys[1:]):
        b += arrow(x, y1 + h/2, x, y2 - h/2)
    return b

def cycle(cx, cy, R, labels, w=150, h=40, size=11.5, start=-90, Ry=None):
    Ry = Ry or R
    b = ''
    n = len(labels)
    P = lambda a: (round(cx + R*math.cos(a), 1), round(cy + Ry*math.sin(a), 1))
    for i, t in enumerate(labels):
        b += box(*P(math.radians(start + 360*i/n)), w, h, t, size, r=16)
    for i in range(n):
        a1 = math.radians(start + 360*i/n); a2 = math.radians(start + 360*(i+1)/n)
        pts = [P(a1 + (a2-a1)*k/40) for k in range(41)]
        inside = lambda q, c: abs(q[0]-c[0]) <= w/2 + 6 and abs(q[1]-c[1]) <= h/2 + 6
        c1, c2 = P(a1), P(a2)
        pts = [q for q in pts if not inside(q, c1) and not inside(q, c2)]
        if len(pts) >= 2: b += line(pts)
    return b

def build_fix():
    b = box(200, 80, 180, 46, 'Build first version', 12.5)
    b += box(520, 80, 180, 46, 'Modify until client', 12.5)
    b += text(520, 118, '(is satisfied)', 11, italic=True)
    b += arrow(290, 80, 430, 80)
    b += line([(520, 103), (520, 150), (200, 150), (200, 103)], arrow=False) + line([(520, 150), (520, 103)], arrow=False)
    b += line([(470, 103), (470, 140), (570, 140), (570, 103)])
    b += lbl(520, 160, 'fix, fix, fix...', 10.5)
    b += arrow(610, 80, 690, 80) + text(700, 60, 'Operation', 11.5, anchor='end')
    b += text(80, 80, ['No spec,', 'no design'], 11, italic=True)
    b = box(200, 80, 180, 46, 'Build first version', 12.5) + arrow(290, 80, 430, 80)
    b += box(520, 80, 180, 46, ['Modify until client', 'is satisfied'], 11.5)
    b += line([(480, 103), (480, 140), (560, 140), (560, 103)]) + lbl(520, 152, 'fix again and again', 10.5)
    b += arrow(610, 80, 660, 80) + text(690, 80, ['Opera-', 'tion'], 11)
    b += text(75, 80, ['No spec,', 'no design'], 11, italic=True)
    return svg(720, 175, b)

WF = ['Feasibility study', 'Requirements analysis and specification', 'Design', 'Coding and unit testing',
      'Integration and system testing', 'Operation and maintenance']

def waterfall(feedback=False):
    labels = ['Feasibility study', ['Requirements analysis', 'and specification'], 'Design', 'Coding and unit testing',
              ['Integration and', 'system testing'], 'Operation and maintenance']
    b = ''
    w, h = 200, 44
    pos = [(110 + i*92, 35 + i*72) for i in range(6)]
    for (cx, cy), t in zip(pos, labels):
        b += box(cx, cy, w, h, t, 11.5)
    for (x1, y1), (x2, y2) in zip(pos, pos[1:]):
        b += line([(x1 + w/2, y1), (x1 + 150, y1), (x1 + 150, y2 - h/2)])
        if feedback:
            b += line([(x2 - 60, y2 - h/2), (x2 - 60, y1 + h/2)], dash=True)
    if feedback:
        b += text(20, 430, 'Dashed arrows = feedback paths: an error found in a later phase', 11, 'start', italic=True)
        b += text(20, 447, 'is corrected in the phase where it was introduced.', 11, 'start', italic=True)
    return svg(720, 460 if feedback else 420, b)

def prototype():
    X = 200
    ys = [40, 110, 180, 250]
    b = vflow(X, ys, ['Requirements gathering', 'Quick design', 'Build prototype', 'Customer evaluation of prototype'], 270, 40, 11.5)
    b += box(X, 330, 270, 40, 'Refine requirements', 11.5)
    b += arrow(X, 270, X, 310)
    b += line([(X - 135, 330), (40, 330), (40, 110), (X - 135, 110)]) + lbl(40, 220, 'iterate', 10.5)
    b += line([(X + 135, 250), (420, 250)]) + lbl(380, 238, 'accepted', 10.5)
    ys2 = [250, 320, 390, 460]
    b += vflow(560, ys2, ['Design', 'Implement', 'Test', 'Maintain'], 200, 40, 12)
    b += text(560, 200, 'Engineer the final product', 12, bold=True)
    return svg(720, 490, b)

def incremental():
    b = box(120, 40, 200, 40, 'Requirements', 12) + box(120, 110, 200, 40, 'Architectural design', 12)
    b += arrow(120, 60, 120, 90)
    stages = ['Detailed design', 'Code', 'Test', 'Deploy']
    for i in range(3):
        y = 180 + i*85
        x0 = 120 + i*70
        b += line([(120, 130), (120, y), (x0 - 10, y)], arrow=False) if i == 0 else line([(120, 130), (120, y), (x0 - 10, y)])
        b += text(x0 - 20, y - 26, f'Build {i+1}', 12, 'start', bold=True)
        for j, s in enumerate(stages):
            b += box(x0 + 50 + j*105, y, 100, 36, s, 11)
            if j: b += arrow(x0 + j*105, y, x0 + j*105 + 5, y)
        b += text(x0 + 470, y, '→ delivered', 11, 'start', italic=True) if False else ''
    b += text(360, 440, 'Each build adds features to the previous one; the customer gets a usable part early.', 11, italic=True)
    return svg(720, 455, b)

def evolutionary():
    b = box(110, 160, 170, 60, ['Outline', 'description'], 12.5)
    acts = [('Specification', 'Initial version', 60), ('Development', 'Intermediate versions', 160), ('Validation', 'Final version', 260)]
    b += text(360, 18, 'Concurrent activities', 12, bold=True)
    for a, v, y in acts:
        b += box(360, y, 170, 50, a, 12.5)
        b += box(600, y, 180, 50, v, 12)
        b += line([(195, 160), (230, 160), (230, y), (275, y)])
        b += arrow(445, y, 510, y)
    b += line([(360, 85), (360, 135)], both=True) + line([(360, 185), (360, 235)], both=True)
    return svg(720, 300, b)

def vmodel():
    L = ['Requirements analysis', 'System design', 'Architectural design', 'Module design']
    R = ['Acceptance testing', 'System testing', 'Integration testing', 'Unit testing']
    b = ''
    for i, (l, r) in enumerate(zip(L, R)):
        y = 40 + i*80
        xl, xr = 110 + i*45, 610 - i*45
        b += box(xl, y, 180, 42, l, 12) + box(xr, y, 180, 42, r, 12)
        b += arrow(xl + 90, y, xr - 90, y, dash=True)
        if i < 3:
            b += arrow(xl + 10, y + 21, xl + 40, y + 59)
            b += arrow(xr - 40, y + 59, xr - 10, y + 21)
    b += box(360, 380, 160, 42, 'Coding', 12.5, bold=True)
    b += arrow(255, 301, 320, 359) + arrow(400, 359, 465, 301)
    b += text(110, 410, 'Verification', 12, italic=True) + text(610, 410, 'Validation', 12, italic=True)
    b += text(360, 430, 'Dashed: test plans written in the left phase are executed in the right phase', 10.5, italic=True)
    return svg(720, 445, b)

def rad():
    ph = [('Requirements planning', 'JRP workshops with users'), ('User description', 'prototypes, JAD sessions'),
          ('Construction', 'CASE tools, code generators, reuse'), ('Cut over', 'testing, user training, install')]
    b = ''
    for i, (p, d) in enumerate(ph):
        x = 95 + i*177
        b += box(x, 70, 160, 50, p, 12, bold=True)
        b += text(x, 115, d, 10.5, italic=True)
        if i: b += arrow(x - 97, 70, x - 80, 70)
    b += text(360, 150, 'Whole cycle in 60 to 90 days; users give feedback throughout; parallel teams build separate modules', 10.5, italic=True)
    return svg(720, 165, b)

def req_process():
    b = box(80, 60, 130, 50, ['Problem', 'statement'], 12)
    steps = ['Elicitation', 'Analysis', 'Documentation', 'Review and management']
    for i, s in enumerate(steps):
        x = 220 + i*125
        b += box(x, 60, 115, 50, s if i < 3 else ['Review and', 'management'], 11.5)
        b += arrow(x - 115 + 40 if i else 145, 60, x - 58, 60) if i == 0 else arrow(x - 67, 60, x - 58, 60)
    b += box(660, 150, 100, 46, 'SRS', 13, bold=True)
    b += line([(595, 85), (595, 150), (610, 150)])
    b += line([(595, 35), (595, 15), (220, 15), (220, 35)], dash=True) + lbl(410, 15, 'rework', 10)
    return svg(720, 185, b)

def cocomo():
    b = ''
    x0, y0, W, Hh = 80, 330, 560, 290
    maxk, maxe = 100, 900
    b += line([(x0, y0), (x0 + W + 10, y0)]) + line([(x0, y0), (x0, y0 - Hh - 10)])
    for k in range(0, 101, 20):
        x = x0 + W*k/maxk
        b += f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y0+5}" stroke="#111"/>' + text(x, y0 + 16, str(k), 10)
    for e in range(0, 901, 300):
        y = y0 - Hh*e/maxe
        b += f'<line x1="{x0-5}" y1="{y}" x2="{x0}" y2="{y}" stroke="#111"/>' + text(x0 - 9, y, str(e), 10, 'end')
    for name, a, bb, dash in [('Embedded  E = 3.6 KLOC^1.20', 3.6, 1.20, False), ('Semi-detached  E = 3.0 KLOC^1.12', 3.0, 1.12, True), ('Organic  E = 2.4 KLOC^1.05', 2.4, 1.05, False)]:
        pts = [(round(x0 + W*k/maxk, 1), round(y0 - Hh*a*k**bb/maxe, 1)) for k in range(1, 101)]
        pts = [p for p in pts if p[1] >= y0 - Hh - 5]
        b += line(pts, arrow=False, dash=dash)
        lx, ly = pts[-1]
        b += lbl(lx - 5, ly - 12, name, 10.5, 'end')
    b += text(x0 + W/2, y0 + 36, 'Size (KLOC)', 11.5) + f'<text x="22" y="{y0-Hh/2}" font-size="11.5" transform="rotate(-90 22 {y0-Hh/2})" text-anchor="middle">Effort (person-months)</text>'
    return svg(720, 380, b)

def risk():
    b = box(360, 30, 200, 40, 'Risk management', 13, bold=True)
    b += box(190, 110, 180, 40, 'Risk assessment', 12.5) + box(530, 110, 180, 40, 'Risk control', 12.5)
    b += line([(360, 50), (360, 70), (190, 70), (190, 90)]) + line([(360, 70), (530, 70), (530, 90)])
    left = ['Risk identification', 'Risk analysis', 'Risk prioritization']
    right = ['Risk management planning', 'Risk resolution', 'Risk monitoring']
    for col, x, items in [(0, 190, left), (1, 530, right)]:
        for i, t in enumerate(items):
            y = 180 + i*55
            b += box(x + 30, y, 200, 38, t, 11.5)
            b += line([(x - 80, 130), (x - 80, y), (x - 70, y)], arrow=False) + arrow(x - 80, y, x - 70, y)
    return svg(720, 320, b)

# ---------------- Unit 3 ----------------
def dfd_symbols():
    b = f'<circle cx="80" cy="60" r="38" fill="#fff" stroke="#111" stroke-width="1.4"/>' + text(80, 60, 'Process', 11.5)
    b += text(80, 120, ['Process', '(bubble)'], 11, italic=True)
    b += rect(185, 40, 130, 40, 'Entity', 12) + text(250, 120, ['External entity', '(source / sink)'], 11, italic=True)
    b += arrow(380, 60, 500, 60) + lbl(440, 48, 'data name', 10.5) + text(440, 120, 'Data flow', 11, italic=True)
    b += store(545, 45, 150, 'D1', 'Data store') + text(620, 120, 'Data store (file)', 11, italic=True)
    return svg(720, 145, b)

def usecase():
    b = f'<rect x="170" y="15" width="400" height="425" rx="6" fill="#fff" stroke="#111" stroke-width="1.4"/>'
    b += text(370, 35, 'Library Management System', 12.5, bold=True)
    U = {'search': (270, 75, 'Search book'), 'issue': (270, 155, 'Issue book'), 'ret': (270, 235, 'Return book'),
         'fine': (270, 330, 'Pay fine'), 'verify': (465, 110, 'Verify member'), 'add': (465, 300, 'Add / remove book'),
         'report': (465, 385, 'Generate report')}
    for k, (x, y, t) in U.items():
        b += ellipse(x, y, 82, 26, t, 11.5)
    b += actor(70, 190, 'Member') + actor(660, 290, 'Librarian')
    for k in ['search', 'issue', 'ret', 'fine']:
        x, y, _ = U[k]
        b += line([(88, 180), ell_edge(x, y, 82, 26, 88, 180)], arrow=False)
    for k in ['issue', 'ret', 'add', 'report']:
        x, y, _ = U[k]
        b += line([(642, 280), ell_edge(x, y, 82, 26, 642, 280)], arrow=False)
    b += line([ell_edge(270, 155, 82, 26, 465, 110), ell_edge(465, 110, 82, 26, 270, 155)], dash=True, open_head=True)
    b += lbl(380, 118, '«include»', 10)
    b += line([(270, 304), (270, 261)], dash=True, open_head=True)
    b += lbl(305, 283, '«extend»', 10)
    return svg(720, 455, b)

def classdiag():
    def cls(x, y, w, name, attrs, ops):
        h1, h2, h3 = 26, 18*len(attrs) + 8, 18*len(ops) + 8
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h1+h2+h3}" fill="#fff" stroke="#111" stroke-width="1.4"/>'
        s += f'<line x1="{x}" y1="{y+h1}" x2="{x+w}" y2="{y+h1}" stroke="#111"/><line x1="{x}" y1="{y+h1+h2}" x2="{x+w}" y2="{y+h1+h2}" stroke="#111"/>'
        s += text(x + w/2, y + 13, name, 12, bold=True)
        for i, a in enumerate(attrs): s += text(x + 8, y + h1 + 13 + 18*i, a, 10.5, 'start')
        for i, o in enumerate(ops): s += text(x + 8, y + h1 + h2 + 13 + 18*i, o, 10.5, 'start')
        return s
    b = cls(30, 20, 190, 'Member', ['- memberId: int', '- name: String'], ['+ borrow(b: Book)', '+ returnBook(b: Book)'])
    b += cls(500, 20, 190, 'Book', ['- isbn: String', '- title: String', '- available: bool'], ['+ issue()', '+ markReturned()'])
    b += cls(500, 290, 190, 'Library', ['- name: String'], ['+ addBook(b: Book)', '+ search(t: String)'])
    b += cls(10, 290, 150, 'Student', ['- rollNo: int'], ['+ maxBooks(): int'])
    b += cls(190, 290, 150, 'Faculty', ['- dept: String'], ['+ maxBooks(): int'])
    b += line([(220, 75), (500, 75)], arrow=False) + lbl(240, 63, '0..1', 10) + lbl(480, 63, '0..*', 10) + lbl(360, 63, 'borrows', 10.5)
    b += '<polygon points="595,290 589,278 595,266 601,278" fill="#111"/>'
    b += line([(595, 266), (595, 152)], arrow=False) + lbl(610, 170, '1..*', 10, 'start') + lbl(610, 255, '1', 10, 'start')
    b += '<polygon points="125,134 117,150 133,150" fill="#fff" stroke="#111" stroke-width="1.3"/>'
    b += line([(125, 150), (125, 250)], arrow=False) + line([(85, 250), (265, 250)], arrow=False)
    b += line([(85, 250), (85, 290)], arrow=False) + line([(265, 250), (265, 290)], arrow=False)
    b += text(360, 410, 'filled diamond = composition · hollow triangle = inheritance · plain line = association', 10.5, italic=True)
    return svg(720, 425, b)

def sequence():
    L = [('Member', 90), (':LibrarySystem', 300), (':Database', 510), (':Book', 650)]
    b = ''
    for n, x in L:
        b += box(x, 30, 120 if x < 600 else 90, 34, n, 11.5, r=0)
        b += f'<line x1="{x}" y1="47" x2="{x}" y2="420" stroke="#111" stroke-dasharray="5,4"/>'
    msgs = [(90, 300, 'issueBook(memberId, isbn)', False), (300, 510, 'checkMember(memberId)', False), (510, 300, 'valid', True),
            (300, 650, 'isAvailable()', False), (650, 300, 'true', True), (300, 650, 'issue()', False),
            (300, 510, 'saveIssue(record)', False), (300, 90, 'issue slip (due date)', True)]
    for i, (a, c, t, ret) in enumerate(msgs):
        y = 85 + i*42
        b += line([(a, y), (c + (-6 if c > a else 6), y)], dash=ret, open_head=ret) + lbl((a + c)/2, y - 10, t, 10.5)
    b += f'<rect x="294" y="80" width="12" height="310" fill="#eee" stroke="#111"/>'
    return svg(720, 430, b)

def spectrum(title_left, title_right, items, note):
    b = ''
    n = len(items)
    w = 640/n
    for i, (t, d) in enumerate(items):
        x = 40 + i*w
        g = int(245 - 140*i/(n-1))
        b += f'<rect x="{x}" y="40" width="{w-4}" height="54" rx="4" fill="rgb({g},{g},{g})" stroke="#111" stroke-width="1.2"/>'
        b += text(x + w/2 - 2, 67, t, 11.5, bold=True)
        b += text(x + w/2 - 2, 115, d, 9.5, italic=True)
    b += line([(40, 150), (680, 150)])
    b += text(40, 168, title_left, 11.5, 'start', bold=True) + text(680, 168, title_right, 11.5, 'end', bold=True)
    b += text(360, 20, note, 11, italic=True)
    return svg(720, 185, b)

def cohesion():
    return spectrum('Worst (low cohesion)', 'Best (high cohesion)',
        [('Coincidental', ['random', 'grouping']), ('Logical', ['same kind', 'of task']), ('Temporal', ['run at', 'same time']),
         ('Procedural', ['steps of one', 'procedure']), ('Communi-', ['same data']), ('Sequential', ['output of one', 'is next input']),
         ('Functional', ['one single', 'function'])], 'Cohesion: how strongly the parts INSIDE one module belong together')

def coupling():
    return spectrum('Best (loose coupling)', 'Worst (tight coupling)',
        [('Data', ['only needed', 'data items']), ('Stamp', ['whole data', 'structure']), ('Control', ['control flag', 'passed']),
         ('External', ['shared external', 'format/device']), ('Common', ['shared global', 'data']), ('Content', ['one changes', "other's code"])],
        'Coupling: how much one module depends on ANOTHER module')

def structure_chart():
    b = box(360, 40, 200, 44, 'Compute payroll', 12.5)
    kids = [(130, 'Get employee data'), (360, 'Calculate salary'), (590, 'Print payslip')]
    for x, t in kids:
        b += box(x, 180, 190, 44, t, 12)
        b += line([(360, 62), (x, 158)])
    b += box(270, 300, 160, 40, 'Compute tax', 11.5) + box(450, 300, 160, 40, 'Compute deductions', 11.5)
    b += line([(360, 202), (270, 280)]) + line([(360, 202), (450, 280)])
    def couple(x, y, t, flag=False, up=True):
        c = '#111' if flag else '#fff'
        dy = -1 if up else 1
        return (f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" stroke="#111"/>' + line([(x, y + 6*-dy), (x, y + 30*-dy)][::-1] if False else [(x, y - 6*dy), (x, y - 30*dy)]) + lbl(x + 8, y - 18*dy, t, 10, 'start'))
    b += couple(225, 110, 'emp record', up=False)
    b += couple(395, 110, 'basic pay')
    b += couple(520, 110, 'net pay', up=True)
    b += text(360, 375, 'Rectangle = module · arrow = call · open circle = data couple · filled circle = control flag', 10.5, italic=True)
    return svg(720, 390, b)

def bathtub():
    def axes(x0, y0, w, h, title):
        s = line([(x0, y0), (x0 + w, y0)]) + line([(x0, y0), (x0, y0 - h)])
        s += text(x0 + w/2, y0 + 16, 'Time', 11) + f'<text x="{x0-12}" y="{y0-h/2}" font-size="11" transform="rotate(-90 {x0-12} {y0-h/2})" text-anchor="middle">Failure rate</text>'
        s += text(x0 + w/2, y0 - h - 8, title, 12, bold=True)
        return s
    b = axes(40, 250, 300, 200, '(a) Hardware: bathtub curve')
    pts = []
    for i in range(0, 101):
        t = i/100
        y = 60*math.exp(-t*14) + 25 + (140*((t - 0.72)/0.28)**2 if t > 0.72 else 0)
        pts.append((round(45 + 290*t, 1), round(245 - min(y, 190), 1)))
    b += line(pts, arrow=False)
    b += lbl(80, 120, ['Burn-in'], 10) + lbl(190, 205, 'Useful life', 10) + lbl(300, 120, 'Wear-out', 10)
    b += axes(400, 250, 300, 200, '(b) Software failure curve')
    ideal = [(405 + 290*i/100, 245 - (60*math.exp(-i/100*14) + 22)) for i in range(101)]
    b += line([(round(x, 1), round(y, 1)) for x, y in ideal], arrow=False, dash=True)
    actual = []
    base = 30
    for i in range(101):
        t = i/100
        y = 60*math.exp(-t*14) + 22 + 30*t
        for c in (0.35, 0.6, 0.85):
            if c <= t < c + 0.06: y += 45*(1 - (t - c)/0.06)
        actual.append((round(405 + 290*t, 1), round(245 - y, 1)))
    b += line(actual, arrow=False)
    b += lbl(545, 160, 'spikes = side effects of changes', 10) + lbl(600, 235, 'idealized (dashed)', 10) + lbl(470, 120, 'actual', 10)
    b += text(360, 285, 'Software does not wear out; it deteriorates because of changes made during maintenance.', 11, italic=True)
    return svg(720, 300, b)

def cmm():
    lv = [('1 Initial', 'ad hoc, chaotic, heroics'), ('2 Repeatable', 'basic project management'),
          ('3 Defined', 'standard documented process'), ('4 Managed', 'process measured (metrics)'),
          ('5 Optimizing', 'continuous process improvement')]
    b = ''
    for i, (n, d) in enumerate(lv):
        x, y = 30 + i*125, 330 - i*65
        b += f'<rect x="{x}" y="{y}" width="{720-x-20}" height="60" fill="rgb({250-i*18},{250-i*18},{250-i*18})" stroke="#111" stroke-width="1.3"/>'
        b += text(x + 10, y + 20, n, 12.5, 'start', bold=True) + text(x + 10, y + 42, d, 10.5, 'start', italic=True)
    for i in range(4):
        x, y = 30 + i*125 + 90, 330 - i*65
        b += arrow(x, y, x + 30, y - 20)
    return svg(720, 400, b)

# ---------------- Unit 4 ----------------
def blackwhite():
    b = text(180, 20, 'Black box testing', 12.5, bold=True) + text(540, 20, 'White box testing', 12.5, bold=True)
    b += arrow(30, 90, 100, 90) + lbl(65, 78, 'input', 10.5)
    b += f'<rect x="100" y="50" width="160" height="80" fill="#222" stroke="#111"/>' + text(180, 90, 'program', 12) .replace('<text', '<text fill="#fff"')
    b += arrow(260, 90, 330, 90) + lbl(295, 78, 'output', 10.5)
    b += text(180, 155, ['Tests the specification;', 'internals are hidden'], 10.5, italic=True)
    b += arrow(390, 90, 450, 90)
    b += f'<rect x="450" y="40" width="180" height="100" fill="#fff" stroke="#111" stroke-width="1.4"/>'
    for (x, y) in [(500, 65), (580, 65), (540, 110)]:
        b += f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="#111"/>'
    b += line([(509, 65), (571, 65)]) + line([(505, 73), (535, 102)]) + line([(575, 73), (545, 102)])
    b += arrow(630, 90, 690, 90)
    b += text(540, 165, ['Tests the code structure:', 'paths, branches, statements'], 10.5, italic=True)
    return svg(720, 190, b)

def bva():
    b = line([(40, 80), (680, 80)], arrow=False)
    pts = [(160, 'min'), (215, 'min+'), (360, 'nom'), (505, 'max-'), (560, 'max')]
    for x, t in pts:
        b += f'<circle cx="{x}" cy="80" r="6" fill="#111"/>' + text(x, 105, t, 11.5, bold=True)
    for x, t in [(110, 'min-'), (610, 'max+')]:
        b += f'<circle cx="{x}" cy="80" r="6" fill="#fff" stroke="#111" stroke-width="1.5"/>' + text(x, 105, t, 11.5)
    b += f'<line x1="160" y1="55" x2="160" y2="70" stroke="#111"/><line x1="560" y1="55" x2="560" y2="70" stroke="#111"/>'
    b += line([(160, 55), (560, 55)], both=True) + lbl(360, 50, 'valid range', 10.5)
    b += text(360, 140, 'BVA: 4n + 1 test cases (filled dots).  Robustness testing adds min- and max+: 6n + 1.', 11, italic=True)
    b += f'<rect x="40" y="170" width="120" height="40" fill="#eee" stroke="#111"/>' + text(100, 190, 'invalid (< min)', 10.5)
    b += f'<rect x="160" y="170" width="400" height="40" fill="#fff" stroke="#111"/>' + text(360, 190, 'valid class (min to max)', 11)
    b += f'<rect x="560" y="170" width="120" height="40" fill="#eee" stroke="#111"/>' + text(620, 190, 'invalid (> max)', 10.5)
    b += text(360, 230, 'Equivalence partitioning: one test case from each class', 11, italic=True)
    return svg(720, 245, b)

def cause_effect():
    def node(x, y, t):
        return f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="#111" stroke-width="1.3"/>' + text(x, y, t, 11)
    b = ''
    b += node(40, 60, 'c1') + node(140, 60, 'e1') + line([(55, 60), (125, 60)], arrow=False) + text(90, 110, 'Identity', 11.5, bold=True)
    b += node(210, 60, 'c1') + node(310, 60, 'e1') + line([(225, 60), (295, 60)], arrow=False) + lbl(260, 50, '~', 13) + text(260, 110, 'NOT', 11.5, bold=True)
    b += node(390, 30, 'c1') + node(390, 90, 'c2') + node(490, 60, 'e1')
    b += line([(404, 35), (476, 58)], arrow=False) + line([(404, 85), (476, 62)], arrow=False)
    b += f'<path d="M 450 47 Q 458 60 450 73" fill="none" stroke="#111"/>' + lbl(462, 60, 'V', 11) + text(440, 125, 'OR', 11.5, bold=True)
    b += node(560, 30, 'c1') + node(560, 90, 'c2') + node(660, 60, 'e1')
    b += line([(574, 35), (646, 58)], arrow=False) + line([(574, 85), (646, 62)], arrow=False)
    b += f'<path d="M 620 47 Q 628 60 620 73" fill="none" stroke="#111"/>' + lbl(632, 60, '∧', 11) + text(610, 125, 'AND', 11.5, bold=True)
    b += text(360, 160, 'Causes (inputs) on the left, effects (outputs) on the right; the graph is then converted into a decision table.', 10.5, italic=True)
    return svg(720, 175, b)

def cfg_notation():
    def n(x, y): return f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="#111" stroke-width="1.3"/>'
    b = ''
    b += n(60, 40) + n(60, 110) + line([(60, 49), (60, 101)]) + text(60, 175, 'Sequence', 11.5, bold=True)
    b += n(180, 40) + n(150, 90) + n(210, 90) + n(180, 140) + line([(174, 47), (155, 82)]) + line([(186, 47), (205, 82)]) + line([(155, 98), (174, 133)]) + line([(205, 98), (186, 133)])
    b += text(180, 175, 'If-then-else', 11.5, bold=True)
    b += n(310, 40) + n(310, 100) + n(350, 140) + line([(310, 49), (310, 91)]) + line([(302, 96), (280, 70), (302, 44)]) if False else ''
    b += n(310, 40) + n(310, 100) + line([(310, 49), (310, 91)]) + line([(301, 100), (275, 100), (275, 40), (301, 40)]) + n(360, 70) + line([(318, 45), (352, 64)])
    b += text(315, 175, 'While', 11.5, bold=True)
    b += n(450, 40) + n(450, 100) + n(450, 140) + line([(450, 49), (450, 91)]) + line([(459, 100), (485, 100), (485, 40), (459, 40)]) + line([(450, 109), (450, 131)])
    b += text(450, 175, 'Do-while / repeat', 11.5, bold=True)
    b += n(610, 30) + n(560, 85) + n(610, 85) + n(660, 85) + n(610, 140)
    for x in (560, 610, 660):
        b += line([(610 + (x-610)*0.2, 39), (x, 76)]) + line([(x, 94), (610 + (x-610)*0.2, 131)])
    b += text(610, 175, 'Case / switch', 11.5, bold=True)
    return svg(720, 190, b)

def cfg_example():
    code = ['1  read a, b, c', '2  if (a > b)', '3     if (a > c)', '4        max = a', '      else', '5        max = c',
            '   else', '6     if (b > c)', '7        max = b', '      else', '8        max = c', '9  print max']
    b = f'<rect x="20" y="20" width="230" height="{len(code)*22+14}" fill="#f6f5f1" stroke="#ccc"/>'
    for i, c in enumerate(code):
        b += f'<text x="30" y="{42+i*22}" font-size="12" font-family="Consolas,monospace" xml:space="preserve">{H.escape(c)}</text>'
    P = {1: (470, 35), 2: (470, 100), 3: (380, 170), 6: (560, 170), 4: (330, 245), 5: (420, 245), 7: (520, 245), 8: (610, 245), 9: (470, 320)}
    for k, (x, y) in P.items():
        b += f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="#111" stroke-width="1.4"/>' + text(x, y, str(k), 12, bold=True)
    E = [(1, 2), (2, 3), (2, 6), (3, 4), (3, 5), (6, 7), (6, 8), (4, 9), (5, 9), (7, 9), (8, 9)]
    for a, c in E:
        (x1, y1), (x2, y2) = P[a], P[c]
        d = math.hypot(x2-x1, y2-y1)
        b += line([(round(x1 + 15*(x2-x1)/d, 1), round(y1 + 15*(y2-y1)/d, 1)), (round(x2 - 15*(x2-x1)/d, 1), round(y2 - 15*(y2-y1)/d, 1))])
    b += text(470, 370, 'N = 9 nodes, E = 11 edges, P = 3 predicate nodes (2, 3, 6)', 11.5)
    b += text(470, 392, 'V(G) = E - N + 2 = 11 - 9 + 2 = 4', 12, bold=True)
    b += text(470, 412, 'V(G) = P + 1 = 3 + 1 = 4   ·   regions = 4', 11.5)
    b += text(470, 436, 'Independent paths: 1-2-3-4-9, 1-2-3-5-9, 1-2-6-7-9, 1-2-6-8-9', 11, italic=True)
    return svg(720, 450, b)

def test_levels():
    rows = [('Acceptance testing', 'customer / users', 'Does it meet the user needs? (alpha, beta)'),
            ('System testing', 'independent test team', 'Whole system vs SRS: functional, performance, stress'),
            ('Integration testing', 'developers', 'Interfaces between modules (top-down, bottom-up)'),
            ('Unit testing', 'developer', 'Each module alone, with stubs and drivers')]
    b = ''
    for i, (t, who, what) in enumerate(rows):
        y = 30 + i*70
        w = 220 + i*90
        b += f'<polygon points="{240-w/2},{y+60} {240+w/2},{y+60} {240+w/2-45},{y} {240-w/2+45},{y}" fill="rgb({245-i*15},{245-i*15},{245-i*15})" stroke="#111" stroke-width="1.3"/>' if False else ''
        b += box(150, y + 30, 230, 50, [t, f'({who})'], 11.5)
        b += text(285, y + 30, what, 10.5, 'start', italic=True)
        if i < 3: b += arrow(150, y + 115, 150, y + 57)
    b += text(560, 310, 'Testing goes bottom-up: unit first, acceptance last', 11, italic=True)
    return svg(720, 320, b)

def integration():
    b = ''
    T = {'M1': (360, 40), 'M2': (210, 120), 'M3': (510, 120), 'M4': (130, 200), 'M5': (290, 200), 'M6': (440, 200), 'M7': (580, 200)}
    for k, (x, y) in T.items():
        b += box(x, y, 80, 36, k, 12)
    for a, c in [('M1', 'M2'), ('M1', 'M3'), ('M2', 'M4'), ('M2', 'M5'), ('M3', 'M6'), ('M3', 'M7')]:
        (x1, y1), (x2, y2) = T[a], T[c]
        b += line([(x1, y1 + 18), (x2, y2 - 18)])
    b += text(360, 255, 'Top-down: test M1 first; missing lower modules are replaced by STUBS (dummy called modules).', 11, italic=True)
    b += text(360, 275, 'Bottom-up: test M4 to M7 first; missing upper modules are replaced by DRIVERS (dummy callers).', 11, italic=True)
    b += text(360, 295, 'Big-bang: all at once. Sandwich: top-down and bottom-up together.', 11, italic=True)
    b += text(680, 40, 'top', 11, 'end') + text(680, 200, 'bottom', 11, 'end')
    b += line([(690, 190), (690, 50)], dash=True)
    return svg(720, 310, b)

def debugging():
    b = box(100, 50, 150, 40, 'Test cases', 12) + box(330, 50, 150, 40, 'Execution', 12) + box(560, 50, 150, 40, 'Results', 12)
    b += arrow(175, 50, 255, 50) + arrow(405, 50, 485, 50)
    b += box(560, 150, 170, 40, 'Suspected causes', 12) + arrow(560, 70, 560, 130)
    b += box(560, 250, 170, 40, 'Identified causes', 12) + arrow(560, 170, 560, 230)
    b += box(330, 250, 150, 40, 'Corrections', 12) + arrow(475, 250, 405, 250)
    b += box(100, 250, 170, 40, 'Regression tests', 12) + arrow(255, 250, 185, 250)
    b += line([(100, 230), (100, 70)]) + lbl(100, 150, 'additional tests', 10)
    b += line([(645, 250), (680, 250), (680, 150), (645, 150)], dash=True) + lbl(690, 200, 'more', 10, 'start') if False else ''
    b += text(560, 200, 'debugging', 11, italic=True, anchor='start') if False else ''
    b += f'<rect x="460" y="120" width="200" height="160" rx="10" fill="none" stroke="#111" stroke-dasharray="6,4"/>' + lbl(640, 105, 'Debugging', 11)
    return svg(720, 290, b)

# ---------------- Unit 5 ----------------
def maint_pie():
    parts = [('Perfective 50%', 50, '#ddd'), ('Adaptive 25%', 25, '#bbb'), ('Corrective 21%', 21, '#fff'), ('Preventive 4%', 4, '#888')]
    cx, cy, r = 220, 175, 120
    b, a0 = '', -90
    for t, p, c in parts:
        a1 = a0 + 360*p/100
        x0, y0 = cx + r*math.cos(math.radians(a0)), cy + r*math.sin(math.radians(a0))
        x1, y1 = cx + r*math.cos(math.radians(a1)), cy + r*math.sin(math.radians(a1))
        large = 1 if p > 50 else 0
        b += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f} z" fill="{c}" stroke="#111" stroke-width="1.3"/>'
        am = math.radians((a0 + a1)/2)
        rr = r*0.62 if p > 10 else r + 35
        b += lbl(round(cx + rr*math.cos(am), 1), round(cy + rr*math.sin(am), 1), t, 11)
        a0 = a1
    b += text(420, 70, 'Corrective: fix bugs found in use', 11.5, 'start')
    b += text(420, 110, 'Adaptive: new OS, hardware, laws', 11.5, 'start')
    b += text(420, 150, 'Perfective: new features, speed', 11.5, 'start')
    b += text(420, 190, 'Preventive: improve maintainability', 11.5, 'start')
    b += text(420, 230, '(Lientz and Swanson)', 11, 'start', italic=True)
    return svg(720, 320, b)

def maint_process():
    top = [['Problem', 'identification'], 'Analysis', 'Design', 'Implementation']
    bot = ['System test', 'Acceptance test', 'Delivery']
    b = ''
    for i, t in enumerate(top):
        b += box(90 + i*180, 50, 150, 46, t, 11.5)
        if i: b += arrow(90 + (i-1)*180 + 75, 50, 90 + i*180 - 75, 50)
    for i, t in enumerate(bot):
        b += box(180 + i*180, 160, 150, 46, t, 11.5)
        if i: b += arrow(180 + (i-1)*180 + 75, 160, 180 + i*180 - 75, 160)
    b += line([(630, 73), (630, 110), (180, 110), (180, 137)])
    b += text(360, 215, 'IEEE maintenance process: each modification request (MR) goes through these phases', 10.5, italic=True)
    return svg(720, 230, b)

def iter_enh():
    b = box(360, 40, 300, 44, 'Analyse the existing system', 12)
    b += box(560, 140, 260, 50, ['Characterise proposed', 'modifications'], 12)
    b += box(160, 140, 260, 50, ['Redesign the current version', 'and implement'], 12)
    b += line([(510, 40), (560, 40), (560, 115)])
    b += line([(430, 140), (290, 140)])
    b += line([(160, 115), (160, 40), (210, 40)])
    b += text(360, 210, 'Documents (requirements, design, code, tests) are updated in every cycle.', 11, italic=True)
    return svg(720, 225, b)

def reuse():
    items = ['Requirements', 'Design', 'Source code', 'Test data']
    b = text(110, 22, 'Old system', 12.5, bold=True) + text(610, 22, 'New system', 12.5, bold=True)
    for i, t in enumerate(items):
        y = 60 + i*65
        b += box(110, y, 150, 40, t, 11.5) + box(610, y, 150, 40, t, 11.5)
        b += arrow(185, y, 300, 155 + (i - 1.5)*18) + arrow(420, 155 + (i - 1.5)*18, 535, y)
    b += box(360, 155, 120, 110, ['Component', 'library'], 12.5, r=0, bold=True)
    b += text(360, 315, 'Analyse old system, extract reusable parts, adapt them, integrate into the new system', 11, italic=True)
    return svg(720, 330, b)

def boehm_m():
    return svg(720, 330, cycle(360, 165, 250, ['Management decisions', 'Approved changes', 'Change implementation',
        'New version', 'Evaluation', 'Proposed changes'], w=170, Ry=125) + text(360, 165, ["Boehm's model", '(closed loop)'], 12, italic=True))

def taute():
    return svg(720, 380, cycle(360, 190, 270, ['Change request', 'Estimate', 'Schedule', 'Programming', 'Test',
        'Documentation', 'Release', 'Operation'], w=130, Ry=150) + text(360, 190, ['Taute', 'maintenance', 'model'], 12, italic=True))

def reengineering():
    lv = [('Requirements', 60), ('Design', 160), ('Implementation', 260)]
    b = ''
    for x0 in (160, 560):
        for t, y in lv:
            b += box(x0, y, 170, 44, t, 12)
    b += text(160, 20, 'Existing system', 12, bold=True) + text(560, 20, 'Target system', 12, bold=True)
    b += line([(75, 260), (40, 260), (40, 60), (75, 60)])
    b += f'<text x="26" y="160" font-size="10.5" transform="rotate(-90 26 160)" text-anchor="middle">reverse engineering</text>'
    b += line([(645, 60), (680, 60), (680, 260), (645, 260)])
    b += f'<text x="696" y="160" font-size="10.5" transform="rotate(90 696 160)" text-anchor="middle">forward engineering</text>'
    b += line([(245, 60), (475, 60)]) + lbl(360, 48, 'alteration', 10)
    b += line([(245, 160), (475, 160)]) + lbl(360, 148, 'redesign', 10)
    b += line([(245, 260), (475, 260)]) + lbl(360, 248, 'restructuring (same level)', 10)
    b += text(360, 310, 'Re-engineering = reverse engineering + alteration + forward engineering', 11.5, bold=True)
    return svg(720, 325, b)

def scm():
    b = vflow(170, [35, 100, 165], ['Change request', 'Change Control Board evaluates', 'Approved?'], 240, 40, 11.5)
    b += box(470, 165, 150, 40, 'Rejected: inform user', 11) + arrow(290, 165, 395, 165) + lbl(340, 153, 'no', 10)
    b += vflow(170, [235, 300, 365, 430], ['Check out configuration item', 'Make the change', 'Review / audit', 'Check in: new baseline version'], 240, 40, 11.5)
    b += arrow(170, 185, 170, 215) + lbl(182, 200, 'yes', 10, 'start')
    b += text(530, 300, ['Version control keeps every', 'version (1.0, 1.1, 2.0...) and', 'its history; status accounting', 'records what changed and why.'], 11, italic=True)
    return svg(720, 460, b)

SECTIONS = [
  ('Unit 1: Life cycle models', [
    ('Build and fix model', build_fix, 'No requirements or design: code is written and fixed until the client is happy. Only for tiny programs.'),
    ('Classical waterfall model', lambda: waterfall(False), 'Strict sequence; each phase finishes before the next starts; no going back.'),
    ('Iterative waterfall model', lambda: waterfall(True), 'Same phases plus feedback paths, so errors are fixed in the phase that caused them.'),
    ('Prototype model', prototype, 'Build a quick throwaway prototype to clear up unclear requirements, then build the real system.'),
    ('Iterative enhancement (incremental) model', incremental, 'Requirements and architecture once; then the product is delivered in builds.'),
    ('Evolutionary model', evolutionary, 'Specification, development and validation run together; each version evolves from the last.'),
    ('Spiral model (Boehm)', old.spiral, 'Risk-driven; each loop passes the four quadrants; radius = cumulative cost.'),
    ('V model', vmodel, 'Each development phase on the left has a matching test phase on the right.'),
    ('RAD model', rad, 'Rapid application development: 4 phases, reuse and CASE tools, 60 to 90 days.')]),
  ('Unit 2: Requirements, COCOMO and risk', [
    ('Requirement engineering process', req_process, 'The output of requirement engineering is the SRS.'),
    ('Basic COCOMO: effort vs size for the three modes', cocomo, 'Embedded projects need the most effort for the same size.'),
    ('Risk management activities (Boehm)', risk, 'Assessment finds and ranks risks; control plans for, resolves and monitors them.')]),
  ('Unit 3: Analysis, design and reliability', [
    ('DFD symbols', dfd_symbols, 'Four symbols only. Processes are numbered; flows are labelled with the data name.'),
    ('DFD level 0 (context diagram): Library system', old.dfd0, 'Whole system as one bubble with its external entities.'),
    ('DFD level 1: Library system', old.dfd1, 'The level-0 bubble exploded into processes and data stores; flows balance with level 0.'),
    ('Use case diagram: Library system', usecase, 'Actors outside the system boundary; «include» is always done, «extend» is optional.'),
    ('Activity diagram: Online examination system', old.activity, 'Start node, actions, decisions with guards, end node.'),
    ('Class diagram: Library system', classdiag, 'Class box = name, attributes, operations. Shows associations, multiplicity, inheritance.'),
    ('Sequence diagram: Issue a book', sequence, 'Objects across the top, lifelines down, messages in time order (dashed = return).'),
    ('Cohesion scale', cohesion, 'Aim for functional cohesion.'),
    ('Coupling scale', coupling, 'Aim for data coupling. Good design = high cohesion + low coupling.'),
    ('Structure chart (function-oriented design)', structure_chart, 'Shows the module hierarchy and the data passed between modules.'),
    ('Failure curves: hardware vs software', bathtub, 'Why software reliability differs from hardware reliability.'),
    ('SEI-CMM: five maturity levels', cmm, 'An organisation climbs one level at a time.')]),
  ('Unit 4: Software testing', [
    ('Black box vs white box testing', blackwhite, 'Black box = functional testing; white box = structural testing.'),
    ('Boundary value analysis and equivalence classes', bva, 'Errors cluster at the boundaries of the input range.'),
    ('Cause-effect graph notation', cause_effect, 'Basic symbols used to link causes to effects.'),
    ('Control flow graph notation', cfg_notation, 'Nodes = statements or blocks; edges = flow of control.'),
    ('Control flow graph and cyclomatic complexity (worked example)', cfg_example, 'Largest of three numbers: all three formulas give V(G) = 4.'),
    ('Levels of testing', test_levels, 'Each level tests a bigger piece of the system.'),
    ('Integration testing: stubs and drivers', integration, 'Module call hierarchy used in top-down and bottom-up integration.'),
    ('The debugging process', debugging, 'Test results lead to suspected causes, then corrections and regression tests.')]),
  ('Unit 5: Maintenance, re-engineering and SCM', [
    ('Types of maintenance (share of effort)', maint_pie, 'About 75% of maintenance is not bug fixing.'),
    ('Maintenance process (IEEE)', maint_process, 'The phases a modification request goes through.'),
    ('Quick-fix model', old.quickfix, 'Patch fast, little analysis; the code and documents decay over time.'),
    ('Iterative enhancement model', iter_enh, 'Three-stage cycle; documentation is updated every time.'),
    ('Reuse-oriented model', reuse, 'Build the new version from reusable parts of the old system.'),
    ("Boehm's maintenance model", boehm_m, 'Maintenance as a closed loop driven by management decisions.'),
    ('Taute maintenance model', taute, 'Eight phases repeated for every change request.'),
    ('Reverse engineering process', old.reverse, 'Recover the design and specification from existing code.'),
    ('Re-engineering (forward vs reverse engineering)', reengineering, 'Abstraction levels: reverse goes up, forward goes down.'),
    ('Software configuration management: change control', scm, 'How a change request becomes a new baseline version.')]),
]

CSS = """@page { size: A4; margin: 13mm 14mm 14mm 14mm; }
body { font-family: Arial, Helvetica, sans-serif; color: #1d1d1f; font-size: 10.5pt; }
h1 { font-family: Georgia, serif; font-weight: 500; font-size: 24pt; margin: 0 0 4px; }
h2 { font-family: Georgia, serif; font-weight: 500; font-size: 16pt; border-bottom: 1.5px solid #e0d9cc; padding-bottom: 3px;
     margin: 0 0 8px; page-break-before: always; }
.fig { page-break-inside: avoid; margin: 10px 0 18px; }
.fig h3 { font-size: 12pt; margin: 0 0 4px; }
.fig p { margin: 3px 0 0; color: #444; font-style: italic; font-size: 10pt; }
.fig svg { max-height: 118mm; }
ol { columns: 2; font-size: 10pt; line-height: 1.5; }
"""

def build():
    parts, n, toc = [], 0, []
    for sec, figs in SECTIONS:
        parts.append(f'<h2>{H.escape(sec)}</h2>')
        for title, fn, cap in figs:
            n += 1
            toc.append(f'<li>{H.escape(title)}</li>')
            parts.append(f'<div class="fig"><h3>{n}. {H.escape(title)}</h3>{fn()}<p>{H.escape(cap)}</p></div>')
    head = ('<h1>Software Engineering: All Diagrams</h1><p>Every diagram from the five units, drawn the way you would draw it in the exam. '
            'Copy the shapes and labels; the line under each figure is the one sentence to write with it.</p>'
            f'<ol>{"".join(toc)}</ol>')
    html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{head}{"".join(parts)}</body></html>'
    out = ROOT / 'All Diagrams.html'
    out.write_text(html, encoding='utf-8')
    return out, n

if __name__ == '__main__':
    out, n = build()
    print(out, n)
