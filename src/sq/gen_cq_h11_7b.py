# এইচএসসি উচ্চতর গণিত ১ম পত্র, অধ্যায় ৭: আরও ৭টি সৃজনশীল প্রশ্ন (b17–b23), cq_h11_7.json এর শেষে যোগ হয় (আগের ১৬টি অপরিবর্তিত)
# বিষয়: 3A সূত্র ও গুণফল, A + B + C = π অভেদ, সমীকরণের সাধারণ সমাধান, সাইন সূত্র ও ক্ষেত্রফল, রূপান্তর সূত্র, tan(θ/2) প্রতিস্থাপন। সব মান যাচাই করা।
import json, os, math
from sympy import Rational as R, sqrt, pi, sin, cos, tan, simplify, symbols, solveset, Interval, N, atan
x = symbols('x', real=True)
close = lambda a, b: abs(float(N(a - b, 30))) < 1e-12
d = math.radians
# ১৭
assert 3 * R(1, 3) - 4 * R(1, 3)**3 == R(23, 27)
for v in (0.2, 0.7, 1.1): assert abs(4 * math.sin(v) * math.sin(d(60) - v) * math.sin(d(60) + v) - math.sin(3 * v)) < 1e-12
assert abs(math.sin(d(10)) * math.sin(d(50)) * math.sin(d(70)) - 1 / 8) < 1e-12
# ১৮, ২৩
import random; rnd = random.Random(17)
for _ in range(6):
    A, B = rnd.uniform(.2, 1.3), rnd.uniform(.2, 1.3); C = math.pi - A - B
    assert abs(math.cos(A) + math.cos(B) + math.cos(C) - 1 - 4 * math.sin(A / 2) * math.sin(B / 2) * math.sin(C / 2)) < 1e-12
    assert abs(math.cos(A) + math.cos(B) - 2 * math.sin(C / 2) * math.cos((A - B) / 2)) < 1e-12
    t = lambda u: math.tan(u / 2); assert abs(t(A) * t(B) + t(B) * t(C) + t(C) * t(A) - 1) < 1e-12
assert close(tan(pi / 12), 2 - sqrt(3)) and simplify(1 / sqrt(3) + (2 - sqrt(3)) / sqrt(3) + (2 - sqrt(3)) - 1) == 0
# ১৯
assert sorted(solveset(cos(2 * x) + cos(x), x, Interval(0, 2 * pi)), key=float) == [pi / 3, pi, 5 * pi / 3]
# ২০
a = 2 * sqrt(2); b = a * sin(pi / 3) / sin(pi / 4); c = a * sin(5 * pi / 12) / sin(pi / 4)
assert simplify(b - 2 * sqrt(3)) == 0 and close(c, sqrt(6) + sqrt(2)) and close(sin(5 * pi / 12), (sqrt(6) + sqrt(2)) / 4)
assert close(R(1, 2) * a * b * sin(5 * pi / 12), 3 + sqrt(3)) and close(a / (2 * sin(pi / 4)), 2)
# ২১
assert abs(math.cos(d(20)) + math.cos(d(100)) + math.cos(d(140))) < 1e-12 and abs(math.tan(d(70)) - math.tan(d(20)) - 2 * math.tan(d(50))) < 1e-12
# ২২
t0 = R(1, 2); assert 2 * t0 / (1 + t0**2) == R(4, 5) and (1 - t0**2) / (1 + t0**2) == R(3, 5)
t1 = R(1, 3); assert 9 * t1**2 - 6 * t1 + 1 == 0 and 2 * t1 / (1 + t1**2) == R(3, 5) and (1 - t1**2) / (1 + t1**2) == R(4, 5)
assert 3 * R(3, 5) + 4 * R(4, 5) == 5 and close(tan(2 * atan(R(1, 3))), R(3, 4))

CQ = [
('মধ্যম', 'f(A) = sin 3A এবং sin A = 1/3',
 ['প্রদত্ত মানের জন্য f(A) এর মান নির্ণয় কর।', 'প্রমাণ কর যে, sin 3A = 3sin A − 4sin³A', 'প্রমাণ কর যে, 4sin A sin(60° − A) sin(60° + A) = sin 3A এবং এর সাহায্যে দেখাও যে, sin 10° sin 50° sin 70° = 1/8'],
"""ক) f(A) = sin 3A = 3sin A − 4sin³A = 3 × 1/3 − 4 × (1/3)³ = 1 − 4/27 = 23/27
খ) sin 3A = sin(2A + A) = sin 2A cos A + cos 2A sin A
= 2sin A cos A × cos A + (1 − 2sin²A) sin A
= 2sin A cos²A + sin A − 2sin³A
= 2sin A(1 − sin²A) + sin A − 2sin³A
= 2sin A − 2sin³A + sin A − 2sin³A = 3sin A − 4sin³A (প্রমাণিত)
গ) sin(60° − A) sin(60° + A) = sin²60° − sin²A   [sin(x − y) sin(x + y) = sin²x − sin²y]
= 3/4 − sin²A
∴ বামপক্ষ = 4sin A(3/4 − sin²A) = 3sin A − 4sin³A = sin 3A [খ থেকে] (প্রমাণিত)
এখন A = 10° বসিয়ে: 4sin 10° sin 50° sin 70° = sin 30° = 1/2
∴ sin 10° sin 50° sin 70° = 1/8 (দেখানো হলো)"""),
('মধ্যম', 'ABC একটি ত্রিভুজ, যেখানে A + B + C = π।',
 ['দেখাও যে, cos(A + B) = −cos C এবং sin{(A + B)/2} = cos(C/2)', 'প্রমাণ কর যে, cos A + cos B = 2sin(C/2) cos{(A − B)/2}', 'প্রমাণ কর যে, cos A + cos B + cos C = 1 + 4sin(A/2) sin(B/2) sin(C/2)'],
"""ক) A + B = π − C ⇒ cos(A + B) = cos(π − C) = −cos C
(A + B)/2 = π/2 − C/2 ⇒ sin{(A + B)/2} = sin(π/2 − C/2) = cos(C/2) (দেখানো হলো)
খ) cos A + cos B = 2cos{(A + B)/2} cos{(A − B)/2}
(A + B)/2 = π/2 − C/2 ⇒ cos{(A + B)/2} = sin(C/2)
∴ cos A + cos B = 2sin(C/2) cos{(A − B)/2} (প্রমাণিত)
গ) cos C = 1 − 2sin²(C/2)
বামপক্ষ = 2sin(C/2) cos{(A − B)/2} + 1 − 2sin²(C/2)   [খ থেকে]
= 1 + 2sin(C/2)[cos{(A − B)/2} − sin(C/2)]
= 1 + 2sin(C/2)[cos{(A − B)/2} − cos{(A + B)/2}]   [ক থেকে, sin(C/2) = cos{(A + B)/2}]
= 1 + 2sin(C/2) × 2sin(A/2) sin(B/2)   [cos x − cos y = 2sin{(x + y)/2} sin{(y − x)/2}]
= 1 + 4sin(A/2) sin(B/2) sin(C/2) = ডানপক্ষ (প্রমাণিত)"""),
('সহজ', 'cos 2θ + cos θ = 0 একটি ত্রিকোণমিতিক সমীকরণ।',
 ['cos 2θ কে cos θ এর মাধ্যমে প্রকাশ কর।', '0 ≤ θ ≤ 2π ব্যবধিতে সমীকরণটির সমাধান নির্ণয় কর।', 'সমীকরণটির সাধারণ সমাধান নির্ণয় কর।'],
"""ক) cos 2θ = cos²θ − sin²θ = cos²θ − (1 − cos²θ) = 2cos²θ − 1
খ) cos 2θ + cos θ = 0 ⇒ 2cos²θ − 1 + cos θ = 0 [ক থেকে]
⇒ 2cos²θ + cos θ − 1 = 0
⇒ 2cos²θ + 2cos θ − cos θ − 1 = 0
⇒ 2cos θ(cos θ + 1) − 1(cos θ + 1) = 0
⇒ (cos θ + 1)(2cos θ − 1) = 0
cos θ = 1/2 ⇒ θ = π/3 অথবা θ = 2π − π/3 = 5π/3
cos θ = −1 ⇒ θ = π
∴ θ = π/3, π, 5π/3
গ) cos θ = 1/2 = cos(π/3) ⇒ θ = 2nπ ± π/3
cos θ = −1 = cos π ⇒ θ = 2nπ ± π = (2n + 1)π
∴ সাধারণ সমাধান: θ = 2nπ ± π/3 অথবা θ = (2n + 1)π, যেখানে n ∈ ℤ"""),
('মধ্যম', 'ABC ত্রিভুজে A = 45°, B = 60° এবং a = 2√2 সেমি।',
 ['C কোণ এবং sin C এর মান নির্ণয় কর।', 'সাইন সূত্র প্রয়োগ করে b ও c বাহুর দৈর্ঘ্য নির্ণয় কর।', 'ত্রিভুজটির ক্ষেত্রফল ও পরিব্যাসার্ধ নির্ণয় কর।'],
"""ক) C = 180° − (45° + 60°) = 75°
sin 75° = sin(45° + 30°) = sin 45° cos 30° + cos 45° sin 30°
= (1/√2)(√3/2) + (1/√2)(1/2) = (√3 + 1)/(2√2) = (√6 + √2)/4
খ) সাইন সূত্র: a/sin A = b/sin B = c/sin C
a/sin A = 2√2/(1/√2) = 2√2 × √2 = 4
b = 4 sin B = 4 × √3/2 = 2√3 সেমি
c = 4 sin C = 4 × (√6 + √2)/4 = √6 + √2 সেমি
গ) ক্ষেত্রফল = ½ ab sin C = ½ × 2√2 × 2√3 × (√6 + √2)/4
= (2√6)(√6 + √2)/4 = (12 + 2√12)/4 = (12 + 4√3)/4 = 3 + √3 বর্গসেমি
পরিব্যাসার্ধ R: a/sin A = 2R ⇒ 2R = 4 ⇒ R = 2 সেমি"""),
('কঠিন', 'P = cos 20° + cos 100° + cos 140° এবং 70° = 50° + 20°',
 ['2sin A cos B কে দুটি অনুপাতের যোগফল রূপে প্রকাশ কর।', 'প্রমাণ কর যে, P = 0', 'প্রমাণ কর যে, tan 70° = tan 20° + 2tan 50°'],
"""ক) sin(A + B) = sin A cos B + cos A sin B এবং sin(A − B) = sin A cos B − cos A sin B
যোগ করে: 2sin A cos B = sin(A + B) + sin(A − B)
খ) cos 100° + cos 140° = 2cos{(100° + 140°)/2} cos{(140° − 100°)/2}
= 2cos 120° cos 20° = 2(−1/2) cos 20° = −cos 20°
∴ P = cos 20° − cos 20° = 0 (প্রমাণিত)
গ) tan 70° = tan(50° + 20°) = (tan 50° + tan 20°)/(1 − tan 50° tan 20°)
⇒ tan 70° − tan 70° tan 50° tan 20° = tan 50° + tan 20°
এখন, tan 70° tan 20° = tan(90° − 20°) tan 20° = cot 20° tan 20° = 1
⇒ tan 70° − tan 50° = tan 50° + tan 20°
∴ tan 70° = tan 20° + 2tan 50° (প্রমাণিত)"""),
('কঠিন', 'tan(θ/2) = t এবং 3sin θ + 4cos θ = 5, যেখানে 0 < θ < π।',
 ['দেখাও যে, sin θ = 2t/(1 + t²)', 'দেখাও যে, cos θ = (1 − t²)/(1 + t²) এবং t = 1/2 হলে sin θ ও cos θ এর মান নির্ণয় কর।', 't এর মান নির্ণয় করে প্রদত্ত সমীকরণ থেকে sin θ, cos θ ও tan θ এর মান নির্ণয় কর।'],
"""ক) sin θ = 2sin(θ/2) cos(θ/2) = 2sin(θ/2) cos(θ/2)/{sin²(θ/2) + cos²(θ/2)}
লব ও হরকে cos²(θ/2) দিয়ে ভাগ করে: sin θ = 2tan(θ/2)/{1 + tan²(θ/2)} = 2t/(1 + t²) (দেখানো হলো)
খ) cos θ = {cos²(θ/2) − sin²(θ/2)}/{cos²(θ/2) + sin²(θ/2)}
লব ও হরকে cos²(θ/2) দিয়ে ভাগ করে: cos θ = (1 − t²)/(1 + t²) (দেখানো হলো)
t = 1/2 হলে: sin θ = (2 × 1/2)/(1 + 1/4) = 1/(5/4) = 4/5
cos θ = (1 − 1/4)/(1 + 1/4) = (3/4)/(5/4) = 3/5
গ) ক ও খ বসিয়ে: 3 × 2t/(1 + t²) + 4(1 − t²)/(1 + t²) = 5
⇒ 6t + 4 − 4t² = 5 + 5t²
⇒ 9t² − 6t + 1 = 0 ⇒ (3t − 1)² = 0 ⇒ t = 1/3
0 < θ < π ⇒ 0 < θ/2 < π/2 ⇒ t > 0, তাই t = 1/3 গ্রহণযোগ্য।
sin θ = (2/3)/(1 + 1/9) = (2/3)/(10/9) = 3/5
cos θ = (1 − 1/9)/(1 + 1/9) = (8/9)/(10/9) = 4/5
tan θ = (3/5)/(4/5) = 3/4
যাচাই: 3 × 3/5 + 4 × 4/5 = 9/5 + 16/5 = 25/5 = 5"""),
('কঠিন', 'ABC একটি ত্রিভুজ, যেখানে A + B + C = π।',
 ['দেখাও যে, tan{(A + B)/2} = cot(C/2)', 'প্রমাণ কর যে, tan(A/2) tan(B/2) + tan(B/2) tan(C/2) + tan(C/2) tan(A/2) = 1', 'A = π/2 এবং B = π/3 হলে tan 15° এর মান নির্ণয় কর এবং (খ) এর অভেদটি যাচাই কর।'],
"""ক) A + B = π − C ⇒ (A + B)/2 = π/2 − C/2
∴ tan{(A + B)/2} = tan(π/2 − C/2) = cot(C/2) (দেখানো হলো)
খ) ক থেকে, {tan(A/2) + tan(B/2)}/{1 − tan(A/2) tan(B/2)} = 1/tan(C/2)
⇒ tan(C/2){tan(A/2) + tan(B/2)} = 1 − tan(A/2) tan(B/2)
⇒ tan(A/2) tan(C/2) + tan(B/2) tan(C/2) + tan(A/2) tan(B/2) = 1 (প্রমাণিত)
গ) A = 90°, B = 60° ⇒ C = 30°; A/2 = 45°, B/2 = 30°, C/2 = 15°
tan 15° = tan(45° − 30°) = (1 − 1/√3)/(1 + 1/√3) = (√3 − 1)/(√3 + 1)
= (√3 − 1)²/(3 − 1) = (4 − 2√3)/2 = 2 − √3
যাচাই: tan 45° tan 30° + tan 30° tan 15° + tan 15° tan 45°
= 1/√3 + (2 − √3)/√3 + (2 − √3)
= (1 + 2 − √3)/√3 + 2 − √3 = (3 − √3)/√3 + 2 − √3
= √3 − 1 + 2 − √3 = 1
∴ অভেদটি যাচাই করা হলো।"""),
]
here = os.path.dirname(os.path.abspath(__file__)); fn = os.path.join(here, 'cq_h11_7.json')
items = json.load(open(fn, encoding='utf-8'))
assert [x['n'] for x in items[:16]] == [f'b{i}' for i in range(1, 17)]
items = items[:16]   # আবার চালালেও আগের ১৬টি ঠিক থাকে, নতুনগুলো একবারই যোগ হয়
for i, (lv, st, p_, a_) in enumerate(CQ):
    assert len(p_) == 3 and a_.count('ক)') == 1 and a_.count('খ)') == 1 and a_.count('গ)') == 1 and a_.index('ক)') < a_.index('খ)') < a_.index('গ)'), i
    items.append({'n': f'b{17+i}', 'ex': 'সমন্বিত', 'stem': st, 'p': p_, 'a': a_, 'lv': lv})
assert len(items) == 23
json.dump(items, open(fn, 'w'), ensure_ascii=False, indent=1)
print('cq_h11_7', len(items))
