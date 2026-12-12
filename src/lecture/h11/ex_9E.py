"""অনুশীলনী ৯(E): সংযোজিত ফাংশনের অন্তরজ (শৃঙ্খল নিয়ম)।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from h11lib import *
X = sp.Symbol('x', positive=True)
d = lambda e: sp.diff(e, X)
eqz = lambda a_, b_: sp.simplify(a_ - b_) == 0

cover('9E', 'শৃঙ্খল নিয়ম', 'সংযোজিত ফাংশনের অন্তরজ: (ax + b)ⁿ, sin(f(x)), e^f(x), ln f(x)',
      ['শৃঙ্খল নিয়ম', '(ax + b)ⁿ', 'ত্রিকোণমিতিক সংযোজিত', 'সূচকীয় ও লগারিদমিক', 'একাধিক স্তর'])

h2('১. শৃঙ্খল নিয়ম')
fml('$y = f(u)$ এবং $u = g(x)$ হলে $\\f{dy}{dx} = \\f{dy}{du}·\\f{du}{dx}$', 'বাইরের ফাংশনের অন্তরজ (ভেতরটা অপরিবর্তিত রেখে) × ভেতরের ফাংশনের অন্তরজ')
table(['ফাংশন', 'অন্তরজ'], [['$(ax + b)ⁿ$', '$na(ax + b)ⁿ⁻¹$'], ['$sin(f(x))$', '$cos(f(x))·f′(x)$'], ['$cos(f(x))$', '$−sin(f(x))·f′(x)$'], ['$e^{f(x)}$'.replace('^{f(x)}', 'ᶠ⁽ˣ⁾'), '$eᶠ⁽ˣ⁾·f′(x)$'],
                             ['$ln f(x)$', '$\\f{f′(x)}{f(x)}$'], ['$√f(x)$', '$\\f{f′(x)}{2√f(x)}$'], ['$[f(x)]ⁿ$', '$n[f(x)]ⁿ⁻¹f′(x)$']], [45, 55])

h2('২. উদাহরণ')
assert eqz(d((-3 * X + 2) ** 4), -12 * (-3 * X + 2) ** 3)
ex('e', '$\\f{d}{dx}(2 − 3x)⁴$ নির্ণয় কর।', ['$= 4(2 − 3x)³·(−3)$'], '$−12(2 − 3x)³$')
assert eqz(d(sp.sqrt(X ** 2 + 1)), X / sp.sqrt(X ** 2 + 1))
ex('e', '$\\f{d}{dx}√(x² + 1)$ নির্ণয় কর।', ['$= \\f{1}{2√(x² + 1)}·2x$'], '$\\f{x}{√(x² + 1)}$')
assert eqz(d(sp.sin(3 * X + 2)), 3 * sp.cos(3 * X + 2))
ex('e', '$\\f{d}{dx}sin(3x + 2)$ নির্ণয় কর।', ['$= cos(3x + 2)·3$'], '$3cos(3x + 2)$')
assert eqz(d(sp.cos(X) ** 3), -3 * sp.cos(X) ** 2 * sp.sin(X))
ex('e', '$\\f{d}{dx}(cos³x)$ নির্ণয় কর।', ['$cos³x = (cos x)³$ ⇒ $= 3cos²x·(−sin x)$'], '$−3cos²x sin x$')
assert eqz(d(sp.log(sp.cos(X))), -sp.tan(X))
ex('e', '$\\f{d}{dx}ln(cos x)$ নির্ণয় কর।', ['$= \\f{1}{cos x}·(−sin x)$'], '$−tan x$')
assert d(sp.log(4 * X ** 2 + 1)).subs(X, 1) == sp.Rational(8, 5)
ex('e', "$f(x) = ln(4x² + 1)$ হলে $f′(1)$ নির্ণয় কর।", ["$f′(x) = \\f{8x}{4x² + 1}$", "$f′(1) = \\f{8}{5}$"], '$\\f{8}{5}$')
assert eqz(d(sp.exp(sp.sin(X))), sp.exp(sp.sin(X)) * sp.cos(X))
ex('m', '$\\f{d}{dx}(e^{sin x})$ নির্ণয় কর।'.replace('e^{sin x}', 'eˢⁱⁿ ˣ'), ['$= eˢⁱⁿ ˣ·cos x$'], '$cos x·eˢⁱⁿ ˣ$')
assert eqz(d(sp.sin(sp.sqrt(X)) ** 2), sp.sin(2 * sp.sqrt(X)) / (2 * sp.sqrt(X)))
ex('h', '$\\f{d}{dx}sin²(√x)$ নির্ণয় কর।', ['তিন স্তর: বর্গ → sin → √', '$= 2sin(√x)·cos(√x)·\\f{1}{2√x} = \\f{sin(2√x)}{2√x}$'], '$\\f{sin 2√x}{2√x}$')
assert eqz(d(sp.log(X + sp.sqrt(X ** 2 + 1))), 1 / sp.sqrt(X ** 2 + 1))
ex('h', '$\\f{d}{dx}ln(x + √(x² + 1))$ নির্ণয় কর।', ['$= \\f{1}{x + √(x² + 1)}·(1 + \\f{x}{√(x² + 1)})$', '$= \\f{1}{x + √(x² + 1)}·\\f{√(x² + 1) + x}{√(x² + 1)}$'], '$\\f{1}{√(x² + 1)}$')

h2('৩. বহুনির্বাচনি অনুশীলন')
Q = [('$\\f{d}{dx}(5x + 1)³$ = ?', ['$3(5x + 1)²$', '$15(5x + 1)²$', '$5(5x + 1)²$', '$15(5x + 1)³$'], 'খ'),
     ('$\\f{d}{dx}(e²ˣ)$ = ?', ['$e²ˣ$', '$2e²ˣ$', '$2xe²ˣ$', '$\\f{e²ˣ}{2}$'], 'খ'),
     ('$\\f{d}{dx}cos 3x$ = ?', ['$3sin 3x$', '$−3sin 3x$', '$−sin 3x$', '$sin 3x$'], 'খ'),
     ('$\\f{d}{dx}ln(sin x)$ = ?', ['$cot x$', '$tan x$', '$\\f{1}{sin x}$', '$−cot x$'], 'ক'),
     ('$f(x) = cos 3x$ হলে $f′(0)$ = ?', ['$3$', '$0$', '$−3$', '$1$'], 'খ')]
Q += app_mcq_block(app_mcq('9', '9.E', 5))
mcq_block(Q)

h2('৪. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$\\f{d}{dx}(x² + 3x)⁵$ (উত্তর: $5(x² + 3x)⁴(2x + 3)$)', '$\\f{d}{dx}tan(x²)$ (উত্তর: $2x sec²(x²)$)', '$\\f{d}{dx}e^{−x²}$ (উত্তর: $−2xe^{−x²}$)'.replace('e^{−x²}', 'e⁻ˣ²'),
                 '$\\f{d}{dx}ln(sec x + tan x)$ (উত্তর: $sec x$)', '$\\f{d}{dx}√(sin x)$ (উত্তর: $\\f{cos x}{2√(sin x)}$)'], 'y', lst='ol')
assert eqz(d(sp.log(sp.sec(X) + sp.tan(X))), sp.sec(X))
h2('৫. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['ভেতরের ফাংশনের অন্তরজ দিয়ে গুণ করতে ভুলে যাওয়া', '$sin²x$ ও $sin x²$ গুলিয়ে ফেলা', 'বাইরের অন্তরজ নেওয়ার সময় ভেতরটা বদলে ফেলা'], 'o'),
                  ('এক নজরে', ['$\\f{dy}{dx} = \\f{dy}{du}·\\f{du}{dx}$', '$(ax + b)ⁿ → na(ax + b)ⁿ⁻¹$', '$ln f → \\f{f′}{f}$', '$eᶠ → eᶠ·f′$'], 'g')))
done('9E', 'শৃঙ্খল নিয়ম')
