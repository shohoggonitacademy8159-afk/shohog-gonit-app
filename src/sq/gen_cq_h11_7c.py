# এইচএসসি উচ্চতর গণিত ১ম পত্র, অধ্যায় ৭ (সংযুক্ত কোণের ত্রিকোণমিতিক অনুপাত): আরও ৯টি সৃজনশীল প্রশ্ন (b24–b32), cq_h11_7.json এর শেষে যোগ হয় (আগের ২৩টি অপরিবর্তিত)
import json, os, math, random
from sympy import sqrt, pi, sin, cos, tan, cot, sec, symbols, simplify, solveset, Interval, N, Rational as R
x = symbols('x', real=True); th = symbols('theta')
close = lambda a, b: abs(float(N(a - b, 30))) < 1e-12
d = math.radians
# ২৪
assert close(sin(750 * pi / 180), R(1, 2)) and close(cos(-1290 * pi / 180), -sqrt(3) / 2) and close(tan(-1665 * pi / 180), -1)
assert close(sin(780 * pi / 180) * sin(480 * pi / 180) + cos(120 * pi / 180) * sin(150 * pi / 180), R(1, 2))
# ২৫
E = sin(pi - th) * cos(pi / 2 + th) * tan(3 * pi / 2 - th) / (cos(pi + th) * sin(2 * pi - th) * cot(pi / 2 + th))
for v in (0.3, 1.1, 2.0): assert abs(float(E.subs(th, v)) - 1 / math.tan(v)) < 1e-12
assert abs(math.prod(math.tan(d(k)) for k in range(1, 90)) - 1) < 1e-9
# ২৬
assert abs(math.tan(d(5)) * math.tan(d(25)) * math.tan(d(45)) * math.tan(d(65)) * math.tan(d(85)) - 1) < 1e-12
assert abs(sum(math.sin(d(k))**2 for k in range(5, 91, 5)) - 9.5) < 1e-12 and abs(sum(math.cos(d(k)) for k in range(1, 180))) < 1e-9
# ২৭
t = 4 * pi / 3; assert close(sin(t), -sqrt(3) / 2) and close(tan(t), sqrt(3))
assert close((sin(t) + tan(t)) / (cot(t) + cos(t)), 6 + 3 * sqrt(3))
assert sorted(solveset(sec(x) + 2, x, Interval(0, 2 * pi)), key=float) == [2 * pi / 3, 4 * pi / 3]
# ২৮
assert close(sin(5 * pi / 12), (sqrt(6) + sqrt(2)) / 4) and close(sin(pi * R(105, 360))**2 - sin(pi / 8)**2, (sqrt(6) + sqrt(2)) / 8)
# ২৯
assert close(tan(5 * pi / 12), 2 + sqrt(3)) and abs(math.tan(d(50)) - math.tan(d(40)) - 2 * math.tan(d(10))) < 1e-12
for v in (0.1, 0.25, 0.4): assert abs(math.tan(3 * v) - math.tan(2 * v) - math.tan(v) - math.tan(3 * v) * math.tan(2 * v) * math.tan(v)) < 1e-9
# ৩০
c = R(7, 25); s = -R(24, 25); T = math.acos(7 / 25); T = 2 * math.pi - T
assert abs(math.sin(T) - float(s)) < 1e-12 and abs(math.sin(T / 2) - 0.6) < 1e-12 and abs(math.cos(T / 2) + 0.8) < 1e-12
assert 2 * s * c == R(-336, 625) and c**2 - s**2 == R(-527, 625) and 3 * s - 4 * s**3 == R(10296, 15625) and abs(math.sin(3 * T) - 10296 / 15625) < 1e-12
# ৩১
rnd = random.Random(31)
for _ in range(6):
    A, B = rnd.uniform(.2, 1.3), rnd.uniform(.2, 1.3); C = math.pi - A - B
    assert abs(math.tan(A) + math.tan(B) + math.tan(C) - math.tan(A) * math.tan(B) * math.tan(C)) < 1e-9
    assert abs(math.sin(2 * A) + math.sin(2 * B) + math.sin(2 * C) - 4 * math.sin(A) * math.sin(B) * math.sin(C)) < 1e-12
# ৩২
f = 2 * sin(x)**2 + sqrt(3) * cos(x) + 1
assert close(f.subs(x, pi / 6), 3) and sorted(solveset(f, x, Interval(0, 2 * pi)), key=float) == [5 * pi / 6, 7 * pi / 6]

CQ = [
('সহজ', 'A = sin 750°, B = cos(−1290°) এবং C = tan(−1665°)',
 ['A এর মান নির্ণয় কর।', 'B ও C এর মান নির্ণয় কর।', 'প্রমাণ কর যে, sin 780° sin 480° + cos 120° sin 150° = 1/2'],
"""ক) A = sin 750° = sin(2 × 360° + 30°) = sin 30° = 1/2
খ) B = cos(−1290°) = cos 1290°   [cos(−θ) = cos θ]
= cos(3 × 360° + 210°) = cos 210° = cos(180° + 30°) = −cos 30° = −√3/2
C = tan(−1665°) = −tan 1665°   [tan(−θ) = −tan θ]
= −tan(9 × 180° + 45°) = −tan 45° = −1
গ) sin 780° = sin(2 × 360° + 60°) = sin 60° = √3/2
sin 480° = sin(360° + 120°) = sin 120° = sin(180° − 60°) = sin 60° = √3/2
cos 120° = cos(180° − 60°) = −cos 60° = −1/2
sin 150° = sin(180° − 30°) = sin 30° = 1/2
বামপক্ষ = (√3/2)(√3/2) + (−1/2)(1/2) = 3/4 − 1/4 = 1/2 = ডানপক্ষ (প্রমাণিত)"""),
('সহজ', 'E = {sin(π − θ) cos(π/2 + θ) tan(3π/2 − θ)} / {cos(π + θ) sin(2π − θ) cot(π/2 + θ)}',
 ['cos(π/2 + θ), tan(3π/2 − θ) ও cot(π/2 + θ) কে θ এর অনুপাতে প্রকাশ কর।', 'E এর সরলতম মান নির্ণয় কর।', 'প্রমাণ কর যে, tan 1° tan 2° tan 3° … tan 89° = 1'],
"""ক) cos(π/2 + θ) = −sin θ   [π/2 এর বিজোড় গুণিতক, তাই sin; দ্বিতীয় চতুর্ভাগে cos ঋণাত্মক]
tan(3π/2 − θ) = cot θ   [তৃতীয় চতুর্ভাগে tan ধনাত্মক]
cot(π/2 + θ) = −tan θ   [দ্বিতীয় চতুর্ভাগে cot ঋণাত্মক]
খ) sin(π − θ) = sin θ, cos(π + θ) = −cos θ, sin(2π − θ) = −sin θ
লব = sin θ × (−sin θ) × cot θ = −sin²θ × (cos θ/sin θ) = −sin θ cos θ
হর = (−cos θ) × (−sin θ) × (−tan θ) = −sin θ cos θ × (sin θ/cos θ) = −sin²θ
∴ E = (−sin θ cos θ)/(−sin²θ) = cos θ/sin θ = cot θ
গ) tan(90° − θ) = cot θ ⇒ tan θ tan(90° − θ) = tan θ cot θ = 1
বামপক্ষে জোড়া মিলাই: (tan 1° tan 89°)(tan 2° tan 88°) … (tan 44° tan 46°) × tan 45°
= 1 × 1 × … × 1 × 1 = 1 = ডানপক্ষ (প্রমাণিত)"""),
('মধ্যম', 'S₁ = sin²5° + sin²10° + sin²15° + … + sin²90° এবং S₂ = tan 5° tan 25° tan 45° tan 65° tan 85°',
 ['S₂ এর মান নির্ণয় কর।', 'S₁ এর মান নির্ণয় কর।', 'প্রমাণ কর যে, cos 1° + cos 2° + cos 3° + … + cos 179° = 0'],
"""ক) tan 85° = tan(90° − 5°) = cot 5°, tan 65° = tan(90° − 25°) = cot 25°
S₂ = (tan 5° cot 5°)(tan 25° cot 25°) tan 45° = 1 × 1 × 1 = 1
খ) sin(90° − θ) = cos θ ⇒ sin²θ + sin²(90° − θ) = sin²θ + cos²θ = 1
S₁ এ মোট 18টি পদ। জোড়া: (5°, 85°), (10°, 80°), (15°, 75°), (20°, 70°), (25°, 65°), (30°, 60°), (35°, 55°), (40°, 50°) ⇒ 8টি জোড়া, প্রতিটির মান 1
বাকি থাকে sin²45° = 1/2 এবং sin²90° = 1
∴ S₁ = 8 + 1/2 + 1 = 19/2
গ) cos(180° − θ) = −cos θ ⇒ cos θ + cos(180° − θ) = 0
জোড়া: (1°, 179°), (2°, 178°), …, (89°, 91°) — প্রতিটির যোগফল 0
বাকি থাকে cos 90° = 0
∴ বামপক্ষ = 0 + 0 + … + 0 + 0 = 0 (প্রমাণিত)"""),
('সহজ', 'sec θ = −2, যেখানে θ তৃতীয় চতুর্ভাগে অবস্থিত।',
 ['sin θ ও tan θ এর মান নির্ণয় কর।', '(sin θ + tan θ)/(cot θ + cos θ) এর মান নির্ণয় কর।', '0 ≤ θ ≤ 2π ব্যবধিতে sec θ = −2 সমীকরণের সমাধান এবং সাধারণ সমাধান নির্ণয় কর।'],
"""ক) cos θ = 1/sec θ = −1/2
তৃতীয় চতুর্ভাগে sin ঋণাত্মক: sin θ = −√(1 − 1/4) = −√3/2
tan θ = sin θ/cos θ = (−√3/2)/(−1/2) = √3
খ) cot θ = 1/√3
লব = −√3/2 + √3 = √3/2
হর = 1/√3 − 1/2 = (2 − √3)/(2√3)
মান = (√3/2) × 2√3/(2 − √3) = 3/(2 − √3) = 3(2 + √3)/{(2 − √3)(2 + √3)} = 3(2 + √3)/1 = 6 + 3√3
গ) sec θ = −2 ⇒ cos θ = −1/2 = cos(π − π/3) = cos(2π/3)
0 ≤ θ ≤ 2π এ: θ = 2π/3 [দ্বিতীয় চতুর্ভাগে] এবং θ = π + π/3 = 4π/3 [তৃতীয় চতুর্ভাগে]
সাধারণ সমাধান: cos θ = cos α ⇒ θ = 2nπ ± α ⇒ θ = 2nπ ± 2π/3, n ∈ ℤ"""),
('মধ্যম', 'sin(A + B) এবং sin(A − B) দুটি যৌগিক কোণের অনুপাত।',
 ['sin 75° এর মান নির্ণয় কর।', 'প্রমাণ কর যে, sin(A + B) sin(A − B) = sin²A − sin²B', 'খ এর সাহায্যে sin²52½° − sin²22½° এর মান নির্ণয় কর।'],
"""ক) sin 75° = sin(45° + 30°) = sin 45° cos 30° + cos 45° sin 30°
= (1/√2)(√3/2) + (1/√2)(1/2) = (√3 + 1)/(2√2) = (√6 + √2)/4
খ) বামপক্ষ = (sin A cos B + cos A sin B)(sin A cos B − cos A sin B)
= sin²A cos²B − cos²A sin²B
= sin²A(1 − sin²B) − (1 − sin²A) sin²B
= sin²A − sin²A sin²B − sin²B + sin²A sin²B = sin²A − sin²B (প্রমাণিত)
গ) A = 52½°, B = 22½° ধরলে A + B = 75°, A − B = 30°
sin²52½° − sin²22½° = sin 75° sin 30° = (√6 + √2)/4 × 1/2 = (√6 + √2)/8"""),
('মধ্যম', '3A = 2A + A একটি কোণের সম্পর্ক।',
 ['tan 75° এর মান নির্ণয় কর।', 'প্রমাণ কর যে, tan 3A − tan 2A − tan A = tan 3A tan 2A tan A', 'প্রমাণ কর যে, tan 50° = tan 40° + 2tan 10°'],
"""ক) tan 75° = tan(45° + 30°) = (tan 45° + tan 30°)/(1 − tan 45° tan 30°)
= (1 + 1/√3)/(1 − 1/√3) = (√3 + 1)/(√3 − 1) = (√3 + 1)²/2 = (4 + 2√3)/2 = 2 + √3
খ) tan 3A = tan(2A + A) = (tan 2A + tan A)/(1 − tan 2A tan A)
⇒ tan 3A − tan 3A tan 2A tan A = tan 2A + tan A
⇒ tan 3A − tan 2A − tan A = tan 3A tan 2A tan A (প্রমাণিত)
গ) tan 10° = tan(50° − 40°) = (tan 50° − tan 40°)/(1 + tan 50° tan 40°)
কিন্তু tan 40° = tan(90° − 50°) = cot 50° ⇒ tan 50° tan 40° = 1
∴ tan 10° = (tan 50° − tan 40°)/2 ⇒ tan 50° = tan 40° + 2tan 10° (প্রমাণিত)"""),
('কঠিন', 'cos θ = 7/25, যেখানে 3π/2 < θ < 2π।',
 ['sin θ ও tan θ এর মান নির্ণয় কর।', 'sin(θ/2), cos(θ/2) ও tan(θ/2) এর মান নির্ণয় কর।', 'sin 2θ, cos 2θ ও sin 3θ এর মান নির্ণয় কর।'],
"""ক) θ চতুর্থ চতুর্ভাগে, তাই sin θ ঋণাত্মক।
sin θ = −√(1 − 49/625) = −√(576/625) = −24/25
tan θ = (−24/25)/(7/25) = −24/7
খ) 3π/2 < θ < 2π ⇒ 3π/4 < θ/2 < π, অর্থাৎ θ/2 দ্বিতীয় চতুর্ভাগে: sin ধনাত্মক, cos ঋণাত্মক।
sin(θ/2) = √{(1 − cos θ)/2} = √{(1 − 7/25)/2} = √(9/25) = 3/5
cos(θ/2) = −√{(1 + cos θ)/2} = −√{(1 + 7/25)/2} = −√(16/25) = −4/5
tan(θ/2) = (3/5)/(−4/5) = −3/4
(যাচাই: tan θ = 2tan(θ/2)/{1 − tan²(θ/2)} = (−3/2)/(7/16) = −24/7)
গ) sin 2θ = 2sin θ cos θ = 2 × (−24/25) × (7/25) = −336/625
cos 2θ = cos²θ − sin²θ = 49/625 − 576/625 = −527/625
sin 3θ = 3sin θ − 4sin³θ = 3(−24/25) − 4(−24/25)³
= −72/25 + 4 × 13824/15625 = −45000/15625 + 55296/15625 = 10296/15625"""),
('কঠিন', 'ABC একটি ত্রিভুজ, যেখানে A + B + C = π।',
 ['প্রমাণ কর যে, tan(A + B) = −tan C', 'প্রমাণ কর যে, tan A + tan B + tan C = tan A tan B tan C', 'প্রমাণ কর যে, sin 2A + sin 2B + sin 2C = 4sin A sin B sin C'],
"""ক) A + B = π − C ⇒ tan(A + B) = tan(π − C) = −tan C (প্রমাণিত)
খ) (tan A + tan B)/(1 − tan A tan B) = −tan C   [ক থেকে]
⇒ tan A + tan B = −tan C + tan A tan B tan C
⇒ tan A + tan B + tan C = tan A tan B tan C (প্রমাণিত)
গ) sin 2A + sin 2B = 2sin(A + B) cos(A − B) = 2sin C cos(A − B)   [sin(A + B) = sin(π − C) = sin C]
sin 2C = 2sin C cos C = −2sin C cos(A + B)   [cos C = cos{π − (A + B)} = −cos(A + B)]
বামপক্ষ = 2sin C {cos(A − B) − cos(A + B)}
= 2sin C × 2sin A sin B   [cos(A − B) − cos(A + B) = 2sin A sin B]
= 4sin A sin B sin C = ডানপক্ষ (প্রমাণিত)"""),
('মধ্যম', 'f(x) = 2sin²x + √3 cos x + 1',
 ['f(π/6) এর মান নির্ণয় কর।', 'f(x) = 0 সমীকরণের সাধারণ সমাধান নির্ণয় কর।', '0 ≤ x ≤ 2π ব্যবধিতে f(x) = 0 এর সমাধানগুলো নির্ণয় কর এবং সমাধানগুলোর যোগফল বের কর।'],
"""ক) f(π/6) = 2 × (1/2)² + √3 × (√3/2) + 1 = 1/2 + 3/2 + 1 = 3
খ) 2(1 − cos²x) + √3 cos x + 1 = 0 ⇒ −2cos²x + √3 cos x + 3 = 0 ⇒ 2cos²x − √3 cos x − 3 = 0
cos x = {√3 ± √(3 + 24)}/4 = (√3 ± 3√3)/4 ⇒ cos x = √3 অথবা cos x = −√3/2
cos x = √3 > 1 সম্ভব নয়।
cos x = −√3/2 = cos(5π/6) ⇒ x = 2nπ ± 5π/6, n ∈ ℤ
গ) n = 0: x = 5π/6; n = 1: x = 2π − 5π/6 = 7π/6 (অন্যগুলো ব্যবধির বাইরে)
∴ সমাধান x = 5π/6, 7π/6
যোগফল = 5π/6 + 7π/6 = 12π/6 = 2π"""),
]
here = os.path.dirname(os.path.abspath(__file__)); fn = os.path.join(here, 'cq_h11_7.json')
items = json.load(open(fn, encoding='utf-8'))
assert [x['n'] for x in items[:23]] == [f'b{i}' for i in range(1, 24)]
items = items[:23]
for i, (lv, st, p_, a_) in enumerate(CQ):
    assert len(p_) == 3 and a_.count('ক)') == 1 and a_.count('খ)') == 1 and a_.count('গ)') == 1, i
    items.append({'n': f'b{24+i}', 'ex': 'সমন্বিত', 'stem': st, 'p': p_, 'a': a_, 'lv': lv})
assert len(items) == 32
json.dump(items, open(fn, 'w'), ensure_ascii=False, indent=1)
print('cq_h11_7', len(items))
