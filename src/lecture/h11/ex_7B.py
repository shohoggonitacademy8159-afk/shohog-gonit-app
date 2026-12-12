"""অনুশীলনী ৭(B): যৌগিক কোণের ত্রিকোণমিতিক অনুপাত।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h11lib import *
from _t7 import *
s, co, tn, ct = sp.sin, sp.cos, sp.tan, sp.cot
Bb = B_

cover('7B', 'যৌগিক কোণ', 'sin(A ± B), cos(A ± B), tan(A ± B) সূত্র ও প্রয়োগ',
      ['যৌগিক কোণের সূত্র', '75°, 15° এর মান', 'sin(A+B)sin(A−B)', 'A + B = 45° শর্ত', 'অভেদ প্রমাণ'])

h2('১. যৌগিক কোণের সূত্র')
para('দুই বা ততোধিক কোণের বীজগাণিতিক যোগফল বা অন্তরফলকে **যৌগিক কোণ** বলে। যেমন $A + B$, $A − B$, $A + B + C$।')
fml('$sin(A ± B) = sinA cosB ± cosA sinB$', 'চিহ্ন একই থাকে')
fml('$cos(A ± B) = cosA cosB ∓ sinA sinB$', 'চিহ্ন উল্টে যায়')
fml('$tan(A ± B) = \\f{tanA ± tanB}{1 ∓ tanA tanB}$;   $cot(A ± B) = \\f{cotA cotB ∓ 1}{cotB ± cotA}$', '')
fml('$sin(A + B) sin(A − B) = sin²A − sin²B = cos²B − cos²A$;   $cos(A + B) cos(A − B) = cos²A − sin²B$', 'প্রায়ই সরাসরি কাজে লাগে')
for f_, g_ in [(s(A + Bb), s(A) * co(Bb) + co(A) * s(Bb)), (co(A - Bb), co(A) * co(Bb) + s(A) * s(Bb)), (tn(A + Bb), (tn(A) + tn(Bb)) / (1 - tn(A) * tn(Bb))),
               (s(A + Bb) * s(A - Bb), s(A) ** 2 - s(Bb) ** 2), (co(A + Bb) * co(A - Bb), co(A) ** 2 - s(Bb) ** 2), (ct(A + Bb), (ct(A) * ct(Bb) - 1) / (ct(Bb) + ct(A)))]: eq(f_, g_)
box('কিছু গুরুত্বপূর্ণ মান', ['$sin 75° = cos 15° = \\f{√3 + 1}{2√2}$', '$cos 75° = sin 15° = \\f{√3 − 1}{2√2}$', '$tan 75° = 2 + √3$,   $tan 15° = 2 − √3$'], 'y')
val(s(dg(75)), (sp.sqrt(3) + 1) / (2 * sp.sqrt(2))); val(s(dg(15)), (sp.sqrt(3) - 1) / (2 * sp.sqrt(2))); val(tn(dg(75)), 2 + sp.sqrt(3)); val(tn(dg(15)), 2 - sp.sqrt(3))

h2('২. উদাহরণ')
ex('e', '$sin 75°$ এর মান নির্ণয় কর।', ['$sin 75° = sin(45° + 30°) = sin45° cos30° + cos45° sin30°$', '$= \\f{1}{√2}·\\f{√3}{2} + \\f{1}{√2}·\\f{1}{2}$'], '$\\f{√3 + 1}{2√2}$')
ex('e', '$tan 15°$ এর মান নির্ণয় কর।', ['$tan(45° − 30°) = \\f{1 − \\f{1}{√3}}{1 + \\f{1}{√3}} = \\f{√3 − 1}{√3 + 1}$', 'লব-হরকে $(√3 − 1)$ দিয়ে গুণ: $\\f{(√3 − 1)²}{2} = \\f{4 − 2√3}{2}$'], '$2 − √3$')
cA, cB = sp.Rational(55, 73), sp.Rational(15, 17); sA, sB = sp.sqrt(1 - cA ** 2), sp.sqrt(1 - cB ** 2); assert (sA, sB) == (sp.Rational(48, 73), sp.Rational(8, 17))
assert cA * cB - sA * sB == sp.Rational(441, 1241)
ex('m', '$A, B$ সূক্ষ্মকোণ এবং $cos A = \\f{55}{73}$, $cos B = \\f{15}{17}$ হলে $cos(A + B)$ নির্ণয় কর।', ['$sin A = √(1 − \\f{3025}{5329}) = \\f{48}{73}$; $sin B = √(1 − \\f{225}{289}) = \\f{8}{17}$',
                                                                                                   '$cos(A + B) = \\f{55}{73}·\\f{15}{17} − \\f{48}{73}·\\f{8}{17} = \\f{825 − 384}{1241}$'], '$\\f{441}{1241}$')
eq((1 + tn(A)) * (1 + tn(sp.pi / 4 - A)), sp.Integer(2), syms=(A,))
ex('m', '$A + B = 45°$ হলে প্রমাণ কর: $(1 + tanA)(1 + tanB) = 2$', ['$tan(A + B) = tan45° = 1$ ⇒ $\\f{tanA + tanB}{1 − tanA tanB} = 1$', '$tanA + tanB + tanA tanB = 1$', 'উভয় পক্ষে $1$ যোগ: $1 + tanA + tanB + tanA tanB = 2$ ⇒ $(1 + tanA)(1 + tanB) = 2$'], 'প্রমাণিত')
eq(co(dg(45) + A) * co(dg(45) - A) if False else co(sp.pi / 4 + A) * co(sp.pi / 4 - A), co(2 * A) / 2, syms=(A,))
ex('m', 'প্রমাণ কর: $cos(45° + A) cos(45° − A) = \\f{1}{2}cos 2A$', ['$cos(x + y)cos(x − y) = cos²x − sin²y$ সূত্রে: $= cos²45° − sin²A$', '$= \\f{1}{2} − sin²A = \\f{1 − 2sin²A}{2}$'], '$\\f{1}{2}cos 2A$ (প্রমাণিত)')
eq((co(dg(11)) + s(dg(11))) / (co(dg(11)) - s(dg(11))), tn(dg(56)), syms=())
ex('m', 'প্রমাণ কর: $\\f{cos 11° + sin 11°}{cos 11° − sin 11°} = tan 56°$', ['লব-হরকে $cos 11°$ দিয়ে ভাগ: $\\f{1 + tan 11°}{1 − tan 11°} = \\f{tan45° + tan11°}{1 − tan45° tan11°}$', '$= tan(45° + 11°)$'], '$tan 56°$ (প্রমাণিত)')
eq(tn(3 * A) - tn(2 * A) - tn(A), tn(3 * A) * tn(2 * A) * tn(A), syms=(A,))
ex('h', 'প্রমাণ কর: $tan 3A − tan 2A − tan A = tan 3A tan 2A tan A$', ['$3A = 2A + A$ ⇒ $tan 3A = \\f{tan2A + tanA}{1 − tan2A tanA}$', '$tan3A − tan3A tan2A tanA = tan2A + tanA$', 'সাজিয়ে: $tan3A − tan2A − tanA = tan3A tan2A tanA$'], 'প্রমাণিত')
eq(s(A - Bb) / (co(A) * co(Bb)) + s(Bb - C_) / (co(Bb) * co(C_)) + s(C_ - A) / (co(C_) * co(A)), sp.Integer(0), syms=(A, Bb, C_))
ex('h', 'প্রমাণ কর: $\\f{sin(A − B)}{cosA cosB} + \\f{sin(B − C)}{cosB cosC} + \\f{sin(C − A)}{cosC cosA} = 0$', ['$\\f{sin(A − B)}{cosA cosB} = \\f{sinA cosB − cosA sinB}{cosA cosB} = tanA − tanB$', 'একইভাবে বাকি দুটি $tanB − tanC$ ও $tanC − tanA$', 'যোগফল $= 0$'], 'প্রমাণিত')

h2('৩. বহুনির্বাচনি অনুশীলন')
Q = [('$cos(A − B)$ = ?', ['$cosA cosB − sinA sinB$', '$sinA cosB − cosA sinB$', '$cosA cosB + sinA sinB$', '$sinA sinB − cosA cosB$'], 'গ'),
     ('$tan 75°$ = ?', ['$2 − √3$', '$2 + √3$', '$√3 − 1$', '$\\f{1}{√3}$'], 'খ'),
     ('$sin 50° cos 10° + cos 50° sin 10°$ = ?', ['$\\f{√3}{2}$', '$\\f{1}{2}$', '$sin 40°$', '$1$'], 'ক'),
     ('$tanA = \\f{1}{2}$, $tanB = \\f{1}{3}$ হলে $A + B$ = ?', ['$30°$', '$60°$', '$90°$', '$45°$'], 'ঘ'),
     ('$sin²60° − sin²30°$ = ?', ['$sin 90° sin 30°$', '$cos 30°$', '$1$', '$sin 60°$'], 'ক')]
val(s(dg(60)), sp.sqrt(3) / 2); val(sp.atan(sp.Rational(1, 2)) + sp.atan(sp.Rational(1, 3)), sp.pi / 4); val(s(dg(60)) ** 2 - s(dg(30)) ** 2, s(dg(90)) * s(dg(30)))
Q += app_mcq_block(app_mcq('7', '7.B', 5))
mcq_block(Q)

h2('৪. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$cos 105°$ এর মান (উত্তর: $\\f{1 − √3}{2√2}$)', '$tanA = 2$, $tanB = 3$ হলে $tan(A + B)$ (উত্তর: $−1$)', 'প্রমাণ কর: $tan 70° = tan 20° + 2tan 50°$',
                 'প্রমাণ কর: $\\f{tan(A + B) − tanA}{1 + tan(A + B) tanA} = tanB$', '$A + B = 225°$ হলে $\\f{cotA}{1 + cotA}·\\f{cotB}{1 + cotB}$ (উত্তর: $\\f{1}{2}$)'], 'y', lst='ol')
val(co(dg(105)), (1 - sp.sqrt(3)) / (2 * sp.sqrt(2))); val(tn(dg(70)), tn(dg(20)) + 2 * tn(dg(50)))
a_ = 0.3; val(1 / tn(a_) / (1 + 1 / tn(a_)) * (1 / tn(dg(225) - a_)) / (1 + 1 / tn(dg(225) - a_)), sp.Rational(1, 2))
h2('৫. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['$cos(A + B)$ এ মাঝের চিহ্ন $+$ লেখা', '$sin(A + B) = sinA + sinB$ ধরে নেওয়া', '$tan$ সূত্রে হরের চিহ্ন উল্টাতে ভুলে যাওয়া'], 'o'),
                  ('এক নজরে', ['$sin$: চিহ্ন একই; $cos$: চিহ্ন উল্টো', '$sin(A + B)sin(A − B) = sin²A − sin²B$', '$A + B = 45°$ ⇒ $(1 + tanA)(1 + tanB) = 2$'], 'g')))
done('7B', 'যৌগিক কোণ')
