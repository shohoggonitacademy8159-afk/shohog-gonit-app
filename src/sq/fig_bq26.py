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

# ঢাকা ২০২৬ সাধারণ গণিত MCQ ১৮–১৯: সামান্তরিক ABCD, ∠D = 3x + 8°, বহিঃস্থ ∠CBE = 2x + 7° (x = 33)
f, ax = new(2.6, 1.5); A_ = np.array([0, 0]); B_ = np.array([3, 0]); E_ = np.array([3.9, 0]); D_ = np.array([.55, 1.6]); C_ = D_ + (B_ - A_)
for a_, b_ in [(A_, E_), (A_, D_), (D_, C_), (C_, B_)]: seg(ax, a_, b_)
ang = math.degrees(math.atan2(1.6, .55)); arc(ax, D_, .3, -ang + 180 - 180, 0) if False else arc(ax, D_, .28, ang + 180, 360); arc(ax, B_, .32, 0, ang)
for p_, q_ in [(A_, B_), (D_, C_)]:
    m_ = (p_ + q_)/2; ax.plot([m_[0], m_[0] + .06], [m_[1] - .09, m_[1] + .09], color='k', lw=1)
for p_, q_ in [(A_, D_), (B_, C_)]:
    m_ = (p_ + q_)/2
    for dd in (-.06, .06): ax.plot([m_[0] - .1, m_[0] + .1], [m_[1] + dd - .02, m_[1] + dd + .02], color='k', lw=1)
lab(ax, A_, 'A', -.15, -.05); lab(ax, B_, 'B', 0, -.2); lab(ax, E_, 'E', .15, -.05); lab(ax, C_, 'C', .15, .08); lab(ax, D_, 'D', -.15, .08)
lab(ax, D_, '3x + 8°', .65, -.35, fs=9, it=False); lab(ax, B_, '2x + 7°', .7, .3, fs=9, it=False)
save(f, 'dh26m_18.png')
# ঢাকা ২০২৬ সাধারণ গণিত MCQ ২০: O কেন্দ্র, A বিন্দুতে AT স্পর্শক, ∠ACB = 50°
f, ax = new(2.2, 2.0); circ(ax); A_ = P(-90); C_ = P(90); B_ = P(10); T_ = np.array([1.5, -1])
for a_, b_ in [(C_, A_), (C_, B_), (B_, A_)]: seg(ax, a_, b_)
seg(ax, A_, T_); ax.annotate('', xy=T_, xytext=T_ - (T_ - A_)*.1, arrowprops=dict(arrowstyle='->', lw=1.1), annotation_clip=False); ax.plot([T_[0] + .2], [T_[1]], alpha=0)
ax.plot(*np.array([-.45, 0]), 'k.', ms=4); arc(ax, C_, .25, -90, -90 + 50)
lab(ax, A_, 'A', 0, -.14); lab(ax, C_, 'C', 0, .13); lab(ax, B_, 'B', .14, 0); lab(ax, T_, 'T', .12, 0); lab(ax, (-.45, 0), 'O', -.13, 0); lab(ax, C_, '50°', .2, -.38, fs=8, it=False)
save(f, 'dh26m_20.png')
# ঢাকা ২০২৬ সাধারণ গণিত MCQ ২৩–২৪: A ও B কেন্দ্রিক বৃত্ত M বিন্দুতে বহিঃস্পর্শ, PQ সাধারণ স্পর্শক, AN, ∠ANM = 30°
f, ax = new(2.6, 2.4); R1, R2 = 1.0, .35; A_ = np.array([0, 0]); M_ = np.array([R1, 0]); B_ = np.array([R1 + R2, 0]); N_ = np.array([R1, -R1*math.sqrt(3)])
circ(ax, A_, R1); circ(ax, B_, R2)
seg(ax, A_, B_); seg(ax, A_, N_)
seg(ax, (R1, 1.25), (R1, -2.0)); ax.annotate('', xy=(R1, 1.3), xytext=(R1, 1.1), arrowprops=dict(arrowstyle='->', lw=1.1), annotation_clip=False); ax.annotate('', xy=(R1, -2.05), xytext=(R1, -1.85), arrowprops=dict(arrowstyle='->', lw=1.1), annotation_clip=False)
ax.plot(*A_, 'k.', ms=4); ax.plot(*B_, 'k.', ms=4); s = .1; ax.plot([R1 - s, R1 - s, R1], [0, -s, -s], color='k', lw=.9)
arc(ax, N_, .3, 90, 120)
lab(ax, A_, 'A', -.15, .08); lab(ax, B_, 'B', .1, .14); lab(ax, M_, 'M', -.12, .14); lab(ax, N_, 'N', .14, 0); lab(ax, (R1, 1.25), 'P', .13, 0); lab(ax, (R1, -2.0), 'Q', .13, 0); lab(ax, N_, '30°', -.12, .45, fs=8, it=False)
save(f, 'dh26m_23.png')
print('dh26m ok')

# ===== ময়মনসিংহ ২০২৬ সাধারণ গণিত MCQ =====
# ২: ল্যাম্পপোস্ট AB = h, খুঁটি CE = 3 মি., AC = 8 মি., ছায়া CD = 5 মি.
f, ax = new(2.6, 1.6); A_ = np.array([0, 0]); B_ = np.array([0, 2.6]); C_ = np.array([2.6, 0]); D_ = np.array([4.2, 0]); E_ = np.array([2.6, 1.0])
for a_, b_ in [(A_, D_), (A_, B_), (C_, E_)]: seg(ax, a_, b_, **{})
ax.plot([B_[0], D_[0]], [B_[1], D_[1]], color='k', lw=.8, ls='--')
ax.text(-.05, 3.0, '☀', fontsize=14, ha='center')
lab(ax, A_, 'A', 0, -.22); lab(ax, B_, 'B', -.18, 0); lab(ax, C_, 'C', 0, -.22); lab(ax, D_, 'D', .1, -.22); lab(ax, E_, 'E', 0, .2)
lab(ax, (0, 1.3), 'h', -.18, 0); lab(ax, (2.6, .5), '3 মি.', .32, 0, fs=8, it=False); lab(ax, (1.3, 0), '8 মি.', 0, -.22, fs=8, it=False); lab(ax, (3.4, 0), '5 মি.', 0, -.22, fs=8, it=False)
save(f, 'my26m_2.png')
# ৭: বৃত্তস্থ ABCD, ∠A = 2x, বহিঃস্থ ∠DCE = 3y
f, ax = new(2.2, 2.0); circ(ax); A_ = P(115); B_ = P(195); C_ = P(-70); D_ = P(30); E_ = C_ + (C_ - B_)*.55
for a_, b_ in [(A_, B_), (B_, C_), (C_, D_), (D_, A_), (C_, E_)]: seg(ax, a_, b_)
arc(ax, A_, .2, 240, 330); arc(ax, C_, .18, math.degrees(math.atan2(*(E_ - C_)[::-1])), math.degrees(math.atan2(*(D_ - C_)[::-1])))
lab(ax, A_, 'A', -.05, .13); lab(ax, B_, 'B', -.14, 0); lab(ax, C_, 'C', -.05, -.14); lab(ax, D_, 'D', .13, .03); lab(ax, E_, 'E', .1, -.06)
lab(ax, A_, '2x', .02, -.32, fs=9); lab(ax, C_, '3y', .3, .08, fs=9)
save(f, 'my26m_7.png')
# ৮: সামান্তরিক ABCD, ∠A = x, ∠D = y, বহিঃস্থ ∠CBE = 72°
f, ax = new(2.6, 1.4); A_ = np.array([0, 0]); B_ = np.array([2.6, 0]); E_ = np.array([3.4, 0]); D_ = np.array([.5, 1.5]); C_ = D_ + (B_ - A_)
for a_, b_ in [(A_, E_), (A_, D_), (D_, C_), (C_, B_)]: seg(ax, a_, b_)
an = math.degrees(math.atan2(1.5, .5)); arc(ax, A_, .25, 0, an); arc(ax, D_, .25, an + 180, 360); arc(ax, B_, .3, 0, an)
lab(ax, A_, 'A', -.12, -.12); lab(ax, B_, 'B', 0, -.18); lab(ax, E_, 'E', .14, 0); lab(ax, C_, 'C', .12, .08); lab(ax, D_, 'D', -.14, .06)
lab(ax, A_, 'x', .35, .15, fs=9); lab(ax, D_, 'y', .14, -.18, fs=9); lab(ax, B_, '72°', .5, .2, fs=8, it=False)
save(f, 'my26m_8.png')
# ১০–১১: PQ ব্যাস, P ও R বিন্দুতে স্পর্শক S এ মিলিত, OR = QR
f, ax = new(2.6, 2.0); circ(ax); P_ = P(90); Q_ = P(-90); R_ = P(-30); S_ = np.array([math.sqrt(3), 1])
seg(ax, P_, Q_); seg(ax, P_, R_); seg(ax, O, R_); seg(ax, Q_, R_)
seg(ax, P_ + np.array([-1.0, 0]), S_); seg(ax, S_, R_ + (R_ - S_)*.9)
ax.annotate('', xy=R_ + (R_ - S_)*.95, xytext=R_ + (R_ - S_)*.8, arrowprops=dict(arrowstyle='->', lw=1.1), annotation_clip=False)
ax.annotate('', xy=P_ + np.array([-1.05, 0]), xytext=P_ + np.array([-.9, 0]), arrowprops=dict(arrowstyle='->', lw=1.1), annotation_clip=False)
for p_, q_ in [(O, R_), (Q_, R_)]:
    m_ = (p_ + q_)/2; d_ = (q_ - p_)/np.linalg.norm(q_ - p_); nrm = np.array([-d_[1], d_[0]])*.07
    for t_ in (-.03, .03): ax.plot([m_[0] + d_[0]*t_ - nrm[0], m_[0] + d_[0]*t_ + nrm[0]], [m_[1] + d_[1]*t_ - nrm[1], m_[1] + d_[1]*t_ + nrm[1]], color='k', lw=.9)
ax.plot(*O, 'k.', ms=4)
lab(ax, P_, 'P', 0, .14); lab(ax, Q_, 'Q', -.08, -.15); lab(ax, R_, 'R', .1, -.14); lab(ax, S_, 'S', .14, .06); lab(ax, O, 'O', -.14, .02)
save(f, 'my26m_10.png')
# ১৬: ΔABC, AB = 7, AC = 8, ∠A = 45°
f, ax = new(2.4, 1.3); B_ = np.array([0, 0]); A_ = np.array([1.9, 1.15]); C_ = np.array([4.0, 0])
for a_, b_ in [(A_, B_), (B_, C_), (C_, A_)]: seg(ax, a_, b_)
arc(ax, A_, .25, 180 + math.degrees(math.atan2(1.15, 1.9)), 360 + math.degrees(math.atan2(-1.15, 2.1)))
lab(ax, A_, 'A', 0, .15); lab(ax, B_, 'B', -.12, -.1); lab(ax, C_, 'C', .12, -.1); lab(ax, A_, '45°', 0, -.38, fs=8, it=False)
lab(ax, (A_ + B_)/2, '7 সে.মি.', -.45, .12, fs=8, it=False); lab(ax, (A_ + C_)/2, '8 সে.মি.', .5, .12, fs=8, it=False)
save(f, 'my26m_16.png')
# ২৪: ম্যাপিং চিত্র (অপশন)
def mapfig(name, arrows):
    f, ax = new(1.2, 1.1); from matplotlib.patches import Ellipse
    ax.add_patch(Ellipse((0, 0), .7, 1.9, fill=False, lw=1.1)); ax.add_patch(Ellipse((1.6, 0), .7, 1.9, fill=False, lw=1.1))
    L = {'x': .55, 'y': 0, 'z': -.55}; Rv = {'3': .55, '4': 0, '5': -.55}
    for k, v in L.items(): lab(ax, (0, v), k, 0, 0, fs=9)
    for k, v in Rv.items(): lab(ax, (1.6, v), k, 0, 0, fs=9, it=False)
    for a_, b_ in arrows: ax.annotate('', xy=(1.42, Rv[b_]), xytext=(.18, L[a_]), arrowprops=dict(arrowstyle='->', lw=.9, shrinkA=0, shrinkB=0))
    ax.set_xlim(-.45, 2.05); ax.set_ylim(-1.05, 1.05); save(f, name)
mapfig('my26m_24a.png', [('x', '5'), ('y', '4'), ('z', '3')])
mapfig('my26m_24b.png', [('x', '3'), ('y', '4'), ('y', '5'), ('z', '4')])
mapfig('my26m_24c.png', [('x', '4'), ('y', '3'), ('y', '5'), ('z', '4')])
mapfig('my26m_24d.png', [('x', '3'), ('y', '4'), ('z', '3'), ('z', '5')])
print('my26m ok')

# ===== রাজশাহী ২০২৬ সাধারণ গণিত MCQ =====
# ৩–৪: O কেন্দ্র, বৃত্তস্থ ∠BAC = x, কেন্দ্রস্থ ∠BOC = x + 70°
f, ax = new(2.2, 2.2); circ(ax); A_ = P(95); B_ = P(212); C_ = P(328)
for a_, b_ in [(A_, B_), (A_, C_), (O, B_), (O, C_)]: seg(ax, a_, b_)
ax.plot(*O, 'k.', ms=4); arc(ax, A_, .22, 238, 302); arc(ax, O, .22, 212, 328)
lab(ax, A_, 'A', 0, .13); lab(ax, B_, 'B', -.13, -.03); lab(ax, C_, 'C', .13, -.03); lab(ax, O, 'O', 0, .15); lab(ax, A_, 'x', 0, -.35, fs=10); lab(ax, O, 'x + 70°', 0, -.38, fs=8, it=False)
save(f, 'rj26m_3.png')
# ১১–১২: ΔABC, ∠BAC = 90°, AB = 8, BC = 10; AC ব্যাসের উপর অর্ধবৃত্ত (কেন্দ্র O, শীর্ষে D)
f, ax = new(2.0, 2.4); A_ = np.array([0, 0]); C_ = np.array([1.8, 0]); B_ = np.array([.25, -2.4]); O_ = (A_ + C_)/2
for a_, b_ in [(A_, C_), (A_, B_), (B_, C_)]: seg(ax, a_, b_)
th = np.linspace(0, math.pi, 80); ax.plot(O_[0] + .9*np.cos(th), O_[1] + .9*np.sin(th), color='k', lw=1.2)
d_ = (B_ - A_)/np.linalg.norm(B_ - A_); s_ = .12; q1 = A_ + np.array([s_, 0]); q2 = q1 + d_*s_; q3 = A_ + d_*s_; ax.plot([q1[0], q2[0], q3[0]], [q1[1], q2[1], q3[1]], color='k', lw=.9)
ax.plot(*O_, 'k.', ms=4)
lab(ax, A_, 'A', -.14, 0); lab(ax, C_, 'C', .14, 0); lab(ax, B_, 'B', 0, -.15); lab(ax, O_, 'O', 0, .14); lab(ax, (O_[0], .9), 'D', 0, .14)
lab(ax, (A_ + B_)/2, '8 cm', -.35, 0, fs=9, it=False); lab(ax, (C_ + B_)/2, '10 cm', .42, 0, fs=9, it=False)
save(f, 'rj26m_11.png')
# ===== দিনাজপুর ২০২৬ সাধারণ গণিত MCQ =====
# ৫: O কেন্দ্র, ∠AOB = 90°, P ও Q বৃত্তের উপর
f, ax = new(2.2, 2.2); circ(ax); A_ = P(215); B_ = P(325); P_ = P(100); Q_ = P(75)
for a_, b_ in [(P_, A_), (P_, B_), (Q_, A_), (Q_, B_), (O, A_), (O, B_)]: seg(ax, a_, b_)
ax.plot(*O, 'k.', ms=4); arc(ax, O, .18, 215, 325)
lab(ax, A_, 'A', -.12, -.05); lab(ax, B_, 'B', .12, -.05); lab(ax, P_, 'P', -.05, .13); lab(ax, Q_, 'Q', .06, .13); lab(ax, O, 'O', 0, .14); lab(ax, O, '90°', 0, -.32, fs=8, it=False)
save(f, 'dn26m_5.png')
# ৭: ভেনচিত্র P = {1, 4, 2, 5}, Q = {2, 5, 3, 6}
f, ax = new(2.4, 1.5); circ(ax, (0, 0), .8); circ(ax, (1.0, 0), .8)
for t_, x_, y_ in [('1', -.35, .25), ('4', -.35, -.2), ('2', .5, .3), ('5', .5, -.15), ('3', 1.35, .25), ('6', 1.35, -.2)]: lab(ax, (x_, y_), t_, fs=11, it=False)
lab(ax, (0, -.8), 'P', 0, -.15); lab(ax, (1, -.8), 'Q', 0, -.15); ax.set_xlim(-.9, 1.9); ax.set_ylim(-1.1, .9)
save(f, 'dn26m_7.png')
# ২৯–৩০: বৃত্তস্থ ABCD, ∠BAD = 85°, ∠ABC = 110°, AD কে E পর্যন্ত বর্ধিত, CD = DE
f, ax = new(2.8, 2.1); circ(ax); A_ = P(150); B_ = P(205); C_ = P(290); D_ = P(30)
E_ = D_ + (D_ - A_)/np.linalg.norm(D_ - A_)*np.linalg.norm(C_ - D_)
for a_, b_ in [(A_, B_), (B_, C_), (C_, D_), (A_, E_), (C_, E_)]: seg(ax, a_, b_)
ax.plot(*O, 'k.', ms=4)
for p_, q_ in [(C_, D_), (D_, E_)]:
    m_ = (p_ + q_)/2; d_ = (q_ - p_)/np.linalg.norm(q_ - p_); nrm = np.array([-d_[1], d_[0]])*.07
    for t_ in (-.03, .03): ax.plot([m_[0] + d_[0]*t_ - nrm[0], m_[0] + d_[0]*t_ + nrm[0]], [m_[1] + d_[1]*t_ - nrm[1], m_[1] + d_[1]*t_ + nrm[1]], color='k', lw=.9)
lab(ax, A_, 'A', -.13, .03); lab(ax, B_, 'B', -.13, -.03); lab(ax, C_, 'C', 0, -.14); lab(ax, D_, 'D', .02, .14); lab(ax, E_, 'E', .13, 0); lab(ax, O, 'O', .12, .05)
lab(ax, A_, '85°', .32, -.1, fs=8, it=False); lab(ax, B_, '110°', .3, .05, fs=8, it=False)
save(f, 'dn26m_29.png')
print('rj dn ok')

def ticks(ax, p_, q_, n=1):
    m_ = (np.array(p_) + np.array(q_))/2; d_ = (np.array(q_) - np.array(p_))/np.linalg.norm(np.array(q_) - np.array(p_)); nrm = np.array([-d_[1], d_[0]])*.07
    for t_ in ([0] if n == 1 else [-.03, .03]): ax.plot([m_[0] + d_[0]*t_ - nrm[0], m_[0] + d_[0]*t_ + nrm[0]], [m_[1] + d_[1]*t_ - nrm[1], m_[1] + d_[1]*t_ + nrm[1]], color='k', lw=.9)
def rmark(ax, v, d1, d2, s=.1):
    d1 = np.array(d1)/np.linalg.norm(d1); d2 = np.array(d2)/np.linalg.norm(d2); a_ = v + d1*s; b_ = a_ + d2*s; c_ = v + d2*s
    ax.plot([a_[0], b_[0], c_[0]], [a_[1], b_[1], c_[1]], color='k', lw=.9)
def ang(v, p_): return math.degrees(math.atan2(p_[1] - v[1], p_[0] - v[0]))
from matplotlib.patches import Rectangle as _Rect
# ===== কুমিল্লা ২০২৬ সাধারণ গণিত MCQ =====
f, ax = new(2.6, 1.6); ax.add_patch(_Rect((-1.0, -.95), 3.1, 1.9, fill=False, lw=1.1)); circ(ax, (0, 0), .75); circ(ax, (.9, 0), .75)
for t_, x_, y_ in [('P₁', -.35, .05), ('P₂', .45, .05), ('P₃', 1.25, .05), ('P₄', 1.85, -.75), ('M', -.75, .72), ('N', 1.6, .72), ('U', 2.0, .82)]: lab(ax, (x_, y_), t_, fs=10)
ax.set_xlim(-1.05, 2.15); ax.set_ylim(-1.0, 1.0); save(f, 'cu26m_2.png')
f, ax = new(2.0, 2.0); circ(ax); M_ = P(115); N_ = P(245); E_ = P(65); F_ = P(295); Pp = np.array([M_[0], 0]); Qp = np.array([E_[0], 0])
seg(ax, M_, N_); seg(ax, E_, F_); seg(ax, Pp, Qp); ax.plot(*O, 'k.', ms=4); rmark(ax, Pp, (0, 1), (1, 0)); rmark(ax, Qp, (0, 1), (-1, 0))
lab(ax, M_, 'M', -.05, .13); lab(ax, N_, 'N', -.05, -.13); lab(ax, E_, 'E', .05, .13); lab(ax, F_, 'F', .05, -.13); lab(ax, Pp, 'P', -.12, .08); lab(ax, Qp, 'Q', .12, .08); lab(ax, O, 'O', 0, -.14)
save(f, 'cu26m_15.png')
f, ax = new(2.2, 2.0); circ(ax); B_ = P(180); C_ = P(0); A_ = P(120)
for a_, b_ in [(B_, C_), (A_, B_), (A_, C_), (A_, O)]: seg(ax, a_, b_)
ax.plot(*O, 'k.', ms=4); arc(ax, B_, .22, 0, 60); ticks(ax, B_, O, 2); ticks(ax, O, C_, 2)
lab(ax, A_, 'A', -.05, .13); lab(ax, B_, 'B', -.13, 0); lab(ax, C_, 'C', .13, 0); lab(ax, O, 'O', 0, -.13); lab(ax, B_, '60°', .35, .12, fs=8, it=False); lab(ax, (.5, 0), '2cm', 0, -.14, fs=8, it=False)
save(f, 'cu26m_16.png')
# ===== চট্টগ্রাম ২০২৬ সাধারণ গণিত MCQ =====
f, ax = new(2.0, 2.0); circ(ax); A_ = P(220); B_ = P(320); C_ = P(100); D_ = P(70)
for a_, b_ in [(A_, B_), (C_, A_), (C_, B_), (D_, A_), (D_, B_)]: seg(ax, a_, b_)
ax.plot(*O, 'k.', ms=4); lab(ax, A_, 'A', -.12, -.05); lab(ax, B_, 'B', .12, -.05); lab(ax, C_, 'C', -.05, .13); lab(ax, D_, 'D', .07, .13); lab(ax, O, 'O', 0, -.14)
save(f, 'ct26m_3.png')
from matplotlib.patches import Circle as _Ci
f, ax = new(2.6, 1.6); ax.add_patch(_Rect((-1.0, -.95), 3.1, 1.9, fill=False, lw=1.1))
cb = _Ci((.9, 0), .75, facecolor='#555', edgecolor='k', lw=1.2); ax.add_patch(cb); ax.add_patch(_Ci((0, 0), .75, facecolor='white', edgecolor='k', lw=1.2)); circ(ax, (.9, 0), .75)
lab(ax, (-.55, .62), 'A', fs=10); lab(ax, (1.6, -.65), 'B', fs=10); lab(ax, (2.0, .82), 'U', fs=10)
ax.set_xlim(-1.05, 2.15); ax.set_ylim(-1.0, 1.0); save(f, 'ct26m_10.png')
f, ax = new(2.4, 2.2); circ(ax); D_ = P(115); A_ = P(-65); C_ = P(-5); F_ = A_ + np.array([-1.0, -.47])
for a_, b_ in [(D_, A_), (D_, C_), (A_, C_), (O, C_), (A_, F_)]: seg(ax, a_, b_)
ax.annotate('', xy=F_, xytext=F_ + (A_ - F_)*.15, arrowprops=dict(arrowstyle='->', lw=1.1), annotation_clip=False)
ax.plot(*O, 'k.', ms=4); arc(ax, D_, .25, ang(D_, A_), ang(D_, C_)); arc(ax, O, .2, ang(O, A_), ang(O, C_))
lab(ax, D_, 'D', -.08, .13); lab(ax, A_, 'A', 0, -.15); lab(ax, C_, 'C', .14, -.03); lab(ax, F_, 'F', -.12, 0); lab(ax, O, 'O', .02, .14)
lab(ax, D_, '30°', .17, -.38, fs=8, it=False); lab(ax, O, '60°', .17, -.32, fs=8, it=False); lab(ax, (O + C_)/2, '3 সেমি', .12, .14, fs=7, it=False)
save(f, 'ct26m_14.png')
f, ax = new(2.0, 2.0); circ(ax); A_ = P(225); D_ = P(315); B_ = P(115); C_ = P(65)
for a_, b_ in [(B_, A_), (B_, D_), (C_, A_), (C_, D_), (O, A_), (O, D_)]: seg(ax, a_, b_)
ax.plot(*O, 'k.', ms=4); lab(ax, A_, 'A', -.12, -.05); lab(ax, D_, 'D', .12, -.05); lab(ax, B_, 'B', -.05, .13); lab(ax, C_, 'C', .07, .13); lab(ax, O, 'O', 0, .15)
save(f, 'ct26m_25.png')
# ===== সিলেট ২০২৬ সাধারণ গণিত MCQ =====
f, ax = new(2.4, 2.0); circ(ax); E_ = P(140); H_ = P(40); F_ = P(220); G_ = P(320); K_ = H_ + np.array([.9, 0])
for a_, b_ in [(E_, K_), (E_, F_), (F_, G_), (G_, H_)]: seg(ax, a_, b_)
ax.plot(.0, .15, 'k.', ms=4); arc(ax, F_, .2, 0, 90); arc(ax, H_, .15, -90 + 13, 0)
lab(ax, E_, 'E', -.12, .07); lab(ax, H_, 'H', 0, .14); lab(ax, K_, 'K', .12, 0); lab(ax, F_, 'F', -.12, -.05); lab(ax, G_, 'G', .1, -.1); lab(ax, (0, .15), 'O', -.12, 0); lab(ax, F_, '70°', .3, .28, fs=8, it=False)
save(f, 'sy26m_4.png')
f, ax = new(2.2, 2.2); A_ = np.array([-1.2, -.6]); B_ = np.array([1.2, -.6]); C_ = np.array([0, 2.0])
a, b, c = np.linalg.norm(B_ - C_), np.linalg.norm(A_ - C_), np.linalg.norm(A_ - B_); I_ = (a*A_ + b*B_ + c*C_)/(a + b + c); _u, _v = B_ - A_, C_ - A_; r_ = abs(_u[0]*_v[1] - _u[1]*_v[0])/(a + b + c)
for p_, q_ in [(A_, B_), (B_, C_), (C_, A_), (A_, I_), (B_, I_)]: seg(ax, p_, q_)
circ(ax, I_, r_); ax.plot(*I_, 'k.', ms=4)
lab(ax, A_, 'A', -.12, -.08); lab(ax, B_, 'B', .12, -.08); lab(ax, C_, 'C', 0, .14); lab(ax, I_, 'O', 0, .15)
save(f, 'sy26m_7.png')
f, ax = new(2.6, 1.5); A_ = np.array([0, 0]); B_ = np.array([2.0, 0]); D_ = np.array([2.0*math.cos(math.radians(70)), 2.0*math.sin(math.radians(70))]); C_ = B_ + D_; O_ = (A_ + C_)/2
for p_, q_ in [(A_, B_), (B_, C_), (C_, D_), (D_, A_), (A_, C_), (B_, D_)]: seg(ax, p_, q_)
arc(ax, A_, .35, 0, 35)
lab(ax, A_, 'A', -.12, -.08); lab(ax, B_, 'B', .1, -.12); lab(ax, C_, 'C', .12, .05); lab(ax, D_, 'D', -.1, .1); lab(ax, O_, 'O', 0, .16); lab(ax, A_, '35°', .55, .14, fs=8, it=False)
save(f, 'sy26m_17.png')
f, ax = new(1.8, 1.8); circ(ax); A_ = P(250); B_ = P(300); C_ = P(90); ax.plot(0, .1, 'k.', ms=4)
for p_ in (A_, B_, C_): ax.plot(*p_, 'k.', ms=3)
lab(ax, A_, 'A', -.05, .14); lab(ax, B_, 'B', .05, .14); lab(ax, C_, 'C', 0, .13); lab(ax, (0, .1), 'O', 0, .14)
save(f, 'sy26m_21.png')
f, ax = new(2.4, 2.3); ax.add_patch(_Rect((-1.2, -1.35), 2.7, 2.55, fill=False, lw=1.1)); circ(ax, (-.3, .25), .62); circ(ax, (.35, .3), .62); circ(ax, (.05, -.3), .62)
for t_, x_, y_ in [('1', -.62, .3), ('2', -.02, .5), ('3', .62, .6), ('6', .05, .1), ('7', .45, .0), ('5', -.32, -.15), ('4', .25, -.6), ('A', -.75, .85), ('B', .85, .9), ('C', .62, -.85), ('U', 1.35, 1.05)]: lab(ax, (x_, y_), t_, fs=10, it=t_ in 'ABCU')
ax.set_xlim(-1.25, 1.55); ax.set_ylim(-1.4, 1.25); save(f, 'sy26m_30.png')
print('cu ct sy ok')

# ===== বরিশাল ও যশোর ২০২৬ উচ্চতর গণিত MCQ =====
def varrow(ax, a, b, t=.55):
    a, b = np.array(a, float), np.array(b, float); m = a + (b - a)*t; d = (b - a)/np.linalg.norm(b - a)*.12
    ax.annotate('', xy=m + d/2, xytext=m - d/2, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=11))
# বরিশাল ১৮: সমকোণী ত্রিভুজ, ∠B = 90°, AB = q, AC = p
f, ax = new(1.6, 2.0); A_ = np.array([0, 2]); B_ = np.array([0, 0]); C_ = np.array([1.4, 0])
for a_, b_ in [(A_, B_), (B_, C_), (C_, A_)]: seg(ax, a_, b_)
ax.plot([.16, .16, 0], [0, .16, .16], color='k', lw=.9)
lab(ax, A_, 'A', 0, .14); lab(ax, B_, 'B', -.13, -.05); lab(ax, C_, 'C', .13, -.05); lab(ax, (0, 1), 'q', -.14, 0); lab(ax, (.7, 1), 'p', .14, .08)
save(f, 'ba26h_18.png')
# বরিশাল ২১: সামান্তরিক ABCD, AB = v, AD = u, কর্ণ AC
f, ax = new(2.6, 1.6); A_ = np.array([0, 0]); B_ = np.array([2, 0]); D_ = np.array([.6, 1.2]); C_ = B_ + D_
for a_, b_ in [(A_, B_), (B_, C_), (C_, D_), (D_, A_), (A_, C_)]: seg(ax, a_, b_)
for a_, b_ in [(A_, B_), (A_, D_), (A_, C_)]: varrow(ax, a_, b_)
lab(ax, A_, 'A', -.12, -.05); lab(ax, B_, 'B', .1, -.12); lab(ax, C_, 'C', .12, .06); lab(ax, D_, 'D', -.08, .12)
lab(ax, (1, 0), 'v', 0, -.16); lab(ax, (.3, .6), 'u', -.16, 0)
save(f, 'ba26h_21.png')
# বরিশাল ২৩: ΔABC, তীর B→C, B→A, A→C
f, ax = new(2.4, 1.7); A_ = np.array([1.5, 1.4]); B_ = np.array([0, 0]); C_ = np.array([2.1, 0])
for a_, b_ in [(B_, A_), (B_, C_), (A_, C_)]: seg(ax, a_, b_); varrow(ax, a_, b_)
lab(ax, A_, 'A', 0, .13); lab(ax, B_, 'B', -.12, 0); lab(ax, C_, 'C', .12, 0)
save(f, 'ba26h_23.png')
# যশোর ২১: সামান্তরিক EFGH, কর্ণ EG
f, ax = new(2.6, 1.5); E_ = np.array([0, 0]); F_ = np.array([2, 0]); G_ = np.array([2.2, 1.1]); H_ = np.array([.2, 1.1])
for a_, b_ in [(E_, F_), (F_, G_), (G_, H_), (H_, E_), (E_, G_)]: seg(ax, a_, b_)
for a_, b_ in [(E_, F_), (F_, G_), (H_, G_), (E_, H_), (E_, G_)]: varrow(ax, a_, b_)
lab(ax, E_, 'E', -.12, -.05); lab(ax, F_, 'F', .12, -.08); lab(ax, G_, 'G', .12, .06); lab(ax, H_, 'H', -.1, .1)
save(f, 'je26h_21.png')
print('ba je ok')

# ===== সিলেট ও চট্টগ্রাম ২০২৬ উচ্চতর গণিত MCQ =====
# সিলেট ৪: ΔABC, তীর A→B, B→C, A→C
f, ax = new(2.2, 1.6); A_ = np.array([1.1, 1.3]); B_ = np.array([0, 0]); C_ = np.array([2.2, 0])
for a_, b_ in [(A_, B_), (B_, C_), (A_, C_)]: seg(ax, a_, b_); varrow(ax, a_, b_)
lab(ax, A_, 'A', 0, .13); lab(ax, B_, 'B', -.13, 0); lab(ax, C_, 'C', .13, 0)
save(f, 'sy26h_4.png')
# সিলেট ১৬: ΔPQR, M ও N যথাক্রমে PQ ও PR এর মধ্যবিন্দু, MN ∥ QR
f, ax = new(2.2, 1.8); P_ = np.array([1.1, 1.6]); Q_ = np.array([0, 0]); R_ = np.array([2.2, 0]); M_ = (P_ + Q_)/2; N_ = (P_ + R_)/2
for a_, b_ in [(P_, Q_), (Q_, R_), (P_, R_), (M_, N_)]: seg(ax, a_, b_)
varrow(ax, M_, N_); varrow(ax, Q_, R_)
for a_, b_, k in [(P_, M_, 1), (M_, Q_, 1), (P_, N_, 2), (N_, R_, 2)]:
    m = (a_ + b_)/2; d = (b_ - a_)/np.linalg.norm(b_ - a_); nrm = np.array([-d[1], d[0]])*.07
    for j in range(k): o = d*(j - (k - 1)/2)*.06; ax.plot([m[0] + o[0] - nrm[0], m[0] + o[0] + nrm[0]], [m[1] + o[1] - nrm[1], m[1] + o[1] + nrm[1]], color='k', lw=1)
lab(ax, P_, 'P', 0, .13); lab(ax, Q_, 'Q', -.13, 0); lab(ax, R_, 'R', .13, 0); lab(ax, M_, 'M', -.15, .03); lab(ax, N_, 'N', .15, .03)
save(f, 'sy26h_16.png')
# দিনাজপুর ৫: সামান্তরিক PQRS (P উপরে বামে, S উপরে ডানে, Q নিচে বামে, R নিচে ডানে); তীর P→S, Q→R, Q→P, R→S
f, ax = new(2.6, 1.6); P_ = np.array([.45, 1.2]); S_ = np.array([2.35, 1.2]); Q_ = np.array([0, 0]); R_ = np.array([1.9, 0])
for a_, b_ in [(P_, S_), (Q_, R_), (Q_, P_), (R_, S_)]: seg(ax, a_, b_); varrow(ax, a_, b_)
lab(ax, P_, 'P', -.05, .14); lab(ax, S_, 'S', .12, .1); lab(ax, Q_, 'Q', -.14, 0); lab(ax, R_, 'R', .1, -.12)
save(f, 'dn26h_5.png')
# ময়মনসিংহ উচ্চতর ২: অক্ষরেখা, C(3, 0) ও D(0, −4) বিন্দুগামী রেখা
f, ax = new(2.6, 2.6)
def _ar(a, b):
    a, b = np.array(a, float), np.array(b, float); seg(ax, a, b)
    for p_, q_ in ((a, b), (b, a)): ax.annotate('', xy=p_, xytext=p_ + (q_ - p_)/np.linalg.norm(q_ - p_)*.35, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=10))
_ar((-2.6, 0), (5.2, 0)); _ar((0, 2.6), (0, -5.6))
C_ = np.array([3., 0]); D_ = np.array([0., -4]); d = (C_ - D_)/5
_ar(D_ - d*1.6, C_ + d*1.9)
lab(ax, (5.55, 0), 'X', fs=10, it=False); lab(ax, (-3.0, 0), "X'", fs=10, it=False); lab(ax, (0, 2.95), 'Y', fs=10, it=False); lab(ax, (0, -5.95), "Y'", fs=10, it=False)
lab(ax, (-.4, .4), 'O', fs=10, it=False); lab(ax, C_, 'C(3, 0)', -1.35, .5, 10, False); lab(ax, D_, 'D(0, −4)', 1.75, -.1, 10, False)
ax.set_xlim(-3.3, 5.9); ax.set_ylim(-6.3, 3.3)
save(f, 'my26h_2.png')
# ময়মনসিংহ উচ্চতর ৬: সামান্তরিক PQRS (P নিচে বামে, Q নিচে ডানে, R উপরে ডানে, S উপরে বামে), কর্ণ PR ও QS, ছেদবিন্দু C
f, ax = new(2.6, 1.6); P_ = np.array([0, 0]); Q_ = np.array([2.0, 0]); R_ = np.array([2.25, 1.1]); S_ = np.array([.25, 1.1]); C_ = (P_ + R_)/2
for a_, b_ in [(P_, Q_), (S_, R_), (P_, S_), (Q_, R_), (P_, R_), (Q_, S_)]: seg(ax, a_, b_)
for a_, b_, t_ in [(P_, Q_, .55), (S_, R_, .55), (P_, S_, .55), (Q_, R_, .55), (P_, R_, .3), (Q_, S_, .3)]: varrow(ax, a_, b_, t_)
lab(ax, P_, 'P', -.13, 0); lab(ax, Q_, 'Q', .1, -.1); lab(ax, R_, 'R', .13, .02); lab(ax, S_, 'S', -.1, .1); lab(ax, C_, 'C', -.02, .17)
save(f, 'my26h_6.png')
# ===== যশোর ২০২৬ সাধারণ গণিত MCQ =====
# ৪–৫: বৃত্তস্থ চতুর্ভুজ ABCD, কেন্দ্র O; A তে 40°, C তে x, O তে (A এর দিকে) প্রবৃদ্ধ কোণ
f, ax = new(2.2, 2.2); circ(ax); A_, B_, C_, D_ = P(90), P(192), P(270), P(348)
for a_, b_ in [(A_, B_), (A_, D_), (B_, C_), (C_, D_), (O, B_), (O, D_)]: seg(ax, a_, b_)
arc(ax, A_, .2, 228, 312); lab(ax, A_, '40°', 0, -.33, 9, False); arc(ax, O, .14, 12, 168); arc(ax, C_, .17, 48, 132); lab(ax, C_, 'x', 0, .3, 10)
ax.plot(*O, 'ko', ms=2.5); lab(ax, O, 'O', 0, -.17, 10, False)
lab(ax, A_, 'A', 0, .13); lab(ax, B_, 'B', -.14, 0); lab(ax, C_, 'C', 0, -.14); lab(ax, D_, 'D', .14, -.02)
save(f, 'je26m_4.png')
# ৯: সমকোণী ত্রিভুজ ABC, ∠B = 90°, AC = 2, BC = 1
f, ax = new(1.8, 1.5); C_ = np.array([0, 0.]); B_ = np.array([1, 0.]); A_ = np.array([1, math.sqrt(3)])
for a_, b_ in [(A_, B_), (B_, C_), (C_, A_)]: seg(ax, a_, b_)
ax.plot([.88, .88, 1], [0, .12, .12], color='k', lw=.9)
lab(ax, A_, 'A', .08, .1); lab(ax, B_, 'B', .1, -.1); lab(ax, C_, 'C', -.1, -.05); lab(ax, (A_ + C_)/2, '2', -.12, .1, 10, False); lab(ax, (B_ + C_)/2, '1', 0, -.14, 10, False)
save(f, 'je26m_9.png')
# ১২: বৃত্তে ΔABC, কেন্দ্র O; A তে x, O তে (A এর দিকে) 4x
f, ax = new(2.0, 2.0); circ(ax); A_, B_, C_ = P(90), P(215), P(325)
for a_, b_ in [(A_, B_), (A_, C_), (O, B_), (O, C_)]: seg(ax, a_, b_)
arc(ax, A_, .2, 235, 305); lab(ax, A_, 'x', 0, -.34, 10); arc(ax, O, .15, -35, 215); lab(ax, O, '4x', 0, .3, 9)
ax.plot(*O, 'ko', ms=2.5); lab(ax, O, 'O', 0, -.15, 10, False)
lab(ax, A_, 'A', 0, .13); lab(ax, B_, 'B', -.14, -.04); lab(ax, C_, 'C', .14, -.04)
save(f, 'je26m_12.png')
# ১৯: সামান্তরিক PQRS (P নিচে বামে, Q উপরে বামে, R উপরে ডানে, S নিচে ডানে), P তে কোণচিহ্ন
f, ax = new(2.2, 1.3); P_, S_, Q_ = np.array([0, 0.]), np.array([1.7, 0.]), np.array([.65, 1.1]); R_ = S_ + Q_
for a_, b_ in [(P_, S_), (S_, R_), (R_, Q_), (Q_, P_)]: seg(ax, a_, b_)
arc(ax, P_, .17, 0, math.degrees(math.atan2(1.1, .65)))
lab(ax, P_, 'P', -.05, -.12); lab(ax, Q_, 'Q', -.05, .12); lab(ax, R_, 'R', .07, .1); lab(ax, S_, 'S', .07, -.12)
save(f, 'je26m_19.png')
# ৩০: কেন্দ্র O, P থেকে স্পর্শক PA ও PB, ∠APB = 65°
f, ax = new(2.6, 1.9); circ(ax); h = 65/2; Pp = np.array([1/math.sin(math.radians(h)), 0])
Bt = P(90 - h); At = P(-(90 - h))
for T_ in (At, Bt):
    seg(ax, O, T_); d = (T_ - Pp)/np.linalg.norm(T_ - Pp); E_ = T_ + d*1.35; seg(ax, Pp, E_)
    ax.annotate('', xy=E_, xytext=E_ - d*.25, arrowprops=dict(arrowstyle='-|>', lw=1, color='k', mutation_scale=10))
arc(ax, Pp, .25, 180 - h, 180 + h); lab(ax, Pp, '65°', -.48, 0, 8, False); arc(ax, O, .13, -(90 - h), 90 - h)
ax.plot(*O, 'ko', ms=2.5); lab(ax, O, 'O', -.15, 0, 10, False); lab(ax, Pp, 'P', .13, 0); lab(ax, Bt, 'B', .02, .14); lab(ax, At, 'A', .02, -.15)
save(f, 'je26m_30.png')
print('sy ct dn my h + je26m ok')
