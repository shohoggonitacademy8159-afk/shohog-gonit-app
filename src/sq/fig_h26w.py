# এসএসসি উচ্চতর গণিত ২০২৬ লিখিত (ঢাকা, ময়মনসিংহ, রাজশাহী, দিনাজপুর, কুমিল্লা, চট্টগ্রাম, সিলেট, যশোর, বরিশাল) — সমাধান ও উদ্দীপকের চিত্র → www/qimg/<id>_*.png
# জ্যামিতি: matplotlib (ইংরেজি লেবেল), সম্ভাবনার ট্রি: SVG কালপুরুষ ফন্টে Chromium দিয়ে। সাদা-কালো।
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'www', 'qimg') + '/'
plt.rcParams.update({'font.family': 'DejaVu Serif', 'mathtext.fontset': 'dejavuserif'})
V = lambda *a: np.array(a, dtype=float)
def new(w=3.2, h=3.0): f, ax = plt.subplots(figsize=(w, h), dpi=150); ax.set_aspect('equal'); ax.axis('off'); return f, ax
def save(f, n): f.savefig(OUT + n + '.png', bbox_inches='tight', pad_inches=.06, facecolor='white'); plt.close(f)
def L(ax, a, b, lw=1.6, ls='-', c='k'): ax.plot([a[0], b[0]], [a[1], b[1]], color=c, lw=lw, ls=ls, solid_capstyle='round')
def lab(ax, p, s, dx=0, dy=0, fs=10, it=True): ax.text(p[0] + dx, p[1] + dy, s, fontsize=fs, ha='center', va='center', style='italic' if it else 'normal')
def dot(ax, p, ms=3): ax.plot(*p, 'ko', ms=ms)
def arr(ax, a, b, t=.55, s=11):
    a, b = V(*a), V(*b); m = a + (b - a)*t; d = (b - a)/np.linalg.norm(b - a)*.001
    ax.annotate('', xy=m + d, xytext=m - d, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=s))
def axes(ax, x0, x1, y0, y1, step=None):
    for (a, b, t) in (((x0, 0), (x1, 0), 'X'), ((0, y0), (0, y1), 'Y')):
        L(ax, a, b, 1); ax.annotate('', xy=b, xytext=V(*b) - (V(*b) - V(*a))/np.linalg.norm(V(*b) - V(*a))*.01, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=9))
        lab(ax, b, t, .45 if t == 'X' else 0, 0 if t == 'X' else .45, 10, False)
    lab(ax, (0, 0), 'O', -.45, -.45, 9, False)
    if step:
        for v in np.arange(math.ceil(x0/step)*step, x1, step):
            if abs(v) > 1e-9: L(ax, (v, -.12), (v, .12), .7)
        for v in np.arange(math.ceil(y0/step)*step, y1, step):
            if abs(v) > 1e-9: L(ax, (-.12, v), (.12, v), .7)
def poly(ax, pts, lw=1.7, fill=None):
    P = [V(*p) for p in pts]
    if fill: ax.fill([p[0] for p in P], [p[1] for p in P], color=fill, zorder=0)
    for i in range(len(P)): L(ax, P[i], P[(i + 1) % len(P)], lw)
FIG = {}
def fig(n):
    def d(fn): FIG[n] = fn; return fn
    return d
# ================= ঢাকা =================
@fig('dh26h_s2')   # সংক্ষিপ্ত খ: y = mx + c ও অক্ষদ্বয়ের ত্রিভুজ
def _():
    f, ax = new(2.8, 2.4); axes(ax, -3.4, 2.2, -1, 3.2); A = V(-2, 0); B = V(0, 2)
    ax.fill([0, -2, 0], [0, 0, 2], color='#ddd', zorder=0); L(ax, A - (B - A)*.5, B + (B - A)*.45, 1.6)
    dot(ax, A); dot(ax, B); lab(ax, A, 'A(−c/m, 0)', -.2, -.4, 9, False); lab(ax, B, 'B(0, c)', .85, .1, 9, False); lab(ax, (1.75, 2.9), 'y = mx + c', 0, 0, 9, False)
    save(f, 'dh26h_s2')
@fig('dh26h_c5kh')
def _():
    f, ax = new(3.4, 3.4); axes(ax, -6.5, 6, -4.5, 13.5, 1); A, B, C = V(4, 9), V(-4, 12), V(-5, -3); P1, P2 = V(0, 10.5), V(0, 11/3)
    ax.fill([A[0], P1[0], P2[0]], [A[1], P1[1], P2[1]], color='#cfcfcf', zorder=0); poly(ax, [A, B, C])
    for p, s, dx, dy in ((A, 'A(4, 9)', 1.7, .1), (B, 'B(−4, 12)', -.3, .6), (C, 'C(−5, −3)', -.4, -.6), (P1, 'E(0, 10.5)', -1.7, .75), (P2, 'F(0, 11/3)', -1.55, .2)):
        dot(ax, p); lab(ax, p, s, dx, dy, 8, False)
    save(f, 'dh26h_c5kh')
@fig('dh26h_c5g')
def _():
    f, ax = new(3.4, 3.4); axes(ax, -6.5, 7.5, -4.5, 13.5, 1); A, B, C, D = V(4, 9), V(-4, 12), V(-5, -3), V(6, -2)
    poly(ax, [A, B, C, D]); L(ax, A, C, 1, (0, (4, 3)))
    for p, s, dx, dy in ((A, 'A(4, 9)', 1.7, .2), (B, 'B(−4, 12)', -.3, .6), (C, 'C(−5, −3)', -.4, -.6), (D, 'D(6, −2)', .7, -.55)): dot(ax, p); lab(ax, p, s, dx, dy, 8, False)
    save(f, 'dh26h_c5g')
@fig('dh26h_c6k')
def _():
    f, ax = new(2.8, 1.8); A, B, C = V(0, 0), V(2.6, 0), V(3.4, 1.5); D = A + C - B; O = (A + C)/2
    poly(ax, [A, B, C, D]); L(ax, A, C, 1.1); L(ax, B, D, 1.1); arr(ax, A, B); arr(ax, B, C); arr(ax, O, B, .6)
    for p, s, dx, dy in ((A, 'A', -.12, -.1), (B, 'B', .1, -.12), (C, 'C', .12, .08), (D, 'D', -.12, .08), (O, 'O', 0, .17)): lab(ax, p, s, dx, dy)
    save(f, 'dh26h_c6k')
@fig('dh26h_c6kh')
def _():
    f, ax = new(2.8, 2.3); A, B, C, D = V(0, 0), V(3.2, -.2), V(3.6, 2.0), V(.7, 2.4); E, F, G, H = (A + B)/2, (B + C)/2, (C + D)/2, (D + A)/2
    poly(ax, [A, B, C, D]); poly(ax, [E, F, G, H], 1.1); L(ax, A, C, .8, (0, (4, 3))); L(ax, B, D, .8, (0, (4, 3)))
    for p, s, dx, dy in ((A, 'A', -.13, -.08), (B, 'B', .13, -.08), (C, 'C', .13, .08), (D, 'D', -.12, .1), (E, 'E', 0, -.17), (F, 'F', .17, 0), (G, 'G', 0, .17), (H, 'H', -.17, 0)): lab(ax, p, s, dx, dy)
    save(f, 'dh26h_c6kh')
@fig('dh26h_c6g')
def _():
    f, ax = new(3.0, 1.9); A, B, C, D = V(0, 0), V(3.6, 0), V(2.7, 1.6), V(.8, 1.6); P, Q = (A + C)/2, (B + D)/2
    poly(ax, [A, B, C, D]); L(ax, A, C, .9); L(ax, B, D, .9); L(ax, P, Q, 1.8); arr(ax, A, B); arr(ax, D, C); arr(ax, P, Q, .6, 9)
    for p, s, dx, dy in ((A, 'A', -.13, -.08), (B, 'B', .13, -.08), (C, 'C', .13, .08), (D, 'D', -.13, .08)): lab(ax, p, s, dx, dy)
    dot(ax, P); dot(ax, Q); lab(ax, P, 'P', -.1, .15); lab(ax, Q, 'Q', .1, .15)
    save(f, 'dh26h_c6g')
# ================= ময়মনসিংহ =================
@fig('my26h_c4kh')
def _():
    f, ax = new(3.5, 2.6); axes(ax, -11, 14, -11, 11, 2); Pp, Q, R, S = V(-9, -3), V(7, -9), V(12, 3), V(-4, 9); M = V(1.5, 0)
    poly(ax, [Pp, Q, R, S]); L(ax, Pp, R, .9, (0, (4, 3))); L(ax, Q, S, .9, (0, (4, 3))); dot(ax, M); lab(ax, M, 'M(3/2, 0)', 2.2, -1.0, 8, False)
    for p, s, dx, dy in ((Pp, 'P(−9, −3)', -1.6, -.9), (Q, 'Q(7, −9)', .6, -1.1), (R, 'R(12, 3)', 1.1, .9), (S, 'S(−4, 9)', -.7, 1.1)): dot(ax, p); lab(ax, p, s, dx, dy, 8, False)
    save(f, 'my26h_c4kh')
@fig('my26h_c4g')
def _():
    f, ax = new(3.5, 2.8); axes(ax, -11, 17, -11, 16, 2); Pp, Q, R, S = V(-9, -3), V(7, -9), V(12, 3), V(-4, 9)
    poly(ax, [Pp, Q, R, S]); d = (S - Pp)/np.linalg.norm(S - Pp); L(ax, R - d*5, R + d*12, 1.2, (0, (5, 2)))
    for p, s, dx, dy in ((Pp, 'P', -.8, -.6), (Q, 'Q', .5, -.9), (R, 'R(12, 3)', 2.6, -1.0), (S, 'S', -.8, .6)): dot(ax, p); lab(ax, p, s, dx, dy, 9, False)
    lab(ax, R + d*12, '12x − 5y − 129 = 0', -3.8, .3, 8, False)
    save(f, 'my26h_c4g')
@fig('my26h_c5')
def _():
    f, ax = new(3.0, 2.6); Pp, Q, R = V(1.6, 3.2), V(0, 0), V(4, 0); M, N = (Pp + Q)/2, (Pp + R)/2
    A, B, C, D = (M + N)/2, (N + R)/2, (R + Q)/2, (Q + M)/2
    poly(ax, [Pp, Q, R]); L(ax, M, N, 1.6); poly(ax, [A, B, C, D], 1.0); arr(ax, M, N); arr(ax, Q, R)
    for p, s, dx, dy in ((Pp, 'P', 0, .17), (Q, 'Q', -.15, -.08), (R, 'R', .15, -.08), (M, 'M', -.17, .02), (N, 'N', .17, .02), (A, 'A', 0, .16), (B, 'B', .17, .03), (C, 'C', 0, -.16), (D, 'D', -.17, .03)): lab(ax, p, s, dx, dy)
    save(f, 'my26h_c5')
# ================= রাজশাহী =================
@fig('rj26h_c4kh')
def _():
    f, ax = new(3.0, 2.6); axes(ax, -5, 6, -4.5, 4.8, 1); A, B, C, D = V(-3, 3), V(-3, -3), V(4, -3), V(4, 3)
    poly(ax, [A, B, C, D]); L(ax, A, C, .9, (0, (4, 3))); L(ax, B, D, .9, (0, (4, 3)))
    for p, s, dx, dy in ((A, 'A(−3, 3)', -.9, .45), (B, 'B(−3, −3)', -1.0, -.45), (C, 'C(4, −3)', .9, -.45), (D, 'D(4, 3)', .9, .45)): dot(ax, p); lab(ax, p, s, dx, dy, 8, False)
    save(f, 'rj26h_c4kh')
@fig('rj26h_c4g')
def _():
    f, ax = new(3.0, 2.8); axes(ax, -7.5, 7.5, -1, 10, 1); T, U, W = V(0, 8), V(5, 3), V(-5, 3)
    ax.fill([T[0], U[0], W[0]], [T[1], U[1], W[1]], color='#dcdcdc', zorder=0)
    for a, b in ((V(-1.2, 9.2), V(7, 1)), (V(1.2, 9.2), V(-7, 1)), (V(-7, 3), V(7, 3))): L(ax, a, b, 1.3)
    poly(ax, [T, U, W], 1.9); L(ax, T, V(0, 3), .9, (0, (4, 3)))
    for p, s, dx, dy in ((T, '(0, 8)', .9, .3), (U, '(5, 3)', .8, -.55), (W, '(−5, 3)', -.9, -.55)): dot(ax, p); lab(ax, p, s, dx, dy, 8, False)
    lab(ax, (4.4, 6.0), 'y = −x + 8', .6, 0, 8, False); lab(ax, (-4.4, 6.0), 'y = x + 8', -.5, 0, 8, False); lab(ax, (7.0, 3.45), 'y = 3', 0, 0, 8, False)
    save(f, 'rj26h_c4g')
@fig('rj26h_c5s')   # উদ্দীপক (বইয়ের মতো)
def _():
    f, ax = new(2.2, 2.2); M, N, R = V(1.1, 2.2), V(0, 0), V(2.2, 0); X, Y = (M + N)/2, (M + R)/2
    for a, b in ((M, X), (X, N), (M, Y), (Y, R), (X, Y), (N, R)): L(ax, a, b, 1.4); arr(ax, a, b)
    for p, s, dx, dy in ((M, 'M', 0, .15), (N, 'N', -.13, -.05), (R, 'R', .13, -.05), (X, 'X', -.15, 0), (Y, 'Y', .15, 0)): lab(ax, p, s, dx, dy)
    save(f, 'rj26h_c5s')
@fig('rj26h_c5g')
def _():
    f, ax = new(2.8, 2.0); M, N, R = V(1.4, 2.8), V(0, 0), V(2.8, 0); X, Y = (M + N)/2, (M + R)/2; A, B = (N + Y)/2, (R + X)/2
    poly(ax, [N, R, Y, X]); L(ax, N, Y, .9); L(ax, R, X, .9); L(ax, A, B, 1.8); dot(ax, A); dot(ax, B); arr(ax, N, R); arr(ax, X, Y)
    for p, s, dx, dy in ((N, 'N', -.13, -.05), (R, 'R', .13, -.05), (X, 'X', -.15, 0), (Y, 'Y', .15, 0), (A, 'A', -.08, .15), (B, 'B', .08, .15)): lab(ax, p, s, dx, dy)
    save(f, 'rj26h_c5g')
@fig('rj26h_c6s')   # উদ্দীপক: সমকোণী ΔPQR, ∠Q = 90°, RP = y, PQ = x, R থেকে RX ও RZ রশ্মি, P তে α
def _():
    f, ax = new(2.8, 1.8); R, Q = V(0, 0), V(2.2, 0); P = V(2.2, 1.35); u = (P - R)/np.linalg.norm(P - R); Z = P + u*.75
    L(ax, R, V(3.1, 0), 1.3); ax.annotate('', xy=(3.1, 0), xytext=(3.0, 0), arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=9))
    L(ax, R, Z, 1.3); ax.annotate('', xy=Z, xytext=Z - u*.1, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=9)); L(ax, P, Q, 1.3)
    ax.plot([2.08, 2.08, 2.2], [0, .12, .12], color='k', lw=.9)
    t0 = math.degrees(math.atan2(u[1], u[0])); tt = np.radians(np.linspace(-90, t0, 30)); ax.plot(P[0] + .17*np.cos(tt), P[1] + .17*np.sin(tt), 'k', lw=.9)
    lab(ax, P, 'α', .17, -.12, 9); lab(ax, R, 'R', -.12, 0); lab(ax, Q, 'Q', 0, -.13); lab(ax, P, 'P', -.12, .1); lab(ax, (3.1, 0), 'X', .13, 0); lab(ax, Z, 'Z', .1, .07)
    lab(ax, (P + R)/2, 'y', -.08, .14); lab(ax, (P + Q)/2, 'x', .12, 0)
    save(f, 'rj26h_c6s')
# ================= দিনাজপুর =================
@fig('dn26h_c5')   # সামান্তরিক PQRS, কর্ণ QS ও y-অক্ষে A
def _():
    f, ax = new(3.0, 3.0); axes(ax, -7, 7.5, -8, 6.5, 1); P, Q, R, S = V(-3, 4), V(-5, -6), V(3, -6), V(5, 4); A = V(0, -1)
    poly(ax, [P, Q, R, S]); L(ax, V(-6.5, -7.5), V(6.5, 5.5), .9, (0, (4, 3))); L(ax, P, V(-4.25, 9), .9, (0, (1, 2)))
    for p, s, dx, dy in ((P, 'P(−3, 4)', -2.0, .8), (Q, 'Q(−5, −6)', -1.0, -.6), (R, 'R(3, −6)', 1.0, -.6), (S, 'S(5, 4)', 2.6, .9), (A, 'A(0, −1)', 2.8, -1.0)): dot(ax, p); lab(ax, p, s, dx, dy, 8, False)
    save(f, 'dn26h_c5')
def _trap(ax, P, Q, R, S, names='PQRS'):
    poly(ax, [P, Q, R, S])
    for p, s, dx, dy in zip((P, Q, R, S), names, (-.14, -.14, .14, .14), (.1, -.1, -.1, .1)): lab(ax, p, s, dx, dy)
@fig('dn26h_c6kh')   # চতুর্ভুজ PQRS (PS ∥ QR), বাহুর মধ্যবিন্দু X, Y, Z, M
def _():
    f, ax = new(2.8, 1.9); P, Q, R, S = V(.5, 1.6), V(0, 0), V(3, 0), V(2.1, 1.6); _trap(ax, P, Q, R, S)
    X, Y, Z, M = (P + Q)/2, (Q + R)/2, (R + S)/2, (S + P)/2; poly(ax, [X, Y, Z, M], 1.2); L(ax, P, R, .8, (0, (4, 3)))
    for p, s, dx, dy in ((X, 'X', -.15, 0), (Y, 'Y', 0, -.14), (Z, 'Z', .15, 0), (M, 'M', 0, .14)): dot(ax, p, 2.5); lab(ax, p, s, dx, dy)
    save(f, 'dn26h_c6kh')
@fig('dn26h_c6g')   # D, E: PQ ও SR এর মধ্যবিন্দু
def _():
    f, ax = new(2.8, 1.9); P, Q, R, S = V(.5, 1.6), V(0, 0), V(3, 0), V(2.1, 1.6); _trap(ax, P, Q, R, S); D, E = (P + Q)/2, (S + R)/2
    L(ax, D, E, 1.6); arr(ax, D, E); arr(ax, P, S); arr(ax, Q, R)
    for p, s, dx, dy in ((D, 'D', -.15, 0), (E, 'E', .15, 0)): dot(ax, p, 2.5); lab(ax, p, s, dx, dy)
    save(f, 'dn26h_c6g')
# ================= কুমিল্লা =================
@fig('cu26h_c5s')   # উদ্দীপক (বইয়ের মতো)
def _():
    f, ax = new(2.0, 1.8); A, B, C = V(1, 1.7), V(.2, 0), V(1.8, 0); poly(ax, [A, B, C], 1.4)
    lab(ax, A, 'A(1, 2)', 0, .15, 9, False); lab(ax, B, 'B(5, 6)', -.05, -.16, 9, False); lab(ax, C, 'C(k, 2k)', .1, -.16, 9, False)
    save(f, 'cu26h_c5s')
@fig('cu26h_c5kh')   # k = 7 ও k = −5 এর দুটি ত্রিভুজ
def _():
    f, ax = new(3.0, 3.6); axes(ax, -7, 9, -11.5, 15.5, 2); A, B = V(1, 2), V(5, 6); C1, C2 = V(7, 14), V(-5, -10)
    L(ax, V(-6, -12), V(8, 16), .8, (0, (1, 2))); poly(ax, [A, B, C1], 1.6); poly(ax, [A, B, C2], 1.2)
    for p, s, dx, dy in ((A, 'A(1, 2)', -3.2, 1.0), (B, 'B(5, 6)', 3.3, -.9), (C1, 'C(7, 14)', -3.5, .5), (C2, 'C(−5, −10)', 4.6, -.3)): dot(ax, p); lab(ax, p, s, dx, dy, 8, False)
    lab(ax, (-5.6, -6.0), 'y = 2x', 0, 0, 8, False)
    save(f, 'cu26h_c5kh')
@fig('cu26h_c5g')   # AB এর লম্বদ্বিখণ্ডক x + y = 7
def _():
    f, ax = new(3.0, 2.9); axes(ax, -1, 9, -1, 9, 1); A, B, M = V(1, 2), V(5, 6), V(3, 4)
    L(ax, A, B, 1.5); L(ax, V(-.5, 7.5), V(8, -1), 1.6); dot(ax, A); dot(ax, B); dot(ax, M); dot(ax, V(7, 0)); dot(ax, V(0, 7))
    lab(ax, A, 'A(1, 2)', .9, -.2, 8, False); lab(ax, B, 'B(5, 6)', .4, .4, 8, False); lab(ax, V(7, 0), '(7, 0)', .1, -.5, 8, False); lab(ax, V(0, 7), '(0, 7)', -.85, .1, 8, False)
    lab(ax, (5.9, 2.4), 'x + y = 7', .9, -.1, 8, False); lab(ax, M, 'P(x, y)', -1.4, .55, 8, False)
    save(f, 'cu26h_c5g')
def _derq(ax, mn=None, arrows=True):
    D, E, Q, R = V(.55, 2), V(1.65, 2), V(0, 0), V(2.2, 0); poly(ax, [D, E, R, Q], 1.4); L(ax, Q, E, 1.1); L(ax, D, R, 1.1)
    # কর্ণদ্বয়ের ছেদবিন্দু
    import numpy.linalg as la; t = la.solve(np.array([E - Q, -(R - D)]).T, D - Q); P = Q + (E - Q)*t[0]
    if arrows:
        for a, b in ((Q, D), (Q, R), (D, E), (R, E)): arr(ax, a, b)
    for p, s, dx, dy in ((D, 'D', -.08, .1), (E, 'E', .08, .1), (Q, 'Q', -.1, -.08), (R, 'R', .1, -.08), (P, 'P', 0, .13)): lab(ax, p, s, dx, dy)
    return D, E, Q, R, P
@fig('cu26h_c6s')   # উদ্দীপক (বইয়ের মতো)
def _():
    f, ax = new(2.0, 2.0); D, E, Q, R, P = _derq(ax); M, N = Q + (E - Q)*.42, R + (D - R)*.42
    L(ax, M, N, 1.2); arr(ax, M, N, .6); lab(ax, M, 'M', -.13, 0); lab(ax, N, 'N', .13, 0)
    save(f, 'cu26h_c6s')
@fig('cu26h_c6kh')   # ΔPQR এ M, N যথাক্রমে PQ ও PR এর মধ্যবিন্দু
def _():
    f, ax = new(2.0, 2.0); D, E, Q, R, P = _derq(ax, arrows=False); M, N = (P + Q)/2, (P + R)/2
    poly(ax, [P, Q, R], 2.0); L(ax, M, N, 1.6); arr(ax, M, N, .6); arr(ax, Q, R)
    for p, s, dx, dy in ((M, 'M', -.13, 0), (N, 'N', .13, 0)): dot(ax, p, 2.5); lab(ax, p, s, dx, dy)
    save(f, 'cu26h_c6kh')
@fig('cu26h_c6g')   # M, N কর্ণ QE ও RD এর মধ্যবিন্দু
def _():
    f, ax = new(2.0, 2.0); D, E, Q, R, P = _derq(ax, arrows=False); M, N = (Q + E)/2, (R + D)/2
    L(ax, M, N, 1.8); arr(ax, M, N, .6); arr(ax, Q, R); arr(ax, D, E)
    for p, s, dx, dy in ((M, 'M', -.14, -.02), (N, 'N', .14, -.02)): dot(ax, p, 2.5); lab(ax, p, s, dx, dy)
    save(f, 'cu26h_c6g')
@fig('cu26h_c7s')   # উদ্দীপক (বইয়ের মতো)
def _():
    f, ax = new(2.0, 1.9); O, A, D = V(0, 0), V(1.0, 0), V(1.0, 1.0); Z = V(1.55, 1.55)
    for b, t, dx, dy in ((V(1.9, 0), 'x', .1, 0), (V(0, 1.8), 'y', 0, .1)):
        L(ax, O, b, 1.1); ax.annotate('', xy=b, xytext=b*.97, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=9)); lab(ax, b, t, dx, dy)
    L(ax, O, Z, 1.3); ax.annotate('', xy=Z, xytext=Z*.97, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=9)); L(ax, D, A, 1.3)
    ax.plot([.9, .9, 1.0], [0, .1, .1], color='k', lw=.9); tt = np.linspace(0, math.pi/4, 20); ax.plot(.22*np.cos(tt), .22*np.sin(tt), 'k', lw=.9)
    lab(ax, O, 'O', -.1, -.06); lab(ax, A, 'A', 0, -.12); lab(ax, D, 'D', -.1, .1); lab(ax, Z, 'z', .1, 0); lab(ax, (.32, .14), 'θ', 0, 0, 9)
    save(f, 'cu26h_c7s')
# ================= চট্টগ্রাম =================
@fig('ct26h_c5')   # সামান্তরিক PQRS, চতুর্থ চতুর্ভাগের অংশ ছায়া করা
def _():
    f, ax = new(3.2, 2.4); axes(ax, -12, 12.5, -7.5, 7.5, None); P, Q, R, S = V(-5, 5), V(-10, -5), V(5, -5), V(10, 5)
    ax.fill([0, 7.5, 5, 0], [0, 0, -5, -5], facecolor='white', hatch='////', edgecolor='#555', lw=0, zorder=0)
    poly(ax, [P, Q, R, S]); dot(ax, V(7.5, 0)); dot(ax, V(0, -5))
    for p, s, dx, dy in ((P, 'P(−5, 5)', -.3, .9), (Q, 'Q(−10, −5)', -.2, -.9), (R, 'R(5, −5)', .6, -.9), (S, 'S(10, 5)', .3, .9), (V(7.5, 0), 'B(7.5, 0)', 3.0, -1.1), (V(0, -5), 'C(0, −5)', -3.0, -1.1)): dot(ax, p); lab(ax, p, s, dx, dy, 8, False)
    save(f, 'ct26h_c5')
@fig('ct26h_c6')   # ΔXYZ, মধ্যবিন্দু M, N, L
def _():
    f, ax = new(2.2, 1.9); X, Y, Z = V(.8, 1.7), V(0, 0), V(2.2, 0); M, N, Lp = (X + Y)/2, (Z + X)/2, (Y + Z)/2
    poly(ax, [X, Y, Z], 1.5); L(ax, M, N, 1.3); arr(ax, M, N); arr(ax, Y, Z)
    for a, b in ((X, Lp), (Y, N), (Z, M)): L(ax, a, b, .9, (0, (4, 3))); arr(ax, a, b, .5, 9)
    for p, s, dx, dy in ((X, 'X', 0, .13), (Y, 'Y', -.12, -.06), (Z, 'Z', .12, -.06), (M, 'M', -.14, 0), (N, 'N', .14, .02), (Lp, 'L', 0, -.13)): lab(ax, p, s, dx, dy)
    for p in (M, N, Lp): dot(ax, p, 2.5)
    save(f, 'ct26h_c6')
# ================= সিলেট =================
@fig('sy26h_c5kh')   # রম্বস ABCD
def _():
    f, ax = new(3.0, 2.3); axes(ax, -2.5, 8.5, -1, 6.5, 1); A, B, C, D = V(-1, 1), V(2, 5), V(7, 5), V(4, 1)
    poly(ax, [A, B, C, D]); L(ax, A, C, .9, (0, (4, 3))); L(ax, B, D, .9, (0, (4, 3)))
    for p, t, dx, dy in ((A, 'A(−1, 1)', -.6, -.6), (B, 'B(2, 5)', -.3, .55), (C, 'C(7, 5)', .3, .55), (D, 'D(4, 1)', .6, -.6)): dot(ax, p); lab(ax, p, t, dx, dy, 8, False)
    save(f, 'sy26h_c5kh')
@fig('sy26h_c5g')   # দ্বিতীয় চতুর্ভাগের অংশ (ত্রিভুজ) দাগাঙ্কিত
def _():
    f, ax = new(3.0, 2.3); axes(ax, -2.5, 8.5, -1, 6.5, None); A, B, C, D = V(-1, 1), V(2, 5), V(7, 5), V(4, 1); E, G = V(0, 7/3), V(0, 1)
    ax.fill([-1, 0, 0], [1, 1, 7/3], facecolor='white', hatch='////', edgecolor='#555', lw=0, zorder=0); poly(ax, [A, B, C, D])
    for p, t, dx, dy in ((A, 'A(−1, 1)', -.9, -.55), (B, 'B(2, 5)', -.3, .55), (C, 'C(7, 5)', .3, .55), (D, 'D(4, 1)', .6, -.6), (E, 'E(0, 7/3)', -1.3, .35), (G, 'F(0, 1)', .9, -.5)): dot(ax, p); lab(ax, p, t, dx, dy, 8, False)
    save(f, 'sy26h_c5g')
@fig('sy26h_c6')   # ΔABC, মধ্যবিন্দু D, E, F
def _():
    f, ax = new(2.2, 1.9); A, B, C = V(.8, 1.7), V(0, 0), V(2.2, 0); D, E, F_ = (B + C)/2, (A + C)/2, (A + B)/2
    poly(ax, [A, B, C], 1.5); L(ax, F_, E, 1.3); arr(ax, F_, E); arr(ax, B, C)
    for a, b in ((A, D), (B, E), (C, F_)): L(ax, a, b, .9, (0, (4, 3))); arr(ax, a, b, .5, 9)
    for p, t, dx, dy in ((A, 'A', 0, .13), (B, 'B', -.12, -.06), (C, 'C', .12, -.06), (F_, 'F', -.14, 0), (E, 'E', .14, .02), (D, 'D', 0, -.13)): lab(ax, p, t, dx, dy)
    for p in (D, E, F_): dot(ax, p, 2.5)
    save(f, 'sy26h_c6')
# ================= যশোর =================
@fig('je26h_c5')   # PQRS (k = 5), P এ সমকোণ
def _():
    f, ax = new(3.0, 2.6); axes(ax, -4.5, 6.5, -4.5, 4.5, 1); P, Q, R, S = V(3, 3), V(-3, 3), V(3, -3), V(5, -3)
    poly(ax, [P, Q, R, S]); L(ax, P, R, 1.0, (0, (4, 3))); ax.plot([2.6, 2.6, 3], [3, 2.6, 2.6], color='k', lw=.9)
    for p, t, dx, dy in ((P, 'P(3, 3)', .5, .5), (Q, 'Q(−3, 3)', -.4, .5), (R, 'R(3, −3)', -.6, -.6), (S, 'S(5, −3)', .5, -.6)): dot(ax, p); lab(ax, p, t, dx, dy, 8, False)
    save(f, 'je26h_c5')
def _klm(ax):
    K, L_, M = V(1.1, 1.8), V(0, 0), V(2.2, 0); P, Q, R = (L_ + M)/2, (K + M)/2, (K + L_)/2; poly(ax, [K, L_, M], 1.4)
    for p, t, dx, dy in ((K, 'K', 0, .12), (L_, 'L', -.1, -.08), (M, 'M', .1, -.08), (P, 'P', 0, -.12), (Q, 'Q', .12, .02), (R, 'R', -.12, .02)): lab(ax, p, t, dx, dy)
    return K, L_, M, P, Q, R
@fig('je26h_c6s')   # উদ্দীপক (বইয়ের মতো)
def _():
    f, ax = new(2.0, 1.75); K, L_, M, P, Q, R = _klm(ax)
    for a, b in ((K, P), (L_, Q), (M, R)): L(ax, a, b, 1.1); arr(ax, a, b, .3, 9)
    arr(ax, L_, M); save(f, 'je26h_c6s')
@fig('je26h_c6g')   # ট্রাপিজিয়াম LMQR, S ও T মধ্যবিন্দু
def _():
    f, ax = new(2.0, 1.75); K, L_, M, P, Q, R = _klm(ax); S, T = (L_ + R)/2, (M + Q)/2
    poly(ax, [L_, M, Q, R], 2.0); L(ax, S, T, 1.6); arr(ax, S, T); arr(ax, R, Q); arr(ax, L_, M)
    for p, t, dx, dy in ((S, 'S', -.12, 0), (T, 'T', .12, 0)): dot(ax, p, 2.5); lab(ax, p, t, dx, dy)
    save(f, 'je26h_c6g')
@fig('je26h_c7s')   # উদ্দীপক (বইয়ের মতো)
def _():
    f, ax = new(2.2, 1.9); O, T, S = V(0, 0), V(.8, 0), V(.8, 1.0)
    for a, b in ((V(-1, 0), V(1.3, 0)), (V(0, -.7), V(0, 1.25))):
        L(ax, a, b, 1.0)
        for e, g in ((a, b), (b, a)): ax.annotate('', xy=e, xytext=e + (g - e)*.03, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=9))
    L(ax, O, S, 1.3); L(ax, S, T, 1.3); ax.plot([.72, .72, .8], [0, .08, .08], color='k', lw=.9)
    tt = np.linspace(math.atan2(-1.0, -.8), -math.pi/2, 20)
    ax.plot(.8 + .18*np.cos(tt), 1.0 + .18*np.sin(tt), 'k', lw=.9)
    for p, t, dx, dy in ((O, 'O', -.08, -.09), (T, 'T', .06, -.1), (S, 'S', 0, .1), (V(.4, 0), 'm', 0, -.1), (V(.8, .5), 'n', .1, 0), (V(.73, .68), 'α', 0, 0), (V(1.3, 0), 'X', .1, -.08), (V(-1, 0), "X'", 0, -.1), (V(0, 1.25), 'Y', -.1, 0), (V(0, -.7), "Y'", .1, 0)): lab(ax, p, t, dx, dy, 10)
    save(f, 'je26h_c7s')
# ================= বরিশাল =================
@fig('ba26h_c5g')   # চতুর্থ চতুর্ভাগের অংশ দাগাঙ্কিত
def _():
    f, ax = new(3.0, 2.9); axes(ax, -6.5, 5, -6.5, 5.5, None); P, Q, R, S = V(2, 3), V(-2, 4), V(-5, 0), V(3, -5); E, G = V(19/8, 0), V(0, -25/8)
    ax.fill([0, 19/8, 3, 0], [0, 0, -5, -25/8], facecolor='white', hatch='////', edgecolor='#555', lw=0, zorder=0); poly(ax, [P, Q, R, S])
    for p, t, dx, dy in ((P, 'P(2, 3)', .8, .3), (Q, 'Q(−2, 4)', -.4, .55), (R, 'R(−5, 0)', -.5, .95), (S, 'S(3, −5)', 1.4, -.3), (E, 'A(19/8, 0)', 1.5, 1.0), (G, 'B(0, −25/8)', -1.7, -.4)): dot(ax, p); lab(ax, p, t, dx, dy, 8, False)
    save(f, 'ba26h_c5g')
def _abc(ax):
    A, B, C = V(0, 1.9), V(0, 0), V(1.6, 0); R, P, Q = (A + B)/2, (B + C)/2, (A + C)/2; poly(ax, [A, B, C], 1.4)
    for p, t, dx, dy in ((A, 'A', -.02, .11), (B, 'B', -.1, -.06), (C, 'C', .1, -.04), (R, 'R', -.1, 0), (P, 'P', 0, -.12), (Q, 'Q', .1, .05)): lab(ax, p, t, dx, dy)
    return A, B, C, R, P, Q
@fig('ba26h_c6s')   # উদ্দীপক (বইয়ের মতো)
def _():
    f, ax = new(1.7, 1.95); A, B, C, R, P, Q = _abc(ax); L(ax, R, Q, 1.3)
    for a, b in ((A, R), (R, B), (R, Q), (A, Q), (Q, C), (B, P)): arr(ax, a, b, .55, 9)
    save(f, 'ba26h_c6s')
@fig('ba26h_c6g')   # S, T: RB ও QC এর মধ্যবিন্দু
def _():
    f, ax = new(1.7, 1.95); A, B, C, R, P, Q = _abc(ax); S, T = (R + B)/2, (Q + C)/2
    poly(ax, [R, B, C, Q], 2.0); L(ax, S, T, 1.6); arr(ax, S, T); arr(ax, R, Q); arr(ax, B, C)
    for p, t, dx, dy in ((S, 'S', -.1, 0), (T, 'T', .1, .03)): dot(ax, p, 2.5); lab(ax, p, t, dx, dy)
    save(f, 'ba26h_c6g')
# ---------- সম্ভাবনার ট্রি (বাংলা লেবেল, Chromium) ----------
def tree_svg(levels, leaf_txt, W=520, row=30, mark=None):
    """levels: প্রতিটি ধাপের শাখার নাম [('জোড়', '1/2'), …]; leaf_txt(path) → ডান দিকের লেখা; mark(path) → মোটা হলে True"""
    import itertools
    paths = list(itertools.product(*[range(len(l)) for l in levels])); n = len(paths); H = n*row + 20; cols = len(levels)
    xs = [10 + i*(W - 150)/cols for i in range(cols + 1)]
    def y_of(prefix):
        idx = [i for i, p in enumerate(paths) if p[:len(prefix)] == tuple(prefix)]; return 20 + (idx[0] + idx[-1])/2*row + row/2
    o = ''
    for d in range(cols):
        for pre in set(p[:d] for p in paths):
            y0 = y_of(pre)
            for k, (nm, pr) in enumerate(levels[d]):
                y1 = y_of(pre + (k,)); x0, x1 = xs[d] + (28 if d else 0), xs[d + 1]
                o += f'<line x1="{x0}" y1="{y0}" x2="{x1 - 4}" y2="{y1}" stroke="#000" stroke-width="1.2"/>'
                o += f'<text x="{(x0 + x1)/2 - 4}" y="{(y0 + y1)/2 + (-6 if k == 0 else 15)}" font-size="11" text-anchor="middle">{pr}</text>'
                o += f'<text x="{x1 + 12}" y="{y1 + 4}" font-size="14" text-anchor="middle" font-weight="bold">{nm}</text>'
    for i, p in enumerate(paths):
        y = 20 + i*row + row/2; b = mark and mark(p)
        o += f'<text x="{xs[-1] + 34}" y="{y + 4}" font-size="13"{" font-weight=bold" if b else ""}>{leaf_txt(p)}</text>'
    return f'<svg width="{W + 20}" height="{H}">{o}</svg>'
TREES = {}
from fig_tree import N as TN, book_tree, FIT_JS
def coins3(mark=lambda s: False):   # তিনটি মুদ্রা (বইয়ের উদাহরণের মতো)
    return TN('প্রথম মুদ্রার পিঠ', [(a, None, TN('দ্বিতীয় মুদ্রার পিঠ', [(b, None, TN('তৃতীয় মুদ্রার পিঠ', [(c, None, TN(a + b + c, shape='circle', mark=mark(a + b + c))) for c in 'HT'])) for b in 'HT'])) for a in 'HT'])
def two_stage(root, mid, a, b, leaf='oval', fav=None, sp=96):   # a, b: [(নাম, সম্ভাবনা)] — ধাপভিত্তিক সম্ভাবনা ট্রি
    return book_tree(TN(root, [(n1, p1, TN(mid, [(n2, p2, TN(f'{n1}, {n2}' if leaf == 'oval' else leaf, shape='oval' if leaf == 'oval' else 'box', mark=bool(fav and fav(i, j))))
                                                for j, (n2, p2) in enumerate(b)])) for i, (n1, p1) in enumerate(a)]), sp=sp, fw=1, inner_min=20, dy=84)
# ঢাকা ৮(খ): ছক্কা (জোড়/বিজোড়) → দুটি মুদ্রা
TREES['dh26h_c8kh_tree'] = book_tree(TN('ছক্কা', [(e, '1/2', TN('প্রথম মুদ্রা', [(h1, '1/2', TN('দ্বিতীয় মুদ্রা', [(h2, '1/2', TN(f'{h1}{h2}', shape='circle', mark=(e == 'জোড়' and 'H' in h1 + h2)))
                                for h2 in 'HT'])) for h1 in 'HT'])) for e in ('জোড়', 'বিজোড়')]), sp=50, r=17, fw=1)
TREES['rj26h_c7kh_tree'] = book_tree(coins3(), sp=52)
TREES['dn26h_c8g_tree'] = book_tree(coins3(lambda s: s.count('H') <= 2), sp=52)
TREES['cu26h_c8kh_tree'] = two_stage('দিনাজপুর', 'ঢাকা', [('বাসে', '3/5'), ('বাসে নয়', '2/5')], [('প্লেনে', '2/3'), ('প্লেনে নয়', '1/3')], leaf='বরিশাল', fav=lambda i, j: i == 1 and j == 0, sp=104)
TREES['cu26h_c8g_tree'] = book_tree(TN('ছক্কা', [(str(d), None, TN('মুদ্রা', [(h, None, TN(f'{d}{h}', shape='circle', mark=(h == 'H' and d in (2, 3, 5)))) for h in 'HT'])) for d in range(1, 7)]), sp=37, r=15, fs=12, dy=90)
TREES['ct26h_c8g_tree'] = two_stage('১ম ছক্কা', '২য় ছক্কা', [('জোড়', '3/6'), ('বিজোড়', '3/6')], [('মৌলিক', '3/6'), ('মৌলিক নয়', '3/6')], fav=lambda i, j: i == 0 and j == 0, sp=106)
TREES['sy26h_c8kh_tree'] = book_tree(coins3(lambda s: s in ('HHH', 'TTT')), sp=52)
def _chain(k, tot, n, name='হলুদ'):   # প্রতিস্থাপন ছাড়া পরপর তোলা: অনুকূল শাখা এগিয়ে যায়, অন্য শাখা ×
    def go(i):
        if i == n: return TN(f'{"০১২৩৪৫"[n]}টিই {name}', shape='oval', mark=True, w=1.5)
        return TN(f'{"১২৩৪৫"[i]}ম বল' if i == 0 else f'{"১২৩৪৫"[i]}{"য়" if i in (1, 2) else "র্থ"} বল', [(name, f'{k - i}/{tot - i}', go(i + 1)), (f'{name} নয়', f'{tot - k}/{tot - i}', TN('×', shape='circle', w=1.5 if i == n - 1 else 1))])
    return book_tree(go(0), sp=88, r=15, dy=76, fw=1, inner_min=30)
TREES['sy26h_c8g_tree'] = _chain(9, 33, 4)
TREES['je26h_c8kh_tree'] = two_stage('সিলেট', 'ঢাকা', [('বাসে', '3/7'), ('বাসে নয়', '4/7')], [('প্লেনে', '5/8'), ('প্লেনে নয়', '3/8')], leaf='চট্টগ্রাম', fav=lambda i, j: i == 0 and j == 1, sp=104)
TREES['ba26h_c8k_tree'] = book_tree(TN('ছক্কা', [(str(d), None, TN('মুদ্রা', [(h, None, TN(f'{d}{h}', shape='circle')) for h in 'HT'])) for d in range(1, 7)]), sp=37, r=15, fs=12, dy=90)
if __name__ == '__main__':
    for k, fn in FIG.items(): fn()
    from playwright.sync_api import sync_playwright
    FONT = 'file://' + os.path.abspath(os.path.join(HERE, '..', 'vendor', 'fonts', 'kalpurush.ttf'))
    css = f"@font-face{{font-family:K;src:url('{FONT}')}} body{{margin:0;background:#fff}} .w{{display:inline-block;padding:6px}} svg text{{font-family:K,serif}}"
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(device_scale_factor=2)
        for k, s in TREES.items():
            pg.set_content(f'<html><head><style>{css}</style></head><body><div class="w">{s}</div></body></html>'); pg.wait_for_timeout(300); pg.evaluate(FIT_JS); pg.locator('.w').screenshot(path=OUT + k + '.png')
        b.close()
    print('h26w figs', len(FIG) + len(TREES))
