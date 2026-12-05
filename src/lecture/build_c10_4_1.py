"""SSC সাধারণ গণিত অধ্যায় ৪ (সূচক ও লগারিদম), অনুশীলনী ৪.১ — সূচক: অংকবাড়ির নিজস্ব লেকচার শীট (শুধু বেসিক টপিক, খুব সহজ ভাষায়)।
কালপুরুষ ফন্ট, সাদা-কালো, স্পষ্ট জলছাপ (build_c10_16_1.py এর সাজসজ্জা)। সূচক কী → ৫ সূত্র → শূন্য/ঋণাত্মক সূচক → মূল ও ভগ্নাংশ সূচক
→ সরল করার কৌশল → সূচকের সমীকরণ → বাস্তব জীবনে ব্যবহার। পাঠ্যবইয়ের উদাহরণ ১–৩ ও কয়েকটি প্রশ্ন; বাকি নিজস্ব উদাহরণ — সব উত্তর কোডে যাচাই।
চালাও: python3 src/lecture/build_c10_4_1.py → src/lecture/pdf/lecture-c10-4.1.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, re, asyncio
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_s = open(os.path.join(ROOT, 'src/lecture/build_c10_16_1.py'), encoding='utf-8').read().split('"""', 2)[2]
exec(_s.split("\nH = ['<div class=\"wm\">")[0])   # CSS, rt, fr, F, m, sup, box, sv, S, Tx, Tb …
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10-4.1.pdf')
CSS += '''.box.pr{break-inside:avoid}.bp{font-size:1.75em;line-height:0;vertical-align:-.12em;font-family:'Latin Modern Roman',serif;font-weight:300}.pr li{margin:6px 0;break-inside:avoid}.pf{margin:3px 0 0}
.qk{border:2px dashed #555;border-radius:12px;padding:6px 12px;margin:8px 0;break-inside:avoid}.qk b.t{display:block;margin-bottom:2px}.qk .a{font-size:10pt;color:#333;margin-top:4px}
.big{font-size:13.5pt;line-height:1.7}.step{display:flex;gap:8px;margin:4px 0}.step span.n{flex:0 0 24px;height:24px;border-radius:50%;background:#222;color:#fff;display:grid;place-items:center;font-size:11pt}
.rix{font-size:.62em;vertical-align:.85em;margin-right:-.42em;font-family:'Latin Modern Roman',serif}
table.t.lad td{padding:4px 10px;font-size:12.5pt}.sut{display:grid;grid-template-columns:1fr 1fr;gap:10px}.sut .box{margin:0}
.law{font-size:15pt;text-align:center;margin:4px 0 6px}.why{font-size:11pt;color:#222}
table.t.cmp td{padding:5px 10px}'''

# ---------- গণিত লেখার ছোট সাহায্যকারী: "a^{m+n}", "2^3", "a^[1/2]" (ভগ্নাংশ ঘাত) ----------
def X(s):
    out, i = '', 0
    for mo in re.finditer(r'\^\{([^{}]*)\}|\^\[([^\]/]+)/([^\]]+)\]|\^([A-Za-z0-9])', s):
        out += m(s[i:mo.start()]) if s[i:mo.start()] else ''
        if mo.group(1) is not None: out += sup(m(mo.group(1)))
        elif mo.group(2) is not None: out += sup(m(mo.group(2) + '/' + mo.group(3)))
        else: out += sup(m(mo.group(4)))
        i = mo.end()
    return out + (m(s[i:]) if s[i:] else '')
def FX(a, b): return F(X(a), X(b))
def pr(x): return f'<span class="bp">(</span>{x}<span class="bp">)</span>'
def nr(n, x): return f'<span class="rix">{n}</span>' + rt(x)
def qk(title, qs, ans): return f'<div class="qk"><b class="t">✎ {title}</b>{qs}<div class="a">উত্তর: {ans}</div></div>'
def steps(*ss): return ''.join(f'<div class="step"><span class="n">{bn(i+1)}</span><div>{s_}</div></div>' for i, s_ in enumerate(ss))
N_ = [0]
def ex(lv, q, stp, ans, head=None):
    N_[0] += 1; return sv(head or f'উদাহরণ {bn(N_[0])}', lv, q, stp, ans)

# ---------- যাচাই (সব উত্তর) ----------
assert 2 ** 3 == 8 and 3 ** 4 == 81 and 2 ** 3 * 2 ** 2 == 2 ** 5 == 32 and Fr(5 ** 4, 5 ** 2) == 25
assert (5 * 2) ** 3 == 5 ** 3 * 2 ** 3 == 1000 and Fr(2, 3) ** 2 == Fr(4, 9) and (2 ** 3) ** 2 == 2 ** 6 == 64
assert [Fr(2) ** k for k in (3, 2, 1, 0, -1, -2, -3)] == [8, 4, 2, 1, Fr(1, 2), Fr(1, 4), Fr(1, 8)]
assert Fr(5) ** 2 / Fr(5) ** 3 == Fr(1, 5) and Fr(2, 3) ** 5 * Fr(2, 3) ** -5 == 1                      # বই উদাহরণ ১
assert 1 / (Fr(1, 2) + Fr(1, 5)) == Fr(10, 7)                                                             # (2⁻¹ + 5⁻¹)⁻¹
assert round(8 ** (1 / 3)) == 2 and round(27 ** (2 / 3)) == 9 and round(16 ** (3 / 4)) == 8 and Fr(1, round(32 ** (1 / 5))) == Fr(1, 2)
assert Fr(5 ** 4 * 8 * 16, 2 ** 5 * 125) == 20                                                            # বই উদাহরণ ২ক
for n in range(2, 7):
    assert Fr(3 * 2 ** n - 4 * 2 ** (n - 2), 2 ** n - 2 ** (n - 1)) == 4                                   # বই উদাহরণ ২খ
    assert Fr(2 ** (n + 2) - 2 ** (n + 1), 2 ** n) == 2                                                    # নিজস্ব
    assert Fr(2 ** (n + 4) - 4 * 2 ** (n + 1), Fr(2 ** (n + 2), 2)) == 4                                    # বই ৭
    assert Fr(3 ** (n + 2) - 3 ** n, 8 * 3 ** n) == 1                                                       # নিজস্ব
for p, q, r in ((2, 5, 3), (4, 1, 7)):
    a = Fr(3); assert a ** (p * (q - r)) * a ** (q * (r - p)) * a ** (r * (p - q)) == 1                     # বই উদাহরণ ৩
assert Fr(7) ** 3 * Fr(7) ** -3 / (3 * Fr(3) ** -4) == 27                                                  # বই ১
assert 2 ** 5 == 32 and 3 ** (3 + 1) == 81 and 9 ** Fr(3, 2) == 27 and 4 ** Fr(3, 2) == 8 and 2 ** (2 * 3 + 1) == 128
assert [x for x in range(-3, 6) if 3 ** x + Fr(3) ** (2 - x) == 10] == [0, 2]
assert 2 ** 10 == 1024 and 1000 * Fr(11, 10) ** 2 == 1210 and 2 ** 7 == 128 and 2 ** 64 - 1 == 18446744073709551615
assert Fr(2) ** 5 * Fr(2) ** -3 == 4 and Fr(1, Fr(1, 3) ** 2) == 9

# ---------- চিত্র: সিঁড়ি (প্রতি ধাপে ÷ ২) ----------
def ladder():
    vals = [('2^3', '8'), ('2^2', '4'), ('2^1', '2'), ('2^0', '1'), ('2^{−1}', F(m('1'), m('2'))), ('2^{−2}', F(m('1'), m('4')))]
    return ('<table class="t lad"><tr>' + ''.join(f'<td>{X(a)}</td>' for a, _ in vals) + '</tr><tr>' + ''.join(f'<td><b>{b}</b></td>' for _, b in vals)
            + '</tr><tr>' + '<td colspan="6" style="font-size:11pt">← প্রতি ঘরে ডানে গেলে ঘাত ১ কমে, মান ২ দিয়ে ভাগ হয় →</td></tr></table>')
def fold():   # কাগজ ভাঁজ: স্তর দ্বিগুণ
    s = ''
    for k in range(5):
        x = 18 + k * 66; n = 2 ** k
        for j in range(n): s += f'<rect x="{x}" y="{74 - (j + 1) * 3.4:.1f}" width="48" height="3.4" fill="#e4e4e4" stroke="#111" stroke-width=".6"/>'
        s += Tb((x + 24, 92), f'{bn(k)} ভাঁজ', 10) + f'<text x="{x + 24}" y="109" font-size="10" text-anchor="middle">2<tspan dy="-4" font-size="7">{k}</tspan><tspan dy="4"> = {n}</tspan></text>'
    return S(350, 114, s)

H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC সাধারণ গণিত · অধ্যায় ৪</div><div class="cv2">অনুশীলনী ৪.১</div><div class="cv3">সূচক (Exponents) — খুব সহজ ভাষায়</div>
<div class="cvbar"><span>সূচক কী</span><span>সূচকের ৫ সূত্র</span><span>শূন্য ও ঋণাত্মক সূচক</span><span>মূল ও ভগ্নাংশ সূচক</span></div>
<div class="free">অংকবাড়ি+ এর নিজস্ব লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

# ০
H.append('<h2>শুরুর আগে: সূচক মানে "ছোট করে লেখা"</h2>')
H.append(box('এই শীটে তুমি যা শিখবে', '<ol class="big"><li><b>সূচক কী</b> — বারবার গুণকে ছোট করে লেখা।</li><li><b>৫টি সূত্র</b> — গুণে যোগ, ভাগে বিয়োগ, ঘাতে গুণ।</li><li><b>শূন্য, ঋণাত্মক ও ভগ্নাংশ সূচক</b> — এরা আসলে কী বোঝায়।</li><li><b>সরল করা ও সমীকরণ সমাধান</b> — ধাপে ধাপে কৌশল।</li></ol>', 'y'))

# ১ সূচক কী
H.append('<h2>১. সূচক কী?</h2>')
H.append(f'<p class="big">{m("2 × 2 × 2 × 2 × 2")} — এভাবে লিখতে লম্বা লাগে। তাই আমরা লিখি {X("2^5")}। এখানে নিচের বড় সংখ্যা <b>2</b> হলো <b>ভিত্তি</b> (কোন সংখ্যা গুণ হচ্ছে), আর উপরের ছোট সংখ্যা <b>5</b> হলো <b>সূচক বা ঘাত</b> (কতবার গুণ হচ্ছে)। পড়ি: "২ এর ঘাত ৫"।</p>')
rows = [('2 × 2 × 2', '2^3', '2', '3'), ('3 × 3 × 3 × 3', '3^4', '3', '4'), ('a × a × a', 'a^3', 'a', '3'), ('b × b × b × b × b', 'b^5', 'b', '5')]
H.append('<div class="gx"><div><table class="t cmp"><tr><td class="k">ক্রমিক গুণ</td><td class="k">সূচকীয় রাশি</td><td class="k">ভিত্তি</td><td class="k">সূচক</td></tr>'
         + ''.join(f'<tr><td>{m(a)}</td><td>{X(b)}</td><td>{m(c)}</td><td>{m(d)}</td></tr>' for a, b, c, d in rows) + '</table></div><div>'
         + box('সাবধান!', f'<p>{X("2^3")} মানে {m("2 × 2 × 2 = 8")}, কিন্তু <b>{m("2 × 3 = 6")} নয়</b>। ঘাত মানে বারবার গুণ, ভিত্তিকে ঘাত দিয়ে গুণ নয়।</p>', 'o') + '</div></div>')
H.append(box('সাধারণ রূপ', f'<p class="big">{m("a")} যেকোনো বাস্তব সংখ্যা ও {m("n")} ধনাত্মক পূর্ণসংখ্যা হলে, {X("a × a × a × ⋯ × a")} ({m("n")} সংখ্যক বার) {m("=")} {X("a^n")}</p>', 'g'))
H.append(qk('চট করে যাচাই করো', f'১) {X("3^4")} = ? &nbsp; ২) {m("5 × 5 × 5")} কে সূচকে লেখো &nbsp; ৩) {X("(−2)^3")} = ?', f'১) 81 &nbsp; ২) {X("5^3")} &nbsp; ৩) −8 (ঋণাত্মক সংখ্যার বিজোড় ঘাত ঋণাত্মক)'))

# ২ সূত্র
H.append('<h2>২. সূচকের ৫টি সূত্র (কেন হয় তাও দেখো)</h2>')
def law(t, f, why, eg): return box(t, f'<div class="law">{f}</div><div class="why">{why}</div><div style="margin-top:5px">উদাহরণ: {eg}</div>', 'y')
H.append('<div class="sut">'
 + law('সূত্র ১ · গুণ করলে ঘাত যোগ', f'{X("a^m × a^n = a^{m+n}")}', f'{X("2^3 × 2^2")} = {m("(2·2·2) × (2·2)")} = মোট ৫টি 2 এর গুণ = {X("2^5")}', f'{X("3^2 × 3^4 = 3^6")}')
 + law('সূত্র ২ · ভাগ করলে ঘাত বিয়োগ', f'{FX("a^m", "a^n")} {X("= a^{m−n}")}', f'{FX("5^4", "5^2")} = {F(m("5·5·5·5"), m("5·5"))} — দুটি করে কেটে যায়, থাকে {X("5^2")}', f'{FX("7^5", "7^3")} {X("= 7^2 = 49")}')
 + law('সূত্র ৩ · গুণফলের ঘাত', f'{X("(ab)^n = a^n b^n")}', f'{X("(5 × 2)^3")} = {m("(5·2)(5·2)(5·2)")} = {X("5^3 × 2^3")}', f'{X("(2x)^3 = 8x^3")}')
 + law('সূত্র ৪ · ভাগফলের ঘাত', f'{pr(fr("a", "b"))}{X("^n")} = {FX("a^n", "b^n")}', f'{pr(fr("5", "2"))}{X("^3")} = {fr("5", "2")}·{fr("5", "2")}·{fr("5", "2")} = {FX("5^3", "2^3")}', f'{pr(fr("2", "3"))}{X("^2")} = {fr("4", "9")}')
 + '</div>')
H.append(law('সূত্র ৫ · ঘাতের ঘাত — ঘাত গুণ', f'{X("(a^m)^n = a^{mn}")}', f'{X("(2^3)^2 = 2^3 × 2^3")} = {X("2^{3+3}")} = {X("2^6")} — অর্থাৎ {m("3 × 2 = 6")}', f'{X("(x^2)^5 = x^{10}")}, {X("(2^3)^2 = 64")}'))
H.append(box('মনে রাখার ছড়া', '<p class="big" style="text-align:center"><b>গুণে যোগ, ভাগে বিয়োগ, ঘাতের ঘাতে গুণ।</b><br>(শর্ত: ভিত্তি একই হতে হবে!)</p>', 'g'))
H.append(box('সবচেয়ে কমন ভুল', f'<ul><li>{X("a^m + a^n")} ≠ {X("a^{m+n}")} — যোগে কোনো সূত্র নেই! যেমন {X("2^2 + 2^3 = 4 + 8 = 12")}, কিন্তু {X("2^5 = 32")}।</li><li>{X("2^3 × 3^2")} — ভিত্তি আলাদা, তাই ঘাত যোগ হবে না; আলাদা হিসাব করো: {m("8 × 9 = 72")}।</li><li>{X("(a^m)^n")} এ ঘাত গুণ, কিন্তু {X("a^m × a^n")} এ যোগ — গুলিয়ে ফেলো না।</li></ul>', 'o'))
H.append(qk('চট করে যাচাই করো', f'১) {X("x^4 × x^3")} &nbsp; ২) {FX("a^9", "a^4")} &nbsp; ৩) {X("(y^3)^4")} &nbsp; ৪) {X("(3a)^2")}', f'১) {X("x^7")} &nbsp; ২) {X("a^5")} &nbsp; ৩) {X("y^{12}")} &nbsp; ৪) {X("9a^2")}'))

# ৩ শূন্য ও ঋণাত্মক
H.append('<h2>৩. শূন্য সূচক ও ঋণাত্মক সূচক</h2>')
H.append(f'<p class="big">নিচের সিঁড়িটা দেখো। ডানে যেতে যেতে প্রতিবার ঘাত ১ কমে, আর মান ২ দিয়ে ভাগ হয়। তাহলে {X("2^0")} ও {X("2^{−1}")} এর মান কী হবে — নিজেই বুঝে যাবে!</p>')
H.append(f'<div class="fig">{ladder()}</div>')
H.append('<div class="row2"><div>' + box('সংজ্ঞা ১: শূন্য সূচক', f'<div class="law">{X("a^0 = 1")} &nbsp;({m("a ≠ 0")})</div><div class="why">কারণ {FX("a^n", "a^n")} {X("= a^{n−n} = a^0")}, আবার একই সংখ্যাকে নিজের দ্বারা ভাগ করলে {m("= 1")}। তাই {X("a^0 = 1")}।</div><div style="margin-top:4px">যেমন: {X("5^0 = 1")}, {X("(−7)^0 = 1")}, {X("1000^0 = 1")}</div>', 'y')
         + '</div><div>' + box('সংজ্ঞা ২: ঋণাত্মক সূচক', f'<div class="law">{X("a^{−n}")} = {FX("1", "a^n")} &nbsp;({m("a ≠ 0")})</div><div class="why">ঋণাত্মক ঘাত মানে "উল্টে দাও" — সংখ্যাটি হরে চলে যায় আর ঘাত ধনাত্মক হয়।</div><div style="margin-top:4px">যেমন: {X("3^{−2}")} = {FX("1", "3^2")} = {fr("1", "9")}, &nbsp;{pr(fr("1", "3"))}{X("^{−2}")} {m("= 9")}</div>', 'y') + '</div></div>')
H.append(ex(E, f'মান নির্ণয় করো: ক) {FX("5^2", "5^3")} &nbsp; খ) {pr(fr("2", "3"))}{X("^5 × (")}{fr("2", "3")}{X(")^{−5}")}',
    [f'ক) সূত্র ২: {FX("5^2", "5^3")} {X("= 5^{2−3} = 5^{−1}")} = {fr("1", "5")}', f'খ) সূত্র ১: ঘাত যোগ ⇒ {pr(fr("2", "3"))}{X("^{5+(−5)}")} {m("= (")}{fr("2", "3")}{X(")^0 = 1")}'], f'ক) {fr("1", "5")} &nbsp; খ) 1', 'পাঠ্যবই — উদাহরণ ১'))
H.append(ex(E, f'সরল করো: {X("(2^{−1} + 5^{−1})^{−1}")}', [f'আগে ভেতরের ঋণাত্মক ঘাত উল্টাই: {X("2^{−1}")} = {fr("1", "2")}, {X("5^{−1}")} = {fr("1", "5")}', f'যোগ: {fr("1", "2")} + {fr("1", "5")} = {fr("5 + 2", "10")} = {fr("7", "10")}',
    f'বাইরের {X("^{−1}")} মানে উল্টে দেওয়া: {pr(fr("7", "10"))}{X("^{−1}")} = {fr("10", "7")}'], fr('10', '7')))
H.append(box('খেয়াল রাখো', f'{X("2^{−1} + 5^{−1}")} কে {X("(2 + 5)^{−1}")} লেখা যাবে না! প্রতিটি পদ আলাদা করে উল্টাতে হবে, তারপর যোগ।', 'o'))

# ৪ মূল ও ভগ্নাংশ সূচক
H.append('<h2>৪. n তম মূল ও ভগ্নাংশ সূচক</h2>')
H.append(f'<p class="big">{X("5^[1/2] × 5^[1/2]")} {X("= 5^{½+½} = 5^1 = 5")}। অর্থাৎ {X("5^[1/2]")} এমন একটি সংখ্যা যাকে নিজের সাথে গুণ করলে 5 হয় — এটাই {rt(m("5"))}! একইভাবে {X("8^[1/3]")} এমন সংখ্যা যার ঘন 8, অর্থাৎ {nr("3", m("8"))} {m("= 2")}।</p>')
H.append('<div class="row2"><div>' + box('মূল ও ভগ্নাংশ ঘাত', f'<div class="law">{X("a^[1/n]")} = {nr(m("n"), m("a"))}</div><div class="law">{X("a^[m/n]")} = {pr(nr(m("n"), m("a")))}{X("^m")}</div><div class="why">হরের সংখ্যা = কততম মূল, লবের সংখ্যা = ঘাত। আগে মূল বের করো, পরে ঘাত — সংখ্যা ছোট থাকে, হিসাব সহজ।</div>', 'y')
         + '</div><div>' + box('মুখস্থ রাখলে কাজে দেয়', f'<table class="t cmp"><tr><td>{X("2^5 = 32")}</td><td>{X("3^4 = 81")}</td></tr><tr><td>{X("2^6 = 64")}</td><td>{X("3^5 = 243")}</td></tr><tr><td>{X("2^7 = 128")}</td><td>{X("5^3 = 125")}</td></tr><tr><td>{X("2^{10} = 1024")}</td><td>{X("5^4 = 625")}</td></tr></table>', 'g') + '</div></div>')
H.append(ex(E, f'মান নির্ণয় করো: ক) {X("27^[2/3]")} &nbsp; খ) {X("16^[3/4]")} &nbsp; গ) {X("32^{−⅕}")}',
    [f'ক) {X("27 = 3^3")} ⇒ {X("27^[2/3]")} {X("= (3^3)^[2/3]")} {X("= 3^{3×⅔} = 3^2 = 9")}', f'খ) {X("16 = 2^4")} ⇒ {X("(2^4)^[3/4]")} {X("= 2^3 = 8")}', f'গ) {X("32 = 2^5")} ⇒ {X("(2^5)^{−⅕} = 2^{−1}")} = {fr("1", "2")}'],
    f'ক) 9 &nbsp; খ) 8 &nbsp; গ) {fr("1", "2")}'))
H.append(box('কৌশল', 'বড় সংখ্যার ভগ্নাংশ ঘাত দেখলে আগে সংখ্যাটিকে <b>মৌলিক ভিত্তির ঘাতে</b> লেখো (27 = 3³, 16 = 2⁴, 32 = 2⁵)। তারপর সূত্র ৫ দিয়ে ঘাত গুণ করো — ভগ্নাংশ কেটে পূর্ণসংখ্যা হয়ে যায়।', 'g'))

# ৫ সরল করা
H.append('<h2>৫. সরল করার কৌশল</h2>')
H.append(box('৩ ধাপে যেকোনো সূচকের অংক', steps('সব সংখ্যাকে <b>মৌলিক ভিত্তির ঘাতে</b> লেখো (8 = 2³, 125 = 5³ …)।', f'যে পদে {X("2^n")}, {X("2^{n−1}")} এর মতো ঘাত আছে, সেখানে <b>সাধারণ অংশ</b> ({X("2^n")}) বের করে নাও: {X("2^{n−1}")} = {X("2^n")} · {FX("1", "2")}।', '<b>৫ সূত্র</b> দিয়ে একই ভিত্তি একত্র করো — শেষে সংখ্যা বা ছোট রাশি থাকবে।'), 'y'))
H.append(ex(E, f'সরল করো: {FX("5^4 × 8 × 16", "2^5 × 125")}',
    [f'মৌলিক ভিত্তিতে: {X("8 = 2^3")}, {X("16 = 2^4")}, {X("125 = 5^3")}', f'= {FX("5^4 × 2^3 × 2^4", "2^5 × 5^3")} = {FX("5^4 × 2^7", "5^3 × 2^5")}', f'= {X("5^{4−3} × 2^{7−5} = 5 × 2^2 = 5 × 4 = 20")}'], '20', 'পাঠ্যবই — উদাহরণ ২ (ক)'))
H.append(ex(M, f'সরল করো: {FX("3 · 2^n − 4 · 2^{n−2}", "2^n − 2^{n−1}")}',
    [f'{m("4 = ")}{X("2^2")} ⇒ {X("4 · 2^{n−2} = 2^{2+n−2} = 2^n")}', f'লব {X("= 3 · 2^n − 2^n = (3 − 1) · 2^n = 2 · 2^n")}',
     f'হর {X("= 2^n − 2^n · ")}{fr("1", "2")} {m("= (1 − ")}{fr("1", "2")}{X(") · 2^n")} = {fr("1", "2")}{X(" · 2^n")}', f'ভাগ: {F(X("2 · 2^n"), fr("1", "2") + X(" · 2^n"))} = {m("2 × 2 = 4")} ({X("2^n")} কেটে যায়)'], '4', 'পাঠ্যবই — উদাহরণ ২ (খ)'))
H.append(ex(E, f'সরল করো: {FX("3^{n+2} − 3^n", "8 · 3^n")}', [f'{X("3^{n+2} = 3^n · 3^2 = 9 · 3^n")}', f'লব {X("= 9 · 3^n − 3^n = 8 · 3^n")}', f'{FX("8 · 3^n", "8 · 3^n")} {m("= 1")}'], '1'))
H.append(ex(M, f'দেখাও যে, {X("(a^p)^{q−r} · (a^q)^{r−p} · (a^r)^{p−q} = 1")}',
    [f'সূত্র ৫ দিয়ে ঘাত গুণ: {X("a^{pq−pr} · a^{qr−pq} · a^{pr−qr}")}', f'সূত্র ১ দিয়ে ঘাত যোগ: {X("a^{pq−pr+qr−pq+pr−qr}")}', f'সব কেটে যায় ⇒ {X("a^0 = 1")}'], 'দেখানো হলো', 'পাঠ্যবই — উদাহরণ ৩'))
H.append(box('এই ধরনের "চক্রাকার" অংকের চাবি', f'ঘাতগুলো {m("(q − r), (r − p), (p − q)")} এর মতো ঘুরে ঘুরে এলে সব গুণ করে যোগ করলে প্রায় সবসময় <b>০</b> হয় — উত্তর তখন <b>1</b>। ধৈর্য ধরে প্রতিটি পদ লিখে কাটো।', 'g'))

# ৬ সমীকরণ
H.append('<h2>৬. সূচকের সমীকরণ</h2>')
H.append(box('একটাই মূল নিয়ম', f'<p class="big">দুই পাশে <b>ভিত্তি একই</b> হলে <b>ঘাতও সমান</b>: {X("a^x = a^y")} ⇒ {m("x = y")} &nbsp;({m("a > 0, a ≠ 1")})</p>', 'y'))
H.append(ex(E, f'সমাধান করো: {X("2^x = 32")}', [f'{X("32 = 2^5")} ⇒ {X("2^x = 2^5")}', 'ভিত্তি সমান ⇒ ঘাত সমান'], m('x = 5')))
H.append(ex(E, f'সমাধান করো: {X("3^{x+1} = 81")}', [f'{X("81 = 3^4")} ⇒ {X("3^{x+1} = 3^4")}', f'{m("x + 1 = 4")} ⇒ {m("x = 3")}'], m('x = 3')))
H.append(ex(M, f'সমাধান করো: {X("9^x = 27")}', [f'দুই পাশের ভিত্তি আলাদা (9 ও 27), কিন্তু দুটোই 3 এর ঘাত: {X("9 = 3^2")}, {X("27 = 3^3")}', f'{X("(3^2)^x = 3^3")} ⇒ {X("3^{2x} = 3^3")}', f'{m("2x = 3")} ⇒ {m("x = ")}{fr("3", "2")}'], f'{m("x = ")}{fr("3", "2")}'))
H.append(ex(H_, f'সমাধান করো: {X("3^x + 3^{2−x} = 10")}',
    [f'{X("3^{2−x}")} = {FX("3^2", "3^x")} = {FX("9", "3^x")}। ধরি {X("3^x = y")}', f'{m("y + ")}{fr("9", "y")}{m(" = 10")} ⇒ {X("y^2 − 10y + 9 = 0")} ⇒ {m("(y − 1)(y − 9) = 0")}',
     f'{m("y = 1")} হলে {X("3^x = 1 = 3^0")} ⇒ {m("x = 0")}; {m("y = 9")} হলে {X("3^x = 3^2")} ⇒ {m("x = 2")}'], m('x = 0, 2')))
H.append(qk('চট করে যাচাই করো', f'১) {X("5^x = 125")} &nbsp; ২) {X("2^{x−1} = 16")} &nbsp; ৩) {X("4^x = 8")}', f'১) {m("x = 3")} &nbsp; ২) {m("x = 5")} &nbsp; ৩) {m("x = ")}{fr("3", "2")}'))
assert 5 ** 3 == 125 and 2 ** (5 - 1) == 16

# ৭ বাস্তব জীবন
H.append('<h2>৭. বাস্তব জীবনে সূচকের ব্যবহার</h2>')
H.append('<div class="row2"><div>' + box('দ্বিগুণ হতে থাকা জিনিস', f'''<ul><li><b>কাগজ ভাঁজ:</b> একটি কাগজ যতবার ভাঁজ করবে, স্তর হবে {X("2^n")}। মাত্র ৭ ভাঁজে {X("2^7 = 128")} স্তর — তাই ৭-৮ বারের বেশি ভাঁজ করা যায় না!</li>
<li><b>ব্যাকটেরিয়া ও ভাইরাল পোস্ট:</b> প্রতি ঘণ্টায় দ্বিগুণ হলে ১০ ঘণ্টায় একটি থেকে {X("2^{10} = 1024")}টি। ফেসবুকে একটি পোস্ট এভাবেই "ভাইরাল" হয়।</li>
<li><b>মোবাইল মেমরি:</b> {X("1 KB = 2^{10}")} = 1024 বাইট; 64 GB, 128 GB — সবই 2 এর ঘাত।</li></ul>''', 'g')
         + '</div><div>' + box('টাকা ও বিজ্ঞান', f'''<ul><li><b>চক্রবৃদ্ধি মুনাফা:</b> ব্যাংকে 1000 টাকা, বছরে 10% চক্রবৃদ্ধি হলে 2 বছর পর {X("1000 × (1.1)^2 = 1210")} টাকা। মোট = মূলধন {X("× (1 + r)^n")}।</li>
<li><b>অনেক বড় সংখ্যা:</b> পৃথিবী থেকে সূর্য প্রায় {X("1.5 × 10^8")} কিমি — শূন্য গুনে লিখতে হয় না।</li>
<li><b>অনেক ছোট সংখ্যা:</b> একটি ভাইরাস প্রায় {X("10^{−7}")} মিটার — ঋণাত্মক সূচক এখানেই কাজে লাগে।</li></ul>''', 'g') + '</div></div>')
H.append(f'<div class="fig">{fold()}<div style="font-size:10.5pt">প্রতি ভাঁজে স্তর দ্বিগুণ: 1, 2, 4, 8, 16 … = {X("2^0, 2^1, 2^2, 2^3, 2^4")}</div></div>')

# ৮ নিজে করো
H.append('<h2>৮. নিজে চেষ্টা করো</h2>')
H.append('<p>আগে নিজে করো, তারপর উত্তর মিলাও। ★ চিহ্নিতগুলো পাঠ্যবইয়ের অনুশীলনী ৪.১ থেকে।</p>')
P = [(f'সরল করো: {X("2^5 × 2^{−3}")}', '4'), (f'মান নির্ণয় করো: {pr(fr("1", "3"))}{X("^{−2}")}', '9'),
     (f'★ সরল করো: {FX("7^3 × 7^{−3}", "3 × 3^{−4}")}', '27'), (f'★ সরল করো: {X("(2^{−1} + 5^{−1})^{−1}")}', fr('10', '7')),
     (f'★ সরল করো: {FX("2^{n+4} − 4 · 2^{n+1}", "2^{n+2} ÷ 2")}', '4'), (f'মান নির্ণয় করো: {X("8^[2/3]")}', '4'),
     (f'★ সমাধান করো: {X("2^{2x+1} = 128")}', m('x = 3')), (f'সমাধান করো: {X("4^{x} = 32")}', f'{m("x = ")}{fr("5", "2")}')]
assert round(8 ** (2 / 3)) == 4 and 4 ** Fr(5, 2) == 32
H.append('<div class="box y pr"><div class="bt">অনুশীলন</div><ol>' + ''.join(f'<li>{q}<div class="pf" style="font-size:10.5pt"><i>উত্তর: {a}</i></div></li>' for q, a in P) + '</ol></div>')

# ৯ MCQ
H.append('<h2>৯. বহুনির্বাচনি অনুশীলন</h2>')
def mcq(no, q, ops):
    w2 = max(len(re.sub('<[^>]+>', '', o)) for o in ops) > 14
    return f'<div class="mcq"><b>{bn(no)}.</b> {q}<div class="op{" w2" if w2 else ""}">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
MQ = [(f'{X("2^3 × 2^4")} = ?', [X('2^7'), X('2^{12}'), X('4^7'), X('4^{12}')]),
      (f'{X("a^0")} = ? ({m("a ≠ 0")})', ['0', '1', m('a'), 'অসংজ্ঞায়িত']),
      (f'{X("3^{−2}")} = ?', ['−9', '−6', fr('1', '9'), fr('1', '6')]),
      (f'{X("(x^2)^3")} = ?', [X('x^5'), X('x^6'), X('x^8'), X('x^9')]),
      (f'{X("16^[1/2]")} = ?', ['2', '4', '8', '32']),
      (f'{X("2^x = 64")} হলে {m("x")} = ?', ['4', '5', '6', '8'])]
assert 2 ** 3 * 2 ** 4 == 2 ** 7 and 16 ** 0.5 == 4 and 2 ** 6 == 64
for i, (q, o) in enumerate(MQ): H.append(mcq(i + 1, q, o))
H.append(box('উত্তরমালা', '<div class="key" style="grid-template-columns:repeat(6,1fr)">' + ''.join(f'<div>{bn(i+1)}. {k_}</div>' for i, k_ in enumerate('কখগখখগ')) + '</div>'))

# ১০
H.append('<h2>১০. এক নজরে পুরো শীট</h2>')
H.append('<div class="row2"><div>' + box('সূত্রগুলো', f'<ul><li>{X("a^m × a^n = a^{m+n}")}</li><li>{FX("a^m", "a^n")} {X("= a^{m−n}")}</li><li>{X("(ab)^n = a^n b^n")}, &nbsp;{pr(fr("a", "b"))}{X("^n")} = {FX("a^n", "b^n")}</li><li>{X("(a^m)^n = a^{mn}")}</li><li>{X("a^0 = 1")}, &nbsp;{X("a^{−n}")} = {FX("1", "a^n")}</li><li>{X("a^[1/n]")} = {nr(m("n"), m("a"))}, &nbsp;{X("a^x = a^y ⇒ x = y")}</li></ul>', 'y')
         + '</div><div>' + box('যে ভুলগুলো এড়াবে', f'<ul><li>{X("2^3")} কে 6 লেখা</li><li>যোগ-বিয়োগে ঘাত যোগ করা: {X("2^2 + 2^3 ≠ 2^5")}</li><li>ভিন্ন ভিত্তির ঘাত যোগ করা: {X("2^3 × 3^2 ≠ 6^5")}</li><li>{X("a^{−n}")} কে ঋণাত্মক সংখ্যা ভাবা — এটা আসলে ভগ্নাংশ</li><li>{X("(−2)^2 = 4")} কিন্তু {X("−2^2 = −4")} — বন্ধনী খেয়াল করো</li></ul>', 'o') + '</div></div>')

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10-4.1.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">অংকবাড়ি+ · SSC সাধারণ গণিত · অনুশীলনী ৪.১ · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
