# এসএসসি সাধারণ গণিত ২০২৫ (ঢাকা, ময়মনসিংহ, রাজশাহী) — সমাধানের চিত্র। সাদা-কালো।
# জ্যামিতি: মোটা রেখা = মূল চিত্র, সরু/ড্যাশ = অঙ্কন (প্রমাণের জন্য আঁকা রেখা), ছোট চাপ = কম্পাসের চিহ্ন।
# উদ্দীপকের চিত্র কেবল যেখানে মূল প্রশ্নে আছে: dh25_4s, dh25_9s1/2, rj25_5s (my25_6 আগেই আছে)।
import math, numpy as np
from fig_c10_7c import (plt, V, U, new, save, L, thin, dash, arc, mark, lab, dot, ang, right2, right, ticks, perp_bis,
                        tri_sum, square, para_diag, ix_circles, OUT)
FIGS = {}
def fig(name):
    def deco(fn): FIGS[name] = fn; return fn
    return deco
def poly(ax, pts, lw=2.0):
    for i in range(len(pts)): L(ax, pts[i], pts[(i + 1) % len(pts)], lw)
def circ(ax, c, r, lw=1.8): arc(ax, c, r, 0, 360, lw)
def names(ax, items, fs=12):
    for p, s, dx, dy in items: lab(ax, p, s, dx, dy, fs)
def angmark(ax, v, p1, p2, r=.4, s='', fs=10, rr=None, n=1):
    """v শীর্ষে p1 থেকে p2 দিকে কোণের চাপ (ছোট কোণ)"""
    t1 = math.degrees(math.atan2(*(p1 - v)[::-1])); t2 = math.degrees(math.atan2(*(p2 - v)[::-1]))
    d = (t2 - t1) % 360
    if d > 180: t1, t2, d = t2, t1, 360 - d
    for k in range(n): arc(ax, v, r + .07 * k, t1, t1 + d, .9)
    if s: m = t1 + d / 2; lab(ax, v + U(m) * (rr or r + .3), s, fs=fs, it=False)
def mid(a, b): return (a + b) / 2
def line_circle(p, d, c, r):
    d = d / np.hypot(*d); f = p - c; b = 2 * f @ d; cc = f @ f - r * r; s = math.sqrt(b * b - 4 * cc)
    return p + d * (-b - s) / 2, p + d * (-b + s) / 2
# ======================= ঢাকা ২০২৫ =======================
DM, DN, DF = V(1.3, 2.2), V(0, 0), V(2.8, 0)
@fig('dh25_4s')   # উদ্দীপক (মূল প্রশ্নের মতো)
def _(ax):
    P, Q, R = mid(DM, DN), mid(DM, DF), mid(DN, DF); poly(ax, [DM, DN, DF], 1.6)
    for a, b in ((DM, P), (P, DN)): ticks(ax, a, b, 1)
    for a, b in ((DM, Q), (Q, DF)): ticks(ax, a, b, 2)
    for a, b in ((DN, R), (R, DF)): ticks(ax, a, b, 3, .1)
    names(ax, ((DM, 'M', 0, .22), (DN, 'N', -.22, -.05), (DF, 'F', .22, -.05), (P, 'P', -.25, .05), (Q, 'Q', .25, .05), (R, 'R', 0, -.25)))
@fig('dh25_4k')   # 60° এর পূরক কোণ (30°): O তে লম্ব OA, 60° কোণ ∠BOC, বাকি ∠AOC = 30°
def _(ax):
    O, B, B2 = V(0, 0), V(3.2, 0), V(-1.6, 0); L(ax, B2, B, 1.6); r = 1.0
    P1, P2 = V(-r, 0), V(r, 0); dot(ax, P1); dot(ax, P2); X = V(0, 1.9); mark(ax, P1, X, 18); mark(ax, P2, X, 18); A = V(0, 3.0); L(ax, O, A, 1.6); right(ax, O, 0, .2)
    rr = 1.7; arc(ax, O, rr, -6, 100); Pq = V(rr, 0); Q = U(60) * rr; mark(ax, Pq, Q, 24); C = U(60) * 3.1; L(ax, O, C, 1.6); dot(ax, Q)
    angmark(ax, O, B, C, .55, '60°', rr=.95); angmark(ax, O, C, A, .75, '30°', rr=1.12)
    names(ax, ((O, 'O', -.05, -.3), (B, 'B', .15, -.25), (B2, "B'", -.15, -.25), (A, 'A', -.25, .1), (C, 'C', .15, .2), (Q, 'Q', .3, -.05), (Pq, 'P', .15, -.25)))
    dot(ax, Pq)
@fig('dh25_4kh')   # মধ্যমা MR কে S পর্যন্ত বর্ধিত, RS = MR
def _(ax):
    R = mid(DN, DF); S = 2 * R - DM; poly(ax, [DM, DN, DF]); L(ax, DM, R, 1.4); dash(ax, R, S); dash(ax, DF, S)
    ticks(ax, DN, R, 1); ticks(ax, R, DF, 1); ticks(ax, DM, R, 2); ticks(ax, R, S, 2)
    angmark(ax, R, DM, DN, .3); angmark(ax, R, S, DF, .3)
    names(ax, ((DM, 'M', 0, .22), (DN, 'N', -.22, -.05), (DF, 'F', .22, .05), (R, 'R', -.05, -.3), (S, 'S', 0, -.25)))
@fig('dh25_4g')   # PQ কে S পর্যন্ত বর্ধিত, QS = PQ
def _(ax):
    P, Q = mid(DM, DN), mid(DM, DF); S = 2 * Q - P; poly(ax, [DM, DN, DF]); L(ax, P, Q, 1.4); dash(ax, Q, S); dash(ax, DF, S)
    ticks(ax, DM, P, 1); ticks(ax, P, DN, 1); ticks(ax, DM, Q, 2); ticks(ax, Q, DF, 2); ticks(ax, P, Q, 3, .1); ticks(ax, Q, S, 3, .1)
    angmark(ax, Q, DM, P, .28); angmark(ax, Q, S, DF, .28)
    names(ax, ((DM, 'M', 0, .22), (DN, 'N', -.22, -.05), (DF, 'F', .22, -.05), (P, 'P', -.25, .05), (Q, 'Q', .05, .28), (S, 'S', .22, .1)))
@fig('dh25_5k')   # বৃত্তের P বিন্দুতে স্পর্শক
def _(ax):
    O = V(0, 0); r = 2.0; circ(ax, O, r); P = U(30) * r; L(ax, O, P, 1.4); dot(ax, O)
    d = U(30); C, D = P - d * 1.0, P + d * 1.0; dash(ax, P, P + d * 1.1); dot(ax, C); dot(ax, D)
    mark(ax, P, C, 40); mark(ax, P, D, 40)
    perp_bis(ax, C, D, .85, 1.2); t = V(-d[1], d[0]); L(ax, P - t * 2.3, P + t * 2.3, 1.8)
    right(ax, P, 30 + 90, .22)
    names(ax, ((O, 'O', -.25, -.15), (P, 'P', .1, -.32), (C, 'C', 0, -.28), (D, 'D', .15, -.28), (P + t * 2.3, 'T', .2, .1), (P - t * 2.3, "T'", .2, -.1)))
    lab(ax, mid(O, P) - U(30) * .2, '5 cm', -.2, .3, 10, False)
# বৃত্তস্থ চতুর্ভুজ MNPQ, কেন্দ্র C, কর্ণ NQ ⊥ MP (R বিন্দুতে)
_C5, _r5, _R5 = V(0, 0), 2.0, V(.35, -.25)
_M5, _P5 = line_circle(_R5, U(10), _C5, _r5); _Q5, _N5 = line_circle(_R5, U(100), _C5, _r5)
@fig('dh25_5kh')
def _(ax):
    circ(ax, _C5, _r5); poly(ax, [_M5, _N5, _P5, _Q5]); dash(ax, _C5, _N5); dash(ax, _C5, _Q5); dot(ax, _C5)
    angmark(ax, _M5, _N5, _Q5, .35); angmark(ax, _P5, _N5, _Q5, .35, n=2)
    names(ax, ((_C5, 'C', -.25, .05), (_M5, 'M', -.3, 0), (_N5, 'N', 0, .28), (_P5, 'P', .3, 0), (_Q5, 'Q', 0, -.28)))
@fig('dh25_5g')
def _(ax):
    circ(ax, _C5, _r5); poly(ax, [_M5, _N5, _P5, _Q5], 1.4); L(ax, _N5, _Q5, 1.6); L(ax, _M5, _P5, 1.6); dot(ax, _C5)
    for p in (_M5, _N5, _P5, _Q5): dash(ax, _C5, p)
    right(ax, _R5, 10, .2); angmark(ax, _C5, _N5, _M5, .3); angmark(ax, _C5, _P5, _Q5, .3, n=2)
    names(ax, ((_C5, 'C', -.28, .02), (_R5, 'R', .25, -.25), (_M5, 'M', -.3, 0), (_N5, 'N', 0, .28), (_P5, 'P', .3, 0), (_Q5, 'Q', 0, -.28)))
@fig('dh25_6k')
def _(ax): square(ax, 5 / 1.6)
@fig('dh25_6kh')
def _(ax): tri_sum(ax, 4, 55, 8, nm=('A', 'B', 'C', 'D', 'X', 'Y'))
@fig('dh25_6g')   # a ব্যাসার্ধের বৃত্তে দুটি স্পর্শক, অন্তর্ভুক্ত কোণ 55°
def _(ax):
    O = V(0, 0); r = 2.0; circ(ax, O, r); A, B = U(62.5) * r, U(-62.5) * r; P = V(r / math.cos(math.radians(62.5)), 0)
    L(ax, O, A, 1.3); L(ax, O, B, 1.3); dot(ax, O)
    L(ax, A, P + (P - A) * .15, 1.9); L(ax, B, P + (P - B) * .15, 1.9); right2(ax, A, O, P, .2); right2(ax, B, O, P, .2)
    angmark(ax, O, A, B, .45, '125°', rr=.9); angmark(ax, P, A, B, .6, '55°', rr=1.05)
    names(ax, ((O, 'O', -.3, 0), (A, 'A', -.1, .28), (B, 'B', -.1, -.3), (P, 'P', .3, 0)))
    lab(ax, mid(O, A), 'a', -.25, .05, 11)
@fig('dh25_7')   # খুঁটি: AB দাঁড়ানো অংশ, BC ভাঙা অংশ, C তে ভূমি স্পর্শ
def _(ax):
    A, C = V(0, 0), V(4.5, 0); B = V(0, 4.5 * math.tan(math.radians(30))); L(ax, V(-.5, 0), V(5, 0), 1.0)
    L(ax, A, B, 2.2); L(ax, B, C, 2.2); dash(ax, B, B + V(0, 2 * B[1] / 1.0)); right(ax, A, 0, .22)
    angmark(ax, C, B, A, .7, '30°', rr=1.1)
    names(ax, ((A, 'A', -.25, -.2), (B, 'B', -.28, 0), (C, 'C', .2, -.22)))
    lab(ax, mid(A, C), '18 m', 0, -.3, 10, False); lab(ax, B + V(0, B[1]), 'D', -.3, 0)
@fig('dh25_8kh')   # সামান্তরিক ABCD, AB = 40, AD = 30, BD = 36
def _(ax):
    s = .1; A, B = V(0, 0), V(40, 0) * s; x = 15.05; hh = math.sqrt(900 - x * x); D = V(x, hh) * s; C = B + D; E, F = V(x * s, 0), V(C[0], 0)
    poly(ax, [A, B, C, D]); dash(ax, B, D); L(ax, A, C, 1.2); dash(ax, D, E); dash(ax, C, F); dash(ax, B, F); right(ax, E, 0, .2); right(ax, F, 90, .2)
    names(ax, ((A, 'A', -.22, -.15), (B, 'B', .05, -.28), (C, 'C', .2, .15), (D, 'D', -.2, .15), (E, 'E', 0, -.28), (F, 'F', .1, -.28)))
    lab(ax, V(2.9, 0), '40', 0, -.28, 10, False); lab(ax, mid(A, D), '30', -.3, .05, 10, False); lab(ax, mid(B, D), '36', .25, .1, 10, False)
@fig('dh25_8g')   # রম্বস, কর্ণ পরস্পর লম্বসমদ্বিখণ্ডক
def _(ax):
    s = .07; h1, h2 = 18 * s, math.sqrt(901) * s; O = V(0, 0); A, C, B, D = V(-h2, 0), V(h2, 0), V(0, -h1), V(0, h1)
    poly(ax, [A, B, C, D]); dash(ax, A, C); L(ax, B, D, 1.2); right(ax, O, 0, .18)
    names(ax, ((A, 'A', -.25, 0), (B, 'B', 0, -.25), (C, 'C', .25, 0), (D, 'D', 0, .25), (O, 'O', .2, .2)))
    lab(ax, mid(O, D), '18', -.25, 0, 10, False); lab(ax, mid(C, D), '35', .25, .2, 10, False)
@fig('dh25_9s1')   # উদ্দীপক চিত্র ১: বৃত্তে অন্তর্লিখিত 8m × 6m আয়তক্ষেত্র, বাকি অংশ গাঢ় (রেখাচ্ছায়া)
def _(ax):
    r = 5; O = V(0, 0); t = np.linspace(0, 2 * np.pi, 300); xs, ys = r * np.cos(t), r * np.sin(t)
    ax.fill(np.r_[xs, [4, 4, -4, -4, 4]], np.r_[ys, [0, 3, 3, -3, -3]], facecolor='white', hatch='---', edgecolor='#444', lw=0)
    ax.fill([-4, 4, 4, -4], [-3, -3, 3, 3], color='white', zorder=2); circ(ax, O, r, 1.6)
    poly(ax, [V(-4, -3), V(4, -3), V(4, 3), V(-4, 3)], 1.6); [ticks(ax, a, b, 2, .25) for a, b in ((V(-4, 3), V(4, 3)), (V(-4, -3), V(4, -3)))]
    lab(ax, V(0, 1.7), '8m', fs=13, it=False); lab(ax, V(-3.1, 0), '6m', fs=13, it=False)
@fig('dh25_9s2')   # উদ্দীপক চিত্র ২: সিলিন্ডার
def _(ax):
    rx, ry, h = 2.2, .55, 5.2; t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(rx * np.cos(t), h + ry * np.sin(t), 'k', lw=1.5); tb = np.linspace(np.pi, 2 * np.pi, 100); ax.plot(rx * np.cos(tb), ry * np.sin(tb), 'k', lw=1.5)
    ax.plot(rx * np.cos(tb + np.pi), ry * np.sin(tb + np.pi), 'k', lw=.8, ls=(0, (3, 3)))
    L(ax, V(-rx, 0), V(-rx, h), 1.5); L(ax, V(rx, 0), V(rx, h), 1.5); L(ax, V(rx + .6, 0), V(rx + .6, h), 1.0)
    lab(ax, V(0, h / 2), '2262 cm³', fs=13, it=False); lab(ax, V(rx + 1.5, h / 2), '20cm', fs=13, it=False)
# ---------- পরিসংখ্যানের লেখচিত্র (ছক কাগজের মতো ঘর) ----------
def graph(name, xs, ys, xlab, ylab, xt, yt, poly_=True, xlim=None, ylim=None, ann=None):
    f, ax = plt.subplots(figsize=(5.2, 3.8), dpi=160)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_xticks(xt); ax.set_yticks(yt); ax.grid(True, which='major', color='#999', lw=.6); ax.minorticks_on(); ax.grid(True, which='minor', color='#ddd', lw=.4)
    ax.plot(xs, ys, 'k-', lw=1.8, marker='o', ms=4); ax.tick_params(labelsize=8)
    ax.set_xlabel(xlab, fontsize=9); ax.set_ylabel(ylab, fontsize=9)
    for sp_ in ('top', 'right'): ax.spines[sp_].set_visible(False)
    for (x, y) in zip(xs, ys): ax.annotate(f'({x:g}, {y:g})', (x, y), textcoords='offset points', xytext=(0, 6), ha='center', fontsize=6.5)
    f.savefig(OUT + name + '.png', bbox_inches='tight', pad_inches=.05, facecolor='white'); plt.close(f)
GRAPHS = {}
GRAPHS['dh25_10g'] = dict(xs=[15.5, 25.5, 35.5, 45.5, 55.5, 65.5, 75.5], ys=[0, 6, 12, 20, 10, 2, 0], xlab='X: class mid-value', ylab='Y: frequency',
                         xt=[15.5, 25.5, 35.5, 45.5, 55.5, 65.5, 75.5], yt=range(0, 25, 4), xlim=(10, 80), ylim=(0, 24))
GRAPHS['dh25_11g'] = dict(xs=[54, 59, 64, 69, 74, 79, 84, 89, 94, 99], ys=[1, 3, 6, 9, 13, 18, 25, 27, 29, 30], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[49, 54, 59, 64, 69, 74, 79, 84, 89, 94, 99], yt=range(0, 33, 3), xlim=(48, 101), ylim=(0, 32))
GRAPHS['my25_10g'] = dict(xs=[48, 53, 58, 63, 68, 73, 78, 83], ys=[0, 8, 12, 20, 10, 6, 4, 0], xlab='X: class mid-value', ylab='Y: frequency',
                         xt=[48, 53, 58, 63, 68, 73, 78, 83], yt=range(0, 25, 4), xlim=(45, 86), ylim=(0, 24))
GRAPHS['my25_11g'] = dict(xs=[39, 43, 47, 51, 55, 59, 63, 67], ys=[0, 5, 12, 30, 45, 59, 67, 70], xlab='X: upper class limit (kg)', ylab='Y: cumulative frequency',
                         xt=[39, 43, 47, 51, 55, 59, 63, 67], yt=range(0, 81, 10), xlim=(37, 69), ylim=(0, 80))
GRAPHS['rj25_10g'] = dict(xs=[41, 46, 51, 56, 61, 66, 71, 76], ys=[0, 4, 11, 13, 19, 8, 5, 0], xlab='X: class mid-value (marks)', ylab='Y: frequency',
                         xt=[41, 46, 51, 56, 61, 66, 71, 76], yt=range(0, 23, 2), xlim=(38, 79), ylim=(0, 22))
GRAPHS['rj25_11g'] = dict(xs=[30, 40, 50, 60, 70, 80, 90, 100], ys=[0, 4, 10, 18, 30, 39, 46, 50], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[30, 40, 50, 60, 70, 80, 90, 100], yt=range(0, 56, 5), xlim=(27, 103), ylim=(0, 55))
# ======================= ময়মনসিংহ ২০২৫ =======================
TA, TB, TC = V(1.0, 2.3), V(0, 0), V(3.0, 0)
@fig('my25_4k')   # বহিঃস্থ কোণ: BC কে D পর্যন্ত বর্ধিত, CE ∥ BA
def _(ax):
    D = V(4.4, 0); E = TC + (TA - TB) / np.hypot(*(TA - TB)) * 1.6; poly(ax, [TA, TB, TC]); L(ax, TC, D, 1.6); dash(ax, TC, E)
    angmark(ax, TA, TB, TC, .35, '1', fs=9, rr=.6); angmark(ax, TB, TC, TA, .35, '2', fs=9, rr=.6)
    angmark(ax, TC, TA, E, .32, '3', fs=9, rr=.6); angmark(ax, TC, E, D, .5, '4', fs=9, rr=.8)
    names(ax, ((TA, 'A', 0, .25), (TB, 'B', -.22, -.12), (TC, 'C', 0, -.28), (D, 'D', .2, -.15), (E, 'E', .2, .1)))
@fig('my25_4kh')   # D, E মধ্যবিন্দু; DE কে F পর্যন্ত বর্ধিত, EF = DE
def _(ax):
    D, E = mid(TA, TB), mid(TA, TC); F = 2 * E - D; poly(ax, [TA, TB, TC]); L(ax, D, E, 1.4); dash(ax, E, F); dash(ax, TC, F)
    ticks(ax, TA, D, 1); ticks(ax, D, TB, 1); ticks(ax, TA, E, 2); ticks(ax, E, TC, 2)
    angmark(ax, E, TA, D, .25); angmark(ax, E, F, TC, .25)
    names(ax, ((TA, 'A', 0, .25), (TB, 'B', -.22, -.12), (TC, 'C', .2, -.12), (D, 'D', -.25, .05), (E, 'E', .02, .28), (F, 'F', .22, .1)))
@fig('my25_4g')   # ∠B ও ∠C এর সমদ্বিখণ্ডক O বিন্দুতে
def _(ax):
    poly(ax, [TA, TB, TC])
    def bis(v, p, q): d = (p - v) / np.hypot(*(p - v)) + (q - v) / np.hypot(*(q - v)); return d / np.hypot(*d)
    b1, b2 = bis(TB, TA, TC), bis(TC, TA, TB); t = np.linalg.solve(np.array([b1, -b2]).T, TC - TB); O = TB + b1 * t[0]
    L(ax, TB, O, 1.3); L(ax, TC, O, 1.3); dot(ax, O)
    angmark(ax, TB, TC, O, .5, n=1); angmark(ax, TB, O, TA, .62, n=1); angmark(ax, TC, O, TB, .42, n=2); angmark(ax, TC, TA, O, .52, n=2)
    names(ax, ((TA, 'A', 0, .25), (TB, 'B', -.22, -.12), (TC, 'C', .2, -.12), (O, 'O', 0, .26)))
@fig('my25_5k')
def _(ax): para_diag(ax, 4.5, 4.5, 90, 'rhombus')
@fig('my25_5kh')   # 3, 5, 6 বাহুর ত্রিভুজ ও বহির্বৃত্ত
def _(ax):
    s = .8; B, C = V(0, 0), V(6 * s, 0); A = ix_circles(B, 3 * s, C, 5 * s); L(ax, V(-.4, 0), C + V(.5, 0), .9)
    mark(ax, B, A, 26); mark(ax, C, A, 22); poly(ax, [A, B, C])
    Pm, n1 = perp_bis(ax, A, B, .8, 1.3); Qm, n2 = perp_bis(ax, B, C, .65, 1.6)
    O = V(C[0] / 2, 0); t = (O[0] - Pm[0]) / n1[0]; O = Pm + n1 * t; r = np.hypot(*(O - B)); circ(ax, O, r, 1.4); dot(ax, O)
    names(ax, ((A, 'A', -.1, .28), (B, 'B', -.28, -.12), (C, 'C', .28, -.12), (O, 'O', .25, -.15)))
    lab(ax, mid(B, C), '6', -1.2, -.25, 10, False); lab(ax, mid(A, B), '3', -.25, 0, 10, False); lab(ax, mid(A, C), '5', .25, .1, 10, False)
@fig('my25_5g')   # রম্বস: বাহু 3.5, একটি কোণ 75°
def _(ax):
    a = 3.5 * .8; A = V(0, 0); B = V(a, 0); D = U(75) * a; C = B + D; L(ax, V(-.4, 0), B + V(.5, 0), .9)
    r = .9; arc(ax, A, r, -5, 100); thin(ax, A, U(90) * (a + .4)); thin(ax, A, U(60) * 1.4); mark(ax, U(90) * r, U(75) * 1.5, 16); mark(ax, U(60) * r, U(75) * 1.5, 16)
    thin(ax, A, U(75) * (a + .5)); mark(ax, A, D, 26); mark(ax, B, C, 22); mark(ax, D, C, 22); poly(ax, [A, B, C, D])
    angmark(ax, A, B, D, .45, '75°', rr=1.35); right(ax, A, 0, .18)
    names(ax, ((A, 'A', -.25, -.2), (B, 'B', .2, -.25), (C, 'C', .25, .1), (D, 'D', -.25, .1)))
# ময়মনসিংহ ৬: উদ্দীপকের মতো বৃত্ত (কেন্দ্র O), বাইরের বিন্দু E থেকে স্পর্শক EA ও ED
_O6, _r6 = V(0, 0), 1.6; _E6 = V(-1.9 * 1.6, 0); _ta = 180 - math.degrees(math.acos(_r6 / 1.9 / 1.6 * 1.0))
_A6, _D6 = _O6 + U(_ta) * _r6, _O6 + U(-_ta) * _r6; _B6, _C6 = U(48) * _r6, U(-42) * _r6
@fig('my25_6k')   # ব্যাস AB বৃহত্তম জ্যা: ব্যাস PQ, অন্য জ্যা CD
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); P, Q = U(200) * r, U(20) * r; C, D = U(115) * r, U(-30) * r
    L(ax, P, Q, 1.8); L(ax, C, D, 1.8); dash(ax, O, C); dash(ax, O, D); dot(ax, O)
    names(ax, ((O, 'O', -.05, -.3), (P, 'A', -.25, -.05), (Q, 'B', .25, .05), (C, 'C', -.1, .25), (D, 'D', .2, -.2)))
@fig('my25_6kh')  # ABCD বৃত্তস্থ চতুর্ভুজ, O কেন্দ্র; OA ও OC যোগ
def _(ax):
    circ(ax, _O6, _r6); poly(ax, [_A6, _B6, _C6, _D6]); dash(ax, _O6, _A6); dash(ax, _O6, _C6); dot(ax, _O6)
    angmark(ax, _B6, _A6, _C6, .3); angmark(ax, _D6, _A6, _C6, .3, n=2)
    names(ax, ((_O6, 'O', .2, -.15), (_A6, 'A', -.1, .25), (_B6, 'B', .2, .15), (_C6, 'C', .22, -.15), (_D6, 'D', -.1, -.25)))
@fig('my25_6g')   # OE ও AD এর ছেদবিন্দু M
def _(ax):
    circ(ax, _O6, _r6); M = V(_A6[0], 0)
    L(ax, _E6, _A6, 1.8); L(ax, _E6, _D6, 1.8); L(ax, _A6, _D6, 1.6); L(ax, _E6, _O6, 1.4); dash(ax, _O6, _A6); dash(ax, _O6, _D6); dot(ax, _O6)
    right2(ax, _A6, _O6, _E6, .16); right2(ax, _D6, _O6, _E6, .16); angmark(ax, _E6, _A6, M, .7, n=1); angmark(ax, _E6, M, _D6, .8, n=2)
    names(ax, ((_O6, 'O', .2, .15), (_A6, 'A', -.1, .25), (_D6, 'D', -.1, -.27), (_E6, 'E', -.25, 0), (M, 'M', .2, .18)))
@fig('my25_8kh')  # 75 m খুঁটি: AB দাঁড়ানো, BC ভাঙা, ∠ABC = 30°
def _(ax):
    l = 150 * (2 - math.sqrt(3)); h = 75 - l; s = .1; A, B = V(0, 0), V(0, h * s); C = V(l * math.sin(math.radians(30)) * s, 0)
    L(ax, V(-.5, 0), C + V(.6, 0), 1.0); L(ax, A, B, 2.2); L(ax, B, C, 2.2); dash(ax, B, V(0, 75 * s)); right(ax, A, 0, .18)
    angmark(ax, B, A, C, .55, '30°', rr=.85)
    names(ax, ((A, 'A', -.25, -.15), (B, 'B', -.28, 0), (C, 'C', .15, -.22), (V(0, 75 * s), 'D', -.28, 0)))
def balloon(ax, a1, a2, d, nm=('P', 'Q', 'O', 'M'), lbl=None, hn=None):
    """P ও Q এর মাঝে M, M এর উপরে O; P থেকে উন্নতি a1, Q থেকে a2"""
    h = d / (1 / math.tan(math.radians(a1)) + 1 / math.tan(math.radians(a2))); x1 = h / math.tan(math.radians(a1))
    P, Q, M = V(0, 0), V(d, 0), V(x1, 0); O = V(x1, h); L(ax, P, Q, 1.6); L(ax, P, O, 1.6); L(ax, Q, O, 1.6); dash(ax, O, M); right(ax, M, 0, .18)
    L(ax, O - V(1.2, 0), O + V(1.2, 0), .8, (0, (2, 2)))
    angmark(ax, P, Q, O, .55, f'{a1}°', rr=.95); angmark(ax, Q, O, P, .55, f'{a2}°', rr=.95)
    angmark(ax, O, P, O - V(1, 0), .45, f'{a1}°', fs=9, rr=.8); angmark(ax, O, O + V(1, 0), Q, .45, f'{a2}°', fs=9, rr=.8)
    names(ax, ((P, nm[0], -.2, -.2), (Q, nm[1], .2, -.2), (O, nm[2], 0, .25), (M, nm[3], 0, -.28)))
    if lbl: lab(ax, mid(P, Q), f'{nm[0]}{nm[1]} = ' + lbl, 0, -.7, 10, False)
    if hn: lab(ax, O - V(1.2, 0), hn[0], -.2, .05); lab(ax, O + V(1.2, 0), hn[1], .2, .05)
@fig('my25_8g')
def _(ax): balloon(ax, 30, 60, 5.0, lbl='750 m')
# ======================= রাজশাহী ২০২৫ =======================
@fig('rj25_4kh')  # P, Q: AB, AC এর মধ্যবিন্দু; PQ কে S পর্যন্ত বর্ধিত
def _(ax):
    P, Q = mid(TA, TB), mid(TA, TC); S = 2 * Q - P; poly(ax, [TA, TB, TC]); L(ax, P, Q, 1.4); dash(ax, Q, S); dash(ax, TC, S)
    ticks(ax, TA, P, 1); ticks(ax, P, TB, 1); ticks(ax, TA, Q, 2); ticks(ax, Q, TC, 2)
    angmark(ax, Q, TA, P, .25); angmark(ax, Q, S, TC, .25)
    names(ax, ((TA, 'A', 0, .25), (TB, 'B', -.22, -.12), (TC, 'C', .2, -.12), (P, 'P', -.25, .05), (Q, 'Q', .02, .28), (S, 'S', .22, .1)))
@fig('rj25_4g')   # মধ্যমা AR কে D পর্যন্ত বর্ধিত, RD = AR
def _(ax):
    R = mid(TB, TC); D = 2 * R - TA; poly(ax, [TA, TB, TC]); L(ax, TA, R, 1.4); dash(ax, R, D); dash(ax, TC, D)
    ticks(ax, TB, R, 1); ticks(ax, R, TC, 1); ticks(ax, TA, R, 2); ticks(ax, R, D, 2); angmark(ax, R, TA, TB, .3); angmark(ax, R, D, TC, .3)
    names(ax, ((TA, 'A', 0, .25), (TB, 'B', -.22, -.05), (TC, 'C', .22, .05), (R, 'R', .08, -.3), (D, 'D', 0, -.25)))
# রাজশাহী ৫: বৃত্ত DEF (কেন্দ্র O), বাইরের C থেকে স্পর্শক CD ও CE
_O5, _r5r = V(0, 0), 1.5; _Cc = V(3.3, 0); _tq = math.degrees(math.acos(_r5r / 3.3))
_D5, _E5, _F5 = U(_tq) * _r5r, U(-_tq) * _r5r, U(180) * _r5r
@fig('rj25_5s')   # উদ্দীপক (মূল প্রশ্নের মতো)
def _(ax):
    circ(ax, _O5, _r5r, 1.4); dot(ax, _O5)
    for T in (_D5, _E5):
        far = _Cc + (T - _Cc) * 1.75; L(ax, _Cc, far, 1.3); ax.annotate('', xy=far, xytext=_Cc + (T - _Cc) * 1.7, arrowprops=dict(arrowstyle='-|>', color='k', lw=1, mutation_scale=10))
    L(ax, _F5, _D5, 1.3); L(ax, _F5, _E5, 1.3); L(ax, _O5, _D5, 1.3); L(ax, _O5, _E5, 1.3)
    names(ax, ((_O5, 'O', .22, 0), (_D5, 'D', .05, .28), (_E5, 'E', .05, -.3), (_F5, 'F', -.25, 0), (_Cc, 'C', .25, 0)))
@fig('rj25_5k')
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); P, Q = U(200) * r, U(20) * r; C, D = U(115) * r, U(-30) * r
    L(ax, P, Q, 1.8); L(ax, C, D, 1.8); dash(ax, O, C); dash(ax, O, D); dot(ax, O)
    names(ax, ((O, 'O', -.05, -.3), (P, 'A', -.25, -.05), (Q, 'B', .25, .05), (C, 'C', -.1, .25), (D, 'D', .2, -.2)))
@fig('rj25_5kh')  # FO কে G পর্যন্ত বর্ধিত
def _(ax):
    circ(ax, _O5, _r5r); G = V(_r5r * .97, 0); L(ax, _F5, _D5, 1.8); L(ax, _F5, _E5, 1.8); L(ax, _O5, _D5, 1.6); L(ax, _O5, _E5, 1.6); dash(ax, _F5, G); dot(ax, _O5)
    angmark(ax, _F5, _D5, _O5, .55, '1', fs=9, rr=.85); angmark(ax, _F5, _O5, _E5, .55, '2', fs=9, rr=.85)
    angmark(ax, _O5, _D5, G, .32, '3', fs=9, rr=.55); angmark(ax, _O5, G, _E5, .32, '4', fs=9, rr=.55)
    names(ax, ((_O5, 'O', -.05, .25), (_D5, 'D', .1, .25), (_E5, 'E', .1, -.25), (_F5, 'F', -.25, 0), (G, 'G', .3, 0)))
@fig('rj25_5g')   # CO ও DE এর ছেদবিন্দু M
def _(ax):
    circ(ax, _O5, _r5r); M = V(_D5[0], 0); L(ax, _Cc, _D5, 1.8); L(ax, _Cc, _E5, 1.8); L(ax, _D5, _E5, 1.6); L(ax, _O5, _Cc, 1.4); dash(ax, _O5, _D5); dash(ax, _O5, _E5); dot(ax, _O5)
    right2(ax, _D5, _O5, _Cc, .16); right2(ax, _E5, _O5, _Cc, .16); right2(ax, M, _Cc, _D5, .14)
    names(ax, ((_O5, 'O', -.25, 0), (_D5, 'D', 0, .27), (_E5, 'E', 0, -.27), (_Cc, 'C', .25, 0), (M, 'M', .22, .17)))
@fig('rj25_6k')   # রম্বস: বাহু 4, কোণ 60°
def _(ax):
    a = 4 * .7; A, B = V(0, 0), V(a, 0); D = U(60) * a; C = B + D; L(ax, V(-.4, 0), B + V(.5, 0), .9)
    arc(ax, A, 1.0, -5, 70); mark(ax, V(1.0, 0), U(60) * 1.0, 24); thin(ax, A, U(60) * (a + .5)); mark(ax, A, D, 22); mark(ax, B, C, 22); mark(ax, D, C, 22)
    poly(ax, [A, B, C, D]); angmark(ax, A, B, D, .45, '60°', rr=.95)
    names(ax, ((A, 'A', -.25, -.2), (B, 'B', .2, -.25), (C, 'C', .25, .1), (D, 'D', -.25, .1)))
@fig('rj25_6kh')
def _(ax): tri_sum(ax, 4, 60, 9, nm=('A', 'B', 'C', 'D', 'X', 'Y'))
@fig('rj25_6g')   # 4.5 সে.মি. বাহুর সমবাহু ত্রিভুজের অন্তর্বৃত্ত
def _(ax):
    s = 4.5 * .8; A, B = V(0, 0), V(s, 0); C = V(s / 2, s * math.sqrt(3) / 2); poly(ax, [A, B, C]); mark(ax, A, C, 22); mark(ax, B, C, 22)
    I = (A + B + C) / 3; r = I[1]
    for v, p, q in ((A, B, C), (B, A, C)):
        u1, u2 = (p - v) / np.hypot(*(p - v)), (q - v) / np.hypot(*(q - v)); arc(ax, v, .7, math.degrees(math.atan2(u1[1], u1[0])), math.degrees(math.atan2(u2[1], u2[0])) if v is A else 180, .8)
        thin(ax, v, v + (I - v) * 1.25)
    G = V(I[0], 0); dash(ax, I, G); right(ax, G, 0, .16); circ(ax, I, r, 1.4); dot(ax, I)
    names(ax, ((A, 'A', -.25, -.15), (B, 'B', .25, -.15), (C, 'C', 0, .27), (I, 'I', .2, .12), (G, 'G', 0, -.27)))
@fig('rj25_8kh')  # গাছ: AB দাঁড়ানো, BC ভাঙা, C তে ভূমি, ∠ACB = 30°, AC = 10√3
def _(ax):
    s = .16; A, C = V(0, 0), V(10 * math.sqrt(3) * s, 0); B = V(0, 10 * s); L(ax, V(-.5, 0), C + V(.5, 0), 1.0); L(ax, A, B, 2.2); L(ax, B, C, 2.2)
    dash(ax, B, V(0, 30 * s)); right(ax, A, 0, .18); angmark(ax, C, B, A, .7, '30°', rr=1.1)
    names(ax, ((A, 'A', -.25, -.15), (B, 'B', -.28, 0), (C, 'C', .2, -.22), (V(0, 30 * s), 'D', -.28, 0)))
    lab(ax, mid(A, C), '10√3 m', 0, -.3, 10, False)
@fig('rj25_8g')
def _(ax): balloon(ax, 60, 45, 5.0, lbl='1200 m')
if __name__ == '__main__':
    for k, fn in FIGS.items():
        f, ax = new(); fn(ax); save(f, ax, k)
    for k, g in GRAPHS.items(): graph(k, **g)
    print('gm25 figs', len(FIGS) + len(GRAPHS))
