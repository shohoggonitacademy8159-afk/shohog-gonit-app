"""SSC সাধারণ গণিত অধ্যায় ৯, অনুশীলনী ৯.২ — বিশেষ কোণের (0°, 30°, 45°, 60°, 90°) ত্রিকোণমিতিক অনুপাত: অংকবাড়ির নিজস্ব লেকচার শীট।
কালপুরুষ ফন্ট, সাদা-কালো, স্পষ্ট জলছাপ (build_c10_9_1.py এর সাজসজ্জা)। মানগুলোর জ্যামিতিক প্রমাণ ও বাস্তব জীবনে ব্যবহারসহ।
উদাহরণ নিজস্ব (বইয়ের প্রশ্নের ধরনে); পাঠ্যবইয়ের ১–২৫ নং ও নমুনা প্রশ্ন হুবহু "প্র্যাকটিস" অংশে — সব উত্তর কোডে যাচাই করা।
চালাও: python3 src/lecture/build_c10_9_2.py → src/lecture/pdf/lecture-c10-9.2.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, asyncio, math, re
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_s = open(os.path.join(ROOT, 'src/lecture/build_c10_9_1.py'), encoding='utf-8').read().split('"""', 2)[2]
exec(_s.split("\nH = ['<div class=\"wm\">")[0])   # CSS, m (sin/cos সোজা), tf, sq, rt, S, Ln, Tx, Tb, poly, rsq, sv, box, fm …
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10-9.2.pdf')
R = math.radians; si, co, ta = (lambda d: math.sin(R(d))), (lambda d: math.cos(R(d))), (lambda d: math.tan(R(d)))
cs, se, ct = (lambda d: 1 / si(d)), (lambda d: 1 / co(d)), (lambda d: 1 / ta(d))
eq = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)
r2, r3 = math.sqrt(2), math.sqrt(3)

# ---------- পাঠ্যবইয়ের উত্তর যাচাই ----------
assert eq(ct(60), 1 / r3)                                                                     # ১ ক
assert Fr(1, 3) * 1 == Fr(1, 3)                                                               # ২ ঘ (cos²−sin²)(cos²+sin²)
assert eq(ct(90 - 30), 1 / r3) and eq(si(90), 1)                                              # ৩ গ
assert eq(ta(3 * 20), r3)                                                                     # ৪ গ
assert eq((1 - ct(60) ** 2) / (1 + ct(60) ** 2), 0.5)                                         # ৫
assert eq(ta(45) * si(60) ** 2 * ta(30) * ta(60), 0.75)                                       # ৬
assert eq((1 - co(60) ** 2) / (1 + co(60) ** 2) + se(60) ** 2, 23 / 5)                        # ৭
assert eq(co(45) * ct(60) ** 2 * cs(30) ** 2, 2 * r2 / 3)                                     # ৮
assert eq(co(30) ** 2 - si(30) ** 2, co(60)) and eq(si(60) * co(30) + co(60) * si(30), si(90)) and eq(co(60) * co(30) + si(60) * si(30), co(30))   # ৯–১১
assert eq(si(45), co(45)) and eq(si(90), 2 * ta(45) / (1 + ta(45) ** 2)) and eq(ta(60), 2 * ta(30) / (1 - ta(30) ** 2))   # ১২–১৪
assert (45 + 15, 45 - 15) == (60, 30) and eq(2 * co(60), 1) and eq(2 * si(30), 1)            # ১৫
assert eq(co(0), 1) and eq(2 * si(60), r3)                                                    # ১৬: A = B = 30°
assert eq((co(30) - si(30)) / (co(30) + si(30)), (r3 - 1) / (r3 + 1))                         # ১৭: 30°
assert eq(ct(37.5 + 7.5), 1) and eq(ct(37.5 - 7.5), r3)                                       # ১৮
assert eq(co(90), 4 * co(30) ** 3 - 3 * co(30))                                               # ১৯
assert eq(si(0) + co(0), 1) and eq(si(90) + co(90), 1)                                        # ২০
assert eq(co(60) ** 2 - si(60) ** 2, 2 - 5 * co(60))                                          # ২১: 60°
assert eq(2 * si(60) ** 2 + 3 * co(60) - 3, 0)                                                # ২২: 60°
for d in (45, 60): assert eq(ta(d) ** 2 - (1 + r3) * ta(d) + r3, 0)                          # ২৩
assert eq(3 * ct(60) ** 2 + cs(30) ** 2 / 4 + 5 * si(45) ** 2 - 4 * co(60) ** 2, 3.5)         # ২৪
assert 5 ** 2 + 12 ** 2 == 13 ** 2 and Fr(5, 13) + Fr(12, 13) == Fr(17, 13)                   # ২৫
for d in (20, 50): assert eq(se(d) ** 2 + cs(d) ** 2, se(d) ** 2 * cs(d) ** 2)
# নমুনা প্রশ্ন
assert eq(si(30), 0.5) and eq(ta(60), r3) and eq(si(90), 1) and eq(ta(30), 1 / r3) and eq(si(60) ** 2 - co(60) ** 2, 0.5)
assert eq(ta(30), math.sqrt(1 / 3)) and eq(si(45) + co(45), r2) and eq(7 * si(30) ** 2 + 3 * co(30) ** 2, 4)
assert eq(ta(40) ** 2 - si(40) ** 2, ta(40) ** 2 * si(40) ** 2) and Fr(6, 10) == Fr(3, 5) and eq(co(45) ** 3, si(45) ** 3)
# নিজস্ব উদাহরণ
assert eq(ta(60), r3) and eq((1 - ta(30) ** 2) / (1 + ta(30) ** 2), co(60)) and eq(2 * si(45) ** 2 + 3 * ta(30) ** 2 - co(60) ** 2, 7 / 4)
assert eq(si(60) * co(30) - co(60) * si(30), si(30)) and eq(co(60), (1 - ta(30) ** 2) / (1 + ta(30) ** 2))
assert eq(si(60 + 30), 1) and eq(co(60 - 30), r3 / 2) and eq(2 * co(30) ** 2 + 3 * si(30) - 3, 0)
for d in (30, 45): assert eq(r3 * ta(d) ** 2 - (1 + r3) * ta(d) + 1, 0)
assert eq((co(60) - si(60)) / (co(60) + si(60)), (1 - r3) / (1 + r3)) and eq(r3 / 2, si(60)) and eq(math.sqrt(4 - 3), 1)

# ---------- চিত্র ----------
def fig_equi():
    O = (20, 90); P = (190, 30); Q = (190, 150); M = (190, 90)
    return S(230, 170, poly([O, P, Q], '#f6f6f6') + Ln(O, M, 1.3, True) + rsq(M, -1, -1, 7) + Tx((14, 94), 'O') + Tx((198, 28), 'P') + Tx((198, 158), 'Q') + Tx((200, 94), 'M')
             + Tx((95, 50), '2a', 11) + Tx((202, 62), 'a', 11) + Tx((105, 104), '√3a', 11) + Tx((52, 82), '30°', 9.5, False) + Tx((52, 108), '30°', 9.5, False) + Tx((175, 46), '60°', 9.5, False) + Tx((175, 142), '60°', 9.5, False))
def fig_45():
    A, B, C = (20, 140), (150, 140), (150, 10)
    return S(190, 160, poly([A, B, C]) + rsq(B, -1, -1) + Tx((14, 152), 'A') + Tx((158, 152), 'B') + Tx((158, 12), 'C') + Tx((85, 156), 'a', 11) + Tx((162, 78), 'a', 11) + Tx((72, 66), '√2a', 11)
             + Tx((48, 133), '45°', 9.5, False) + Tx((136, 34), '45°', 9.5, False))
def fig_0_90():
    c = (25, 140); Rr = 115
    s = f'<path d="M{c[0]+Rr},{c[1]} A{Rr} {Rr} 0 0 0 {c[0]},{c[1]-Rr}" fill="none" stroke="#111" stroke-width="1.2"/>' + Ln((15, c[1]), (160, c[1]), 1) + Ln((c[0], 150), (c[0], 15), 1)
    for d, dash in ((12, True), (78, True)):
        P = (c[0] + Rr * math.cos(R(d)), c[1] - Rr * math.sin(R(d))); s += Ln(c, P, 1.6) + Ln(P, (P[0], c[1]), 1.2, dash)
    s += Tb((118, 158), 'θ → 0°: লম্ব → 0', 9.5) + Tb((96, 14), 'θ → 90°: ভূমি → 0', 9.5) + Tx((c[0] + 60, c[1] + 12), '1', 10, False)
    return S(185, 165, s)

H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC সাধারণ গণিত · অধ্যায় ৯</div><div class="cv2">অনুশীলনী ৯.২</div><div class="cv3">বিশেষ কোণ 0°, 30°, 45°, 60°, 90° এর ত্রিকোণমিতিক অনুপাত</div>
<div class="cvbar"><span>মানগুলোর জ্যামিতিক প্রমাণ</span><span>মনে রাখার কৌশল</span><span>ত্রিকোণমিতিক সমীকরণ</span><span>বাস্তব জীবনে ব্যবহার</span></div>
<div class="free">অংকবাড়ি+ এর নিজস্ব লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

# ১ প্রমাণ
H.append('<h2>১. বিশেষ কোণের অনুপাত — জ্যামিতিক প্রমাণ</h2>')
H.append(sv('প্রমাণ ১', M, '30° ও 60° কোণের ত্রিকোণমিতিক অনুপাত',
    [f'<div class="gx"><div><div class=s>{m("∠XOZ = 30°")} এর বাহু {m("OZ")} তে {m("P")} বিন্দু নিই, {m("PM ⊥ OX")} টেনে {m("Q")} পর্যন্ত বাড়াই যেন {m("MQ = PM")}। {m("O, Q")} যোগ করি।</div>'
     f'<div class=s>{m("△POM ≅ △QOM")} (বাহু-কোণ-বাহু) ⇒ {m("∠QOM = 30°")}, তাই {m("∠POQ = 60°")} এবং {m("∠OPM = ∠OQM = 60°")} ⇒ {m("△OPQ")} সমবাহু।</div>'
     f'<div class=s>{m("OP = 2a")} হলে {m("PM")} = {tf("1", "2")}{m("PQ = a")}; সমকোণী {m("△OPM")} এ {m("OM")} = {rt(m("4a² − a²"))} = {rt(m("3"))}{m("a")}</div></div><div class="fig">{fig_equi()}</div></div>',
     f'<b>30°</b> ({m("∠POM")}): {m("sin 30°")} = {tf("PM", "OP")} = {tf("1", "2")}, {m("cos 30°")} = {tf("OM", "OP")} = {F(rt(m("3")), m("2"))}, {m("tan 30°")} = {tf("PM", "OM")} = {F(m("1"), rt(m("3")))}',
     f'<b>60°</b> ({m("∠OPM")}): {m("sin 60°")} = {tf("OM", "OP")} = {F(rt(m("3")), m("2"))}, {m("cos 60°")} = {tf("PM", "OP")} = {tf("1", "2")}, {m("tan 60°")} = {tf("OM", "PM")} = {rt(m("3"))}'],
    f'বাহুর অনুপাত {m("1 : ")}{rt(m("3"))}{m(" : 2")} থেকেই সব মান'))
H.append(sv('প্রমাণ ২', E, '45° কোণের ত্রিকোণমিতিক অনুপাত',
    [f'<div class="gx"><div><div class=s>সমকোণী {m("△ABC")} এ {m("∠B = 90°")}, {m("∠A = 45°")} ⇒ {m("∠C = 45°")} ⇒ {m("AB = BC = a")} (সমদ্বিবাহু)।</div><div class=s>পিথাগোরাস: {m("AC")} = {rt(m("a² + a²"))} = {rt(m("2"))}{m("a")}</div>'
     f'<div class=s>{m("sin 45°")} = {tf("BC", "AC")} = {F(m("1"), rt(m("2")))}, {m("cos 45°")} = {F(m("1"), rt(m("2")))}, {m("tan 45°")} = {tf("a", "a")} = 1</div></div><div class="fig">{fig_45()}</div></div>'],
    f'বাহুর অনুপাত {m("1 : 1 : ")}{rt(m("2"))}'))
H.append(sv('প্রমাণ ৩', E, '0° ও 90° কোণের অনুপাত (সীমান্ত মান)',
    [f'<div class="gx"><div><div class=s>ব্যাসার্ধ 1 এর বৃত্তে কোণ θ এর জন্য লম্ব = {m("sin θ")}, ভূমি = {m("cos θ")}।</div><div class=s>θ ছোট হতে হতে 0° এর দিকে গেলে লম্ব → 0, ভূমি → 1 ⇒ {m("sin 0° = 0")}, {m("cos 0° = 1")}, {m("tan 0° = 0")}</div>'
     f'<div class=s>θ বড় হতে হতে 90° এর দিকে গেলে লম্ব → 1, ভূমি → 0 ⇒ {m("sin 90° = 1")}, {m("cos 90° = 0")}; {m("tan 90°")} = {tf("1", "0")} — <b>অসংজ্ঞায়িত</b></div></div><div class="fig">{fig_0_90()}</div></div>'],
    f'{m("cot 0°")} ও {m("cosec 0°")}, {m("tan 90°")} ও {m("sec 90°")} অসংজ্ঞায়িত'))

# ২ টেবিল
H.append('<h2>২. মানের টেবিল ও মনে রাখার কৌশল</h2>')
V = ['0', '30°', '45°', '60°', '90°']
row = lambda nm, vals: f'<tr><td><b>{m(nm)}</b></td>' + ''.join(f'<td>{v}</td>' for v in vals) + '</tr>'
r = lambda x_: rt(m(x_)); half = lambda x_: F(rt(m(x_)), m('2'))
H.append('<table class="t"><tr><th>অনুপাত</th>' + ''.join(f'<th>{m(v)}</th>' for v in V) + '</tr>'
         + row('sin', [m('0'), tf('1', '2'), F(m('1'), r('2')), half('3'), m('1')]) + row('cos', [m('1'), half('3'), F(m('1'), r('2')), tf('1', '2'), m('0')])
         + row('tan', [m('0'), F(m('1'), r('3')), m('1'), r('3'), 'অসংজ্ঞায়িত']) + row('cosec', ['অসংজ্ঞায়িত', m('2'), r('2'), F(m('2'), r('3')), m('1')])
         + row('sec', [m('1'), F(m('2'), r('3')), r('2'), m('2'), 'অসংজ্ঞায়িত']) + row('cot', ['অসংজ্ঞায়িত', r('3'), m('1'), F(m('1'), r('3')), m('0')]) + '</table>')
H.append('<div class="row2"><div>' + box('মনে রাখার কৌশল', f'<b>sin</b> এর মান: {half("0")}, {half("1")}, {half("2")}, {half("3")}, {half("4")} — অর্থাৎ 0, 1, 2, 3, 4 এর বর্গমূলকে 2 দিয়ে ভাগ!<br><b>cos</b> একই মান <b>উল্টো ক্রমে</b>। <b>tan</b> = sin ÷ cos। বাকি তিনটি এদের উল্টো।', 'y')
         + '</div><div>' + box('পূরক কোণের সম্পর্ক', f'{m("sin(90° − θ) = cos θ")}<br>{m("cos(90° − θ) = sin θ")}<br>{m("tan(90° − θ) = cot θ")}<br>তাই {m("sin 30° = cos 60°")}, {m("tan 30° = cot 60°")}। কোণ বাড়লে sin, tan বাড়ে; cos কমে।', 'g') + '</div></div>')

# ৩ বাস্তব জীবন
H.append('<h2>৩. বাস্তব জীবনে বিশেষ কোণ</h2>')
H.append('<div class="row2"><div>' + box('উচ্চতা মাপার সহজ কৌশল', f'''<ul><li><b>45° এ ছায়া = উচ্চতা:</b> সূর্য যখন 45° উপরে, তখন গাছ বা ভবনের ছায়ার দৈর্ঘ্যই তার উচ্চতা ({m("tan 45° = 1")})।</li>
<li><b>ঘুড়ি:</b> 100 মিটার সুতা 30° কোণে উড়লে ঘুড়ির উচ্চতা = 100 × {m("sin 30°")} = 50 মিটার।</li><li><b>পরের অধ্যায় (দূরত্ব ও উচ্চতা)</b> পুরোটাই এই মানগুলোর উপর দাঁড়িয়ে।</li></ul>''', 'g')
         + '</div><div>' + box('নকশা ও নিরাপত্তা', f'''<ul><li><b>মই:</b> দেয়ালে মই প্রায় 60°–75° কোণে রাখলে নিরাপদ; 60° এ গোড়ার দূরত্ব = মইয়ের অর্ধেক ({m("cos 60°")} = ½)।</li>
<li><b>ছাদ ও স্লাইড:</b> টিনের চাল বা খেলার মাঠের স্লিপার সাধারণত 30°–45° ঢালে বানানো হয়।</li><li><b>সৌর প্যানেল:</b> বাংলাদেশে প্যানেল প্রায় 23°–25° হেলিয়ে বসালে সারা বছর বেশি আলো পায়।</li></ul>''', 'g') + '</div></div>')

# ৪ উদাহরণ
H.append('<h2>৪. সমাধানকৃত উদাহরণ (বইয়ের প্রশ্নের ধরনে)</h2>')
N_ = [0]
def ex(lv, q, steps, ans):
    N_[0] += 1; return sv(f'উদাহরণ {bn(N_[0])}', lv, q, steps, ans)
H.append('<h3>ক. মান নির্ণয়</h3>')
H.append(ex(E, f'{m("sin θ")} = {F(rt(m("3")), m("2"))} হলে {m("tan θ")} এর মান কত? (θ সূক্ষ্মকোণ)', [f'{m("sin 60°")} = {F(rt(m("3")), m("2"))} ⇒ {m("θ = 60°")} ⇒ {m("tan θ")} = {rt(m("3"))}'], rt(m('3'))))
H.append(ex(E, f'মান নির্ণয় করো: {F(m("1 − ") + sq("tan") + m(" 30°"), m("1 + ") + sq("tan") + m(" 30°"))}',
    [f'{sq("tan")}{m(" 30°")} = {tf("1", "3")} ⇒ {F(m("1 − ") + tf("1", "3"), m("1 + ") + tf("1", "3"))} = {F(tf("2", "3"), tf("4", "3"))} = {tf("1", "2")}', f'লক্ষ করো, এটি {m("cos 60°")} এর সমান!'], tf('1', '2')))
H.append(ex(E, f'মান নির্ণয় করো: {m("2")}{sq("sin")}{m(" 45° + 3")}{sq("tan")}{m(" 30° − ")}{sq("cos")}{m(" 60°")}',
    [f'= 2 × {tf("1", "2")} + 3 × {tf("1", "3")} − {tf("1", "4")} = 1 + 1 − {tf("1", "4")} = {tf("7", "4")}'], tf('7', '4')))
H.append(box('সাবধান', f'{sq("sin")}{m(" 45°")} = ({F(m("1"), rt(m("2")))}){sup("2")} = {tf("1", "2")} — আগে মান বসাও, তারপর বর্গ করো। {m("sin 2θ ≠ 2 sin θ")}!', 'o'))
H.append('<h3>খ. দেখাও যে</h3>')
H.append(ex(E, f'দেখাও যে, {m("sin 60° cos 30° − cos 60° sin 30° = sin 30°")}',
    [f'বামপক্ষ = {F(rt(m("3")), m("2"))} × {F(rt(m("3")), m("2"))} − {tf("1", "2")} × {tf("1", "2")} = {tf("3", "4")} − {tf("1", "4")} = {tf("1", "2")} = {m("sin 30°")} = ডানপক্ষ'], 'দেখানো হলো'))
H.append(ex(M, f'{m("A = 30°")} হলে দেখাও যে, {m("cos 2A")} = {F(m("1 − ") + sq("tan") + m("A"), m("1 + ") + sq("tan") + m("A"))}',
    [f'বামপক্ষ = {m("cos 60°")} = {tf("1", "2")}', f'ডানপক্ষ = উদাহরণ ২ এর মতো = {tf("1", "2")}'], 'দেখানো হলো'))
H.append('<h3>গ. দুটি কোণ নির্ণয়</h3>')
H.append(ex(M, f'{m("sin(A + B) = 1")} এবং {m("cos(A − B)")} = {F(rt(m("3")), m("2"))}, {m("A, B")} সূক্ষ্মকোণ হলে {m("A")} ও {m("B")} এর মান নির্ণয় করো।',
    [f'{m("sin(A + B) = sin 90°")} ⇒ {m("A + B = 90°")} ⋯ (i)', f'{m("cos(A − B) = cos 30°")} ⇒ {m("A − B = 30°")} ⋯ (ii)', f'যোগ: {m("2A = 120°")} ⇒ {m("A = 60°")}, {m("B = 30°")}'], f'{m("A = 60°, B = 30°")}'))
H.append('<h3>ঘ. ত্রিকোণমিতিক সমীকরণ সমাধান</h3>')
H.append(box('সমাধানের কৌশল', f'<ol><li>একটিমাত্র অনুপাতে আনো ({sq("sin")} = 1 − {sq("cos")} ইত্যাদি)।</li><li>দ্বিঘাত সমীকরণের মতো উৎপাদকে বিশ্লেষণ করো।</li><li>প্রতিটি মান টেবিলের সাথে মিলিয়ে কোণ বের করো; শর্ত (সূক্ষ্মকোণ, 0° ≤ θ ≤ 90°) দেখে অগ্রহণযোগ্য মান বাদ দাও।</li></ol>', 'y'))
H.append(ex(M, f'সমাধান করো: {m("2")}{sq("cos")}{m(" θ + 3 sin θ − 3 = 0")}, θ সূক্ষ্মকোণ।',
    [f'{m("2(1 − ")}{sq("sin")}{m(" θ) + 3 sin θ − 3 = 0")} ⇒ {m("2")}{sq("sin")}{m(" θ − 3 sin θ + 1 = 0")}', f'{m("(2 sin θ − 1)(sin θ − 1) = 0")} ⇒ {m("sin θ")} = {tf("1", "2")} অথবা 1',
     f'{m("sin θ = 1")} ⇒ θ = 90° (সূক্ষ্মকোণ নয়, বাদ); {m("sin θ")} = {tf("1", "2")} ⇒ θ = 30°'], 'θ = 30°'))
H.append(ex(M, f'সমাধান করো: {rt(m("3"))}{sq("tan")}{m(" θ − (1 + ")}{rt(m("3"))}{m(")tan θ + 1 = 0")}',
    [f'উৎপাদকে: {m("(")}{rt(m("3"))}{m(" tan θ − 1)(tan θ − 1) = 0")}', f'{m("tan θ")} = {F(m("1"), rt(m("3")))} ⇒ θ = 30°; অথবা {m("tan θ = 1")} ⇒ θ = 45°'], 'θ = 30° অথবা 45°'))
H.append(ex(M, f'সমাধান করো: {tf("cos A − sin A", "cos A + sin A")} = {F(m("1 − ") + rt(m("3")), m("1 + ") + rt(m("3")))}',
    [f'লব-হরকে {m("cos A")} দিয়ে ভাগ: {tf("1 − tan A", "1 + tan A")} = {F(m("1 − ") + rt(m("3")), m("1 + ") + rt(m("3")))}', f'তুলনা করে (বা যোজন-বিয়োজন করে) {m("tan A")} = {rt(m("3"))} ⇒ {m("A = 60°")}'], f'{m("A = 60°")}'))
H.append(ex(E, f'{m("△ABC")} এ {m("∠B = 90°")}, {m("AB")} = {rt(m("3"))} সে.মি., {m("AC")} = 2 সে.মি.। {m("∠A")} ও {m("∠C")} নির্ণয় করো।',
    [f'{m("BC")} = {rt(m("4 − 3"))} = 1 সে.মি.', f'{m("sin C")} = {tf("AB", "AC")} = {F(rt(m("3")), m("2"))} ⇒ {m("∠C = 60°")} ⇒ {m("∠A = 30°")}'], f'{m("∠A = 30°, ∠C = 60°")}'))

# ৫ প্র্যাকটিস
H.append('<h2>৫. প্র্যাকটিস: পাঠ্যবইয়ের প্রশ্ন (অনুশীলনী ৯.২)</h2>')
H.append('<p>প্রশ্নগুলো পাঠ্যবই থেকে হুবহু। নিজে করে উত্তর মিলিয়ে নাও।</p>')
o4 = lambda a, b, c, d: f'<br>ক) {a} &nbsp; খ) {b} &nbsp; গ) {c} &nbsp; ঘ) {d}'
Q = [
 (f'{m("cos θ")} = {tf("1", "2")} হলে, {m("cot θ")} এর মান কোনটি?' + o4(F(m('1'), rt(m('3'))), m('1'), rt(m('3')), m('2')), f'ক) {F(m("1"), rt(m("3")))}'),
 (f'{sq("cos")}{m("θ − ")}{sq("sin")}{m("θ")} = {tf("1", "3")} হলে, {m("cos")}{sup("4")}{m("θ − sin")}{sup("4")}{m("θ")} এর মান কত?' + o4(m('3'), m('2'), m('1'), tf('1', '3')), f'ঘ) {tf("1", "3")}'),
 (f'{m("cot(θ − 30°)")} = {F(m("1"), rt(m("3")))} হলে, {m("sin θ")} = কত?' + o4(tf('1', '2'), m('0'), m('1'), F(rt(m('3')), m('2'))), 'গ) 1'),
 (f'{m("tan(3A)")} = {rt(m("3"))} হলে, {m("A")} = কত?' + o4(m('45°'), m('30°'), m('20°'), m('15°')), 'গ) 20°'),
 (f'মান নির্ণয় করো: {F(m("1 − ") + sq("cot") + m("60°"), m("1 + ") + sq("cot") + m("60°"))}', tf('1', '2')),
 (f'মান নির্ণয় করো: {m("tan 45° · ")}{sq("sin")}{m("60° · tan 30° · tan 60°")}', tf('3', '4')),
 (f'মান নির্ণয় করো: {F(m("1 − ") + sq("cos") + m("60°"), m("1 + ") + sq("cos") + m("60°"))} + {sq("sec")}{m("60°")}', tf('23', '5')),
 (f'মান নির্ণয় করো: {m("cos 45° · ")}{sq("cot")}{m("60° · ")}{sq("cosec")}{m("30°")}', F(m('2') + rt(m('2')), m('3'))),
 (f'দেখাও যে, {sq("cos")}{m("30° − ")}{sq("sin")}{m("30° = cos 60°")}', 'উভয় পক্ষ ½'),
 (f'দেখাও যে, {m("sin 60° · cos 30° + cos 60° · sin 30° = sin 90°")}', 'উভয় পক্ষ 1'),
 (f'দেখাও যে, {m("cos 60° · cos 30° + sin 60° · sin 30° = cos 30°")}', f'উভয় পক্ষ {F(rt(m("3")), m("2"))}'),
 (f'দেখাও যে, {m("sin 3A = cos 3A")} যদি {m("A = 15°")} হয়।', f'{m("sin 45° = cos 45°")}'),
 (f'দেখাও যে, {m("sin 2A")} = {F(m("2tan A"), m("1 + ") + sq("tan") + m("A"))} যদি {m("A = 45°")} হয়।', 'উভয় পক্ষ 1'),
 (f'দেখাও যে, {m("tan 2A")} = {F(m("2tan A"), m("1 − ") + sq("tan") + m("A"))} যদি {m("A = 30°")} হয়।', f'উভয় পক্ষ {rt(m("3"))}'),
 (f'{m("2cos (A + B) = 1 = 2sin (A − B)")} এবং {m("A, B")} সূক্ষ্মকোণ হলে দেখাও যে, {m("A = 45°, B = 15°")}।', f'{m("A + B = 60°, A − B = 30°")}'),
 (f'{m("cos (A − B) = 1, 2sin (A + B)")} = {rt(m("3"))} এবং {m("A, B")} সূক্ষ্মকোণ হলে, {m("A")} এবং {m("B")} এর মান নির্ণয় করো।', f'{m("A = B = 30°")}'),
 (f'সমাধান করো: {tf("cos A − sin A", "cos A + sin A")} = {F(rt(m("3")) + m(" − 1"), rt(m("3")) + m(" + 1"))}', f'{m("A = 30°")}'),
 (f'{m("A")} ও {m("B")} সূক্ষ্মকোণ এবং {m("cot (A + B) = 1, cot (A − B)")} = {rt(m("3"))} হলে, {m("A")} ও {m("B")} এর মান নির্ণয় করো।', f'{m("A")} = 37{tf("1", "2")}°, {m("B")} = 7{tf("1", "2")}°'),
 (f'দেখাও যে, {m("cos 3A = 4")}{m("cos")}{sup("3")}{m("A − 3cos A")} যদি {m("A = 30°")} হয়।', 'উভয় পক্ষ 0'),
 (f'সমাধান করো: {m("sin θ + cos θ = 1")}, যখন {m("0° ≤ θ ≤ 90°")}', 'θ = 0° অথবা 90°'),
 (f'সমাধান করো: {sq("cos")}{m("θ − ")}{sq("sin")}{m("θ = 2 − 5cos θ")} যখন θ সূক্ষ্মকোণ।', f'{m("(2cos θ − 1)(cos θ + 3) = 0")} ⇒ θ = 60°'),
 (f'সমাধান করো: {m("2")}{sq("sin")}{m("θ + 3cos θ − 3 = 0")}, θ সূক্ষ্মকোণ।', f'{m("cos θ")} = ½ বা 1 ⇒ θ = 60°'),
 (f'সমাধান করো: {sq("tan")}{m("θ − (1 + ")}{rt(m("3"))}{m(")tan θ + ")}{rt(m("3"))}{m(" = 0")}', 'θ = 45° অথবা 60°'),
 (f'মান নির্ণয় করো: {m("3")}{sq("cot")}{m("60° + ")}{tf("1", "4")}{sq("cosec")}{m("30° + 5")}{sq("sin")}{m("45° − 4")}{sq("cos")}{m("60°")}', tf('7', '2')),
 (f'{m("△ABC")} এর {m("∠B = 90°, AB = 5")} সে.মি., {m("BC = 12")} সে.মি.। ক) {m("AC")} এর দৈর্ঘ্য নির্ণয় করো। খ) {m("∠C = θ")} হলে {m("sin θ + cos θ")} এর মান নির্ণয় করো। গ) উদ্দীপকের আলোকে দেখাও যে, {sq("sec")}{m("A + ")}{sq("cosec")}{m("A = ")}{sq("sec")}{m("A . ")}{sq("cosec")}{m("A")}',
  f'ক) 13 সে.মি. খ) {tf("17", "13")} গ) উভয় পক্ষ সরল করলে {F(m("1"), sq("sin") + sq("cos"))}')]
items = ''.join(f'<li>{q}<div class="pf" style="font-size:10.5pt"><i>উত্তর/ইঙ্গিত: {h}</i></div></li>' for q, h in Q)
H.append(f'<div class="box y pr"><div class="bt">অনুশীলনী ৯.২ (১–২৫)</div><ol>{items}</ol></div>')
NQ = [
 (f'{m("0° ≤ θ ≤ 90°")} এর জন্য, {m("sin θ")} এর সর্বোচ্চ মান কত?' + o4(m('−1'), m('0'), tf('1', '2'), m('1')), 'ঘ) 1'),
 (f'{m("ABC")} সমকোণী ত্রিভুজে অতিভুজ {m("AC = 2, AB = 1")} হলে— (i) {m("∠ACB = 30°")} (ii) {m("tan A")} = {rt(m("3"))} (iii) {m("sin(A + C) = 0")} নিচের কোনটি সঠিক?' + o4('i', 'ii', 'i ও ii', 'ii ও iii'), 'গ) i ও ii'),
 (f'(উপরের ত্রিভুজ) {m("tan C")} = কত?' + o4(m('2'), rt(m('3')), m('1'), F(m('1'), rt(m('3')))), f'ঘ) {F(m("1"), rt(m("3")))}'),
 (f'(উপরের ত্রিভুজ) {sq("sin")}{m("A − ")}{sq("cos")}{m("A")} এর মান কত?' + o4(tf('1', '2'), F(rt(m('3')), m('2')), m('1'), m('0')), f'ক) {tf("1", "2")}'),
 (f'সৃজনশীল: {m("sinθ = p, cos θ = q, tan θ = r")}, যেখানে θ সূক্ষ্মকোণ। ক) {m("r")} = {rt(m("(3)") + sup("−1"))} হলে, θ এর মান নির্ণয় করো। খ) {m("p + q")} = {rt(m("2"))} হলে, প্রমাণ করো যে, {m("θ = 45°")}। গ) {m("7p")}{sup("2")}{m(" + 3q")}{sup("2")}{m(" = 4")} হলে, দেখাও যে, {m("tan θ")} = {F(m("1"), rt(m("3")))}',
  f'ক) 30° খ) {m("(p − q)")}{sup("2")} = 2 − {m("(p + q)")}{sup("2")} = 0 ⇒ {m("p = q")} গ) {m("4p")}{sup("2")} = 1 ⇒ {m("p")} = ½'),
 (f'সংক্ষিপ্ত: ক) দেখাও যে, {sq("tan")}{m("A − ")}{sq("sin")}{m("A = ")}{sq("tan")}{m("A · ")}{sq("sin")}{m("A")}। খ) {m("ΔABC")}-এর {m("∠B = 90°, BC = 6")} সে.মি. এবং {m("AB = 8")} সে.মি. হলে, {m("sinA")} এর মান নির্ণয় করো। গ) {sq("sin")}{m("A = 1 + ")}{sq("cos")}{m("A")} হলে, {m("A")} এর মান নির্ণয় করো; যখন {m("A")} সূক্ষ্মকোণ। ঘ) {m("A = 15°")} হলে দেখাও যে, {m("cos")}{sup("3")}{m("3A = sin")}{sup("3")}{m("3A")}।',
  f'খ) {tf("3", "5")} গ) {m("cos")}{sup("2")}{m("A = 0")} ⇒ A = 90° (তাই সূক্ষ্মকোণে সমাধান নেই — সূক্ষ্মকোণ শর্তটি লক্ষ করো) ঘ) {m("cos 45° = sin 45°")}')]
items2 = ''.join(f'<li>{q}<div class="pf" style="font-size:10.5pt"><i>উত্তর: {h}</i></div></li>' for q, h in NQ)
H.append(f'<div class="box y pr"><div class="bt">পাঠ্যবইয়ের নমুনা প্রশ্ন</div><ol>{items2}</ol></div>')

# ৬ MCQ
H.append('<h2>৬. বহুনির্বাচনি অনুশীলন</h2>')
import re as _re
def mcq(no, q, ops):
    w2 = max(len(_re.sub('<[^>]+>', '', o)) for o in ops) > 14
    return f'<div class="mcq"><b>{bn(no)}.</b> {q}<div class="op{" w2" if w2 else ""}">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
assert eq(ta(60) * ct(60), 1) and eq(si(30) + co(60), 1) and eq(2 * si(30) * co(30), si(60)) and eq(se(60) ** 2 - ta(60) ** 2, 1)
MQ = [(f'{m("tan 60° · cot 60°")} = ?', [m('0'), m('1'), rt(m('3')), m('3')]),
      (f'{m("sin 30° + cos 60°")} = ?', [tf('1', '2'), m('1'), F(rt(m('3')), m('2')), m('2')]),
      (f'কোনটি অসংজ্ঞায়িত?', [m('sin 90°'), m('cos 90°'), m('tan 90°'), m('cot 90°')]),
      (f'{m("2 sin 30° cos 30°")} = ?', [m('sin 30°'), m('cos 60°'), m('sin 60°'), m('tan 60°')]),
      (f'{m("sin(90° − θ)")} = ?', [m('sin θ'), m('cos θ'), m('tan θ'), m('sec θ')]),
      (f'{sq("sec")}{m("60° − ")}{sq("tan")}{m("60°")} = ?', [m('0'), m('1'), m('2'), m('3')])]
for i, (q, o) in enumerate(MQ): H.append(mcq(i + 1, q, o))
H.append(box('উত্তরমালা', '<div class="key" style="grid-template-columns:repeat(6,1fr)">' + ''.join(f'<div>{bn(i+1)}. {k_}</div>' for i, k_ in enumerate('খখগগখখ')) + '</div>'))

# ৭
H.append('<h2>৭. যে ভুলগুলো এড়াবে</h2>')
H.append('<div class="row2"><div>' + box('কমন মিসটেক', f'<ul><li>{m("sin 30°")} আর {m("cos 30°")} এর মান অদলবদল</li><li>{sq("sin")}{m("45°")} কে {F(m("1"), rt(m("2")))} লেখা (আসলে ½)</li><li>{m("sin(A + B) = sin A + sin B")} ধরে নেওয়া — ভুল!</li><li>সমীকরণে "সূক্ষ্মকোণ" শর্ত না দেখে 90° বা 0° রেখে দেওয়া</li><li>{m("tan 90°")} এর মান লেখা — এটি অসংজ্ঞায়িত</li></ul>', 'o')
         + '</div><div>' + box('এক নজরে', f'<ul><li>30-60-90 ত্রিভুজ: {m("1 : ")}{rt(m("3"))}{m(" : 2")}</li><li>45-45-90 ত্রিভুজ: {m("1 : 1 : ")}{rt(m("2"))}</li><li>sin: {half("0")}, {half("1")}, {half("2")}, {half("3")}, {half("4")}</li><li>cos উল্টো ক্রমে; tan = sin/cos</li><li>{m("sin(90° − θ) = cos θ")}</li></ul>', 'g') + '</div></div>')

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10-9.2.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">অংকবাড়ি+ · SSC সাধারণ গণিত · অনুশীলনী ৯.২ · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
