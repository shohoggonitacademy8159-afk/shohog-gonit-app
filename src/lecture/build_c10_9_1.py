"""SSC সাধারণ গণিত অধ্যায় ৯, অনুশীলনী ৯.১ — ত্রিকোণমিতিক অনুপাত ও অভেদ: অংকবাড়ির নিজস্ব লেকচার শীট।
কালপুরুষ ফন্ট, সাদা-কালো, স্পষ্ট জলছাপ (build_c10_16_1.py এর সাজসজ্জা)। সূত্রের জ্যামিতিক প্রমাণ ও বাস্তব জীবনে ব্যবহারসহ।
উদাহরণ নিজস্ব (বইয়ের প্রশ্নের ধরনে); পাঠ্যবইয়ের ১–২৫ নং প্রশ্ন হুবহু "প্র্যাকটিস" অংশে — অভেদগুলো কোডে সংখ্যা বসিয়ে যাচাই করা।
চালাও: python3 src/lecture/build_c10_9_1.py → src/lecture/pdf/lecture-c10-9.1.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, asyncio, math, re
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_s = open(os.path.join(ROOT, 'src/lecture/build_c10_16_1.py'), encoding='utf-8').read().split('"""', 2)[2]
exec(_s.split("\nH = ['<div class=\"wm\">")[0])   # CSS, rt, fr, S, Ln, Tx, Tb, poly, rsq, sv, box, fm …
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10-9.1.pdf')
CSS += '.box.pr{break-inside:auto}.pr li{margin:6px 0;break-inside:avoid}.pr i{color:#333}.pf{margin:4px 0 0 0}'
UP = ('log', 'lt', 'gt', 'nbsp', 'sin', 'cos', 'tan', 'cot', 'sec', 'cosec')
def m(s):   # ত্রিকোণমিতিক নাম সোজা অক্ষরে, বাকি একক বর্ণ ইটালিক
    def it(mo):
        w = mo.group(0)
        return w if w in UP else ''.join(f'<i>{c}</i>' for c in w)
    return '<span class="m">' + re.sub(r'(?<![&A-Za-z])[A-Za-z]+', it, s) + '</span>'
def tf(a, b): return F(m(a), m(b))
def sq(s_): return m(s_) + sup('2')

# ---------- যাচাই: পাঠ্যবইয়ের অভেদ (৬–২১) কয়েকটি কোণে ----------
def ck(fn, angs=(17, 29, 41, 53, 71)):
    for d in angs:
        A = math.radians(d); s, c, t = math.sin(A), math.cos(A), math.tan(A); cs, se, ct = 1 / s, 1 / c, 1 / t
        l, r = fn(s, c, t, cs, se, ct); assert math.isclose(l, r, rel_tol=1e-9, abs_tol=1e-12), (d, l, r)
I = {'৬ক': lambda s, c, t, cs, se, ct: (1 / se ** 2 + 1 / cs ** 2, 1), '৬খ': lambda s, c, t, cs, se, ct: (1 / c ** 2 - 1 / ct ** 2, 1), '৬গ': lambda s, c, t, cs, se, ct: (1 / s ** 2 - 1 / t ** 2, 1),
     '৭ক': lambda s, c, t, cs, se, ct: (s / cs + c / se, 1), '৭খ': lambda s, c, t, cs, se, ct: (se / c - t / ct, 1), '৭গ': lambda s, c, t, cs, se, ct: (1 / (1 + s * s) + 1 / (1 + cs * cs), 1),
     '৮ক': lambda s, c, t, cs, se, ct: (t / (1 - ct) + ct / (1 - t), se * cs + 1), '৮খ': lambda s, c, t, cs, se, ct: (1 / (1 + t * t) + 1 / (1 + ct * ct), 1),
     '৯': lambda s, c, t, cs, se, ct: (c / (1 - t) + s / (1 - ct), s + c), '১০': lambda s, c, t, cs, se, ct: (t * math.sqrt(1 - s * s), s),
     '১১': lambda s, c, t, cs, se, ct: ((se + t) / (cs + ct), (cs - ct) / (se - t)), '১২': lambda s, c, t, cs, se, ct: (cs / (cs - 1) + cs / (cs + 1), 2 * se * se),
     '১৩': lambda s, c, t, cs, se, ct: (1 / (1 + s) + 1 / (1 - s), 2 * se * se), '১৪': lambda s, c, t, cs, se, ct: (1 / (cs - 1) - 1 / (cs + 1), 2 * t * t),
     '১৫': lambda s, c, t, cs, se, ct: (s / (1 - c) + (1 - c) / s, 2 * cs), '১৬': lambda s, c, t, cs, se, ct: (t / (se + 1) - (se - 1) / t, 0),
     '১৭': lambda s, c, t, cs, se, ct: ((t + se) ** 2, (1 + s) / (1 - s)), '১৯': lambda s, c, t, cs, se, ct: (math.sqrt((1 - s) / (1 + s)), se - t),
     '২০': lambda s, c, t, cs, se, ct: (math.sqrt((se + 1) / (se - 1)), ct + cs)}
for k_, fn in I.items(): ck(fn)
for a_, b_ in ((20, 50), (35, 65)):   # ১৮
    A, B = math.radians(a_), math.radians(b_); assert math.isclose((1 / math.tan(A) + math.tan(B)) / (1 / math.tan(B) + math.tan(A)), math.tan(B) / math.tan(A))
A = math.radians(math.degrees(math.atan(math.sqrt(2) - 1)) + 0); assert math.isclose(math.cos(A) + math.sin(A), math.sqrt(2) * math.cos(A)) and math.isclose(math.cos(A) - math.sin(A), math.sqrt(2) * math.sin(A))   # ২১
# নিজস্ব উদাহরণ ও উত্তর
assert Fr(4, 4) and math.isclose(math.sqrt(1 - Fr(3, 4) ** 2), math.sqrt(7) / 4)                                      # বই ২
assert 8 ** 2 + 15 ** 2 == 17 ** 2 and 5 ** 2 + 12 ** 2 == 13 ** 2 and 6 ** 2 + 8 ** 2 == 10 ** 2
A60 = math.radians(60); assert math.isclose(math.sqrt(3) * math.sin(A60) * math.cos(A60), 0.75)                        # বই ৫
A30 = math.radians(30); assert math.isclose((1 / math.sin(A30) ** 2 - 1 / math.cos(A30) ** 2) / (1 / math.sin(A30) ** 2 + 1 / math.cos(A30) ** 2), 0.5)   # বই ২২
assert Fr(1) / Fr(4, 3) == Fr(3, 4) and Fr(1) / 3 == Fr(1, 3)                                                           # বই ২৩, উদা.
assert math.isclose(2 - math.sqrt(3), math.sqrt(7 - 4 * math.sqrt(3))) and math.isclose(1 / math.sin(A30) - 1 / math.tan(A30), 2 - math.sqrt(3))   # বই ২৫গ
ck(lambda s, c, t, cs, se, ct: (1 / (1 + c) + 1 / (1 - c), 2 * cs * cs)); ck(lambda s, c, t, cs, se, ct: (s / (1 + c) + (1 + c) / s, 2 * cs))
ck(lambda s, c, t, cs, se, ct: (math.sqrt((1 - c) / (1 + c)), cs - ct)); ck(lambda s, c, t, cs, se, ct: ((ct + cs) ** 2, (1 + c) / (1 - c)))
ck(lambda s, c, t, cs, se, ct: (1 / (se - 1) - 1 / (se + 1), 2 * ct * ct)); ck(lambda s, c, t, cs, se, ct: (ct * math.sqrt(1 - c * c), c))
Ae = math.atan(Fr(3, 4)); assert math.isclose((3 * math.sin(Ae) - 4 * math.cos(Ae)) / (3 * math.sin(Ae) + 4 * math.cos(Ae)), -7 / 25) and math.isclose(Fr(9 - 16, 9 + 16), -7 / 25)

# ---------- চিত্র ----------
def tri(lab=('A', 'B', 'C'), sides=('অতিভুজ', 'লম্ব', 'ভূমি'), w=200, h=150, ang='θ'):
    B, C, A = (20, h - 20), (w - 20, h - 20), (w - 20, 20)
    return S(w + 30, h + 10, poly([B, C, A]) + rsq(C, -1, -1) + f'<path d="M{B[0]+28},{B[1]} A28 28 0 0 0 {B[0]+24},{B[1]-15}" fill="none" stroke="#111"/>'
             + Tx((B[0] + 40, B[1] - 6), ang, 12) + Tx((B[0] - 8, B[1] + 6), lab[1]) + Tx((C[0] + 8, C[1] + 6), lab[2]) + Tx((A[0] + 8, A[1]), lab[0])
             + Tb(((B[0] + A[0]) / 2 - 18, (B[1] + A[1]) / 2 - 6), sides[0]) + Tb((A[0] + 22, (A[1] + C[1]) / 2), sides[1]) + Tb(((B[0] + C[0]) / 2, C[1] + 16), sides[2]))
def similar():
    O = (20, 150); k = 55 / 100
    Y = lambda X_: 150 - k * (X_ - 20)
    P1, Q1, P2, Q2 = (120, 150), (120, Y(120)), (230, 150), (230, Y(230))
    return S(265, 175, Ln(O, (250, 150), 1.4) + Ln(O, (250, Y(250)), 1.4) + Ln(P1, Q1, 1.4) + Ln(P2, Q2, 1.4) + rsq(P1, -1, -1, 7) + rsq(P2, -1, -1, 7)
             + f'<path d="M48,150 A28 28 0 0 0 44.5,136.6" fill="none" stroke="#111"/>' + Tx((58, 145), 'θ', 11) + Tx((14, 160), 'O') + Tx((120, 166), 'M') + Tx((230, 166), 'N') + Tx((112, Q1[1] - 4), 'P') + Tx((222, Q2[1] - 4), 'Q'))
def ucirc():
    c = (90, 100); R = 70; P = (c[0] + R * math.cos(math.radians(40)), c[1] - R * math.sin(math.radians(40)))
    return S(190, 180, f'<circle cx="{c[0]}" cy="{c[1]}" r="{R}" fill="none" stroke="#111" stroke-width="1.2"/>' + Ln((10, c[1]), (180, c[1]), 1) + Ln((c[0], 20), (c[0], 175), 1)
             + Ln(c, P, 1.8) + Ln(P, (P[0], c[1]), 1.4, True) + rsq((P[0], c[1]), -1, -1, 6) + Tx((c[0] + 30, c[1] - 6), 'θ', 11) + Tx((c[0] + 18, c[1] - 30), '1', 11, False)
             + Tb((P[0] + 22, (P[1] + c[1]) / 2), 'sin θ', 10) + Tb(((c[0] + P[0]) / 2, c[1] + 14), 'cos θ', 10))

H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC সাধারণ গণিত · অধ্যায় ৯</div><div class="cv2">অনুশীলনী ৯.১</div><div class="cv3">ত্রিকোণমিতিক অনুপাত ও অভেদ</div>
<div class="cvbar"><span>ছয়টি অনুপাত</span><span>সূত্রের জ্যামিতিক প্রমাণ</span><span>অভেদ প্রমাণের কৌশল</span><span>বাস্তব জীবনে ব্যবহার</span></div>
<div class="free">অংকবাড়ি+ এর নিজস্ব লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

# ১ সংজ্ঞা
H.append('<h2>১. ছয়টি ত্রিকোণমিতিক অনুপাত</h2>')
H.append(f'<p>সমকোণী ত্রিভুজ {m("ABC")} এ {m("∠C")} = 90° এবং সূক্ষ্মকোণ {m("∠ABC = θ")}। কোণ θ এর <b>বিপরীত</b> বাহু = লম্ব ({m("AC")}), কোণের <b>সংলগ্ন</b> বাহু = ভূমি ({m("BC")}), সমকোণের বিপরীত বাহু = অতিভুজ ({m("AB")})।</p>')
H.append(f'''<div class="gx"><div><table class="t"><tr><th>অনুপাত</th><th>সংজ্ঞা</th><th>উল্টো (বিপরীত) অনুপাত</th></tr>
<tr><td>{m("sin θ")}</td><td>{tf("লম্ব", "অতিভুজ")} = {tf("AC", "AB")}</td><td>{m("cosec θ")} = {tf("AB", "AC")} = {tf("1", "sin θ")}</td></tr>
<tr><td>{m("cos θ")}</td><td>{tf("ভূমি", "অতিভুজ")} = {tf("BC", "AB")}</td><td>{m("sec θ")} = {tf("AB", "BC")} = {tf("1", "cos θ")}</td></tr>
<tr><td>{m("tan θ")}</td><td>{tf("লম্ব", "ভূমি")} = {tf("AC", "BC")}</td><td>{m("cot θ")} = {tf("BC", "AC")} = {tf("1", "tan θ")}</td></tr></table></div><div class="fig">{tri()}</div></div>''')
H.append(box('মনে রাখার কৌশল', f'<b>sin = লম্ব/অতিভুজ, cos = ভূমি/অতিভুজ, tan = লম্ব/ভূমি</b> — বাকি তিনটি এদের উল্টো (cosec ↔ sin, sec ↔ cos, cot ↔ tan)। {m("sin θ")} একটি সংখ্যা, {m("sin × θ")} নয়!', 'y'))

# ২ জ্যামিতিক প্রমাণ
H.append('<h2>২. সূত্রগুলোর জ্যামিতিক প্রমাণ</h2>')
H.append(sv('প্রমাণ ১', M, 'অনুপাতগুলো ত্রিভুজের আকারের উপর নির্ভর করে না — শুধু কোণের উপর নির্ভর করে।',
    [f'<div class="gx"><div><div class=s>কোণ {m("∠XOY = θ")} এর বাহু {m("OX")} এর উপর {m("M, N")} দুটি বিন্দু নিই, সেখান থেকে লম্ব {m("PM, QN")} টানি।</div><div class=s>{m("△OPM")} ও {m("△OQN")} এ: {m("∠O")} সাধারণ, {m("∠OMP = ∠ONQ = 90°")} ⇒ ত্রিভুজ দুটি <b>সদৃশ</b>।</div><div class=s>সদৃশ ত্রিভুজের অনুরূপ বাহুর অনুপাত সমান: {tf("PM", "OP")} = {tf("QN", "OQ")}, অর্থাৎ যেকোনো ত্রিভুজ থেকেই {m("sin θ")} একই।</div><div class=s>একইভাবে অন্য পাঁচটি অনুপাতও ত্রিভুজের মাপের উপর নির্ভর করে না।</div></div><div class="fig">{similar()}</div></div>'],
    'অনুপাত কেবল কোণ θ এর মানের উপর নির্ভরশীল'))
H.append(sv('প্রমাণ ২', E, f'{m("tan θ")} = {tf("sin θ", "cos θ")} এবং {m("cot θ")} = {tf("cos θ", "sin θ")}',
    [f'{tf("sin θ", "cos θ")} = {tf("AC", "AB")} ÷ {tf("BC", "AB")} = {tf("AC", "AB")} × {tf("AB", "BC")} = {tf("AC", "BC")} = {m("tan θ")}', f'উল্টে নিলে {m("cot θ")} = {tf("cos θ", "sin θ")}'], 'প্রমাণিত'))
H.append(sv('প্রমাণ ৩', E, f'{sq("sin")}{m(" θ + ")}{sq("cos")}{m(" θ = 1")} — পিথাগোরাস থেকে',
    [f'সমকোণী {m("△ABC")} এ পিথাগোরাস: {sq("AC")} + {sq("BC")} = {sq("AB")}', f'উভয় পক্ষকে {sq("AB")} দিয়ে ভাগ করি: ({tf("AC", "AB")}){sup("2")} + ({tf("BC", "AB")}){sup("2")} = 1',
     f'⇒ {sq("sin")}{m(" θ + ")}{sq("cos")}{m(" θ = 1")}'], 'প্রমাণিত'))
H.append(sv('প্রমাণ ৪', E, f'{sq("sec")}{m(" θ − ")}{sq("tan")}{m(" θ = 1")} এবং {sq("cosec")}{m(" θ − ")}{sq("cot")}{m(" θ = 1")}',
    [f'পিথাগোরাসকে {sq("BC")} দিয়ে ভাগ: ({tf("AC", "BC")}){sup("2")} + 1 = ({tf("AB", "BC")}){sup("2")} ⇒ {sq("tan")}{m(" θ + 1 = ")}{sq("sec")}{m(" θ")}',
     f'পিথাগোরাসকে {sq("AC")} দিয়ে ভাগ: 1 + ({tf("BC", "AC")}){sup("2")} = ({tf("AB", "AC")}){sup("2")} ⇒ 1 + {sq("cot")}{m(" θ = ")}{sq("cosec")}{m(" θ")}'], 'প্রমাণিত'))
H.append(sv('প্রমাণ ৫', E, f'সূক্ষ্মকোণের জন্য {m("0 < sin θ < 1")}, {m("0 < cos θ < 1")}, কিন্তু {m("tan θ")} যেকোনো ধনাত্মক মান নিতে পারে',
    [f'<div class="gx"><div><div class=s>সমকোণী ত্রিভুজে অতিভুজ সবচেয়ে বড় বাহু ⇒ {tf("লম্ব", "অতিভুজ")} &lt; 1 এবং {tf("ভূমি", "অতিভুজ")} &lt; 1</div><div class=s>পাশের চিত্রে ব্যাসার্ধ 1 এর বৃত্তে লম্ব = {m("sin θ")}, ভূমি = {m("cos θ")} — দুটিই ব্যাসার্ধের চেয়ে ছোট।</div><div class=s>কিন্তু লম্ব ভূমির চেয়ে বড় হতেই পারে ⇒ {m("tan θ")} 1 এর বেশি হতে পারে (যেমন {m("tan 60° = ")}{rt(m("3"))})। তাই {m("sec θ, cosec θ")} সবসময় 1 এর বেশি।</div></div><div class="fig">{ucirc()}</div></div>'],
    f'{m("sin, cos")} ≤ 1; {m("sec, cosec")} ≥ 1; {m("tan, cot")} যেকোনো মান'))
H.append(box('তিন অভেদের পরিবার', f'<ul><li>{sq("sin")}{m("A + ")}{sq("cos")}{m("A = 1")} ⇒ {sq("sin")}{m("A = 1 − ")}{sq("cos")}{m("A")}, {sq("cos")}{m("A = 1 − ")}{sq("sin")}{m("A")}</li><li>{sq("sec")}{m("A − ")}{sq("tan")}{m("A = 1")} ⇒ {m("(sec A + tan A)(sec A − tan A) = 1")}</li><li>{sq("cosec")}{m("A − ")}{sq("cot")}{m("A = 1")} ⇒ {m("(cosec A + cot A)(cosec A − cot A) = 1")}</li></ul>', 'g'))

# ৩ বাস্তব জীবন
H.append('<h2>৩. বাস্তব জীবনে ত্রিকোণমিতি</h2>')
H.append('<div class="row2"><div>' + box('উচ্চতা ও দূরত্ব', f'''<ul><li><b>গাছ বা ভবনের উচ্চতা:</b> নিচ থেকে চূড়ার দিকে তাকানোর কোণ (উন্নতি কোণ) ও দূরত্ব মেপে উচ্চতা = দূরত্ব × {m("tan θ")} — উঠতে হয় না!</li>
<li><b>নদীর প্রস্থ:</b> পার না হয়েই অপর পাড়ের দূরত্ব মাপা যায়।</li><li><b>ছায়া:</b> সূর্যের কোণ জানলে ছায়ার দৈর্ঘ্য থেকে খুঁটির উচ্চতা।</li></ul>''', 'g') + '</div><div>' + box('নির্মাণ ও প্রযুক্তি', f'''<ul><li><b>র‍্যাম্প ও সিঁড়ি:</b> হুইলচেয়ারের র‍্যাম্প কত ঢালু হবে — {m("tan θ")} = উচ্চতা/দৈর্ঘ্য।</li>
<li><b>ছাদের চাল ও মই:</b> নিরাপদ কোণে মই রাখা, টিনের চালের ঢাল।</li><li><b>মোবাইল, GPS ও বিমান:</b> দিক ও দূরত্ব হিসাব, শব্দ ও আলোর তরঙ্গ — সবখানে {m("sin, cos")}।</li></ul>''', 'g') + '</div></div>')

# ৪ উদাহরণ
H.append('<h2>৪. সমাধানকৃত উদাহরণ (বইয়ের প্রশ্নের ধরনে)</h2>')
N_ = [0]
def ex(lv, q, steps, ans):
    N_[0] += 1; return sv(f'উদাহরণ {bn(N_[0])}', lv, q, steps, ans)
H.append('<h3>ক. সত্য-মিথ্যা যাচাই</h3>')
H.append(ex(E, f'যুক্তিসহ সত্য-মিথ্যা যাচাই করো: (ক) {m("cos A")} এর মান 1 এর চেয়ে বড় হতে পারে। (খ) {m("A")} এর কোনো মানের জন্য {m("cosec A")} = {tf("2", "3")}। (গ) {m("tan A")} = {tf("5", "2")} হতে পারে।',
    [f'(ক) মিথ্যা — ভূমি অতিভুজের চেয়ে ছোট, তাই {m("cos A")} &lt; 1', f'(খ) মিথ্যা — {m("cosec A")} = {tf("অতিভুজ", "লম্ব")} ≥ 1, কিন্তু {tf("2", "3")} &lt; 1', f'(গ) সত্য — লম্ব 5, ভূমি 2 নিলেই হয়; {m("tan")} এর কোনো সীমা নেই'], '(ক) মিথ্যা (খ) মিথ্যা (গ) সত্য'))
H.append('<h3>খ. একটি অনুপাত দেওয়া, বাকিগুলো নির্ণয়</h3>')
H.append(ex(E, f'{m("cos A")} = {tf("12", "13")} হলে, {m("A")} কোণের অন্যান্য ত্রিকোণমিতিক অনুপাত নির্ণয় করো।',
    [f'ভূমি = 12, অতিভুজ = 13 ধরি ⇒ লম্ব = {rt(m("169 − 144"))} = 5', f'{m("sin A")} = {tf("5", "13")}, {m("tan A")} = {tf("5", "12")}', f'{m("cosec A")} = {tf("13", "5")}, {m("sec A")} = {tf("13", "12")}, {m("cot A")} = {tf("12", "5")}'],
    f'{m("sin A")} = {tf("5", "13")}, {m("tan A")} = {tf("5", "12")}, {m("cosec A")} = {tf("13", "5")}, {m("sec A")} = {tf("13", "12")}, {m("cot A")} = {tf("12", "5")}'))
H.append(ex(E, f'দেওয়া আছে, {m("8 tan A = 15")}। {m("cos A")} ও {m("cosec A")} এর মান বের করো।',
    [f'{m("tan A")} = {tf("15", "8")} ⇒ লম্ব 15, ভূমি 8 ⇒ অতিভুজ = {rt(m("225 + 64"))} = 17', f'{m("cos A")} = {tf("8", "17")}, {m("cosec A")} = {tf("17", "15")}'], f'{m("cos A")} = {tf("8", "17")}, {m("cosec A")} = {tf("17", "15")}'))
H.append(ex(E, f'{m("ABC")} সমকোণী ত্রিভুজের {m("∠C")} সমকোণ, {m("AB")} = 10 সে.মি., {m("BC")} = 8 সে.মি. এবং {m("∠ABC = θ")} হলে, {m("sin θ, cos θ")} ও {m("tan θ")} এর মান বের করো।',
    [f'{m("AB")} অতিভুজ; θ এর সংলগ্ন বাহু {m("BC")} = 8 ⇒ বিপরীত বাহু {m("AC")} = {rt(m("100 − 64"))} = 6', f'{m("sin θ")} = {tf("6", "10")} = {tf("3", "5")}, {m("cos θ")} = {tf("4", "5")}, {m("tan θ")} = {tf("3", "4")}'],
    f'{tf("3", "5")}, {tf("4", "5")}, {tf("3", "4")}'))
H.append(box('সতর্কতা', f'কোন বাহু লম্ব আর কোনটি ভূমি তা <b>কোণের সাপেক্ষে</b> ঠিক হয়। {m("∠B")} এর জন্য যে বাহু লম্ব, {m("∠A")} এর জন্য সেটিই ভূমি।', 'o'))
H.append('<h3>গ. অভেদ প্রমাণ</h3>')
H.append(box('অভেদ প্রমাণের ৪টি কৌশল', f'<ol><li>জটিল পক্ষ থেকে শুরু করো, সরল পক্ষে পৌঁছাও।</li><li>সব কিছু {m("sin")} ও {m("cos")} এ রূপান্তর করো।</li><li>ভগ্নাংশ যোগ করতে ল.সা.গু. নাও; হরে {m("(1 + x)(1 − x) = 1 − x²")} কাজে লাগাও।</li><li>বর্গমূলের ভেতরে হর-লবকে অনুবন্ধী দিয়ে গুণ করে পূর্ণবর্গ বানাও।</li></ol>', 'y'))
H.append(ex(E, f'প্রমাণ করো: {tf("1", "1 + cos A")} + {tf("1", "1 − cos A")} = {m("2")}{sq("cosec")}{m(" A")}',
    [f'বামপক্ষ = {tf("(1 − cos A) + (1 + cos A)", "(1 + cos A)(1 − cos A)")} = {F(m("2"), m("1 − ") + sq("cos") + m(" A"))}', f'= {F(m("2"), sq("sin") + m(" A"))} = {m("2")}{sq("cosec")}{m(" A")} = ডানপক্ষ'], 'প্রমাণিত'))
H.append(ex(M, f'প্রমাণ করো: {tf("sin A", "1 + cos A")} + {tf("1 + cos A", "sin A")} = {m("2 cosec A")}',
    [f'বামপক্ষ = {F(sq("sin") + m(" A + (1 + cos A)") + sup("2"), m("sin A(1 + cos A)"))}', f'লব = {sq("sin")}{m(" A + 1 + 2 cos A + ")}{sq("cos")}{m(" A = 2 + 2 cos A = 2(1 + cos A)")}',
     f'⇒ বামপক্ষ = {tf("2(1 + cos A)", "sin A(1 + cos A)")} = {tf("2", "sin A")} = {m("2 cosec A")}'], 'প্রমাণিত'))
H.append(ex(M, f'প্রমাণ করো: {tf("1", "sec A − 1")} − {tf("1", "sec A + 1")} = {m("2")}{sq("cot")}{m(" A")}',
    [f'বামপক্ষ = {F(m("(sec A + 1) − (sec A − 1)"), sq("sec") + m(" A − 1"))} = {F(m("2"), sq("tan") + m(" A"))} = {m("2")}{sq("cot")}{m(" A")}'], 'প্রমাণিত'))
H.append(ex(E, f'প্রমাণ করো: {m("cot A")}{rt(m("1 − ") + sq("cos") + m(" A"))} = {m("cos A")}',
    [f'{rt(m("1 − ") + sq("cos") + m(" A"))} = {rt(sq("sin") + m(" A"))} = {m("sin A")} (সূক্ষ্মকোণে ধনাত্মক)', f'বামপক্ষ = {tf("cos A", "sin A")} × {m("sin A = cos A")}'], 'প্রমাণিত'))
H.append(ex(M, f'প্রমাণ করো: {rt(tf("1 − cos A", "1 + cos A"))} = {m("cosec A − cot A")}',
    [f'লব-হরকে {m("(1 − cos A)")} দিয়ে গুণ: {rt(F(m("(1 − cos A)") + sup("2"), m("1 − ") + sq("cos") + m(" A")))} = {rt(F(m("(1 − cos A)") + sup("2"), sq("sin") + m(" A")))}',
     f'= {tf("1 − cos A", "sin A")} = {tf("1", "sin A")} − {tf("cos A", "sin A")} = {m("cosec A − cot A")}'], 'প্রমাণিত'))
H.append(ex(M, f'প্রমাণ করো: {m("(cot θ + cosec θ)")}{sup("2")} = {tf("1 + cos θ", "1 − cos θ")}',
    [f'বামপক্ষ = ({tf("cos θ", "sin θ")} + {tf("1", "sin θ")}){sup("2")} = {F(m("(1 + cos θ)") + sup("2"), sq("sin") + m(" θ"))} = {F(m("(1 + cos θ)") + sup("2"), m("(1 + cos θ)(1 − cos θ)"))}', f'= {tf("1 + cos θ", "1 − cos θ")}'], 'প্রমাণিত'))
H.append('<h3>ঘ. মান নির্ণয়</h3>')
H.append(ex(M, f'{m("sec A + tan A = 3")} হলে, {m("sec A − tan A")} ও {m("sin A")} এর মান কত?',
    [f'{m("(sec A + tan A)(sec A − tan A)")} = {sq("sec")}{m(" A − ")}{sq("tan")}{m(" A = 1")} ⇒ {m("sec A − tan A")} = {tf("1", "3")}',
     f'যোগ: {m("2 sec A")} = {tf("10", "3")} ⇒ {m("sec A")} = {tf("5", "3")}; বিয়োগ: {m("2 tan A")} = {tf("8", "3")} ⇒ {m("tan A")} = {tf("4", "3")}', f'{m("sin A")} = {tf("tan A", "sec A")} = {tf("4", "5")}'],
    f'{m("sec A − tan A")} = {tf("1", "3")}, {m("sin A")} = {tf("4", "5")}'))
H.append(ex(M, f'{m("tan A")} = {tf("3", "4")} হলে, {tf("3 sin A − 4 cos A", "3 sin A + 4 cos A")} এর মান নির্ণয় করো।',
    [f'লব ও হরকে {m("cos A")} দিয়ে ভাগ: {tf("3 tan A − 4", "3 tan A + 4")} = {F(m("3 × ") + tf("3", "4") + m(" − 4"), m("3 × ") + tf("3", "4") + m(" + 4"))} = {F(m("−") + tf("7", "4"), tf("25", "4"))} = −{tf("7", "25")}'], f'−{tf("7", "25")}'))
H.append(ex(M, f'{m("cot A")} = {rt(m("3"))} হলে, {tf("sec² A − cosec² A", "sec² A + cosec² A")} এর মান কত?',
    [f'{sq("cosec")}{m(" A = 1 + ")}{sq("cot")}{m(" A = 4")}; {m("tan A")} = {tf("1", "√3")} ⇒ {sq("sec")}{m(" A = 1 + ")}{tf("1", "3")} = {tf("4", "3")}', f'মান = {F(tf("4", "3") + m(" − 4"), tf("4", "3") + m(" + 4"))} = {F(m("−") + tf("8", "3"), tf("16", "3"))} = −{tf("1", "2")}'], f'−{tf("1", "2")}'))

# ৫ প্র্যাকটিস
H.append('<h2>৫. প্র্যাকটিস: পাঠ্যবইয়ের প্রশ্ন (অনুশীলনী ৯.১)</h2>')
H.append('<p>প্রশ্নগুলো পাঠ্যবই থেকে হুবহু। নিজে করে উত্তর মিলিয়ে নাও; অভেদের পাশে মূল কৌশলের ইঙ্গিত দেওয়া আছে।</p>')
L_, R_ = lambda a, b: F(m(a), m(b)), None
Q = [
 (f'নিচের গাণিতিক উক্তিগুলোর সত্য-মিথ্যা যাচাই করো। তোমার উত্তরের পক্ষে যুক্তি দাও।<br>ক) {m("tan A")} এর মান সর্বদা 1 এর চেয়ে কম &nbsp; খ) {m("cot A")} হলো {m("cot")} ও {m("A")} এর গুণফল &nbsp; গ) {m("A")} এর কোন একটি মানের জন্য {m("sec A")} = {tf("12", "5")} &nbsp; ঘ) {m("cos")} হলো cotangent এর সংক্ষিপ্ত রূপ',
  f'ক) মিথ্যা ({m("tan 60° = ")}{rt(m("3"))} &gt; 1) খ) মিথ্যা (cot A একটি প্রতীক) গ) সত্য ({m("sec A")} ≥ 1) ঘ) মিথ্যা (cos = cosine)'),
 (f'{m("sin A")} = {tf("3", "4")} হলে, {m("A")} কোণের অন্যান্য ত্রিকোণমিতিক অনুপাত নির্ণয় করো।', f'{m("cos A")} = {F(rt(m("7")), m("4"))}, {m("tan A")} = {F(m("3"), rt(m("7")))}, {m("cosec A")} = {tf("4", "3")}, {m("sec A")} = {F(m("4"), rt(m("7")))}, {m("cot A")} = {F(rt(m("7")), m("3"))}'),
 (f'দেওয়া আছে, {m("15 cot A = 8")}, {m("sin A")} ও {m("sec A")} এর মান বের করো।', f'{m("sin A")} = {tf("15", "17")}, {m("sec A")} = {tf("17", "8")}'),
 (f'{m("ABC")} সমকোণী ত্রিভুজের {m("∠C")} সমকোণ, {m("AB")} = 13 সে.মি., {m("BC")} = 12 সে.মি. এবং {m("∠ABC = θ")} হলে, {m("sin θ, cos θ")} ও {m("tan θ")} এর মান বের করো।', f'{tf("5", "13")}, {tf("12", "13")}, {tf("5", "12")}'),
 (f'{m("ABC")} সমকোণী ত্রিভুজের {m("∠B")} কোণটি সমকোণ। {m("tan A")} = {rt(m("3"))} হলে, {rt(m("3"))}{m("sin A.cos A")} = {tf("3", "4")} এর সত্যতা যাচাই করো।', f'সত্য ({m("A = 60°")} ⇒ {rt(m("3"))} × {F(rt(m("3")), m("2"))} × {tf("1", "2")} = {tf("3", "4")})'),
 (f'প্রমাণ করো: ক) {F(m("1"), sq("sec") + m("A"))} + {F(m("1"), sq("cosec") + m("A"))} = 1 &nbsp; খ) {F(m("1"), sq("cos") + m("A"))} − {F(m("1"), sq("cot") + m("A"))} = 1 &nbsp; গ) {F(m("1"), sq("sin") + m("A"))} − {F(m("1"), sq("tan") + m("A"))} = 1', f'ক) উল্টে লিখে {sq("cos")} + {sq("sin")} = 1; খ) {sq("sec")} − {sq("tan")} = 1; গ) {sq("cosec")} − {sq("cot")} = 1'),
 (f'ক) {tf("sin A", "cosec A")} + {tf("cos A", "sec A")} = 1 &nbsp; খ) {tf("sec A", "cos A")} − {tf("tan A", "cot A")} = 1 &nbsp; গ) {F(m("1"), m("1 + ") + sq("sin") + m("A"))} + {F(m("1"), m("1 + ") + sq("cosec") + m("A"))} = 1', f'গ) দ্বিতীয় ভগ্নাংশে {sq("cosec")} = {F(m("1"), sq("sin"))} বসিয়ে লব-হরকে {sq("sin")} দিয়ে গুণ'),
 (f'ক) {tf("tan A", "1 − cot A")} + {tf("cot A", "1 − tan A")} = {m("sec A.cosec A + 1")} &nbsp; খ) {F(m("1"), m("1 + ") + sq("tan") + m("A"))} + {F(m("1"), m("1 + ") + sq("cot") + m("A"))} = 1', f'ক) {m("sin, cos")} এ রূপান্তর, {m("a³ − b³ = (a − b)(a² + ab + b²)")}'),
 (f'{tf("cos A", "1 − tan A")} + {tf("sin A", "1 − cot A")} = {m("sin A + cos A")}', f'{m("tan, cot")} কে {m("sin/cos")} এ লিখে, {m("a² − b² = (a + b)(a − b)")}'),
 (f'{m("tan A")}{rt(m("1 − ") + sq("sin") + m("A"))} = {m("sin A")}', f'{rt(m("1 − ") + sq("sin") + m("A"))} = {m("cos A")}'),
 (f'{tf("sec A + tan A", "cosec A + cot A")} = {tf("cosec A − cot A", "sec A − tan A")}', 'আড়গুণ: (sec² − tan²) = (cosec² − cot²) = 1'),
 (f'{tf("cosec A", "cosec A − 1")} + {tf("cosec A", "cosec A + 1")} = {m("2")}{sq("sec")}{m("A")}', f'হর {sq("cosec")} − 1 = {sq("cot")}'),
 (f'{tf("1", "1 + sin A")} + {tf("1", "1 − sin A")} = {m("2")}{sq("sec")}{m("A")}', f'হর {m("1 − ")}{sq("sin")} = {sq("cos")}'),
 (f'{tf("1", "cosec A − 1")} − {tf("1", "cosec A + 1")} = {m("2")}{sq("tan")}{m("A")}', f'লব 2, হর {sq("cot")}'),
 (f'{tf("sin A", "1 − cos A")} + {tf("1 − cos A", "sin A")} = {m("2 cosec A")}', 'উদাহরণ ৬ এর মতো'),
 (f'{tf("tan A", "sec A + 1")} − {tf("sec A − 1", "tan A")} = 0', f'লব: {sq("tan")} − ({sq("sec")} − 1) = 0'),
 (f'{m("(tan θ + sec θ)")}{sup("2")} = {tf("1 + sin θ", "1 − sin θ")}', 'উদাহরণ ১০ এর মতো'),
 (f'{tf("cot A + tan B", "cot B + tan A")} = {m("cot A.tan B")}', f'{m("cot = 1/tan")} বসিয়ে সরল'),
 (f'{rt(tf("1 − sin A", "1 + sin A"))} = {m("sec A − tan A")}', 'উদাহরণ ৯ এর মতো, (1 − sin A) দিয়ে গুণ'),
 (f'{rt(tf("sec A + 1", "sec A − 1"))} = {m("cot A + cosec A")}', '(sec A + 1) দিয়ে গুণ, হর tan² A'),
 (f'{m("cos A + sin A")} = {rt(m("2"))}{m("cos A")} হলে, তবে প্রমাণ করো যে, {m("cos A − sin A")} = {rt(m("2"))}{m("sin A")}', f'{m("sin A = (")}{rt(m("2"))}{m(" − 1)cos A")}; উভয় পক্ষকে ({rt(m("2"))} + 1) দিয়ে গুণ'),
 (f'যদি {m("tan A")} = {F(m("1"), rt(m("3")))} হয়, তবে {F(sq("cosec") + m("A − ") + sq("sec") + m("A"), sq("cosec") + m("A + ") + sq("sec") + m("A"))} এর মান নির্ণয় করো।', tf("1", "2")),
 (f'{m("cosec A − cot A")} = {tf("4", "3")} হলে, {m("cosec A + cot A")} এর মান কত?', tf("3", "4")),
 (f'{m("cot A")} = {tf("b", "a")} হলে, {tf("a sin A − b cos A", "a sin A + b cos A")} এর মান নির্ণয় করো।', F(sq("a") + m(" − ") + sq("b"), sq("a") + m(" + ") + sq("b"))),
 (f'{m("cosecA − cotA = x")} এবং {m("cosecA + cotA = y")} &nbsp; ক) {m("sinθ")} = {tf("5", "13")} হলে, {m("secθ")} এর মান নির্ণয় করো। &nbsp; (খ) দেখাও যে, {m("secA")} = {F(m("1 + x") + sup("2"), m("1 − x") + sup("2"))}। &nbsp; (গ) {tf("x", "y")} = {m("7 − 4")}{rt(m("3"))} হলে, {m("A")} এর মান নির্ণয় করো।',
  f'ক) {tf("13", "12")} খ) {m("xy = 1")} ব্যবহার গ) {m("x")}{sup("2")} = {m("7 − 4")}{rt(m("3"))} ⇒ {m("x = 2 − ")}{rt(m("3"))} ⇒ {m("A = 30°")}')]
items = ''.join(f'<li>{q}<div class="pf" style="font-size:10.5pt"><i>{"উত্তর" if i in (0, 1, 2, 3, 4, 21, 22, 23, 24) else "ইঙ্গিত"}: {h}</i></div></li>' for i, (q, h) in enumerate(Q))
H.append(f'<div class="box y pr"><div class="bt">অনুশীলনী ৯.১ (১–২৫) — প্রমাণ করো (৬–২০)</div><ol>{items}</ol></div>')

# ৬ MCQ
H.append('<h2>৬. বহুনির্বাচনি অনুশীলন</h2>')
import re as _re
def mcq(no, q, ops):
    w2 = max(len(_re.sub('<[^>]+>', '', o)) for o in ops) > 14
    return f'<div class="mcq"><b>{bn(no)}.</b> {q}<div class="op{" w2" if w2 else ""}">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
MQ = [(f'{sq("sin")}{m("θ + ")}{sq("cos")}{m("θ")} = ?', [m('0'), m('1'), m('2'), m('sin 2θ')]),
      (f'{m("sin A")} = {tf("3", "5")} হলে {m("cos A")} = ?', [tf('4', '5'), tf('3', '4'), tf('5', '4'), tf('5', '3')]),
      (f'কোনটির মান 1 এর চেয়ে ছোট হতে পারে না?', [m('sin A'), m('cos A'), m('sec A'), m('tan A')]),
      (f'{m("(sec A + tan A)(sec A − tan A)")} = ?', [m('0'), m('1'), m('2'), m('sec 2A')]),
      (f'{tf("sin A", "cos A")} = ?', [m('cot A'), m('tan A'), m('sec A'), m('cosec A')]),
      (f'{m("tan A")} = 1 হলে {m("sin A")} = ?', [tf('1', '2'), F(m('1'), rt(m('2'))), F(rt(m('3')), m('2')), m('1')])]
for i, (q, o) in enumerate(MQ): H.append(mcq(i + 1, q, o))
assert math.isclose(math.sin(math.pi / 4), 1 / math.sqrt(2))
H.append(box('উত্তরমালা', '<div class="key" style="grid-template-columns:repeat(6,1fr)">' + ''.join(f'<div>{bn(i+1)}. {k_}</div>' for i, k_ in enumerate('খকগখখখ')) + '</div>'))

# ৭
H.append('<h2>৭. যে ভুলগুলো এড়াবে</h2>')
H.append('<div class="row2"><div>' + box('কমন মিসটেক', f'<ul><li>{m("sin A")} কে {m("sin × A")} ভেবে ভাগ করে ফেলা</li><li>{sq("sin")}{m("A")} মানে {m("(sin A)")}{sup("2")}, {m("sin(A²)")} নয়</li><li>লম্ব-ভূমি কোণের সাপেক্ষে না দেখে বসানো</li><li>অভেদে দুই পক্ষ একসাথে বদলাতে গিয়ে প্রমাণ না করে মেনে নেওয়া</li><li>বর্গমূল খোলার সময় পরম মান/চিহ্ন ভুলে যাওয়া</li></ul>', 'o')
         + '</div><div>' + box('এক নজরে', f'<ul><li>{m("sin = ")}{tf("লম্ব", "অতিভুজ")}, {m("cos = ")}{tf("ভূমি", "অতিভুজ")}, {m("tan = ")}{tf("লম্ব", "ভূমি")}</li><li>{m("tan = sin/cos")}</li><li>{sq("sin")} + {sq("cos")} = 1</li><li>{sq("sec")} − {sq("tan")} = 1</li><li>{sq("cosec")} − {sq("cot")} = 1</li></ul>', 'g') + '</div></div>')

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10-9.1.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">অংকবাড়ি+ · SSC সাধারণ গণিত · অনুশীলনী ৯.১ · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
