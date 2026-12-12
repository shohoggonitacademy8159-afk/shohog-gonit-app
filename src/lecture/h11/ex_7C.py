"""অনুশীলনী ৭(C): গুণিতক কোণের ত্রিকোণমিতিক অনুপাত।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h11lib import *
from _t7 import *
s, co, tn, ct = sp.sin, sp.cos, sp.tan, sp.cot

cover('7C', 'গুণিতক কোণ', '2A ও 3A কোণের অনুপাতকে A এর অনুপাতে প্রকাশ',
      ['sin 2A, cos 2A', 'tan 2A', 'sin 3A, cos 3A', '18°, 36° এর মান', 'অভেদ প্রমাণ'])

h2('১. দ্বিগুণ কোণের সূত্র')
fml('$sin 2A = 2sinA cosA = \\f{2tanA}{1 + tan²A}$', '')
fml('$cos 2A = cos²A − sin²A = 2cos²A − 1 = 1 − 2sin²A = \\f{1 − tan²A}{1 + tan²A}$', 'চারটি রূপ — প্রশ্ন দেখে সুবিধামতো বেছে নাও')
fml('$tan 2A = \\f{2tanA}{1 − tan²A}$', '')
fml('$1 + cos 2A = 2cos²A$,   $1 − cos 2A = 2sin²A$', 'বর্গমূল সরাতে খুব কাজের')
h2('২. ত্রিগুণ কোণের সূত্র')
fml('$sin 3A = 3sinA − 4sin³A$,   $cos 3A = 4cos³A − 3cosA$', '')
fml('$tan 3A = \\f{3tanA − tan³A}{1 − 3tan²A}$', '')
for f_, g_ in [(s(2 * A), 2 * tn(A) / (1 + tn(A) ** 2)), (co(2 * A), (1 - tn(A) ** 2) / (1 + tn(A) ** 2)), (tn(2 * A), 2 * tn(A) / (1 - tn(A) ** 2)), (s(3 * A), 3 * s(A) - 4 * s(A) ** 3),
               (co(3 * A), 4 * co(A) ** 3 - 3 * co(A)), (tn(3 * A), (3 * tn(A) - tn(A) ** 3) / (1 - 3 * tn(A) ** 2))]: eq(f_, g_, syms=(A,))
box('বিশেষ মান', ['$sin 18° = cos 72° = \\f{√5 − 1}{4}$', '$cos 36° = sin 54° = \\f{√5 + 1}{4}$'], 'y')
val(s(dg(18)), (sp.sqrt(5) - 1) / 4); val(co(dg(36)), (sp.sqrt(5) + 1) / 4)

h2('৩. উদাহরণ')
assert 2 * sp.Rational(24, 25) ** 2 - 1 == sp.Rational(527, 625)
ex('e', '$A$ সূক্ষ্মকোণ ও $cos A = \\f{24}{25}$ হলে $cos 2A$ নির্ণয় কর।', ['$cos 2A = 2cos²A − 1 = 2·\\f{576}{625} − 1$'], '$\\f{527}{625}$')
assert sp.Rational(6, -8) == -sp.Rational(3, 4)
ex('e', '$tan A = 3$ হলে $tan 2A$ নির্ণয় কর।', ['$tan 2A = \\f{2·3}{1 − 9} = \\f{6}{−8}$'], '$−\\f{3}{4}$')
eq((1 - co(2 * A)) / s(2 * A), tn(A), syms=(A,))
ex('e', 'প্রমাণ কর: $\\f{1 − cos 2A}{sin 2A} = tan A$', ['$= \\f{2sin²A}{2sinA cosA} = \\f{sinA}{cosA}$'], 'প্রমাণিত')
eq(co(A) ** 4 - s(A) ** 4, co(2 * A), syms=(A,))
ex('e', 'প্রমাণ কর: $cos⁴A − sin⁴A = cos 2A$', ['$= (cos²A + sin²A)(cos²A − sin²A) = 1·cos 2A$'], 'প্রমাণিত')
for a0 in (0.1, 0.7, 1.4): val(sp.sqrt(2 + 2 * co(2 * a0)), 2 * co(a0))
ex('m', 'প্রমাণ কর: $√(2 + 2cos 2A) = 2cos A$ \u00a0 ($A$ সূক্ষ্মকোণ)', ['$2 + 2cos2A = 2(1 + cos2A) = 2·2cos²A = 4cos²A$', '$√(4cos²A) = 2cosA$ ($A$ সূক্ষ্মকোণ বলে $cosA > 0$)'], 'প্রমাণিত')
cA = sp.Rational(36, 85); sA = sp.sqrt(1 - cA ** 2); assert sA == sp.Rational(77, 85); assert 3 * sA - 4 * sA ** 3 == sp.Rational(3 * 77 * 85 ** 2 - 4 * 77 ** 3, 85 ** 3)
v3 = 3 * sA - 4 * sA ** 3
ex('m', '$A$ সূক্ষ্মকোণ ও $cos A = \\f{36}{85}$ হলে $sin 3A$ নির্ণয় কর।', ['$sin A = √(1 − \\f{1296}{7225}) = \\f{77}{85}$', f'$sin 3A = 3·\\f{{77}}{{85}} − 4·(\\f{{77}}{{85}})³ = \\f{{231}}{{85}} − \\f{{1826132}}{{614125}}$'], f'$−\\f{{{-sp.numer(v3)}}}{{{sp.denom(v3)}}}$')
assert 4 * 77 ** 3 == 1826132 and 231 * 7225 == 1668975
eq(s(3 * A) / s(A) - co(3 * A) / co(A), sp.Integer(2), syms=(A,))
ex('m', 'প্রমাণ কর: $\\f{sin 3A}{sin A} − \\f{cos 3A}{cos A} = 2$', ['$= \\f{sin3A cosA − cos3A sinA}{sinA cosA} = \\f{sin(3A − A)}{sinA cosA}$', '$= \\f{sin 2A}{\\f{1}{2}sin 2A}$'], '$2$ (প্রমাণিত)')
val(co(dg(20)) * co(dg(40)) * co(dg(80)), sp.Rational(1, 8))
ex('h', 'প্রমাণ কর: $cos 20° cos 40° cos 80° = \\f{1}{8}$', ['$2sin20°$ দিয়ে গুণ ও ভাগ: $2sin20° cos20° = sin40°$', 'আবার $2sin40°cos40° = sin80°$, $2sin80°cos80° = sin160°$', 'রাশি $= \\f{sin 160°}{8sin 20°} = \\f{sin(180° − 20°)}{8 sin 20°}$'], '$\\f{1}{8}$ (প্রমাণিত)')
ex('h', '$sin 18° = \\f{√5 − 1}{4}$ প্রমাণ কর।', ['$θ = 18°$ ⇒ $5θ = 90°$ ⇒ $2θ = 90° − 3θ$ ⇒ $sin2θ = cos3θ$', '$2sinθ cosθ = 4cos³θ − 3cosθ$ ⇒ $2sinθ = 4(1 − sin²θ) − 3$', '$4sin²θ + 2sinθ − 1 = 0$ ⇒ $sinθ = \\f{−2 + √20}{8}$ (ধনাত্মক মূল)'], '$\\f{√5 − 1}{4}$ (প্রমাণিত)')
xx = sp.Symbol('u'); assert sp.Rational(-2, 8) + sp.sqrt(20) / 8 - (sp.sqrt(5) - 1) / 4 == 0

h2('৪. বহুনির্বাচনি অনুশীলন')
Q = [('$2sin 15° cos 15°$ = ?', ['$\\f{√3}{2}$', '$1$', '$\\f{1}{2}$', '$\\f{1}{4}$'], 'গ'),
     ('$\\f{2tanA}{1 + tan²A}$ = ?', ['$cos 2A$', '$sin 2A$', '$tan 2A$', '$sin A$'], 'খ'),
     ('$1 − 2sin²22.5°$ = ?', ['$\\f{1}{√2}$', '$\\f{1}{2}$', '$\\f{√3}{2}$', '$0$'], 'ক'),
     ('$4cos³20° − 3cos20°$ = ?', ['$\\f{√3}{2}$', '$1$', '$0$', '$\\f{1}{2}$'], 'ঘ'),
     ('$\\f{1 + cos2A}{sin2A}$ = ?', ['$tanA$', '$cot A$', '$sin A$', '$cot 2A$'], 'খ')]
val(1 - 2 * s(dg(22.5)) ** 2, 1 / sp.sqrt(2)); val(4 * co(dg(20)) ** 3 - 3 * co(dg(20)), sp.Rational(1, 2))
Q += app_mcq_block(app_mcq('7', '7.C', 5))
mcq_block(Q)

h2('৫. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$sin A = \\f{3}{5}$ ($A$ সূক্ষ্মকোণ) হলে $sin 2A$ (উত্তর: $\\f{24}{25}$)', 'প্রমাণ কর: $\\f{sin 2A}{1 + cos 2A} = tan A$', 'প্রমাণ কর: $cot A − tan A = 2cot 2A$',
                 'প্রমাণ কর: $sin 20° sin 40° sin 80° = \\f{√3}{8}$', '$cos A = \\f{1}{2}$ হলে $cos 3A$ (উত্তর: $−1$)'], 'y', lst='ol')
eq(s(2 * A) / (1 + co(2 * A)), tn(A), syms=(A,)); eq(ct(A) - tn(A), 2 * ct(2 * A), syms=(A,)); val(s(dg(20)) * s(dg(40)) * s(dg(80)), sp.sqrt(3) / 8)
h2('৬. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['$sin 2A = 2sinA$ লেখা', '$cos 3A$ এ $4cos³A − 3cosA$ এর ক্রম উল্টানো', '$tan 2A$ এর হরে $1 + tan²A$ লেখা'], 'o'),
                  ('এক নজরে', ['$sin2A = 2sinAcosA$', '$cos2A = 2cos²A − 1 = 1 − 2sin²A$', '$sin3A = 3sinA − 4sin³A$', '$cos3A = 4cos³A − 3cosA$'], 'g')))
done('7C', 'গুণিতক কোণ')
