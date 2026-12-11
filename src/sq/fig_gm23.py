# এসএসসি সাধারণ গণিত ২০২৩ এর বোর্ড প্রশ্ন — সমাধানের চিত্র। সাদা-কালো।
# সাহায্যকারী ফাংশন fig_gm25 / fig_gm25b / fig_gm24 থেকে। উদ্দীপকের চিত্র (…s, …s1, …s2) কেবল যেখানে মূল প্রশ্নে চিত্র আছে।
import math, numpy as np
from fig_gm25 import (plt, V, U, new, save, L, thin, dash, arc, mark, lab, dot, right2, right, ticks, perp_bis, tri_sum, square,
                      para_diag, ix_circles, poly, circ, names, angmark, mid, graph, balloon, line_circle)
from fig_gm25b import ext_angle, median_ext, bisectors, circum_eq, tangent_at
from fig_c10_7c import tri_diff, equilateral
from fig_gm24 import (_ix, foot, mid_ext, mid_area, semicircle, chord_perp, equal_chords, find_centre, alt_tri, perim_tri, right_tri,
                      square_in, rhombus_perim, kite_tangents, incircle, tree_break, two_obs, angle75, eq_median, ext_tangent, cyc4, para_side)
FIGS = {}
GRAPHS = {}
def fig(name):
    def deco(fn): FIGS[name] = fn; return fn
    return deco
# ---------------- সাধারণ অঙ্কন ----------------
def diam_big(ax, nm=('A', 'B', 'C', 'D')):
    """ব্যাস AB বৃহত্তম জ্যা: ব্যাস AB, অন্য জ্যা CD, OC ও OD যোগ"""
    O = V(0, 0); r = 1.8; circ(ax, O, r); P, Q = U(200) * r, U(20) * r; C, D = U(115) * r, U(-30) * r
    L(ax, P, Q, 1.8); L(ax, C, D, 1.8); dash(ax, O, C); dash(ax, O, D); dot(ax, O)
    names(ax, ((O, 'O', -.05, -.3), (P, nm[0], -.25, -.05), (Q, nm[1], .25, .05), (C, nm[2], -.1, .25), (D, nm[3], .2, -.2)))
def tangent_pt(ax, r, lbl, pn='P', on='O'):
    """বৃত্তের P বিন্দুতে স্পর্শক: OP বর্ধিত, PC = PD, CD এর লম্বসমদ্বিখণ্ডক"""
    O = V(0, 0); circ(ax, O, r); P = U(30) * r; L(ax, O, P, 1.4); dot(ax, O); d = U(30); C, D = P - d * 1.0, P + d * 1.0; dash(ax, P, P + d * 1.1)
    dot(ax, C); dot(ax, D); mark(ax, P, C, 40); mark(ax, P, D, 40); perp_bis(ax, C, D, .85, 1.2); t = V(-d[1], d[0]); L(ax, P - t * 2.3, P + t * 2.3, 1.8)
    right(ax, P, 120, .22)
    names(ax, ((O, on, -.25, -.15), (P, pn, .12, .38), (C, 'C' if pn != 'C' else 'E', 0, -.28), (D, 'D', .15, -.28), (P + t * 2.3, 'T', .2, .1), (P - t * 2.3, "T'", .2, -.1)))
    lab(ax, mid(O, P) - U(30) * .2, lbl, -.2, .3, 10, False)
def arc_centre(ax, nm=('D', 'E', 'F')):
    """বৃত্তচাপ DEF এর কেন্দ্র: DE ও EF এর লম্বসমদ্বিখণ্ডকের ছেদবিন্দু O"""
    O = V(0, 0); r = 1.8; arc(ax, O, r, 150, 390, 1.8); D, E, F = U(160) * r, U(270) * r, U(20) * r
    L(ax, D, E, 1.3); L(ax, E, F, 1.3); perp_bis(ax, D, E, .62, 1.1); perp_bis(ax, E, F, .62, 1.1); dot(ax, O); dash(ax, O, D)
    names(ax, ((D, nm[0], -.25, .05), (E, nm[1], 0, -.28), (F, nm[2], .25, .05), (O, 'O', -.05, .3)))
def tangents2(ax, nm=('R', 'L', 'K'), r=1.4, d=3.4, on='O'):
    """বহিঃস্থ বিন্দু থেকে দুটি স্পর্শক; OL, OK, OR যোগ"""
    O = V(0, 0); circ(ax, O, r); P = V(d, 0); h = math.degrees(math.acos(r / d)); A, B = U(h) * r, U(-h) * r
    L(ax, P, A + (A - P) * .2, 1.9); L(ax, P, B + (B - P) * .2, 1.9); dash(ax, O, A); dash(ax, O, B); L(ax, O, P, 1.0); dot(ax, O)
    right2(ax, A, O, P, .16); right2(ax, B, O, P, .16)
    names(ax, ((O, on, -.28, 0), (P, nm[0], .28, 0), (A, nm[1], -.05, .28), (B, nm[2], -.05, -.3)))
def circum_tri(ax, a, b, c, nm=('A', 'B', 'C'), s=.8):
    """BC = a, CA = b, AB = c বাহুর ত্রিভুজ, AB ও BC এর লম্বসমদ্বিখণ্ডক, পরিবৃত্ত"""
    B, C = V(0, 0), V(a * s, 0); A = ix_circles(B, c * s, C, b * s); L(ax, V(-.4, 0), C + V(.5, 0), .9)
    mark(ax, B, A, 26); mark(ax, C, A, 22); poly(ax, [A, B, C])
    perp_bis(ax, A, B, .8, 1.0); perp_bis(ax, B, C, .65, 1.2)
    d = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]))
    ux = ((A @ A) * (B[1] - C[1]) + (B @ B) * (C[1] - A[1]) + (C @ C) * (A[1] - B[1])) / d
    uy = ((A @ A) * (C[0] - B[0]) + (B @ B) * (A[0] - C[0]) + (C @ C) * (B[0] - A[0])) / d
    O = V(ux, uy); circ(ax, O, np.hypot(*(O - B)), 1.4); dot(ax, O); dash(ax, O, B)
    names(ax, ((A, nm[0], -.1, .28), (B, nm[1], -.28, -.12), (C, nm[2], .28, -.12), (O, 'O', .28, .18)))
    lab(ax, mid(B, C), f'{a:g}', -.6, -.25, 10, False); lab(ax, mid(A, B), f'{c:g}', -.28, 0, 10, False); lab(ax, mid(A, C), f'{b:g}', .28, .05, 10, False)

# ======================= বরিশাল ২০২৩ =======================
_r4 = 1.8; _P4, _Q4, _S4, _R4 = U(90) * _r4, U(198) * _r4, U(-18) * _r4, U(-90) * _r4
def _ba4(ax, op=False, oq=False):
    O = V(0, 0); circ(ax, O, _r4); poly(ax, [_P4, _Q4, _R4, _S4]); M, N = mid(_P4, _Q4), mid(_P4, _S4)
    L(ax, O, M, 1.2); L(ax, O, N, 1.2); right2(ax, M, _P4, O, .15); right2(ax, N, _P4, O, .15); dot(ax, O)
    if op: dash(ax, O, _P4)
    if oq: dash(ax, O, _Q4); dash(ax, O, _S4)
    names(ax, ((O, 'O', 0, -.28), (_P4, 'P', 0, .26), (_Q4, 'Q', -.27, 0), (_S4, 'S', .27, 0), (_R4, 'R', 0, -.27), (M, 'M', -.2, .2), (N, 'N', .2, .2)))
@fig('ba23_4s')
def _(ax): _ba4(ax)
@fig('ba23_4k')
def _(ax): diam_big(ax)
@fig('ba23_4kh')
def _(ax): _ba4(ax, op=True)
@fig('ba23_4g')
def _(ax): _ba4(ax, oq=True)
@fig('ba23_5k')
def _(ax): semicircle(ax)
@fig('ba23_5kh')
def _(ax): tangents2(ax)
@fig('ba23_5g')
def _(ax):
    O = V(0, 0); r = 1.9; circ(ax, O, r); M, N, T, S = U(160) * r, U(95) * r, U(15) * r, U(-50) * r
    poly(ax, [M, N, T, S]); L(ax, M, T, 1.4); L(ax, N, S, 1.4); P = _ix(M, T, N, S); dot(ax, O); dot(ax, P)
    for q in (M, N, T, S): dash(ax, O, q)
    angmark(ax, P, M, N, .3)
    names(ax, ((M, 'M', -.25, .1), (N, 'N', .25, .1), (T, 'T', .12, -.27), (S, 'S', -.12, -.27), (O, 'O', 0, -.28), (P, 'P', .12, .3)))
@fig('ba23_6k')
def _(ax): tangent_at(ax, 2.0, '3.5 cm')
@fig('ba23_6kh')
def _(ax): tri_diff(ax, 6, 30, 2)
@fig('ba23_6g')
def _(ax): circum_tri(ax, 6, 4, 5)
GRAPHS['ba23_10g'] = dict(xs=[33, 43, 53, 63, 73, 83, 93], ys=[0, 6, 14, 19, 28, 33, 40], xlab='X: upper class limit (marks)', ylab='Y: cumulative frequency',
                         xt=[33, 43, 53, 63, 73, 83, 93], yt=range(0, 45, 5), xlim=(30, 96), ylim=(0, 44))
GRAPHS['ba23_11g'] = dict(xs=[20.5, 30.5, 40.5, 50.5, 60.5, 70.5, 80.5, 90.5, 100.5], ys=[0, 5, 10, 12, 16, 8, 5, 4, 0], xlab='X: class mid-value (marks)', ylab='Y: frequency',
                         xt=[20.5, 30.5, 40.5, 50.5, 60.5, 70.5, 80.5, 90.5, 100.5], yt=range(0, 19, 2), xlim=(15, 106), ylim=(0, 18))

# ======================= দিনাজপুর ২০২৩ =======================
@fig('dn23_4k')
def _(ax): tangent_pt(ax, 2.0, '2.5 cm', 'B')
@fig('dn23_4kh')
def _(ax): tri_diff(ax, 4, 45, 2)
@fig('dn23_4g')
def _(ax): para_diag(ax, 4, 6, 45)
_r5 = 1.8; _S5, _P5, _R5, _Q5 = U(90) * _r5, U(160) * _r5, U(20) * _r5, U(270) * _r5
def _dn5(ax):
    circ(ax, V(0, 0), _r5); poly(ax, [_P5, _Q5, _R5, _S5]); dot(ax, V(0, 0))
    names(ax, ((V(0, 0), 'O', -.05, .28), (_S5, 'S', 0, .26), (_P5, 'P', -.27, .05), (_R5, 'R', .27, .05), (_Q5, 'Q', 0, -.27)))
@fig('dn23_5s')
def _(ax): _dn5(ax)
@fig('dn23_5k')
def _(ax):
    O1, O2 = V(0, 0), V(-.5, 0); circ(ax, O1, 3); circ(ax, O2, 2.5); T = V(-3, 0); L(ax, T, O1, 1.0); dot(ax, O1); dot(ax, O2); dot(ax, T)
    names(ax, ((O1, 'A', .1, .28), (O2, 'B', -.1, .28), (T, 'T', -.28, 0)))
    lab(ax, mid(T, O2) + V(0, -.3), '2.5', fs=9, it=False); lab(ax, mid(O2, O1) + V(0, -.3), 'd', fs=10)
@fig('dn23_5kh')
def _(ax):
    _dn5(ax); O = V(0, 0); E, F = mid(_P5, _Q5), mid(_Q5, _R5); L(ax, O, E, 1.2); L(ax, O, F, 1.2); dash(ax, O, _Q5)
    right2(ax, E, _Q5, O, .14); right2(ax, F, _Q5, O, .14); ticks(ax, _P5, E, 1); ticks(ax, E, _Q5, 1); ticks(ax, _Q5, F, 1); ticks(ax, F, _R5, 1)
    names(ax, ((E, 'E', -.22, -.15), (F, 'F', .22, -.15)))
@fig('dn23_5g')
def _(ax): _dn5(ax); dash(ax, V(0, 0), _P5); dash(ax, V(0, 0), _R5)
@fig('dn23_6k')
def _(ax): arc_centre(ax)
@fig('dn23_6kh')
def _(ax): tangents2(ax, ('A', 'P', 'Q'), on='C')
@fig('dn23_6g')
def _(ax): circum_eq(ax, 3.5 * .8)
GRAPHS['dn23_10g'] = dict(xs=[30, 35, 40, 45, 50, 55, 60, 65], ys=[0, 6, 8, 15, 11, 7, 5, 0], xlab='X: class mid-value (kg)', ylab='Y: frequency',
                         xt=[30, 35, 40, 45, 50, 55, 60, 65], yt=range(0, 18, 2), xlim=(27, 68), ylim=(0, 17))
GRAPHS['dn23_11g'] = dict(xs=[40, 50, 60, 70, 80, 90, 100], ys=[0, 5, 12, 22, 30, 36, 40], xlab='X: upper class limit (marks)', ylab='Y: cumulative frequency',
                         xt=[40, 50, 60, 70, 80, 90, 100], yt=range(0, 45, 5), xlim=(37, 103), ylim=(0, 44))

# ======================= যশোর ২০২৩ =======================
def trap(ax, a, b, x, y, s=.6):
    """সমান্তরাল বাহু AB = b (বৃহত্তর), DC = a; ∠A = x, ∠B = y: AB থেকে AE = b − a, ΔAED এঁকে D দিয়ে DC ∥ AB"""
    A, B = V(0, 0), V(b * s, 0); E = V((b - a) * s, 0)
    # ΔAED: ∠A = x, ∠E = y
    t = (b - a) * s * math.sin(math.radians(y)) / math.sin(math.radians(180 - x - y)); D = U(x) * t; C = D + V(a * s, 0)
    L(ax, V(-.4, 0), B + V(.5, 0), .9); thin(ax, A, U(x) * (t + .6)); thin(ax, E, E + U(180 - y) * (np.hypot(*(D - E)) + .5))
    dash(ax, D, E); thin(ax, D - V(.4, 0), C + V(.6, 0)); mark(ax, D, C, 22); mark(ax, A, E, 22)
    poly(ax, [A, B, C, D]); angmark(ax, A, B, D, .5, f'{x}°', fs=9, rr=.85); angmark(ax, E, A, D, .4, f'{y}°', fs=9, rr=.75)
    angmark(ax, B, C, A, .45, f'{y}°', fs=9, rr=.8)
    names(ax, ((A, 'A', -.22, -.18), (B, 'B', .22, -.18), (C, 'C', .2, .2), (D, 'D', -.22, .15), (E, 'E', 0, -.27)))
@fig('je23_4k')
def _(ax): s = 4 * .8; incircle(ax, V(s / 2, s * math.sqrt(3) / 2), V(0, 0), V(s, 0))
@fig('je23_4kh')
def _(ax): perim_tri(ax, 10, 50, 60, s=.5)
@fig('je23_4g')
def _(ax): trap(ax, 3, 7, 45, 55)
_r5j = 1.8; _X5, _Z5, _Y5 = U(105) * _r5j, U(15) * _r5j, U(235) * _r5j
def _je5(ax, lines=True):
    O = V(0, 0); circ(ax, O, _r5j); L(ax, _X5, _Y5, 1.8); L(ax, _X5, _Z5, 1.8); dot(ax, O)
    if lines: L(ax, O, _Y5, 1.3); L(ax, O, _Z5, 1.3)
    names(ax, ((O, 'O', -.3, .02), (_X5, 'X', -.05, .27), (_Z5, 'Z', .27, .03), (_Y5, 'Y', -.2, -.2)))
@fig('je23_5s')
def _(ax): _je5(ax)
@fig('je23_5kh')
def _(ax):
    _je5(ax); E = -_X5; dash(ax, _X5, E); dot(ax, E); lab(ax, E, 'E', .1, -.27)
    angmark(ax, _X5, _Y5, V(0, 0), .55, '1', fs=8, rr=.8); angmark(ax, _X5, V(0, 0), _Z5, .55, '2', fs=8, rr=.8)
    angmark(ax, V(0, 0), _Y5, E, .3, '3', fs=8, rr=.5); angmark(ax, V(0, 0), E, _Z5, .3, '4', fs=8, rr=.5)
@fig('je23_5g')
def _(ax):
    _je5(ax, False); O = V(0, 0); E, F = mid(_X5, _Y5), mid(_X5, _Z5); L(ax, O, E, 1.2); L(ax, O, F, 1.2); dash(ax, O, _X5)
    right2(ax, E, _X5, O, .14); right2(ax, F, _X5, O, .14); names(ax, ((E, 'E', -.25, .02), (F, 'F', .15, .22)))
_r6j = 1.6; _B6j = U(-53.13) * _r6j; _D6j = -_B6j; _A6j = U(-53.13 + 73.74) * _r6j; _C6j = -_A6j
_P6j = U((-53.13 + 20.61) / 2) * (_r6j / math.cos(math.radians(36.87)))
def _je6(ax):
    O = V(0, 0); circ(ax, O, _r6j); poly(ax, [_D6j, _A6j, _B6j, _C6j]); L(ax, _D6j, _B6j, 1.5); L(ax, O, _A6j, 1.3)
    L(ax, _P6j, _A6j, 1.8); L(ax, _P6j, _B6j, 1.8); dot(ax, O)
    names(ax, ((O, 'O', -.28, -.05), (_D6j, 'D', -.2, .2), (_A6j, 'A', .15, .25), (_B6j, 'B', .05, -.28), (_C6j, 'C', -.25, -.15), (_P6j, 'P', .27, 0)))
@fig('je23_6s')
def _(ax): _je6(ax)
@fig('je23_6k')
def _(ax): _je6(ax); right2(ax, _A6j, _D6j, _B6j, .15); lab(ax, mid(_A6j, _B6j), '6', .25, 0, 10, False); lab(ax, mid(V(0, 0), _B6j), '5', .2, .12, 10, False)
@fig('je23_6kh')
def _(ax): _je6(ax); dash(ax, V(0, 0), _C6j); angmark(ax, V(0, 0), _A6j, _C6j, .3, '1', fs=8, rr=.5)
@fig('je23_6g')
def _(ax):
    _je6(ax); dash(ax, V(0, 0), _B6j); M = _ix(V(0, 0), _P6j, _A6j, _B6j); L(ax, V(0, 0), _P6j, 1.0); right2(ax, M, _A6j, _P6j, .13); dot(ax, M)
    lab(ax, M, 'M', .2, -.22)
GRAPHS['je23_10g'] = dict(xs=[17, 22, 27, 32, 37, 42, 47], ys=[0, 5, 7, 11, 4, 6, 0], xlab='X: class mid-value (thousand Tk)', ylab='Y: number of families',
                         xt=[17, 22, 27, 32, 37, 42, 47], yt=range(0, 14, 2), xlim=(14, 50), ylim=(0, 13))
GRAPHS['je23_11g'] = dict(xs=[50, 60, 70, 80, 90, 100], ys=[0, 4, 10, 19, 26, 36], xlab='X: upper class limit (marks)', ylab='Y: cumulative frequency',
                         xt=[50, 60, 70, 80, 90, 100], yt=range(0, 41, 4), xlim=(47, 103), ylim=(0, 40))

if __name__ == '__main__':
    import sys
    only = sys.argv[1:]
    for k, fn in FIGS.items():
        if only and not any(k.startswith(o) for o in only): continue
        f, ax = new(); fn(ax); save(f, ax, k)
    for k, g in GRAPHS.items():
        if only and not any(k.startswith(o) for o in only): continue
        graph(k, **g)
    print('gm23 figs', len(FIGS) + len(GRAPHS))
