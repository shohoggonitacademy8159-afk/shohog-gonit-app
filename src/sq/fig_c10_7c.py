# এসএসসি সাধারণ গণিত অধ্যায় ৭ (ব্যবহারিক জ্যামিতি) — বোর্ড সৃজনশীলের অঙ্কন চিত্র (মাপমতো, অঙ্কনের চিহ্নসহ) → www/qimg/<n>_*.png
# সাদা-কালো। মোটা রেখা = নির্ণেয় চিত্র, সরু রেখা/চাপ = অঙ্কনের চিহ্ন, ড্যাশ = সহায়ক রেখা। লেবেল শুধু ইংরেজি অক্ষরে (matplotlib বাংলা যুক্তাক্ষর ঠিক দেখায় না)।
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, os, math
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'www', 'qimg') + '/'
plt.rcParams.update({'font.family': 'DejaVu Serif', 'mathtext.fontset': 'dejavuserif'})
V = lambda *a: np.array(a, dtype=float)
U = lambda deg: V(math.cos(math.radians(deg)), math.sin(math.radians(deg)))
def new(): f, ax = plt.subplots(figsize=(5, 3.6), dpi=160); ax.set_aspect('equal'); ax.axis('off'); return f, ax
def save(f, ax, name, pad=.45):
    ax.relim(); ax.autoscale_view(); x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim(); ax.set_xlim(x0 - pad, x1 + pad); ax.set_ylim(y0 - pad, y1 + pad)
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad; s = 5.2 / max(w, h * 1.25); f.set_size_inches(max(w * s, 2.2), max(h * s, 1.6))
    f.savefig(OUT + name + '.png', bbox_inches='tight', pad_inches=.04, facecolor='white'); plt.close(f)
def L(ax, a, b, lw=2.0, ls='-'): ax.plot([a[0], b[0]], [a[1], b[1]], color='k', lw=lw, ls=ls, solid_capstyle='round')
def thin(ax, a, b): L(ax, a, b, .9)
def dash(ax, a, b): L(ax, a, b, .85, (0, (4, 3)))
def arc(ax, c, r, t1, t2, lw=.9):
    t = np.radians(np.linspace(t1, t2, 60)); ax.plot(c[0] + r * np.cos(t), c[1] + r * np.sin(t), color='k', lw=lw)
def mark(ax, c, p, span=16):
    """c কেন্দ্র থেকে p বিন্দুর উপর দিয়ে কম্পাসের ছোট চাপ"""
    d = p - c; r = np.hypot(*d); t = math.degrees(math.atan2(d[1], d[0])); arc(ax, c, r, t - span / 2, t + span / 2)
def lab(ax, p, s, dx=0, dy=0, fs=12, it=True): ax.text(p[0] + dx, p[1] + dy, s, fontsize=fs, ha='center', va='center', style='italic' if it else 'normal')
def dot(ax, p): ax.plot(*p, 'ko', ms=2.6)
def ang(ax, v, t1, t2, r=.6, s='', rr=None, fs=10):
    arc(ax, v, r, t1, t2, .9)
    if s: m = (t1 + t2) / 2; lab(ax, v + U(m) * (rr or r + .32), s, fs=fs, it=False)
def right2(ax, v, p1, p2, s=.28):
    a = (p1 - v) / np.hypot(*(p1 - v)) * s; b = (p2 - v) / np.hypot(*(p2 - v)) * s
    ax.plot([v[0] + a[0], v[0] + a[0] + b[0], v[0] + b[0]], [v[1] + a[1], v[1] + a[1] + b[1], v[1] + b[1]], color='k', lw=.9)
def right(ax, v, t, s=.28):
    a, b = U(t) * s, U(t + 90) * s; ax.plot([v[0] + a[0], v[0] + a[0] + b[0], v[0] + b[0]], [v[1] + a[1], v[1] + a[1] + b[1], v[1] + b[1]], color='k', lw=.9)
def ticks(ax, a, b, n=1, s=.13):
    m = (a + b) / 2; d = (b - a) / np.hypot(*(b - a)); nr = V(-d[1], d[0]) * s
    for j in range(n): o = d * (j - (n - 1) / 2) * .1; L(ax, m + o - nr, m + o + nr, .9)
def perp_bis(ax, p, q, k=.72, ext=.6, draw=True):
    """pq এর লম্বসমদ্বিখণ্ডক: p ও q থেকে k·|pq| ব্যাসার্ধে দুই পাশে চাপ, ছেদবিন্দু দিয়ে রেখা। ফেরত: (মধ্যবিন্দু, একক লম্ব দিক)"""
    m = (p + q) / 2; d = q - p; n = V(-d[1], d[0]) / np.hypot(*d); h = math.sqrt((k * np.hypot(*d)) ** 2 - (np.hypot(*d) / 2) ** 2)
    for s in (1, -1):
        X = m + s * h * n; mark(ax, p, X, 22); mark(ax, q, X, 22)
    if draw: thin(ax, m + n * (h + ext), m - n * (h + ext))
    return m, n
def seg_given(ax, a, b, s, y_lab=.28):
    """উদ্দীপকের দেওয়া রেখাংশ: দুই প্রান্তে খাড়া দাগ, মাঝে নাম"""
    L(ax, a, b, 1.8); d = (b - a) / np.hypot(*(b - a)); nr = V(-d[1], d[0]) * .16
    for p in (a, b): L(ax, p - nr, p + nr, 1.4)
    lab(ax, (a + b) / 2, s, 0, y_lab, 13)
def angle_given(ax, v, deg, s, r1=2.2, base=0):
    L(ax, v, v + U(base) * r1, 1.8); L(ax, v, v + U(base + deg) * r1, 1.8); ang(ax, v, base, base + deg, .55, s, fs=12)
def ix_circles(c1, r1, c2, r2, up=True):
    d = np.hypot(*(c2 - c1)); a = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d); h = math.sqrt(max(r1 ** 2 - a ** 2, 0)); m = c1 + a * (c2 - c1) / d
    n = V(-(c2 - c1)[1], (c2 - c1)[0]) / d; return m + h * n if up else m - h * n
def sampadya2(a, x, d):
    """ভূমি a, ভূমিসংলগ্ন সূক্ষ্মকোণ x, অপর দুই বাহুর অন্তর d (AB − AC = d): AB = (a² − d²)/(2(a cos x − d))"""
    t = (a * a - d * d) / (2 * (a * math.cos(math.radians(x)) - d)); return t
def sampadya1(a, x, s):
    """ভূমি a, ভূমিসংলগ্ন কোণ x, অপর দুই বাহুর সমষ্টি s (AB + AC = s): AB = (s² − a²)/(2(s − a cos x))"""
    return (s * s - a * a) / (2 * (s - a * math.cos(math.radians(x))))
FIGS = {}
def fig(name):
    def deco(fn): FIGS[name] = fn; return fn
    return deco
# ---------- সাধারণ অঙ্কন ----------
def equilateral(ax, s, A=V(0, 0), names=('A', 'B', 'C')):
    B = A + V(s, 0); C = A + V(s / 2, s * math.sqrt(3) / 2)
    L(ax, A, B); L(ax, A, C); L(ax, B, C); mark(ax, A, C, 26); mark(ax, B, C, 26)
    lab(ax, A, names[0], -.25, -.2); lab(ax, B, names[1], .25, -.2); lab(ax, C, names[2], 0, .3)
    for p, q in ((A, B), (B, C), (A, C)): ticks(ax, p, q, 1)
    return A, B, C
def square(ax, s, A=V(0, 0)):
    B = A + V(s, 0); D = A + V(0, s); C = A + V(s, s)
    # A বিন্দুতে লম্ব: A এর দুই পাশে সমান দূরত্বে P, Q নিয়ে লম্বসমদ্বিখণ্ডক
    P, Q = A - V(.9, 0), A + V(.9, 0); dash(ax, A - V(1.3, 0), A); dot(ax, P); mark(ax, P, A + V(0, 1.6), 24); mark(ax, Q, A + V(0, 1.6), 24)
    thin(ax, A, A + V(0, s + .7)); lab(ax, A + V(0, s + .85), 'X', fs=10)
    mark(ax, A, D, 30); mark(ax, B, C, 26); mark(ax, D, C, 26)
    for p, q in ((A, B), (B, C), (C, D), (D, A)): L(ax, p, q)
    right(ax, A, 0); lab(ax, A, 'A', -.22, -.22); lab(ax, B, 'B', .22, -.22); lab(ax, C, 'C', .22, .2); lab(ax, D, 'D', -.25, .15)
    return A, B, C, D
def tri_diff(ax, a, x, d, nm=('A', 'B', 'C', 'D', 'E', 'F')):
    """সম্পাদ্য ২: ভূমি a, ভূমিসংলগ্ন সূক্ষ্মকোণ x, অপর দুই বাহুর অন্তর d"""
    A_, B_, C_, D_, E_, F_ = nm; B = V(0, 0); C = V(a, 0); u = U(x); t = sampadya2(a, x, d); A = t * u; D = d * u
    thin(ax, B, C + V(.8, 0)); lab(ax, C + V(1, 0), E_, fs=10)
    thin(ax, B, u * (t + .9)); lab(ax, u * (t + 1.1), F_, fs=10)
    ang(ax, B, 0, x, .7, f'{x}°' if isinstance(x, int) else f'{x:g}°', rr=1.15 + (.4 if x < 40 else 0))
    dot(ax, D); lab(ax, D, D_, .05, .32); dash(ax, D, C)
    perp_bis(ax, D, C, .75, .5)
    L(ax, B, C); L(ax, B, A); L(ax, A, C)
    lab(ax, A, A_, -.32, .22); lab(ax, B, B_, -.25, -.2); lab(ax, C, C_, .05, -.3)
    return A, B, C, D
def tri_sum(ax, a, x, s, nm=('P', 'Q', 'R', 'D', 'X', 'Y')):
    """সম্পাদ্য ১: ভূমি a, ভূমিসংলগ্ন কোণ x, অপর দুই বাহুর সমষ্টি s"""
    A_, B_, C_, D_, X_, Y_ = nm; B = V(0, 0); C = V(a, 0); u = U(x); t = sampadya1(a, x, s); A = t * u; D = s * u
    thin(ax, B, C + V(.8, 0)); lab(ax, C + V(1, 0), X_, fs=10)
    thin(ax, B, u * (s + .6)); lab(ax, u * (s + .8), Y_, fs=10)
    ang(ax, B, 0, x, .7, f'{x}°', rr=1.15)
    dot(ax, D); lab(ax, D, D_, -.25, .15); dash(ax, D, C)
    perp_bis(ax, D, C, .72, .5)
    L(ax, B, C); L(ax, B, A); L(ax, A, C)
    lab(ax, A, A_, -.28, .12); lab(ax, B, B_, -.25, -.2); lab(ax, C, C_, .1, -.3)
    return A, B, C, D
def para_diag(ax, p, q, deg, kind='para'):
    k_ = .62
    """কর্ণ p, q ও অন্তর্ভুক্ত কোণ deg: AC = p, O মধ্যবিন্দু, O তে deg কোণে রেখা, OB = OD = q/2"""
    A = V(0, 0); C = V(p, 0); O = V(p / 2, 0); D = O + U(deg) * q / 2; B = O - U(deg) * q / 2
    perp_bis(ax, A, C, k_, .3, draw=(kind == 'rhombus'))
    if kind != 'rhombus':
        thin(ax, O - U(deg) * (q / 2 + .7), O + U(deg) * (q / 2 + .7)); ang(ax, O, 180, 180 + deg, .55, f'{deg}°', rr=1.0)
    else: right(ax, O, 90)
    mark(ax, O, B, 26); mark(ax, O, D, 26); dash(ax, B, D); dash(ax, A, C)
    for X, Y in ((A, B), (B, C), (C, D), (D, A)): L(ax, X, Y)
    dot(ax, O); lab(ax, O, 'O', .3 if kind != 'rhombus' else .28, .22 if kind != 'rhombus' else -.22)
    lab(ax, A, 'A', -.28, 0); lab(ax, C, 'C', .28, 0); lab(ax, B, 'B', -.1 if kind != 'rhombus' else 0, -.3); lab(ax, D, 'D', .1 if kind != 'rhombus' else 0, .3)
    return A, B, C, D, O
# ================= সিলেট ২০২৫, প্রশ্ন ৪ =================
@fig('sy25_4s')
def _(ax):
    seg_given(ax, V(0, 1.4), V(6, 1.4), 'a'); seg_given(ax, V(0, 0), V(2, 0), 'c'); angle_given(ax, V(3.2, -.2), 25, 'x', 2.6)
@fig('sy25_4k')
def _(ax): equilateral(ax, 5)
@fig('sy25_4kh')
def _(ax): tri_diff(ax, 6, 25, 2)
@fig('sy25_4g')
def _(ax):
    x, h, s = 25, 2, 8; B = V(0, 0); u = U(x); AB = h / math.sin(math.radians(x)); A = AB * u; D = s * u
    foot = V(A[0], 0); HC = math.sqrt((s - AB) ** 2 - h ** 2); C = V(A[0] + HC, 0); C2 = V(A[0] - HC, 0)
    thin(ax, V(-.9, 0), V(9.3, 0)); lab(ax, V(-1.1, 0), 'X', fs=10); lab(ax, V(9.5, 0), 'Y', fs=10)
    P = V(8.4, 0); Q = V(8.4, h); thin(ax, P, Q); right(ax, P, 90); lab(ax, P, 'P', .05, -.3); lab(ax, Q, 'Q', .25, .15); mark(ax, P, Q, 30)
    thin(ax, V(-.6, h), V(9.3, h)); lab(ax, V(9.5, h), 'M', fs=10); lab(ax, V(-.8, h), 'N', fs=10)
    thin(ax, B, u * (s + .5)); lab(ax, u * (s + .7), 'Z', fs=10); ang(ax, B, 0, x, .8, f'{x}°', rr=1.25)
    dot(ax, D); lab(ax, D, 'D', -.15, .3); mark(ax, B, D, 10)
    r = s - AB; arc(ax, A, r, -100, -15)
    L(ax, B, C); L(ax, B, A); L(ax, A, C); dash(ax, A, foot); right(ax, foot, 0, .22)
    lab(ax, A, 'A', -.25, .3); lab(ax, B, 'B', -.15, -.32); lab(ax, C, 'C', .1, -.32); lab(ax, foot, 'H', 0, -.32, 10)
    dot(ax, C2); lab(ax, C2, "C'", 0, -.32, 10)
# ================= ময়মনসিংহ ২০২৬, প্রশ্ন ৪ =================
@fig('my26_4s')
def _(ax):
    seg_given(ax, V(0, 1.6), V(7.5, 1.6), 'P'); seg_given(ax, V(0, 0), V(5, 0), 'Q'); angle_given(ax, V(6.2, -.9), 55, 'x', 1.9)
@fig('my26_4k')
def _(ax): equilateral(ax, 10 / 3)
@fig('my26_4kh')
def _(ax):
    A = V(0, 0); B = V(5.5, 0); O = ix_circles(A, 3.75, B, 2.5); C = 2 * O - A; D = 2 * O - B
    mark(ax, A, O, 22); mark(ax, B, O, 26); dash(ax, A, C); dash(ax, B, D); mark(ax, O, C, 24); mark(ax, O, D, 24)
    for X, Y in ((A, B), (B, C), (C, D), (D, A)): L(ax, X, Y)
    dot(ax, O); lab(ax, O, 'O', .42, -.12); lab(ax, A, 'A', -.25, -.2); lab(ax, B, 'B', .25, -.2); lab(ax, C, 'C', .25, .2); lab(ax, D, 'D', -.25, .2)
@fig('my26_4g')
def _(ax):
    r = 3; O = V(0, 0); A = U(62.5) * r; B = U(-62.5) * r; P = V(r / math.cos(math.radians(62.5)), 0)
    arc(ax, O, r, 0, 360, 1.6); L(ax, O, A, 1.2); L(ax, O, B, 1.2); L(ax, A, P); L(ax, B, P)
    thin(ax, A, A + (A - P) * .25); thin(ax, B, B + (B - P) * .25)
    right2(ax, A, O, P, .3); right2(ax, B, O, P, .3)
    ang(ax, O, -62.5, 62.5, .55, '125°', rr=1.0); ang(ax, P, 180 - 27.5, 180 + 27.5, .9, '55°', rr=1.4)
    dot(ax, O); lab(ax, O, 'O', -.3, 0); lab(ax, A, 'A', -.35, .2); lab(ax, B, 'B', -.35, -.2); lab(ax, P, 'P', .3, 0)
# ================= রাজশাহী ২০২৬, প্রশ্ন ৫ =================
@fig('rj26_5k')
def _(ax):
    O = V(0, 0); r = 2; L(ax, O, V(4.2, 0)); lab(ax, V(4.4, 0), 'A', fs=11)
    arc(ax, O, r, -8, 135); Bp = U(0) * r; Cp = U(60) * r; Dp = U(120) * r
    for p, s in ((Bp, 'B'), (Cp, 'C'), (Dp, 'D')): dot(ax, p); lab(ax, p, s, .22 if s != 'D' else -.25, .2 if s != 'B' else -.25, 10)
    mark(ax, Bp, Cp, 24); mark(ax, Cp, Dp, 24)
    E = U(90) * 3.6; mark(ax, Cp, E, 20); mark(ax, Dp, E, 20); L(ax, O, U(90) * 4.0, 1.1); lab(ax, U(90) * 4.2, 'E', fs=11)
    G = U(90) * r; dot(ax, G)
    F = U(105) * 3.9; mark(ax, G, U(105) * 3.1, 22); mark(ax, Dp, U(105) * 3.1, 22); L(ax, O, U(105) * 4.3); lab(ax, U(105) * 4.5, 'F', fs=11)
    ang(ax, O, 0, 105, .6, '105°', rr=1.05); lab(ax, O, 'O', 0, -.3)
@fig('rj26_5kh')
def _(ax):
    D = V(0, 0); E = V(11, 0); a1, a2 = 37.5, 30
    t = 11 * math.sin(math.radians(a2)) / math.sin(math.radians(180 - a1 - a2)); A = t * U(a1)
    Bx = (A[0] ** 2 + A[1] ** 2) / (2 * A[0]); B = V(Bx, 0); C = V(11 - ((11 - A[0]) ** 2 + A[1] ** 2) / (2 * (11 - A[0])), 0)
    thin(ax, D - V(.5, 0), E + V(.5, 0)); L(ax, D, E, 1.0)
    thin(ax, D, A); thin(ax, E, A); ang(ax, D, 0, a1, .9, '37.5°', rr=1.55, fs=9); ang(ax, E, 180 - a2, 180, .9, '30°', rr=1.45, fs=9)
    perp_bis(ax, A, D, .62, .25); perp_bis(ax, A, E, .62, .25)
    L(ax, A, B); L(ax, A, C); L(ax, B, C)
    lab(ax, A, 'A', 0, .32); lab(ax, D, 'D', -.15, -.32); lab(ax, E, 'E', .15, -.32); lab(ax, B, 'B', -.2, -.34); lab(ax, C, 'C', .2, -.34)
    ang(ax, B, 0, math.degrees(math.atan2(A[1] - B[1], A[0] - B[0])), .45, '75°', rr=.9, fs=9)
    ang(ax, C, math.degrees(math.atan2(A[1] - C[1], A[0] - C[0])), 180, .45, '60°', rr=.9, fs=9)
@fig('rj26_5g')
def _(ax):
    y = 3.9; P = V(0, y); Q = V(11, y); M = V(5.5, y); L(ax, P, Q, 1.4)
    perp_bis(ax, P, Q, .54, 0, draw=False); perp_bis(ax, P, M, .58, 0, draw=False); perp_bis(ax, M, Q, .58, 0, draw=False)
    for k in range(5): p = V(11 * k / 4, y); L(ax, p - V(0, .16), p + V(0, .16), 1.1)
    lab(ax, P, 'P', -.35, 0); lab(ax, Q, 'Q', .35, 0); lab(ax, V(11 / 8, y), '2.75', 0, .38, 9, False)
    square(ax, 2.75, V(4.1, -3.6))
@fig('rj26_5s')
def _(ax): angle_given(ax, V(0, 0), 75, 'x', 2.3); angle_given(ax, V(3.2, 0), 60, 'y', 2.3)
# ================= কুমিল্লা ২০২৬, প্রশ্ন ৪ =================
@fig('cu26_4k')
def _(ax):
    P = V(0, 0); Q = V(11, 0); L(ax, P, Q, 1.4); lab(ax, P, 'P', -.3, 0); lab(ax, Q, 'Q', .3, 0)
    w = U(-28); k = 1.6; thin(ax, P, w * (3 * k + .6)); pts = [w * k * i for i in (1, 2, 3)]
    for i, p in enumerate(pts): mark(ax, pts[i - 1] if i else P, p, 18); dot(ax, p)
    for i, p in enumerate(pts): lab(ax, p, ('M₁', 'M₂', 'M₃')[i], -.1, -.32, 9, False)
    dash(ax, pts[2], Q); X = [P + (Q - P) * i / 3 for i in (1, 2)]
    for p, x in zip(pts[:2], X): dash(ax, p, x); dot(ax, x)
    lab(ax, X[0], 'S', 0, .3, 10); lab(ax, X[1], 'T', 0, .3, 10)
    equilateral(ax, 11 / 3, V(3.65, 1.3))
@fig('cu26_4s')
def _(ax):
    seg_given(ax, V(0, 1.5), V(10, 1.5), 'a'); seg_given(ax, V(0, 0), V(3, 0), 'd'); angle_given(ax, V(4.6, -.3), 35, 'x', 3.0)
@fig('cu26_4kh')
def _(ax): tri_diff(ax, 10, 35, 3)
@fig('cu26_4g')
def _(ax): para_diag(ax, 8, 6, 40)
# ================= চট্টগ্রাম ২০২৬, প্রশ্ন ৪ =================
@fig('ct26_4k')
def _(ax): square(ax, 3)
@fig('ct26_4kh')
def _(ax):
    A, B, C, D = tri_sum(ax, 5, 45, 7)
    # 45° অঙ্কন: Q বিন্দুতে লম্ব এঁকে সমদ্বিখণ্ডন
    r = 1.3; arc(ax, B, r, 0, 95); dot(ax, V(0, r)); thin(ax, B, V(0, 2.2)); right(ax, B, 0, .22)
    mark(ax, V(r, 0), U(45) * 2.0, 18); mark(ax, V(0, r), U(45) * 2.0, 18)
@fig('ct26_4g')
def _(ax): para_diag(ax, 7, 5, 90, 'rhombus')
if __name__ == '__main__':
    for k, fn in FIGS.items():
        f, ax = new(); fn(ax); save(f, ax, k)
    print('c10_7 construction figs', len(FIGS))
