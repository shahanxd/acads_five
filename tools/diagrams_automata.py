"""Draw Automata Theory diagrams into 'Automata Theory/Endsem RUN/md/images'."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from diagrams import *

OUT = pathlib.Path(__file__).resolve().parent.parent / 'Automata Theory' / 'Endsem RUN' / 'md' / 'images'
R = 22


def state(x, y, name, final=False, start=False, r=R, sub=None, size=13):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#111" stroke-width="1.4"/>'
    if final:
        s += f'<circle cx="{x}" cy="{y}" r="{r-4}" fill="none" stroke="#111" stroke-width="1.2"/>'
    s += text(x, y, name, size)
    if start:
        s += line([(x - r - 34, y), (x - r - 1, y)]) + text(x - r - 40, y, 'start', 10, anchor='end', italic=True)
    if sub:
        s += text(x, y + r + 13, sub, 10.5, italic=True)
    return s


def arc(p, q, label, bend=0, r=R, side=-1, lsize=11, r2=None):
    """Edge from state p to state q (straight if bend == 0, else quadratic curve)."""
    (x1, y1), (x2, y2) = p, q
    r2 = r if r2 is None else r2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    cx, cy = (x1 + x2) / 2 + nx * bend, (y1 + y2) / 2 + ny * bend
    s = edge(x1, y1, cx, cy, r)
    e = edge(x2, y2, cx, cy, r2)
    out = (f'<path d="M{s[0]},{s[1]} Q{cx},{cy} {e[0]},{e[1]}" fill="none" stroke="#111" '
           f'stroke-width="1.3" marker-end="url(#ar)"/>')
    mx, my = 0.25 * s[0] + 0.5 * cx + 0.25 * e[0], 0.25 * s[1] + 0.5 * cy + 0.25 * e[1]
    sg = (1 if bend > 0 else -1) if bend else side
    nlines = len(label) if isinstance(label, list) else 1
    lines_ = label if isinstance(label, list) else [label]
    tw = max(len(t) for t in lines_) * lsize * 0.55
    th = nlines * lsize * 1.2
    off = 7 + abs(nx) * tw / 2 + abs(ny) * th / 2
    out += lbl(mx + nx * off * sg, my + ny * off * sg, label, lsize)
    return out


def loop(x, y, label, ang=-90, r=R, lsize=11):
    a = math.radians(ang)
    sp = math.radians(26)
    p1 = (x + r * math.cos(a - sp), y + r * math.sin(a - sp))
    p2 = (x + r * math.cos(a + sp), y + r * math.sin(a + sp))
    c1 = (x + (r + 42) * math.cos(a - sp * 1.9), y + (r + 42) * math.sin(a - sp * 1.9))
    c2 = (x + (r + 42) * math.cos(a + sp * 1.9), y + (r + 42) * math.sin(a + sp * 1.9))
    out = (f'<path d="M{p1[0]:.1f},{p1[1]:.1f} C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} '
           f'{p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="#111" stroke-width="1.3" marker-end="url(#ar)"/>')
    nlines = len(label) if isinstance(label, list) else 1
    th = nlines * lsize * 1.2
    d = r + 36 + abs(math.sin(a)) * th / 2
    lx, ly = x + d * math.cos(a), y + d * math.sin(a)
    anchor = 'middle'
    if abs(math.cos(a)) > 0.7:
        anchor = 'start' if math.cos(a) > 0 else 'end'
        lx = x + (r + 40) * math.cos(a)
    out += text(lx, ly, label, lsize, anchor=anchor, label=True)
    return out


def rrect(x, y, w, h, fill='#fff', dash=False, r=10):
    da = ' stroke-dasharray="6,4"' if dash else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="#111" '
            f'stroke-width="1.3"{da}/>')


# ---------------- diagrams ----------------

def chomsky():
    b = ''
    boxes = [
        (10, 10, 700, 300, '#f4f4f4', 'Type 0: Recursively enumerable', 'Turing machine (infinite read/write tape)', 'e.g. A_TM, HALT'),
        (40, 70, 640, 230, '#e9e9e9', 'Type 1: Context-sensitive', 'Linear bounded automaton (tape = input length)', 'e.g. aⁿbⁿcⁿ'),
        (70, 130, 580, 160, '#dedede', 'Type 2: Context-free', 'Pushdown automaton (FA + stack)', 'e.g. aⁿbⁿ, brackets, wwᴿ'),
        (100, 190, 520, 90, '#d2d2d2', 'Type 3: Regular', 'Finite automaton (states only)', 'e.g. (a+b)*1, even 0s'),
    ]
    for x, y, w, h, f, t1, t2, t3 in boxes:
        b += rrect(x, y, w, h, f)
        b += text(x + 14, y + 18, t1, 13, anchor='start', bold=True)
        b += text(x + 14, y + 36, t2, 11.5, anchor='start')
        b += text(x + w - 14, y + 18, t3, 11, anchor='end', italic=True)
    b += text(360, 268, 'each box is strictly inside the next: more memory, more languages', 11, italic=True)
    return svg(720, 320, b)


def dfa_ends1():
    p, q = (110, 90), (290, 90)
    b = state(*p, 'q0', start=True) + state(*q, 'q1', final=True)
    b += arc(p, q, '1', bend=-22) + arc(q, p, '0', bend=-22)
    b += loop(*p, '0') + loop(*q, '1')
    return svg(380, 150, b)


def dfa_contains01():
    p, q, r = (110, 100), (270, 100), (430, 100)
    b = state(*p, 'q0', start=True) + state(*q, 'q1') + state(*r, 'q2', final=True)
    b += arc(p, q, '0') + arc(q, r, '1')
    b += loop(*p, '1') + loop(*q, '0') + loop(*r, '0, 1')
    b += text(110, 150, 'nothing useful yet', 10, italic=True)
    b += text(270, 150, 'just saw a 0', 10, italic=True)
    b += text(430, 150, 'seen 01: stay', 10, italic=True)
    return svg(520, 165, b)


def nfa_2025():
    p, q, r = (110, 110), (280, 110), (450, 110)
    b = state(*p, 'q0', start=True) + state(*q, 'q1') + state(*r, 'q2', final=True)
    b += arc(p, q, '0') + arc(q, r, '1', bend=-20) + arc(r, q, '0', bend=-20)
    b += loop(*p, '0, 1') + loop(*r, '0')
    return svg(530, 175, b)


def dfa_2025():
    A, B, C, D = (100, 120), (260, 120), (420, 120), (580, 120)
    b = state(*A, 'A', start=True, sub='{q0}') + state(*B, 'B', sub='{q0,q1}')
    b += state(*C, 'C', final=True, sub='{q0,q2}') + state(*D, 'D', final=True, sub='{q0,q1,q2}')
    b += loop(*A, '1') + arc(A, B, '0', side=-1) + loop(*B, '0') + arc(B, C, '1', side=-1)
    b += arc(C, D, '0', bend=-20) + arc(D, C, '1', bend=-20) + loop(*D, '0')
    b += arc(C, A, '1', bend=-95)
    return svg(660, 250, b)


def min_dfa_2025():
    A, CE, F, B, D = (110, 90), (330, 90), (550, 90), (110, 250), (330, 250)
    b = state(*A, 'A', start=True) + state(*CE, 'CE', final=True) + state(*F, 'F', sub='trap')
    b += state(*B, 'B') + state(*D, 'D')
    b += arc(A, CE, '1') + arc(CE, F, '1')
    b += arc(A, B, '0', bend=28) + arc(B, A, '0', bend=28)
    b += arc(B, D, '1') + arc(D, CE, '0', side=-1) + arc(D, F, '1', side=-1)
    b += loop(*CE, '0') + loop(*F, '0, 1')
    return svg(640, 300, b)


def moore_mod3():
    a, b_, c = (110, 170), (290, 170), (200, 50)
    b = state(*a, 'q0/0', start=True, r=26, size=12) + state(*b_, 'q1/1', r=26, size=12) + state(*c, 'q2/2', r=26, size=12)
    b += arc(a, b_, '1', r=26) + arc(b_, c, '1', r=26) + arc(c, a, '1', r=26)
    b += loop(*a, '0', ang=150, r=26) + loop(*b_, '0', ang=30, r=26) + loop(*c, '0', ang=-90, r=26)
    b += text(200, 225, 'output = number of 1s read so far, mod 3', 10.5, italic=True)
    return svg(400, 240, b)


def pumping():
    s0, q, f = (90, 120), (290, 120), (490, 120)
    b = state(*s0, 'q₀', start=True) + state(*q, 'q') + state(*f, 'end', final=True, size=11)
    b += arc(s0, q, 'x') + arc(q, f, 'z')
    b += loop(*q, 'y (the loop)')
    b += text(290, 175, 'q repeats within the first p symbols (pigeonhole)', 10.5, italic=True)
    b += text(290, 193, 'so x yⁱ z ends in the same place for every i = 0, 1, 2, ...', 10.5, italic=True)
    return svg(560, 205, b)


def tree(nodes, edges, w, h):
    b = ''
    for (a, c) in edges:
        x1, y1, _ = nodes[a]
        x2, y2, _ = nodes[c]
        b += f'<line x1="{x1}" y1="{y1+8}" x2="{x2}" y2="{y2-10}" stroke="#111" stroke-width="1.1"/>'
    for k, (x, y, t) in nodes.items():
        leaf = t[0].islower() and t not in ('id',) or t in ('id', '+', '*')
        b += text(x, y, t, 12.5, bold=not leaf, italic=leaf)
    return b


def parse_tree():
    n = {
        'S': (300, 20, 'S'), 'NP': (150, 70, 'NP'), 'VP': (420, 70, 'VP'),
        'D1': (100, 120, 'Det'), 'N1': (200, 120, 'N'), 'V': (340, 120, 'V'), 'NP2': (500, 120, 'NP'),
        'the1': (100, 170, 'the'), 'man': (200, 170, 'man'), 'saw': (340, 170, 'saw'),
        'D2': (450, 170, 'Det'), 'N2': (550, 170, 'N'), 'the2': (450, 220, 'the'), 'tel': (550, 220, 'telescope'),
    }
    e = [('S', 'NP'), ('S', 'VP'), ('NP', 'D1'), ('NP', 'N1'), ('VP', 'V'), ('VP', 'NP2'), ('D1', 'the1'),
         ('N1', 'man'), ('V', 'saw'), ('NP2', 'D2'), ('NP2', 'N2'), ('D2', 'the2'), ('N2', 'tel')]
    return svg(640, 235, tree(n, e, 640, 235))


def ambiguity():
    def one(ox, top_op):
        if top_op == '*':
            n = {'E': (ox + 130, 20, 'E'), 'L': (ox + 60, 70, 'E'), 'op': (ox + 130, 70, '*'), 'R': (ox + 200, 70, 'E'),
                 'LL': (ox + 20, 120, 'E'), 'Lop': (ox + 60, 120, '+'), 'LR': (ox + 100, 120, 'E'),
                 'a': (ox + 20, 170, 'id'), 'b': (ox + 100, 170, 'id'), 'c': (ox + 200, 120, 'id')}
            e = [('E', 'L'), ('E', 'op'), ('E', 'R'), ('L', 'LL'), ('L', 'Lop'), ('L', 'LR'), ('LL', 'a'), ('LR', 'b'), ('R', 'c')]
            cap = '(id + id) * id'
        else:
            n = {'E': (ox + 110, 20, 'E'), 'L': (ox + 40, 70, 'E'), 'op': (ox + 110, 70, '+'), 'R': (ox + 180, 70, 'E'),
                 'a': (ox + 40, 120, 'id'), 'RL': (ox + 140, 120, 'E'), 'Rop': (ox + 180, 120, '*'), 'RR': (ox + 220, 120, 'E'),
                 'b': (ox + 140, 170, 'id'), 'c': (ox + 220, 170, 'id')}
            e = [('E', 'L'), ('E', 'op'), ('E', 'R'), ('L', 'a'), ('R', 'RL'), ('R', 'Rop'), ('R', 'RR'), ('RL', 'b'), ('RR', 'c')]
            cap = 'id + (id * id)'
        return tree(n, e, 0, 0) + text(ox + 120, 205, cap, 11.5, italic=True)
    b = one(20, '*') + one(330, '+')
    b += f'<line x1="300" y1="10" x2="300" y2="200" stroke="#999" stroke-dasharray="4,4"/>'
    return svg(600, 215, b)


def tape(x, y, cells, cw=34, ch=30, head=None):
    b = ''
    for i, c in enumerate(cells):
        b += (f'<rect x="{x + i*cw}" y="{y}" width="{cw}" height="{ch}" fill="#fff" stroke="#111" stroke-width="1.2"/>'
              + text(x + i * cw + cw / 2, y + ch / 2, c, 12))
    b += text(x - 8, y + ch / 2, '...', 12, anchor='end') + text(x + len(cells) * cw + 8, y + ch / 2, '...', 12, anchor='start')
    return b


def fa_vs_pda():
    b = text(150, 18, 'Finite automaton', 13, bold=True) + text(510, 18, 'Pushdown automaton', 13, bold=True)
    b += tape(82, 35, list('aabb'))
    b += line([(99, 112), (99, 68)]) + text(118, 92, 'read head, left to right', 10, anchor='start', italic=True)
    b += rect(60, 112, 180, 46, ['finite control', '(current state)'], 11.5, r=6)
    b += text(150, 178, 'memory = the state only', 10.5, italic=True)
    b += tape(442, 35, list('aabb'))
    b += line([(459, 112), (459, 68)])
    b += rect(420, 112, 180, 46, ['finite control', '(current state)'], 11.5, r=6)
    sx, sy = 650, 95
    for i, c in enumerate(['a', 'a', 'Z₀']):
        b += f'<rect x="{sx}" y="{sy + i*28}" width="46" height="28" fill="#fff" stroke="#111" stroke-width="1.2"/>' + text(sx + 23, sy + i * 28 + 14, c, 12)
    b += text(sx + 23, sy - 10, 'top', 10, italic=True)
    b += text(sx + 23, sy + 100, 'stack', 11, bold=True)
    b += text(sx + 23, sy + 115, '(LIFO, unbounded)', 9.5, italic=True)
    b += line([(600, 128), (648, 110)], both=True) + lbl(625, 104, 'push / pop', 9.5)
    return svg(720, 225, b)


def pda_equal():
    q, f = (180, 150), (420, 150)
    b = state(*q, 'q', start=True) + state(*f, 'qf', final=True)
    b += arc(q, f, 'ε, Z₀ / Z₀')
    b += loop(*q, ['a, Z₀ / AZ₀', 'b, Z₀ / BZ₀', 'a, A / AA', 'b, B / BB', '(push the excess)'], lsize=10.5)
    b += loop(*q, ['a, B / ε', 'b, A / ε', '(cancel one)'], ang=90, lsize=10.5)
    return svg(520, 290, b)


def pda_wwr():
    p, q, f = (120, 140), (330, 140), (530, 140)
    b = state(*p, 'q0', start=True) + state(*q, 'q1') + state(*f, 'qf', final=True)
    b += arc(p, q, ['ε, X / X', '(guess the middle)'], lsize=10)
    b += arc(q, f, 'ε, Z₀ / Z₀', lsize=10.5)
    b += loop(*p, ['a, X / aX', 'b, X / bX', '(push)'], lsize=10)
    b += loop(*q, ['a, a / ε', 'b, b / ε', '(pop, match)'], lsize=10)
    b += text(330, 205, 'X stands for any stack symbol (a, b or Z₀)', 10, italic=True)
    return svg(620, 220, b)


def pda_cfg():
    q = (220, 130)
    b = state(*q, 'q', start=True)
    b += loop(*q, ['ε, S / aSb', 'ε, S / bSa', 'ε, S / ε', '(expand)'], lsize=10.5)
    b += loop(*q, ['a, a / ε', 'b, b / ε', '(match)'], ang=0, lsize=10.5)
    b += text(220, 180, 'start stack: S; accept by empty stack', 10.5, italic=True)
    return svg(420, 195, b)


def tm_arch():
    b = tape(140, 20, ['B', 'a', 'a', 'b', 'b', 'B', 'B'])
    b += line([(225, 105), (225, 52)]) + text(240, 80, 'read/write head, moves L or R', 10.5, anchor='start', italic=True)
    b += rect(150, 105, 170, 48, ['finite control', 'state q, rules δ'], 11.5, r=6)
    b += text(250, 175, 'infinite tape in both directions; B = blank', 10.5, italic=True)
    return svg(520, 190, b)


def tm_inc():
    p, q, f = (110, 130), (320, 130), (520, 130)
    b = state(*p, 'q0', start=True) + state(*q, 'q1') + state(*f, 'qf', final=True)
    b += arc(p, q, 'B / B, L')
    b += arc(q, f, ['0 / 1, R', 'B / 1, R'])
    b += loop(*p, ['0 / 0, R', '1 / 1, R', '(go to the end)'], lsize=10.5)
    b += loop(*q, ['1 / 0, L', '(carry)'], lsize=10.5)
    b += text(320, 195, 'label  X / Y, D  =  read X, write Y, move D', 10.5, italic=True)
    return svg(610, 210, b)


def tm_anbncn():
    q0, q1, q2, q3, q4, qf = (110, 210), (310, 210), (510, 210), (310, 350), (110, 80), (310, 80)
    b = state(*q0, 'q0', start=True) + state(*q1, 'q1') + state(*q2, 'q2') + state(*q3, 'q3')
    b += state(*q4, 'q4') + state(*qf, 'qf', final=True)
    b += arc(q0, q1, 'a / X, R', side=-1) + arc(q1, q2, 'b / Y, R', side=-1)
    b += arc(q2, q3, 'c / Z, L', side=-1) + arc(q3, q0, 'X / X, R', side=-1)
    b += arc(q0, q4, 'Y / Y, R', side=-1) + arc(q4, qf, 'B / B, R', side=-1)
    b += loop(*q1, ['a / a, R', 'Y / Y, R'], lsize=10.5) + loop(*q2, ['b / b, R', 'Z / Z, R'], lsize=10.5)
    b += loop(*q3, ['a, b, Y, Z', 'unchanged, L'], ang=90, lsize=10.5) + loop(*q4, ['Y / Y, R', 'Z / Z, R'], ang=180, lsize=10.5)
    b += text(560, 300, 'q0: mark an a', 10, anchor='start', italic=True)
    b += text(560, 316, 'q1: find a b', 10, anchor='start', italic=True)
    b += text(560, 332, 'q2: find a c', 10, anchor='start', italic=True)
    b += text(560, 348, 'q3: walk back to X', 10, anchor='start', italic=True)
    b += text(560, 364, 'q4: only Y, Z left?', 10, anchor='start', italic=True)
    return svg(700, 455, b)


def classes():
    b = ''
    boxes = [
        (10, 10, 680, 290, '#f6f6f6', 'All languages', 'not RE: complement of HALT, L_d'),
        (40, 60, 620, 230, '#ececec', 'Recursively enumerable (TM recognises: halts on yes)', 'RE, not recursive: HALT, A_TM'),
        (70, 115, 560, 165, '#e0e0e0', 'Recursive / decidable (TM always halts)', 'aⁿbⁿcⁿ, "is n prime"'),
        (100, 170, 500, 100, '#d4d4d4', 'Context-sensitive  ⊃  Context-free  ⊃  Regular', 'every CFL is decidable (CYK)'),
    ]
    for x, y, w, h, f, t1, t2 in boxes:
        b += rrect(x, y, w, h, f)
        b += text(x + 14, y + 20, t1, 12.5, anchor='start', bold=True)
        b += text(x + 14, y + 38, t2, 11, anchor='start', italic=True)
    return svg(700, 310, b)


def reduction():
    b = rrect(150, 20, 560, 120, '#f6f6f6', dash=True)
    b += text(430, 38, 'a decider for A, built from R  (impossible, A is undecidable)', 11, italic=True)
    b += rect(10, 60, 110, 50, ['instance x', 'of A'], 11.5, r=6)
    b += rect(170, 60, 150, 50, ['construct f(x)', '(always halts)'], 11.5, r=6)
    b += rect(370, 60, 110, 50, ['instance f(x)', 'of B'], 11.5, r=6)
    b += rect(530, 60, 150, 50, ['assumed decider', 'R for B'], 11.5, r=6)
    b += line([(120, 85), (170, 85)]) + line([(320, 85), (370, 85)]) + line([(480, 85), (530, 85)])
    b += line([(680, 85), (740, 85)]) + text(750, 78, 'yes / no', 11, anchor='start') + text(750, 94, 'about x', 11, anchor='start')
    b += text(380, 165, 'x ∈ A  ⇔  f(x) ∈ B,  so R would decide A.  Contradiction, so R cannot exist: B is undecidable.', 11.5)
    return svg(820, 180, b)


def p_np():
    b = '<ellipse cx="230" cy="150" rx="200" ry="120" fill="#f0f0f0" stroke="#111" stroke-width="1.3"/>'
    b += '<ellipse cx="170" cy="160" rx="100" ry="70" fill="#dcdcdc" stroke="#111" stroke-width="1.3"/>'
    b += ('<path d="M 360,40 C 470,10 640,30 650,150 C 660,270 470,300 360,262 '
          'C 330,250 330,52 360,40 Z" fill="none" stroke="#111" stroke-width="1.5" stroke-dasharray="7,4"/>')
    b += text(170, 150, 'P', 16, bold=True) + text(170, 172, 'sorting, shortest path', 10.5, italic=True)
    b += text(110, 60, 'NP', 16, bold=True) + text(150, 78, 'answer checkable fast', 10.5, italic=True)
    b += text(385, 150, ['NP-', 'complete'], 11.5, bold=True)
    b += text(385, 190, ['SAT, CLIQUE,', 'VERTEX-COVER'], 9.5, italic=True)
    b += text(540, 70, 'NP-hard', 15, bold=True)
    b += text(545, 160, ['halting problem', '(NP-hard, not in NP)'], 10.5, italic=True)
    b += text(330, 300, 'drawn assuming P ≠ NP (still unproved)', 10.5, italic=True)
    return svg(680, 315, b)


def halting():
    b = rect(20, 50, 150, 50, ['D on input <M>'], 12, r=6)
    b += rect(230, 50, 170, 50, ['ask H(M, <M>):', 'does M halt on <M>?'], 11.5, r=6)
    b += line([(170, 75), (230, 75)])
    b += rect(470, 10, 160, 40, ['"halts"  →  D loops'], 11.5, r=6)
    b += rect(470, 100, 160, 40, ['"loops"  →  D halts'], 11.5, r=6)
    b += line([(400, 68), (470, 30)]) + line([(400, 82), (470, 120)])
    b += text(330, 170, 'Run D on <D>: D does the opposite of whatever H predicts about D. So H is wrong somewhere.', 11.5)
    return svg(660, 185, b)


ALL = {
    'at-chomsky': chomsky, 'at-dfa-ends1': dfa_ends1, 'at-dfa-contains01': dfa_contains01,
    'at-nfa-2025': nfa_2025, 'at-dfa-2025': dfa_2025, 'at-min-dfa-2025': min_dfa_2025,
    'at-moore-mod3': moore_mod3, 'at-pumping': pumping, 'at-parse-tree': parse_tree,
    'at-ambiguity': ambiguity, 'at-fa-vs-pda': fa_vs_pda, 'at-pda-equal': pda_equal,
    'at-pda-wwr': pda_wwr, 'at-pda-cfg': pda_cfg, 'at-tm-arch': tm_arch, 'at-tm-inc': tm_inc,
    'at-tm-anbncn': tm_anbncn, 'at-classes': classes, 'at-reduction': reduction, 'at-p-np': p_np,
    'at-halting': halting,
}

if __name__ == '__main__':
    for name, fn in ALL.items():
        save(OUT / f'{name}.svg', fn())
    print('saved', len(ALL), 'to', OUT)
