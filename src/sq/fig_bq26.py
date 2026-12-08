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
