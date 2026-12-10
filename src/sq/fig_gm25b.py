# এসএসসি সাধারণ গণিত ২০২৫ (চট্টগ্রাম, যশোর) — সমাধানের চিত্র। সাদা-কালো। সাহায্যকারী ফাংশন fig_gm25.py থেকে।
# উদ্দীপকের চিত্র কেবল যেখানে মূল প্রশ্নে আছে: ct25_6s, je25_8s1/2, je25_9s1/2।
import math, numpy as np
from fig_gm25 import (plt, V, U, new, save, L, thin, dash, arc, mark, lab, dot, right2, right, ticks, perp_bis, tri_sum, square,
                      para_diag, ix_circles, poly, circ, names, angmark, mid, graph, balloon)
FIGS = {}
def fig(name):
    def deco(fn): FIGS[name] = fn; return fn
    return deco
TA, TB, TC = V(1.0, 2.3), V(0, 0), V(3.0, 0)
def ext_angle(ax, nm):   # nm = (A, B, C, D, E)
    D = V(4.4, 0); E = TC + (TA - TB) / np.hypot(*(TA - TB)) * 1.6; poly(ax, [TA, TB, TC]); L(ax, TC, D, 1.6); dash(ax, TC, E)
    angmark(ax, TA, TB, TC, .35, '1', fs=9, rr=.6); angmark(ax, TB, TC, TA, .35, '2', fs=9, rr=.6)
    angmark(ax, TC, TA, E, .32, '3', fs=9, rr=.6); angmark(ax, TC, E, D, .5, '4', fs=9, rr=.8)
    names(ax, ((TA, nm[0], 0, .25), (TB, nm[1], -.22, -.12), (TC, nm[2], 0, -.28), (D, nm[3], .2, -.15), (E, nm[4], .2, .1)))
def median_ext(ax, nm):   # nm = (শীর্ষ, বাম, ডান, মধ্যবিন্দু, বর্ধিত বিন্দু)
    R = mid(TB, TC); D = 2 * R - TA; poly(ax, [TA, TB, TC]); L(ax, TA, R, 1.4); dash(ax, R, D); dash(ax, TC, D)
    ticks(ax, TB, R, 1); ticks(ax, R, TC, 1); ticks(ax, TA, R, 2); ticks(ax, R, D, 2); angmark(ax, R, TA, TB, .3); angmark(ax, R, D, TC, .3)
    names(ax, ((TA, nm[0], 0, .25), (TB, nm[1], -.22, -.05), (TC, nm[2], .22, .05), (R, nm[3], .08, -.3), (D, nm[4], 0, -.25)))
def bisectors(ax, nm):
    poly(ax, [TA, TB, TC])
    def bis(v, p, q): d = (p - v) / np.hypot(*(p - v)) + (q - v) / np.hypot(*(q - v)); return d / np.hypot(*d)
    b1, b2 = bis(TB, TA, TC), bis(TC, TA, TB); t = np.linalg.solve(np.array([b1, -b2]).T, TC - TB); O = TB + b1 * t[0]
    L(ax, TB, O, 1.3); L(ax, TC, O, 1.3); dot(ax, O)
    angmark(ax, TB, TC, O, .5); angmark(ax, TB, O, TA, .62); angmark(ax, TC, O, TB, .42, n=2); angmark(ax, TC, TA, O, .52, n=2)
    names(ax, ((TA, nm[0], 0, .25), (TB, nm[1], -.22, -.12), (TC, nm[2], .2, -.12), (O, 'O', 0, .26)))
def circum_eq(ax, s, nm=('A', 'B', 'C')):   # সমবাহু ত্রিভুজ ও তার পরিবৃত্ত
    A, B = V(0, 0), V(s, 0); C = V(s / 2, s * math.sqrt(3) / 2); poly(ax, [A, B, C]); mark(ax, A, C, 22); mark(ax, B, C, 22)
    perp_bis(ax, A, B, .75, .5); perp_bis(ax, B, C, .75, .5); O = (A + B + C) / 3; circ(ax, O, np.hypot(*(O - A)), 1.4); dot(ax, O)
    dash(ax, O, A)
    names(ax, ((A, nm[0], -.25, -.15), (B, nm[1], .25, -.15), (C, nm[2], 0, .28), (O, 'O', .22, .12)))
def tangent_at(ax, r, lbl):
    O = V(0, 0); circ(ax, O, r); P = U(30) * r; L(ax, O, P, 1.4); dot(ax, O); d = U(30); C, D = P - d * 1.0, P + d * 1.0; dash(ax, P, P + d * 1.1)
    dot(ax, C); dot(ax, D); mark(ax, P, C, 40); mark(ax, P, D, 40); perp_bis(ax, C, D, .85, 1.2); t = V(-d[1], d[0]); L(ax, P - t * 2.3, P + t * 2.3, 1.8)
    right(ax, P, 120, .22)
    names(ax, ((O, 'O', -.25, -.15), (P, 'P', .1, -.32), (C, 'C', 0, -.28), (D, 'D', .15, -.28), (P + t * 2.3, 'T', .2, .1), (P - t * 2.3, "T'", .2, -.1)))
    lab(ax, mid(O, P) - U(30) * .2, lbl, -.2, .3, 10, False)
# ======================= চট্টগ্রাম ২০২৫ =======================
@fig('ct25_4k')
def _(ax): ext_angle(ax, ('P', 'Q', 'R', 'S', 'T'))
@fig('ct25_4kh')
def _(ax): median_ext(ax, ('P', 'Q', 'R', 'M', 'D'))
@fig('ct25_4g')
def _(ax): bisectors(ax, ('P', 'Q', 'R'))
@fig('ct25_5k')
def _(ax): square(ax, 3.5)
@fig('ct25_5kh')
def _(ax): para_diag(ax, 4, 6.5, 45)
@fig('ct25_5g')
def _(ax): circum_eq(ax, 4 * .8)
# চট্টগ্রাম ৬: বৃত্ত O, জ্যা PR ও QS এর ছেদবিন্দু E
_O6, _r6 = V(0, 0), 2.0; _P6, _Q6, _R6, _S6 = U(95) * _r6, U(205) * _r6, U(262) * _r6, U(-25) * _r6
def _ix(a, b, c, d): t = np.linalg.solve(np.array([b - a, c - d]).T, c - a); return a + (b - a) * t[0]
_E6 = _ix(_P6, _R6, _Q6, _S6)
def _c6(ax, extra=()):
    circ(ax, _O6, _r6); L(ax, _P6, _R6, 1.6); L(ax, _Q6, _S6, 1.6); L(ax, _P6, _Q6, 1.6); L(ax, _P6, _S6, 1.6); dot(ax, _O6)
    names(ax, ((_O6, 'O', .05, .28), (_P6, 'P', 0, .28), (_Q6, 'Q', -.28, 0), (_R6, 'R', 0, -.28), (_S6, 'S', .28, 0), (_E6, 'E', .2, -.25)))
@fig('ct25_6s')   # উদ্দীপক (মূল প্রশ্নের মতো)
def _(ax): _c6(ax); L(ax, _Q6, _O6, 1.3); L(ax, _O6, _S6, 1.3)
@fig('ct25_6k')   # অর্ধবৃত্তস্থ কোণ: AB ব্যাস, C বৃত্তের উপর
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); A, B, C = V(-r, 0), V(r, 0), U(60) * r; L(ax, A, B, 1.6); L(ax, A, C, 1.8); L(ax, B, C, 1.8); dash(ax, O, C); dot(ax, O)
    angmark(ax, A, B, C, .45, '1', fs=9, rr=.7); angmark(ax, C, A, O, .4, '2', fs=9, rr=.65); angmark(ax, C, O, B, .32, '3', fs=9, rr=.55); angmark(ax, B, C, A, .45, '4', fs=9, rr=.7)
    names(ax, ((O, 'O', 0, -.28), (A, 'A', -.25, 0), (B, 'B', .25, 0), (C, 'C', .1, .25)))
@fig('ct25_6kh')
def _(ax):
    _c6(ax); G = -_P6; dash(ax, _O6, _Q6); dash(ax, _O6, _S6); dash(ax, _P6, G); angmark(ax, _P6, _Q6, _S6, .45); angmark(ax, _O6, _Q6, _S6, .3, n=2); names(ax, ((G, 'G', .12, -.25),))
@fig('ct25_6g')
def _(ax):
    _c6(ax); dash(ax, _O6, _P6); dash(ax, _O6, _Q6); dash(ax, _O6, _R6); dash(ax, _O6, _S6)
    angmark(ax, _E6, _P6, _Q6, .3); angmark(ax, _S6, _P6, _Q6, .5, n=1); angmark(ax, _Q6, _R6, _S6, .5, n=2)
@fig('ct25_8kh')   # ছাদের বিন্দু A, ঘরের গোড়া B, ভূমির বিন্দু C (BC = 15)
def _(ax):
    s = .18; B, C = V(0, 0), V(15 * s, 0); A = V(0, 15 * math.sqrt(3) * s); L(ax, V(-.6, 0), C + V(.5, 0), 1.0)
    ax.fill([-.6, 0, 0, -.6], [0, 0, A[1], A[1]], facecolor='white', hatch='//', edgecolor='#777', lw=0); L(ax, B, A, 2.0); L(ax, V(-.6, A[1]), A, 1.6)
    L(ax, A, C, 1.6); L(ax, A, A + V(1.8, 0), .8, (0, (2, 2))); right(ax, B, 0, .18)
    angmark(ax, A, A + V(1, 0), C, .5, '60°', fs=10, rr=.85); angmark(ax, C, A, B, .5, '60°', fs=10, rr=.85)
    names(ax, ((A, 'A', -.25, .15), (B, 'B', -.25, -.15), (C, 'C', .2, -.2))); lab(ax, mid(B, C), '15 m', 0, -.28, 10, False)
@fig('ct25_8g')   # গাছ: AB দাঁড়ানো, BC ভাঙা, ∠ABC = 30°, AC = 11
def _(ax):
    s = .13; A, C = V(0, 0), V(11 * s, 0); B = V(0, 11 * math.sqrt(3) * s); L(ax, V(-.5, 0), C + V(.5, 0), 1.0); L(ax, A, B, 2.2); L(ax, B, C, 2.2)
    dash(ax, B, V(0, (11 * math.sqrt(3) + 22) * s)); right(ax, A, 0, .16); angmark(ax, B, A, C, .5, '30°', rr=.85)
    names(ax, ((A, 'A', -.25, -.15), (B, 'B', -.28, 0), (C, 'C', .2, -.2), (V(0, (11 * math.sqrt(3) + 22) * s), 'D', -.28, 0))); lab(ax, mid(A, C), '11 m', 0, -.28, 10, False)
@fig('ct25_9')    # 16 × 12 আয়তক্ষেত্র ও পরিবৃত্ত
def _(ax):
    s = .15; w, h = 16 * s, 12 * s; A, B, C, D = V(-w / 2, -h / 2), V(w / 2, -h / 2), V(w / 2, h / 2), V(-w / 2, h / 2); circ(ax, V(0, 0), 10 * s); poly(ax, [A, B, C, D]); dash(ax, A, C); dot(ax, V(0, 0))
    names(ax, ((A, 'A', -.2, -.15), (B, 'B', .2, -.15), (C, 'C', .2, .15), (D, 'D', -.2, .15), (V(0, 0), 'O', .05, .22)))
    lab(ax, mid(A, B), '16 m', 0, -.25, 10, False); lab(ax, mid(B, C), '12 m', .38, 0, 10, False)
# ======================= যশোর ২০২৫ =======================
@fig('je25_4k')
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); P, Q = U(200) * r, U(20) * r; C, D = U(115) * r, U(-30) * r
    L(ax, P, Q, 1.8); L(ax, C, D, 1.8); dash(ax, O, C); dash(ax, O, D); dot(ax, O)
    names(ax, ((O, 'O', -.05, -.3), (P, 'A', -.25, -.05), (Q, 'B', .25, .05), (C, 'C', -.1, .25), (D, 'D', .2, -.2)))
@fig('je25_4kh')  # সমান জ্যা AK ও BP, OL ⊥ AK, OS ⊥ BP
def _(ax):
    O = V(0, 0); r = 2.0; circ(ax, O, r); dot(ax, O); A, K = U(150) * r, U(80) * r; B, P = U(-60) * r, U(-130) * r
    for X, Y in ((A, K), (B, P)): L(ax, X, Y, 1.8)
    Lp, Sp = mid(A, K), mid(B, P); L(ax, O, Lp, 1.3); L(ax, O, Sp, 1.3); dash(ax, O, A); dash(ax, O, B)
    right2(ax, Lp, O, K, .16); right2(ax, Sp, O, B, .16); ticks(ax, A, Lp, 1); ticks(ax, Lp, K, 1); ticks(ax, B, Sp, 1); ticks(ax, Sp, P, 1)
    names(ax, ((O, 'O', .25, .05), (A, 'A', -.25, .1), (K, 'K', .05, .26), (B, 'B', .2, -.2), (P, 'P', -.2, -.22), (Lp, 'L', -.15, .25), (Sp, 'S', .05, -.28)))
@fig('je25_4g')   # MNS বৃত্তে, T বাইরে ধরে নিলে MT বৃত্তকে T′ এ ছেদ করে
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); M, N, S = U(160) * r, U(70) * r, U(-20) * r; T2 = U(-115) * r; T = M + (T2 - M) * 1.35
    L(ax, M, N, 1.8); L(ax, N, S, 1.8); L(ax, S, T, 1.8); L(ax, T, M, 1.8); dash(ax, S, T2)
    names(ax, ((M, 'M', -.25, 0), (N, 'N', 0, .26), (S, 'S', .27, 0), (T, 'T', 0, -.27), (T2, "T'", -.3, -.05)))
@fig('je25_5k')   # 8 সে.মি. রেখাংশকে 4 : 3 অনুপাতে অন্তর্বিভক্ত
def _(ax):
    s = .5; A, B = V(0, 0), V(8 * s, 0); u = U(-35); L(ax, A, B, 2.0); thin(ax, A, A + u * 3.9); P_ = [A + u * .5 * k for k in range(1, 8)]
    for k, p in enumerate(P_): mark(ax, A if k == 0 else P_[k - 1], p, 18); dot(ax, p)
    C, D = P_[3], P_[6]; L(ax, D, B, 1.1); t = 4 / 7; Pp = A + (B - A) * t; L(ax, C, Pp, 1.1, (0, (4, 3)))
    names(ax, ((A, 'A', -.22, .1), (B, 'B', .22, .1), (Pp, 'P', 0, .26), (C, 'C', -.2, -.22), (D, 'D', -.1, -.27), (A + u * 3.9, 'X', .15, -.1)))
    lab(ax, mid(A, Pp), '4', 0, .25, 10, False); lab(ax, mid(Pp, B), '3', 0, .25, 10, False)
@fig('je25_5kh')  # সমবাহু ত্রিভুজ HEF, মধ্যমা HG
def _(ax):
    s = 3.0; E, F = V(0, 0), V(s, 0); H = V(s / 2, s * math.sqrt(3) / 2); G = mid(E, F); poly(ax, [H, E, F]); L(ax, H, G, 1.4); right(ax, G, 0, .18)
    ticks(ax, E, G, 1); ticks(ax, G, F, 1); names(ax, ((H, 'H', 0, .25), (E, 'E', -.22, -.12), (F, 'F', .22, -.12), (G, 'G', 0, -.27)))
    lab(ax, mid(H, E), 'a', -.25, .05, 11); lab(ax, mid(E, G), 'a/2', 0, -.3, 10, False)
@fig('je25_5g')   # ΔXYZ এ XP = MN, XQ = MS; ΔMNS
def _(ax):
    X, Y, Z = V(1.2, 2.6), V(0, 0), V(3.3, 0); k = .55; P, Q = X + (Y - X) * k, X + (Z - X) * k; poly(ax, [X, Y, Z]); L(ax, P, Q, 1.3, (0, (4, 3)))
    M2 = V(4.3 + 1.2 * k, 2.6 * k + .2); N2 = M2 + (Y - X) * k; S2 = M2 + (Z - X) * k; poly(ax, [M2, N2, S2])
    names(ax, ((X, 'X', 0, .25), (Y, 'Y', -.22, -.1), (Z, 'Z', .22, -.1), (P, 'P', -.25, 0), (Q, 'Q', .25, 0), (M2, 'M', 0, .25), (N2, 'N', -.22, -.1), (S2, 'S', .22, -.1)))
@fig('je25_6k')
def _(ax): tangent_at(ax, 2.0, '2.5 cm')
@fig('je25_6kh')
def _(ax): tri_sum(ax, 4.5, 45, 6, nm=('A', 'B', 'C', 'D', 'X', 'Y'))
@fig('je25_6g')
def _(ax): circum_eq(ax, 4.5 * .8)
@fig('je25_8s1')  # উদ্দীপক চিত্র-১
def _(ax):
    S, T = V(0, 0), V(2.6, 0); P = V(0, 2.6 * math.sqrt(3)); poly(ax, [P, S, T]); right(ax, S, 0, .2); angmark(ax, P, S, T, .5, '30°', fs=10, rr=.8)
    names(ax, ((P, 'P', -.22, .1), (S, 'S', -.22, -.05), (T, 'T', .22, -.05))); lab(ax, mid(S, T), '← 9 m →', 0, -.3, 10, False)
@fig('je25_8s2')  # উদ্দীপক চিত্র-২
def _(ax): balloon(ax, 60, 45, 5.0, nm=('G', 'H', 'M', 'N'), lbl='1 km', hn=('K', 'L'))
@fig('je25_9s1')
def _(ax):
    K, M = V(0, 0), V(5.0, 0); L_ = V(3.2, 2.4); poly(ax, [K, L_, M])
    names(ax, ((K, 'K', -.22, -.1), (L_, 'L', 0, .25), (M, 'M', .22, -.1))); lab(ax, mid(K, L_), '40 cm', -.55, .1, 10, False); lab(ax, mid(L_, M), '30 cm', .5, .1, 10, False)
@fig('je25_9s2')
def _(ax):
    s = .25; B, A, C = V(0, 0), V(0, 12 * s), V(5 * s, 0); O = mid(A, C); r = 6.5 * s; L(ax, B, A, 1.6); L(ax, B, C, 1.6); L(ax, A, C, 1.4); right(ax, B, 0, .16)
    t0 = math.degrees(math.atan2(*(A - O)[::-1])); arc(ax, O, r, t0 - 180, t0, 1.6); dot(ax, O); Dd = O + U(t0 - 60) * r
    names(ax, ((A, 'A', -.2, .1), (B, 'B', -.22, -.05), (C, 'C', .2, -.15), (Dd, 'D', .2, .1)))
    lab(ax, mid(A, B), '12 cm', -.55, 0, 10, False); lab(ax, mid(B, C), '5 cm', 0, -.28, 10, False)
GRAPHS = {}
GRAPHS['ct25_10g'] = dict(xs=[25.5, 35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5], ys=[0, 4, 6, 9, 11, 7, 3, 0], xlab='X: class mid-value', ylab='Y: frequency',
                          xt=[25.5, 35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5], yt=range(0, 15, 2), xlim=(20, 100), ylim=(0, 14))
GRAPHS['ct25_11g'] = dict(xs=[45, 50, 55, 60, 65, 70, 75, 80], ys=[0, 8, 21, 36, 56, 68, 75, 80], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                          xt=[45, 50, 55, 60, 65, 70, 75, 80], yt=range(0, 91, 10), xlim=(43, 82), ylim=(0, 90))
GRAPHS['je25_10g'] = dict(xs=[42, 47, 52, 57, 62, 67, 72, 77], ys=[0, 5, 11, 24, 41, 51, 56, 60], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                          xt=[42, 47, 52, 57, 62, 67, 72, 77], yt=range(0, 66, 5), xlim=(40, 79), ylim=(0, 65))
GRAPHS['je25_11g'] = dict(xs=[21.5, 31.5, 41.5, 51.5, 61.5, 71.5, 81.5, 91.5], ys=[0, 5, 8, 15, 20, 8, 4, 0], xlab='X: class mid-value', ylab='Y: frequency',
                          xt=[21.5, 31.5, 41.5, 51.5, 61.5, 71.5, 81.5, 91.5], yt=range(0, 25, 4), xlim=(17, 96), ylim=(0, 24))
if __name__ == '__main__':
    for k, fn in FIGS.items():
        f, ax = new(); fn(ax); save(f, ax, k)
    for k, g in GRAPHS.items(): graph(k, **g)
    print('gm25b figs', len(FIGS) + len(GRAPHS))
