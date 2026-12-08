# ৮ম শ্রেণি গণিত অধ্যায় ১ (প্যাটার্ন) — সৃজনশীলের চিত্র → www/qimg/c8_1_*.png
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'www', 'qimg') + '/'
def new(w, h):
    f, ax = plt.subplots(figsize=(w, h), dpi=130); ax.set_aspect('equal'); ax.axis('off'); return f, ax
def stick(ax, a, b): ax.plot([a[0], b[0]], [a[1], b[1]], color='#7c2d12', lw=3.2, solid_capstyle='round'); ax.plot(*b, 'o', color='#dc2626', ms=3.2)
def cap(ax, x, y, t): ax.text(x, y, t, ha='center', va='top', fontsize=11, family='serif')
def save(f, n): f.savefig(OUT + n, bbox_inches='tight', pad_inches=.06, facecolor='white'); plt.close(f)
# ১: কাঠির বর্গ সারি (১, ২, ৩টি বর্গ)
f, ax = new(5.2, 1.4); x0 = 0
for k in (1, 2, 3):
    for i in range(k + 1): stick(ax, (x0 + i, 0), (x0 + i, 1))
    for i in range(k): stick(ax, (x0 + i, 0), (x0 + i + 1, 0)); stick(ax, (x0 + i, 1), (x0 + i + 1, 1))
    cap(ax, x0 + k/2, -.2, f'({k})'); x0 += k + 1.2
save(f, 'c8_1_q1.png')
# ২: কাঠির ত্রিভুজ সারি (১, ২, ৩টি ত্রিভুজ, পাশাপাশি উল্টো-সোজা)
f, ax = new(5.2, 1.4); x0 = 0; h = .87
for k in (1, 2, 3):
    pts = [(x0 + i*.5, 0 if i % 2 == 0 else h) for i in range(k + 2)]
    for i in range(k + 1): stick(ax, pts[i], pts[i + 1])
    for i in range(0, k + 2, 2):
        if i + 2 < k + 2: stick(ax, pts[i], pts[i + 2])
    for i in range(1, k + 2, 2):
        if i + 2 < k + 2: stick(ax, pts[i], pts[i + 2])
    cap(ax, x0 + (k + 1)*.25, -.2, f'({k})'); x0 += (k + 1)*.5 + 1
save(f, 'c8_1_q2.png')
# ৩: বর্গাকার বিন্দু (১, ৪, ৯, ১৬)
f, ax = new(5.0, 1.6); x0 = 0
for k in (1, 2, 3, 4):
    for i in range(k):
        for j in range(k): ax.plot(x0 + i*.35, j*.35, 'o', color='#1d4ed8', ms=6)
    cap(ax, x0 + (k - 1)*.175, -.25, f'({k})'); x0 += k*.35 + .6
save(f, 'c8_1_q3.png')
# ৪: ত্রিভুজাকার বিন্দু (১, ৩, ৬, ১০)
f, ax = new(5.0, 1.6); x0 = 0
for k in (1, 2, 3, 4):
    for r in range(k):
        for c in range(r + 1): ax.plot(x0 + (c - r/2)*.38 + (k - 1)*.19, (k - 1 - r)*.33, 'o', color='#047857', ms=6)
    cap(ax, x0 + (k - 1)*.19, -.25, f'({k})'); x0 += k*.38 + .55
save(f, 'c8_1_q4.png')
# ৫: কাঠির ঘর (বর্গ + ত্রিভুজ ছাদ), ১, ২, ৩টি ঘর
f, ax = new(5.4, 1.7); x0 = 0
for k in (1, 2, 3):
    for i in range(k + 1): stick(ax, (x0 + i, 0), (x0 + i, 1))
    for i in range(k):
        stick(ax, (x0 + i, 0), (x0 + i + 1, 0)); stick(ax, (x0 + i, 1), (x0 + i + .5, 1.7)); stick(ax, (x0 + i + .5, 1.7), (x0 + i + 1, 1))
    cap(ax, x0 + k/2, -.2, f'({k})'); x0 += k + 1.2
save(f, 'c8_1_q5.png')
# ৬: কাঠির ষড়ভুজ শিকল (১, ২, ৩টি ষড়ভুজ)
f, ax = new(5.6, 1.5); x0 = 0; ang = np.radians(np.arange(0, 360, 60) + 30); w = np.sqrt(3)
for k in (1, 2, 3):
    for i in range(k):
        c = np.array([x0 + i*w, 0]); V = [c + np.array([np.cos(a), np.sin(a)]) for a in ang]
        for j in range(6):
            if i > 0 and j == 2: continue
            stick(ax, V[j], V[(j + 1) % 6])
    cap(ax, x0 + (k - 1)*w/2, -1.2, f'({k})'); x0 += k*w + 1.0
save(f, 'c8_1_q6.png')
# ৭: বর্গের চারধারে বিন্দু (প্রতি বাহুতে ২, ৩, ৪, ৫টি)
f, ax = new(5.0, 1.6); x0 = 0
for k in (2, 3, 4, 5):
    s = (k - 1)*.32
    for i in range(k):
        for j in range(k):
            if i in (0, k - 1) or j in (0, k - 1): ax.plot(x0 + i*.32, j*.32, 'o', color='#7c3aed', ms=6)
    ax.plot([x0, x0 + s, x0 + s, x0, x0], [0, 0, s, s, 0], color='#c4b5fd', lw=.8, zorder=0)
    cap(ax, x0 + s/2, -.22, f'({k - 1})'); x0 += s + .6
save(f, 'c8_1_q7.png')
print('c8_1 figs ok')
