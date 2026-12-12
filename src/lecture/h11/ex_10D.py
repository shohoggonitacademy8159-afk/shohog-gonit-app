"""অনুশীলনী ১০(D): অংশায়ন (খণ্ডাংশে) যোগজীকরণ।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from h11lib import *
x = XI

cover('10D', 'অংশায়ন পদ্ধতি', 'দুই ফাংশনের গুণফলের যোগজ: ∫u dv = uv − ∫v du',
      ['অংশায়ন সূত্র', 'LIATE ক্রম', 'x eˣ, x sin x', 'ln x ও sin⁻¹x', 'eˣ{f(x) + f′(x)}'])

h2('১. অংশায়ন সূত্র')
fml('$∫u v dx = u∫v dx − ∫[\\f{du}{dx}∫v dx]dx$   (সংক্ষেপে $∫u dv = uv − ∫v du$)', 'প্রথম ফাংশন × দ্বিতীয়টির যোগজ − ∫(প্রথমটির অন্তরজ × দ্বিতীয়টির যোগজ)')
box('প্রথম ফাংশন বাছাই (LIATE)', ['**L**ogarithmic ($ln x$) → **I**nverse trig ($sin⁻¹x$, $tan⁻¹x$) → **A**lgebraic ($x$, $x²$) → **T**rigonometric ($sin x$) → **E**xponential ($eˣ$)',
                                   'তালিকায় যেটি আগে, সেটিকে $u$ (প্রথম ফাংশন) ধরো।', 'শুধু $ln x$ বা $sin⁻¹x$ থাকলে দ্বিতীয় ফাংশন হিসেবে $1$ ধরো।'], 'y')
fml('$∫eˣ[f(x) + f′(x)]dx = eˣf(x) + c$', 'বিশেষ সূত্র — রাশিকে এই আকারে সাজাতে পারলে সরাসরি উত্তর')

h2('২. উদাহরণ')
chk_int(x * sp.exp(x), sp.exp(x) * (x - 1))
ex('e', '$∫x eˣ dx$ নির্ণয় কর।', ['$u = x$, $v = eˣ$', '$= x eˣ − ∫1·eˣ dx = xeˣ − eˣ$'], '$eˣ(x − 1) + c$')
chk_int(x * sp.sin(x), -x * sp.cos(x) + sp.sin(x))
ex('e', '$∫x sin x dx$ নির্ণয় কর।', ['$= x(−cos x) − ∫1·(−cos x)dx = −x cos x + ∫cos x dx$'], '$−x cos x + sin x + c$')
chk_int(sp.log(x), x * sp.log(x) - x)
ex('e', '$∫ln x dx$ নির্ণয় কর।', ['$∫ln x·1 dx = ln x·x − ∫\\f{1}{x}·x dx = x ln x − x$'], '$x ln x − x + c$')
chk_int(x ** 3 * sp.log(x), x ** 4 * sp.log(x) / 4 - x ** 4 / 16)
ex('m', '$∫x³ ln x dx$ নির্ণয় কর।', ['$u = ln x$ (L আগে), $v = x³$', '$= ln x·\\f{x⁴}{4} − ∫\\f{1}{x}·\\f{x⁴}{4}dx = \\f{x⁴ ln x}{4} − \\f{1}{4}∫x³dx$'], '$\\f{x⁴ ln x}{4} − \\f{x⁴}{16} + c$')
chk_int(x ** 2 * sp.exp(x), sp.exp(x) * (x ** 2 - 2 * x + 2))
ex('m', '$∫x²eˣ dx$ নির্ণয় কর।', ['$= x²eˣ − ∫2x eˣ dx$ (আবার অংশায়ন)', '$∫2xeˣdx = 2eˣ(x − 1)$', '$= x²eˣ − 2xeˣ + 2eˣ$'], '$eˣ(x² − 2x + 2) + c$')
chk_int(sp.asin(x), x * sp.asin(x) + sp.sqrt(1 - x ** 2)) if False else None
ex('m', '$∫sin⁻¹x dx$ নির্ণয় কর।', ['$= sin⁻¹x·x − ∫\\f{x}{√(1 − x²)}dx$', '$∫\\f{x}{√(1 − x²)}dx = −√(1 − x²)$ (প্রতিস্থাপনে)'], '$x sin⁻¹x + √(1 − x²) + c$')
xs = sp.Symbol('x'); assert sp.simplify(sp.diff(xs * sp.asin(xs) + sp.sqrt(1 - xs ** 2), xs) - sp.asin(xs)) == 0
chk_int(sp.exp(x) * (sp.log(x) + 1 / x), sp.exp(x) * sp.log(x))
ex('m', '$∫eˣ(ln x + \\f{1}{x})dx$ নির্ণয় কর।', ['$f(x) = ln x$ ⇒ $f′(x) = \\f{1}{x}$ — $eˣ[f + f′]$ আকার'], '$eˣ ln x + c$')
chk_int(sp.exp(x) * sp.sin(x), sp.exp(x) * (sp.sin(x) - sp.cos(x)) / 2)
ex('h', '$∫eˣ sin x dx$ নির্ণয় কর।', ['$I = eˣ sin x − ∫eˣ cos x dx$', '$∫eˣ cos x dx = eˣ cos x + ∫eˣ sin x dx = eˣ cos x + I$', '$I = eˣ sin x − eˣ cos x − I$ ⇒ $2I = eˣ(sin x − cos x)$'], '$\\f{eˣ}{2}(sin x − cos x) + c$')
chk_int(x * sp.exp(2 * x), sp.exp(2 * x) * (x / 2 - sp.Rational(1, 4)))
ex('e', '$∫x e²ˣ dx$ নির্ণয় কর।', ['$= x·\\f{e²ˣ}{2} − ∫\\f{e²ˣ}{2}dx = \\f{xe²ˣ}{2} − \\f{e²ˣ}{4}$'], '$e²ˣ(\\f{x}{2} − \\f{1}{4}) + c$')

h2('৩. বহুনির্বাচনি অনুশীলন')
Q = [('$∫u dv$ = ?', ['$uv + ∫v du$', '$uv − ∫v du$', '$u − v$', '$∫u du·∫dv$'], 'খ'),
     ('$∫xeˣdx$ = ?', ['$xeˣ + c$', '$eˣ(x − 1) + c$', '$eˣ(x + 1) + c$', '$\\f{x²eˣ}{2} + c$'], 'খ'),
     ('LIATE ক্রমে সবার আগে —', ['বীজগাণিতিক', 'লগারিদমিক', 'সূচকীয়', 'ত্রিকোণমিতিক'], 'খ'),
     ('$∫eˣ(sin x + cos x)dx$ = ?', ['$eˣ cos x + c$', '$eˣ sin x + c$', '$−eˣ sin x + c$', '$eˣ + c$'], 'খ'),
     ('$∫ln x dx$ = ?', ['$\\f{1}{x} + c$', '$x ln x − x + c$', '$x ln x + c$', '$(ln x)² + c$'], 'খ')]
Q += app_mcq_block(app_mcq('10', '10.D', 5))
mcq_block(Q)

h2('৪. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$∫x cos x dx$ (উত্তর: $x sin x + cos x + c$)', '$∫x ln x dx$ (উত্তর: $\\f{x² ln x}{2} − \\f{x²}{4} + c$)', '$∫tan⁻¹x dx$ (উত্তর: $x tan⁻¹x − \\f{1}{2}ln(1 + x²) + c$)',
                 '$∫eˣ(\\f{1}{x} − \\f{1}{x²})dx$ (উত্তর: $\\f{eˣ}{x} + c$)', '$∫x²sin x dx$ (উত্তর: $−x²cos x + 2x sin x + 2cos x + c$)'], 'y', lst='ol')
chk_int(x * sp.cos(x), x * sp.sin(x) + sp.cos(x)); chk_int(x * sp.log(x), x ** 2 * sp.log(x) / 2 - x ** 2 / 4); chk_int(sp.atan(x), x * sp.atan(x) - sp.log(1 + x ** 2) / 2)
chk_int(sp.exp(x) * (1 / x - 1 / x ** 2), sp.exp(x) / x); chk_int(x ** 2 * sp.sin(x), -x ** 2 * sp.cos(x) + 2 * x * sp.sin(x) + 2 * sp.cos(x))
h2('৫. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['ভুল ফাংশনকে $u$ ধরা (LIATE না মানা)', 'দ্বিতীয় অংশে চিহ্ন (−) ভুলে যাওয়া', '$eˣsin x$ জাতীয় প্রশ্নে $I$ দিয়ে সমীকরণ না বানানো'], 'o'),
                  ('এক নজরে', ['$∫u dv = uv − ∫v du$', 'LIATE', '$∫eˣ[f + f′]dx = eˣf + c$', '$∫ln x dx = x ln x − x + c$'], 'g')))
done('10D', 'অংশায়ন পদ্ধতি')
