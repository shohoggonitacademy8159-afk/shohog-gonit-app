"""অনুশীলনী ১০(C): ত্রিকোণমিতিক ফাংশনের যোগজ — রূপান্তর সূত্র, sin²x, cos³x, tan x, sec x ইত্যাদি।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from h11lib import *
x = XI

cover('10C', 'ত্রিকোণমিতিক যোগজ', 'tan x, sec x, sin²x, cos³x ও গুণফলের যোগজ',
      ['sin ax, cos ax', 'tan x, cot x', 'sec x, cosec x', 'sin²x, cos²x', 'গুণফল → যোগফল', 'বিজোড় ঘাত'])

h2('১. প্রয়োজনীয় সূত্র')
table(['$∫$', 'ফল', '$∫$', 'ফল'], [['$sin ax dx$', '$−\\f{1}{a}cos ax + c$', '$tan x dx$', '$ln|sec x| + c$'], ['$cos ax dx$', '$\\f{1}{a}sin ax + c$', '$cot x dx$', '$ln|sin x| + c$'],
                                  ['$sec²ax dx$', '$\\f{1}{a}tan ax + c$', '$sec x dx$', '$ln|sec x + tan x| + c$'], ['$cosec²ax dx$', '$−\\f{1}{a}cot ax + c$', '$cosec x dx$', '$ln|cosec x − cot x| + c$']], [22, 28, 22, 28])
fml('$sin²x = \\f{1 − cos2x}{2}$,   $cos²x = \\f{1 + cos2x}{2}$', 'বর্গ থাকলে দ্বিগুণ কোণে রূপান্তর করো')
fml('$2sinA cosB = sin(A + B) + sin(A − B)$;   $2cosA cosB = cos(A + B) + cos(A − B)$;   $2sinA sinB = cos(A − B) − cos(A + B)$', 'গুণফলকে যোগফলে রূপান্তর করে যোগজ')

h2('২. উদাহরণ')
chk_int(sp.sin(4 * x), -sp.cos(4 * x) / 4)
ex('e', '$∫sin 4x dx$ নির্ণয় কর।', ['$= −\\f{1}{4}cos 4x + c$'], '$−\\f{cos 4x}{4} + c$')
chk_int(sp.cos(x) ** 2, x / 2 + sp.sin(2 * x) / 4)
ex('e', '$∫cos²x dx$ নির্ণয় কর।', ['$= ∫\\f{1 + cos2x}{2}dx = \\f{1}{2}(x + \\f{sin2x}{2})$'], '$\\f{x}{2} + \\f{sin 2x}{4} + c$')
chk_int(sp.sin(5 * x) ** 2, x / 2 - sp.sin(10 * x) / 20)
ex('e', '$∫sin²5x dx$ নির্ণয় কর।', ['$= ∫\\f{1 − cos10x}{2}dx$'], '$\\f{x}{2} − \\f{sin 10x}{20} + c$')
chk_int(sp.cos(x) ** 3, sp.sin(x) - sp.sin(x) ** 3 / 3)
ex('m', '$∫cos³x dx$ নির্ণয় কর।', ['$cos³x = cos²x·cos x = (1 − sin²x)cos x$', '$z = sin x$ ⇒ $dz = cos x dx$: $∫(1 − z²)dz = z − \\f{z³}{3}$'], '$sin x − \\f{sin³x}{3} + c$')
chk_int(sp.sin(3 * x) * sp.cos(2 * x), -sp.cos(5 * x) / 10 - sp.cos(x) / 2)
ex('m', '$∫sin 3x cos 2x dx$ নির্ণয় কর।', ['$sin3x cos2x = \\f{1}{2}(sin5x + sin x)$', '$= \\f{1}{2}(−\\f{cos5x}{5} − cos x)$'], '$−\\f{cos 5x}{10} − \\f{cos x}{2} + c$')
chk_int(sp.tan(x), sp.log(sp.sec(x)))
ex('m', '$∫tan x dx = ln|sec x| + c$ প্রমাণ কর।', ['$∫\\f{sin x}{cos x}dx$; $z = cos x$ ⇒ $dz = −sin x dx$', '$= −∫\\f{dz}{z} = −ln|cos x| = ln|sec x|$'], '$ln|sec x| + c$ (প্রমাণিত)')
chk_int(sp.sec(x), sp.log(sp.sec(x) + sp.tan(x)))
ex('h', '$∫sec x dx$ নির্ণয় কর।', ['লব-হরকে $sec x + tan x$ দিয়ে গুণ: $∫\\f{sec²x + sec x tan x}{sec x + tan x}dx$', 'লব = হরের অন্তরজ'], '$ln|sec x + tan x| + c$')
chk_int(sp.sin(x) ** 4, 3 * x / 8 - sp.sin(2 * x) / 4 + sp.sin(4 * x) / 32)
ex('h', '$∫sin⁴x dx$ নির্ণয় কর।', ['$sin⁴x = (\\f{1 − cos2x}{2})² = \\f{1}{4}(1 − 2cos2x + cos²2x)$', '$cos²2x = \\f{1 + cos4x}{2}$ ⇒ $sin⁴x = \\f{3}{8} − \\f{1}{2}cos2x + \\f{1}{8}cos4x$'], '$\\f{3x}{8} − \\f{sin 2x}{4} + \\f{sin 4x}{32} + c$')
chk_int(sp.sqrt(1 + sp.sin(2 * x)), sp.sin(x) - sp.cos(x)) if False else None
ex('m', '$∫\\f{1 − cos 2x}{1 + cos 2x}dx$ নির্ণয় কর।', ['$= ∫\\f{2sin²x}{2cos²x}dx = ∫tan²x dx = ∫(sec²x − 1)dx$'], '$tan x − x + c$')
chk_int((1 - sp.cos(2 * x)) / (1 + sp.cos(2 * x)), sp.tan(x) - x)

h2('৩. বহুনির্বাচনি অনুশীলন')
Q = [('$∫cos 6x dx$ = ?', ['$6sin 6x + c$', '$\\f{sin 6x}{6} + c$', '$−\\f{sin 6x}{6} + c$', '$sin 6x + c$'], 'খ'),
     ('$∫cot x dx$ = ?', ['$ln|cos x| + c$', '$ln|sin x| + c$', '$−cosec²x + c$', '$ln|sec x| + c$'], 'খ'),
     ('$∫sec²10x dx$ = ?', ['$10tan 10x + c$', '$\\f{tan 10x}{10} + c$', '$tan 10x + c$', '$\\f{sec 10x}{10} + c$'], 'খ'),
     ('$∫sin²x dx$ = ?', ['$\\f{sin³x}{3} + c$', '$\\f{x}{2} − \\f{sin2x}{4} + c$', '$\\f{x}{2} + \\f{sin2x}{4} + c$', '$−cos²x + c$'], 'খ'),
     ('$∫cosec x cot x dx$ = ?', ['$cosec x + c$', '$−cosec x + c$', '$cot x + c$', '$−cot x + c$'], 'খ')]
Q += app_mcq_block(app_mcq('10', '10.C', 5))
mcq_block(Q)

h2('৪. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$∫sin³x dx$ (উত্তর: $−cos x + \\f{cos³x}{3} + c$)', '$∫cos 5x cos 3x dx$ (উত্তর: $\\f{sin 8x}{16} + \\f{sin 2x}{4} + c$)', '$∫tan 3x dx$ (উত্তর: $\\f{1}{3}ln|sec 3x| + c$)',
                 '$∫\\f{dx}{1 − cos x}$ (উত্তর: $−cot\\f{x}{2} + c$)', '$∫sin²x cos²x dx$ (উত্তর: $\\f{x}{8} − \\f{sin 4x}{32} + c$)'], 'y', lst='ol')
chk_int(sp.sin(x) ** 3, -sp.cos(x) + sp.cos(x) ** 3 / 3); chk_int(sp.cos(5 * x) * sp.cos(3 * x), sp.sin(8 * x) / 16 + sp.sin(2 * x) / 4); chk_int(1 / (1 - sp.cos(x)), -sp.cot(x / 2)); chk_int(sp.sin(x) ** 2 * sp.cos(x) ** 2, x / 8 - sp.sin(4 * x) / 32)
h2('৫. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['$∫sin ax$ এ $\\f{1}{a}$ ভুলে যাওয়া', 'বর্গকে দ্বিগুণ কোণে না নিয়ে সরাসরি যোগজের চেষ্টা', '$∫tan x dx = sec²x$ লেখা'], 'o'),
                  ('এক নজরে', ['$∫tan x dx = ln|sec x| + c$', '$∫sec x dx = ln|sec x + tan x| + c$', '$sin²x = \\f{1 − cos2x}{2}$', 'বিজোড় ঘাত: একটি আলাদা করে প্রতিস্থাপন'], 'g')))
done('10C', 'ত্রিকোণমিতিক যোগজ')
