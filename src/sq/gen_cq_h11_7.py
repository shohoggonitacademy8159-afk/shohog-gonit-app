# এইচএসসি উচ্চতর গণিত ১ম পত্র, অধ্যায় ৭ (সংযুক্ত কোণের ত্রিকোণমিতিক অনুপাত): বোর্ড মানের সমন্বিত সৃজনশীল প্রশ্ন ১৬টি, পূর্ণ সমাধানসহ → cq_h11_7.json
# এনসিটিবি কাঠামো: উদ্দীপক + ক (২, জ্ঞান ও অনুধাবন) + খ (৪, প্রয়োগ) + গ (৪, উচ্চতর দক্ষতা)।
# বিষয় (৭.A–৭.G): সংযুক্ত কোণ, যৌগিক কোণ, গুণিতক ও উপগুণিতক কোণ, রূপান্তর সূত্র (যোগ ⇄ গুণ), A + B + C = π শর্তযুক্ত অভেদ,
# ত্রিভুজের সাইন/কোসাইন সূত্র ও ক্ষেত্রফল, ত্রিকোণমিতিক সমীকরণ (নির্দিষ্ট ব্যবধিতে ও সাধারণ সমাধান)।
# সব অভেদ এলোমেলো কোণে সংখ্যায় এবং সব মান/সমাধান sympy দিয়ে যাচাই করা।
import json, os, random
from sympy import (sin, cos, tan, cot, pi, sqrt, Rational as R, simplify, nsimplify, rad, symbols, solveset, Interval, S as SS, N, acos)
x = symbols('x', real=True)
deg = lambda d: d * pi / 180
close = lambda a, b: abs(float(N(a - b, 30))) < 1e-12
rnd = random.Random(7)
def tri():   # এলোমেলো ত্রিভুজের কোণ A + B + C = π
    a, b = rnd.uniform(.2, 1.3), rnd.uniform(.2, 1.3); return a, b, float(pi) - a - b
import math
def sol(expr, lo, hi):   # ব্যবধিতে সমাধান
    return sorted(solveset(expr, x, Interval(lo, hi)), key=lambda v: float(v))

# ১
sA, cA, cB, sB = R(3, 5), R(4, 5), R(5, 13), R(12, 13)
assert 1 - 2 * sA**2 == R(7, 25) and sA * cB + cA * sB == R(63, 65) and cA * cB + sA * sB == R(56, 65) and cA * cB - sA * sB == R(-16, 65)
# ২
ta, tb = R(1, 7), R(1, 3); t2b = 2 * tb / (1 - tb**2); assert t2b == R(3, 4)
assert (1 - ta**2) / (1 + ta**2) == R(24, 25) == 2 * t2b / (1 + t2b**2) and (ta + t2b) / (1 - ta * t2b) == 1
assert close(math.atan(1 / 7) + 2 * math.atan(1 / 3), math.pi / 4)
# ৩, ১৪
for _ in range(5):
    A, B, Cc = tri(); s, c, t = math.sin, math.cos, math.tan
    assert abs(s(B + Cc) - s(A)) < 1e-12
    assert abs(s(2 * A) + s(2 * B) + s(2 * Cc) - 4 * s(A) * s(B) * s(Cc)) < 1e-12
    assert abs(c(A)**2 + c(B)**2 + c(Cc)**2 + 2 * c(A) * c(B) * c(Cc) - 1) < 1e-12
    assert abs(t(A + B) + t(Cc)) < 1e-9 and abs(t(A) + t(B) + t(Cc) - t(A) * t(B) * t(Cc)) < 1e-9
    assert abs(s(A) + s(B) + s(Cc) - 4 * c(A / 2) * c(B / 2) * c(Cc / 2)) < 1e-12
# ৪
assert close(cos(deg(20)) * cos(deg(40)) * cos(deg(80)), R(1, 8)) and close(sin(deg(20)) * sin(deg(40)) * sin(deg(80)), sqrt(3) / 8)
assert close(tan(deg(20)) * tan(deg(40)) * tan(deg(80)), sqrt(3)) and close(2 * sin(deg(40)) * cos(deg(20)), sin(deg(60)) + sin(deg(20)))
# ৫
f5 = 2 * cos(x)**2 + 3 * sin(x) - 3; assert simplify(f5.subs(x, pi / 6)) == 0 and sol(f5, 0, 2 * pi) == [pi / 6, pi / 2, 5 * pi / 6]
assert sol(sin(x) + cos(x) - 1, -2 * pi, 4 * pi) == [-2 * pi, -3 * pi / 2, 0, pi / 2, 2 * pi, 5 * pi / 2, 4 * pi]
# ৬
a, b, c = 7, 8, 13; assert R(a*a + b*b - c*c, 2*a*b) == R(-1, 2)
assert close(R(1, 2) * a * b * sin(deg(120)), 14 * sqrt(3)) and close(c / (2 * sin(deg(120))), 13 * sqrt(3) / 3)
cA6, cB6 = R(b*b + c*c - a*a, 2*b*c), R(a*a + c*c - b*b, 2*a*c); assert (cA6, cB6) == (R(23, 26), R(11, 13)) and a * cB6 + b * cA6 == c
assert close(a * sin(deg(120)) / c, 7 * sqrt(3) / 26)
# ৭
assert close(sin(deg(-330)), R(1, 2)) and close(sin(deg(420)) * cos(deg(390)) + cos(deg(-660)) * sin(deg(-330)), 1)
assert simplify(tan(pi / 4 + x) * tan(3 * pi / 4 + x) + 1) == 0 or close((tan(pi / 4 + x) * tan(3 * pi / 4 + x)).subs(x, R(1, 3)), -1)
assert close(sum(sin(k * pi / 8)**2 for k in (1, 3, 5, 7)), 2)
# ৮
cA8 = R(9, 41); sA8 = sqrt(1 - cA8**2); assert sA8 == R(40, 41) and (1 - cA8) / 2 == R(16, 41) and (1 + cA8) / 2 == R(25, 41)
assert (1 - cA8) / (1 + cA8) == R(16, 25) and 2 * sA8 * cA8 == R(720, 1681) and (1 - cA8) / sA8 == R(4, 5) and close(tan(acos(cA8) / 2), R(4, 5))
# ৯
assert close(sin(deg(18)), (sqrt(5) - 1) / 4) and close(cos(deg(36)), (sqrt(5) + 1) / 4) and close(cos(deg(36)) - cos(deg(72)), R(1, 2))
# ১০
for v in (0.3, 1.1, 2.0): assert abs(math.sin(v) + math.sin(3 * v) - 2 * math.sin(2 * v) * math.cos(v)) < 1e-12 and abs((math.sin(v) + math.sin(3*v)) / (math.cos(v) + math.cos(3*v)) - math.tan(2*v)) < 1e-9
assert sol(sin(x) + sin(3 * x) - sin(2 * x), R(1, 10**6), pi - R(1, 10**6)) == [pi / 3, pi / 2]
# ১১
a, b, c = 2, sqrt(6), sqrt(3) + 1
assert simplify((b*b + c*c - a*a) / (2*b*c) - 1 / sqrt(2)) == 0 and simplify((a*a + c*c - b*b) / (2*a*c) - R(1, 2)) == 0
assert close(R(1, 2) * a * b * sin(deg(75)), (3 + sqrt(3)) / 2) and close(a / (2 * sin(deg(45))), sqrt(2)) and simplify(c**2 - (4 + 2*sqrt(3))) == 0
# ১২
for v in (0.1, 0.3, 0.6):
    w = math.pi / 4 - v; assert abs((1 + math.tan(v)) * (1 + math.tan(w)) - 2) < 1e-12 and abs((1 / math.tan(v) - 1) * (1 / math.tan(w) - 1) - 2) < 1e-9
assert close(tan(pi / 8), sqrt(2) - 1) and close(cot(pi / 8), sqrt(2) + 1)
# ১৩
for v in (0.2, 0.7, 1.3):
    f = math.sin(v) + math.sin(3*v) + math.sin(5*v); g = math.cos(v) + math.cos(3*v) + math.cos(5*v); assert abs(f / g - math.tan(3*v)) < 1e-9
assert sol(cos(x) + cos(3 * x) + cos(5 * x), 0, pi / 2) == [pi / 6, pi / 3, pi / 2]
# ১৫
assert simplify(sqrt(3) * cos(x) + sin(x) - 2 * cos(x - pi / 6)) == 0 or close((sqrt(3) * cos(x) + sin(x) - 2 * cos(x - pi / 6)).subs(x, R(7, 10)), 0)
r15 = sol(sqrt(3) * cos(x) + sin(x) - sqrt(2), 0, 2 * pi); assert len(r15) == 2 and close(r15[0], 5 * pi / 12) and close(r15[1], 23 * pi / 12)
# ১৬
r16 = sol(sin(x) + cos(x) - R(1, 5), R(1, 10**6), pi - R(1, 10**6)); assert len(r16) == 1 and close(sin(r16[0]), R(4, 5)) and close(cos(r16[0]), R(-3, 5))
sx, cx = R(4, 5), R(-3, 5); assert sx + cx == R(1, 5) and sx**2 + cx**2 == 1 and 2 * sx * cx == R(-24, 25) and sx - cx == R(7, 5)
assert cx**2 - sx**2 == R(-7, 25) and (1 - cx) / sx == 2

CQ = [  # (মান, উদ্দীপক, [ক, খ, গ], পূর্ণ সমাধান)
('সহজ', "sin A = 3/5 এবং cos B = 5/13, যেখানে A ও B উভয়ই সূক্ষ্মকোণ।",
 ["cos 2A এর মান নির্ণয় কর।", "sin(A + B) এবং cos(A − B) এর মান নির্ণয় কর।", "tan(A + B) এর মান নির্ণয় কর এবং দেখাও যে, A + B একটি স্থূলকোণ।"],
 """ক) cos 2A = 1 − 2sin²A = 1 − 2 × 9/25 = 7/25
খ) A, B সূক্ষ্মকোণ ⇒ cos A = √(1 − 9/25) = 4/5, sin B = √(1 − 25/169) = 12/13
sin(A + B) = sin A cos B + cos A sin B = (3/5)(5/13) + (4/5)(12/13) = 15/65 + 48/65 = 63/65
cos(A − B) = cos A cos B + sin A sin B = (4/5)(5/13) + (3/5)(12/13) = 20/65 + 36/65 = 56/65
গ) cos(A + B) = cos A cos B − sin A sin B = 20/65 − 36/65 = −16/65
tan(A + B) = sin(A + B)/cos(A + B) = (63/65)/(−16/65) = −63/16
0° < A + B < 180° এবং cos(A + B) < 0 ⇒ A + B স্থূলকোণ (দেখানো হলো)"""),
('মধ্যম', "tan α = 1/7 এবং tan β = 1/3, যেখানে α ও β সূক্ষ্মকোণ।",
 ["tan 2β এর মান নির্ণয় কর।", "দেখাও যে, cos 2α = sin 4β", "প্রমাণ কর যে, α + 2β = π/4"],
 """ক) tan 2β = 2tan β/(1 − tan²β) = (2/3)/(1 − 1/9) = (2/3)/(8/9) = 3/4
খ) cos 2α = (1 − tan²α)/(1 + tan²α) = (1 − 1/49)/(1 + 1/49) = (48/49)/(50/49) = 24/25
sin 4β = 2tan 2β/(1 + tan²2β) = (3/2)/(1 + 9/16) = (3/2)/(25/16) = 24/25
∴ cos 2α = sin 4β (দেখানো হলো)
গ) tan(α + 2β) = (tan α + tan 2β)/(1 − tan α tan 2β) = (1/7 + 3/4)/(1 − 3/28) = (25/28)/(25/28) = 1
tan α = 1/7 < 1 ও tan β = 1/3 < 1 ⇒ α, β < π/4; আবার tan 2β = 3/4 < 1 ⇒ 2β < π/4
∴ 0 < α + 2β < π/2 এবং tan(α + 2β) = 1 ⇒ α + 2β = π/4 (প্রমাণিত)"""),
('মধ্যম', "ABC একটি ত্রিভুজ, যেখানে A + B + C = π।",
 ["দেখাও যে, sin(B + C) = sin A এবং cos(B + C) = −cos A", "প্রমাণ কর যে, sin 2A + sin 2B + sin 2C = 4 sin A sin B sin C", "প্রমাণ কর যে, cos²A + cos²B + cos²C + 2cos A cos B cos C = 1"],
 """ক) B + C = π − A ⇒ sin(B + C) = sin(π − A) = sin A এবং cos(B + C) = cos(π − A) = −cos A
খ) বামপক্ষ = 2sin(A + B)cos(A − B) + 2sin C cos C
= 2sin C cos(A − B) + 2sin C cos C [∵ sin(A + B) = sin C]
= 2sin C {cos(A − B) − cos(A + B)} [∵ cos C = −cos(A + B)]
= 2sin C × 2sin A sin B = 4 sin A sin B sin C (প্রমাণিত)
গ) cos²A + cos²B = 1 + ½(cos 2A + cos 2B) = 1 + cos(A + B)cos(A − B) = 1 − cos C cos(A − B)
∴ বামপক্ষ = 1 − cos C cos(A − B) + cos²C + 2cos A cos B cos C
= 1 − cos C {cos(A − B) − cos C − 2cos A cos B}
= 1 − cos C {cos(A − B) + cos(A + B) − 2cos A cos B} [∵ −cos C = cos(A + B)]
= 1 − cos C {2cos A cos B − 2cos A cos B} = 1 (প্রমাণিত)"""),
('কঠিন', "P = cos 20° cos 40° cos 80° এবং Q = sin 20° sin 40° sin 80°",
 ["2 sin 40° cos 20° কে দুটি সাইনের যোগফল আকারে প্রকাশ কর।", "প্রমাণ কর যে, P = 1/8", "প্রমাণ কর যে, Q = √3/8 এবং এর সাহায্যে দেখাও যে, tan 20° tan 40° tan 80° = √3"],
 """ক) 2 sin A cos B = sin(A + B) + sin(A − B) ⇒ 2 sin 40° cos 20° = sin 60° + sin 20°
খ) লব ও হরকে 2 sin 20° দিয়ে গুণ করে এবং বারবার 2 sin θ cos θ = sin 2θ ব্যবহার করে:
P = (2sin 20° cos 20° cos 40° cos 80°)/(2 sin 20°) = (sin 40° cos 40° cos 80°)/(2 sin 20°)
= (sin 80° cos 80°)/(4 sin 20°) = sin 160°/(8 sin 20°) = sin 20°/(8 sin 20°) = 1/8 (প্রমাণিত)
গ) Q = ½ sin 20° (2sin 40° sin 80°) = ½ sin 20° (cos 40° − cos 120°) = ½ sin 20° (cos 40° + ½)
= ¼ (2 sin 20° cos 40°) + ¼ sin 20° = ¼ (sin 60° − sin 20°) + ¼ sin 20° = ¼ × √3/2 = √3/8 (প্রমাণিত)
tan 20° tan 40° tan 80° = Q/P = (√3/8)/(1/8) = √3 (দেখানো হলো)"""),
('সহজ', "f(θ) = 2cos²θ + 3sin θ − 3 এবং g(θ) = sin θ + cos θ",
 ["দেখাও যে, θ = π/6 হলে f(θ) = 0", "0 ≤ θ ≤ 2π ব্যবধিতে f(θ) = 0 সমীকরণটি সমাধান কর।", "g(θ) = 1 সমীকরণের সাধারণ সমাধান নির্ণয় কর।"],
 """ক) f(π/6) = 2(√3/2)² + 3(½) − 3 = 3/2 + 3/2 − 3 = 0 (দেখানো হলো)
খ) 2(1 − sin²θ) + 3sin θ − 3 = 0 ⇒ 2sin²θ − 3sin θ + 1 = 0 ⇒ (2sin θ − 1)(sin θ − 1) = 0
sin θ = ½ ⇒ θ = π/6, 5π/6; sin θ = 1 ⇒ θ = π/2
∴ নির্ণেয় সমাধান: θ = π/6, π/2, 5π/6
গ) sin θ + cos θ = 1 ⇒ (1/√2)sin θ + (1/√2)cos θ = 1/√2 ⇒ sin(θ + π/4) = sin(π/4)
⇒ θ + π/4 = nπ + (−1)ⁿ π/4, n ∈ ℤ
n জোড় (n = 2k): θ = 2kπ; n বিজোড় (n = 2k + 1): θ = (2k + 1)π − π/2 = 2kπ + π/2
∴ সাধারণ সমাধান: θ = 2nπ অথবা θ = 2nπ + π/2, n ∈ ℤ"""),
('মধ্যম', "ABC ত্রিভুজে a = 7, b = 8 এবং c = 13 সেমি।",
 ["ত্রিভুজটির বৃহত্তম কোণটি নির্ণয় কর।", "ত্রিভুজটির ক্ষেত্রফল ও পরিব্যাসার্ধ নির্ণয় কর।", "প্রমাণ কর যে, যেকোনো ত্রিভুজে a cos B + b cos A = c এবং প্রদত্ত মান দিয়ে তা যাচাই কর।"],
 """ক) বৃহত্তম বাহু c এর বিপরীত কোণ C বৃহত্তম।
cos C = (a² + b² − c²)/(2ab) = (49 + 64 − 169)/112 = −56/112 = −½ ⇒ C = 120°
খ) ক্ষেত্রফল Δ = ½ ab sin C = ½ × 7 × 8 × (√3/2) = 14√3 বর্গ সেমি
পরিব্যাসার্ধ R = c/(2 sin C) = 13/(2 × √3/2) = 13/√3 = 13√3/3 সেমি
গ) কোসাইন সূত্রে: a cos B + b cos A = a(a² + c² − b²)/(2ac) + b(b² + c² − a²)/(2bc)
= {(a² + c² − b²) + (b² + c² − a²)}/(2c) = 2c²/(2c) = c (প্রমাণিত)
যাচাই: cos A = (64 + 169 − 49)/(2·8·13) = 184/208 = 23/26, cos B = (49 + 169 − 64)/(2·7·13) = 154/182 = 11/13
a cos B + b cos A = 7 × 11/13 + 8 × 23/26 = 77/13 + 92/13 = 169/13 = 13 = c ✓"""),
('সহজ', "E = sin 420° cos 390° + cos(−660°) sin(−330°)",
 ["sin(−330°) এর মান নির্ণয় কর।", "প্রমাণ কর যে, E = 1", "প্রমাণ কর যে, sin²(π/8) + sin²(3π/8) + sin²(5π/8) + sin²(7π/8) = 2"],
 """ক) sin(−330°) = −sin 330° = −sin(360° − 30°) = −(−sin 30°) = ½
খ) sin 420° = sin(360° + 60°) = sin 60° = √3/2; cos 390° = cos(360° + 30°) = cos 30° = √3/2
cos(−660°) = cos 660° = cos(720° − 60°) = cos 60° = ½; sin(−330°) = ½
E = (√3/2)(√3/2) + (½)(½) = ¾ + ¼ = 1 (প্রমাণিত)
গ) sin(5π/8) = sin(π − 3π/8) = sin(3π/8); sin(7π/8) = sin(π − π/8) = sin(π/8)
আবার sin(3π/8) = sin(π/2 − π/8) = cos(π/8)
বামপক্ষ = 2sin²(π/8) + 2sin²(3π/8) = 2sin²(π/8) + 2cos²(π/8) = 2(sin²(π/8) + cos²(π/8)) = 2 (প্রমাণিত)"""),
('মধ্যম', "cos A = 9/41, যেখানে A সূক্ষ্মকোণ।",
 ["sin A এর মান নির্ণয় কর।", "sin(A/2), cos(A/2) এবং tan(A/2) এর মান নির্ণয় কর।", "sin 2A এর মান নির্ণয় কর এবং দেখাও যে, (1 − cos A)/sin A = tan(A/2)"],
 """ক) sin A = √(1 − cos²A) = √(1 − 81/1681) = √(1600/1681) = 40/41
খ) A সূক্ষ্মকোণ ⇒ A/2 সূক্ষ্মকোণ, তাই সব অনুপাত ধনাত্মক।
sin²(A/2) = (1 − cos A)/2 = (32/41)/2 = 16/41 ⇒ sin(A/2) = 4/√41
cos²(A/2) = (1 + cos A)/2 = (50/41)/2 = 25/41 ⇒ cos(A/2) = 5/√41
tan(A/2) = sin(A/2)/cos(A/2) = 4/5
গ) sin 2A = 2sin A cos A = 2 × 40/41 × 9/41 = 720/1681
(1 − cos A)/sin A = (2sin²(A/2))/(2sin(A/2)cos(A/2)) = sin(A/2)/cos(A/2) = tan(A/2)
মান দিয়ে: (1 − 9/41)/(40/41) = (32/41)/(40/41) = 4/5 = tan(A/2) ✓"""),
('কঠিন', "θ = 18° একটি কোণ, যার জন্য 5θ = 90°।",
 ["দেখাও যে, sin 2θ = cos 3θ", "প্রমাণ কর যে, sin 18° = (√5 − 1)/4", "cos 36° এর মান নির্ণয় কর এবং প্রমাণ কর যে, cos 36° − cos 72° = ½"],
 """ক) 5θ = 90° ⇒ 2θ = 90° − 3θ ⇒ sin 2θ = sin(90° − 3θ) = cos 3θ (দেখানো হলো)
খ) sin 2θ = cos 3θ ⇒ 2sin θ cos θ = 4cos³θ − 3cos θ
cos θ ≠ 0 দিয়ে ভাগ করে: 2sin θ = 4cos²θ − 3 = 4(1 − sin²θ) − 3 ⇒ 4sin²θ + 2sin θ − 1 = 0
sin θ = (−2 ± √(4 + 16))/8 = (−1 ± √5)/4
θ = 18° সূক্ষ্মকোণ ⇒ sin 18° > 0 ⇒ sin 18° = (√5 − 1)/4 (প্রমাণিত)
গ) cos 36° = 1 − 2sin²18° = 1 − 2 × (6 − 2√5)/16 = 1 − (3 − √5)/4 = (1 + √5)/4
cos 72° = sin 18° = (√5 − 1)/4
cos 36° − cos 72° = {(√5 + 1) − (√5 − 1)}/4 = 2/4 = ½ (প্রমাণিত)"""),
('মধ্যম', "f(x) = sin x + sin 3x এবং g(x) = cos x + cos 3x",
 ["f(x) কে গুণফল আকারে প্রকাশ কর।", "প্রমাণ কর যে, f(x)/g(x) = tan 2x", "0 < x < π ব্যবধিতে f(x) = sin 2x সমীকরণটি সমাধান কর।"],
 """ক) sin C + sin D = 2sin((C + D)/2)cos((C − D)/2) ⇒ f(x) = sin 3x + sin x = 2sin 2x cos x
খ) g(x) = cos 3x + cos x = 2cos 2x cos x
f(x)/g(x) = (2sin 2x cos x)/(2cos 2x cos x) = sin 2x/cos 2x = tan 2x (প্রমাণিত)
গ) 2sin 2x cos x = sin 2x ⇒ sin 2x (2cos x − 1) = 0
sin 2x = 0 ⇒ 2x = π (0 < 2x < 2π) ⇒ x = π/2
2cos x − 1 = 0 ⇒ cos x = ½ ⇒ x = π/3
∴ নির্ণেয় সমাধান: x = π/3, π/2"""),
('কঠিন', "ABC ত্রিভুজে a = 2, b = √6 এবং c = √3 + 1।",
 ["c² এর মান নির্ণয় কর।", "ত্রিভুজটির A ও B কোণ নির্ণয় কর।", "C কোণ, ত্রিভুজটির ক্ষেত্রফল ও পরিব্যাসার্ধ নির্ণয় কর।"],
 """ক) c² = (√3 + 1)² = 3 + 2√3 + 1 = 4 + 2√3
খ) cos A = (b² + c² − a²)/(2bc) = (6 + 4 + 2√3 − 4)/(2√6(√3 + 1)) = 2√3(√3 + 1)/(2√6(√3 + 1)) = √3/√6 = 1/√2 ⇒ A = 45°
cos B = (c² + a² − b²)/(2ca) = (4 + 2√3 + 4 − 6)/(4(√3 + 1)) = 2(√3 + 1)/(4(√3 + 1)) = ½ ⇒ B = 60°
গ) C = 180° − 45° − 60° = 75°
sin 75° = sin(45° + 30°) = (√3 + 1)/(2√2)
ক্ষেত্রফল = ½ ab sin C = ½ × 2 × √6 × (√3 + 1)/(2√2) = √3(√3 + 1)/2 = (3 + √3)/2 বর্গ একক
পরিব্যাসার্ধ R = a/(2 sin A) = 2/(2 × 1/√2) = √2 একক"""),
('মধ্যম', "A + B = π/4 (= 45°)",
 ["tan(A + B) এর মান লেখ এবং tan A, tan B এর মধ্যে সম্পর্ক নির্ণয় কর।", "প্রমাণ কর যে, (1 + tan A)(1 + tan B) = 2", "প্রমাণ কর যে, (cot A − 1)(cot B − 1) = 2 এবং এর সাহায্যে tan 22½° ও cot 22½° এর মান নির্ণয় কর।"],
 """ক) tan(A + B) = tan 45° = 1 ⇒ (tan A + tan B)/(1 − tan A tan B) = 1 ⇒ tan A + tan B = 1 − tan A tan B
খ) (1 + tan A)(1 + tan B) = 1 + tan A + tan B + tan A tan B = 1 + (1 − tan A tan B) + tan A tan B = 2 (প্রমাণিত)
গ) cot(A + B) = 1 ⇒ (cot A cot B − 1)/(cot A + cot B) = 1 ⇒ cot A cot B − cot A − cot B = 1
(cot A − 1)(cot B − 1) = cot A cot B − cot A − cot B + 1 = 1 + 1 = 2 (প্রমাণিত)
A = B = 22½° নিলে A + B = 45°:
(1 + tan 22½°)² = 2 ⇒ tan 22½° = √2 − 1 (ধনাত্মক মূল)
(cot 22½° − 1)² = 2 ⇒ cot 22½° = √2 + 1"""),
('মধ্যম', "f(A) = sin A + sin 3A + sin 5A এবং g(A) = cos A + cos 3A + cos 5A",
 ["sin 5A + sin A কে গুণফল আকারে প্রকাশ কর।", "প্রমাণ কর যে, f(A)/g(A) = tan 3A", "0 ≤ A ≤ π/2 হলে g(A) = 0 সমীকরণটি সমাধান কর।"],
 """ক) sin 5A + sin A = 2sin 3A cos 2A
খ) f(A) = 2sin 3A cos 2A + sin 3A = sin 3A(2cos 2A + 1)
g(A) = cos 5A + cos A + cos 3A = 2cos 3A cos 2A + cos 3A = cos 3A(2cos 2A + 1)
f(A)/g(A) = sin 3A/cos 3A = tan 3A (প্রমাণিত)
গ) g(A) = cos 3A(2cos 2A + 1) = 0
cos 3A = 0 ⇒ 3A = π/2, 3π/2 (0 ≤ 3A ≤ 3π/2) ⇒ A = π/6, π/2
2cos 2A + 1 = 0 ⇒ cos 2A = −½ ⇒ 2A = 2π/3 (0 ≤ 2A ≤ π) ⇒ A = π/3
∴ নির্ণেয় সমাধান: A = π/6, π/3, π/2"""),
('কঠিন', "ABC একটি ত্রিভুজ, যেখানে A + B + C = π।",
 ["দেখাও যে, tan(A + B) = −tan C", "প্রমাণ কর যে, tan A + tan B + tan C = tan A tan B tan C", "প্রমাণ কর যে, sin A + sin B + sin C = 4cos(A/2) cos(B/2) cos(C/2)"],
 """ক) A + B = π − C ⇒ tan(A + B) = tan(π − C) = −tan C (দেখানো হলো)
খ) (tan A + tan B)/(1 − tan A tan B) = −tan C
⇒ tan A + tan B = −tan C + tan A tan B tan C ⇒ tan A + tan B + tan C = tan A tan B tan C (প্রমাণিত)
গ) sin A + sin B = 2sin((A + B)/2)cos((A − B)/2) = 2cos(C/2)cos((A − B)/2) [∵ (A + B)/2 = π/2 − C/2]
sin C = 2sin(C/2)cos(C/2) = 2cos((A + B)/2)cos(C/2) [∵ sin(C/2) = cos((A + B)/2)]
বামপক্ষ = 2cos(C/2){cos((A − B)/2) + cos((A + B)/2)} = 2cos(C/2) × 2cos(A/2)cos(B/2)
= 4cos(A/2) cos(B/2) cos(C/2) (প্রমাণিত)"""),
('মধ্যম', "√3 cos θ + sin θ = √2 একটি ত্রিকোণমিতিক সমীকরণ।",
 ["√3 cos θ + sin θ কে R cos(θ − α) আকারে প্রকাশ কর।", "সমীকরণটির সাধারণ সমাধান নির্ণয় কর।", "0 ≤ θ ≤ 2π ব্যবধিতে সমীকরণটির সমাধান নির্ণয় কর এবং √3 cos θ + sin θ এর সর্বোচ্চ ও সর্বনিম্ন মান নির্ণয় কর।"],
 """ক) R = √(3 + 1) = 2; √3 cos θ + sin θ = 2{(√3/2)cos θ + (½)sin θ} = 2{cos θ cos(π/6) + sin θ sin(π/6)} = 2cos(θ − π/6)
খ) 2cos(θ − π/6) = √2 ⇒ cos(θ − π/6) = 1/√2 = cos(π/4)
⇒ θ − π/6 = 2nπ ± π/4 ⇒ θ = 2nπ + π/6 + π/4 = 2nπ + 5π/12 অথবা θ = 2nπ + π/6 − π/4 = 2nπ − π/12, n ∈ ℤ
গ) n = 0: θ = 5π/12 (গ্রহণযোগ্য), −π/12 (বাদ); n = 1: θ = 2π − π/12 = 23π/12 (গ্রহণযোগ্য), 2π + 5π/12 (বাদ)
∴ সমাধান: θ = 5π/12, 23π/12
−1 ≤ cos(θ − π/6) ≤ 1 ⇒ সর্বোচ্চ মান 2 (θ = π/6 তে) এবং সর্বনিম্ন মান −2 (θ = 7π/6 তে)"""),
('কঠিন', "sin x + cos x = 1/5, যেখানে 0 < x < π।",
 ["sin 2x এর মান নির্ণয় কর।", "sin x − cos x, sin x ও cos x এর মান নির্ণয় কর।", "tan x, cos 2x ও tan(x/2) এর মান নির্ণয় কর।"],
 """ক) (sin x + cos x)² = 1/25 ⇒ 1 + 2sin x cos x = 1/25 ⇒ sin 2x = 1/25 − 1 = −24/25
খ) (sin x − cos x)² = 1 − sin 2x = 1 + 24/25 = 49/25 ⇒ sin x − cos x = ±7/5
sin 2x < 0 এবং 0 < x < π ⇒ x দ্বিতীয় চতুর্ভাগে ⇒ sin x > 0, cos x < 0 ⇒ sin x − cos x = 7/5
যোগ করে: 2sin x = 1/5 + 7/5 = 8/5 ⇒ sin x = 4/5; বিয়োগ করে: 2cos x = 1/5 − 7/5 ⇒ cos x = −3/5
গ) tan x = sin x/cos x = (4/5)/(−3/5) = −4/3
cos 2x = cos²x − sin²x = 9/25 − 16/25 = −7/25
π/2 < x < π ⇒ π/4 < x/2 < π/2 ⇒ tan(x/2) > 0
tan(x/2) = (1 − cos x)/sin x = (1 + 3/5)/(4/5) = (8/5)/(4/5) = 2"""),
]
items = []
for i, (lv, st, p_, a_) in enumerate(CQ):
    assert len(p_) == 3 and a_.count('ক)') == 1 and a_.count('খ)') == 1 and a_.count('গ)') == 1 and a_.index('ক)') < a_.index('খ)') < a_.index('গ)'), i
    items.append({'n': f'b{i+1}', 'ex': 'সমন্বিত', 'stem': st, 'p': p_, 'a': a_, 'lv': lv})
assert len(items) == 16
json.dump(items, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cq_h11_7.json'), 'w'), ensure_ascii=False, indent=1)
print('cq_h11_7', len(items), {l: sum(1 for x in items if x['lv'] == l) for l in ('সহজ', 'মধ্যম', 'কঠিন')})
