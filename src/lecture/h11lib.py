"""HSC উচ্চতর গণিত ১ম পত্রের অনুশীলনীভিত্তিক লেকচার শীটের সাধারণ সহায়ক: গণিত-লেখা (sympy থেকে মার্কআপ), ব্লক, MCQ রূপান্তর ও তৈরি।
প্রতিটি শীট: src/lecture/h11/ex_<অনুশীলনী>.py — from h11lib import *; ... ; done('1A', 'শিরোনাম')"""
import os, sys, asyncio
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'src/sq'))
from h11mk import to_html, MX_CSS
from h11fmt import s as _s
M = sp.Matrix
a, b, c, x, y, z, k, p, q, r, S, n, l, t, u, v, w = sp.symbols('a b c x y z k p q r S n l t u v w')
I2, I3 = sp.eye(2), sp.eye(3)
BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯'); bn = lambda v: str(v).translate(BN)

# ---------- গণিত-লেখার সহায়ক (মার্কআপ তৈরি) ----------
def N(v):
    v = sp.nsimplify(v)
    if v.is_Rational and not v.is_Integer: return ('−' if v < 0 else '') + f'\\f{{{abs(v.p)}}}{{{v.q}}}'
    return _s(v)
def P(v):
    t = N(v); return f'({t})' if t.startswith('−') or ' ' in t else t
def mk(A, kind='m'): return f'\\{kind}{{' + '; '.join(', '.join(N(A[i, j]) for j in range(A.cols)) for i in range(A.rows)) + '}'
def dk(A): return mk(A, 'd')
def prod(A, B, nm):
    """গুণ: ভুক্তিগুলোর হিসাব ম্যাট্রিক্সের বন্ধনীর ভেতরেই"""
    C = A * B
    ex = '; '.join(', '.join(' + '.join(f'{P(A[i, t])}·{P(B[t, j])}' for t in range(A.cols)).replace('+ −', '− ') for j in range(B.cols)) for i in range(A.rows))
    return [f'${nm} = {mk(A)}{mk(B)}$', f'$= \\m{{{ex}}}$', f'$= {mk(C)}$']
def minor_txt(A, i, j):
    m_ = A.copy(); m_.row_del(i); m_.col_del(j); return m_
def det3(A, nm):
    a_ = A
    t = [(1, 1, 2, 2, 1, 2, 2, 1), (1, 0, 2, 2, 1, 2, 2, 0), (1, 0, 2, 1, 1, 1, 2, 0)]
    parts = [f'{P(a_[r1, c1])}·{P(a_[r2, c2])} − {P(a_[r3, c3])}·{P(a_[r4, c4])}' for r1, c1, r2, c2, r3, c3, r4, c4 in t]
    vals = [a_[r1, c1] * a_[r2, c2] - a_[r3, c3] * a_[r4, c4] for r1, c1, r2, c2, r3, c3, r4, c4 in t]
    return [f'${nm} = {dk(A)}$  [১ম সারি বরাবর বিস্তার]',
            f'$= {P(a_[0, 0])}({parts[0]}) − {P(a_[0, 1])}({parts[1]}) + {P(a_[0, 2])}({parts[2]})$',
            f'$= {P(a_[0, 0])}·{P(vals[0])} − {P(a_[0, 1])}·{P(vals[1])} + {P(a_[0, 2])}·{P(vals[2])} = {N(A.det())}$']
SUBD = str.maketrans('123', '₁₂₃')
def inv_steps(A, nm='A'):
    d = A.det(); L = ['**ধাপ ১ (নির্ণায়ক):**'] + det3(A, f'|{nm}|')
    L[-1] += f' ≠ 0, তাই ${nm}^{{−1}}$ বিদ্যমান'.replace('^{−1}', '⁻¹')
    L.append('**ধাপ ২ (সহগুণক):** সহগুণক = $(−1)ⁱ⁺ʲ$ × অনুরাশি')
    for i in range(3):
        row = []
        for j in range(3):
            mm = minor_txt(A, i, j); sg = '' if (i + j) % 2 == 0 else '−'
            e = f'{P(mm[0, 0])}·{P(mm[1, 1])} − {P(mm[0, 1])}·{P(mm[1, 0])}'
            row.append(f'${nm}{str(i + 1).translate(SUBD)}{str(j + 1).translate(SUBD)} = {sg}{dk(mm)} = {sg}({e}) = {N(A.cofactor(i, j))}$')
        L.append('   '.join(row))
    L.append(f'**ধাপ ৩ (অ্যাডজয়েন্ট):** সহগুণক ম্যাট্রিক্সের ট্রান্সপোজ: $adj {nm} = {mk(A.adjugate())}$')
    L.append(f'**ধাপ ৪:** ${nm}⁻¹ = \\f{{1}}{{|{nm}|}} adj {nm} = \\f{{1}}{{{N(d)}}}{mk(A.adjugate())}$' + (f' $= {mk(A.inv())}$' if d in (1, -1) else ''))
    assert A * A.inv() == sp.eye(3)
    return L
def cramer(A, bv, vs='xyz'):
    n = A.rows; D = A.det(); L = []
    if n == 3: L += det3(A, 'D')
    else: L.append(f'$D = {dk(A)} = {P(A[0, 0])}·{P(A[1, 1])} − {P(A[0, 1])}·{P(A[1, 0])} = {N(D)}$ ≠ 0')
    sol, dets = [], []
    for i, v in enumerate(vs[:n]):
        Ai = A.copy(); Ai[:, i] = bv
        nm = {'x': 'D₁', 'y': 'D₂', 'z': 'D₃'}[v]
        if n == 3: L += det3(Ai, nm)
        else: L.append(f'${nm} = {dk(Ai)} = {P(Ai[0, 0])}·{P(Ai[1, 1])} − {P(Ai[0, 1])}·{P(Ai[1, 0])} = {N(Ai.det())}$')
        sol.append(Ai.det() / D); dets.append(Ai.det())
    L.append('∴ ' + ', '.join(f'${v} = \\f{{D{"₁₂₃"[i]}}}{{D}} = \\f{{{N(dets[i])}}}{{{N(D)}}} = {N(sol[i])}$' for i, v in enumerate(vs[:n])))
    assert A * M(sol) == bv
    return L, sol

# ---------- ব্লক ----------
B = []
def h2(t): B.append(('h2', t))
def h3(t): B.append(('h3', t))
def para(t): B.append(('p', t))
def box(t, items, kind='g', lst=True): B.append(('box', t, kind, items, lst))
FN = [0]
def fml(eq, note=''): FN[0] += 1; B.append(('fm', FN[0], eq, note))
EX = [0]
LV = {'e': 'সহজ', 'm': 'মধ্যম', 'h': 'কঠিন'}
def ex(lv, q, steps, ans, src=''):
    EX[0] += 1; B.append(('ex', f'উদাহরণ {bn(EX[0])}', lv, q, steps, ans, src))
def table(head, rows, widths=None): B.append(('table', head, rows, widths))
def lines(*ls): B.append(('lines', list(ls)))


# ---------- অ্যাপের MCQ (L2_h11_*.json) → মার্কআপ ----------
import json, re as _re
def app2mk(t):
    """অ্যাপের লেখা: [(a, b), (c, d)] → \\m{a, b; c, d}; |[(…)]| ও |(…), (…)| → \\d{…}; বাকিটা গণিত হিসেবে $…$"""
    def mx(body):
        rows = _re.findall(r'\(([^()]*(?:\([^()]*\)[^()]*)*)\)', body)
        return '; '.join(rr for rr in rows)
    t = _re.sub(r'\|\[((?:\([^()]*(?:\([^()]*\)[^()]*)*\)(?:,\s*)?)+)\]\|', lambda m_: '\\d{' + mx(m_.group(1)) + '}', t)
    t = _re.sub(r'\|((?:\([^()]*(?:\([^()]*\)[^()]*)*\)(?:,\s*)?){2,})\|', lambda m_: '\\d{' + mx(m_.group(1)) + '}', t)
    t = _re.sub(r'\[((?:\([^()]*(?:\([^()]*\)[^()]*)*\)(?:,\s*)?)+)\]', lambda m_: '\\m{' + mx(m_.group(1)) + '}', t)
    return t
def app_mcq(ch, ex, n=6, src='L2'):
    d = json.load(open(os.path.join(ROOT, f'src/mcq/ext/{src}_h11_{ch}.json'), encoding='utf-8'))
    out = []
    for x_ in d:
        if x_.get('ex') != ex: continue
        out.append(x_)
        if len(out) >= n: break
    return out
def mathify(t):
    """অ্যাপের প্রশ্নের লেখা: ইংরেজি/গণিত অংশ $…$ এ মুড়ে দেওয়া (বাংলা বাদে)"""
    t = app2mk(t)
    t = t.replace('î', '\\h{i}').replace('ĵ', '\\h{j}').replace('k̂', '\\h{k}')
    t = _re.sub(r'([A-Za-z]+)\u20d7', lambda m_: '\\v{' + m_.group(1) + '}', t)
    mo_ = _re.match(r'^((?:i{1,3}|iv)\. )', t)
    if mo_: return mo_.group(1) + mathify(t[len(mo_.group(1)):])
    if _re.fullmatch(r'(?:i{1,3}|iv)(?:, (?:i{1,3}|iv))* ও (?:i{1,3}|iv)', t.strip()): return t
    parts = _re.split(r'([\u0980-\u09FF\u0964\u0965]+(?:[ ,।?;:]+[\u0980-\u09FF]+)*[ ,।?;:]*)', t)
    o = ''
    for p_ in parts:
        if not p_: continue
        if _re.match(r'[\u0980-\u09FF]', p_): o += p_
        elif p_.strip() and not _re.fullmatch(r'[\s()\-–—,.;:।]+', p_):
            if p_.rstrip().endswith('-'): p_ = p_.rstrip()[:-1]; tail_h = '-'
            else: tail_h = ''
            lead = p_[:len(p_) - len(p_.lstrip())]; trail = p_[len(p_.rstrip()):]
            o += lead + '$' + p_.strip() + '$' + tail_h + trail
        else: o += p_
    return o

# ---------- শীট তৈরি ----------
CH_NAME = ['ম্যাট্রিক্স ও নির্ণায়ক', 'ভেক্টর', 'সরলরেখা', 'বৃত্ত', 'বিন্যাস ও সমাবেশ', 'ত্রিকোণমিতিক অনুপাত', 'সংযুক্ত ও যৌগিক কোণ', 'ফাংশন ও লেখচিত্র', 'অন্তরীকরণ', 'যোগজীকরণ']
def exname(code): return bn(code[:-1]) + '(' + code[-1] + ')'
def cover(code, title, sub, bar):
    ch = int(code[:-1])
    B.insert(0, ('cover', f'HSC উচ্চতর গণিত ১ম পত্র · অধ্যায় {bn(ch)}: {CH_NAME[ch - 1]}', f'অনুশীলনী {exname(code)}', title + (' — ' + sub if sub else ''), bar))
def mcq_block(Q):
    """Q: [(প্রশ্ন, [৪টি বিকল্প], 'ক'|'খ'|'গ'|'ঘ')]"""
    for i, (qq, oo, kk) in enumerate(Q): B.append(('mcq', i + 1, qq, oo))
    B.append(('key', [kk for _, _, kk in Q]))
def app_mcq_block(items, start_ok=True):
    Q = []
    for x_ in items:
        lines_ = x_['q'].split('\n')
        qq = '\n'.join(mathify(l_) for l_ in lines_)
        Q.append((qq, [mathify(o_) for o_ in x_['o']], 'কখগঘ'[x_['a']]))
    return Q
def done(code, title):
    import render_h11
    ch = int(code[:-1])
    foot = f'অংকবাড়ি+ · HSC উচ্চতর গণিত ১ম পত্র · অনুশীলনী {exname(code)}: {title}'
    render_h11.run(B, f'lecture-h11-{code}', foot)

# ---------- ভেক্টর ----------
def V(s_): return '\\v{' + s_ + '}'
UI, UJ, UK = '\\h{i}', '\\h{j}', '\\h{k}'
def vf(v, units=None):
    """ভেক্টর (তালিকা/Matrix) → 3\\h{i} − 4\\h{j} + 2\\h{k}"""
    v = list(v); units = units or [UI, UJ, UK][:len(v)]
    o = ''
    for c_, u_ in zip(v, units):
        c_ = sp.nsimplify(c_)
        if c_ == 0: continue
        neg = c_.could_extract_minus_sign(); a_ = -c_ if neg else c_
        t_ = '' if a_ == 1 else (N(a_) if (a_.is_Atom or a_.is_Rational) else f'({N(a_)})')
        o += (' − ' if neg else ' + ') if o else ('−' if neg else '')
        o += t_ + u_
    return o or '0'

# ---------- চিত্র (matplotlib, সাদা-কালো) ----------
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
FIGN = [0]
def fig(draw, wmm=70, cap='', size=(3.2, 2.4)):
    """draw(ax): ax এ আঁকো; PNG বানিয়ে শীটে বসায়"""
    FIGN[0] += 1
    f_, ax = plt.subplots(figsize=size, dpi=220); ax.set_aspect('equal'); ax.axis('off')
    draw(ax)
    pth = f'/tmp/h11fig_{os.getpid()}_{FIGN[0]}.png'; f_.savefig(pth, bbox_inches='tight', pad_inches=0.04, facecolor='white'); plt.close(f_)
    B.append(('img', pth, wmm, cap))
def arrow(ax, p, q, lw=1.6, ls='-', col='black', head=0.14):
    ax.annotate('', xy=q, xytext=p, arrowprops=dict(arrowstyle=f'-|>,head_length={head*3},head_width={head*1.6}', lw=lw, ls=ls, color=col, shrinkA=0, shrinkB=0))
def lab(ax, p, t, dx=0, dy=0, fs=11):
    ax.text(p[0] + dx, p[1] + dy, t, fontsize=fs, ha='center', va='center', family='serif', style='italic')
def cross_steps(a3, b3, na='\\v{a}', nb='\\v{b}'):
    a3, b3 = M(a3), M(b3); c3 = a3.cross(b3)
    e = lambda i, j: f'{P(a3[i])}·{P(b3[j])} − {P(a3[j])}·{P(b3[i])}'
    return [f'${na} × {nb} = \\d{{{UI}, {UJ}, {UK}; {", ".join(N(t) for t in a3)}; {", ".join(N(t) for t in b3)}}}$',
            f'$= {UI}({e(1, 2)}) − {UJ}({e(0, 2)}) + {UK}({e(0, 1)})$',
            f'$= {vf(c3)}$'], c3
def dot_txt(a3, b3):
    a3, b3 = M(a3), M(b3)
    return ' + '.join(f'{P(a3[i])}·{P(b3[i])}' for i in range(len(a3))).replace('+ −', '− ') + f' = {N(a3.dot(b3))}'
def norm_txt(a3):
    a3 = M(a3); return f'√({" + ".join(P(t) + "²" for t in a3)}) = {N(a3.norm())}'
# ---------- স্থানাঙ্ক জ্যামিতি ----------
def pt(p_): return '(' + ', '.join(N(t) for t in p_) + ')'
def dist_txt(A_, B_, nm=''):
    dx, dy = sp.nsimplify(B_[0] - A_[0]), sp.nsimplify(B_[1] - A_[1]); d_ = sp.sqrt(dx ** 2 + dy ** 2)
    return f'{nm}√(({N(B_[0])} − {P(A_[0])})² + ({N(B_[1])} − {P(A_[1])})²) = √({P(dx)}² + {P(dy)}²) = √{N(dx ** 2 + dy ** 2)}' + ('' if d_ == sp.sqrt(dx ** 2 + dy ** 2) and sp.sqrt(dx ** 2 + dy ** 2).is_Pow else f' = {N(d_)}'), d_
def area_steps(pts):
    """বহুভুজের ক্ষেত্রফল: ½|x₁y₂ − x₂y₁ + …| (শীর্ষগুলো ক্রমানুসারে)"""
    n_ = len(pts); terms = [pts[i][0] * pts[(i + 1) % n_][1] - pts[(i + 1) % n_][0] * pts[i][1] for i in range(n_)]
    ex_ = ' + '.join(f'({P(pts[i][0])}·{P(pts[(i + 1) % n_][1])} − {P(pts[(i + 1) % n_][0])}·{P(pts[i][1])})' for i in range(n_))
    s_ = sum(terms); A_ = sp.Abs(sp.nsimplify(s_)) / 2
    return [f'ক্ষেত্রফল $= \\f{{1}}{{2}}|{ex_}|$', f'$= \\f{{1}}{{2}}|{" + ".join(P(t) for t in terms).replace("+ −", "− ")}| = \\f{{1}}{{2}}|{N(s_)}| = {N(A_)}$ বর্গ একক'], A_
def coord(draw, wmm=62, cap='', lim=(-1, 6, -1, 5), size=(3.2, 2.6), grid=True):
    def d_(ax):
        x0, x1, y0, y1 = lim
        if grid:
            for gx in range(int(x0), int(x1) + 1): ax.plot([gx, gx], [y0, y1], color='#e4e4e4', lw=0.5, zorder=0)
            for gy in range(int(y0), int(y1) + 1): ax.plot([x0, x1], [gy, gy], color='#e4e4e4', lw=0.5, zorder=0)
        arrow(ax, (x0, 0), (x1, 0), lw=1, head=0.08); arrow(ax, (0, y0), (0, y1), lw=1, head=0.08)
        lab(ax, (x1, 0), 'X', 0, -0.35, fs=9); lab(ax, (0, y1), 'Y', -0.3, 0, fs=9); lab(ax, (0, 0), 'O', -0.25, -0.3, fs=9)
        draw(ax); ax.set_xlim(x0 - 0.3, x1 + 0.3); ax.set_ylim(y0 - 0.3, y1 + 0.3)
    fig(d_, wmm, cap, size)
def dot(ax, p_, t_='', dx=0.3, dy=0.3, fs=9):
    ax.plot(p_[0], p_[1], 'ko', ms=3.2, zorder=5)
    if t_: lab(ax, p_, t_, dx, dy, fs)
# ---------- অন্তরীকরণ ----------
DX = '\\\\f{d}{dx}'
DYDX = '\\\\f{dy}{dx}'
XI = sp.Symbol('x', positive=True)
def chk_int(f_, F_):
    """F_ এর অন্তরজ f_ কিনা (কয়েকটি বিন্দুতে সংখ্যাগত যাচাইও)"""
    dd = sp.diff(F_, XI) - f_
    if sp.simplify(dd) == 0: return True
    for v in (0.3, 0.7, 1.3):
        assert abs(complex(dd.subs(XI, v).evalf())) < 1e-9, (f_, F_, v)
    return True
