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
if __name__ == '__main__':
    import sys
    only = sys.argv[1:]
    for k, fn in FIGS.items():
        if only and not any(k.startswith(o) for o in only): continue
        f, ax = new(); fn(ax); save(f, ax, k)
    for k, g in GRAPHS.items():
        if only and not any(k.startswith(o) for o in only): continue
        graph(k, **g)
    print('gm24 figs', len(FIGS) + len(GRAPHS))
