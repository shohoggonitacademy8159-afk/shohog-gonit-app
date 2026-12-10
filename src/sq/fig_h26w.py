# এসএসসি উচ্চতর গণিত ২০২৬ লিখিত (ঢাকা, ময়মনসিংহ, রাজশাহী) — সমাধান ও উদ্দীপকের চিত্র → www/qimg/<id>_*.png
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
TREES['dh26h_c8kh'] = tree_svg([[('জোড়', '1/2'), ('বিজোড়', '1/2')], [('H', '1/2'), ('T', '1/2')], [('H', '1/2'), ('T', '1/2')]],
    lambda p: f"{['জোড়', 'বিজোড়'][p[0]]}, {'HT'[p[1]]}{'HT'[p[2]]} : 1/8" + (' ✔' if p[0] == 0 and 0 in p[1:] else ''), W=330, mark=lambda p: p[0] == 0 and 0 in p[1:])
TREES['rj26h_c7kh'] = tree_svg([[('H', '1/2'), ('T', '1/2')]]*3, lambda p: ''.join('HT'[i] for i in p) + f" : 1/8 ({p.count(0)}H)", W=300, mark=lambda p: False)
if __name__ == '__main__':
    for k, fn in FIG.items(): fn()
    from playwright.sync_api import sync_playwright
    FONT = 'file://' + os.path.abspath(os.path.join(HERE, '..', 'vendor', 'fonts', 'kalpurush.ttf'))
    css = f"@font-face{{font-family:K;src:url('{FONT}')}} body{{margin:0;background:#fff}} .w{{display:inline-block;padding:6px}} svg text{{font-family:K,serif}}"
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(device_scale_factor=2)
        for k, s in TREES.items():
            pg.set_content(f'<html><head><style>{css}</style></head><body><div class="w">{s}</div></body></html>'); pg.wait_for_timeout(300); pg.locator('.w').screenshot(path=OUT + k + '.png')
        b.close()
    print('h26w figs', len(FIG) + len(TREES))
