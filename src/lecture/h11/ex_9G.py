"""অনুশীলনী ৯(G): অব্যক্ত (implicit) ও পরামিতিক (parametric) ফাংশনের অন্তরজ।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from h11lib import *
X, Yv, T = sp.symbols('x y t')
def impl(F_): return sp.simplify(-sp.diff(F_, X) / sp.diff(F_, Yv))

cover('9G', 'অব্যক্ত ও পরামিতিক অন্তরীকরণ', 'অব্যক্ত ফাংশন, পরামিতিক সমীকরণ ও বিন্দুতে ঢাল',
      ['অব্যক্ত ফাংশন', 'xy, x²y² জাতীয় পদ', 'পরামিতিক আকার', 'বিন্দুতে মান', 'প্রমাণ'])

h2('১. অব্যক্ত ফাংশন')
para('$y$ কে আলাদা করে $x$ এর মাধ্যমে প্রকাশ না করেই উভয়পক্ষের $x$ সাপেক্ষে অন্তরজ নেওয়া হয়; $y$ যুক্ত পদের অন্তরজে শৃঙ্খল নিয়মে $\\f{dy}{dx}$ গুণ হয়।')
fml('$\\f{d}{dx}(y²) = 2y\\f{dy}{dx}$; \u00a0 $\\f{d}{dx}(xy) = x\\f{dy}{dx} + y$; \u00a0 $\\f{d}{dx}(sin y) = cos y\\f{dy}{dx}$')
assert sp.simplify(impl(X ** 2 + Yv ** 2 - 25) + X / Yv) == 0
ex('e', '$x² + y² = 25$ হলে $\\f{dy}{dx}$ নির্ণয় কর এবং $(3, −4)$ বিন্দুতে মান বের কর।', ['$2x + 2y\\f{dy}{dx} = 0$ ⇒ $\\f{dy}{dx} = −\\f{x}{y}$', '$(3, −4)$: $−\\f{3}{−4} = \\f{3}{4}$'], '$−\\f{x}{y}$; $\\f{3}{4}$')
r2 = impl(X ** 3 + Yv ** 3 - 3 * X * Yv); assert sp.simplify(r2 - (Yv - X ** 2) / (Yv ** 2 - X)) == 0
ex('m', '$x³ + y³ = 3xy$ হলে $\\f{dy}{dx}$ নির্ণয় কর।', ['$3x² + 3y²\\f{dy}{dx} = 3(x\\f{dy}{dx} + y)$', '$(y² − x)\\f{dy}{dx} = y − x²$'], '$\\f{dy}{dx} = \\f{y − x²}{y² − x}$')
r3 = impl(4 * X ** 2 + Yv ** 2 - 68); assert r3.subs({X: 4, Yv: 2}) == -8
ex('e', '$4x² + y² = 68$ বক্ররেখার $(4, 2)$ বিন্দুতে $\\f{dy}{dx}$ নির্ণয় কর।', ['$8x + 2y\\f{dy}{dx} = 0$ ⇒ $\\f{dy}{dx} = −\\f{4x}{y}$', '$(4, 2)$: $−\\f{16}{2}$'], '$−8$')
r4 = impl(X * Yv - sp.exp(X - Yv)) if False else None
ex('m', '$eˣʸ = x + y$ হলে $\\f{dy}{dx}$ নির্ণয় কর।'.replace('eˣʸ', 'e^{xy}').replace('e^{xy}', 'eˣʸ'), ['$eˣʸ(x\\f{dy}{dx} + y) = 1 + \\f{dy}{dx}$', '$(xeˣʸ − 1)\\f{dy}{dx} = 1 − yeˣʸ$'], '$\\f{dy}{dx} = \\f{1 − yeˣʸ}{xeˣʸ − 1}$')
assert sp.simplify(impl(sp.exp(X * Yv) - X - Yv) - (1 - Yv * sp.exp(X * Yv)) / (X * sp.exp(X * Yv) - 1)) == 0
ex('m', '$y = x + \\f{1}{y}$ হলে দেখাও যে, $\\f{dy}{dx} = \\f{y²}{y² + 1}$।', ['$\\f{dy}{dx} = 1 − \\f{1}{y²}\\f{dy}{dx}$', '$(1 + \\f{1}{y²})\\f{dy}{dx} = 1$ ⇒ $\\f{y² + 1}{y²}\\f{dy}{dx} = 1$'], '$\\f{dy}{dx} = \\f{y²}{y² + 1}$ (দেখানো হলো)')
assert sp.simplify(impl(Yv - X - 1 / Yv) - Yv ** 2 / (Yv ** 2 + 1)) == 0

h2('২. পরামিতিক ফাংশন')
fml('$x = f(t)$, $y = g(t)$ হলে $\\f{dy}{dx} = \\f{dy/dt}{dx/dt}$')
ex('e', '$x = 4t²$, $y = 8t$ হলে $t = −4$ বিন্দুতে $\\f{dy}{dx}$ নির্ণয় কর।', ['$\\f{dx}{dt} = 8t$, $\\f{dy}{dt} = 8$ ⇒ $\\f{dy}{dx} = \\f{1}{t}$', '$t = −4$: $−\\f{1}{4}$'], '$−\\f{1}{4}$')
ex('m', '$x = a cosθ$, $y = b sinθ$ হলে $\\f{dy}{dx}$ নির্ণয় কর।', ['$\\f{dx}{dθ} = −a sinθ$, $\\f{dy}{dθ} = b cosθ$'], '$\\f{dy}{dx} = −\\f{b}{a}cotθ$')
a_, th = sp.symbols('a theta', positive=True)
dydx = sp.simplify(sp.diff(a_ * (1 - sp.cos(th)), th) / sp.diff(a_ * (th - sp.sin(th)), th)); assert all(abs(float((dydx - sp.cot(th / 2)).subs({th: v, a_: 2}))) < 1e-12 for v in (0.3, 1.1, 2.5))
ex('m', '$x = a(θ − sinθ)$, $y = a(1 − cosθ)$ হলে দেখাও যে, $\\f{dy}{dx} = cot\\f{θ}{2}$।', ['$\\f{dx}{dθ} = a(1 − cosθ) = 2a sin²\\f{θ}{2}$', '$\\f{dy}{dθ} = a sinθ = 2a sin\\f{θ}{2}cos\\f{θ}{2}$', '$\\f{dy}{dx} = \\f{2a sin\\f{θ}{2}cos\\f{θ}{2}}{2a sin²\\f{θ}{2}}$'], '$cot\\f{θ}{2}$ (দেখানো হলো)')
dydx2 = sp.simplify(sp.diff(a_ * sp.sin(th) ** 3, th) / sp.diff(a_ * sp.cos(th) ** 3, th)); assert all(abs(float((dydx2 + sp.tan(th)).subs({th: v, a_: 2}))) < 1e-12 for v in (0.3, 1.1, 2.5))
ex('m', '$x = a cos³t$, $y = a sin³t$ হলে $\\f{dy}{dx}$ নির্ণয় কর।', ['$\\f{dx}{dt} = −3a cos²t sin t$, $\\f{dy}{dt} = 3a sin²t cos t$'], '$\\f{dy}{dx} = −tan t$')

h2('৩. বহুনির্বাচনি অনুশীলন')
Q = [('$xy = 3$ হলে $\\f{dy}{dx}$ = ?', ['$\\f{y}{x}$', '$−\\f{y}{x}$', '$\\f{x}{y}$', '$−3$'], 'খ'),
     ('$x = t²$, $y = 2t$ হলে $\\f{dy}{dx}$ = ?', ['$t$', '$\\f{1}{t}$', '$2t$', '$\\f{2}{t}$'], 'খ'),
     ('$\\f{d}{dx}(y³)$ = ?', ['$3y²$', '$3y²\\f{dy}{dx}$', '$y³\\f{dy}{dx}$', '$3y$'], 'খ'),
     ('$x² + y² = 25$ এর $(3, 4)$ বিন্দুতে $\\f{dy}{dx}$ —', ['$\\f{3}{4}$', '$−\\f{3}{4}$', '$\\f{4}{3}$', '$−\\f{4}{3}$'], 'খ'),
     ('পরামিতিক আকারে $\\f{dy}{dx}$ = ?', ['$\\f{dx/dt}{dy/dt}$', '$\\f{dy/dt}{dx/dt}$', '$\\f{dy}{dt}·\\f{dx}{dt}$', '$\\f{dt}{dx}$'], 'খ')]
Q += app_mcq_block(app_mcq('9', '9.G', 5))
mcq_block(Q)

h2('৪. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$x² + xy + y² = 7$ হলে $\\f{dy}{dx}$ (উত্তর: $−\\f{2x + y}{x + 2y}$)', '$sin(x + y) = y$ হলে $\\f{dy}{dx}$ (উত্তর: $\\f{cos(x + y)}{1 − cos(x + y)}$)', '$x = 5t$, $y = t²$ হলে $t = −2$ এ $\\f{dy}{dx}$ (উত্তর: $−\\f{4}{5}$)',
                 '$x = \\f{3at}{1 + t²}$ নয়, বরং $x = at²$, $y = 2at$ হলে $\\f{dy}{dx}$ (উত্তর: $\\f{1}{t}$)'.replace('$x = \\f{3at}{1 + t²}$ নয়, বরং ', ''), '$x = sec θ$, $y = tan θ$ হলে $\\f{dy}{dx}$ (উত্তর: $cosec θ$)'], 'y', lst='ol')
assert sp.simplify(impl(X ** 2 + X * Yv + Yv ** 2 - 7) + (2 * X + Yv) / (X + 2 * Yv)) == 0 and sp.simplify(impl(sp.sin(X + Yv) - Yv) - sp.cos(X + Yv) / (1 - sp.cos(X + Yv))) == 0
assert all(abs(float((sp.diff(sp.tan(th), th) / sp.diff(sp.sec(th), th) - 1 / sp.sin(th)).subs(th, v))) < 1e-12 for v in (0.3, 1.1, 2.5))
h2('৫. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['$y$ এর পদের অন্তরজে $\\f{dy}{dx}$ গুণ করতে ভুলে যাওয়া', '$xy$ পদে গুণফলের নিয়ম না মানা', 'পরামিতিকে লব-হর উল্টে ফেলা', 'বিন্দুতে মান বসাতে $x, y$ গুলিয়ে ফেলা'], 'o'),
                  ('এক নজরে', ['$(y²)′ = 2y·y′$', '$(xy)′ = xy′ + y$', '$\\f{dy}{dx} = \\f{dy/dt}{dx/dt}$'], 'g')))
done('9G', 'অব্যক্ত ও পরামিতিক অন্তরীকরণ')
