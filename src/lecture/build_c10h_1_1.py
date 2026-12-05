"""SSC উচ্চতর গণিত অধ্যায় ১ (সেট ও ফাংশন), অনুশীলনী ১.১ — সেট: অংকবাড়ির নিজস্ব লেকচার শীট।
কালপুরুষ ফন্ট, উপর-নিচে ভগ্নাংশ, সব পাতা সাদা-কালো, স্পষ্ট জলছাপ (build_c10_12_1.py এর সাজসজ্জা)। শুধু অ্যাপে পড়া, ফ্রী।
চালাও: python3 src/lecture/build_c10h_1_1.py → src/lecture/pdf/lecture-c10h-1.1.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, re as _re, asyncio
from itertools import combinations
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_s = open(os.path.join(ROOT, 'src/lecture/build_c10_12_1.py'), encoding='utf-8').read().split('"""', 2)[2]
exec(_s.split("\nH = ['<div class=\"wm\">")[0])
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10h-1.1.pdf')
CSS += '.mcq .op.w2{grid-template-columns:1fr 1fr} .vr{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}.vr>div{text-align:center;font-size:11pt}'

# ---------- যাচাই ----------
U = set(range(1, 11)); A, B = {2, 4, 6, 8, 10}, {1, 2, 3, 4, 5}
assert U - (A | B) == (U - A) & (U - B) == {7, 9}
assert {x for x in (2, 3) if x * x - 5 * x + 6 == 0} | {1, 2, 3} == {1, 2, 3}
assert 35 + 28 - (60 - 8) == 11 and 50 + 40 + 30 - 15 - 10 - 12 + 5 == 88 and 50 - 15 - 12 + 5 == 28
A2, B2, C2 = {2, 3, 5, 7}, {1, 3, 5, 7, 9}, {2, 3}
assert U - (A2 | B2) == (U - A2) & (U - B2) == {4, 6, 8, 10} and {(a, b) for a in A2 for b in B2 & C2} == {(a, b) for a in A2 for b in B2} & {(a, b) for a in A2 for b in C2}
assert len(list(combinations(range(5), 2))) == 10 and 2 ** 9 == 512 and [x for x in range(-3, 4) if x * x <= 4] == [-2, -1, 0, 1, 2]
assert 100 - (60 + 45 - 25) == 20 and 100 - (70 + 60 - 40) == 10 and (21 + 5) // 2 == 13 and 5 + 3 - 2 == 6

s_ = lambda t: m(t)
# ---------- ভেনচিত্র (সাদা-কালো) ----------
PAT = '<defs><pattern id="h{k}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#777" stroke-width="1.6"/></pattern>{c}</defs>'
def venn(kind, k):
    ca, cb, r = (62, 58), (102, 58), 34
    cA = f'<circle cx="{ca[0]}" cy="{ca[1]}" r="{r}"'; cB = f'<circle cx="{cb[0]}" cy="{cb[1]}" r="{r}"'
    clip = f'<clipPath id="ca{k}">{cA}/></clipPath>'
    s = PAT.format(k=k, c=clip) + '<rect x="4" y="4" width="156" height="108" fill="none" stroke="#111" stroke-width="1.4"/>'
    hp = f'url(#h{k})'
    if kind == 'u': s += f'{cA} fill="{hp}"/>{cB} fill="{hp}"/>'
    if kind == 'i': s += f'{cB} fill="{hp}" clip-path="url(#ca{k})"/>'
    if kind == 'd': s += f'{cA} fill="{hp}"/>{cB} fill="#fff"/>'
    if kind == 'c': s += f'<rect x="4" y="4" width="156" height="108" fill="{hp}"/>{cA} fill="#fff"/>'
    s += f'{cA} fill="none" stroke="#111" stroke-width="1.5"/>{cB} fill="none" stroke="#111" stroke-width="1.5"/>'
    s += f'<text x="40" y="34" font-size="13" font-style="italic">A</text><text x="118" y="34" font-size="13" font-style="italic">B</text><text x="146" y="20" font-size="12" font-style="italic">U</text>'
    return f'<svg width="164" height="116" viewBox="0 0 164 116" xmlns="http://www.w3.org/2000/svg" style="font-family:Latin Modern Roman,serif">{s}</svg>'
def venn3(nums):
    cs = [(70, 62, 'E'), (120, 62, 'B'), (95, 104, 'M')]; r = 40
    s = '<rect x="4" y="4" width="196" height="160" fill="none" stroke="#111" stroke-width="1.4"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#111" stroke-width="1.5"/>' for x, y, _ in cs)
    s += '<text x="30" y="30" font-size="12" style="font-family:K">ইংরেজি</text><text x="150" y="30" font-size="12" style="font-family:K">বাংলা</text><text x="140" y="158" font-size="12" style="font-family:K">গণিত</text>'
    for (x, y), v in nums: s += f'<text x="{x}" y="{y}" font-size="12" text-anchor="middle">{v}</text>'
    return f'<svg width="204" height="168" viewBox="0 0 204 168" xmlns="http://www.w3.org/2000/svg" style="font-family:Latin Modern Roman,serif">{s}</svg>'

H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC উচ্চতর গণিত · অধ্যায় ১: সেট ও ফাংশন</div><div class="cv2">অনুশীলনী ১.১</div><div class="cv3">সেট — প্রক্রিয়া, বিধি, প্রমাণ, কার্তেসীয় গুণজ ও ভেনচিত্রের সমস্যা</div>
<div class="cvbar"><span>সেটের প্রক্রিয়া ভেনচিত্রে</span><span>ডি মরগ্যান ও বণ্টন বিধির প্রমাণ</span><span>শক্তি সেট ও গুণজ সেট</span><span>সৃজনশীল ও MCQ</span></div>
<div class="free">অংকবাড়ি+ এর নিজস্ব লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

H.append('<h2>১. সেট ও তার প্রকাশ</h2>')
H.append(f'<p>বাস্তব বা চিন্তাজগতের সুনির্ধারিত বস্তুর সমাবেশকে <b>সেট</b> বলে। সেটের বস্তুগুলোকে <b>উপাদান</b> বলে; {s_("a")} উপাদান হলে লিখি {s_("a ∈ A")}, না হলে {s_("a ∉ A")}।</p>')
H.append(f'''<table class="t"><tr><th>পদ্ধতি</th><th>কীভাবে লেখা হয়</th><th>উদাহরণ</th></tr>
<tr><td>তালিকা পদ্ধতি</td><td class="l">সব উপাদান বন্ধনীর ভেতরে কমা দিয়ে</td><td>{s_("A = {2, 3, 5, 7}")}</td></tr>
<tr><td>সেট গঠন পদ্ধতি</td><td class="l">উপাদানের সাধারণ ধর্ম দিয়ে</td><td>{s_("A = {x ∈ ℕ : x")} মৌলিক, {s_("x &lt; 10}")}</td></tr></table>''')
H.append(f'''<table class="t"><tr><th>প্রতীক</th><th>অর্থ</th><th>প্রতীক</th><th>অর্থ</th></tr>
<tr><td>{s_("ℕ")}</td><td>স্বাভাবিক সংখ্যা {s_("{1, 2, 3, …}")}</td><td>{s_("ℤ")}</td><td>পূর্ণসংখ্যা {s_("{…, −1, 0, 1, …}")}</td></tr>
<tr><td>{s_("ℚ")}</td><td>মূলদ সংখ্যা</td><td>{s_("ℝ")}</td><td>বাস্তব সংখ্যা</td></tr>
<tr><td>{s_("∅")}</td><td>ফাঁকা সেট (কোনো উপাদান নেই)</td><td>{s_("U")}</td><td>সার্বিক সেট</td></tr></table>''')
H.append(box('সসীম, অসীম ও সমতুল সেট', f'<ul><li><b>সসীম সেট:</b> উপাদান গুনে শেষ করা যায়; উপাদান সংখ্যা {s_("n(A)")}।</li><li><b>অসীম সেট:</b> গুনে শেষ করা যায় না, যেমন {s_("ℕ")}।</li><li><b>সমতুল সেট ({s_("A ~ B")}):</b> দুই সেটের মধ্যে এক-এক মিল স্থাপন করা যায়। সসীম হলে {s_("n(A) = n(B)")} হলেই সমতুল।</li><li>{s_("n")} উপাদানবিশিষ্ট দুটি সেটের মধ্যে মোট {s_("n!")} টি ভিন্ন এক-এক মিল সম্ভব।</li></ul>', 'y'))

H.append('<h2>২. উপসেট ও শক্তি সেট</h2>')
H.append(f'<ul><li>{s_("A")} এর প্রতিটি উপাদান {s_("B")} তে থাকলে {s_("A ⊆ B")} ({s_("A")}, {s_("B")} এর উপসেট)। {s_("A ⊆ B")} এবং {s_("A ≠ B")} হলে {s_("A ⊂ B")} (প্রকৃত উপসেট)।</li><li>{s_("∅")} প্রত্যেক সেটের উপসেট; প্রত্যেক সেট নিজের উপসেট।</li><li>কোনো সেটের সকল উপসেটের সেটকে <b>শক্তি সেট</b> {s_("P(A)")} বলে।</li></ul>')
H.append(fm(f'{s_("n(A) = k")} হলে {s_("n(P(A)) = 2")}{sup(s_("k"))}, প্রকৃত উপসেট = {s_("2")}{sup(s_("k"))} − 1', f'ঠিক {s_("r")}টি উপাদানের উপসেট সংখ্যা = {sup(s_("k"))}{s_("C")}<sub>{s_("r")}</sub>'))
H.append(f'<p>উদাহরণ: {s_("A = {a, b, c}")} হলে {s_("P(A) = {∅, {a}, {b}, {c}, {a, b}, {a, c}, {b, c}, {a, b, c}}")} — মোট {s_("2")}{sup("3")} = 8টি।</p>')

H.append('<h2>৩. সেটের প্রক্রিয়া</h2>')
H.append('<div class="vr">' + ''.join(f'<div>{venn(k, i)}<br>{t}</div>' for i, (k, t) in enumerate([('u', s_('A ∪ B')), ('i', s_('A ∩ B')), ('d', s_('A ∖ B')), ('c', s_("A′ = U ∖ A"))])) + '</div>')
H.append(f'''<table class="t"><tr><th>প্রক্রিয়া</th><th>সংজ্ঞা</th><th>{s_("A = {1, 2, 3, 4}, B = {3, 4, 5}")}</th></tr>
<tr><td>সংযোগ {s_("A ∪ B")}</td><td class="l">{s_("A")} অথবা {s_("B")} তে থাকা সব উপাদান</td><td>{s_("{1, 2, 3, 4, 5}")}</td></tr>
<tr><td>ছেদ {s_("A ∩ B")}</td><td class="l">{s_("A")} ও {s_("B")} উভয়ে থাকা উপাদান</td><td>{s_("{3, 4}")}</td></tr>
<tr><td>অন্তর {s_("A ∖ B")}</td><td class="l">{s_("A")} তে আছে কিন্তু {s_("B")} তে নেই</td><td>{s_("{1, 2}")}</td></tr>
<tr><td>প্রতিসম অন্তর</td><td class="l">{s_("(A ∖ B) ∪ (B ∖ A)")}</td><td>{s_("{1, 2, 5}")}</td></tr>
<tr><td>পূরক {s_("A′")}</td><td class="l">{s_("U")} তে আছে কিন্তু {s_("A")} তে নেই</td><td>{s_("U")} এর ওপর নির্ভর করে</td></tr></table>''')
H.append(box('দরকারি সম্পর্ক', f'<ul><li>{s_("A ∖ B = A ∩ B′")}</li><li>{s_("A ∩ B = ∅")} হলে সেট দুটি <b>নিশ্ছেদ</b></li><li>{s_("A ⊆ B")} ⇔ {s_("A ∪ B = B")} ⇔ {s_("A ∩ B = A")}</li><li>{s_("A ∪ A′ = U")}, {s_("A ∩ A′ = ∅")}, {s_("(A′)′ = A")}</li></ul>', 'g'))

H.append('<h2>৪. সেট প্রক্রিয়ার বিধি</h2>')
H.append(f'''<table class="t"><tr><th>বিধি</th><th>সংযোগে</th><th>ছেদে</th></tr>
<tr><td>বিনিময়</td><td>{s_("A ∪ B = B ∪ A")}</td><td>{s_("A ∩ B = B ∩ A")}</td></tr>
<tr><td>সংযোজন</td><td>{s_("(A ∪ B) ∪ C = A ∪ (B ∪ C)")}</td><td>{s_("(A ∩ B) ∩ C = A ∩ (B ∩ C)")}</td></tr>
<tr><td>বণ্টন</td><td>{s_("A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)")}</td><td>{s_("A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)")}</td></tr>
<tr><td>ডি মরগ্যান</td><td>{s_("(A ∪ B)′ = A′ ∩ B′")}</td><td>{s_("(A ∩ B)′ = A′ ∪ B′")}</td></tr>
<tr><td>শোষণ</td><td>{s_("A ∪ (A ∩ B) = A")}</td><td>{s_("A ∩ (A ∪ B) = A")}</td></tr></table>''')
H.append(f'<p>অন্তরের জন্য ডি মরগ্যানের রূপ: {s_("A ∖ (B ∪ C) = (A ∖ B) ∩ (A ∖ C)")}, &nbsp; {s_("A ∖ (B ∩ C) = (A ∖ B) ∪ (A ∖ C)")}</p>')
H.append(box('প্রমাণ লেখার কৌশল (উপাদান পদ্ধতি)', f'{s_("P = Q")} প্রমাণ করতে দুটি অংশ দেখাতে হয়: {s_("P ⊆ Q")} এবং {s_("Q ⊆ P")}। ধরো {s_("x ∈ P")}, সংজ্ঞা ধরে ধরে দেখাও {s_("x ∈ Q")}; তারপর উল্টোটা। প্রতিটি লাইনে "অথবা" (∪) ও "এবং" (∩) সঠিক জায়গায় লিখতে হবে।', 'o'))
X = [0]
def ex(lv, q, steps, ans):
    X[0] += 1; return sv(f'উদাহরণ {bn(X[0])}', lv, q, steps, ans)
H.append(ex(M, f'প্রমাণ কর যে, {s_("(A ∪ B)′ = A′ ∩ B′")}',
            [f'মনে করি, {s_("x ∈ (A ∪ B)′")} ⇒ {s_("x ∉ A ∪ B")} ⇒ {s_("x ∉ A")} এবং {s_("x ∉ B")} ⇒ {s_("x ∈ A′")} এবং {s_("x ∈ B′")} ⇒ {s_("x ∈ A′ ∩ B′")}',
             f'∴ {s_("(A ∪ B)′ ⊆ A′ ∩ B′")} ⋯ (1)', f'আবার, {s_("x ∈ A′ ∩ B′")} ⇒ {s_("x ∉ A")} এবং {s_("x ∉ B")} ⇒ {s_("x ∉ A ∪ B")} ⇒ {s_("x ∈ (A ∪ B)′")} ∴ {s_("A′ ∩ B′ ⊆ (A ∪ B)′")} ⋯ (2)',
             f'(1) ও (2) থেকে {s_("(A ∪ B)′ = A′ ∩ B′")}'], 'প্রমাণিত'))
H.append(ex(H_, f'প্রমাণ কর যে, {s_("A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)")}',
            [f'{s_("x ∈ A ∪ (B ∩ C)")} ⇒ {s_("x ∈ A")} অথবা ({s_("x ∈ B")} এবং {s_("x ∈ C")})',
             f'⇒ ({s_("x ∈ A")} অথবা {s_("x ∈ B")}) এবং ({s_("x ∈ A")} অথবা {s_("x ∈ C")}) ⇒ {s_("x ∈ (A ∪ B) ∩ (A ∪ C)")}',
             f'∴ {s_("A ∪ (B ∩ C) ⊆ (A ∪ B) ∩ (A ∪ C)")}; প্রতিটি ধাপ উল্টো দিকেও সত্য, তাই {s_("(A ∪ B) ∩ (A ∪ C) ⊆ A ∪ (B ∩ C)")}', 'অতএব সেট দুটি সমান'], 'প্রমাণিত'))
H.append(ex(E, f'{s_("U = {1, 2, …, 10}")}, {s_("A = {2, 4, 6, 8, 10}")}, {s_("B = {1, 2, 3, 4, 5}")} হলে দেখাও যে, {s_("(A ∪ B)′ = A′ ∩ B′")}',
            [f'{s_("A ∪ B = {1, 2, 3, 4, 5, 6, 8, 10}")} ⇒ {s_("(A ∪ B)′ = {7, 9}")}', f'{s_("A′ = {1, 3, 5, 7, 9}")}, {s_("B′ = {6, 7, 8, 9, 10}")} ⇒ {s_("A′ ∩ B′ = {7, 9}")}'], 'উভয় পক্ষ {7, 9} — দেখানো হলো'))

H.append('<h2>৫. ক্রমজোড় ও কার্তেসীয় গুণজ</h2>')
H.append(f'<p>{s_("(a, b)")} ক্রমজোড়ে ক্রম গুরুত্বপূর্ণ: {s_("(a, b) = (c, d)")} হবে যদি ও কেবল যদি {s_("a = c")} ও {s_("b = d")}। {s_("A × B = {(x, y) : x ∈ A, y ∈ B}")}</p>')
H.append(fm(f'{s_("n(A × B) = n(A) × n(B)")}', f'সাধারণত {s_("A × B ≠ B × A")}; {s_("A × (B ∩ C) = (A × B) ∩ (A × C)")}, {s_("A × (B ∪ C) = (A × B) ∪ (A × C)")}'))
H.append(fm(f'{s_("A")} থেকে {s_("B")} তে মোট অন্বয় = {s_("2")}{sup(s_("n(A) × n(B)"))}', f'কারণ প্রতিটি অন্বয় {s_("A × B")} এর একটি উপসেট'))
H.append(ex(E, f'{s_("A = {1, 2}")}, {s_("B = {a, b, c}")} হলে {s_("A × B")} এবং {s_("n(P(A × B))")} নির্ণয় কর।',
            [f'{s_("A × B = {(1, a), (1, b), (1, c), (2, a), (2, b), (2, c)}")}', f'{s_("n(A × B) = 6")} ⇒ {s_("n(P(A × B)) = 2")}{sup("6")} = 64'], f'6টি ক্রমজোড়; {s_("64")}'))

H.append('<h2>৬. উপাদান সংখ্যার সূত্র ও ভেনচিত্রের সমস্যা</h2>')
H.append(fm(f'{s_("n(A ∪ B) = n(A) + n(B) − n(A ∩ B)")}', f'নিশ্ছেদ হলে {s_("n(A ∪ B) = n(A) + n(B)")}; {s_("n(A ∖ B) = n(A) − n(A ∩ B)")}'))
H.append(fm(f'{s_("n(A ∪ B ∪ C) = n(A) + n(B) + n(C) − n(A ∩ B) − n(B ∩ C) − n(C ∩ A) + n(A ∩ B ∩ C)")}'))
H.append(fm(f'কোনোটিতেই নেই = {s_("n(U) − n(A ∪ B)")} = {s_("n(A′ ∩ B′)")}', f'{s_("n(A ∪ B)")} এর সর্বোচ্চ মান {s_("n(A) + n(B)")} (নিশ্ছেদ হলে), সর্বনিম্ন মান বড় সেটটির উপাদান সংখ্যা (একটি অপরটির উপসেট হলে)'))
H.append(ex(E, f'{s_("n(A) = 5")}, {s_("n(B) = 3")}, {s_("n(A ∩ B) = 2")} হলে {s_("n(A ∪ B)")}, {s_("n(A ∖ B)")} এবং প্রতিসম অন্তরের উপাদান সংখ্যা নির্ণয় কর।',
            [f'{s_("n(A ∪ B) = 5 + 3 − 2 = 6")}', f'{s_("n(A ∖ B) = 5 − 2 = 3")}, {s_("n(B ∖ A) = 3 − 2 = 1")}', f'প্রতিসম অন্তর = {s_("3 + 1 = 4")}'], f'{s_("6, 3, 4")}'))
H.append(ex(M, '60 জন শিক্ষার্থীর মধ্যে 35 জন ক্রিকেট, 28 জন ফুটবল পছন্দ করে এবং 8 জন কোনোটিই পছন্দ করে না। কতজন উভয় খেলা এবং কতজন শুধু ক্রিকেট পছন্দ করে?',
            [f'অন্তত একটি পছন্দ করে = {s_("60 − 8 = 52")} = {s_("n(C ∪ F)")}', f'{s_("n(C ∩ F) = 35 + 28 − 52 = 11")}', f'শুধু ক্রিকেট = {s_("35 − 11 = 24")}, শুধু ফুটবল = {s_("28 − 11 = 17")}'], 'উভয় 11 জন, শুধু ক্রিকেট 24 জন'))
H.append('<div class="row2"><div>' + ex(H_, '100 জন শিক্ষার্থীর মধ্যে ইংরেজিতে 50, বাংলায় 40, গণিতে 30 জন পাস করেছে; ইংরেজি-বাংলায় 15, বাংলা-গণিতে 10, ইংরেজি-গণিতে 12 জন এবং তিনটিতেই 5 জন পাস করেছে। কতজন কোনোটিতেই পাস করেনি এবং কতজন শুধু ইংরেজিতে পাস করেছে?',
            [f'{s_("n(E ∪ B ∪ M) = 50 + 40 + 30 − 15 − 10 − 12 + 5 = 88")}', f'কোনোটিতেই নয় = {s_("100 − 88 = 12")} জন', f'শুধু ইংরেজি = {s_("50 − 15 − 12 + 5 = 28")} জন (ভেনচিত্রে মিলিয়ে দেখো)'], '12 জন; 28 জন')
         + '</div><div style="flex:0 0 210px">' + venn3([((55, 55), '28'), ((95, 48), '10'), ((135, 55), '20'), ((95, 74), '5'), ((76, 92), '7'), ((114, 92), '5'), ((95, 125), '13'), ((180, 150), '12')]) + '</div></div>')
assert 40 - 15 - 10 + 5 == 20 and 15 - 5 == 10 and 12 - 5 == 7 and 10 - 5 == 5 and 30 - 12 - 10 + 5 == 13 and 28 + 10 + 20 + 5 + 7 + 5 + 13 == 88
H.append(ex(E, f'{s_("n(A) = 10")} এবং {s_("n(B) = 15")} হলে {s_("n(A ∪ B)")} এর সর্বোচ্চ ও সর্বনিম্ন মান কত?',
            [f'সর্বোচ্চ: নিশ্ছেদ হলে {s_("10 + 15 = 25")}', f'সর্বনিম্ন: {s_("A ⊆ B")} হলে {s_("n(A ∪ B) = n(B) = 15")}'], 'সর্বোচ্চ 25, সর্বনিম্ন 15'))
H.append(ex(E, f'{s_("A = {x : x}")}, 42 এর মৌলিক উৎপাদক হলে {s_("n(P(A))")} কত? আবার {s_("A")} থেকে {s_("A")} তে কয়টি অন্বয় সম্ভব?',
            [f'{s_("42 = 2 × 3 × 7")} ⇒ {s_("A = {2, 3, 7}")}, {s_("n(A) = 3")}', f'{s_("n(P(A)) = 2")}{sup("3")} = 8', f'অন্বয় = {s_("2")}{sup(s_("3 × 3"))} = {s_("2")}{sup("9")} = 512'], '8টি উপসেট; 512টি অন্বয়'))

H.append('<h2>৭. সৃজনশীল প্রশ্নের নমুনা (সমাধানসহ)</h2>')
H.append(sv('সৃজনশীল', M, f'{s_("U = {x ∈ ℕ : x ≤ 10}")}, {s_("A = {x ∈ U : x")} মৌলিক সংখ্যা{s_("}")}, {s_("B = {x ∈ U : x")} বিজোড়{s_("}")}, {s_("C = {x ∈ ℝ : x")}{sup("2")} {s_("− 5x + 6 = 0}")} &nbsp; ক) {s_("P(C)")} নির্ণয় কর। &nbsp; খ) দেখাও যে, {s_("(A ∪ B)′ = A′ ∩ B′")} &nbsp; গ) দেখাও যে, {s_("A × (B ∩ C) = (A × B) ∩ (A × C)")}',
            [f'ক) {s_("x")}{sup("2")} {s_("− 5x + 6 = (x − 2)(x − 3) = 0")} ⇒ {s_("C = {2, 3}")} ⇒ {s_("P(C) = {∅, {2}, {3}, {2, 3}}")}',
             f'খ) {s_("A = {2, 3, 5, 7}")}, {s_("B = {1, 3, 5, 7, 9}")} ⇒ {s_("A ∪ B = {1, 2, 3, 5, 7, 9}")} ⇒ {s_("(A ∪ B)′ = {4, 6, 8, 10}")}',
             f'{s_("A′ = {1, 4, 6, 8, 9, 10}")}, {s_("B′ = {2, 4, 6, 8, 10}")} ⇒ {s_("A′ ∩ B′ = {4, 6, 8, 10}")} ⇒ উভয় পক্ষ সমান',
             f'গ) {s_("B ∩ C = {3}")} ⇒ বামপক্ষ {s_("= {(2, 3), (3, 3), (5, 3), (7, 3)}")}',
             f'{s_("A × B")} ও {s_("A × C")} উভয়ের সাধারণ ক্রমজোড় সেগুলোই যাদের দ্বিতীয় উপাদান {s_("B")} ও {s_("C")} উভয়ে আছে, অর্থাৎ 3 ⇒ ডানপক্ষ {s_("= {(2, 3), (3, 3), (5, 3), (7, 3)}")}'],
            f'ক) 4টি উপসেট; খ), গ) দেখানো হলো'))

H.append('<h2>৮. বহুনির্বাচনি অনুশীলন</h2>')
def mcq(no, q, ops):
    w2 = max(len(_re.sub('<[^>]+>', '', o)) for o in ops) > 14
    return f'<div class="mcq"><b>{bn(no)}.</b> {q}<div class="op{" w2" if w2 else ""}">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
Q = [(f'{s_("n(A) = 4")} হলে {s_("n(P(A))")} = ?', [s_('4'), s_('8'), s_('16'), s_('32')]),
     (f'{s_("A = {1, 2}")} এর প্রকৃত উপসেট কয়টি?', [s_('2'), s_('3'), s_('4'), s_('1')]),
     (f'{s_("A ∖ B")} এর সমান কোনটি?', [s_('A ∩ B′'), s_('A ∪ B′'), s_('A′ ∩ B'), s_('B ∖ A')]),
     (f'{s_("(A ∩ B)′")} = ?', [s_('A′ ∪ B′'), s_('A′ ∩ B′'), s_('A ∪ B'), s_('A ∩ B′')]),
     (f'{s_("n(A) = 3, n(B) = 4")} হলে {s_("n(A × B)")} = ?', [s_('7'), s_('1'), s_('12'), s_('64')]),
     (f'{s_("A ⊆ B")} হলে {s_("A ∪ B")} = ?', [s_('A'), s_('B'), s_('∅'), s_('U')]),
     (f'কখন {s_("n(A ∪ B) = n(A) + n(B)")}?', [s_('A ⊆ B'), s_('A = B'), s_('A ∩ B = ∅'), s_('B ⊆ A')]),
     (f'{s_("{x ∈ ℕ : x")}{sup("2")} {s_("&lt; 10}")} = ?', [s_('{0, 1, 2, 3}'), s_('{1, 2, 3}'), s_('{1, 2, 3, 4}'), s_('{−3, …, 3}')]),
     (f'{s_("ℕ")} ও জোড় স্বাভাবিক সংখ্যার সেট —', ['সমতুল', 'সমান', 'নিশ্ছেদ', 'কোনোটিই নয়']),
     (f'{s_("A = {1, 2, 3}")} হলে {s_("A")} থেকে {s_("A")} তে মোট অন্বয় কয়টি?', [s_('8'), s_('9'), s_('64'), s_('512')])]
for i, (q, o) in enumerate(Q): H.append(mcq(i + 1, q, o))
H.append(box('উত্তরমালা', '<div class="key" style="grid-template-columns:repeat(5,1fr)">' + ''.join(f'<div>{bn(i+1)}. {k}</div>' for i, k in enumerate('গখককগখগখকঘ')) + '</div>'))

H.append('<h2>৯. নিজে করো (উত্তরসহ)</h2>')
H.append(box('অনুশীলনী', f'''<ol>
<li>{s_("A = {x ∈ ℤ : x")}{sup("2")} {s_("≤ 4}")} কে তালিকা পদ্ধতিতে লেখ এবং {s_("n(P(A))")} নির্ণয় কর। <i>(উত্তর: {{−2, −1, 0, 1, 2}}; 32)</i></li>
<li>{s_("n(U) = 100, n(A) = 60, n(B) = 45, n(A ∩ B) = 25")} হলে {s_("n(A′ ∩ B′)")} কত? <i>(উত্তর: 20)</i></li>
<li>একটি এলাকার 70% লোক X পত্রিকা, 60% লোক Y পত্রিকা এবং 40% লোক উভয় পত্রিকা পড়ে। শতকরা কতজন কোনো পত্রিকাই পড়ে না? <i>(উত্তর: 10%)</i></li>
<li>{s_("n(A ∪ B) = 21, n(A ∩ B) = 5")} এবং {s_("n(A) = n(B)")} হলে {s_("n(A)")} কত? <i>(উত্তর: 13)</i></li>
<li>5 উপাদানবিশিষ্ট সেটের ঠিক 2টি উপাদানবিশিষ্ট উপসেট কয়টি? <i>(উত্তর: 10)</i></li>
<li>প্রমাণ কর যে, {s_("A ∪ (A ∩ B) = A")} <i>(ইঙ্গিত: {s_("A ∩ B ⊆ A")})</i></li>
<li>{s_("{1, 2, 3}")} ও {s_("{a, b, c}")} এর মধ্যে কয়টি ভিন্ন এক-এক মিল সম্ভব? <i>(উত্তর: 3! = 6)</i></li>
<li>দেখাও যে, {s_("ℕ")} ও জোড় স্বাভাবিক সংখ্যার সেট {s_("E")} সমতুল। <i>(ইঙ্গিত: {s_("n ↔ 2n")} এক-এক মিল)</i></li></ol>''', 'y'))

H.append('<h2>১০. শেষ মুহূর্তের রিভিশন</h2>')
H.append('<div class="row2"><div>' + box('যে ভুলগুলো এড়াবে', f'<ul><li>{s_("{∅}")} কে ফাঁকা সেট ভাবা — এর একটি উপাদান আছে</li><li>{s_("(a, b)")} আর {s_("{a, b}")} গুলিয়ে ফেলা — ক্রমজোড়ে ক্রম জরুরি</li><li>{s_("ℕ")} এ 0 ধরে ফেলা</li><li>প্রমাণে শুধু এক দিক ({s_("P ⊆ Q")}) দেখিয়ে থেমে যাওয়া</li><li>তিন সেটের সূত্রে শেষের {s_("+ n(A ∩ B ∩ C)")} বাদ দেওয়া</li></ul>', 'o') +
         '</div><div>' + box('এক নজরে', f'<ul><li>{s_("n(P(A)) = 2")}{sup(s_("n"))}</li><li>{s_("n(A × B) = n(A) · n(B)")}; অন্বয় = {s_("2")}{sup(s_("mn"))}</li><li>{s_("n(A ∪ B) = n(A) + n(B) − n(A ∩ B)")}</li><li>{s_("(A ∪ B)′ = A′ ∩ B′")}, {s_("(A ∩ B)′ = A′ ∪ B′")}</li><li>{s_("A ∖ B = A ∩ B′")}</li></ul>', 'g') + '</div></div>')

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10h-1.1.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">অংকবাড়ি+ · SSC উচ্চতর গণিত · অনুশীলনী ১.১ · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
