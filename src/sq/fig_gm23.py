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

# ======================= রাজশাহী ২০২৩ =======================
def rhombus_ang(ax, a, deg, s=.8):
    """রম্বস: বাহু a, একটি কোণ deg (A তে), অঙ্কনের চাপসহ"""
    a = a * s; A = V(0, 0); B = V(a, 0); D = U(deg) * a; C = B + D; L(ax, V(-.4, 0), B + V(.5, 0), .9)
    thin(ax, A, U(deg) * (a + .5)); arc(ax, A, .7, -5, deg + 10); mark(ax, A, D, 26); mark(ax, B, C, 22); mark(ax, D, C, 22); poly(ax, [A, B, C, D])
    angmark(ax, A, B, D, .45, f'{deg}°', rr=.85)
    names(ax, ((A, 'A', -.25, -.2), (B, 'B', .2, -.25), (C, 'C', .25, .1), (D, 'D', -.25, .1)))
@fig('rj23_4k')
def _(ax): rhombus_ang(ax, 4, 60)
@fig('rj23_4kh')
def _(ax): tri_sum(ax, 4, 60, 7, nm=('A', 'B', 'C', 'D', 'X', 'Y'))
@fig('rj23_4g')
def _(ax): para_diag(ax, 7 * .7, 5 * .7, 60)
@fig('rj23_5k')
def _(ax):
    O = V(0, 0); r = 1.7; circ(ax, O, r); A, B, C = U(90) * r, U(210) * r, U(330) * r; poly(ax, [A, B, C]); L(ax, O, A, 1.2); L(ax, O, B, 1.2); dot(ax, O)
    angmark(ax, O, A, B, .3, '120°', fs=8, rr=.62); angmark(ax, C, A, B, .45, '60°', fs=9, rr=.8)
    names(ax, ((A, 'A', 0, .26), (B, 'B', -.25, -.12), (C, 'C', .25, -.12), (O, 'O', .25, .05)))
@fig('rj23_5kh')
def _(ax): circum_eq(ax, 4 * .8)
@fig('rj23_5g')
def _(ax): tangents2(ax, ('P', 'M', 'N'))
_r6r = 1.8; _S6r, _P6r, _R6r, _Q6r = U(110) * _r6r, U(200) * _r6r, U(-20) * _r6r, U(270) * _r6r
def _rj6(ax, op=True):
    O = V(0, 0); circ(ax, O, _r6r); poly(ax, [_S6r, _P6r, _Q6r, _R6r]); L(ax, _S6r, _Q6r, 1.5); dot(ax, O)
    if op: L(ax, O, _P6r, 1.2); L(ax, O, _R6r, 1.2)
    names(ax, ((O, 'O', .2, .22), (_S6r, 'S', -.05, .27), (_P6r, 'P', -.27, -.05), (_R6r, 'R', .27, -.05), (_Q6r, 'Q', 0, -.28)))
@fig('rj23_6s')
def _(ax): _rj6(ax)
@fig('rj23_6k')
def _(ax):
    O = V(0, 0); circ(ax, O, _r6r); S, Q = U(90) * _r6r, U(270) * _r6r; P = U(200) * _r6r; L(ax, S, Q, 1.5); L(ax, S, P, 1.8); L(ax, P, Q, 1.8); dot(ax, O)
    right2(ax, P, S, Q, .16); names(ax, ((O, 'O', .25, 0), (S, 'S', 0, .27), (P, 'P', -.27, -.05), (Q, 'Q', 0, -.28)))
@fig('rj23_6kh')
def _(ax): _rj6(ax); angmark(ax, V(0, 0), _P6r, _R6r, .3, '1', fs=8, rr=.5)
@fig('rj23_6g')
def _(ax):
    _rj6(ax); dash(ax, V(0, 0), _Q6r); angmark(ax, _S6r, _P6r, _Q6r, .55, n=1); angmark(ax, _S6r, _Q6r, _R6r, .62, n=2)
    angmark(ax, V(0, 0), _P6r, _Q6r, .28, n=1); angmark(ax, V(0, 0), _Q6r, _R6r, .33, n=2)
GRAPHS['rj23_10g'] = dict(xs=[26.5, 32.5, 38.5, 44.5, 50.5, 56.5, 62.5, 68.5], ys=[0, 3, 10, 18, 25, 8, 6, 0], xlab='X: class mid-value (seconds)', ylab='Y: frequency',
                         xt=[26.5, 32.5, 38.5, 44.5, 50.5, 56.5, 62.5, 68.5], yt=range(0, 29, 4), xlim=(23, 72), ylim=(0, 28))
GRAPHS['rj23_11g'] = dict(xs=[30, 40, 50, 60, 70, 80, 90], ys=[0, 2, 10, 20, 40, 56, 60], xlab='X: upper class limit (kg)', ylab='Y: cumulative frequency',
                         xt=[30, 40, 50, 60, 70, 80, 90], yt=range(0, 66, 6), xlim=(27, 93), ylim=(0, 65))

# ======================= সিলেট ২০২৩ =======================
def ext_tangent2(ax, r, d, nm=('O', 'F', 'M', 'T', "T'"), s=.55, lbl=None):
    """বহিঃস্থ বিন্দু থেকে স্পর্শক: OF এর মধ্যবিন্দু M, M কেন্দ্রিক MO ব্যাসার্ধের বৃত্ত মূল বৃত্তকে T, T′ এ ছেদ করে"""
    O = V(0, 0); r *= s; P = V(d * s, 0); circ(ax, O, r); L(ax, O, P, 1.0); M = mid(O, P); perp_bis(ax, O, P, .62, .3)
    m = np.hypot(*(M - O)); arc(ax, M, m, 50, 310, .8); T = ix_circles(O, r, M, m, True); T2 = ix_circles(O, r, M, m, False)
    L(ax, P, T + (T - P) * .35, 1.8); L(ax, P, T2 + (T2 - P) * .35, 1.8); dash(ax, O, T); dash(ax, O, T2); right2(ax, T, O, P, .15); dot(ax, O); dot(ax, M)
    names(ax, ((O, nm[0], -.25, .1), (P, nm[1], .25, 0), (M, nm[2], .15, -.25), (T, nm[3], 0, .27), (T2, nm[4], 0, -.3)))
    if lbl: lab(ax, mid(O, P), lbl, -.5, .2, 9, False)
_r5s = 1.8; _Q5s, _P5s, _N5s, _M5s = U(160) * _r5s, U(60) * _r5s, U(195) * _r5s, U(-35) * _r5s
def _sy5(ax, extra=False):
    C = V(0, 0); circ(ax, C, _r5s); L(ax, _Q5s, _P5s, 1.8); L(ax, _N5s, _M5s, 1.8); A, B = mid(_Q5s, _P5s), mid(_N5s, _M5s)
    L(ax, C, A, 1.2); L(ax, C, B, 1.2); right2(ax, A, _P5s, C, .15); right2(ax, B, _M5s, C, .15); dot(ax, C)
    if extra: dash(ax, C, _P5s); dash(ax, C, _M5s)
    names(ax, ((C, 'C', .25, 0), (_Q5s, 'Q', -.25, .05), (_P5s, 'P', .15, .22), (_N5s, 'N', -.27, 0), (_M5s, 'M', .2, -.2), (A, 'A', -.05, .27), (B, 'B', 0, -.27)))
@fig('sy23_4kh')
def _(ax): tri_diff(ax, 4, 30, 3)
@fig('sy23_4g')
def _(ax): para_diag(ax, 4, 6, 30)
@fig('sy23_5s')
def _(ax): _sy5(ax)
@fig('sy23_5k')
def _(ax): semicircle(ax)
@fig('sy23_5kh')
def _(ax): _sy5(ax, True)
@fig('sy23_5g')
def _(ax): tangents2(ax, ('E', 'P', 'M'), on='C')
@fig('sy23_6k')
def _(ax): square(ax, 3)
@fig('sy23_6kh')
def _(ax): ext_tangent2(ax, 2.5, 7, lbl='7 cm')
@fig('sy23_6g')
def _(ax): s = .6; incircle(ax, V(0, 5 * s), V(0, 0), V(5 * s, 0), nm=('D', 'B', 'C'))
@fig('sy23_9s')
def _(ax):
    from matplotlib.patches import Ellipse, Arc
    w, h = 8 * .4, 6 * .4; A, D, C, B = V(0, h), V(w, h), V(w, 0), V(0, 0)
    ax.add_patch(Ellipse((0, h / 2), .7, h, facecolor='none', edgecolor='k', lw=1.5)); ax.add_patch(Ellipse((w, h / 2), .7, h, facecolor='none', edgecolor='k', lw=1.5))
    L(ax, A, D, 1.5); L(ax, B, C, 1.5); L(ax, A, C, 1.2); L(ax, B, D, 1.2); L(ax, A, B, .9); L(ax, D, C, .9); O = mid(A, C); dot(ax, O)
    names(ax, ((A, 'A', -.1, .25), (D, 'D', .1, .25), (C, 'C', .1, -.27), (B, 'B', -.1, -.27), (O, 'O', 0, -.25)))
    lab(ax, mid(A, D), '8 cm', 0, .25, 10, False); lab(ax, mid(D, C), '6 cm', .65, 0, 10, False)
GRAPHS['sy23_10g'] = dict(xs=[44, 49, 54, 59, 64, 69, 74], ys=[0, 5, 13, 19, 23, 27, 30], xlab='X: upper class limit (marks)', ylab='Y: cumulative frequency',
                         xt=[44, 49, 54, 59, 64, 69, 74], yt=range(0, 34, 3), xlim=(41, 77), ylim=(0, 33))
GRAPHS['sy23_11g'] = dict(xs=[25.5, 35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5], ys=[0, 6, 8, 13, 10, 8, 5, 0], xlab='X: class mid-value (kg)', ylab='Y: frequency',
                         xt=[25.5, 35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5], yt=range(0, 16, 2), xlim=(20, 101), ylim=(0, 15))

# ======================= কুমিল্লা ২০২৩ =======================
_r4c = 1.8; _P4c, _Q4c, _R4c, _S4c = U(95) * _r4c, U(190) * _r4c, U(238) * _r4c, U(-25) * _r4c
def _cu4(ax, oqs=True):
    O = V(0, 0); circ(ax, O, _r4c); poly(ax, [_P4c, _Q4c, _R4c, _S4c]); dot(ax, O)
    if oqs: L(ax, O, _Q4c, 1.2); L(ax, O, _S4c, 1.2)
    names(ax, ((O, 'O', .05, .28), (_P4c, 'P', 0, .26), (_Q4c, 'Q', -.27, 0), (_S4c, 'S', .27, 0), (_R4c, 'R', 0, -.27)))
@fig('cu23_4s')
def _(ax): _cu4(ax)
@fig('cu23_4kh')
def _(ax):
    _cu4(ax); E = -_P4c; dash(ax, _P4c, E); dot(ax, E); lab(ax, E, 'E', .05, -.28)
    angmark(ax, _P4c, _Q4c, V(0, 0), .55, '1', fs=8, rr=.8); angmark(ax, _P4c, V(0, 0), _S4c, .55, '2', fs=8, rr=.8)
    angmark(ax, V(0, 0), _Q4c, E, .3, '3', fs=8, rr=.5); angmark(ax, V(0, 0), E, _S4c, .3, '4', fs=8, rr=.5)
@fig('cu23_4g')
def _(ax):
    _cu4(ax, False); O = V(0, 0); L(ax, _P4c, _R4c, 1.4); L(ax, _Q4c, _S4c, 1.4); M = _ix(_P4c, _R4c, _Q4c, _S4c); dot(ax, M); lab(ax, M, 'M', .22, -.22)
    for q in (_P4c, _Q4c, _R4c, _S4c): dash(ax, O, q)
    angmark(ax, M, _P4c, _Q4c, .3)
@fig('cu23_5k')
def _(ax): semicircle(ax)
@fig('cu23_5kh')
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); D, E, F = U(200) * r, U(110) * r, U(20) * r; G1 = U(-80) * r; G = D + (G1 - D) * .72
    poly(ax, [D, E, F, G]); dash(ax, G, G1); dash(ax, F, G1); dot(ax, G1)
    names(ax, ((D, 'D', -.27, 0), (E, 'E', -.05, .27), (F, 'F', .27, .05), (G, 'G', .1, .27), (G1, "G'", .1, -.28)))
@fig('cu23_5g')
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); D, E, F, G = U(180) * r, U(100) * r, U(15) * r, U(-70) * r
    poly(ax, [D, E, F, G]); L(ax, D, F, 1.4); dot(ax, O)
    for q in (E, F, G): dash(ax, O, q)
    angmark(ax, D, E, F, .6, n=1); angmark(ax, D, F, G, .7, n=2)
    names(ax, ((D, 'D', -.27, 0), (E, 'E', -.05, .27), (F, 'F', .27, .05), (G, 'G', .1, -.28), (O, 'O', -.05, -.28)))
@fig('cu23_6k')
def _(ax): equilateral(ax, 3.5)
@fig('cu23_6kh')
def _(ax): s = .6; incircle(ax, V(3 * s, 4 * s), V(0, 0), V(6 * s, 0))
@fig('cu23_6g')
def _(ax): kite_tangents(ax, 1.8, 50, '4.5 cm')
@fig('cu23_7s')
def _(ax):
    s = 1.0; E, D, F = V(0, 0), V(0, 2 * s), V(2 * math.sqrt(3) * s, 0); poly(ax, [D, E, F]); right(ax, E, 0, .18)
    names(ax, ((D, 'D', 0, .25), (E, 'E', -.25, -.05), (F, 'F', .27, 0))); lab(ax, mid(D, E), '2', -.25, 0, 11, False); lab(ax, mid(E, F), '2√3', 0, -.28, 11, False)
GRAPHS['cu23_10g'] = dict(xs=[21.5, 31.5, 41.5, 51.5, 61.5, 71.5, 81.5, 91.5, 101.5], ys=[0, 7, 10, 13, 9, 5, 8, 4, 0], xlab='X: class mid-value (marks)', ylab='Y: frequency',
                         xt=[21.5, 31.5, 41.5, 51.5, 61.5, 71.5, 81.5, 91.5, 101.5], yt=range(0, 16, 2), xlim=(16, 107), ylim=(0, 15))
GRAPHS['cu23_11g'] = dict(xs=[29, 39, 49, 59, 69, 79, 89, 99], ys=[0, 4, 10, 17, 27, 36, 43, 45], xlab='X: upper class limit (marks)', ylab='Y: cumulative frequency',
                         xt=[29, 39, 49, 59, 69, 79, 89, 99], yt=range(0, 50, 5), xlim=(26, 102), ylim=(0, 49))

# ======================= ময়মনসিংহ ২০২৩ =======================
@fig('my23_4k')
def _(ax): equilateral(ax, 4 * .8)
@fig('my23_4kh')
def _(ax): tri_diff(ax, 5, 50, 2)
@fig('my23_4g')
def _(ax): para_diag(ax, 7 * .7, 5 * .7, 65)
_r5m = 1.8; _A5m, _D5m, _B5m, _C5m = U(150) * _r5m, U(30) * _r5m, U(205) * _r5m, U(-25) * _r5m
def _my5(ax):
    O = V(0, 0); circ(ax, O, _r5m); poly(ax, [_A5m, _B5m, _C5m, _D5m]); dot(ax, O)
    names(ax, ((O, 'O', .2, .15), (_A5m, 'A', -.22, .15), (_D5m, 'D', .22, .15), (_B5m, 'B', -.27, -.05), (_C5m, 'C', .25, -.1)))
@fig('my23_5s')
def _(ax): _my5(ax)
@fig('my23_5kh')
def _(ax):
    _my5(ax); L(ax, _B5m, _D5m, 1.3); angmark(ax, _D5m, _A5m, _B5m, .5, n=1); angmark(ax, _B5m, _D5m, _C5m, .5, n=1)
    for q in (_A5m, _B5m, _C5m, _D5m): dash(ax, V(0, 0), q)
@fig('my23_5g')
def _(ax):
    O = V(0, 0); circ(ax, O, _r5m); A, D, B = U(150) * _r5m, U(55) * _r5m, U(205) * _r5m; C = -A; poly(ax, [A, B, C, D]); L(ax, D, B, 1.2)
    dash(ax, A, C); dot(ax, O); right2(ax, D, A, C, .16)
    names(ax, ((O, 'O', .05, .28), (A, 'A', -.22, .15), (D, 'D', .1, .25), (B, 'B', -.27, -.05), (C, 'C', .25, -.1)))
_r6m = 1.8; _P6m, _Q6m, _R6m, _T6m = U(90) * _r6m, U(195) * _r6m, U(270) * _r6m, U(32) * _r6m
def _my6(ax):
    O = V(0, 0); circ(ax, O, _r6m); poly(ax, [_P6m, _Q6m, _R6m, _T6m]); dot(ax, O)
    names(ax, ((O, 'O', -.25, .05), (_P6m, 'P', 0, .26), (_Q6m, 'Q', -.27, 0), (_R6m, 'R', 0, -.27), (_T6m, 'T', .27, .03)))
@fig('my23_6s')
def _(ax): _my6(ax)
@fig('my23_6k')
def _(ax): diam_big(ax)
@fig('my23_6kh')
def _(ax): tangents2(ax, ('S', 'P', 'R'))
@fig('my23_6g')
def _(ax): _my6(ax); dash(ax, V(0, 0), _Q6m); dash(ax, V(0, 0), _T6m); angmark(ax, V(0, 0), _Q6m, _T6m, .3, '1', fs=8, rr=.5)
@fig('my23_7s')
def _(ax):
    Q, P, R = V(0, 0), V(0, 1.6), V(2.4, 0); poly(ax, [P, Q, R]); right(ax, Q, 0, .16)
    names(ax, ((P, 'P', 0, .25), (Q, 'Q', -.22, -.12), (R, 'R', .25, -.05))); lab(ax, mid(P, Q), 'x', -.22, 0); lab(ax, mid(P, R), 'y', .15, .2)
@fig('my23_8s1')
def _(ax):
    Q, R = V(0, 0), V(3, 0); P = V(1.5, 2.0); poly(ax, [P, Q, R])
    names(ax, ((P, 'P', 0, .25), (Q, 'Q', -.22, -.12), (R, 'R', .22, -.12))); lab(ax, mid(P, Q), '50 cm', -.45, .05, 9, False); lab(ax, mid(Q, R), '60 cm', 0, -.25, 9, False)
@fig('my23_8s2')
def _(ax):
    A, B, C, D = V(0, 0), V(4.2, 0), V(3.3, 1.3), V(.6, 1.3); poly(ax, [A, B, C, D])
    names(ax, ((A, 'A', -.2, -.15), (B, 'B', .2, -.15), (C, 'C', .2, .15), (D, 'D', -.2, .15)))
    lab(ax, mid(A, B), '84 cm', 0, -.25, 9, False); lab(ax, mid(D, C), '54 cm', 0, .25, 9, False); lab(ax, mid(A, D), '12 cm', -.5, 0, 9, False); lab(ax, mid(B, C), '18 cm', .55, 0, 9, False)
GRAPHS['my23_10g'] = dict(xs=[144, 149, 154, 159, 164, 169, 174], ys=[0, 5, 15, 30, 42, 48, 50], xlab='X: upper class limit (cm)', ylab='Y: cumulative frequency',
                         xt=[144, 149, 154, 159, 164, 169, 174], yt=range(0, 56, 5), xlim=(141, 177), ylim=(0, 55))
GRAPHS['my23_11g'] = dict(xs=[31.5, 41.5, 51.5, 61.5, 71.5, 81.5, 91.5, 101.5], ys=[0, 3, 6, 8, 8, 3, 2, 0], xlab='X: class mid-value (marks)', ylab='Y: frequency',
                         xt=[31.5, 41.5, 51.5, 61.5, 71.5, 81.5, 91.5, 101.5], yt=range(0, 11, 1), xlim=(26, 107), ylim=(0, 10))

# ======================= চট্টগ্রাম ২০২৩ =======================
@fig('ct23_4k')
def _(ax): square(ax, 3)
@fig('ct23_4kh')
def _(ax): tri_sum(ax, 5, 60, 7, nm=('A', 'B', 'C', 'D', 'X', 'Y'))
@fig('ct23_4g')
def _(ax): trap(ax, 5, 7, 70, 60, s=.85)
@fig('ct23_5k')
def _(ax): arc_centre(ax)
@fig('ct23_5kh')
def _(ax):
    s = .4; M, N = V(0, 0), V((4 + 4.5) * s, 0); P = V(4 * s, 0); circ(ax, M, 4 * s); circ(ax, N, 4.5 * s); L(ax, M, P, 1.3); L(ax, P, N, 1.3)
    L(ax, P + V(0, 1.9), P - V(0, 1.9), 1.6); right2(ax, P, M, P + V(0, 1), .15); right2(ax, P, N, P + V(0, 1), .15); dot(ax, M); dot(ax, N); dot(ax, P)
    names(ax, ((M, 'M', 0, -.27), (N, 'N', 0, -.27), (P, 'P', .2, -.25), (P + V(0, 1.9), 'T', .2, 0), (P - V(0, 1.9), "T'", .22, 0)))
@fig('ct23_5g')
def _(ax): circum_tri(ax, 5.5, 4.5, 4)
_r6c = 1.8; _C6c, _D6c, _E6c = U(90) * _r6c, U(215) * _r6c, U(-35) * _r6c
def _ct6(ax, md=True):
    M = V(0, 0); circ(ax, M, _r6c); L(ax, _C6c, _D6c, 1.8); L(ax, _C6c, _E6c, 1.8); dot(ax, M)
    if md: L(ax, M, _D6c, 1.3); L(ax, M, _E6c, 1.3)
    names(ax, ((M, 'M', 0, -.3), (_C6c, 'C', 0, .26), (_D6c, 'D', -.25, -.1), (_E6c, 'E', .25, -.1)))
@fig('ct23_6s')
def _(ax): _ct6(ax)
@fig('ct23_6kh')
def _(ax):
    _ct6(ax); F = -_C6c; dash(ax, _C6c, F); dot(ax, F); lab(ax, F, 'F', 0, -.27)
    angmark(ax, _C6c, _D6c, V(0, 0), .55, '1', fs=8, rr=.8); angmark(ax, _C6c, V(0, 0), _E6c, .55, '2', fs=8, rr=.8)
    angmark(ax, V(0, 0), _D6c, F, .3, '3', fs=8, rr=.5); angmark(ax, V(0, 0), F, _E6c, .3, '4', fs=8, rr=.5)
@fig('ct23_6g')
def _(ax):
    _ct6(ax, False); M = V(0, 0); F, G = mid(_C6c, _D6c), mid(_C6c, _E6c); L(ax, M, F, 1.2); L(ax, M, G, 1.2); dash(ax, M, _C6c)
    right2(ax, F, _C6c, M, .14); right2(ax, G, _C6c, M, .14); names(ax, ((F, 'F', -.22, .12), (G, 'G', .22, .12)))
GRAPHS['ct23_10g'] = dict(xs=[34, 39, 44, 49, 54, 59, 64], ys=[0, 9, 22, 42, 49, 55, 60], xlab='X: upper class limit (Tk)', ylab='Y: cumulative frequency',
                         xt=[34, 39, 44, 49, 54, 59, 64], yt=range(0, 66, 6), xlim=(31, 67), ylim=(0, 65))
GRAPHS['ct23_11g'] = dict(xs=[27, 32, 37, 42, 47, 52, 57], ys=[0, 6, 9, 13, 8, 6, 0], xlab='X: class mid-value (marks)', ylab='Y: frequency',
                         xt=[27, 32, 37, 42, 47, 52, 57], yt=range(0, 16, 2), xlim=(24, 60), ylim=(0, 15))

# ======================= ঢাকা ২০২৩ =======================
@fig('dh23_4k')
def _(ax): square(ax, 3.2)
@fig('dh23_4kh')
def _(ax): tri_diff(ax, 5, 45, 2)
@fig('dh23_4g')
def _(ax): kite_tangents(ax, 1.5, 60, '2.5 cm')
def _dh5(ax, m, n, o, p, radii=False):
    C = V(0, 0); r = 1.8; circ(ax, C, r); M, N, O, P = (U(t) * r for t in (m, n, o, p)); L(ax, M, N, 1.8); L(ax, O, P, 1.8)
    A, B = mid(M, N), mid(O, P); L(ax, A, B, 1.2); right2(ax, A, M, B, .14); right2(ax, B, O, A, .14); dot(ax, C)
    if radii: dash(ax, C, N); dash(ax, C, O)
    else: L(ax, N, O, 1.3)
    names(ax, ((M, 'M', -.2, .2), (N, 'N', -.2, -.2), (O, 'O', .2, .2), (P, 'P', .2, -.2), (A, 'A', -.25, 0), (B, 'B', .25, 0), (C, 'C', .05, -.27)))
@fig('dh23_5s')
def _(ax): _dh5(ax, 120, 240, 60, -60)
@fig('dh23_5g')
def _(ax): _dh5(ax, 105, 255, 45, -45, radii=True)
@fig('dh23_6s')
def _(ax): _cu4(ax, False)
@fig('dh23_6kh')
def _(ax):
    _cu4(ax); E = -_P4c; dash(ax, _P4c, E); dot(ax, E); lab(ax, E, 'E', .05, -.28)
    angmark(ax, _P4c, _Q4c, V(0, 0), .55, '1', fs=8, rr=.8); angmark(ax, _P4c, V(0, 0), _S4c, .55, '2', fs=8, rr=.8)
    angmark(ax, V(0, 0), _Q4c, E, .3, '3', fs=8, rr=.5); angmark(ax, V(0, 0), E, _S4c, .3, '4', fs=8, rr=.5)
@fig('dh23_6g')
def _(ax):
    _cu4(ax, False); O = V(0, 0); L(ax, _P4c, _R4c, 1.4); L(ax, _Q4c, _S4c, 1.4); M = _ix(_P4c, _R4c, _Q4c, _S4c); dot(ax, M); lab(ax, M, 'M', .22, -.22)
    for q in (_P4c, _Q4c, _R4c, _S4c): dash(ax, O, q)
    angmark(ax, M, _P4c, _Q4c, .3)
GRAPHS['dh23_10g'] = dict(xs=[20.5, 30.5, 40.5, 50.5, 60.5, 70.5, 80.5, 90.5], ys=[0, 6, 11, 17, 21, 9, 6, 0], xlab='X: class mid-value (marks)', ylab='Y: frequency',
                         xt=[20.5, 30.5, 40.5, 50.5, 60.5, 70.5, 80.5, 90.5], yt=range(0, 25, 3), xlim=(15, 96), ylim=(0, 24))
GRAPHS['dh23_11g'] = dict(xs=[60, 65, 70, 75, 80, 85, 90, 95], ys=[0, 4, 11, 20, 32, 40, 47, 50], xlab='X: upper class limit (marks)', ylab='Y: cumulative frequency',
                         xt=[60, 65, 70, 75, 80, 85, 90, 95], yt=range(0, 56, 5), xlim=(57, 98), ylim=(0, 55))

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
