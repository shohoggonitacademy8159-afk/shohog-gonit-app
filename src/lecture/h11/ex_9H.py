"""অনুশীলনী ৯(H): উচ্চতর ক্রমের অন্তরজ — দ্বিতীয় অন্তরজ ও তার সাহায্যে সম্পর্ক প্রমাণ।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from h11lib import *
X = sp.Symbol('x', positive=True)
d = lambda e, n=1: sp.diff(e, X, n)
eqz = lambda e: sp.simplify(e) == 0

cover('9H', 'উচ্চতর অন্তরজ', 'দ্বিতীয় ও উচ্চতর অন্তরজ, y₁, y₂ সম্পর্কিত প্রমাণ',
      ['দ্বিতীয় অন্তরজ', 'y₁, y₂ চিহ্ন', 'বহুপদীর y₂', 'ত্রিকোণমিতিক ও সূচকীয়', 'সম্পর্ক প্রমাণ'])

h2('১. উচ্চতর অন্তরজ')
para('$y = f(x)$ এর অন্তরজ $\\f{dy}{dx}$ কে আবার অন্তরীকরণ করলে **দ্বিতীয় অন্তরজ** $\\f{d²y}{dx²}$ পাওয়া যায়। সংক্ষেপে $y₁ = \\f{dy}{dx}$, $y₂ = \\f{d²y}{dx²}$, $f″(x)$।')
table(['$y$', '$y₁$', '$y₂$', '$yₙ$'], [['$eᵃˣ$', '$aeᵃˣ$', '$a²eᵃˣ$', '$aⁿeᵃˣ$'], ['$sin ax$', '$a cos ax$', '$−a² sin ax$', '$aⁿsin(ax + \\f{nπ}{2})$'], ['$cos ax$', '$−a sin ax$', '$−a² cos ax$', '$aⁿcos(ax + \\f{nπ}{2})$'],
                                     ['$xᵐ$', '$mxᵐ⁻¹$', '$m(m − 1)xᵐ⁻²$', '—'], ['$ln x$', '$\\f{1}{x}$', '$−\\f{1}{x²}$', '$\\f{(−1)ⁿ⁻¹(n − 1)!}{xⁿ}$']], [20, 22, 25, 33])

h2('২. দ্বিতীয় অন্তরজ নির্ণয়')
f1 = 2 * X ** 3 + 3 * X ** 2 - X; assert d(f1, 2).subs(X, 2) == 30
ex('e', '$y = 2x³ + 3x² − x$ হলে $x = 2$ বিন্দুতে $\\f{d²y}{dx²}$ নির্ণয় কর।', ['$y₁ = 6x² + 6x − 1$', '$y₂ = 12x + 6$', '$x = 2$: $24 + 6$'], '$30$')
ex('e', '$y = −x⁵$ হলে $\\f{d²y}{dx²}$ নির্ণয় কর।', ['$y₁ = −5x⁴$'], '$y₂ = −20x³$')
assert eqz(d(X ** 2 * sp.log(X), 2) - (2 * sp.log(X) + 3))
ex('m', '$y = x² ln x$ হলে $y₂$ নির্ণয় কর।', ['$y₁ = 2x ln x + x² · \\f{1}{x} = 2x ln x + x$', '$y₂ = 2ln x + 2x·\\f{1}{x} + 1$'], '$y₂ = 2ln x + 3$')
assert eqz(d(sp.exp(X) * sp.sin(X), 2) - 2 * sp.exp(X) * sp.cos(X))
ex('m', '$y = eˣ sin x$ হলে $y₂$ নির্ণয় কর।', ['$y₁ = eˣ sin x + eˣ cos x = eˣ(sin x + cos x)$', '$y₂ = eˣ(sin x + cos x) + eˣ(cos x − sin x)$'], '$y₂ = 2eˣ cos x$')

h2('৩. সম্পর্ক প্রমাণ')
A_, B_, m_ = sp.symbols('A B m')
y5 = A_ * sp.cos(m_ * X) + B_ * sp.sin(m_ * X); assert eqz(d(y5, 2) + m_ ** 2 * y5)
ex('m', '$y = A cos mx + B sin mx$ হলে দেখাও যে, $y₂ + m²y = 0$।', ['$y₁ = −Am sin mx + Bm cos mx$', '$y₂ = −Am² cos mx − Bm² sin mx = −m²(A cos mx + B sin mx) = −m²y$'], '$y₂ + m²y = 0$ (দেখানো হলো)')
y6 = sp.exp(2 * X) * (A_ + B_ * X); assert eqz(d(y6, 2) - 4 * d(y6) + 4 * y6)
ex('m', '$y = e²ˣ(A + Bx)$ হলে দেখাও যে, $y₂ − 4y₁ + 4y = 0$।',
   ['$y₁ = 2e²ˣ(A + Bx) + Be²ˣ = 2y + Be²ˣ$ ⋯ (i)', '$y₂ = 2y₁ + 2Be²ˣ$ ⋯ (ii)', '(i) থেকে $Be²ˣ = y₁ − 2y$; (ii) এ বসিয়ে: $y₂ = 2y₁ + 2(y₁ − 2y) = 4y₁ − 4y$'], '$y₂ − 4y₁ + 4y = 0$ (দেখানো হলো)')
y7 = sp.asin(X) ** 2 if False else None
ex('h', '$y = sin⁻¹x$ হলে দেখাও যে, $(1 − x²)y₂ − xy₁ = 0$।', ['$y₁ = \\f{1}{√(1 − x²)}$ ⇒ $√(1 − x²)·y₁ = 1$ ⇒ বর্গ করে $(1 − x²)y₁² = 1$',
                                                               'আবার অন্তরজ: $(1 − x²)·2y₁y₂ − 2xy₁² = 0$', '$2y₁$ দিয়ে ভাগ: $(1 − x²)y₂ − xy₁ = 0$'], 'দেখানো হলো')
Xs = sp.Symbol('x'); ys = sp.asin(Xs); assert eqz(((1 - Xs ** 2) * sp.diff(ys, Xs, 2) - Xs * sp.diff(ys, Xs)).subs(Xs, sp.Rational(1, 3)))
y8 = sp.log(X) / X
ex('m', '$y = \\f{ln x}{x}$ হলে দেখাও যে, $x²y₂ + 3xy₁ + y = 0$।', ['$xy = ln x$ ⇒ অন্তরজ: $xy₁ + y = \\f{1}{x}$ ⇒ $x²y₁ + xy = 1$', 'আবার অন্তরজ: $x²y₂ + 2xy₁ + xy₁ + y = 0$'], '$x²y₂ + 3xy₁ + y = 0$ (দেখানো হলো)')
assert eqz(X ** 2 * d(y8, 2) + 3 * X * d(y8) + y8)

h2('৪. বহুনির্বাচনি অনুশীলন')
Q = [('$y = x³$ হলে $y₂$ = ?', ['$3x²$', '$6x$', '$6$', '$x$'], 'খ'),
     ('$y = sin x$ হলে $y₂ + y$ = ?', ['$2sin x$', '$0$', '$cos x$', '$1$'], 'খ'),
     ('$y = e³ˣ$ হলে $y₂$ = ?', ['$3e³ˣ$', '$9e³ˣ$', '$e³ˣ$', '$6e³ˣ$'], 'খ'),
     ('$y = ln x$ হলে $y₂$ = ?', ['$\\f{1}{x}$', '$−\\f{1}{x²}$', '$\\f{1}{x²}$', '$ln x$'], 'খ'),
     ('$y = ax² + bx + c$ হলে $y₂$ = ?', ['$2a$', '$2ax + b$', '$a$', '$0$'], 'ক')]
Q += app_mcq_block(app_mcq('9', '9.H', 5))
mcq_block(Q)

h2('৫. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$y = 3x³ − 2x² + 2x$ হলে $x = 2$ এ $y₂$ (উত্তর: $32$)', '$y = x eˣ$ হলে $y₂$ (উত্তর: $eˣ(x + 2)$)', '$y = tan x$ হলে দেখাও যে, $y₂ = 2y(1 + y²)$',
                 '$y = a cos(ln x) + b sin(ln x)$ হলে দেখাও যে, $x²y₂ + xy₁ + y = 0$', '$y = (sin⁻¹x)²$ হলে দেখাও যে, $(1 − x²)y₂ − xy₁ = 2$'], 'y', lst='ol')
assert d(3 * X ** 3 - 2 * X ** 2 + 2 * X, 2).subs(X, 2) == 32 and eqz(d(X * sp.exp(X), 2) - sp.exp(X) * (X + 2)) and eqz(d(sp.tan(X), 2) - 2 * sp.tan(X) * (1 + sp.tan(X) ** 2))
yb = A_ * sp.cos(sp.log(X)) + B_ * sp.sin(sp.log(X)); assert eqz(X ** 2 * d(yb, 2) + X * d(yb) + yb)
yc = sp.asin(Xs) ** 2; assert abs(float(((1 - Xs ** 2) * sp.diff(yc, Xs, 2) - Xs * sp.diff(yc, Xs) - 2).subs(Xs, 0.37))) < 1e-12
h2('৬. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['$y₂$ বের করতে $y₁$ এর ভুল সরলীকরণ', 'প্রমাণে $y₁$ কে $y$ এর মাধ্যমে না লেখা', 'বর্গ করার কৌশল ($sin⁻¹x$ জাতীয়) না জানা'], 'o'),
                  ('এক নজরে', ['$y₂ = \\f{d}{dx}(\\f{dy}{dx})$', '$(sin ax)″ = −a²sin ax$', '$(eᵃˣ)″ = a²eᵃˣ$', 'প্রমাণ: ধ্রুবক বাদ দিতে $y, y₁, y₂$ মিলিয়ে দেখো'], 'g')))
done('9H', 'উচ্চতর অন্তরজ')
