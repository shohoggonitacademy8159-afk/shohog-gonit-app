"""অনুশীলনী ৭(E): যোগফল ↔ গুণফল রূপান্তর ও শর্তসাপেক্ষ অভেদ।"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h11lib import *
from _t7 import *
s, co, tn, ct = sp.sin, sp.cos, sp.tan, sp.cot
Bb = B_

cover('7E', 'রূপান্তর সূত্র', 'গুণফলকে যোগফলে ও যোগফলকে গুণফলে প্রকাশ; A + B + C = π শর্তে অভেদ',
      ['গুণফল → যোগফল', 'যোগফল → গুণফল', 'মান নির্ণয়', 'ত্রিভুজের শর্তসাপেক্ষ অভেদ'])

h2('১. গুণফলকে যোগফলে')
fml('$2sinA cosB = sin(A + B) + sin(A − B)$;   $2cosA sinB = sin(A + B) − sin(A − B)$', '')
fml('$2cosA cosB = cos(A + B) + cos(A − B)$;   $2sinA sinB = cos(A − B) − cos(A + B)$', '$2sin sin$ এ ক্রম উল্টো: আগে $(A − B)$')
h2('২. যোগফলকে গুণফলে')
fml('$sinC + sinD = 2sin\\f{C + D}{2}cos\\f{C − D}{2}$;   $sinC − sinD = 2cos\\f{C + D}{2}sin\\f{C − D}{2}$', '')
fml('$cosC + cosD = 2cos\\f{C + D}{2}cos\\f{C − D}{2}$;   $cosC − cosD = 2sin\\f{C + D}{2}sin\\f{D − C}{2}$', 'শেষটিতে $(D − C)$ লক্ষ করো')
C, D = A, Bb
for f_, g_ in [(2 * s(A) * co(Bb), s(A + Bb) + s(A - Bb)), (2 * co(A) * s(Bb), s(A + Bb) - s(A - Bb)), (2 * co(A) * co(Bb), co(A + Bb) + co(A - Bb)), (2 * s(A) * s(Bb), co(A - Bb) - co(A + Bb)),
               (s(C) + s(D), 2 * s((C + D) / 2) * co((C - D) / 2)), (s(C) - s(D), 2 * co((C + D) / 2) * s((C - D) / 2)), (co(C) + co(D), 2 * co((C + D) / 2) * co((C - D) / 2)), (co(C) - co(D), 2 * s((C + D) / 2) * s((D - C) / 2))]: eq(f_, g_)
box('ত্রিভুজে ($A + B + C = π$) কাজে লাগে', ['$sin(B + C) = sin A$,   $cos(B + C) = −cos A$', '$sin\\f{B + C}{2} = cos\\f{A}{2}$,   $cos\\f{B + C}{2} = sin\\f{A}{2}$'], 'y')

h2('৩. উদাহরণ')
eq(2 * s(dg(30)) * co(dg(25)), s(dg(55)) + s(dg(5)), syms=())
ex('e', '$2sin 30° cos 25°$ কে যোগফল আকারে প্রকাশ কর।', ['$= sin(30° + 25°) + sin(30° − 25°)$'], '$sin 55° + sin 5°$')
val(2 * s(dg(75)) * s(dg(15)), sp.Rational(1, 2))
ex('e', '$2sin 75° sin 15°$ এর মান নির্ণয় কর।', ['$= cos(75° − 15°) − cos(75° + 15°) = cos60° − cos90°$'], '$\\f{1}{2}$')
val(s(dg(75)) - s(dg(15)), 1 / sp.sqrt(2))
ex('e', '$sin 75° − sin 15°$ এর মান নির্ণয় কর।', ['$= 2cos\\f{75° + 15°}{2}sin\\f{75° − 15°}{2} = 2cos45° sin30°$', '$= 2·\\f{1}{√2}·\\f{1}{2}$'], '$\\f{1}{√2}$')
val(co(dg(20)) + co(dg(100)) + co(dg(140)), 0)
ex('m', 'প্রমাণ কর: $cos 20° + cos 100° + cos 140° = 0$', ['$cos100° + cos20° = 2cos60° cos40° = cos40°$', '$cos40° + cos140° = cos40° + cos(180° − 40°) = cos40° − cos40°$'], '$0$ (প্রমাণিত)')
eq((s(A) + s(3 * A)) / (co(A) + co(3 * A)), tn(2 * A), syms=(A,))
ex('m', 'প্রমাণ কর: $\\f{sinA + sin3A}{cosA + cos3A} = tan 2A$', ['লব $= 2sin2A cosA$, হর $= 2cos2A cosA$', 'ভাগ করে $\\f{sin2A}{cos2A}$'], 'প্রমাণিত')
val(s(dg(20)) * s(dg(40)) * s(dg(60)) * s(dg(80)), sp.Rational(3, 16))
ex('m', 'প্রমাণ কর: $sin20° sin40° sin60° sin80° = \\f{3}{16}$', ['$sin60° = \\f{√3}{2}$; $sin20° sin40° = \\f{1}{2}(cos20° − cos60°)$', '$\\f{1}{2}(cos20° − \\f{1}{2})sin80° = \\f{1}{2}cos20° sin80° − \\f{1}{4}sin80°$',
                                                                     '$cos20° sin80° = \\f{1}{2}(sin100° + sin60°) = \\f{1}{2}(sin80° + \\f{√3}{2})$', 'ফলে $sin20°sin40°sin80° = \\f{√3}{8}$; রাশি $= \\f{√3}{2}·\\f{√3}{8}$'], '$\\f{3}{16}$ (প্রমাণিত)')
Cc = sp.pi - A - Bb
eq(s(2 * A) + s(2 * Bb) + s(2 * Cc), 4 * s(A) * s(Bb) * s(Cc), syms=(A, Bb))
ex('h', '$A + B + C = π$ হলে প্রমাণ কর: $sin2A + sin2B + sin2C = 4sinA sinB sinC$', ['$sin2A + sin2B = 2sin(A + B)cos(A − B) = 2sinC cos(A − B)$', '$sin2C = 2sinC cosC = −2sinC cos(A + B)$',
                                                                                     'যোগফল $= 2sinC[cos(A − B) − cos(A + B)] = 2sinC·2sinA sinB$'], '$4sinA sinB sinC$ (প্রমাণিত)')
eq(co(2 * A) + co(2 * Bb) + co(2 * Cc), -1 - 4 * co(A) * co(Bb) * co(Cc), syms=(A, Bb))
ex('h', '$A + B + C = π$ হলে প্রমাণ কর: $cos2A + cos2B + cos2C = −1 − 4cosA cosB cosC$', ['$cos2A + cos2B = 2cos(A + B)cos(A − B) = −2cosC cos(A − B)$', '$cos2C = 2cos²C − 1 = −2cosC cos(A + B) − 1$',
                                                                                         'যোগফল $= −1 − 2cosC[cos(A − B) + cos(A + B)] = −1 − 2cosC·2cosA cosB$'], 'প্রমাণিত')
eq(s(A) + s(Bb) + s(Cc), 4 * co(A / 2) * co(Bb / 2) * co(Cc / 2), syms=(A, Bb))

h2('৪. বহুনির্বাচনি অনুশীলন')
Q = [('$2cosA cosB$ = ?', ['$cos(A + B) − cos(A − B)$', '$sin(A + B) + sin(A − B)$', '$cos(A + B) + cos(A − B)$', '$cos(A − B) − cos(A + B)$'], 'গ'),
     ('$cos 40° + cos 20°$ = ?', ['$2cos30° cos10°$', '$2sin30° sin10°$', '$2cos30° sin10°$', '$cos60°$'], 'ক'),
     ('$sin 70° − sin 10°$ = ?', ['$sin 60°$', '$cos 40°$', '$sin 40°$', '$2sin40°$'], 'খ'),
     ('$ABC$ ত্রিভুজে $sin(A + B)$ = ?', ['$cos C$', '$−sin C$', '$−cos C$', '$sin C$'], 'ঘ'),
     ('$ABC$ ত্রিভুজে $cos\\f{A + B}{2}$ = ?', ['$sin\\f{C}{2}$', '$cos\\f{C}{2}$', '$−sin\\f{C}{2}$', '$tan\\f{C}{2}$'], 'ক')]
val(s(dg(70)) - s(dg(10)), co(dg(40)))
Q += app_mcq_block(app_mcq('7', '7.E', 5))
mcq_block(Q)

h2('৫. নিজে করো (উত্তরসহ)')
box('অনুশীলনী', ['$2cos 50° cos 10°$ কে যোগফলে প্রকাশ কর (উত্তর: $cos 60° + cos 40°$)', 'প্রমাণ কর: $sin 50° − sin 70° + sin 10° = 0$', 'প্রমাণ কর: $\\f{sin 7A − sin 5A}{cos 7A + cos 5A} = tan A$',
                 'প্রমাণ কর: $cos 20° cos 40° cos 60° cos 80° = \\f{1}{16}$', '$A + B + C = π$ হলে প্রমাণ কর: $sinA + sinB + sinC = 4cos\\f{A}{2}cos\\f{B}{2}cos\\f{C}{2}$'], 'y', lst='ol')
val(s(dg(50)) - s(dg(70)) + s(dg(10)), 0); eq((s(7 * A) - s(5 * A)) / (co(7 * A) + co(5 * A)), tn(A), syms=(A,)); val(co(dg(20)) * co(dg(40)) * co(dg(60)) * co(dg(80)), sp.Rational(1, 16))
h2('৬. শেষ মুহূর্তের রিভিশন')
B.append(('two', ('যে ভুলগুলো এড়াবে', ['$2sinA sinB$ এ $cos(A + B) − cos(A − B)$ লেখা (উল্টো)', '$cosC − cosD$ এ শেষে $sin\\f{D − C}{2}$ না লেখা', 'ত্রিভুজে $cos(A + B) = cos C$ ধরা (আসলে $−cos C$)'], 'o'),
                  ('এক নজরে', ['$sinC + sinD = 2sin\\f{C + D}{2}cos\\f{C − D}{2}$', '$cosC + cosD = 2cos\\f{C + D}{2}cos\\f{C − D}{2}$', '$A + B + C = π$ ⇒ $sin(B + C) = sinA$'], 'g')))
done('7E', 'রূপান্তর সূত্র')
