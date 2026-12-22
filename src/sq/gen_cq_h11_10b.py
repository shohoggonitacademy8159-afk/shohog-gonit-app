# এইচএসসি উচ্চতর গণিত ১ম পত্র, অধ্যায় ১০ (যোগজীকরণ): আরও ১৫টি মধ্যম ও কঠিন সৃজনশীল প্রশ্ন (b18–b32), cq_h11_10.json এর শেষে যোগ হয় (আগের ১৭টি অপরিবর্তিত)
import json, os
from sympy import (symbols, sin, cos, tan, atan, asin, exp, log, sqrt, diff, simplify, pi, Rational as R, integrate, N, E, sec, Abs)
x, t = symbols('x t')
num0 = lambda ex, pts=(0.2, 0.45, 0.7, 1.3): all(abs(float(N(ex.subs(x, p)))) < 1e-9 for p in pts)
anti = lambda F, f, pts=(0.2, 0.45, 0.7, 1.3): num0(diff(F, x) - f, pts)
close = lambda a, b: abs(float(N(a - b, 30))) < 1e-10
# ১৮
assert anti(log(1 + x**3) / 3, x**2 / (1 + x**3)) and anti(exp(atan(x)), exp(atan(x)) / (1 + x**2))
assert close(integrate(cos(x) / (1 + sin(x)**2), (x, 0, pi / 2)), pi / 4)
# ১৯
assert anti(-cos(8 * x) / 16 - cos(2 * x) / 4, sin(5 * x) * cos(3 * x)) and anti(sin(x) - sin(x)**3 / 3, cos(x)**3)
assert close(integrate(sin(x)**2 * cos(x)**2, (x, 0, pi / 2)), pi / 16)
# ২০
assert anti(x * sin(2 * x) / 2 + cos(2 * x) / 4, x * cos(2 * x)) and anti(x * atan(x) - log(1 + x**2) / 2, atan(x))
assert close(integrate(x * atan(x), (x, 0, 1)), (pi - 2) / 4)
# ২১
assert simplify(2 / (x - 1) + 3 / (x + 2) - (5 * x + 1) / ((x - 1) * (x + 2))) == 0
assert close(integrate((5 * x + 1) / ((x - 1) * (x + 2)), (x, 2, 3)), log(R(125, 16)))
assert anti(log(x) - log(1 + x**2) / 2, 1 / (x * (x**2 + 1)))
# ২২
assert anti(asin(2 * x / 3) / 2, 1 / sqrt(9 - 4 * x**2), (0.2, 0.45, 0.7, 1.2)) and anti(log(x + 1 + sqrt(x**2 + 2 * x + 5)), 1 / sqrt(x**2 + 2 * x + 5))
assert close(integrate(1 / (4 * x**2 + 9), (x, 0, R(3, 2))), pi / 24)
# ২৩
assert anti(R(2, 3) * atan(tan(x / 2) / 3), 1 / (5 + 4 * cos(x))) and close(integrate(1 / (5 + 4 * cos(x)), (x, 0, pi / 2)), R(2, 3) * atan(R(1, 3)))
# ২৪
import mpmath as mp
assert abs(mp.quad(lambda u: mp.sqrt(mp.sin(u)) / (mp.sqrt(mp.sin(u)) + mp.sqrt(mp.cos(u))), [0, mp.pi / 2]) - mp.pi / 4) < 1e-12
assert abs(mp.quad(lambda u: mp.log(mp.tan(u)), [0, mp.pi / 4, mp.pi / 2])) < 1e-12
assert abs(mp.quad(lambda u: u * mp.sin(u) / (1 + mp.cos(u)**2), [0, mp.pi]) - mp.pi**2 / 4) < 1e-12
# ২৫
assert integrate(-(x**2 - 4 * x + 3), (x, 1, 3)) == R(4, 3) and integrate((x - 1) - (x**2 - 4 * x + 3), (x, 1, 4)) == R(9, 2)
# ২৬
assert integrate(sin(x), (x, 0, pi)) == 2 and close(integrate(Abs(sin(x) - cos(x)), (x, 0, pi / 2)), 2 * sqrt(2) - 2)
assert close(integrate(sin(x) - cos(x), (x, pi / 4, 5 * pi / 4)), 2 * sqrt(2))
# ২৭
assert anti(x - log(1 + exp(x)), 1 / (1 + exp(x))) and anti(sin(x) - cos(x), sqrt(1 + sin(2 * x)))
assert close(integrate((1 - tan(x)) / (1 + tan(x)), (x, 0, pi / 4)), log(2) / 2)
# ২৮
assert close(integrate(sqrt(4 - x**2), (x, 0, 1)), sqrt(3) / 2 + pi / 3) and anti(x * sqrt(4 - x**2) / 2 + 2 * asin(x / 2), sqrt(4 - x**2), (0.2, 0.7, 1.3))
# ২৯
assert integrate(x * exp(x**2), (x, 0, 1)) == (E - 1) / 2 and close(integrate(tan(x)**3 * sec(x)**2, (x, 0, pi / 4)), R(1, 4))
assert close(integrate(log(x) / x**2, (x, 1, E)), 1 - 2 / E)
# ৩০
assert num0(diff(exp(2 * x) * (2 * cos(x) + sin(x)), x) - 5 * exp(2 * x) * cos(x)) and close(integrate(exp(2 * x) * cos(x), (x, 0, pi / 2)), (exp(pi) - 2) / 5)
# ৩১
assert integrate(2 * sqrt(x) - x**2 / 4, (x, 0, 4)) == R(16, 3) and integrate(4 - x**2 / 4, (x, -4, 4)) == R(64, 3)
# ৩২
assert anti(log((x - 3) / (x + 3)) / 6, 1 / (x**2 - 9), (3.5, 4.2, 5)) and anti(log(x - 3 + sqrt(x**2 - 6 * x + 13)), 1 / sqrt(x**2 - 6 * x + 13))
assert close(integrate(1 / (x**2 - 9), (x, 4, 5)), log(R(7, 4)) / 6)

M, K = 'মধ্যম', 'কঠিন'
CQ = [
(M, 'I₁ = ∫x²/(1 + x³) dx, I₂ = ∫e^(tan⁻¹x)/(1 + x²) dx এবং I₃ = ∫₀^(π/2) cos x/(1 + sin²x) dx',
 ['I₁ নির্ণয় কর।', 'I₂ নির্ণয় কর।', 'I₃ এর মান নির্ণয় কর।'],
"""ক) 1 + x³ = z ধরি ⇒ 3x² dx = dz ⇒ x² dx = dz/3
I₁ = ∫(1/z)(dz/3) = (1/3) ln|z| + c = (1/3) ln|1 + x³| + c
খ) tan⁻¹x = z ধরি ⇒ dx/(1 + x²) = dz
I₂ = ∫eᶻ dz = eᶻ + c = e^(tan⁻¹x) + c
গ) sin x = z ধরি ⇒ cos x dx = dz; x = 0 হলে z = 0, x = π/2 হলে z = 1
I₃ = ∫₀¹ dz/(1 + z²) = [tan⁻¹z]₀¹ = tan⁻¹1 − tan⁻¹0 = π/4"""),
(M, 'f(x) = sin 5x cos 3x, g(x) = cos³x এবং h(x) = sin²x cos²x',
 ['∫f(x) dx নির্ণয় কর।', '∫g(x) dx নির্ণয় কর।', '∫₀^(π/2) h(x) dx এর মান নির্ণয় কর।'],
"""ক) 2sin A cos B = sin(A + B) + sin(A − B) ⇒ sin 5x cos 3x = ½(sin 8x + sin 2x)
∫f(x) dx = ½{−cos 8x/8 − cos 2x/2} + c = −(cos 8x)/16 − (cos 2x)/4 + c
খ) cos³x = cos²x cos x = (1 − sin²x) cos x; sin x = z ⇒ cos x dx = dz
∫g(x) dx = ∫(1 − z²) dz = z − z³/3 + c = sin x − (sin³x)/3 + c
গ) sin²x cos²x = ¼(2sin x cos x)² = ¼ sin²2x = ⅛(1 − cos 4x)
∫₀^(π/2) ⅛(1 − cos 4x) dx = ⅛[x − (sin 4x)/4]₀^(π/2) = ⅛{(π/2 − 0) − 0} = π/16"""),
(M, 'u = x cos 2x, v = tan⁻¹x এবং w = x tan⁻¹x',
 ['∫u dx নির্ণয় কর।', '∫v dx নির্ণয় কর।', '∫₀¹ w dx এর মান নির্ণয় কর।'],
"""ক) অংশায়ন সূত্র: ∫f g dx = f∫g dx − ∫{f′ ∫g dx} dx
∫x cos 2x dx = x × (sin 2x)/2 − ∫1 × (sin 2x)/2 dx = (x sin 2x)/2 + (cos 2x)/4 + c
খ) ∫tan⁻¹x × 1 dx = tan⁻¹x × x − ∫{1/(1 + x²)} × x dx
= x tan⁻¹x − ½ ∫2x/(1 + x²) dx = x tan⁻¹x − ½ ln(1 + x²) + c
গ) ∫x tan⁻¹x dx = tan⁻¹x × x²/2 − ∫{1/(1 + x²)} × x²/2 dx
= (x²/2) tan⁻¹x − ½ ∫{1 − 1/(1 + x²)} dx = (x²/2) tan⁻¹x − ½(x − tan⁻¹x)
∴ ∫₀¹ w dx = [(x²/2) tan⁻¹x − x/2 + (tan⁻¹x)/2]₀¹ = π/8 − 1/2 + π/8 = π/4 − 1/2 = (π − 2)/4"""),
(K, 'f(x) = (5x + 1)/{(x − 1)(x + 2)} এবং g(x) = 1/{x(x² + 1)}, যেখানে x > 1।',
 ['f(x) কে আংশিক ভগ্নাংশে প্রকাশ কর।', '∫f(x) dx নির্ণয় কর এবং ∫₂³ f(x) dx এর মান নির্ণয় কর।', '∫g(x) dx নির্ণয় কর।'],
"""ক) (5x + 1)/{(x − 1)(x + 2)} = A/(x − 1) + B/(x + 2) ⇒ 5x + 1 = A(x + 2) + B(x − 1)
x = 1 ⇒ 6 = 3A ⇒ A = 2; x = −2 ⇒ −9 = −3B ⇒ B = 3
∴ f(x) = 2/(x − 1) + 3/(x + 2)
খ) ∫f(x) dx = 2ln|x − 1| + 3ln|x + 2| + c
∫₂³ f(x) dx = [2ln(x − 1) + 3ln(x + 2)]₂³ = (2ln 2 + 3ln 5) − (2ln 1 + 3ln 4)
= 2ln 2 + 3ln 5 − 6ln 2 = 3ln 5 − 4ln 2 = ln(125/16)
গ) 1/{x(x² + 1)} = A/x + (Bx + C)/(x² + 1) ⇒ 1 = A(x² + 1) + (Bx + C)x
x = 0 ⇒ A = 1; x² এর সহগ: A + B = 0 ⇒ B = −1; x এর সহগ: C = 0
∴ g(x) = 1/x − x/(x² + 1)
∫g(x) dx = ln|x| − ½ ln(x² + 1) + c"""),
(M, '∫dx/√(a² − x²) = sin⁻¹(x/a) + c, ∫dx/(x² + a²) = (1/a)tan⁻¹(x/a) + c এবং ∫dx/√(x² + a²) = ln|x + √(x² + a²)| + c তিনটি আদর্শ যোগজ।',
 ['∫dx/√(9 − 4x²) নির্ণয় কর।', '∫dx/√(x² + 2x + 5) নির্ণয় কর।', '∫₀^(3/2) dx/(4x² + 9) এর মান নির্ণয় কর।'],
"""ক) ∫dx/√(9 − 4x²) = ∫dx/{2√(9/4 − x²)} = ½ ∫dx/√{(3/2)² − x²} = ½ sin⁻¹(2x/3) + c
খ) x² + 2x + 5 = (x + 1)² + 2²
∫dx/√{(x + 1)² + 2²} = ln|x + 1 + √{(x + 1)² + 4}| + c = ln|x + 1 + √(x² + 2x + 5)| + c
গ) ∫dx/(4x² + 9) = ¼ ∫dx/{x² + (3/2)²} = ¼ × (2/3) tan⁻¹(2x/3) = (1/6) tan⁻¹(2x/3)
∫₀^(3/2) = (1/6){tan⁻¹1 − tan⁻¹0} = (1/6)(π/4) = π/24"""),
(K, 'I = ∫dx/(5 + 4cos x) এবং tan(x/2) = t।',
 ['cos x ও dx কে t এর মাধ্যমে প্রকাশ কর।', 'I নির্ণয় কর।', '∫₀^(π/2) dx/(5 + 4cos x) এর মান নির্ণয় কর।'],
"""ক) cos x = (1 − tan²(x/2))/(1 + tan²(x/2)) = (1 − t²)/(1 + t²)
t = tan(x/2) ⇒ dt = ½ sec²(x/2) dx = ½(1 + t²) dx ⇒ dx = 2dt/(1 + t²)
খ) 5 + 4cos x = {5(1 + t²) + 4(1 − t²)}/(1 + t²) = (9 + t²)/(1 + t²)
I = ∫{(1 + t²)/(9 + t²)} × {2dt/(1 + t²)} = 2∫dt/(t² + 3²) = (2/3) tan⁻¹(t/3) + c
= (2/3) tan⁻¹{(1/3) tan(x/2)} + c
গ) x = 0 হলে t = 0, x = π/2 হলে t = tan(π/4) = 1
∫₀^(π/2) dx/(5 + 4cos x) = (2/3)[tan⁻¹(t/3)]₀¹ = (2/3) tan⁻¹(1/3)"""),
(K, '∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx নির্দিষ্ট যোগজের একটি ধর্ম।',
 ['প্রমাণ কর যে, ∫₀^(π/2) √(sin x)/{√(sin x) + √(cos x)} dx = π/4', 'প্রমাণ কর যে, ∫₀^(π/2) ln(tan x) dx = 0', 'প্রমাণ কর যে, ∫₀^π x sin x/(1 + cos²x) dx = π²/4'],
"""ক) I = ∫₀^(π/2) √(sin x)/{√(sin x) + √(cos x)} dx
ধর্ম প্রয়োগ করে (sin(π/2 − x) = cos x): I = ∫₀^(π/2) √(cos x)/{√(cos x) + √(sin x)} dx
যোগ করে: 2I = ∫₀^(π/2) 1 dx = π/2 ⇒ I = π/4 (প্রমাণিত)
খ) I = ∫₀^(π/2) ln(tan x) dx = ∫₀^(π/2) ln{tan(π/2 − x)} dx = ∫₀^(π/2) ln(cot x) dx
যোগ করে: 2I = ∫₀^(π/2) ln(tan x × cot x) dx = ∫₀^(π/2) ln 1 dx = 0 ⇒ I = 0 (প্রমাণিত)
গ) I = ∫₀^π x sin x/(1 + cos²x) dx = ∫₀^π (π − x) sin x/(1 + cos²x) dx   [sin(π − x) = sin x, cos²(π − x) = cos²x]
যোগ করে: 2I = π ∫₀^π sin x/(1 + cos²x) dx
cos x = z ⇒ −sin x dx = dz; x = 0 এ z = 1, x = π এ z = −1
2I = π ∫₋₁¹ dz/(1 + z²) = π[tan⁻¹z]₋₁¹ = π(π/4 + π/4) = π²/2 ⇒ I = π²/4 (প্রমাণিত)"""),
(M, 'y = x² − 4x + 3 একটি বক্ররেখা এবং y = x − 1 একটি সরলরেখা।',
 ['বক্ররেখাটি x-অক্ষকে কোন কোন বিন্দুতে ছেদ করে নির্ণয় কর।', 'বক্ররেখা ও x-অক্ষ দ্বারা আবদ্ধ ক্ষেত্রের ক্ষেত্রফল নির্ণয় কর।', 'বক্ররেখা ও সরলরেখা দ্বারা আবদ্ধ ক্ষেত্রের ক্ষেত্রফল নির্ণয় কর।'],
"""ক) y = 0 ⇒ x² − 4x + 3 = 0 ⇒ (x − 1)(x − 3) = 0 ⇒ x = 1, 3
∴ ছেদবিন্দু (1, 0) ও (3, 0)
খ) 1 < x < 3 ব্যবধিতে বক্ররেখাটি x-অক্ষের নিচে (যেমন x = 2 এ y = −1)।
ক্ষেত্রফল = ∫₁³ −(x² − 4x + 3) dx = [−x³/3 + 2x² − 3x]₁³
= (−9 + 18 − 9) − (−1/3 + 2 − 3) = 0 − (−4/3) = 4/3 বর্গ একক
গ) ছেদবিন্দু: x² − 4x + 3 = x − 1 ⇒ x² − 5x + 4 = 0 ⇒ x = 1, 4
1 < x < 4 এ সরলরেখা উপরে (যেমন x = 2 এ রেখা 1, বক্ররেখা −1)।
ক্ষেত্রফল = ∫₁⁴ {(x − 1) − (x² − 4x + 3)} dx = ∫₁⁴ (−x² + 5x − 4) dx
= [−x³/3 + 5x²/2 − 4x]₁⁴ = (−64/3 + 40 − 16) − (−1/3 + 5/2 − 4)
= 8/3 − (−11/6) = 16/6 + 11/6 = 27/6 = 9/2 বর্গ একক"""),
(K, 'y = sin x এবং y = cos x দুটি বক্ররেখা।',
 ['0 ≤ x ≤ π ব্যবধিতে y = sin x ও x-অক্ষ দ্বারা আবদ্ধ ক্ষেত্রের ক্ষেত্রফল নির্ণয় কর।', 'x = 0 থেকে x = π/2 পর্যন্ত বক্ররেখাদ্বয়ের মধ্যবর্তী ক্ষেত্রের ক্ষেত্রফল নির্ণয় কর।', 'বক্ররেখাদ্বয়ের পরপর দুটি ছেদবিন্দু x = π/4 ও x = 5π/4 এর মধ্যে আবদ্ধ ক্ষেত্রের ক্ষেত্রফল নির্ণয় কর।'],
"""ক) ক্ষেত্রফল = ∫₀^π sin x dx = [−cos x]₀^π = −cos π + cos 0 = 1 + 1 = 2 বর্গ একক
খ) sin x = cos x ⇒ tan x = 1 ⇒ x = π/4
0 < x < π/4 এ cos x > sin x, π/4 < x < π/2 এ sin x > cos x
ক্ষেত্রফল = ∫₀^(π/4) (cos x − sin x) dx + ∫_(π/4)^(π/2) (sin x − cos x) dx
= [sin x + cos x]₀^(π/4) + [−cos x − sin x]_(π/4)^(π/2)
= (√2 − 1) + {(0 − 1) − (−√2)} = (√2 − 1) + (√2 − 1) = 2√2 − 2 বর্গ একক
গ) π/4 < x < 5π/4 ব্যবধিতে sin x ≥ cos x
ক্ষেত্রফল = ∫_(π/4)^(5π/4) (sin x − cos x) dx = [−cos x − sin x]_(π/4)^(5π/4)
= {−(−1/√2) − (−1/√2)} − {−1/√2 − 1/√2} = √2 + √2 = 2√2 বর্গ একক"""),
(M, 'I₁ = ∫dx/(1 + eˣ), I₂ = ∫√(1 + sin 2x) dx (0 ≤ x ≤ π/2) এবং I₃ = ∫₀^(π/4) (1 − tan x)/(1 + tan x) dx',
 ['I₂ নির্ণয় কর।', 'I₁ নির্ণয় কর।', 'I₃ এর মান নির্ণয় কর।'],
"""ক) 1 + sin 2x = sin²x + cos²x + 2sin x cos x = (sin x + cos x)²
0 ≤ x ≤ π/2 এ sin x + cos x > 0 ⇒ √(1 + sin 2x) = sin x + cos x
I₂ = ∫(sin x + cos x) dx = −cos x + sin x + c
খ) 1/(1 + eˣ) = {(1 + eˣ) − eˣ}/(1 + eˣ) = 1 − eˣ/(1 + eˣ)
I₁ = x − ∫eˣ/(1 + eˣ) dx = x − ln(1 + eˣ) + c
গ) (1 − tan x)/(1 + tan x) = (cos x − sin x)/(cos x + sin x)
cos x + sin x = z ⇒ (−sin x + cos x) dx = dz
I₃ = [ln(cos x + sin x)]₀^(π/4) = ln(1/√2 + 1/√2) − ln 1 = ln √2 = ½ ln 2"""),
(K, 'f(x) = √(4 − x²), যেখানে −2 ≤ x ≤ 2।',
 ['x = 2sin θ প্রতিস্থাপন করে f(x) ও dx কে θ এর মাধ্যমে প্রকাশ কর।', '∫f(x) dx নির্ণয় কর।', '∫₀¹ f(x) dx এর মান নির্ণয় কর এবং ∫₀² f(x) dx = π এর জ্যামিতিক ব্যাখ্যা দাও।'],
"""ক) x = 2sin θ ⇒ dx = 2cos θ dθ; √(4 − 4sin²θ) = 2cos θ   (−π/2 ≤ θ ≤ π/2)
খ) ∫f(x) dx = ∫2cos θ × 2cos θ dθ = 4∫cos²θ dθ = 2∫(1 + cos 2θ) dθ
= 2θ + sin 2θ + c = 2θ + 2sin θ cos θ + c
sin θ = x/2, cos θ = √(4 − x²)/2 বসিয়ে:
∫√(4 − x²) dx = 2sin⁻¹(x/2) + (x/2)√(4 − x²) + c
গ) ∫₀¹ f(x) dx = [2sin⁻¹(x/2) + (x/2)√(4 − x²)]₀¹ = 2sin⁻¹(1/2) + (1/2)√3 − 0
= 2 × π/6 + √3/2 = π/3 + √3/2
∫₀² f(x) dx = 2sin⁻¹1 + 0 = 2 × π/2 = π
ব্যাখ্যা: y = √(4 − x²) হলো x² + y² = 4 বৃত্তের উপরের অর্ধাংশ। x = 0 থেকে 2 পর্যন্ত ক্ষেত্রটি বৃত্তের এক-চতুর্থাংশ, যার ক্ষেত্রফল ¼ × π × 2² = π।"""),
(M, 'I₁ = ∫₀¹ x e^(x²) dx, I₂ = ∫₀^(π/4) tan³x sec²x dx এবং I₃ = ∫₁ᵉ (ln x)/x² dx',
 ['I₂ এর মান নির্ণয় কর।', 'I₁ এর মান নির্ণয় কর।', 'I₃ এর মান নির্ণয় কর।'],
"""ক) tan x = z ⇒ sec²x dx = dz; x = 0 এ z = 0, x = π/4 এ z = 1
I₂ = ∫₀¹ z³ dz = [z⁴/4]₀¹ = 1/4
খ) x² = z ⇒ 2x dx = dz; x = 0 এ z = 0, x = 1 এ z = 1
I₁ = ½ ∫₀¹ eᶻ dz = ½[eᶻ]₀¹ = (e − 1)/2
গ) অংশায়ন: ∫ln x × x⁻² dx = ln x × (−1/x) − ∫(1/x)(−1/x) dx = −(ln x)/x + ∫x⁻² dx = −(ln x)/x − 1/x
I₃ = [−(ln x)/x − 1/x]₁ᵉ = (−1/e − 1/e) − (0 − 1) = 1 − 2/e"""),
(K, 'F(x) = e^(2x)(2cos x + sin x) এবং f(x) = e^(2x) cos x',
 ['দেখাও যে, F′(x) = 5f(x)', 'অংশায়ন পদ্ধতিতে ∫f(x) dx নির্ণয় কর।', '∫₀^(π/2) f(x) dx এর মান নির্ণয় কর।'],
"""ক) F′(x) = 2e^(2x)(2cos x + sin x) + e^(2x)(−2sin x + cos x)
= e^(2x)(4cos x + 2sin x − 2sin x + cos x) = 5e^(2x) cos x = 5f(x) (দেখানো হলো)
খ) I = ∫e^(2x) cos x dx = e^(2x) sin x − ∫2e^(2x) sin x dx
= e^(2x) sin x − 2{−e^(2x) cos x + ∫2e^(2x) cos x dx}
= e^(2x) sin x + 2e^(2x) cos x − 4I
⇒ 5I = e^(2x)(sin x + 2cos x) ⇒ I = e^(2x)(2cos x + sin x)/5 + c
(ক থেকেও একই ফল পাওয়া যায়: ∫f dx = F/5)
গ) ∫₀^(π/2) f(x) dx = ⅕[e^(2x)(2cos x + sin x)]₀^(π/2) = ⅕{e^π(0 + 1) − 1 × (2 + 0)} = (e^π − 2)/5"""),
(M, 'x² = 4y এবং y² = 4x দুটি পরাবৃত্ত এবং y = 4 একটি সরলরেখা।',
 ['পরাবৃত্তদ্বয়ের ছেদবিন্দু নির্ণয় কর।', 'পরাবৃত্তদ্বয় দ্বারা আবদ্ধ ক্ষেত্রের ক্ষেত্রফল নির্ণয় কর।', 'x² = 4y পরাবৃত্ত ও y = 4 রেখা দ্বারা আবদ্ধ ক্ষেত্রের ক্ষেত্রফল নির্ণয় কর এবং দেখাও যে, তা খ এর ক্ষেত্রফলের 4 গুণ।'],
"""ক) y = x²/4 কে y² = 4x এ বসিয়ে: x⁴/16 = 4x ⇒ x(x³ − 64) = 0 ⇒ x = 0, 4
∴ ছেদবিন্দু (0, 0) ও (4, 4)
খ) 0 < x < 4 এ y² = 4x এর উপরের শাখা y = 2√x উপরে এবং y = x²/4 নিচে।
ক্ষেত্রফল = ∫₀⁴ (2√x − x²/4) dx = [(4/3)x^(3/2) − x³/12]₀⁴ = (4/3) × 8 − 64/12 = 32/3 − 16/3 = 16/3 বর্গ একক
গ) x²/4 = 4 ⇒ x = ±4
ক্ষেত্রফল = ∫₋₄⁴ (4 − x²/4) dx = 2∫₀⁴ (4 − x²/4) dx = 2[4x − x³/12]₀⁴ = 2(16 − 16/3) = 64/3 বর্গ একক
64/3 = 4 × 16/3 ⇒ খ এর ক্ষেত্রফলের 4 গুণ (দেখানো হলো)"""),
(K, 'I₁ = ∫dx/(x² − 9), I₂ = ∫dx/√(x² − 6x + 13), যেখানে x > 3।',
 ['আংশিক ভগ্নাংশের সাহায্যে I₁ নির্ণয় কর।', 'I₂ নির্ণয় কর।', '∫₄⁵ dx/(x² − 9) এর মান নির্ণয় কর।'],
"""ক) 1/(x² − 9) = 1/{(x − 3)(x + 3)} = (1/6){1/(x − 3) − 1/(x + 3)}
I₁ = (1/6){ln|x − 3| − ln|x + 3|} + c = (1/6) ln|(x − 3)/(x + 3)| + c
খ) x² − 6x + 13 = (x − 3)² + 2²
x − 3 = z ⇒ dx = dz
I₂ = ∫dz/√(z² + 2²) = ln|z + √(z² + 4)| + c = ln|x − 3 + √(x² − 6x + 13)| + c
গ) ∫₄⁵ dx/(x² − 9) = (1/6)[ln{(x − 3)/(x + 3)}]₄⁵ = (1/6){ln(2/8) − ln(1/7)}
= (1/6) ln{(1/4) × 7} = (1/6) ln(7/4)"""),
]
here = os.path.dirname(os.path.abspath(__file__)); fn = os.path.join(here, 'cq_h11_10.json')
items = json.load(open(fn, encoding='utf-8'))
assert [x_['n'] for x_ in items[:17]] == [f'b{i}' for i in range(1, 18)]
items = items[:17]
for i, (lv, st, p_, a_) in enumerate(CQ):
    assert len(p_) == 3 and a_.count('ক)') == 1 and a_.count('খ)') == 1 and a_.count('গ)') == 1, i
    items.append({'n': f'b{18+i}', 'ex': 'সমন্বিত', 'stem': st, 'p': p_, 'a': a_, 'lv': lv})
assert len(items) == 32
json.dump(items, open(fn, 'w'), ensure_ascii=False, indent=1)
print('cq_h11_10', len(items))
