"""SSC উচ্চতর গণিত অধ্যায় ১ (সেট ও ফাংশন), অনুশীলনী ১.২ — অন্বয় ও ফাংশন: অংকবাড়ির নিজস্ব লেকচার শীট।
কালপুরুষ ফন্ট, উপর-নিচে ভগ্নাংশ, সব পাতা সাদা-কালো, স্পষ্ট জলছাপ (build_c10_12_1.py এর সাজসজ্জা)। শুধু অ্যাপে পড়া, ফ্রী।
চালাও: python3 src/lecture/build_c10h_1_2.py → src/lecture/pdf/lecture-c10h-1.2.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, re as _re, asyncio
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_s = open(os.path.join(ROOT, 'src/lecture/build_c10_12_1.py'), encoding='utf-8').read().split('"""', 2)[2]
exec(_s.split("\nH = ['<div class=\"wm\">")[0])
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10h-1.2.pdf')
CSS += '.mcq .op.w2{grid-template-columns:1fr 1fr} .gr{display:flex;gap:8px;justify-content:center}.gr>div{text-align:center;font-size:11pt}'

# ---------- যাচাই (পূর্ণসংখ্যা/ভগ্নাংশে বসিয়ে) ----------
fA = lambda t: (t - 1) / (t + 1)
for t in (Fr(2), Fr(3), Fr(5, 2)): assert fA(1 / t) == -fA(t)
g1 = lambda t: 1 / (1 - t)
for t in (Fr(2), Fr(-3), Fr(1, 3)): assert g1(g1(g1(t))) == t
inv1 = lambda t: (t + 1) / (t - 2); f1 = lambda t: (2 * t + 1) / (t - 1)
f3 = lambda t: (3 * t - 4) / (t - 3); f4 = lambda t: (2 * t + 3) / (t - 2)
for t in (Fr(4), Fr(7), Fr(-1)): assert f1(inv1(t)) == t and f3(f3(t)) == t and f4(f4(t)) == t
assert f4(3) == 9 and 9 ** 2 + 1 == 82 and f4(Fr(13, 3)) == 5 and (11 - 3) / 4 == 2 and (2 ** 2 + 1, 2 * 2 - 3, 1 ** 2 + 1) == (5, 1, 2) and 2 * 5 - 3 == 7
assert 3 ** 2 == 9 and 3 * 2 == 6 and 2 ** 3 == 8 and [t for t in range(-5, 10) if t * t - 5 * t + 6 == 2] == [1, 4] and abs(-1 - 2) + abs(5 - 2) == 6
assert [t for t in range(-6, 12) if (t - 1) * (t - 5) >= 0 and 0 <= t <= 6] == [0, 1, 5, 6] and {(a, 6 - a) for a in range(1, 6)} == {(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)}

s_ = lambda t: m(t)
# ---------- চিত্র ----------
def arrows(L, R, pairs, title):
    W, Hh = 190, 150; xl, xr = 45, 145
    yl = {v: 35 + i * (90 / max(1, len(L) - 1)) for i, v in enumerate(L)}; yr = {v: 35 + i * (90 / max(1, len(R) - 1)) for i, v in enumerate(R)}
    s = f'<ellipse cx="{xl}" cy="80" rx="26" ry="62" fill="#f1f1f1" stroke="#111" stroke-width="1.4"/><ellipse cx="{xr}" cy="80" rx="26" ry="62" fill="#f1f1f1" stroke="#111" stroke-width="1.4"/>'
    s += '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#111"/></marker></defs>'
    s += ''.join(f'<text x="{xl}" y="{yl[v]+4}" font-size="13" text-anchor="middle">{v}</text>' for v in L) + ''.join(f'<text x="{xr}" y="{yr[v]+4}" font-size="13" text-anchor="middle">{v}</text>' for v in R)
    s += ''.join(f'<line x1="{xl+10}" y1="{yl[a]}" x2="{xr-12}" y2="{yr[b]}" stroke="#111" stroke-width="1.3" marker-end="url(#ar)"/>' for a, b in pairs)
    s += f'<text x="{xl}" y="14" font-size="12" text-anchor="middle" font-style="italic">A</text><text x="{xr}" y="14" font-size="12" text-anchor="middle" font-style="italic">B</text>'
    return f'<div><svg width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" xmlns="http://www.w3.org/2000/svg" style="font-family:Latin Modern Roman,serif">{s}</svg><br>{title}</div>'
def plot(fn, title, xr=(-3, 3), yr=(-3, 5)):
    W, Hh, u = 175, 175, 20; ox = W / 2 - (xr[0] + xr[1]) / 2 * u; oy = 15 + yr[1] * u
    X = lambda v: ox + v * u; Y = lambda v: oy - v * u
    s = ''.join(f'<line x1="{X(i)}" y1="{Y(yr[0])}" x2="{X(i)}" y2="{Y(yr[1])}" stroke="#e6e6e6"/>' for i in range(xr[0], xr[1] + 1)) + ''.join(f'<line x1="{X(xr[0])}" y1="{Y(j)}" x2="{X(xr[1])}" y2="{Y(j)}" stroke="#e6e6e6"/>' for j in range(yr[0], yr[1] + 1))
    s += f'<line x1="{X(xr[0])}" y1="{oy}" x2="{X(xr[1])}" y2="{oy}" stroke="#111" stroke-width="1.2"/><line x1="{ox}" y1="{Y(yr[0])}" x2="{ox}" y2="{Y(yr[1])}" stroke="#111" stroke-width="1.2"/>'
    pts = [(v / 20, fn(v / 20)) for v in range(xr[0] * 20, xr[1] * 20 + 1)]; pts = [(a, b) for a, b in pts if yr[0] <= b <= yr[1]]
    s += '<polyline points="' + ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in pts) + '" fill="none" stroke="#000" stroke-width="2"/>'
    s += f'<text x="{X(xr[1])-6}" y="{oy+13}" font-size="11" font-style="italic">x</text><text x="{ox+5}" y="{Y(yr[1])+10}" font-size="11" font-style="italic">y</text><text x="{ox-8}" y="{oy+12}" font-size="10">O</text>'
    return f'<div><svg width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" xmlns="http://www.w3.org/2000/svg" style="font-family:Latin Modern Roman,serif">{s}</svg><br>{title}</div>'

H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC উচ্চতর গণিত · অধ্যায় ১: সেট ও ফাংশন</div><div class="cv2">অনুশীলনী ১.২</div><div class="cv3">অন্বয় ও ফাংশন — ডোমেন, রেঞ্জ, এক-এক, বিপরীত ও যৌগিক ফাংশন</div>
<div class="cvbar"><span>তীরচিত্রে ফাংশন চেনা</span><span>ডোমেন ও রেঞ্জের নিয়ম</span><span>বিপরীত ফাংশনের ধাপ</span><span>লেখচিত্র, সৃজনশীল ও MCQ</span></div>
<div class="free">অংকবাড়ি+ এর নিজস্ব লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

H.append('<h2>১. অন্বয়</h2>')
H.append(f'<p>{s_("A")} ও {s_("B")} দুটি সেট হলে {s_("A × B")} এর যেকোনো উপসেট {s_("R")} কে {s_("A")} থেকে {s_("B")} তে একটি <b>অন্বয়</b> বলে। সাধারণত একটি শর্ত দিয়ে অন্বয় দেওয়া হয়, যেমন {s_("R = {(x, y) : x ∈ A, y ∈ B, y = x + 1}")}।</p>')
H.append(f'''<table class="t"><tr><th>পরিভাষা</th><th>অর্থ</th></tr>
<tr><td>ডোমেন {s_("(dom R)")}</td><td class="l">{s_("R")} এর ক্রমজোড়গুলোর <b>প্রথম</b> উপাদানের সেট</td></tr>
<tr><td>রেঞ্জ {s_("(ran R)")}</td><td class="l">{s_("R")} এর ক্রমজোড়গুলোর <b>দ্বিতীয়</b> উপাদানের সেট</td></tr>
<tr><td>বিপরীত অন্বয় {s_("R")}{sup("−1")}</td><td class="l">প্রতিটি ক্রমজোড় উল্টে লেখা: {s_("(a, b) ∈ R")} ⇔ {s_("(b, a) ∈ R")}{sup("−1")}</td></tr></table>''')
X = [0]
def ex(lv, q, steps, ans):
    X[0] += 1; return sv(f'উদাহরণ {bn(X[0])}', lv, q, steps, ans)
H.append(ex(E, f'{s_("A = {1, 2, 3, 4, 5}")} এবং {s_("R = {(x, y) : x, y ∈ A")} এবং {s_("x + y = 6}")} হলে {s_("R")}, ডোমেন ও {s_("R")}{sup("−1")} নির্ণয় কর।',
            [f'{s_("x + y = 6")} সিদ্ধ করে: {s_("R = {(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)}")}', f'ডোমেন = রেঞ্জ = {s_("{1, 2, 3, 4, 5}")}', f'উল্টে লিখলে একই জোড়গুলো পাওয়া যায় ⇒ {s_("R")}{sup("−1")} = {s_("R")}'], f'{s_("R")}{sup("−1")} = {s_("R")}'))

H.append('<h2>২. ফাংশন</h2>')
H.append(f'<p>{s_("A")} থেকে {s_("B")} তে একটি অন্বয় {s_("f")} কে <b>ফাংশন</b> বলে, যদি {s_("A")} এর <b>প্রত্যেক</b> উপাদানের জন্য {s_("B")} তে <b>একটি এবং কেবল একটি</b> উপাদান থাকে। লিখি {s_("f : A → B")}, এবং {s_("x")} এর প্রতিচ্ছবি {s_("f(x)")}। {s_("A")} হলো ডোমেন, {s_("B")} কোডোমেন, আর সব প্রতিচ্ছবির সেট হলো রেঞ্জ ({s_("⊆ B")})।</p>')
H.append('<div class="gr">' + arrows(['1', '2', '3'], ['a', 'b', 'c'], [('1', 'a'), ('2', 'a'), ('3', 'c')], 'ফাংশন ✔') + arrows(['1', '2', '3'], ['a', 'b', 'c'], [('1', 'a'), ('1', 'b'), ('2', 'c'), ('3', 'c')], 'ফাংশন নয় ✘ (1 এর দুটি ছবি)') + arrows(['1', '2', '3'], ['a', 'b', 'c'], [('1', 'b'), ('2', 'c')], 'ফাংশন নয় ✘ (3 এর ছবি নেই)') + '</div>')
H.append(box('চেনার দ্রুত উপায়', '<ul><li><b>তীরচিত্রে:</b> বাম সেটের প্রতিটি উপাদান থেকে ঠিক একটি তীর বের হবে (ডান দিকে একাধিক তীর এসে মিলতে পারে)।</li><li><b>ক্রমজোড়ে:</b> একই প্রথম উপাদান দুবার ভিন্ন দ্বিতীয় উপাদানের সাথে থাকবে না।</li><li><b>লেখচিত্রে (উল্লম্ব রেখা পরীক্ষা):</b> যেকোনো উল্লম্ব রেখা লেখচিত্রকে সর্বোচ্চ একবার ছেদ করবে।</li></ul>', 'y'))
H.append(ex(E, f'{s_("f(x) = x")}{sup("2")} {s_("− 3x + 2")} হলে {s_("f(0)")}, {s_("f(−1)")} নির্ণয় কর এবং কোন {s_("x")} এর জন্য {s_("f(x) = 0")}?',
            [f'{s_("f(0) = 0 − 0 + 2 = 2")}; {s_("f(−1) = 1 + 3 + 2 = 6")}', f'{s_("x")}{sup("2")} {s_("− 3x + 2 = (x − 1)(x − 2) = 0")} ⇒ {s_("x = 1, 2")}'], f'{s_("2, 6")}; {s_("x = 1, 2")}'))
H.append(ex(M, f'{s_("f(x)")} = {F(s_("x − 1"), s_("x + 1"))} হলে দেখাও যে, {s_("f")}({F(s_("1"), s_("x"))}) = {s_("−f(x)")}',
            [f'{s_("f")}({F(s_("1"), s_("x"))}) = {F(F(s_("1"), s_("x")) + " − 1", F(s_("1"), s_("x")) + " + 1")} = {F(s_("1 − x"), s_("1 + x"))} (লব ও হরকে {s_("x")} দিয়ে গুণ করে)',
             f'= −{F(s_("x − 1"), s_("x + 1"))} = {s_("−f(x)")}'], 'দেখানো হলো'))

H.append('<h2>৩. ডোমেন ও রেঞ্জ নির্ণয়ের নিয়ম</h2>')
H.append(f'''<table class="t"><tr><th>ফাংশনে যা আছে</th><th>শর্ত</th><th>উদাহরণ</th><th>ডোমেন</th></tr>
<tr><td>হর</td><td>হর ≠ 0</td><td>{F(s_("1"), s_("x − 4"))}</td><td>{s_("ℝ ∖ {4}")}</td></tr>
<tr><td>বর্গমূল</td><td>মূলের ভেতর ≥ 0</td><td>{s_("√(x − 3)")}</td><td>{s_("x ≥ 3")}</td></tr>
<tr><td>হরে বর্গমূল</td><td>মূলের ভেতর &gt; 0</td><td>{F(s_("1"), s_("√(9 − x") + sup("2") + s_(")"))}</td><td>{s_("−3 &lt; x &lt; 3")}</td></tr>
<tr><td>গুণফলের বর্গমূল</td><td>গুণফল ≥ 0</td><td>{s_("√{(x − 1)(x − 5)}")}</td><td>{s_("x ≤ 1")} অথবা {s_("x ≥ 5")}</td></tr></table>''')
H.append(box('রেঞ্জ বের করার তিন কৌশল', f'<ol><li><b>{s_("x")} কে {s_("y")} দিয়ে প্রকাশ:</b> {s_("y = f(x)")} থেকে {s_("x")} বের করো; যে {s_("y")} এর জন্য {s_("x")} সংজ্ঞায়িত, সেটিই রেঞ্জ।</li><li><b>বর্গ পূর্ণ করা:</b> {s_("x")}{sup("2")} {s_("− 4x + 7 = (x − 2)")}{sup("2")} {s_("+ 3 ≥ 3")} ⇒ রেঞ্জ {s_("[3, ∞)")}</li><li><b>পরম মান ও বর্গমূল ≥ 0:</b> {s_("|x| ≥ 0")}, {s_("√(x − 3) ≥ 0")}; তাই {s_("3 − |x| ≤ 3")}</li></ol>', 'g'))
H.append(ex(M, f'{s_("f(x)")} = {F(s_("x"), s_("x + 1"))} এর ডোমেন ও রেঞ্জ নির্ণয় কর।',
            [f'হর ≠ 0 ⇒ ডোমেন {s_("ℝ ∖ {−1}")}', f'{s_("y")} = {F(s_("x"), s_("x + 1"))} ⇒ {s_("xy + y = x")} ⇒ {s_("x(y − 1) = −y")} ⇒ {s_("x")} = {F(s_("y"), s_("1 − y"))}', f'{s_("y = 1")} হলে {s_("x")} সংজ্ঞায়িত নয় ⇒ রেঞ্জ {s_("ℝ ∖ {1}")}'], f'ডোমেন {s_("ℝ ∖ {−1}")}, রেঞ্জ {s_("ℝ ∖ {1}")}'))
H.append(ex(E, f'{s_("f(x) = √(x − 3)")} এর ডোমেন ও রেঞ্জ নির্ণয় কর।',
            [f'{s_("x − 3 ≥ 0")} ⇒ ডোমেন {s_("{x ∈ ℝ : x ≥ 3}")}', f'বর্গমূল কখনো ঋণাত্মক নয় এবং {s_("x")} বাড়লে সব অঋণাত্মক মান পায় ⇒ রেঞ্জ {s_("{y ∈ ℝ : y ≥ 0}")}'], f'{s_("[3, ∞)")}, {s_("[0, ∞)")}'))

H.append('<h2>৪. এক-এক, সার্বিক ও বিপরীত ফাংশন</h2>')
H.append(fm(f'এক-এক: {s_("f(a) = f(b)")} ⇒ {s_("a = b")}', 'ভিন্ন ইনপুটের ভিন্ন আউটপুট; লেখচিত্রে যেকোনো আনুভূমিক রেখা সর্বোচ্চ একবার ছেদ করে'))
H.append(fm('সার্বিক (অনটু): রেঞ্জ = কোডোমেন', 'কোডোমেনের প্রতিটি উপাদান কারো না কারো প্রতিচ্ছবি'))
H.append(fm(f'{s_("f")} এক-এক হলে বিপরীত ফাংশন {s_("f")}{sup("−1")} বিদ্যমান: {s_("f(x) = y")} ⇔ {s_("f")}{sup("−1")}{s_("(y) = x")}', 'ধাপ: y = f(x) লেখো → x কে y দিয়ে প্রকাশ করো → x ও y অদলবদল করো'))
H.append(ex(E, f'দেখাও যে, {s_("f : ℝ → ℝ, f(x) = 3x − 5")} এক-এক; কিন্তু {s_("g(x) = x")}{sup("2")} এক-এক নয়।',
            [f'{s_("f(a) = f(b)")} ⇒ {s_("3a − 5 = 3b − 5")} ⇒ {s_("a = b")} ⇒ {s_("f")} এক-এক', f'{s_("g(−2) = 4 = g(2)")} কিন্তু {s_("−2 ≠ 2")} ⇒ {s_("g")} এক-এক নয়'], 'দেখানো হলো'))
H.append(ex(M, f'{s_("f(x)")} = {F(s_("2x + 1"), s_("x − 1"))} হলে {s_("f")}{sup("−1")}{s_("(x)")} নির্ণয় কর।',
            [f'{s_("y")} = {F(s_("2x + 1"), s_("x − 1"))} ⇒ {s_("xy − y = 2x + 1")} ⇒ {s_("x(y − 2) = y + 1")} ⇒ {s_("x")} = {F(s_("y + 1"), s_("y − 2"))}',
             f'অদলবদল করে {s_("f")}{sup("−1")}{s_("(x)")} = {F(s_("x + 1"), s_("x − 2"))}, {s_("x ≠ 2")}'], f'{F(s_("x + 1"), s_("x − 2"))}'))
H.append(ex(E, f'{s_("f(x) = 4x + 3")} হলে {s_("f")}{sup("−1")}{s_("(x)")} এবং {s_("f")}{sup("−1")}{s_("(11)")} নির্ণয় কর।',
            [f'{s_("y = 4x + 3")} ⇒ {s_("x")} = {F(s_("y − 3"), s_("4"))} ⇒ {s_("f")}{sup("−1")}{s_("(x)")} = {F(s_("x − 3"), s_("4"))}', f'{s_("f")}{sup("−1")}{s_("(11)")} = {F(s_("11 − 3"), s_("4"))} = 2'], f'{F(s_("x − 3"), s_("4"))}; 2'))
H.append(ex(M, f'{s_("f(x)")} = {F(s_("3x − 4"), s_("x − 3"))} হলে দেখাও যে, {s_("f")}{sup("−1")}{s_("(x) = f(x)")}',
            [f'{s_("y(x − 3) = 3x − 4")} ⇒ {s_("x(y − 3) = 3y − 4")} ⇒ {s_("x")} = {F(s_("3y − 4"), s_("y − 3"))}', f'অদলবদল: {s_("f")}{sup("−1")}{s_("(x)")} = {F(s_("3x − 4"), s_("x − 3"))} = {s_("f(x)")}'], 'দেখানো হলো'))
H.append(fm(f'{s_("n(A) = m, n(B) = n")} হলে মোট ফাংশন = {s_("n")}{sup(s_("m"))}; এক-এক ফাংশন = {s_("n(n − 1)⋯(n − m + 1)")} ({s_("m ≤ n")})', f'যেমন {s_("A = {a, b}")} থেকে {s_("B = {1, 2, 3}")}: মোট {s_("3")}{sup("2")} = 9, এক-এক {s_("3 × 2 = 6")}'))

H.append('<h2>৫. যৌগিক ফাংশন</h2>')
H.append(f'<p>{s_("f(g(x))")} মানে আগে {s_("g")} প্রয়োগ, তারপর ফলাফলে {s_("f")}। সাধারণত {s_("f(g(x)) ≠ g(f(x))")}।</p>')
H.append(ex(E, f'{s_("f(x) = x")}{sup("2")} {s_("+ 1")} এবং {s_("g(x) = 2x − 3")} হলে {s_("f(g(2))")} ও {s_("g(f(2))")} নির্ণয় কর।',
            [f'{s_("g(2) = 1")} ⇒ {s_("f(g(2)) = f(1) = 2")}', f'{s_("f(2) = 5")} ⇒ {s_("g(f(2)) = g(5) = 7")}'], f'{s_("2")} ও {s_("7")} (ভিন্ন!)'))
H.append(ex(H_, f'{s_("f(x)")} = {F(s_("1"), s_("1 − x"))} হলে দেখাও যে, {s_("f(f(f(x))) = x")}',
            [f'{s_("f(f(x))")} = {F(s_("1"), "1 − " + F(s_("1"), s_("1 − x")))} = {F(s_("1 − x"), s_("1 − x − 1"))} = {F(s_("x − 1"), s_("x"))}',
             f'{s_("f(f(f(x)))")} = {F(s_("1"), "1 − " + F(s_("x − 1"), s_("x")))} = {F(s_("1"), F(s_("1"), s_("x")))} = {s_("x")}'], 'দেখানো হলো'))

H.append('<h2>৬. কয়েকটি ফাংশনের লেখচিত্র</h2>')
H.append('<div class="gr">' + plot(lambda t: 2 * t - 1, s_('y = 2x − 1') + ': সরলরেখা, এক-এক') + plot(lambda t: abs(t), s_('y = |x|') + ': V আকৃতি, এক-এক নয়') + plot(lambda t: t * t - 2, s_('y = x') + sup('2') + s_(' − 2') + ': পরাবৃত্ত') + '</div>')
H.append(box('লেখচিত্র আঁকার ধাপ', f'<ol><li>কয়েকটি {s_("x")} এর জন্য {s_("y")} এর মান নিয়ে সারণি বানাও (ঋণাত্মক, শূন্য ও ধনাত্মক সব ধরনের)।</li><li>ছক কাগজে বিন্দুগুলো বসাও, স্কেল লেখো।</li><li>সরলরেখা হলে রুলার দিয়ে, বক্ররেখা হলে মুক্তহস্তে সাবলীলভাবে যোগ করো।</li><li>{s_("y = |x|")}: {s_("x ≥ 0")} এ {s_("y = x")}, {s_("x &lt; 0")} এ {s_("y = −x")} — মূলবিন্দুতে কোণ তৈরি করে, y-অক্ষের সাপেক্ষে প্রতিসম।</li></ol>', 'y'))

H.append('<h2>৭. সৃজনশীল প্রশ্নের নমুনা (সমাধানসহ)</h2>')
H.append(sv('সৃজনশীল', M, f'{s_("f(x)")} = {F(s_("2x + 3"), s_("x − 2"))} এবং {s_("g(x) = x")}{sup("2")} {s_("+ 1")} &nbsp; ক) {s_("f")} এর ডোমেন নির্ণয় কর। &nbsp; খ) দেখাও যে, {s_("f")} এক-এক ফাংশন। &nbsp; গ) {s_("f")}{sup("−1")}{s_("(x)")} ও {s_("f")}{sup("−1")}{s_("(5)")} নির্ণয় কর এবং {s_("g(f(3))")} এর মান বের কর।',
            [f'ক) হর {s_("x − 2 ≠ 0")} ⇒ ডোমেন {s_("ℝ ∖ {2}")}',
             f'খ) {s_("f(a) = f(b)")} ⇒ {s_("(2a + 3)(b − 2) = (2b + 3)(a − 2)")} ⇒ {s_("2ab − 4a + 3b − 6 = 2ab − 4b + 3a − 6")} ⇒ {s_("−7a = −7b")} ⇒ {s_("a = b")}',
             f'গ) {s_("y(x − 2) = 2x + 3")} ⇒ {s_("x(y − 2) = 2y + 3")} ⇒ {s_("f")}{sup("−1")}{s_("(x)")} = {F(s_("2x + 3"), s_("x − 2"))} (= {s_("f(x)")} নিজেই!)',
             f'{s_("f")}{sup("−1")}{s_("(5)")} = {F(s_("13"), s_("3"))}; {s_("f(3)")} = {F(s_("9"), s_("1"))} = 9 ⇒ {s_("g(9) = 82")}'],
            f'ক) {s_("ℝ ∖ {2}")} &nbsp; গ) {F(s_("2x + 3"), s_("x − 2"))}, {F(s_("13"), s_("3"))}, {s_("82")}'))

H.append('<h2>৮. বহুনির্বাচনি অনুশীলন</h2>')
def mcq(no, q, ops):
    w2 = max(len(_re.sub('<[^>]+>', '', o)) for o in ops) > 14
    return f'<div class="mcq"><b>{bn(no)}.</b> {q}<div class="op{" w2" if w2 else ""}">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
Q = [(f'{s_("f(x) = 2x + 1")} হলে {s_("f(3)")} = ?', [s_('5'), s_('6'), s_('7'), s_('9')]),
     (f'{s_("f(x) = √(x − 2)")} এর ডোমেন কোনটি?', [s_('x &gt; 2'), s_('x ≥ 2'), s_('x ≤ 2'), s_('ℝ')]),
     (f'{F(s_("1"), s_("x − 4"))} এর ডোমেন কোনটি?', [s_('ℝ ∖ {4}'), s_('ℝ ∖ {−4}'), s_('x &gt; 4'), s_('ℝ')]),
     ('কোনটি এক-এক ফাংশন?', [s_('x') + sup('2'), s_('|x|'), s_('2x + 3'), s_('x') + sup('2') + s_(' + 1')]),
     (f'{s_("f(x) = 3x − 2")} হলে {s_("f")}{sup("−1")}{s_("(x)")} = ?', [F(s_('x + 2'), s_('3')), F(s_('x − 2'), s_('3')), s_('3x + 2'), F(s_('1'), s_('3x − 2'))]),
     (f'{s_("A = {1, 2}")}, {s_("B = {a, b, c}")} হলে {s_("A")} থেকে {s_("B")} তে কয়টি ফাংশন?', [s_('6'), s_('8'), s_('9'), s_('12')]),
     (f'{s_("R = {(1, 2), (3, 4), (5, 6)}")} এর রেঞ্জ কোনটি?', [s_('{1, 3, 5}'), s_('{2, 4, 6}'), s_('{1, …, 6}'), s_('∅')]),
     (f'{s_("f(x) = x")}{sup("2")} {s_("+ 3")} এর রেঞ্জ কোনটি?', [s_('y ≥ 0'), s_('y &gt; 3'), s_('y ≥ 3'), s_('ℝ')]),
     (f'{s_("f(x)")} = {F(s_("1"), s_("1 − x"))} হলে {s_("f(2)")} = ?', [s_('−1'), s_('1'), F(s_('1'), s_('2')), '−' + F(s_('1'), s_('2'))]),
     (f'{s_("y = |x|")} এর লেখচিত্র কেমন?', ['সরলরেখা', 'V আকৃতি', 'পরাবৃত্ত', 'বৃত্ত'])]
for i, (q, o) in enumerate(Q): H.append(mcq(i + 1, q, o))
H.append(box('উত্তরমালা', '<div class="key" style="grid-template-columns:repeat(5,1fr)">' + ''.join(f'<div>{bn(i+1)}. {k}</div>' for i, k in enumerate('গখকগকগখগকখ')) + '</div>'))

H.append('<h2>৯. নিজে করো (উত্তরসহ)</h2>')
H.append(box('অনুশীলনী', f'''<ol>
<li>{s_("f(x) = x")}{sup("2")} {s_("− 5x + 6")} হলে কোন {s_("x")} এর জন্য {s_("f(x) = f(1)")}? <i>(উত্তর: x = 1, 4)</i></li>
<li>{s_("f(x) = ax + b")}, {s_("f(1) = 5")} ও {s_("f(−1) = 1")} হলে {s_("a")} ও {s_("b")} কত? <i>(উত্তর: a = 2, b = 3)</i></li>
<li>{s_("f(x) = √(4 − x)")} এর ডোমেন নির্ণয় কর। <i>(উত্তর: x ≤ 4)</i></li>
<li>{s_("f(x) = 3 − |x|")} এর রেঞ্জ নির্ণয় কর। <i>(উত্তর: y ≤ 3)</i></li>
<li>{s_("f(x)")} = {F(s_("x + 2"), s_("x − 3"))} হলে {s_("f")}{sup("−1")}{s_("(x)")} নির্ণয় কর। <i>(উত্তর: {F(s_("3x + 2"), s_("x − 1"))})</i></li>
<li>{s_("f(x)")} = {F(s_("1 + x"), s_("1 − x"))} হলে দেখাও যে, {s_("f(x) · f(−x) = 1")}</li>
<li>3 উপাদানের সেট থেকে 2 উপাদানের সেটে মোট ও এক-এক ফাংশন কয়টি? <i>(উত্তর: 8; 0)</i></li>
<li>{s_("f(x) = |x − 2|")} হলে {s_("f(−1) + f(5)")} কত? <i>(উত্তর: 6)</i></li></ol>''', 'y'))
assert 2 * 1 + 3 == 5 and -2 + 3 == 1

H.append('<h2>১০. শেষ মুহূর্তের রিভিশন</h2>')
H.append('<div class="row2"><div>' + box('যে ভুলগুলো এড়াবে', f'<ul><li>রেঞ্জ আর কোডোমেন এক ভাবা</li><li>বিপরীত ফাংশনে শেষে {s_("x")} ও {s_("y")} অদলবদল না করা</li><li>{s_("f")}{sup("−1")}{s_("(x)")} কে {F(s_("1"), s_("f(x)"))} ভাবা</li><li>হরে বর্গমূল থাকলে "≥" লেখা — হবে "&gt;"</li><li>{s_("f(g(x))")} ও {s_("g(f(x))")} কে সমান ধরা</li></ul>', 'o') +
         '</div><div>' + box('এক নজরে', f'<ul><li>ফাংশন: প্রত্যেক ইনপুটের ঠিক একটি আউটপুট</li><li>এক-এক: {s_("f(a) = f(b) ⇒ a = b")}</li><li>বিপরীত: {s_("y = f(x)")} → {s_("x = …")} → অদলবদল</li><li>হর ≠ 0, মূলের ভেতর ≥ 0</li><li>মোট ফাংশন {s_("n")}{sup(s_("m"))}</li></ul>', 'g') + '</div></div>')

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10h-1.2.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">অংকবাড়ি+ · SSC উচ্চতর গণিত · অনুশীলনী ১.২ · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
