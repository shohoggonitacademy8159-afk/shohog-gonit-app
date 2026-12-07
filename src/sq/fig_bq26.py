# ময়মনসিংহ বোর্ড ২০২৬ এর প্রশ্নের চিত্র → www/qimg/my26_*.png (সাদা-কালো, বইয়ের মতো)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, math, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'www', 'qimg') + '/'
def P(deg, r=1, c=(0, 0)): return np.array([c[0] + r*math.cos(math.radians(deg)), c[1] + r*math.sin(math.radians(deg))])
def new(w=2.6, h=2.6):
    f, ax = plt.subplots(figsize=(w, h), dpi=120); ax.set_aspect('equal'); ax.axis('off'); return f, ax
def seg(ax, a, b, **k): ax.plot([a[0], b[0]], [a[1], b[1]], color='k', lw=1.2, **k)
def lab(ax, p, t, dx=0, dy=0, fs=11, it=True): ax.text(p[0] + dx, p[1] + dy, t, fontsize=fs, ha='center', va='center', family='serif', style='italic' if it else 'normal')
def circ(ax, c=(0, 0), r=1): ax.add_patch(plt.Circle(c, r, fill=False, lw=1.3))
def save(f, n): f.savefig(OUT + n, bbox_inches='tight', pad_inches=0.05, facecolor='white'); plt.close(f)
def arc(ax, c, r, a1, a2):
    t = np.linspace(math.radians(a1), math.radians(a2), 30); ax.plot(c[0] + r*np.cos(t), c[1] + r*np.sin(t), color='k', lw=0.9)
O = np.zeros(2)

# সংক্ষিপ্ত খ: বৃত্তস্থ ∠QPS = 3x, কেন্দ্রস্থ ∠QOS = 2x + 60°
f, ax = new(1.9, 1.9); circ(ax); Pp = P(90); Q = P(200); S = P(-20); Rr = P(-90)
for a, b in [(Pp, Q), (Pp, S), (Q, Rr), (Rr, S), (O, Q), (O, S)]: seg(ax, a, b)
ax.plot(*O, 'k.', ms=4); arc(ax, Pp, .22, 238, 302); arc(ax, O, .16, 200, 340)
lab(ax, Pp, 'P', 0, .12); lab(ax, Q, 'Q', -.13, 0); lab(ax, S, 'S', .13, 0); lab(ax, Rr, 'R', 0, -.12); lab(ax, O, 'O', .1, .1)
lab(ax, Pp, '3x', 0, -.38, fs=10); lab(ax, O, '2x+60°', 0, -.3, fs=9.5)
save(f, 'my26_s2.png')

# সৃজনশীল ৫: স্পর্শক MN, SN; T, K বৃত্তে; ON
f, ax = new(3.4, 2.2); circ(ax); N = np.array([2.7, 0]); ph = math.degrees(math.acos(1/2.7)); M = P(ph); S = P(-ph); T = P(180); K = P(0)
for a, b in [(N, M), (N, S), (M, S), (T, M), (T, S), (K, M), (K, S), (T, N)]: seg(ax, a, b)
for E in (M, S):
    d = (E - N)/np.linalg.norm(E - N); Z = E + d*.45; ax.annotate('', xy=Z, xytext=E, arrowprops=dict(arrowstyle='->', lw=1.1))
ax.plot(*O, 'k.', ms=4)
lab(ax, M, 'M', .05, .14); lab(ax, S, 'S', .05, -.14); lab(ax, T, 'T', -.13, 0); lab(ax, K, 'K', .1, .12); lab(ax, O, 'O', -.05, .12); lab(ax, N, 'N', .14, 0)
save(f, 'my26_5.png')

# সৃজনশীল ৬: ΔPQR, ∠Q = 90°, PR = 2, QR = √3
f, ax = new(2.4, 2.0); Q = np.array([0, 0]); Rr = np.array([math.sqrt(3), 0]); Pp = np.array([0, 1])
for a, b in [(Q, Rr), (Rr, Pp), (Pp, Q)]: seg(ax, a, b)
s = .1; ax.plot([s, s, 0], [0, s, s], color='k', lw=.9)
arc(ax, Pp, .2, 270, 300); arc(ax, Rr, .25, 150, 180)
lab(ax, Pp, 'P', -.08, .08); lab(ax, Q, 'Q', -.1, -.06); lab(ax, Rr, 'R', .1, -.06)
lab(ax, (Pp + Rr)/2, '2', .1, .1, it=False); lab(ax, (Q + Rr)/2, '√3', 0, -.13, it=False)
lab(ax, Pp, '3α−2β', .34, -.36, fs=9.5); lab(ax, Rr, 'α+2β', -.48, .1, fs=9.5)
save(f, 'my26_6.png')

# সৃজনশীল ৭: চিত্র-১ সামান্তরিক ABCD (AB=10, BC=16, AC=12), চিত্র-২ বৃত্তে বর্গ EFGH (FH=54)
f, (a1, a2) = plt.subplots(1, 2, figsize=(5.0, 2.2), dpi=120, gridspec_kw={'width_ratios': [1.45, 1]})
for ax in (a1, a2): ax.set_aspect('equal'); ax.axis('off')
B = np.array([0, 0]); C = np.array([16, 0]); ax_ = 6.625; A = np.array([ax_, math.sqrt(100 - ax_**2)]); D = A + C - B
for a, b in [(A, B), (B, C), (C, D), (D, A), (A, C), (B, D)]: seg(a1, a, b)
lab(a1, A, 'A', -.2, .9); lab(a1, B, 'B', -.9, -.3); lab(a1, C, 'C', .5, -.8); lab(a1, D, 'D', .9, .2)
lab(a1, (A + B)/2, '10', -1.1, .3, fs=10, it=False); lab(a1, (B + C)/2, '16', 0, -1.0, fs=10, it=False); lab(a1, A + (C - A)*.72, '12', .9, .5, fs=10, it=False)

circ(a2, r=1); E = P(135); H = P(45); G = P(-45); F_ = P(-135)
for a, b in [(E, H), (H, G), (G, F_), (F_, E), (F_, H)]: seg(a2, a, b)
a2.plot(*O, 'k.', ms=4); lab(a2, O, 'O', .12, -.1)
lab(a2, E, 'E', -.12, .1); lab(a2, H, 'H', .12, .1); lab(a2, G, 'G', .12, -.1); lab(a2, F_, 'F', -.12, -.1)
lab(a2, O, '54', -.18, .2, fs=10, it=False)
f.text(.33, .02, '(1)', ha='center', fontsize=10, family='serif'); f.text(.8, .02, '(2)', ha='center', fontsize=10, family='serif')
save(f, 'my26_7.png')
print('ok')

# রাজশাহী ২০২৬ সৃজনশীল ৪: R থেকে স্পর্শক RP, RQ; PQ, PS জ্যা; QO ব্যাসার্ধ; R-O-S রেখা
f, ax = new(2.6, 2.4); circ(ax); P_ = P(100); Q_ = P(200); R_ = np.array([math.cos(math.radians(150)), math.sin(math.radians(150))])/math.cos(math.radians(50))
S_ = -R_/np.linalg.norm(R_)
for a, b in [(R_, P_), (P_, Q_), (P_, S_), (Q_, O), (R_, S_)]: seg(ax, a, b)
for E, D_ in [(P_, P_ + (P_ - R_)*.55), (Q_, Q_ + (Q_ - R_)*.55)]: seg(ax, R_, E); ax.annotate('', xy=D_, xytext=E, arrowprops=dict(arrowstyle='->', lw=1.1)); ax.plot(*D_, alpha=0)
ax.plot(*O, 'k.', ms=4)
lab(ax, P_, 'P', .05, .14); lab(ax, Q_, 'Q', -.14, -.05); lab(ax, R_, 'R', -.12, .06); lab(ax, S_, 'S', .1, -.1); lab(ax, O, 'O', .04, -.15)
save(f, 'rj26_4.png')
print('rj ok')

# দিনাজপুর ২০২৬ সৃজনশীল ৪: MP ব্যাস, L ও N বৃত্তে, N ও P তে স্পর্শক মিলিত C তে
f, ax = new(2.8, 2.4); circ(ax); M = P(125); Pp = P(-55); L_ = P(212); N_ = P(35)
cdir = (35 + (-55))/2; C_ = np.array([math.cos(math.radians(cdir)), math.sin(math.radians(cdir))])/math.cos(math.radians(45))
for a, b_ in [(M, L_), (M, N_), (N_, Pp), (L_, Pp), (M, Pp), (L_, O)]: seg(ax, a, b_)
for E, D_ in [(N_, N_ + (N_ - C_)*.6), (Pp, Pp + (Pp - C_)*.6)]: seg(ax, C_, E); ax.annotate('', xy=D_, xytext=E, arrowprops=dict(arrowstyle='->', lw=1.1)); ax.plot(*D_, alpha=0)
ax.plot(*O, 'k.', ms=4)
lab(ax, M, 'M', -.08, .13); lab(ax, N_, 'N', .14, .06); lab(ax, Pp, 'P', .08, -.14); lab(ax, L_, 'L', -.14, -.06); lab(ax, O, 'O', .12, .08); lab(ax, C_, 'C', .13, 0)
lab(ax, N_ + (N_ - C_)*.6, 'D', -.1, .08); lab(ax, Pp + (Pp - C_)*.6, 'E', -.12, -.04)
save(f, 'dn26_4.png')
# দিনাজপুর ২০২৬ সংক্ষিপ্ত ৭: BD ব্যাস, C বৃত্তে
f, ax = new(1.9, 1.9); circ(ax); D_ = P(128); B_ = P(-52); C_ = P(-52 + 2*math.degrees(math.asin(.6))); A_ = P(215)
for a, b_ in [(D_, B_), (D_, C_), (C_, B_)]: seg(ax, a, b_)
ax.plot(*O, 'k.', ms=4); lab(ax, D_, 'D', -.08, .12); lab(ax, B_, 'B', .1, -.1); lab(ax, C_, 'C', .13, .05); lab(ax, A_, 'A', -.12, -.06); lab(ax, O, 'O', -.14, -.04)
save(f, 'dn26_s7.png')
print('dn ok')

# চট্টগ্রাম ২০২৬ সৃজনশীল ৫: PQ ও MN জ্যা, OS ⊥ PQ, OT ⊥ MN, OS = OT; PR, MR, PO, MO
f, ax = new(2.4, 2.4); circ(ax); h = math.sqrt(1 - .55**2)
P_ = np.array([-.55, h]); Q_ = np.array([-.55, -h]); M_ = np.array([.55, h]); N_ = np.array([.55, -h]); R_ = np.array([0, -1]); S_ = np.array([-.55, 0]); T_ = np.array([.55, 0])
for a_, b_ in [(P_, Q_), (M_, N_), (S_, T_), (P_, R_), (M_, R_), (P_, O), (M_, O)]: seg(ax, a_, b_)
s = .08; ax.plot([-.55 + s, -.55 + s, -.55], [0, s, s], color='k', lw=.9); ax.plot([.55 - s, .55 - s, .55], [0, s, s], color='k', lw=.9)
ax.plot(*O, 'k.', ms=4)
lab(ax, P_, 'P', -.06, .12); lab(ax, M_, 'M', .08, .12); lab(ax, Q_, 'Q', -.12, -.06); lab(ax, N_, 'N', .12, -.06); lab(ax, R_, 'R', 0, -.13); lab(ax, S_, 'S', -.12, 0); lab(ax, T_, 'T', .12, 0); lab(ax, O, 'O', 0, -.12)
save(f, 'ct26_5.png')
# সিলেট ২০২৬ সৃজনশীল ৬: রম্বস ABCD (AB = 4, ∠A = 60°), A কেন্দ্রিক BFD চাপ, A-B-E সমরেখ, CE ⊥ AE; গাঢ় অংশ
f, ax = new(2.9, 1.8); A_ = np.array([0, 0]); B_ = np.array([4, 0]); E_ = np.array([6, 0]); C_ = np.array([6, 2*math.sqrt(3)]); D_ = np.array([2, 2*math.sqrt(3)])
t = np.linspace(0, math.pi/3, 40); arcx, arcy = 4*np.cos(t), 4*np.sin(t)
ax.fill(list(arcx) + [D_[0], C_[0], E_[0]], list(arcy) + [D_[1], C_[1], E_[1]], facecolor='#d9d9d9', edgecolor='none')
ax.plot(arcx, arcy, color='k', lw=1.2)
for a_, b_ in [(A_, E_), (A_, D_), (D_, C_), (C_, E_), (B_, C_)]: seg(ax, a_, b_)
s = .3; ax.plot([6 - s, 6 - s, 6], [0, s, s], color='k', lw=.9)
lab(ax, A_, 'A', -.25, -.1); lab(ax, B_, 'B', 0, -.35); lab(ax, E_, 'E', .3, -.1); lab(ax, C_, 'C', .3, .1); lab(ax, D_, 'D', -.2, .25); lab(ax, (4*math.cos(.55), 4*math.sin(.55)), 'F', .35, 0)
save(f, 'sy26_6.png')
print('ct sy ok')
