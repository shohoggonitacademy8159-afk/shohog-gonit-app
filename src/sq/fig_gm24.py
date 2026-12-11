# এসএসসি সাধারণ গণিত: কুমিল্লা ২০২৫ এবং ২০২৪ এর বোর্ড প্রশ্ন — সমাধানের চিত্র। সাদা-কালো।
# সাহায্যকারী ফাংশন fig_gm25 / fig_gm25b থেকে। উদ্দীপকের চিত্র (…s, …s1, …s2) কেবল যেখানে মূল প্রশ্নে চিত্র আছে।
import math, numpy as np
from fig_gm25 import (plt, V, U, new, save, L, thin, dash, arc, mark, lab, dot, right2, right, ticks, perp_bis, tri_sum, square,
                      para_diag, ix_circles, poly, circ, names, angmark, mid, graph, balloon, line_circle)
from fig_gm25b import ext_angle, median_ext, bisectors, circum_eq, tangent_at
FIGS = {}
GRAPHS = {}
def fig(name):
    def deco(fn): FIGS[name] = fn; return fn
    return deco
def _ix(a, b, c, d): t = np.linalg.solve(np.array([b - a, c - d]).T, c - a); return a + (b - a) * t[0]
def foot(p, a, b): d = (b - a) / np.hypot(*(b - a)); return a + d * ((p - a) @ d)
# ---------------- সাধারণ অঙ্কন ----------------
def mid_ext(ax, nm=('P', 'Q', 'R', 'S', 'T', 'U'), A=V(1.1, 2.4), B=V(0, 0), C=V(3.2, 0)):
    """মধ্যবিন্দু উপপাদ্য: S, T যথাক্রমে AB, AC এর মধ্যবিন্দু; ST কে U পর্যন্ত বর্ধিত (TU = ST), C, U যোগ"""
    S, T = mid(A, B), mid(A, C); Uu = 2 * T - S; poly(ax, [A, B, C]); L(ax, S, T, 1.4); dash(ax, T, Uu); dash(ax, C, Uu)
    ticks(ax, A, S, 1); ticks(ax, S, B, 1); ticks(ax, A, T, 2); ticks(ax, T, C, 2); angmark(ax, T, A, S, .25); angmark(ax, T, Uu, C, .25)
    names(ax, ((A, nm[0], 0, .25), (B, nm[1], -.22, -.12), (C, nm[2], .2, -.12), (S, nm[3], -.25, .05), (T, nm[4], .02, .28), (Uu, nm[5], .22, .1)))
def mid_area(ax, nm=('P', 'Q', 'R', 'S', 'T'), A=V(1.1, 2.4), B=V(0, 0), C=V(3.2, 0)):
    """S, T মধ্যবিন্দু; S, R যোগ (মধ্যমা)"""
    S, T = mid(A, B), mid(A, C); poly(ax, [A, B, C]); L(ax, S, T, 1.4); dash(ax, S, C)
    ticks(ax, A, S, 1); ticks(ax, S, B, 1); ticks(ax, A, T, 2); ticks(ax, T, C, 2)
    names(ax, ((A, nm[0], 0, .25), (B, nm[1], -.22, -.12), (C, nm[2], .2, -.12), (S, nm[3], -.25, .05), (T, nm[4], .22, .1)))
def semicircle(ax, nm=('A', 'B', 'C')):
    O = V(0, 0); r = 1.8; circ(ax, O, r); A, B, C = V(-r, 0), V(r, 0), U(60) * r; L(ax, A, B, 1.6); L(ax, A, C, 1.8); L(ax, B, C, 1.8); dash(ax, O, C); dot(ax, O)
    angmark(ax, A, B, C, .45, '1', fs=9, rr=.7); angmark(ax, C, A, O, .4, '2', fs=9, rr=.65); angmark(ax, C, O, B, .32, '3', fs=9, rr=.55); angmark(ax, B, C, A, .45, '4', fs=9, rr=.7)
    names(ax, ((O, 'O', 0, -.28), (A, nm[0], -.25, 0), (B, nm[1], .25, 0), (C, nm[2], .1, .25)))
def chord_perp(ax, nm=('A', 'B', 'P')):
    O = V(0, 0); r = 1.8; circ(ax, O, r); A, B = U(215) * r, U(-35) * r; P = mid(A, B); L(ax, A, B, 1.8); L(ax, O, P, 1.4); dash(ax, O, A); dash(ax, O, B); dot(ax, O)
    right2(ax, P, B, O, .17); ticks(ax, A, P, 1); ticks(ax, P, B, 1)
    names(ax, ((O, 'O', 0, .25), (A, nm[0], -.25, -.05), (B, nm[1], .25, -.05), (P, nm[2], 0, -.27)))
def equal_chords(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); A, B = U(220) * r, U(-40) * r; C, D = U(100) * r, U(-20) * r; P, Q = mid(A, B), mid(C, D)
    L(ax, A, B, 1.8); L(ax, C, D, 1.8); L(ax, O, P, 1.3); L(ax, O, Q, 1.3); dash(ax, O, A); dash(ax, O, C); dot(ax, O)
    right2(ax, P, B, O, .15); right2(ax, Q, D, O, .15)
    names(ax, ((O, 'O', -.25, .05), (A, 'A', -.25, -.05), (B, 'B', .25, -.05), (C, 'C', -.05, .27), (D, 'D', .27, -.05), (P, 'P', 0, -.27), (Q, 'Q', .22, .15)))
def find_centre(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r, 1.8); A, B, C, D = U(150) * r, U(40) * r, U(250) * r, U(-20) * r
    L(ax, A, B, 1.4); L(ax, C, D, 1.4); perp_bis(ax, A, B, .62, 1.0); perp_bis(ax, C, D, .62, 1.0); dot(ax, O)
    names(ax, ((A, 'A', -.22, .1), (B, 'B', .22, .1), (C, 'C', -.1, -.27), (D, 'D', .27, -.05), (O, 'O', -.3, -.22)))
def alt_tri(ax, h, b1, b2, s=.5):
    """উচ্চতা h ও ভূমিসংলগ্ন দুটি কোণ b1 (B তে), b2 (C তে): XY রেখা, D তে লম্ব DA = h, A দিয়ে PQ ∥ XY, A তে ∠PAB = b1, ∠QAC = b2"""
    hh = h * s; Dd = V(0, 0); A = V(0, hh); B = V(-hh / math.tan(math.radians(b1)), 0); C = V(hh / math.tan(math.radians(b2)), 0)
    X, Y = V(B[0] - .8, 0), V(C[0] + .8, 0); L(ax, X, Y, .9); P, Q = V(B[0] - .8, hh), V(C[0] + .8, hh); thin(ax, P, Q)
    thin(ax, Dd, A + V(0, .5)); right(ax, Dd, 0, .18); mark(ax, Dd, A, 22)
    poly(ax, [A, B, C]); angmark(ax, A, P, B, .5, f'{b1}°', fs=9, rr=.85); angmark(ax, A, C, Q, .5, f'{b2}°', fs=9, rr=.85)
    angmark(ax, B, C, A, .45, f'{b1}°', fs=9, rr=.8); angmark(ax, C, A, B, .45, f'{b2}°', fs=9, rr=.8)
    names(ax, ((A, 'A', .05, .3), (B, 'B', -.05, -.28), (C, 'C', .05, -.28), (Dd, 'D', .18, -.25), (X, 'X', -.2, 0), (Y, 'Y', .2, 0), (P, 'P', -.2, 0), (Q, 'Q', .2, 0)))
    lab(ax, mid(Dd, A), f'{h:g} cm', .5, 0, 9, False)
def perim_tri(ax, p, x, y, s=.45, nm=('A', 'B', 'C', 'P', 'Q')):
    """পরিসীমা p ও ভূমিসংলগ্ন দুটি কোণ x, y: PQ = p, P তে x ও Q তে y কোণ, এদের সমদ্বিখণ্ডক A তে মিলিত; AP ও AQ এর লম্বসমদ্বিখণ্ডক PQ কে B ও C তে ছেদ করে"""
    P, Q = V(0, 0), V(p * s, 0); a1, a2 = math.radians(x / 2), math.radians(y / 2)
    A = _ix(P, P + V(math.cos(a1), math.sin(a1)), Q, Q + V(-math.cos(a2), math.sin(a2)))
    B = V((A @ A) / (2 * A[0]), 0); Aq = A - Q; C = Q + V(-(Aq @ Aq) / (2 * -Aq[0]), 0)
    L(ax, P - V(.3, 0), Q + V(.3, 0), 1.0)
    thin(ax, P, P + U(x) * 1.3); thin(ax, Q, Q + U(180 - y) * 1.3)
    thin(ax, P, P + (A - P) * 1.12); thin(ax, Q, Q + (A - Q) * 1.12)
    angmark(ax, P, Q, P + U(x), .55, f'{x}°', fs=8, rr=.85); angmark(ax, Q, Q + U(180 - y), P, .55, f'{y}°', fs=8, rr=.85)
    perp_bis(ax, A, P, .7, .25); perp_bis(ax, A, Q, .7, .25)
    poly(ax, [A, B, C], 2.0); dash(ax, A, P); dash(ax, A, Q)
    names(ax, ((A, nm[0], 0, .3), (B, nm[1], .02, -.28), (C, nm[2], .02, -.28), (P, nm[3], -.25, -.05), (Q, nm[4], .25, -.05)))
    return A, B, C
def right_tri(ax, hyp, side, s=.7):
    """সমকোণী ত্রিভুজ: BC = side, B তে লম্ব BE, C কেন্দ্র করে hyp ব্যাসার্ধে চাপ BE কে A তে ছেদ করে"""
    B, C = V(0, 0), V(side * s, 0); A = V(0, math.sqrt(hyp ** 2 - side ** 2) * s); L(ax, V(-1.0, 0), C + V(.4, 0), .9)
    P1, P2 = V(-.7, 0), V(.7, 0); dot(ax, P1); dot(ax, P2); X = V(0, 1.3); mark(ax, P1, X, 18); mark(ax, P2, X, 18); thin(ax, B, A + V(0, .6))
    mark(ax, C, A, 22); poly(ax, [A, B, C]); right(ax, B, 0, .18)
    names(ax, ((A, 'A', -.25, .1), (B, 'B', -.15, -.28), (C, 'C', .2, -.25), (A + V(0, .6), 'E', -.22, .05)))
    lab(ax, mid(B, C), f'{side:g}', 0, -.28, 10, False); lab(ax, mid(A, C), f'{hyp:g}', .3, .15, 10, False)
def square_in(ax, a, s=.5):
    """a বাহুর বর্গ ও এর অন্তর্বৃত্ত"""
    A, B, C, D = square(ax, a * s); O = mid(A, C); dash(ax, A, C); dash(ax, B, D); M = mid(A, B); L(ax, O, M, 1.2); right(ax, M, 0, .15)
    circ(ax, O, a * s / 2, 1.4); dot(ax, O); names(ax, ((O, 'O', .22, .12), (M, 'M', 0, -.28)))
def rhombus_perim(ax, side, deg, s=.6, A=V(0, 0)):
    """বাহু side ও একটি কোণ deg এর রম্বস"""
    a = side * s; B = A + V(a, 0); D = A + U(deg) * a; C = B + D - A; L(ax, A - V(.4, 0), B + V(.5, 0), .9)
    arc(ax, A, .8, -5, deg + 12); thin(ax, A, A + U(deg) * (a + .5)); mark(ax, A, D, 22); mark(ax, B, C, 22); mark(ax, D, C, 22); poly(ax, [A, B, C, D])
    angmark(ax, A, B, D, .45, f'{deg:g}°', rr=.85 if deg > 40 else 1.2)
    names(ax, ((A, 'A', -.25, -.2), (B, 'B', .2, -.25), (C, 'C', .25, .1), (D, 'D', -.25, .1)))
def kite_tangents(ax, r, deg, lbl=''):
    """r ব্যাসার্ধের বৃত্তে দুটি স্পর্শক যাদের অন্তর্ভুক্ত কোণ deg"""
    O = V(0, 0); h = 90 - deg / 2; circ(ax, O, r); A, B = U(h) * r, U(-h) * r; P = V(r / math.cos(math.radians(h)), 0)
    L(ax, O, A, 1.3); L(ax, O, B, 1.3); dot(ax, O)
    L(ax, A, P + (P - A) * .15, 1.9); L(ax, B, P + (P - B) * .15, 1.9); right2(ax, A, O, P, .2); right2(ax, B, O, P, .2)
    angmark(ax, O, A, B, .45, f'{180 - deg:g}°', rr=.9); angmark(ax, P, A, B, .6, f'{deg:g}°', rr=1.05)
    names(ax, ((O, 'O', -.3, 0), (A, 'A', -.1, .28), (B, 'B', -.1, -.3), (P, 'P', .3, 0)))
    if lbl: lab(ax, mid(O, A), lbl, -.3, .05, 10, False)
def incircle(ax, A, B, C, nm=('A', 'B', 'C')):
    """ত্রিভুজের অন্তর্বৃত্ত: ∠B ও ∠C এর সমদ্বিখণ্ডক I তে মিলিত; I থেকে BC এর উপর লম্ব IM"""
    poly(ax, [A, B, C])
    a, b, c = np.hypot(*(B - C)), np.hypot(*(A - C)), np.hypot(*(A - B)); I = (a * A + b * B + c * C) / (a + b + c)
    for v in (B, C): thin(ax, v, v + (I - v) * 1.3)
    for v, p, q in ((B, C, A), (C, A, B)):
        t1 = math.degrees(math.atan2(*(p - v)[::-1])); t2 = math.degrees(math.atan2(*(q - v)[::-1])); d = (t2 - t1) % 360
        if d > 180: t1, d = t2, 360 - d
        arc(ax, v, .55, t1, t1 + d, .8)
    M = foot(I, B, C); dash(ax, I, M); right2(ax, M, C, I, .14); r = np.hypot(*(I - M)); circ(ax, I, r, 1.4); dot(ax, I)
    names(ax, ((A, nm[0], 0, .27), (B, nm[1], -.25, -.12), (C, nm[2], .25, -.12), (I, 'I', .2, .15), (M, 'M', 0, -.27)))
def tree_break(ax, part, gap, deg, total=None, s=.1, nm=('A', 'B', 'C', 'D'), lbl=None):
    """গাছ/খুঁটি: AB দাঁড়ানো অংশ (part), BC ভাঙা অংশ, C তে ভূমি (AC = gap), ∠ACB = deg"""
    A, C = V(0, 0), V(gap * s, 0); B = V(0, part * s); L(ax, V(-.5, 0), C + V(.6, 0), 1.0); L(ax, A, B, 2.2); L(ax, B, C, 2.2); right(ax, A, 0, .18)
    if total: dash(ax, B, V(0, total * s)); lab(ax, V(0, total * s), nm[3], -.28, 0)
    angmark(ax, C, B, A, .6, f'{deg}°', rr=1.0)
    names(ax, ((A, nm[0], -.25, -.15), (B, nm[1], -.28, 0), (C, nm[2], .2, -.22)))
    if lbl: lab(ax, mid(A, C), lbl, 0, -.3, 10, False)
def two_obs(ax, h, a1, a2, s=.1, nm=('A', 'C', 'D', 'B'), lbl=None, far_first=True):
    """মিনার AB (উচ্চতা h), একই দিকে দুই বিন্দু C (দূরে, উন্নতি a1) ও D (কাছে, a2)"""
    B = V(0, 0); A = V(0, h * s); D = V(-h / math.tan(math.radians(a2)) * s, 0); C = V(-h / math.tan(math.radians(a1)) * s, 0)
    L(ax, C - V(.4, 0), B + V(.4, 0), 1.0); L(ax, B, A, 2.2); L(ax, C, A, 1.5); L(ax, D, A, 1.5); right(ax, B, 90, .18)
    angmark(ax, C, B, A, .6, f'{a1}°', rr=1.0); angmark(ax, D, B, A, .45, f'{a2}°', rr=.8)
    names(ax, ((A, nm[0], .25, 0), (C, nm[1], -.2, -.22), (D, nm[2], 0, -.28), (B, nm[3], .25, -.15)))
    if lbl: lab(ax, mid(C, D), lbl, 0, -.32, 10, False)
# ======================= কুমিল্লা ২০২৫ =======================
@fig('cu25_4k')
def _(ax):
    A, B = V(0, 0), V(6 * .5, 0); C = U(60) * 8 * .5; poly(ax, [A, B, C]); D = foot(C, A, B); dash(ax, C, D); right(ax, D, 0, .15)
    angmark(ax, A, B, C, .4, '60°', fs=9, rr=.75); names(ax, ((A, 'A', -.22, -.12), (B, 'B', .22, -.12), (C, 'C', 0, .27), (D, 'D', 0, -.27)))
    lab(ax, mid(A, B), '6', -.55, -.25, 10, False); lab(ax, mid(A, C), '8', -.3, .1, 10, False)
@fig('cu25_4kh')
def _(ax): mid_ext(ax)
@fig('cu25_4g')
def _(ax): mid_area(ax)
@fig('cu25_5k')
def _(ax): find_centre(ax)
@fig('cu25_5kh')
def _(ax): alt_tri(ax, 6, 60, 45)
@fig('cu25_5g')
def _(ax): square_in(ax, 6)
@fig('cu25_6k')
def _(ax): tangent_at(ax, 2.0, 'r')
_O7, _r7 = V(0, 0), 1.9
@fig('cu25_6kh')   # MK ব্যাস, ∠MLK = 90°
def _(ax):
    M, K, Ll, N = U(195) * _r7, U(15) * _r7, U(110) * _r7, U(-80) * _r7; circ(ax, _O7, _r7); poly(ax, [K, Ll, M, N]); dash(ax, Ll, N)
    L(ax, _O7, M, 1.2); L(ax, _O7, K, 1.2); dot(ax, _O7); right2(ax, Ll, M, K, .2)
    names(ax, ((_O7, 'O', 0, -.27), (M, 'M', -.27, 0), (K, 'K', .27, 0), (Ll, 'L', 0, .27), (N, 'N', 0, -.27)))
@fig('cu25_6g')
def _(ax):
    K, Ll, M, N = U(20) * _r7, U(120) * _r7, U(210) * _r7, U(-80) * _r7; circ(ax, _O7, _r7); poly(ax, [K, Ll, M, N]); dash(ax, _O7, Ll); dash(ax, _O7, N); dot(ax, _O7)
    angmark(ax, M, N, Ll, .4); angmark(ax, K, Ll, N, .4, n=2)
    arc(ax, _O7, .28, -80, 120, .9); arc(ax, _O7, .42, 120, 280, .9)
    lab(ax, _O7 + U(20) * .5, '1', fs=9, it=False); lab(ax, _O7 + U(200) * .65, '2', fs=9, it=False)
    names(ax, ((_O7, 'O', -.62, .25), (M, 'M', -.27, 0), (K, 'K', .27, 0), (Ll, 'L', 0, .27), (N, 'N', .05, -.27)))
@fig('cu25_8s1')
def _(ax):
    s = .16; C, A = V(18 * s, 0), V(18 * s, 18 * s); B = V(0, 0); Dd = V(-.3, 18 * s)
    L(ax, Dd, A, 1.4); poly(ax, [A, B, C], 1.6); right(ax, C, 90, .18); angmark(ax, A, Dd, B, .5, '45°', fs=10, rr=.8)
    names(ax, ((A, 'A', .1, .22), (B, 'B', -.22, 0), (C, 'C', .22, -.05), (Dd, 'D', -.22, 0))); lab(ax, mid(A, C), '18 m', .45, 0, 10, False)
@fig('cu25_8s2')
def _(ax):
    s = .22; R, Q = V(0, 0), V(12 * s, 0); S = V(12 * s, 4 * math.sqrt(3) * s); P = V(12 * s, 12 * math.sqrt(3) * s)
    L(ax, R, Q, 1.6); L(ax, Q, P + V(0, .2), 1.6); L(ax, R, S, 1.6); right(ax, Q, 90, .18); ticks(ax, R, S, 2); ticks(ax, S, P, 2)
    angmark(ax, R, Q, S, .6, '30°', fs=10, rr=1.0)
    names(ax, ((P, 'P', .22, 0), (Q, 'Q', .22, -.1), (R, 'R', -.22, 0), (S, 'S', .22, 0))); lab(ax, mid(R, Q), '12 m', 0, -.28, 10, False)
GRAPHS['cu25_10g'] = dict(xs=[20, 30, 40, 50, 60, 70], ys=[0, 8, 20, 35, 53, 60], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[20, 30, 40, 50, 60, 70], yt=range(0, 66, 5), xlim=(18, 72), ylim=(0, 65))
GRAPHS['cu25_11g'] = dict(xs=[25.5, 35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5, 105.5], ys=[0, 6, 8, 10, 12, 5, 7, 2, 0], xlab='X: class mid-value', ylab='Y: frequency',
                         xt=[25.5, 35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5, 105.5], yt=range(0, 15, 2), xlim=(20, 110), ylim=(0, 14))
# ======================= ঢাকা ২০২৪ =======================
@fig('dh24_4k')
def _(ax): ext_angle(ax, ('A', 'B', 'C', 'D', 'K'))
@fig('dh24_4kh')   # BC কে D পর্যন্ত এবং CB কে E পর্যন্ত বর্ধিত
def _(ax):
    A, B, C = V(1.2, 2.3), V(0, 0), V(3.0, 0); D, E = V(4.3, 0), V(-1.3, 0); poly(ax, [A, B, C]); L(ax, C, D, 1.6); L(ax, B, E, 1.6)
    angmark(ax, C, D, A, .4, '', n=2); angmark(ax, B, A, E, .4); angmark(ax, A, B, C, .35, '', n=1)
    names(ax, ((A, 'A', 0, .25), (B, 'B', 0, -.28), (C, 'C', 0, -.28), (D, 'D', .2, -.15), (E, 'E', -.2, -.15)))
@fig('dh24_4g')
def _(ax): median_ext(ax, ('A', 'B', 'C', 'F', 'G'))
@fig('dh24_5k')
def _(ax): semicircle(ax)
@fig('dh24_5kh')
def _(ax): chord_perp(ax)
@fig('dh24_5g')
def _(ax): equal_chords(ax)
@fig('dh24_6k')
def _(ax): square(ax, 2.75)
@fig('dh24_6kh')
def _(ax): para_diag(ax, 5 * .7, 7 * .7, 45)
@fig('dh24_6g')
def _(ax): tri_sum(ax, 4 * .8, 45, 7 * .8, nm=('A', 'B', 'C', 'D', 'X', 'Y'))
@fig('dh24_8s1')
def _(ax):
    s = .16 / 100; h = 750 * (3 - math.sqrt(3)); A = V(0, h * s); B = V(0, 0); M, N = V(-h * s, 0), V(h / math.sqrt(3) * s, 0)
    L(ax, M, N, 1.6); L(ax, A, M, 1.6); L(ax, A, N, 1.6); L(ax, A, B, 1.4); right(ax, B, 0, .15); L(ax, A - V(2.2, 0), A + V(1.6, 0), 1.2)
    angmark(ax, A, A - V(1, 0), M, .5, '45°', fs=9, rr=.82); angmark(ax, A, N, A + V(1, 0), .5, '60°', fs=9, rr=.82)
    names(ax, ((A, 'A', 0, .25), (B, 'B', .05, -.27), (M, 'M', -.15, -.25), (N, 'N', .15, -.25), (A - V(2.2, 0), "M'", -.25, 0), (A + V(1.6, 0), "N'", .25, 0)))
@fig('dh24_8s2')
def _(ax):
    s = .1; S, Q = V(0, 0), V(15 * s, 0); R = V(15 * s, 5 * math.sqrt(3) * s); P = V(15 * s, 15 * math.sqrt(3) * s)
    L(ax, S, Q, 1.6); L(ax, Q, P + V(0, .2), 1.6); L(ax, S, R, 1.6); right(ax, Q, 90, .16); ticks(ax, S, R, 2); ticks(ax, R, P, 2)
    angmark(ax, R, S, Q, .35, '60°', fs=9, rr=.62)
    names(ax, ((P, 'P', .22, 0), (Q, 'Q', .22, -.1), (R, 'R', .22, .05), (S, 'S', -.22, 0))); lab(ax, mid(S, Q), '15 m', 0, -.28, 10, False)
GRAPHS['dh24_10g'] = dict(xs=[5.5, 15.5, 25.5, 35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5, 105.5], ys=[0, 6, 16, 12, 13, 20, 5, 4, 3, 1, 0], xlab='X: class mid-value', ylab='Y: frequency',
                         xt=[5.5, 15.5, 25.5, 35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5, 105.5], yt=range(0, 23, 2), xlim=(0, 110), ylim=(0, 22))
GRAPHS['dh24_11g'] = dict(xs=[35, 40, 45, 50, 55, 60, 65, 70], ys=[0, 4, 12, 23, 38, 51, 57, 60], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[35, 40, 45, 50, 55, 60, 65, 70], yt=range(0, 66, 5), xlim=(33, 72), ylim=(0, 65))
# ======================= ময়মনসিংহ ২০২৪ =======================
_A4, _B4, _C4 = V(2.0, 2.3), V(0, 0), V(3.2, 0)
@fig('my24_4kh')
def _(ax): median_ext(ax, ('A', 'B', 'C', 'D', 'G'))
@fig('my24_4g')    # AB > AC, AP ∠A এর সমদ্বিখণ্ডক
def _(ax):
    c, b = np.hypot(*(_A4 - _B4)), np.hypot(*(_A4 - _C4)); P = _B4 + (_C4 - _B4) * c / (b + c); poly(ax, [_A4, _B4, _C4]); L(ax, _A4, P, 1.4)
    angmark(ax, _A4, _B4, P, .5); angmark(ax, _A4, P, _C4, .6); angmark(ax, P, _C4, _A4, .3, '2', fs=9, rr=.5); angmark(ax, P, _A4, _B4, .3, '1', fs=9, rr=.5)
    names(ax, ((_A4, 'A', 0, .25), (_B4, 'B', -.22, -.12), (_C4, 'C', .22, -.12), (P, 'P', 0, -.28)))
@fig('my24_5k')
def _(ax): tangent_at(ax, 2.0, '2 cm')
@fig('my24_5kh')
def _(ax): right_tri(ax, 5, 3)
@fig('my24_5g')
def _(ax): perim_tri(ax, 12, 60, 45)
_O8, _r8 = V(0, 0), 1.9
_P8 = U(195) * _r8; _S8 = -_P8; _Q8 = U(-45) * _r8; _R8 = mid(_P8, _Q8)
@fig('my24_6s')
def _(ax):
    circ(ax, _O8, _r8); L(ax, _P8, _S8, 1.5); L(ax, _P8, _Q8, 1.5); L(ax, _O8, _Q8, 1.5); L(ax, _S8, _Q8, 1.5); L(ax, _O8, _R8, 1.3); right2(ax, _R8, _Q8, _O8, .14)
    angmark(ax, _Q8, _P8, _O8, .45, '30°', fs=8, rr=.75); angmark(ax, _O8, _Q8, _S8, .5)
    names(ax, ((_O8, 'O', -.05, .27), (_P8, 'P', -.25, 0), (_Q8, 'Q', .2, -.2), (_R8, 'R', 0, -.27), (_S8, 'S', .22, .1)))
@fig('my24_8kh')
def _(ax): balloon(ax, 60, 30, 5.0, nm=('A', 'B', 'O', 'M'), lbl='1 km')
GRAPHS['my24_10g'] = dict(xs=[29, 35, 41, 47, 53, 59, 65], ys=[0, 3, 13, 31, 56, 64, 70], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[29, 35, 41, 47, 53, 59, 65], yt=range(0, 76, 5), xlim=(27, 67), ylim=(0, 75))
GRAPHS['my24_11g'] = dict(xs=[58, 63, 68, 73, 78, 83, 88, 93], ys=[0, 4, 5, 8, 6, 6, 1, 0], xlab='X: class mid-value (marks)', ylab='Y: frequency',
                         xt=[58, 63, 68, 73, 78, 83, 88, 93], yt=range(0, 11, 1), xlim=(55, 96), ylim=(0, 10))

# ---------------- ধাপ ২ এর সাধারণ অঙ্কন ----------------
def angle75(ax):
    """75° কোণ: A তে লম্ব AQ (90°) ও 60° কোণ (AP) এঁকে এদের মাঝের 30° কোণকে সমদ্বিখণ্ডন"""
    A = V(0, 0); B = V(3.2, 0); L(ax, V(-1.3, 0), B, 1.6); P1, P2 = V(-.9, 0), V(.9, 0); X = V(0, 2.1); mark(ax, P1, X, 14); mark(ax, P2, X, 14)
    r = 1.3; arc(ax, A, r, -5, 100); M60 = U(60) * r; mark(ax, V(r, 0), M60, 20)
    thin(ax, A, U(90) * 2.7); thin(ax, A, U(60) * 2.7)
    Y = U(75) * 2.1; mark(ax, M60, Y, 14); mark(ax, U(90) * r, Y, 14); L(ax, A, U(75) * 3.1, 1.8)
    angmark(ax, A, B, U(75), .55, '75°', fs=10, rr=.95)
    names(ax, ((A, 'A', -.2, -.22), (B, 'B', .2, -.2), (U(60) * 2.7, 'P', .18, 0), (U(90) * 2.7, 'Q', -.2, .05), (U(75) * 3.1, 'C', .1, .2)))
def eq_median(ax, nm=('A', 'B', 'C', 'D')):
    s = 3.4; B, C = V(0, 0), V(s, 0); A = V(s / 2, s * math.sqrt(3) / 2); D = mid(B, C); poly(ax, [A, B, C]); L(ax, A, D, 1.4); right(ax, D, 0, .16)
    for p, q in ((A, B), (A, C)): ticks(ax, p, q, 2)
    ticks(ax, B, D, 1); ticks(ax, D, C, 1); angmark(ax, A, B, D, .5); angmark(ax, A, D, C, .6)
    names(ax, ((A, nm[0], 0, .25), (B, nm[1], -.22, -.12), (C, nm[2], .22, -.12), (D, nm[3], 0, -.28)))
def ext_tangent(ax):
    """বহিঃস্থ P থেকে স্পর্শক: PO এর মধ্যবিন্দু M, M কেন্দ্রিক MO ব্যাসার্ধের বৃত্ত মূল বৃত্তকে T, T′ এ ছেদ করে"""
    O = V(0, 0); r = 1.4; circ(ax, O, r); P = V(4.0, 0); L(ax, O, P, 1.0); M = mid(O, P); perp_bis(ax, O, P, .62, .3)
    m = np.hypot(*(M - O)); arc(ax, M, m, 60, 300, .8); T = ix_circles(O, r, M, m, True); T2 = ix_circles(O, r, M, m, False)
    L(ax, P, T + (T - P) * .35, 1.8); L(ax, P, T2 + (T2 - P) * .35, 1.8); dash(ax, O, T); right2(ax, T, O, P, .15); dot(ax, O); dot(ax, M)
    names(ax, ((O, 'O', -.25, 0), (P, 'P', .25, 0), (M, 'M', .15, -.25), (T, 'T', 0, .27), (T2, "T'", 0, -.3)))
def cyc4(ax, pts, nm, joins=(), marks=(), O=V(0, 0), r=1.9, extra=None):
    circ(ax, O, r); P = [U(t) * r + O for t in pts]; poly(ax, P); dot(ax, O)
    for i, j in joins: dash(ax, O if i < 0 else P[i], P[j])
    for v, a, b, n in marks: angmark(ax, P[v], P[a], P[b], .38, n=n)
    off = [U(t) * .28 for t in pts]
    names(ax, tuple((p, s, o[0], o[1]) for p, s, o in zip(P, nm, off)) + ((O, 'O', .2, -.15),))
    return P
def para_side(ax, side, d1, d2, s=.7):
    """বাহু AB = side, কর্ণ AC = d1, BD = d2: AB এর উপর ΔABO (AO = d1/2, BO = d2/2), AO ও BO বর্ধিত"""
    A, B = V(0, 0), V(side * s, 0); O = ix_circles(A, d1 / 2 * s, B, d2 / 2 * s); C = 2 * O - A; D = 2 * O - B
    mark(ax, A, O, 24); mark(ax, B, O, 24); mark(ax, O, C, 24); mark(ax, O, D, 24); dash(ax, A, C); dash(ax, B, D); poly(ax, [A, B, C, D]); dot(ax, O)
    names(ax, ((A, 'A', -.22, -.15), (B, 'B', .22, -.15), (C, 'C', .22, .12), (D, 'D', -.22, .12), (O, 'O', 0, -.3)))
    lab(ax, mid(A, B), f'{side:g}', 0, -.28, 10, False)
# ======================= রাজশাহী ২০২৪ =======================
@fig('rj24_4k')
def _(ax): eq_median(ax)
@fig('rj24_4kh')
def _(ax): median_ext(ax, ('A', 'B', 'C', 'D', 'E'))
@fig('rj24_5k')
def _(ax): angle75(ax)
@fig('rj24_5kh')
def _(ax): perim_tri(ax, 11, 60, 45)
@fig('rj24_5g')
def _(ax): square_in(ax, 2.75, s=1.1)
from fig_gm25 import _O6, _r6, _E6, _A6, _D6, _B6, _C6
def _rj6(ax):
    circ(ax, _O6, _r6); poly(ax, [_A6, _B6, _C6, _D6]); L(ax, _E6, _O6, 1.3); dot(ax, _O6)
    for T in (_A6, _D6):
        far = _E6 + (T - _E6) * 1.35; L(ax, _E6, far, 1.4); ax.annotate('', xy=far, xytext=_E6 + (T - _E6) * 1.3, arrowprops=dict(arrowstyle='-|>', color='k', lw=1, mutation_scale=10))
    names(ax, ((_O6, 'O', .1, -.25), (_A6, 'A', -.1, .27), (_B6, 'B', .2, .15), (_C6, 'C', .22, -.15), (_D6, 'D', -.1, -.27), (_E6, 'E', -.25, 0)))
@fig('rj24_6s')
def _(ax): _rj6(ax)
@fig('rj24_6k')
def _(ax): ext_tangent(ax)
@fig('rj24_6kh')
def _(ax):
    circ(ax, _O6, _r6); poly(ax, [_A6, _B6, _C6, _D6]); dash(ax, _O6, _A6); dash(ax, _O6, _C6); dot(ax, _O6)
    angmark(ax, _B6, _A6, _C6, .3); angmark(ax, _D6, _A6, _C6, .3, n=2)
    names(ax, ((_O6, 'O', .2, -.15), (_A6, 'A', -.1, .25), (_B6, 'B', .2, .15), (_C6, 'C', .22, -.15), (_D6, 'D', -.1, -.25)))
@fig('rj24_6g')
def _(ax):
    circ(ax, _O6, _r6); M = V(_A6[0], 0)
    L(ax, _E6, _A6, 1.8); L(ax, _E6, _D6, 1.8); L(ax, _A6, _D6, 1.6); L(ax, _E6, _O6, 1.4); dash(ax, _O6, _A6); dash(ax, _O6, _D6); dot(ax, _O6)
    right2(ax, _A6, _O6, _E6, .16); right2(ax, _D6, _O6, _E6, .16); right2(ax, M, _A6, _O6, .13)
    angmark(ax, _E6, _A6, M, .7, n=1); angmark(ax, _E6, M, _D6, .8, n=2)
    names(ax, ((_O6, 'O', .2, .15), (_A6, 'A', -.1, .25), (_D6, 'D', -.1, -.27), (_E6, 'E', -.25, 0), (M, 'M', .2, .18)))
@fig('rj24_7s')
def _(ax):
    s = 1.4; B, C, A = V(0, 0), V(math.sqrt(3) * s, 0), V(0, 1 * s); poly(ax, [A, B, C], 1.6); right(ax, B, 0, .15)
    angmark(ax, A, B, C, .3, 'x+y', fs=8, rr=.55); angmark(ax, C, A, B, .45, 'x−y', fs=8, rr=.8)
    names(ax, ((A, 'A', -.2, .1), (B, 'B', -.2, -.12), (C, 'C', .2, -.1))); lab(ax, mid(A, C), '2', .2, .15, 10, False); lab(ax, mid(B, C), '√3', 0, -.25, 10, False)
@fig('rj24_8s')
def _(ax):
    s = .14; C = V(0, 0); A = V(0, 16 * s); B = V(-16 / math.sqrt(3) * s, 0); D = V(16 * math.sqrt(3) * s, 0)
    L(ax, B, D, 1.6); L(ax, A, B, 1.6); L(ax, A, D, 1.6); L(ax, A, C, 1.4); right(ax, C, 0, .15); E, Fp = A - V(1.2, 0), A + V(4.6, 0); L(ax, E, Fp, 1.2)
    angmark(ax, A, E, B, .45, '60°', fs=9, rr=.75); angmark(ax, A, D, Fp, .7, '30°', fs=9, rr=1.0)
    names(ax, ((A, 'A', 0, .25), (B, 'B', -.2, -.1), (C, 'C', 0, -.27), (D, 'D', .22, -.05), (E, 'E', -.2, 0), (Fp, 'F', .2, 0)))
GRAPHS['rj24_10g'] = dict(xs=[44, 50, 56, 62, 68, 74], ys=[0, 6, 15, 36, 52, 60], xlab='X: upper class limit (kg)', ylab='Y: cumulative frequency',
                         xt=[44, 50, 56, 62, 68, 74], yt=range(0, 66, 5), xlim=(42, 76), ylim=(0, 65))
GRAPHS['rj24_11g'] = dict(xs=[134.5, 144.5, 154.5, 164.5, 174.5, 184.5, 194.5], ys=[0, 7, 15, 48, 12, 8, 0], xlab='X: class mid-value (cm)', ylab='Y: frequency',
                         xt=[134.5, 144.5, 154.5, 164.5, 174.5, 184.5, 194.5], yt=range(0, 55, 5), xlim=(130, 199), ylim=(0, 54))
# ======================= দিনাজপুর ২০২৪ =======================
@fig('dn24_4kh')   # সমদ্বিবাহু সমকোণী ΔABC (∠A = 90°), AE ⊥ BC, D অতিভুজের উপর
def _(ax):
    B, C = V(0, 0), V(4, 0); A = V(2, 2); E = V(2, 0); D = V(3.0, 0); poly(ax, [A, B, C]); dash(ax, A, E); L(ax, A, D, 1.3); right(ax, E, 0, .15); right2(ax, A, B, C, .18)
    ticks(ax, A, B, 1); ticks(ax, A, C, 1)
    names(ax, ((A, 'A', 0, .25), (B, 'B', -.22, -.1), (C, 'C', .22, -.1), (E, 'E', 0, -.27), (D, 'D', 0, -.27)))
@fig('dn24_4g')
def _(ax): mid_ext(ax, ('P', 'Q', 'R', 'M', 'N', 'K'))
@fig('dn24_5k')
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); P, Q = U(200) * r, U(20) * r; C, D = U(115) * r, U(-30) * r
    L(ax, P, Q, 1.8); L(ax, C, D, 1.8); dash(ax, O, C); dash(ax, O, D); dot(ax, O)
    names(ax, ((O, 'O', -.05, -.3), (P, 'A', -.25, -.05), (Q, 'B', .25, .05), (C, 'C', -.1, .25), (D, 'D', .2, -.2)))
@fig('dn24_5kh')
def _(ax): cyc4(ax, [110, 200, 290, 10], 'PQRS', joins=((-1, 0), (-1, 2)), marks=((1, 0, 2, 1), (3, 0, 2, 2)))
@fig('dn24_5g')
def _(ax):
    P = cyc4(ax, [110, 190, 240, 340], 'ABCD', O=V(0, 0)); L(ax, P[0], P[2], 1.3); L(ax, P[1], P[3], 1.3)
    for p in P: dash(ax, V(0, 0), p)
    E = _ix(P[0], P[2], P[1], P[3]); names(ax, ((E, 'E', .22, -.15),))
    ax.texts[-2].set_text('M')
@fig('dn24_6k')
def _(ax): angle75(ax)
@fig('dn24_6kh')
def _(ax): rhombus_perim(ax, 3.75, 60, s=.8)
@fig('dn24_6g')
def _(ax): para_side(ax, 4.5, 5, 6.5)
@fig('dn24_8s1')
def _(ax):
    s = .045; DC = 144 * (2 - math.sqrt(3)); DB = 72 - DC; B = V(0, 0); D = V(0, DB * s); A = V(0, 72 * s); C = V(-DC * .5 * s, 0)
    L(ax, B, A, 1.6); L(ax, C, D, 1.6); L(ax, C, B, 1.6); right(ax, B, 90, .15); angmark(ax, D, C, B, .45, '30°', fs=9, rr=.75)
    ax.plot([.25, .45, .25], [0, 72 * s / 2, 72 * s], color='k', lw=1); lab(ax, V(1.3, 72 * s / 2), '72 m', fs=10, it=False)
    names(ax, ((A, 'A', -.22, 0), (B, 'B', .1, -.25), (C, 'C', -.2, -.05), (D, 'D', .22, .05)))
@fig('dn24_8s2')
def _(ax):
    s = .022; h = 27 * (3 + math.sqrt(3)); Q = V(0, 0); P = V(0, h * s); S = V(-h * s, 0); R = V(-h / math.sqrt(3) * s, 0)
    L(ax, S, Q, 1.6); L(ax, Q, P, 1.6); L(ax, S, P, 1.6); L(ax, R, P, 1.6); right(ax, Q, 90, .15)
    angmark(ax, S, Q, P, .5, '45°', fs=9, rr=.8); angmark(ax, R, Q, P, .4, '60°', fs=9, rr=.68)
    names(ax, ((P, 'P', .2, .05), (Q, 'Q', .2, -.1), (R, 'R', 0, -.27), (S, 'S', -.2, -.05))); lab(ax, mid(S, R), '54 m', 0, -.3, 10, False)
GRAPHS['dn24_10g'] = dict(xs=[65, 70, 75, 80, 85, 90, 95], ys=[0, 4, 10, 19, 32, 39, 44], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[65, 70, 75, 80, 85, 90, 95], yt=range(0, 50, 5), xlim=(63, 97), ylim=(0, 48))
GRAPHS['dn24_11g'] = dict(xs=[42, 47, 52, 57, 62, 67, 72, 77], ys=[0, 6, 9, 17, 12, 10, 6, 0], xlab='X: class mid-value (kg)', ylab='Y: frequency',
                         xt=[42, 47, 52, 57, 62, 67, 72, 77], yt=range(0, 20, 2), xlim=(39, 80), ylim=(0, 19))
# ======================= কুমিল্লা ২০২৪ =======================
@fig('cu24_4k')
def _(ax): tangent_at(ax, 2.0, '3.5 cm')
@fig('cu24_4kh')
def _(ax): tri_sum(ax, 4 * .8, 60, 7 * .8, nm=('A', 'B', 'C', 'D', 'X', 'Y'))
@fig('cu24_4g')
def _(ax): rhombus_perim(ax, 2.75, 60, s=1.0)
_A5, _B5, _C5 = V(1.6, 2.6), V(0, 0), V(3.0, 0)
@fig('cu24_5s')
def _(ax): poly(ax, [_A5, _B5, _C5], 1.6); names(ax, ((_A5, 'A', 0, .25), (_B5, 'B', -.22, -.1), (_C5, 'C', .22, -.1)))
@fig('cu24_5kh')
def _(ax): mid_ext(ax, ('A', 'B', 'C', 'M', 'N', 'K'), A=_A5, B=_B5, C=_C5)
@fig('cu24_5g')
def _(ax):
    c, b = np.hypot(*(_A5 - _B5)), np.hypot(*(_A5 - _C5)); P = _B5 + (_C5 - _B5) * c / (b + c); poly(ax, [_A5, _B5, _C5]); L(ax, _A5, P, 1.4)
    angmark(ax, _A5, _B5, P, .5); angmark(ax, _A5, P, _C5, .6); angmark(ax, P, _C5, _A5, .3, '1', fs=9, rr=.5); angmark(ax, P, _A5, _B5, .3, '2', fs=9, rr=.5)
    names(ax, ((_A5, 'A', 0, .25), (_B5, 'B', -.22, -.12), (_C5, 'C', .22, -.12), (P, 'P', 0, -.28)))
_cu6 = [95, 215, 280, 340]
@fig('cu24_6s')
def _(ax): cyc4(ax, _cu6, 'DEFG')
@fig('cu24_6kh')
def _(ax): cyc4(ax, _cu6, 'DEFG', joins=((-1, 1), (-1, 3)), marks=((0, 1, 3, 1), (2, 1, 3, 2)))
@fig('cu24_6g')
def _(ax):
    P = cyc4(ax, _cu6, 'DEFG', joins=((-1, 0), (-1, 1), (-1, 2), (-1, 3))); L(ax, P[0], P[2], 1.3); L(ax, P[1], P[3], 1.3)
    T = _ix(P[0], P[2], P[1], P[3]); dot(ax, T); names(ax, ((T, 'T', .22, .12),))
@fig('cu24_8kh')
def _(ax): tree_break(ax, 20, 20 * math.sqrt(3), 30, total=60, s=.05, lbl='20√3 m')
@fig('cu24_8g')
def _(ax): two_obs(ax, 20 * (math.sqrt(3) + 1), 30, 45, s=.04, nm=('A', 'C', 'D', 'B'), lbl='40 m')
GRAPHS['cu24_10g'] = dict(xs=[40, 50, 60, 70, 80, 90, 100], ys=[0, 6, 16, 34, 42, 47, 50], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[40, 50, 60, 70, 80, 90, 100], yt=range(0, 56, 5), xlim=(37, 103), ylim=(0, 55))
GRAPHS['cu24_11g'] = dict(xs=[37, 42, 47, 52, 57, 62, 67, 72], ys=[0, 6, 10, 12, 20, 8, 4, 0], xlab='X: class mid-value (kg)', ylab='Y: frequency',
                         xt=[37, 42, 47, 52, 57, 62, 67, 72], yt=range(0, 23, 2), xlim=(34, 75), ylim=(0, 22))

# ---------------- ধাপ ৩ ----------------
from fig_c10_7c import tri_diff, equilateral
def angle45(ax):
    A = V(0, 0); B = V(3.0, 0); L(ax, V(-1.3, 0), B, 1.6); P1, P2 = V(-.9, 0), V(.9, 0); X = V(0, 2.1); mark(ax, P1, X, 14); mark(ax, P2, X, 14)
    thin(ax, A, U(90) * 2.6); r = 1.2; arc(ax, A, r, -5, 100); Y = U(45) * 1.9; mark(ax, V(r, 0), Y, 14); mark(ax, U(90) * r, Y, 14); L(ax, A, U(45) * 2.9, 1.8)
    angmark(ax, A, B, U(45), .55, '45°', fs=10, rr=.95)
    names(ax, ((A, 'A', -.2, -.22), (B, 'B', .2, -.2), (U(90) * 2.6, 'X', -.2, .05), (U(45) * 2.9, 'C', .15, .15)))
def iso_right(ax, nm=('D', 'E', 'F', 'A', 'G')):
    E, F = V(0, 0), V(4, 0); D = V(2, 2); G = V(2, 0); A = V(3.0, 0); poly(ax, [D, E, F]); dash(ax, D, G); L(ax, D, A, 1.3); right(ax, G, 0, .15); right2(ax, D, E, F, .18)
    ticks(ax, D, E, 1); ticks(ax, D, F, 1)
    names(ax, ((D, nm[0], 0, .25), (E, nm[1], -.22, -.1), (F, nm[2], .22, -.1), (A, nm[3], 0, -.27), (G, nm[4], 0, -.27)))
def chord_quad(ax, ang, nm, O=V(0, 0), r=1.9):
    return [U(t) * r + O for t in ang]
# ======================= চট্টগ্রাম ২০২৪ =======================
_c4 = dict(P=U(95) * 1.9, L=U(200) * 1.9, M=U(245) * 1.9, N=U(-20) * 1.9)
def _ct4(ax, reflex=True):
    O = V(0, 0); circ(ax, O, 1.9); P, Ll, M, N = _c4['P'], _c4['L'], _c4['M'], _c4['N']; poly(ax, [P, Ll, M, N]); L(ax, O, Ll, 1.3); L(ax, O, N, 1.3); dot(ax, O)
    if reflex: arc(ax, O, .35, -20, 200, .9)
    names(ax, ((O, 'O', .05, -.3), (P, 'P', 0, .27), (Ll, 'L', -.27, 0), (M, 'M', 0, -.27), (N, 'N', .27, 0)))
    return O, P, Ll, M, N
@fig('ct24_4s')
def _(ax): _ct4(ax)
@fig('ct24_4kh')
def _(ax):
    O, P, Ll, M, N = _ct4(ax, False); K = O + (O - M) / np.hypot(*(O - M)) * 1.9; dash(ax, M, K); dot(ax, K)
    angmark(ax, M, Ll, O, .5, '1', fs=8, rr=.75); angmark(ax, M, O, N, .5, '2', fs=8, rr=.75)
    angmark(ax, O, Ll, K, .3, '3', fs=8, rr=.5); angmark(ax, O, K, N, .38, '4', fs=8, rr=.58); names(ax, ((K, 'K', .1, .27),))
@fig('ct24_4g')
def _(ax):
    O, P, Ll, M, N = _ct4(ax, False); L(ax, P, M, 1.3); L(ax, Ll, N, 1.3); dash(ax, O, M); dash(ax, O, P); E = _ix(P, M, Ll, N); dot(ax, E); names(ax, ((E, 'E', .2, .18),))
@fig('ct24_5k')
def _(ax): equilateral(ax, 4.5 * .7)
@fig('ct24_5kh')
def _(ax):
    s = .7; B, C = V(0, 0), V(4.5 * s, 0); A = ix_circles(B, 3.5 * s, C, 4 * s); mark(ax, B, A, 22); mark(ax, C, A, 22); incircle(ax, A, B, C)
@fig('ct24_5g')
def _(ax): kite_tangents(ax, 3.5 * .55, 90, '3.5 cm')
@fig('ct24_6k')
def _(ax):
    P, Q, R = V(1.1, 2.4), V(0, 0), V(3.2, 0); B, C = mid(P, Q), mid(P, R); poly(ax, [P, Q, R]); L(ax, B, C, 1.3); ticks(ax, P, B, 1); ticks(ax, B, Q, 1); ticks(ax, P, C, 2); ticks(ax, C, R, 2)
    names(ax, ((P, 'P', 0, .25), (Q, 'Q', -.22, -.1), (R, 'R', .22, -.1), (B, 'B', -.25, .05), (C, 'C', .22, .1)))
    o = V(4.3, 0); E, F, D = o, o + V(3.4, 0), o + V(1.7, 1.7); A = o + V(2.5, 0); poly(ax, [D, E, F]); L(ax, D, A, 1.2); right2(ax, D, E, F, .18); ticks(ax, D, E, 1); ticks(ax, D, F, 1)
    names(ax, ((D, 'D', 0, .25), (E, 'E', -.22, -.1), (F, 'F', .22, -.1), (A, 'A', 0, -.27)))
@fig('ct24_6kh')
def _(ax): mid_ext(ax, ('P', 'Q', 'R', 'B', 'C', 'K'))
@fig('ct24_6g')
def _(ax): iso_right(ax)
@fig('ct24_9kh')
def _(ax): tree_break(ax, 21, 21 * math.sqrt(3), 30, total=63, s=.06)
@fig('ct24_9g')
def _(ax):
    s = .04; B = V(0, 0); A = V(0, 63 * s); C1 = V(-21 * math.sqrt(3) * s, 0); C2 = V(-63 * math.sqrt(3) * s, 0)
    L(ax, C2 - V(.3, 0), B + V(.3, 0), 1.0); L(ax, B, A, 2.2); L(ax, A, C1, 1.4); L(ax, A, C2, 1.4); right(ax, B, 90, .15)
    angmark(ax, C1, B, A, .45, '60°', fs=9, rr=.75); angmark(ax, C2, B, A, .8, '30°', fs=9, rr=1.15)
    names(ax, ((A, 'A', .25, 0), (B, 'B', .2, -.2), (C1, 'C', 0, -.27), (C2, 'D', -.15, -.25)))
    lab(ax, mid(C1, B), '21√3 m', 0, -.6, 9, False); lab(ax, mid(C2, C1), '42√3 m', 0, -.6, 9, False)
GRAPHS['ct24_11g'] = dict(xs=[40, 50, 60, 70, 80, 90, 100], ys=[0, 4, 13, 28, 40, 46, 50], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[40, 50, 60, 70, 80, 90, 100], yt=range(0, 56, 5), xlim=(37, 103), ylim=(0, 55))
# ======================= সিলেট ২০২৪ =======================
@fig('sy24_4k')
def _(ax):
    A, B, C = V(1.6, 2.6), V(0, 0), V(3.2, 0); D = mid(B, C); poly(ax, [A, B, C]); L(ax, A, D, 1.4); ticks(ax, A, B, 2); ticks(ax, A, C, 2); ticks(ax, B, D, 1); ticks(ax, D, C, 1)
    names(ax, ((A, 'A', 0, .25), (B, 'B', -.22, -.1), (C, 'C', .22, -.1), (D, 'D', 0, -.27)))
@fig('sy24_4kh')
def _(ax): mid_ext(ax, ('A', 'B', 'C', 'E', 'F', 'K'))
@fig('sy24_4g')
def _(ax): median_ext(ax, ('A', 'B', 'C', 'D', 'G'))
@fig('sy24_5k')
def _(ax): angle45(ax)
@fig('sy24_5kh')
def _(ax): perim_tri(ax, 10, 60, 45, s=.5)
@fig('sy24_5g')
def _(ax): square(ax, 2.5)
_Ps = V(0, 0); _rs = 1.8; _Ds, _Es, _Fs = U(90) * _rs, U(215) * _rs, U(-35) * _rs
@fig('sy24_6s')
def _(ax):
    circ(ax, _Ps, _rs); L(ax, _Ps, _Ds, 1.4); dot(ax, _Ps); dot(ax, _Es); dot(ax, _Fs)
    names(ax, ((_Ps, 'P', 0, -.27), (_Ds, 'D', 0, .27), (_Es, 'E', -.27, -.05), (_Fs, 'F', .27, -.05)))
@fig('sy24_6kh')
def _(ax):
    circ(ax, _Ps, _rs); L(ax, _Ds, _Es, 1.8); L(ax, _Ds, _Fs, 1.8); G, H = mid(_Ds, _Es), mid(_Ds, _Fs); L(ax, _Ps, G, 1.2); L(ax, _Ps, H, 1.2); dash(ax, _Ps, _Ds); dot(ax, _Ps)
    right2(ax, G, _Ds, _Ps, .14); right2(ax, H, _Ds, _Ps, .14)
    names(ax, ((_Ps, 'P', 0, -.27), (_Ds, 'D', 0, .27), (_Es, 'E', -.27, -.05), (_Fs, 'F', .27, -.05), (G, 'G', -.22, .1), (H, 'H', .22, .1)))
@fig('sy24_6g')
def _(ax): incircle(ax, _Ds, _Es, _Fs, ('D', 'E', 'F'))
@fig('sy24_8kh')
def _(ax):
    s = .18; B = V(0, 0); A = V(0, 8 * math.sqrt(3) * s); C = V(-8 * s, 0); L(ax, C - V(.5, 0), B + V(.4, 0), 1.0); L(ax, B, A + V(0, .4), 3.0); L(ax, C, A, 1.8); right(ax, B, 90, .15)
    angmark(ax, C, B, A, .45, '60°', fs=9, rr=.75); names(ax, ((A, 'A', .25, 0), (B, 'B', .2, -.2), (C, 'C', 0, -.27))); lab(ax, mid(A, C), '16 m', -.35, .1, 10, False)
@fig('sy24_8g')
def _(ax):
    s = .18; B = V(0, 0); A = V(0, 8 * math.sqrt(3) * s); C = V(-8 * s, 0); A2 = V(0, 8 * math.sqrt(2) * s); C2 = V(-8 * math.sqrt(2) * s, 0)
    L(ax, C2 - V(.4, 0), B + V(.4, 0), 1.0); L(ax, B, A + V(0, .4), 3.0); dash(ax, C, A); L(ax, C2, A2, 1.8); right(ax, B, 90, .15)
    angmark(ax, C, B, A, .4, '60°', fs=8, rr=.68); angmark(ax, C2, B, A2, .55, '45°', fs=8, rr=.85)
    names(ax, ((A, 'A', .25, 0), (A2, 'E', .25, 0), (B, 'B', .2, -.2), (C, 'C', 0, -.27), (C2, 'D', 0, -.27)))
GRAPHS['sy24_10g'] = dict(GRAPHS['cu25_11g'])
GRAPHS['sy24_11g'] = dict(xs=[44, 49, 54, 59, 64, 69, 74], ys=[0, 4, 12, 22, 42, 54, 60], xlab='X: upper class limit (kg)', ylab='Y: cumulative frequency',
                         xt=[44, 49, 54, 59, 64, 69, 74], yt=range(0, 66, 5), xlim=(42, 76), ylim=(0, 65))
# ======================= যশোর ২০২৪ =======================
@fig('je24_4s')
def _(ax):
    P, Q, R = V(1.5, 2.6), V(0, 0), V(3.0, 0); M, N, S = mid(P, Q), mid(P, R), mid(Q, R); poly(ax, [P, Q, R], 1.6)
    for p in (M, N, S): ticks(ax, p - (P - Q if p is M else (P - R if p is N else Q - R)) * .02, p, 1, .1)
    names(ax, ((P, 'P', 0, .25), (Q, 'Q', -.22, -.05), (R, 'R', .22, -.05), (M, 'M', -.25, .05), (N, 'N', .25, .05), (S, 'S', 0, -.27)))
@fig('je24_4k')
def _(ax):
    B, C, A = V(0, 0), V(3.2, 0), V(0, 2.2); poly(ax, [A, B, C]); right(ax, B, 0, .18); angmark(ax, A, B, C, .4); angmark(ax, C, A, B, .55, n=2)
    names(ax, ((A, 'A', -.2, .1), (B, 'B', -.2, -.15), (C, 'C', .22, -.1)))
@fig('je24_4kh')
def _(ax): mid_ext(ax, ('P', 'Q', 'R', 'M', 'N', 'K'), A=V(1.5, 2.6), B=V(0, 0), C=V(3.0, 0))
@fig('je24_4g')
def _(ax):
    P, Q, R = V(2.0, 2.6), V(0, 0), V(3.2, 0); S = mid(Q, R); D = V(P[0], 0); poly(ax, [P, Q, R]); L(ax, P, S, 1.3); dash(ax, P, D); right(ax, D, 0, .15)
    ticks(ax, Q, S, 1); ticks(ax, S, R, 1); names(ax, ((P, 'P', 0, .25), (Q, 'Q', -.22, -.1), (R, 'R', .22, -.1), (S, 'S', 0, -.27), (D, 'D', 0, -.27)))
_Cj, _rj = V(0, 0), 1.6; _Pj, _Rj, _Sj, _Qj = U(90) * _rj, U(212) * _rj, U(-32) * _rj, U(-90) * _rj
def _je5(ax):
    circ(ax, _Cj, _rj); L(ax, _Cj, _Qj, 1.4); L(ax, _Qj - V(1.4, 0), _Qj + V(2.4, 0), 1.6)
    ax.annotate('', xy=_Qj + V(2.45, 0), xytext=_Qj + V(2.3, 0), arrowprops=dict(arrowstyle='-|>', color='k', lw=1, mutation_scale=10)); dot(ax, _Cj)
    names(ax, ((_Cj, 'C', -.25, .1), (_Pj, 'P', 0, .27), (_Rj, 'R', -.27, 0), (_Sj, 'S', .27, 0), (_Qj, 'Q', 0, -.3), (_Qj + V(2.4, 0), 'O', .1, -.28), (_Qj - V(1.4, 0), 'T', -.05, -.28)))
@fig('je24_5s')
def _(ax): _je5(ax)
@fig('je24_5kh')
def _(ax):
    _je5(ax); L(ax, _Pj, _Rj, 1.4); L(ax, _Pj, _Sj, 1.4); dash(ax, _Cj, _Rj); dash(ax, _Cj, _Sj); dash(ax, _Pj, _Cj)
    angmark(ax, _Pj, _Rj, _Sj, .45); angmark(ax, _Cj, _Rj, _Sj, .3, n=2)
@fig('je24_5g')
def _(ax):
    _je5(ax); Mj = _Qj + V(1.5, 0); dash(ax, _Cj, Mj); right2(ax, _Qj, _Cj, Mj, .15); names(ax, ((Mj, 'M', 0, -.28),))
@fig('je24_6k')
def _(ax):
    s = .5; A = V(0, 0); B = V(5 * s, 0); D = U(60) * 8 * s; C = ix_circles(B, 6 * s, D, 7 * s, up=False)
    if C[0] < B[0]: C = ix_circles(B, 6 * s, D, 7 * s, up=True)
    L(ax, V(-.4, 0), B + V(.5, 0), .9); thin(ax, A, U(60) * (8 * s + .5)); angmark(ax, A, B, D, .45, '60°', fs=9, rr=.8)
    mark(ax, A, D, 18); mark(ax, B, C, 18); mark(ax, D, C, 18); poly(ax, [A, B, C, D])
    names(ax, ((A, 'A', -.22, -.15), (B, 'B', .1, -.27), (C, 'C', .25, 0), (D, 'D', -.2, .15)))
    lab(ax, mid(A, B), '5', 0, -.28, 9, False); lab(ax, mid(B, C), '6', .3, 0, 9, False); lab(ax, mid(C, D), '7', .15, .25, 9, False); lab(ax, mid(A, D), '8', -.3, .1, 9, False)
@fig('je24_6kh')
def _(ax): perim_tri(ax, 11, 55, 60)
@fig('je24_6g')
def _(ax): rhombus_perim(ax, 2.75, 30, s=1.1)
@fig('je24_7k')
def _(ax):
    B, C, A = V(0, 0), V(3.2, 0), V(0, 2.0); poly(ax, [A, B, C]); right(ax, B, 0, .18); angmark(ax, C, A, B, .6, 'θ', fs=10, rr=.9)
    names(ax, ((A, 'A', -.2, .1), (B, 'B', -.2, -.15), (C, 'C', .22, -.1)))
@fig('je24_8kh')
def _(ax):
    s = .22; B = V(0, 0); A = V(0, 8 * s); C = V(-8 * math.sqrt(3) * s, 0); L(ax, C - V(.4, 0), B + V(.4, 0), 1.0); L(ax, B, A, 2.2); L(ax, A, C, 1.5); right(ax, B, 90, .15)
    L(ax, A, A - V(2.2, 0), .8, (0, (2, 2))); angmark(ax, A, A - V(1, 0), C, .6, '30°', fs=9, rr=.95); angmark(ax, C, B, A, .6, '30°', fs=9, rr=.95)
    names(ax, ((A, 'A', .25, 0), (B, 'B', .2, -.2), (C, 'C', 0, -.27), (A - V(2.2, 0), 'X', -.2, 0))); lab(ax, mid(A, C), '16 m', .1, .3, 10, False)
@fig('je24_8g')
def _(ax): two_obs(ax, 8 * math.sqrt(3), 45, 60, s=.2, lbl='5.86 m')
def lines_graph(name):
    import matplotlib.pyplot as plt2
    from fig_c10_7c import OUT
    f, ax = plt2.subplots(figsize=(5.0, 3.8), dpi=160); xs = np.linspace(-2, 4.5, 50)
    ax.plot(xs, (10 - 3 * xs) / 2, 'k-', lw=1.6); ax.plot(xs, (2 * xs + 2) / 3, 'k--', lw=1.6)
    ax.fill([-1, 10 / 3, 2], [0, 0, 2], facecolor='#ddd', edgecolor='k', lw=.8)
    for (x, y), t, d in (((2, 2), '(2, 2)', (8, 6)), ((-1, 0), '(-1, 0)', (-14, 8)), ((10 / 3, 0), '(10/3, 0)', (4, 8))): ax.plot(x, y, 'ko', ms=4); ax.annotate(t, (x, y), textcoords='offset points', xytext=d, fontsize=8)
    ax.axhline(0, color='k', lw=.9); ax.axvline(0, color='k', lw=.9); ax.set_xlim(-2, 4.5); ax.set_ylim(-1.5, 4.5); ax.set_xticks(range(-2, 5)); ax.set_yticks(range(-1, 5))
    ax.grid(True, color='#bbb', lw=.5); ax.minorticks_on(); ax.grid(True, which='minor', color='#e5e5e5', lw=.3); ax.tick_params(labelsize=8)
    ax.text(3.4, -.9, '3x + 2y = 10', fontsize=8); ax.text(2.6, 2.6, '2x − 3y = −2', fontsize=8); ax.set_xlabel('X', fontsize=9); ax.set_ylabel('Y', fontsize=9)
    f.savefig(OUT + name + '.png', bbox_inches='tight', pad_inches=.05, facecolor='white'); plt2.close(f)
GRAPHS['je24_10g'] = dict(xs=[35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5, 105.5], ys=[0, 4, 10, 15, 12, 6, 3, 0], xlab='X: class mid-value', ylab='Y: frequency',
                         xt=[35.5, 45.5, 55.5, 65.5, 75.5, 85.5, 95.5, 105.5], yt=range(0, 19, 2), xlim=(30, 110), ylim=(0, 18))
GRAPHS['je24_11g'] = dict(xs=[35, 42, 49, 56, 63, 70, 77, 84, 91], ys=[0, 5, 7, 13, 16, 20, 27, 29, 32], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[35, 42, 49, 56, 63, 70, 77, 84, 91], yt=range(0, 36, 4), xlim=(33, 93), ylim=(0, 35))
# ======================= বরিশাল ২০২৪ =======================
_Mb, _Qb, _Rb = V(0, 2.6), V(0, 0), V(3.4, 0); _Pb = mid(_Mb, _Rb)
@fig('ba24_4s')
def _(ax): poly(ax, [_Mb, _Qb, _Rb], 1.6); dot(ax, _Pb); names(ax, ((_Mb, 'M', -.2, .1), (_Qb, 'Q', -.2, -.12), (_Rb, 'R', .22, -.1), (_Pb, 'P', .2, .15)))
@fig('ba24_4k')
def _(ax):
    O = V(0, 0); r = 1.8; circ(ax, O, r); P, Q = U(200) * r, U(20) * r; C, D = U(115) * r, U(-30) * r
    L(ax, P, Q, 1.8); L(ax, C, D, 1.8); dash(ax, O, C); dash(ax, O, D); dot(ax, O)
    names(ax, ((O, 'O', -.05, -.3), (P, 'A', -.25, -.05), (Q, 'B', .25, .05), (C, 'C', -.1, .25), (D, 'D', .2, -.2)))
@fig('ba24_4kh')
def _(ax): mid_ext(ax, ('M', 'Q', 'R', 'L', 'P', 'K'), A=_Mb, B=_Qb, C=_Rb)
@fig('ba24_4g')
def _(ax):
    poly(ax, [_Mb, _Qb, _Rb]); L(ax, _Qb, _Pb, 1.3); ticks(ax, _Mb, _Pb, 1); ticks(ax, _Pb, _Rb, 1); ticks(ax, _Qb, _Pb, 1)
    angmark(ax, _Mb, _Qb, _Pb, .4, '1', fs=8, rr=.62); angmark(ax, _Qb, _Pb, _Mb, .4, '2', fs=8, rr=.62); angmark(ax, _Qb, _Rb, _Pb, .55, '3', fs=8, rr=.78); angmark(ax, _Rb, _Pb, _Qb, .55, '4', fs=8, rr=.8)
    names(ax, ((_Mb, 'M', -.2, .1), (_Qb, 'Q', -.2, -.12), (_Rb, 'R', .22, -.1), (_Pb, 'P', .2, .15)))
@fig('ba24_5k')
def _(ax): square(ax, 3)
@fig('ba24_5kh')
def _(ax): tri_diff(ax, 6.5 * .85, 30, 2 * .85)
@fig('ba24_5g')
def _(ax): kite_tangents(ax, 1.6, 60, '2 cm')
@fig('ba24_6k')
def _(ax):
    a = 1.8; A, B, C, D = V(0, 0), V(a, 0), V(a, a), V(0, a); poly(ax, [A, B, C, D]); L(ax, A, C, 1.4); right(ax, B, 90, .15)
    u = C - A; n = V(u[1], -u[0]); E, F = C + n, A + n; poly(ax, [A, C, E, F], 1.4)
    names(ax, ((A, 'A', -.22, .05), (B, 'B', .05, .27), (C, 'C', .25, .05), (D, 'D', -.22, .1), (E, 'E', .22, -.1), (F, 'F', -.05, -.27)))
    lab(ax, mid(A, B), 'a', 0, .25, 10); lab(ax, mid(A, C), 'a√2', -.35, .15, 9, False)
_Ob, _rb = V(0, 0), 1.8; _Eb, _Fb, _Hb, _Gb = U(95) * _rb, U(210) * _rb, U(270) * _rb, U(-30) * _rb
@fig('ba24_6kh')
def _(ax):
    circ(ax, _Ob, _rb); L(ax, _Eb, _Fb, 1.6); L(ax, _Eb, _Gb, 1.6); L(ax, _Ob, _Fb, 1.3); L(ax, _Ob, _Gb, 1.3); K = -_Eb; dash(ax, _Eb, K); dot(ax, _Ob)
    angmark(ax, _Ob, _Fb, K, .3, '1', fs=8, rr=.52); angmark(ax, _Ob, K, _Gb, .3, '2', fs=8, rr=.52)
    names(ax, ((_Ob, 'O', .25, .1), (_Eb, 'E', 0, .27), (_Fb, 'F', -.27, 0), (_Gb, 'G', .27, 0), (K, 'K', 0, -.27)))
@fig('ba24_6g')
def _(ax):
    F, G = U(200) * _rb, U(20) * _rb; E, H = U(110) * _rb, U(-60) * _rb; circ(ax, _Ob, _rb); L(ax, E, F, 1.6); L(ax, E, G, 1.6); L(ax, E, H, 1.2); dash(ax, F, G); dot(ax, _Ob); right2(ax, E, F, G, .18)
    names(ax, ((_Ob, 'O', 0, -.27), (E, 'E', 0, .27), (F, 'F', -.27, 0), (G, 'G', .27, 0), (H, 'H', .1, -.27)))
@fig('ba24_7s')
def _(ax):
    B, C, A = V(0, 0), V(2.6, 0), V(0, 2.6); poly(ax, [A, B, C], 1.6); right(ax, B, 0, .15); angmark(ax, C, A, B, .5, 'θ', fs=10, rr=.78)
    names(ax, ((A, 'A', -.15, .2), (B, 'B', -.2, -.15), (C, 'C', .2, -.15)))
@fig('ba24_8kh')
def _(ax): two_obs(ax, 96, 30, 60, s=.02, lbl='d m')
@fig('ba24_8g')
def _(ax):
    h = 96 * math.sqrt(3) * (2 - math.sqrt(3)); p = 96 * (2 - math.sqrt(3)); s = .035; A, C = V(0, 0), V(p * s, 0); B = V(0, h * s); T = V(0, 96 * s)
    L(ax, V(-.5, 0), C + V(.6, 0), 1.0); L(ax, A, B, 2.2); L(ax, B, C, 2.2); right(ax, A, 0, .15); dash(ax, B, T)
    angmark(ax, B, C, A, .55, '30°', fs=9, rr=.85)
    names(ax, ((A, 'A', -.25, -.15), (B, 'B', -.28, 0), (C, 'C', .2, -.22), (T, 'D', -.28, 0))); lab(ax, mid(A, C), 'p m', 0, -.3, 10, False)
GRAPHS['ba24_10g'] = dict(xs=[34, 39, 44, 49, 54, 59, 64, 69], ys=[0, 2, 5, 10, 15, 20, 27, 30], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[34, 39, 44, 49, 54, 59, 64, 69], yt=range(0, 34, 3), xlim=(32, 71), ylim=(0, 33))
GRAPHS['ba24_11g'] = dict(xs=[24.5, 34.5, 44.5, 54.5, 64.5, 74.5, 84.5, 94.5], ys=[0, 4, 5, 7, 12, 8, 4, 0], xlab='X: class mid-value (kg)', ylab='Y: frequency',
                         xt=[24.5, 34.5, 44.5, 54.5, 64.5, 74.5, 84.5, 94.5], yt=range(0, 15, 2), xlim=(20, 99), ylim=(0, 14))

# ======================= বরিশাল ২০২৫ =======================
@fig('ba25_4kh')
def _(ax): perim_tri(ax, 10, 55, 65, s=.5)
@fig('ba25_4g')
def _(ax): para_diag(ax, 5 * .7, 7 * .7, 50)
_Q5, _R5, _P5 = V(0, 0), V(1.6, 0), V(0, 1.6 * math.sqrt(3))
@fig('ba25_5kh')    # RQ কে S পর্যন্ত বর্ধিত, QS = QR
def _(ax):
    S = V(-1.6, 0); poly(ax, [_P5, _Q5, _R5]); L(ax, _Q5, S, 1.3); dash(ax, _P5, S); right(ax, _Q5, 0, .16); ticks(ax, S, _Q5, 1); ticks(ax, _Q5, _R5, 1)
    angmark(ax, _P5, _Q5, _R5, .5, '30°', fs=8, rr=.8); angmark(ax, _R5, _P5, _Q5, .35, '60°', fs=8, rr=.6)
    names(ax, ((_P5, 'P', 0, .25), (_Q5, 'Q', 0, -.27), (_R5, 'R', .22, -.1), (S, 'S', -.22, -.1)))
@fig('ba25_5g')     # QT কে S পর্যন্ত বর্ধিত, TS = QT
def _(ax):
    T = mid(_P5, _R5); S = 2 * T - _Q5; poly(ax, [_P5, _Q5, _R5]); L(ax, _Q5, T, 1.3); dash(ax, T, S); dash(ax, _P5, S); right(ax, _Q5, 0, .16)
    ticks(ax, _P5, T, 2); ticks(ax, T, _R5, 2); ticks(ax, _Q5, T, 1); ticks(ax, T, S, 1)
    names(ax, ((_P5, 'P', -.2, .1), (_Q5, 'Q', -.15, -.25), (_R5, 'R', .22, -.1), (T, 'T', .25, .05), (S, 'S', .22, .1)))
_Ob5, _rb5 = V(0, 0), 1.8
_A5b, _D5b, _C5b, _B5b = U(60) * _rb5, U(0) * _rb5, U(260) * _rb5, U(200) * _rb5
_M5b = _ix(_A5b, _C5b, _B5b, _D5b)
def _ba6(ax):
    circ(ax, _Ob5, _rb5); L(ax, _A5b, _C5b, 1.6); L(ax, _B5b, _D5b, 1.6); dot(ax, _Ob5); dot(ax, _M5b)
    names(ax, ((_Ob5, 'O', -.1, .25), (_A5b, 'A', .2, .15), (_D5b, 'D', .27, 0), (_C5b, 'C', 0, -.27), (_B5b, 'B', -.27, 0), (_M5b, 'M', .3, -.18)))
@fig('ba25_6s')
def _(ax): _ba6(ax)
@fig('ba25_6kh')
def _(ax):
    _ba6(ax); dash(ax, _A5b, _B5b); angmark(ax, _B5b, _A5b, _M5b, .45); angmark(ax, _A5b, _M5b, _B5b, .45)
@fig('ba25_6g')
def _(ax):
    _ba6(ax); L(ax, _B5b, _C5b, 1.2); 
    for p in (_A5b, _B5b, _C5b, _D5b): dash(ax, _Ob5, p)
@fig('ba25_7s')
def _(ax):
    Q, R, P = V(0, 0), V(1.6, 0), V(0, 1.6 * math.sqrt(3)); poly(ax, [P, Q, R], 1.6); right(ax, Q, 0, .15)
    angmark(ax, P, Q, R, .55, 'α−β', fs=8, rr=.95); angmark(ax, R, P, Q, .4, 'α+β', fs=8, rr=.8)
    names(ax, ((P, 'P', 0, .25), (Q, 'Q', -.2, -.12), (R, 'R', .22, -.1))); lab(ax, mid(P, Q), '2√3', -.4, 0, 10, False); lab(ax, mid(Q, R), '2', 0, -.27, 10, False)
@fig('ba25_9s1')
def _(ax):
    from matplotlib.patches import Circle, Rectangle
    s = .3; r = 5 * s; ax.add_patch(Circle((0, 0), r, facecolor='none', edgecolor='k', lw=1.6, hatch='////'))
    ax.add_patch(Rectangle((-4 * s, -3 * s), 8 * s, 6 * s, facecolor='white', edgecolor='k', lw=1.6)); dot(ax, V(0, 0))
    lab(ax, V(0, 3 * s - .25), '8 m', fs=10, it=False); lab(ax, V(-4 * s + .35, 0), '6 m', fs=10, it=False)
@fig('ba25_9s2')
def _(ax):
    from matplotlib.patches import Ellipse
    w, h = 1.4, 3.0; ax.add_patch(Ellipse((0, h), 2 * w, .6, facecolor='none', edgecolor='k', lw=1.6)); ax.add_patch(Ellipse((0, 0), 2 * w, .6, facecolor='none', edgecolor='k', lw=1.6))
    L(ax, V(-w, 0), V(-w, h), 1.6); L(ax, V(w, 0), V(w, h), 1.6); L(ax, V(w + .3, 0), V(w + .3, h), .9)
    lab(ax, V(0, h / 2), '2262 cm³', fs=10, it=False); lab(ax, V(w + .9, h / 2), '20 cm', fs=10, it=False)
GRAPHS['ba25_10g'] = dict(xs=[15.5, 25.5, 35.5, 45.5, 55.5, 65.5, 75.5], ys=[0, 6, 12, 20, 10, 2, 0], xlab='X: class mid-value (age)', ylab='Y: frequency',
                         xt=[15.5, 25.5, 35.5, 45.5, 55.5, 65.5, 75.5], yt=range(0, 23, 2), xlim=(10, 80), ylim=(0, 22))
GRAPHS['ba25_11g'] = dict(xs=[49, 59, 69, 79, 89, 99], ys=[0, 3, 9, 18, 27, 30], xlab='X: upper class limit', ylab='Y: cumulative frequency',
                         xt=[49, 59, 69, 79, 89, 99], yt=range(0, 34, 3), xlim=(46, 102), ylim=(0, 33))
if __name__ == '__main__':
    import sys
    only = sys.argv[1:]
    for k, fn in FIGS.items():
        if only and not any(k.startswith(o) for o in only): continue
        f, ax = new(); fn(ax); save(f, ax, k)
    for k, g in GRAPHS.items():
        if only and not any(k.startswith(o) for o in only): continue
        graph(k, **g)
    if not only or any('je24'.startswith(o) or o.startswith('je24') for o in only): lines_graph('je24_3g')
    print('gm24 figs', len(FIGS) + len(GRAPHS))
