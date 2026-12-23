# ২০২৩–২০২৫ বোর্ডের বহুনির্বাচনির চিত্র → www/qimg/<sid>m_<নং>.png (সাদা-কালো, মূল প্রশ্নের মতো)
# চালাও: python3 src/sq/fig_bqm.py [sid ...]   (না দিলে সব)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, math, os, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'www', 'qimg') + '/'
def A(*v): return np.array(v, dtype=float)
def P(deg, r=1, c=(0, 0)): return A(c[0] + r*math.cos(math.radians(deg)), c[1] + r*math.sin(math.radians(deg)))
def new(w=2.4, h=2.2):
    f, ax = plt.subplots(figsize=(w, h), dpi=130); ax.set_aspect('equal'); ax.axis('off'); return f, ax
def seg(ax, a, b, lw=1.2, **k): ax.plot([a[0], b[0]], [a[1], b[1]], color='k', lw=lw, **k)
def poly(ax, *pts, close=True):
    pts = list(pts) + ([pts[0]] if close else [])
    for a, b in zip(pts, pts[1:]): seg(ax, a, b)
def lab(ax, p, t, dx=0, dy=0, fs=10, it=True): ax.text(p[0] + dx, p[1] + dy, t, fontsize=fs, ha='center', va='center', family='serif', style='italic' if it else 'normal')
from matplotlib import font_manager as _fm
_BNF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vendor', 'fonts', 'kalpurush.ttf'); _fm.fontManager.addfont(_BNF)
_BN = _fm.FontProperties(fname=_BNF).get_name()
def txt(ax, p, t, dx=0, dy=0, fs=9):
    if any('\u0980' <= ch <= '\u09ff' for ch in t): ax.text(p[0] + dx, p[1] + dy, t, fontsize=fs + 1, ha='center', va='center', family=[_BN, 'serif'])
    else: lab(ax, p, t, dx, dy, fs, False)
def circ(ax, c=(0, 0), r=1, lw=1.2): ax.add_patch(plt.Circle(c, r, fill=False, lw=lw))
def dot(ax, p): ax.plot(p[0], p[1], 'k.', ms=4)
def ang(v, p): return math.degrees(math.atan2(p[1] - v[1], p[0] - v[0]))
def arc(ax, v, p, q, r=.2):
    a1, a2 = ang(v, p), ang(v, q)
    if (a2 - a1) % 360 > 180: a1, a2 = a2, a1
    a2 = a1 + (a2 - a1) % 360; t = np.linspace(math.radians(a1), math.radians(a2), 30)
    ax.plot(v[0] + r*np.cos(t), v[1] + r*np.sin(t), color='k', lw=.8)
def rmark(ax, v, p, q, s=.1):
    u = (p - v)/np.linalg.norm(p - v)*s; w = (q - v)/np.linalg.norm(q - v)*s
    ax.plot([v[0] + u[0], v[0] + u[0] + w[0], v[0] + w[0]], [v[1] + u[1], v[1] + u[1] + w[1], v[1] + w[1]], color='k', lw=.8)
def tick(ax, p, q, n=1, s=.06):
    m = (p + q)/2; d = (q - p)/np.linalg.norm(q - p); nrm = A(-d[1], d[0])
    for k in range(n):
        c = m + d*(k - (n - 1)/2)*.05; seg(ax, c - nrm*s, c + nrm*s, lw=.9)
def ray(ax, a, b, ext=.25):   # a থেকে b পর্যন্ত, b এর পরে তীর
    seg(ax, a, b); d = (b - a)/np.linalg.norm(b - a); ax.annotate('', xy=b + d*ext, xytext=b, arrowprops=dict(arrowstyle='->', lw=1))
def table(rows, name, w=None):
    nc = len(rows[0]); w = w or (1.1 + .62*(nc - 1))
    f, ax = plt.subplots(figsize=(w, .3*len(rows) + .05), dpi=130); ax.axis('off')
    t = ax.table(cellText=rows, cellLoc='center', loc='center', bbox=[0, 0, 1, 1])
    t.auto_set_font_size(False); t.set_fontsize(9)
    for (r, c), cell in t.get_celld().items(): cell.set_linewidth(.8)
    save(f, name)
def save(f, n): f.savefig(OUT + n, bbox_inches='tight', pad_inches=0.05, facecolor='white'); plt.close(f)
FIGS = {}
def fig(sid):
    def d(fn): FIGS.setdefault(sid, []).append(fn); return fn
    return d
O = A(0, 0)

# ===================== ঢাকা ২০২৫ =====================
@fig('dh25')
def _():
    f, ax = new(2.0, 2.0); circ(ax); O_ = A(0, 0); r = 1; Rr = A(0, -8/17); Pp = A(-15/17, -8/17); Q = A(15/17, -8/17); S = A(0, -1)
    for a, b in [(Pp, Q), (O_, Pp), (O_, Q), (Pp, S), (Q, S), (O_, S)]: seg(ax, a, b)
    rmark(ax, Rr, Q, O_, .08); arc(ax, O_, Pp, Q, .13); arc(ax, S, Pp, Q, .13)
    lab(ax, O_, 'O', 0, .1); lab(ax, Pp, 'P', -.1, 0); lab(ax, Q, 'Q', .1, 0); lab(ax, S, 'S', 0, -.1); lab(ax, Rr, 'R', -.08, .09, fs=8)
    save(f, 'dh25m_9.png')
    f, ax = new(2.0, 1.7); Q = A(0, 0); Rr = A(1.4, 0); Pp = A(.7, .7/math.tan(math.radians(20))); S = A(2.3, 0)
    poly(ax, Pp, Q, Rr); seg(ax, Rr, S); tick(ax, Pp, Q); tick(ax, Pp, Rr); arc(ax, Pp, Q, Rr, .3); arc(ax, Rr, S, Pp, .18)
    lab(ax, Pp, 'P', 0, .14); lab(ax, Q, 'Q', -.12, 0); lab(ax, Rr, 'R', 0, -.13); lab(ax, S, 'S', .12, 0); txt(ax, Pp, '40°', 0, -.45)
    save(f, 'dh25m_16.png')
    f, ax = new(2.6, 1.9); circ(ax); C = P(130); M = P(50); B = P(-140); Aa = P(-55); D = A(2.0, M[1])
    poly(ax, C, M, Aa, B); seg(ax, M, D); seg(ax, Aa, D); rmark(ax, B, C, Aa, .12); arc(ax, M, C, Aa, .14); arc(ax, D, M, Aa, .35)
    lab(ax, C, 'C', -.1, .08); lab(ax, M, 'M', .02, .13); lab(ax, B, 'B', -.12, -.04); lab(ax, Aa, 'A', .02, -.14); lab(ax, D, 'D', .12, 0); txt(ax, D, '30°', -.55, -.08, fs=8)
    save(f, 'dh25m_20.png')
    f, ax = new(2.6, 1.6); B = A(0, 0); C = A(1, 0); Aa = A(1, math.sqrt(3)); D = A(4, 0)
    poly(ax, Aa, B, D); seg(ax, Aa, C); rmark(ax, C, Aa, D, .12); arc(ax, B, C, Aa, .3); arc(ax, Aa, C, D, .35)
    lab(ax, Aa, 'A', 0, .15); lab(ax, B, 'B', -.13, 0); lab(ax, C, 'C', .05, -.15); lab(ax, D, 'D', .14, 0)
    txt(ax, B, '60°', .45, .22); txt(ax, Aa, '60°', .22, -.55); txt(ax, (B + C)/2, '20 মি.', 0, -.32)
    ax.annotate('', xy=B + A(0, -.2), xytext=C + A(0, -.2), arrowprops=dict(arrowstyle='<->', lw=.8))
    save(f, 'dh25m_24.png')

# ===================== রাজশাহী ২০২৫ =====================
@fig('rj25')
def _():
    f, ax = new(1.7, 1.6); B = A(0, 0); C = A(2, 0); Aa = A(1, math.sqrt(3)); D = A(1, 0)
    poly(ax, Aa, B, C); seg(ax, Aa, D); rmark(ax, D, C, Aa, .12)
    lab(ax, Aa, 'A', 0, .14); lab(ax, B, 'B', -.13, .05); lab(ax, C, 'C', .13, .05); lab(ax, D, 'D', 0, -.14)
    save(f, 'rj25m_20.png')

# ===================== দিনাজপুর ২০২৫ =====================
@fig('dn25')
def _():
    f, ax = new(2.2, 1.3); Q = A(0, 0); Rr = A(9, 0); Pp = P(30, 8)
    poly(ax, Pp, Q, Rr); arc(ax, Q, Rr, Pp, 1.4)
    lab(ax, Pp, 'P', 0, .6); lab(ax, Q, 'Q', -.6, 0); lab(ax, Rr, 'R', .6, 0); txt(ax, Q, '30°', 2.1, .45)
    txt(ax, (Pp + Q)/2, '8 সে.মি.', -.5, .8); txt(ax, (Q + Rr)/2, '9 সে.মি.', 0, -.7)
    save(f, 'dn25m_3.png')
    f, ax = new(1.9, 1.9); circ(ax); Aa = P(135); D = P(45); C = P(-45); B = P(-135)
    poly(ax, Aa, D, C, B); seg(ax, Aa, C); dot(ax, O); arc(ax, B, Aa, C, .2); arc(ax, D, C, Aa, .2)
    lab(ax, Aa, 'A', -.1, .1); lab(ax, D, 'D', .1, .1); lab(ax, C, 'C', .1, -.1); lab(ax, B, 'B', -.1, -.1); lab(ax, O, 'O', .12, .05)
    txt(ax, B, '3x', .32, .3); txt(ax, D, '4y', -.3, -.3)
    save(f, 'dn25m_15.png')
    f, ax = new(1.9, 1.9); circ(ax, r=3); Oo = A(0, 0); E_ = A(0, -2); B = A(-math.sqrt(5), -2); C = A(math.sqrt(5), -2); D = A(0, 3)
    seg(ax, B, C); seg(ax, Oo, B); seg(ax, Oo, E_); rmark(ax, E_, B, Oo, .3); dot(ax, Oo)
    lab(ax, Oo, 'O', .3, .2); lab(ax, B, 'B', -.35, .1); lab(ax, C, 'C', .35, .1); lab(ax, E_, 'E', .05, -.35); lab(ax, D, 'D', 0, .3)
    txt(ax, (Oo + B)/2, '3 সে.মি.', -.55, .3, fs=8); txt(ax, (Oo + E_)/2, '2 সে.মি.', .75, 0, fs=8)
    save(f, 'dn25m_19.png')
    f, ax = new(1.9, 1.2); B = A(0, 0); C = A(12, 0); Aa = A(0, 5)
    poly(ax, Aa, B, C); rmark(ax, B, C, Aa, .7); arc(ax, C, B, Aa, 2.2)
    lab(ax, Aa, 'A', -.5, .2); lab(ax, B, 'B', -.6, 0); lab(ax, C, 'C', .6, 0); txt(ax, C, 'θ', -3.0, .55, fs=10)
    txt(ax, (Aa + C)/2, '13', .4, .6); txt(ax, (B + C)/2, '12', 0, -.7)
    save(f, 'dn25m_20.png')
    f, ax = new(2.0, 1.3); N = A(0, 0); Oo = A(2.2, 0); Pp = A(3.2, 0); M = N + P(50, Oo[0]*math.sin(math.radians(70))/math.sin(math.radians(60)))
    poly(ax, M, N, Oo); seg(ax, Oo, Pp); arc(ax, N, Oo, M, .35); arc(ax, M, N, Oo, .3); arc(ax, Oo, Pp, M, .25)
    lab(ax, M, 'M', 0, .18); lab(ax, N, 'N', -.15, 0); lab(ax, Oo, 'O', 0, -.18); lab(ax, Pp, 'P', .15, 0)
    txt(ax, N, '50°', .55, .2, fs=8); txt(ax, M, '60°', .05, -.5, fs=8)
    save(f, 'dn25m_22.png')
    f, ax = new(1.7, 1.4); C = A(0, 0); B = A(2.6, 0); Aa = A(2.6, 2.0)
    poly(ax, Aa, C, B); rmark(ax, B, C, Aa, .15); arc(ax, C, B, Aa, .45)
    lab(ax, Aa, 'A', .1, .15); lab(ax, C, 'C', -.15, 0); lab(ax, B, 'B', .15, -.05); txt(ax, C, 'θ', .65, .3, fs=10)
    save(f, 'dn25m_26.png')
    f, ax = new(2.3, 1.2); Aa = A(0, 0); B = A(3, 0); D = A(.9, 1.4); C = D + B - Aa; E_ = A(.9, 0)
    poly(ax, Aa, B, C, D); seg(ax, Aa, C); seg(ax, B, D); seg(ax, D, E_); rmark(ax, E_, B, D, .15)
    lab(ax, Aa, 'A', -.15, 0); lab(ax, B, 'B', .15, -.05); lab(ax, C, 'C', .15, .05); lab(ax, D, 'D', -.1, .15); lab(ax, E_, 'E', 0, -.2)
    save(f, 'dn25m_29.png')

if __name__ == '__main__':
    for sid in (sys.argv[1:] or FIGS):
        for fn in FIGS[sid]: fn()
    print('ok', sys.argv[1:] or list(FIGS))
