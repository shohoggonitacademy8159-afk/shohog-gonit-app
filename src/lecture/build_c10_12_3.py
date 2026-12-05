"""SSC সাধারণ গণিত অধ্যায় ১২, অনুশীলনী ১২.৩ — লেখচিত্রের সাহায্যে সহসমীকরণের সমাধান: অংকবাড়ির নিজস্ব লেকচার শীট।
কালপুরুষ ফন্ট, উপর-নিচে ভগ্নাংশ, সব পাতা সাদা-কালো, স্পষ্ট জলছাপ (build_c10_12_1.py এর সাজসজ্জা)।
উদাহরণ: পাঠ্যবইয়ের উদাহরণ ১১ ও অনুশীলনী ১২.৩ এর ১–১০ নং — প্রতিটির ছক ও ছক কাগজের লেখচিত্র কোডে হিসাব করে আঁকা।
চালাও: python3 src/lecture/build_c10_12_3.py → src/lecture/pdf/lecture-c10-12.3.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, asyncio
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_s = open(os.path.join(ROOT, 'src/lecture/build_c10_12_1.py'), encoding='utf-8').read().split('"""', 2)[2]
exec(_s.split("\nH = ['<div class=\"wm\">")[0])   # CSS (সাদা-কালো), F, m, sup, box, sv, kind, solve …
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10-12.3.pdf')
f = Fr
x, y = m('x'), m('y')
def r_(a, b): return F(m(a), m(b))

# ---------- সংখ্যা লেখা ----------
def num(v, html=True):
    v = Fr(v); s = '−' if v < 0 else ''; v = abs(v)
    if v.denominator == 1: return m(s + str(v.numerator)) if html else s + str(v.numerator)
    return (s + F(m(str(v.numerator)), m(str(v.denominator)))) if html else f'{s}{v.numerator}/{v.denominator}'
def pt(p, html=True): return (m('(') + num(p[0]) + m(', ') + num(p[1]) + m(')')) if html else f'({num(p[0], 0)}, {num(p[1], 0)})'

# ---------- রেখার উপর বিন্দু বাছাই (y পূর্ণসংখ্যা হয় এমন x) ----------
def yv(L, xx): a, b, c = L; return (Fr(c) - Fr(a) * xx) / Fr(b)
def pick(L, s, k=3, span=5):
    sx, sy = s; c0 = round(sx)
    for den in (1, 2):
        C = [(Fr(xx), yv(L, Fr(xx))) for xx in range(c0 - span, c0 + span + 1)]
        C = [p for p in C if p[1].denominator <= den]
        if len(C) >= k: break
    C.sort(key=lambda p: (abs(p[0] - sx), p[0]))
    return sorted(C[:k], key=lambda p: p[0])
def table(P):
    return ('<table class="t gt"><tr><td class="k">' + x + '</td>' + ''.join(f'<td>{num(p[0])}</td>' for p in P) + '</tr><tr><td class="k">' + y + '</td>'
            + ''.join(f'<td>{num(p[1])}</td>' for p in P) + '</tr></table>')

# ---------- ছক কাগজে লেখচিত্র ----------
GID = [0]
def gp(lines, sol, wmax=280, hmax=235):
    """lines: [(L=(a,b,c), পয়েন্ট তালিকা, লেবেল)], sol: ছেদবিন্দু"""
    allp = [p for _, P, _ in lines for p in P] + [sol, (0, 0)]
    x0 = int(min(p[0] for p in allp)) - 1; x1 = int(max(p[0] for p in allp)) + 2
    y0 = int(min(p[1] for p in allp)) - 1; y1 = int(max(p[1] for p in allp)) + 2
    u = min(27, wmax / (x1 - x0), hmax / (y1 - y0))
    pad = 16; W = (x1 - x0) * u + 2 * pad; Hh = (y1 - y0) * u + 2 * pad
    X = lambda v: pad + (float(v) - x0) * u; Y = lambda v: pad + (y1 - float(v)) * u
    s = ''
    for i in range(x0 * 5, x1 * 5 + 1):
        s += f'<line x1="{X(i/5):.1f}" y1="{Y(y0):.1f}" x2="{X(i/5):.1f}" y2="{Y(y1):.1f}" stroke="{"#bdbdbd" if i % 5 == 0 else "#e6e6e6"}" stroke-width="{0.7 if i % 5 == 0 else 0.4}"/>'
    for j in range(y0 * 5, y1 * 5 + 1):
        s += f'<line x1="{X(x0):.1f}" y1="{Y(j/5):.1f}" x2="{X(x1):.1f}" y2="{Y(j/5):.1f}" stroke="{"#bdbdbd" if j % 5 == 0 else "#e6e6e6"}" stroke-width="{0.7 if j % 5 == 0 else 0.4}"/>'
    s += f'<line x1="{X(x0)}" y1="{Y(0)}" x2="{X(x1)}" y2="{Y(0)}" stroke="#111" stroke-width="1.3"/><line x1="{X(0)}" y1="{Y(y0)}" x2="{X(0)}" y2="{Y(y1)}" stroke="#111" stroke-width="1.3"/>'
    T = lambda xx, yy, t, a='middle', sz=10, st='': f'<text x="{xx:.1f}" y="{yy:.1f}" font-size="{sz}" text-anchor="{a}" {st}>{t}</text>'
    s += T(X(x1) - 2, Y(0) - 4, 'X', 'end', 11, 'font-style="italic"') + T(X(x0) + 2, Y(0) - 4, "X′", 'start', 11, 'font-style="italic"')
    s += T(X(0) + 5, Y(y1) + 10, 'Y', 'start', 11, 'font-style="italic"') + T(X(0) + 5, Y(y0) - 3, "Y′", 'start', 11, 'font-style="italic"') + T(X(0) - 4, Y(0) + 11, 'O', 'end', 10, 'font-style="italic"')
    st = 2 if (x1 - x0) > 12 or (y1 - y0) > 12 else 1
    for i in range(x0 + 1, x1):
        if i and i % st == 0: s += T(X(i), Y(0) + 10, str(i).replace('-', '−'), sz=7.5)
    for j in range(y0 + 1, y1):
        if j and j % st == 0: s += T(X(0) - 3, Y(j) + 3, str(j).replace('-', '−'), 'end', 7.5)
    GID[0] += 1; cid = f'gc{GID[0]}'
    s += f'<clipPath id="{cid}"><rect x="{X(x0)}" y="{Y(y1)}" width="{(x1-x0)*u}" height="{(y1-y0)*u}"/></clipPath><g clip-path="url(#{cid})">'
    for k, (L, P, lab) in enumerate(lines):
        a, b, c = map(Fr, L)
        if b != 0: e = [(x0 - 1, yv(L, x0 - 1)), (x1 + 1, yv(L, x1 + 1))]
        else: e = [(c / a, y0 - 1), (c / a, y1 + 1)]
        s += f'<line x1="{X(e[0][0]):.1f}" y1="{Y(e[0][1]):.1f}" x2="{X(e[1][0]):.1f}" y2="{Y(e[1][1]):.1f}" stroke="#111" stroke-width="1.6"{" stroke-dasharray=\"6 3\"" if k else ""}/>'
    s += '</g>'
    for k, (L, P, lab) in enumerate(lines):
        for p in P:
            s += f'<circle cx="{X(p[0]):.1f}" cy="{Y(p[1]):.1f}" r="2.4" fill="#111"/>'
            if abs(p[0] - sol[0]) + abs(p[1] - sol[1]) > 1.2: s += T(X(p[0]) + 4, Y(p[1]) - 4, pt(p, False).replace('-', '−'), 'start', 8, 'fill="#333"')
        # রেখার নাম: সবচেয়ে ডানের বিন্দুর কাছে
        q = max(P, key=lambda p: p[0]); s += T(X(q[0]) + 4, Y(q[1]) + 11, lab, 'start', 9, 'font-weight="700"')
    s += f'<circle cx="{X(sol[0]):.1f}" cy="{Y(sol[1]):.1f}" r="4.2" fill="#fff" stroke="#000" stroke-width="2"/>'
    s += T(X(sol[0]) - 6, Y(sol[1]) - 7, 'P' + pt(sol, False).replace('-', '−'), 'end', 9.5, 'font-weight="700" paint-order="stroke" stroke="#fff" stroke-width="3"')
    return f'<svg width="{W:.0f}" height="{Hh:.0f}" viewBox="0 0 {W:.1f} {Hh:.1f}" xmlns="http://www.w3.org/2000/svg" style="font-family:Latin Modern Roman,serif">{s}</svg>'

def chk(L, s):
    a, b, c = map(Fr, L); assert a * s[0] + b * s[1] == c
    def t(k, v, first):
        sg = '' if first else (' − ' if k < 0 else ' + '); k = abs(k) if not first else k
        kk = '' if k == 1 else ('−' if k == -1 else num(k))
        return f'{sg}{kk}{m("(")}{num(v)}{m(")")}'
    return t(a, s[0], True) + t(b, s[1], False) + m(' = ') + num(c)
X_ = [0]
def gex(head, lv, q, e1, e2, L1, L2, yx1, yx2, sol=None, onevar=False, pre=''):
    """e1,e2 সমীকরণ (html); L=(a,b,c) মানে ax+by=c; yx = y এর রাশি (html)"""
    s0 = solve(*L1, *L2) if sol is None else sol
    if sol is None: assert s0 == solve(*L1, *L2)
    P1, P2 = pick(L1, s0), pick(L2, s0)
    for P, L in ((P1, L1), (P2, L2)):
        assert len(P) == 3 and all(Fr(L[0]) * p[0] + Fr(L[1]) * p[1] == Fr(L[2]) for p in P)
    g = gp([(L1, P1, '(1)'), (L2, P2, '(2)')], s0)
    left = ((f'<div class=s>{pre}</div>' if pre else '') + f'<div class=s>(1) থেকে {yx1}</div>{table(P1)}<div class=s>(2) থেকে {yx2}</div>{table(P2)}')
    st = [f'<div class="gx"><div>{left}</div><div class="gg">{g}</div></div>',
          f'ছক কাগজের ক্ষুদ্রতম বর্গের <b>৫ বাহু = ১ একক</b> ধরে বিন্দুগুলো স্থাপন করে যোগ করি। রেখা দুটি {m("P")} বিন্দুতে ছেদ করে, চিত্রে {m("P")} = {pt(s0)}।']
    if onevar: st.append(f'ছেদবিন্দুর ভুজ ({x}-স্থানাঙ্ক)-ই প্রদত্ত সমীকরণের সমাধান।')
    else: st.append(f'যাচাই: {chk(L1, s0)} ✔ &nbsp; {chk(L2, s0)} ✔')
    ans = f'{x} = {num(s0[0])}' if onevar else f'{m("(x, y) = ")}{pt(s0)}'
    return sv(head, lv, q, st, ans)

CSS += '''
.gx{display:flex;gap:10px;align-items:center;justify-content:space-between}.gx>div:first-child{flex:1}.gg{flex:0 0 auto}
table.t{break-inside:avoid}table.gt{margin:3px 0 6px;font-size:11.5pt}table.gt td{padding:2px 10px}
.mcq .op.w2{grid-template-columns:1fr 1fr}
'''
# ---------- উত্তর যাচাই (অনুশীলনী ১২.৩) ----------
Q = [((3, 4, 14), (4, -3, 2), (2, 2)), ((2, -1, 1), (5, 1, 13), (2, 3)), ((2, 5, 1), (1, 3, 2), (-7, 3)), ((3, -2, 2), (5, -3, 5), (4, 5)),
     ((3, 2, 12), (2, 3, 13), (2, 3)), ((3, 1, 6), (5, 3, 12), (f(3, 2), f(3, 2))), ((3, 2, 4), (3, -4, 1), (1, f(1, 2))), ((3, 2, 18), (6, 1, 18), (2, 6))]
for L1, L2, s in Q: assert solve(*L1, *L2) == s, (L1, L2)
assert solve(f(1, 2), f(1, 3), 2, 2, 3, 13) == (2, 3) and solve(f(1, 2), f(1, 3), 3, 1, f(1, 6), 3) == (2, 6)
assert 3 * -2 + 2 == -2 - 2 and 3 * 2 - 7 == 3 - 2 * 2 and 3 - f(3, 2) * 2 == 8 - 4 * 2 == 0
assert solve(2, 1, 7, 1, -1, 2) == (3, 1) and f(1, 2) * (7 - (-2)) * 3 == f(27, 2)

H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC সাধারণ গণিত · অধ্যায় ১২</div><div class="cv2">অনুশীলনী ১২.৩</div><div class="cv3">লেখচিত্রের সাহায্যে সহসমীকরণের সমাধান</div>
<div class="cvbar"><span>ছক তৈরির কৌশল</span><span>ছক কাগজে লেখ আঁকা</span><span>ছেদবিন্দুই সমাধান</span><span>এক চলকের সমীকরণ</span></div>
<div class="free">অংকবাড়ি+ এর নিজস্ব লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

# ১
H.append('<h2>১. মূল ধারণা: সমাধান = ছেদবিন্দু</h2>')
H.append(f'<p>{m("ax + by = c")} আকারের প্রতিটি সমীকরণের লেখ একটি <b>সরলরেখা</b>। রেখার উপরের প্রতিটি বিন্দুর স্থানাঙ্ক সমীকরণটিকে সিদ্ধ করে। তাই দুটি সমীকরণকে <b>একসাথে</b> সিদ্ধ করে এমন বিন্দু হলো রেখা দুটির <b>সাধারণ বিন্দু</b>, অর্থাৎ ছেদবিন্দু।</p>')
L1, L2 = (1, 1, 5), (1, -1, 1)
H.append(f'<div class="gx"><div>' + box('এক নজরে', f'{m("x + y = 5")} ⋯ (1) &nbsp; ও &nbsp; {m("x − y = 1")} ⋯ (2)<br>(1) এর রেখার উপর: {pt((0,5))}, {pt((2,3))}, {pt((4,1))}<br>(2) এর রেখার উপর: {pt((1,0))}, {pt((2,1))}, {pt((4,3))}<br>দুই রেখাতেই আছে কেবল {pt((3,2))} — তাই সমাধান {m("x = 3, y = 2")}।', 'g')
         + f'</div><div class="gg">{gp([(L1, [(0,5),(2,3),(4,1)], "(1)"), (L2, [(1,0),(2,1),(4,3)], "(2)")], (3, 2), 200, 200)}</div></div>')

# ২
H.append('<h2>২. লেখচিত্রে সমাধানের ধাপ</h2>')
H.append(box('৬টি ধাপ', f'''<ol><li>প্রতিটি সমীকরণ থেকে {y} কে {x} এর মাধ্যমে প্রকাশ করো ({m("y = …")})।</li>
<li>{x} এর অন্তত <b>তিনটি</b> মান নিয়ে {y} এর মান বের করে ছক বানাও।</li>
<li>ছক কাগজে {m("XOX′")} ও {m("YOY′")} অক্ষ আঁকো, {m("O")} মূলবিন্দু; স্কেল ঠিক করো (যেমন ক্ষুদ্রতম বর্গের ৫ বাহু = ১ একক)।</li>
<li>প্রথম ছকের বিন্দুগুলো স্থাপন করে রুলার দিয়ে যোগ করো — একটি সরলরেখা হবে। দ্বিতীয়টির জন্যও তাই।</li>
<li>রেখা দুটির ছেদবিন্দু {m("P")} চিহ্নিত করে তার স্থানাঙ্ক পড়ো।</li>
<li>পাওয়া মান দুটি সমীকরণে বসিয়ে যাচাই করো।</li></ol>''', 'y'))
H.append('<div class="row2"><div>' + box('কেন তিনটি বিন্দু?', 'দুটি বিন্দু দিয়েই রেখা আঁকা যায়, কিন্তু তৃতীয় বিন্দুটি <b>পাহারাদার</b> — হিসাবে ভুল হলে তিনটি বিন্দু এক রেখায় পড়বে না, সাথে সাথে ভুল ধরা পড়বে।', 'g')
         + '</div><div>' + box('ছক বানানোর কৌশল', f'{y} এর রাশিতে হর থাকলে {x} এর এমন মান নাও যাতে {y} <b>পূর্ণসংখ্যা</b> হয়। যেমন {y} = {F(m("14 − 3x"), m("4"))} এ {m("x = −2, 2, 6")} নিলে {m("y = 5, 2, −1")} — বিন্দু বসানো সহজ ও নির্ভুল।', 'g') + '</div></div>')
H.append(f'''<table class="t"><tr><th>রেখা দুটি</th><th>শর্ত</th><th>সমাধান</th></tr>
<tr><td>পরস্পর ছেদ করে</td><td>{F(sub_("a",1) if False else m("a")+"<sub>1</sub>", m("a")+"<sub>2</sub>")} ≠ {F(m("b")+"<sub>1</sub>", m("b")+"<sub>2</sub>")}</td><td>একটিমাত্র (সমঞ্জস, অনির্ভরশীল)</td></tr>
<tr><td>সমান্তরাল</td><td>{F(m("a")+"<sub>1</sub>", m("a")+"<sub>2</sub>")} = {F(m("b")+"<sub>1</sub>", m("b")+"<sub>2</sub>")} ≠ {F(m("c")+"<sub>1</sub>", m("c")+"<sub>2</sub>")}</td><td>কোনো সমাধান নেই (অসমঞ্জস)</td></tr>
<tr><td>একই রেখা (সমাপতিত)</td><td>{F(m("a")+"<sub>1</sub>", m("a")+"<sub>2</sub>")} = {F(m("b")+"<sub>1</sub>", m("b")+"<sub>2</sub>")} = {F(m("c")+"<sub>1</sub>", m("c")+"<sub>2</sub>")}</td><td>অসংখ্য (সমঞ্জস, নির্ভরশীল)</td></tr></table>''')
H.append(box('স্কেল বাছাইয়ের টিপস', f'ছেদবিন্দুর স্থানাঙ্ক ভগ্নাংশ হতে পারে (যেমন {pt((f(3,2), f(3,2)))})। তাই ১ একক = ক্ষুদ্রতম বর্গের ৫ বা ১০ বাহু নিলে অর্ধেক-চতুর্থাংশ সহজে পড়া যায়। স্কেলটি খাতায় লিখে দিতে ভুলবে না।', 'o'))

# ৩ এক চলক
H.append('<h2>৩. এক চলকের সমীকরণ লেখচিত্রে</h2>')
H.append(f'<p>{m("ax + b = cx + d")} ধরনের সমীকরণের দুই পক্ষকে আলাদা দুটি রেখা ধরো: {m("y = ax + b")} এবং {m("y = cx + d")}। রেখা দুটির ছেদবিন্দুর <b>ভুজ</b> ({x}-স্থানাঙ্ক)-ই সমাধান।</p>')
H.append(gex('উদাহরণ (পাঠ্যবই ১১)', E, f'লেখের সাহায্যে সমাধান করো: {m("3 − ")}{F(m("3"), m("2"))}{x} {m("= 8 − 4x")}', '', '', (f(3, 2), 1, 3), (4, 1, 8),
             f'ধরি {y} = {m("3 − ")}{F(m("3"), m("2"))}{x} ⋯ (1)', f'{y} = {m("8 − 4x")} ⋯ (2)', sol=(2, 0), onevar=True))
H.append(gex('অনুশীলনী ১২.৩ — ৯', E, f'লেখের সাহায্যে সমাধান করো: {m("3x + 2 = x − 2")}', '', '', (-3, 1, 2), (-1, 1, -2),
             f'ধরি {y} = {m("3x + 2")} ⋯ (1)', f'{y} = {m("x − 2")} ⋯ (2)', sol=(-2, -4), onevar=True))
H.append(gex('অনুশীলনী ১২.৩ — ১০', E, f'লেখের সাহায্যে সমাধান করো: {m("3x − 7 = 3 − 2x")}', '', '', (-3, 1, -7), (2, 1, 3),
             f'ধরি {y} = {m("3x − 7")} ⋯ (1)', f'{y} = {m("3 − 2x")} ⋯ (2)', sol=(2, -1), onevar=True))

# ৪ অনুশীলনী
H.append('<h2>৪. অনুশীলনী ১২.৩ — ধাপে ধাপে সমাধান</h2>')
def Y(top, bot): return F(m(top), m(bot))
P = [
 (E, '3x + 4y = 14', '4x − 3y = 2', f'{y} = {Y("14 − 3x", "4")}', f'{y} = {Y("4x − 2", "3")}'),
 (E, '2x − y = 1', '5x + y = 13', f'{y} = {m("2x − 1")}', f'{y} = {m("13 − 5x")}'),
 (M, '2x + 5y = 1', 'x + 3y = 2', f'{y} = {Y("1 − 2x", "5")}', f'{y} = {Y("2 − x", "3")}'),
 (M, '3x − 2y = 2', '5x − 3y = 5', f'{y} = {Y("3x − 2", "2")}', f'{y} = {Y("5x − 5", "3")}'),
 (M, None, '2x + 3y = 13', f'{y} = {Y("12 − 3x", "2")}', f'{y} = {Y("13 − 2x", "3")}'),
 (M, '3x + y = 6', '5x + 3y = 12', f'{y} = {m("6 − 3x")}', f'{y} = {Y("12 − 5x", "3")}'),
 (M, '3x + 2y = 4', '3x − 4y = 1', f'{y} = {Y("4 − 3x", "2")}', f'{y} = {Y("3x − 1", "4")}'),
 (H_, None, None, f'{y} = {Y("18 − 3x", "2")}', f'{y} = {m("18 − 6x")}')]
for i, ((L1, L2, s), (lv, e1, e2, y1_, y2_)) in enumerate(zip(Q, P), 1):
    if i == 5:
        e1h = f'{F(x, m("2"))} + {F(y, m("3"))} = 2'; e2h = m(e2); pre = f'(1) কে 6 দিয়ে গুণ করে: {m("3x + 2y = 12")}'
    elif i == 8:
        e1h = f'{F(x, m("2"))} + {F(y, m("3"))} = 3'; e2h = f'{m("x + ")}{F(y, m("6"))} = 3'; pre = f'(1) × 6: {m("3x + 2y = 18")}; &nbsp; (2) × 6: {m("6x + y = 18")}'
    else: e1h, e2h, pre = m(e1), m(e2), ''
    q = f'লেখচিত্রের সাহায্যে সমাধান করো: {e1h} ⋯ (1), &nbsp; {e2h} ⋯ (2)'
    H.append(gex(f'অনুশীলনী ১২.৩ — {bn(i)}', lv, q, m(f'{L1[0]}x + {L1[1]}y = {L1[2]}'.replace('+ -', '− ')) if False else e1h, e2h, L1, L2, y1_, y2_, pre=pre))

# ৫ সৃজনশীল
H.append('<h2>৫. সৃজনশীল প্রশ্নের নমুনা (সমাধানসহ)</h2>')
L1, L2 = (2, 1, 7), (1, -1, 2); s0 = (3, 1)
H.append(sv('সৃজনশীল', M, f'{m("2x + y = 7")} ⋯ (i) এবং {m("x − y = 2")} ⋯ (ii) &nbsp; ক) (i) নং রেখার উপর তিনটি বিন্দু নির্ণয় কর। &nbsp; খ) লেখচিত্রের সাহায্যে জোটটির সমাধান কর। &nbsp; গ) রেখা দুটি ও {y}-অক্ষ দ্বারা গঠিত ত্রিভুজের ক্ষেত্রফল নির্ণয় কর।',
    [f'ক) {y} = {m("7 − 2x")}: {m("x = 1, 2, 4")} হলে {m("y = 5, 3, −1")} ⇒ {pt((1,5))}, {pt((2,3))}, {pt((4,-1))}',
     f'<div class="gx"><div>খ) (ii) থেকে {y} = {m("x − 2")}: {pt((0,-2))}, {pt((2,0))}, {pt((4,2))}। বিন্দুগুলো স্থাপন করে রেখা আঁকি। রেখা দুটি {m("P")}{pt(s0)} বিন্দুতে ছেদ করে ⇒ সমাধান {m("x = 3, y = 1")}।<br><br>গ) {y}-অক্ষকে (i) ছেদ করে {pt((0,7))} বিন্দুতে, (ii) ছেদ করে {pt((0,-2))} বিন্দুতে ⇒ ভূমি = {m("7 − (−2) = 9")} একক; উচ্চতা = {m("P")} এর ভুজ = 3 একক।<br>ক্ষেত্রফল = {F(m("1"), m("2"))} × 9 × 3 = {F(m("27"), m("2"))} বর্গ একক</div><div class="gg">{gp([(L1, [(1,5),(2,3),(4,-1)], "(i)"), (L2, [(0,-2),(2,0),(4,2)], "(ii)")], s0, 200, 230)}</div></div>'],
    f'ক) {pt((1,5))}, {pt((2,3))}, {pt((4,-1))} &nbsp; খ) {pt(s0)} &nbsp; গ) {F(m("27"), m("2"))} বর্গ একক'))

# ৬ MCQ
H.append('<h2>৬. বহুনির্বাচনি অনুশীলন</h2>')
import re as _re
def mcq(no, q, ops):
    w2 = max(len(_re.sub('<[^>]+>', '', o)) for o in ops) > 14
    return f'<div class="mcq"><b>{bn(no)}.</b> {q}<div class="op{" w2" if w2 else ""}">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
MQ = [(f'{m("2x + 3y = 6")} এর লেখ কেমন?', ['বৃত্ত', 'সরলরেখা', 'পরাবৃত্ত', 'বক্ররেখা']),
      (f'দুটি সরলরেখার ছেদবিন্দু নির্দেশ করে —', ['প্রথম সমীকরণের সমাধান', 'সমীকরণ জোটের সমাধান', 'রেখা দুটির ঢাল', 'মূলবিন্দু']),
      (f'{m("y = 2x − 1")} রেখার উপর কোন বিন্দুটি অবস্থিত?', [pt((1, 2)), pt((2, 3)), pt((0, 1)), pt((3, 4))]),
      (f'{m("x + y = 4")} ও {m("x + y = 7")} এর লেখ —', ['ছেদ করে', 'সমান্তরাল', 'সমাপতিত', 'লম্ব']),
      (f'{m("x = 3")} এর লেখ কোন অক্ষের সমান্তরাল?', [f'{x}-অক্ষ', f'{y}-অক্ষ', 'উভয় অক্ষ', 'কোনোটিই নয়']),
      (f'{m("2x − 1 = x + 2")} এর লেখচিত্রে সমাধান করতে কোন রেখা দুটি আঁকতে হয়?', [f'{m("y = 2x − 1")}, {m("y = x + 2")}', f'{m("x = 2y − 1")}, {m("y = 2")}', f'{m("y = 2x")}, {m("y = x")}', f'{m("y = 1")}, {m("y = 2")}']),
      (f'{m("x + y = 5")}, {m("x − y = 1")} এর লেখ দুটি কোন বিন্দুতে ছেদ করে?', [pt((2, 3)), pt((3, 2)), pt((1, 4)), pt((5, 1))]),
      (f'{y} = {F(m("14 − 3x"), m("4"))} এর ছক বানাতে {x} এর কোন মানে {y} পূর্ণসংখ্যা?', [m('1'), m('2'), m('3'), m('4')])]
for i, (q, o) in enumerate(MQ): H.append(mcq(i + 1, q, o))
assert 2 * 2 - 1 == 3 and (14 - 3 * 2) % 4 == 0 and solve(1, 1, 5, 1, -1, 1) == (3, 2)
H.append(box('উত্তরমালা', '<div class="key" style="grid-template-columns:repeat(4,1fr)">' + ''.join(f'<div>{bn(i+1)}. {k}</div>' for i, k in enumerate('খখখখখকখখ')) + '</div>'))

# ৭
H.append('<h2>৭. নিজে করো (উত্তরসহ)</h2>')
for L1, L2, s in [((1, 1, 6), (1, -1, 2), (4, 2)), ((2, 1, 8), (1, -1, 1), (3, 2)), ((1, 2, 4), (3, -1, 5), (2, 1)), ((2, -1, 0), (1, 1, 3), (1, 2))]: assert solve(*L1, *L2) == s
H.append(box('অনুশীলনী', f'''<ol>
<li>{m("x + y = 6")}, {m("x − y = 2")} <i>(উত্তর: (4, 2))</i></li>
<li>{m("2x + y = 8")}, {m("x − y = 1")} <i>(উত্তর: (3, 2))</i></li>
<li>{m("x + 2y = 4")}, {m("3x − y = 5")} <i>(উত্তর: (2, 1))</i></li>
<li>{m("y = 2x")}, {m("x + y = 3")} <i>(উত্তর: (1, 2))</i></li>
<li>লেখের সাহায্যে: {m("2x + 1 = 7 − x")} <i>(উত্তর: x = 2)</i></li></ol>''', 'y'))
assert 2 * 2 + 1 == 7 - 2

# ৮
H.append('<h2>৮. যে ভুলগুলো এড়াবে</h2>')
H.append('<div class="row2"><div>' + box('কমন মিসটেক', f'<ul><li>ছকে {x} ও {y} এর ঘর উল্টে বিন্দু বসানো — {pt((2,3))} আর {pt((3,2))} এক নয়!</li><li>ঋণাত্মক মান বসাতে ভুল দিকে যাওয়া</li><li>মাত্র দুটি বিন্দু নিয়ে রেখা টানা — ভুল ধরা পড়ে না</li><li>স্কেল না লেখা / দুই অক্ষে আলাদা স্কেল</li><li>এক চলকের সমীকরণে ছেদবিন্দুর {y} কে উত্তর লেখা</li></ul>', 'o')
         + '</div><div>' + box('এক নজরে', f'<ul><li>{m("y = …")} বানাও, ৩টি বিন্দুর ছক</li><li>পূর্ণসংখ্যা {y} পেতে হরের গুণিতক {x}</li><li>৫ ঘর = ১ একক, স্কেল লেখো</li><li>ছেদবিন্দু {m("P")} = সমাধান</li><li>এক চলক: দুই পক্ষ দুই রেখা, উত্তর শুধু {x}</li><li>শেষে বসিয়ে যাচাই</li></ul>', 'g') + '</div></div>')

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10-12.3.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">অংকবাড়ি+ · SSC সাধারণ গণিত · অনুশীলনী ১২.৩ · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
