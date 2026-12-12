"""অনুশীলনী ৯(D): গুণফল ও ভাগফলের অন্তরজ।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from h11lib import *
X = sp.Symbol('x', positive=True)
d = lambda e: sp.diff(e, X)
eqz = lambda a_, b_: sp.simplify(a_ - b_) == 0

cover('9D', 'গুণফল ও ভাগফলের অন্তরজ', 'uv ও u/v এর সূত্র, প্রয়োগ ও সরলীকরণ',
      ['গুণফলের সূত্র', 'তিনটি গুণফল', 'ভাগফলের সূত্র', 'ত্রিকোণমিতিক ভাগফল', 'মান নির্ণয়'])

h2('১. সূত্র')
fml('$\\f{d}{dx}(uv) = u\\f{dv}{dx} + v\\f{du}{dx}$', 'প্রথমটি × দ্বিতীয়টির অন্তরজ + দ্বিতীয়টি × প্রথমটির অন্তরজ; তিনটির জন্য $(uvw)′ = u′vw + uv′w + uvw′$')
fml('$\\f{d}{dx}(\\f{u}{v}) = \\f{v\\f{du}{dx} − u\\f{dv}{dx}}{v²}$', 'হর × লবের অন্তরজ − লব × হরের অন্তরজ, সব ভাগ হরের বর্গ — বিয়োগের ক্রম উল্টাবে না')

h2('২. গুণফলের অন্তরজ')
assert eqz(d(X * sp.log(X)), sp.log(X) + 1)
ex('e', '$\\f{d}{dx}(x ln x)$ নির্ণয় কর।', ['$u = x$, $v = ln x$', '$= x·\\f{1}{x} + ln x·1$'], '$1 + ln x$')
assert eqz(d(X ** 3 * sp.exp(X)), X ** 2 * sp.exp(X) * (X + 3))
ex('e', '$\\f{d}{dx}(x³eˣ)$ নির্ণয় কর।', ['$= x³eˣ + eˣ·3x²$'], '$x²eˣ(x + 3)$')
assert eqz(d(sp.exp(X) * sp.sin(X)), sp.exp(X) * (sp.sin(X) + sp.cos(X)))
ex('e', '$\\f{d}{dx}(eˣ sin x)$ নির্ণয় কর।', ['$= eˣ cos x + sin x·eˣ$'], '$eˣ(sin x + cos x)$')
f4 = (X - 1) * (X + 3); assert d(f4).subs(X, -3) == -4
ex('e', "$f(x) = (x − 1)(x + 3)$ হলে $f′(−3)$ নির্ণয় কর।", ["$f′(x) = (x − 1)·1 + (x + 3)·1 = 2x + 2$", "$f′(−3) = −6 + 2$"], '$−4$')
assert eqz(d(X ** 2 * sp.sin(X) * sp.log(X)), 2 * X * sp.sin(X) * sp.log(X) + X ** 2 * sp.cos(X) * sp.log(X) + X * sp.sin(X))
ex('m', '$\\f{d}{dx}(x² sin x ln x)$ নির্ণয় কর।', ["$(uvw)′ = u′vw + uv′w + uvw′$", '$= 2x·sin x·ln x + x²·cos x·ln x + x² sin x·\\f{1}{x}$'], '$2x sin x ln x + x² cos x ln x + x sin x$')

h2('৩. ভাগফলের অন্তরজ')
assert eqz(d(sp.sin(X) / X), (X * sp.cos(X) - sp.sin(X)) / X ** 2)
ex('e', '$\\f{d}{dx}(\\f{sin x}{x})$ নির্ণয় কর।', ['$= \\f{x·cos x − sin x·1}{x²}$'], '$\\f{x cos x − sin x}{x²}$')
assert eqz(d((X ** 2 + 1) / (X - 1)), (X ** 2 - 2 * X - 1) / (X - 1) ** 2)
ex('e', '$\\f{d}{dx}(\\f{x² + 1}{x − 1})$ নির্ণয় কর।', ['$= \\f{(x − 1)·2x − (x² + 1)·1}{(x − 1)²} = \\f{2x² − 2x − x² − 1}{(x − 1)²}$'], '$\\f{x² − 2x − 1}{(x − 1)²}$')
assert eqz(d((1 - sp.cos(X)) / sp.sin(X)), 1 / (1 + sp.cos(X)))
ex('m', '$\\f{d}{dx}(\\f{1 − cos x}{sin x})$ নির্ণয় কর।', ['$= \\f{sin x·sin x − (1 − cos x)·cos x}{sin²x} = \\f{sin²x − cos x + cos²x}{sin²x}$', '$= \\f{1 − cos x}{1 − cos²x} = \\f{1 − cos x}{(1 − cos x)(1 + cos x)}$'], '$\\f{1}{1 + cos x}$')
assert eqz(d(sp.exp(X) / (1 + sp.exp(X))), sp.exp(X) / (1 + sp.exp(X)) ** 2)
ex('m', '$\\f{d}{dx}(\\f{eˣ}{1 + eˣ})$ নির্ণয় কর।', ['$= \\f{(1 + eˣ)eˣ − eˣ·eˣ}{(1 + eˣ)²}$'], '$\\f{eˣ}{(1 + eˣ)²}$')
assert eqz(d(sp.tan(X)), sp.sec(X) ** 2)
ex('m', '$tan x = \\f{sin x}{cos x}$ লিখে দেখাও যে, $\\f{d}{dx}(tan x) = sec²x$।', ['$= \\f{cos x·cos x − sin x·(−sin x)}{cos²x} = \\f{cos²x + sin²x}{cos²x} = \\f{1}{cos²x}$'], '$sec²x$ (দেখানো হলো)')

h2('৪. বহুনির্বাচনি অনুশীলন')
Q = [('$\\f{d}{dx}(x eˣ)$ = ?', ['$eˣ$', '$eˣ(1 + x)$', '$xeˣ⁻¹$', '$eˣ(x − 1)$'], 'খ'),
     ('$\\f{d}{dx}(\\f{1}{x})$ ভাগফলের নিয়মে = ?', ['$\\f{1}{x²}$', '$−\\f{1}{x²}$', '$ln x$', '$0$'], 'খ'),
     ('$\\f{d}{dx}(x sin x)$ = ?', ['$cos x$', '$x cos x$', '$sin x + x cos x$', '$sin x − x cos x$'], 'গ'),
     ('$\\f{d}{dx}(\\f{u}{v})$ এর হরে থাকে —', ['$v$', '$u²$', '$v²$', '$uv$'], 'গ'),
     ("$f(x) = (x + 3)(x + 4)$ হলে $f′(−1)$ = ?", ['$6$', '$5$', '$7$', '$12$'], 'খ')]
assert d((X + 3) * (X + 4)).subs(X, -1) == 5
Q += app_mcq_block(app_mcq('9', '9.D', 5))
mcq_block(Q)

h2('৫. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$\\f{d}{dx}(x² cos x)$ (উত্তর: $2x cos x − x² sin x$)', '$\\f{d}{dx}(\\f{ln x}{x})$ (উত্তর: $\\f{1 − ln x}{x²}$)', '$\\f{d}{dx}(\\f{x}{1 + x²})$ (উত্তর: $\\f{1 − x²}{(1 + x²)²}$)',
                 '$\\f{d}{dx}(eˣ ln x)$ (উত্তর: $eˣ(ln x + \\f{1}{x})$)', '$\\f{d}{dx}(\\f{1 + sin x}{1 − sin x})$ (উত্তর: $\\f{2cos x}{(1 − sin x)²}$)'], 'y', lst='ol')
assert eqz(d(sp.log(X) / X), (1 - sp.log(X)) / X ** 2) and eqz(d(X / (1 + X ** 2)), (1 - X ** 2) / (1 + X ** 2) ** 2) and eqz(d((1 + sp.sin(X)) / (1 - sp.sin(X))), 2 * sp.cos(X) / (1 - sp.sin(X)) ** 2)
h2('৬. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['$(uv)′ = u′v′$ লেখা', 'ভাগফলে লবের দুই পদের ক্রম উল্টানো', 'হরের বর্গ দিতে ভুলে যাওয়া', 'উত্তর সরল না করা'], 'o'),
                  ('এক নজরে', ['$(uv)′ = uv′ + vu′$', '$(\\f{u}{v})′ = \\f{vu′ − uv′}{v²}$', '$(uvw)′ = u′vw + uv′w + uvw′$'], 'g')))
done('9D', 'গুণফল ও ভাগফলের অন্তরজ')
