"""SSC সাধারণ গণিত অধ্যায় ১৭ (পরিসংখ্যান): অংকবাড়ির নিজস্ব লেকচার শীট।
কালপুরুষ ফন্ট, উপর-নিচে ভগ্নাংশ, সব পাতা সাদা-কালো, স্পষ্ট জলছাপ (build_c10_12_1.py এর সাজসজ্জা)। শুধু অ্যাপে পড়া, ফ্রী।
চালাও: python3 src/lecture/build_c10_17.py → src/lecture/pdf/lecture-c10-17.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, re as _re, asyncio, itertools
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_s = open(os.path.join(ROOT, 'src/lecture/build_c10_12_1.py'), encoding='utf-8').read().split('"""', 2)[2]
exec(_s.split("\nH = ['<div class=\"wm\">")[0])
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10-17.pdf')
CSS += '.mcq .op.w2{grid-template-columns:1fr 1fr} table.t td.l{text-align:left} .tally{letter-spacing:1px;font-family:"Latin Modern Roman"}'

# ---------- নিবেশন ও যাচাই ----------
def stats(lo, w, f):
    n = sum(f); mid = [Fr(2 * l + w - 1, 2) for l in lo]; cf = list(itertools.accumulate(f))
    mean = sum(a * b for a, b in zip(f, mid)) / n
    k = next(i for i, c in enumerate(cf) if c >= Fr(n, 2)); Lm = Fr(2 * lo[k] - 1, 2); Fc = cf[k - 1] if k else 0
    med = Lm + (Fr(n, 2) - Fc) / f[k] * w
    j = f.index(max(f)); Lj = Fr(2 * lo[j] - 1, 2); f1 = f[j] - (f[j - 1] if j else 0); f2 = f[j] - (f[j + 1] if j + 1 < len(f) else 0)
    return dict(n=n, mid=mid, cf=cf, mean=mean, k=k, Lm=Lm, Fc=Fc, med=med, j=j, Lj=Lj, f1=f1, f2=f2, mode=Lj + Fr(f1, f1 + f2) * w)
LO1, F1 = [31, 41, 51, 61, 71, 81, 91], [4, 6, 10, 12, 8, 6, 4]
A = stats(LO1, 10, F1)
assert A['n'] == 50 and A['mean'] == Fr(651, 10) and A['cf'] == [4, 10, 20, 32, 40, 46, 50] and A['med'] == Fr(60.5) + Fr(50, 12) and round(float(A['med']), 2) == 64.67
assert (A['f1'], A['f2']) == (2, 4) and round(float(A['mode']), 2) == 63.83 and sum(a * b for a, b in zip(F1, range(-3, 4))) == -2
RAW = [45, 52, 61, 38, 70, 66, 58, 49, 73, 62, 55, 41, 68, 59, 64, 77, 50, 36, 63, 57, 69, 47, 60, 72, 54, 65, 43, 58, 67, 61]
LO2 = list(range(36, 81, 5)); F2 = [sum(a <= v <= a + 4 for v in RAW) for a in LO2]
B = stats(LO2, 5, F2)
assert F2 == [2, 3, 3, 3, 5, 6, 5, 2, 1] and B['mean'] == 58 and B['med'] == Fr(119, 2) and B['mode'] == 63 and sum(a * b for a, b in zip(F2, range(-5, 4))) == -30
LO3, F3 = [21, 31, 41, 51, 61, 71], [3, 7, 11, 15, 9, 5]
Cq = stats(LO3, 10, F3)
assert Cq['cf'] == [3, 10, 21, 36, 45, 50] and Cq['mean'] == Fr(525, 10) and Cq['mode'] == Fr(545, 10) and round(float(Cq['med']), 2) == 53.17
P = stats([10, 20, 30, 40, 50], 10, [5, 8, 12, 9, 6])
assert P['mean'] == Fr(3525, 100) and round(float(P['med']), 2) == 35.33 and round(float(P['mode']), 2) == 35.21
assert sum([12, 15, 11, 18, 15, 20, 14]) == 105

def num(v, d=2):
    v = float(v); s = f'{v:.{d}f}'.rstrip('0').rstrip('.'); return m(s)
def cls(l, w): return m(f'{l} − {l + w - 1}')

# ---------- লেখচিত্র ----------
def axes(W, Hh, ox, oy, xt, yt, xl, yl):
    s = f'<line x1="{ox}" y1="{oy}" x2="{W-8}" y2="{oy}" stroke="#111" stroke-width="1.3"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="10" stroke="#111" stroke-width="1.3"/>'
    s += ''.join(f'<text x="{x}" y="{oy+14}" font-size="9.5" text-anchor="middle">{t}</text>' for x, t in xt)
    s += ''.join(f'<line x1="{ox-3}" y1="{y}" x2="{ox}" y2="{y}" stroke="#111"/><text x="{ox-6}" y="{y+3}" font-size="9.5" text-anchor="end">{t}</text><line x1="{ox}" y1="{y}" x2="{W-8}" y2="{y}" stroke="#e6e6e6"/>' for y, t in yt)
    s += f'<text x="{(ox+W)/2}" y="{oy+30}" font-size="11" text-anchor="middle" style="font-family:K">{xl}</text><text x="12" y="{oy/2}" font-size="11" text-anchor="middle" style="font-family:K" transform="rotate(-90 12 {oy/2})">{yl}</text>'
    return s
def svg(W, Hh, b): return f'<svg width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" xmlns="http://www.w3.org/2000/svg" style="font-family:Latin Modern Roman,serif">{b}</svg>'
def hist_poly(lo, w, f):
    W, Hh, ox, oy = 330, 230, 40, 190; k = len(f); bw = (W - ox - 30) / (k + 2); sy = (oy - 25) / max(f)
    X = lambda i: ox + bw * (i + 1)   # i = শ্রেণির বাম সীমানার সূচক
    xt = [(X(i), f'{lo[0] - 0.5 + i * w:g}') for i in range(k + 1)]
    yt = [(oy - v * sy, str(v)) for v in range(0, max(f) + 1, 2)]
    s = '<defs><pattern id="hb" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#9a9a9a" stroke-width="1.4"/></pattern></defs>'
    s += axes(W, Hh, ox, oy, xt, yt, 'শ্রেণিসীমানা', 'গণসংখ্যা')
    s += ''.join(f'<rect x="{X(i):.1f}" y="{oy - v * sy:.1f}" width="{bw:.1f}" height="{v * sy:.1f}" fill="url(#hb)" stroke="#111" stroke-width="1.2"/>' for i, v in enumerate(f))
    pts = [(X(-0.5), oy)] + [(X(i + 0.5), oy - v * sy) for i, v in enumerate(f)] + [(X(k + 0.5), oy)]
    s += f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="#000" stroke-width="2"/>' + ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.8" fill="#000"/>' for a, b in pts)
    return svg(W, Hh, s)
def ogive(lo, w, f):
    W, Hh, ox, oy = 330, 230, 40, 190; k = len(f); n = sum(f); cf = list(itertools.accumulate(f)); bw = (W - ox - 30) / (k + 1); sy = (oy - 25) / n
    X = lambda i: ox + bw * (i + 0.5)
    xt = [(X(i), f'{lo[0] - 0.5 + i * w:g}') for i in range(k + 1)]
    yt = [(oy - v * sy, str(v)) for v in range(0, n + 1, 10)]
    s = axes(W, Hh, ox, oy, xt, yt, 'শ্রেণির উচ্চসীমানা', 'ক্রমযোজিত গণসংখ্যা')
    pts = [(X(0), oy)] + [(X(i + 1), oy - c * sy) for i, c in enumerate(cf)]
    d = 'M' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    s += f'<path d="{d}" fill="none" stroke="#000" stroke-width="2" stroke-linejoin="round"/>' + ''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.8" fill="#000"/>' for a, b in pts)
    return svg(W, Hh, s)

def ftable(lo, w, f, cols=('cls', 'mid', 'f', 'cf'), extra=None):
    st = stats(lo, w, f); hd = {'cls': 'শ্রেণিব্যাপ্তি', 'bd': 'শ্রেণিসীমানা', 'mid': f'মধ্যবিন্দু ({m("x")}<sub>{m("i")}</sub>)', 'f': f'গণসংখ্যা ({m("f")}<sub>{m("i")}</sub>)', 'cf': 'ক্রমযোজিত গণসংখ্যা',
                                'u': f'{m("u")}<sub>{m("i")}</sub> = {F(m("x") + "<sub>" + m("i") + "</sub> − " + m("a"), m("h"))}', 'fu': f'{m("f")}<sub>{m("i")}</sub>{m("u")}<sub>{m("i")}</sub>'}
    a_i = len(f) // 2 if extra is None else extra
    rows = ''
    for i, (l, v) in enumerate(zip(lo, f)):
        u = i - a_i
        cell = {'cls': cls(l, w), 'bd': m(f'{l - 0.5:g} − {l + w - 0.5:g}'), 'mid': num(st['mid'][i]), 'f': m(str(v)), 'cf': m(str(st['cf'][i])), 'u': m(str(u).replace('-', '−')), 'fu': m(str(u * v).replace('-', '−'))}
        rows += '<tr>' + ''.join(f'<td>{cell[c]}</td>' for c in cols) + '</tr>'
    tot = {'f': f'{m("n")} = {st["n"]}', 'fu': m(str(sum((i - a_i) * v for i, v in enumerate(f))).replace('-', '−'))}
    if 'f' in cols and ('fu' in cols or True):
        rows += '<tr>' + ''.join(f'<td><b>{tot.get(c, "মোট" if c == cols[0] else "")}</b></td>' for c in cols) + '</tr>'
    return '<table class="t"><tr>' + ''.join(f'<th>{hd[c]}</th>' for c in cols) + '</tr>' + rows + '</table>'

H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC সাধারণ গণিত · অধ্যায় ১৭</div><div class="cv2">পরিসংখ্যান</div><div class="cv3">গণসংখ্যা নিবেশন, লেখচিত্র, গড়, মধ্যক ও প্রচুরক</div>
<div class="cvbar"><span>সারণি তৈরি ধাপে ধাপে</span><span>আয়তলেখ, বহুভুজ ও অজিভ</span><span>সংক্ষিপ্ত পদ্ধতিতে গড়</span><span>সৃজনশীল ও MCQ</span></div>
<div class="free">অংকবাড়ি+ এর নিজস্ব লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

H.append('<h2>১. প্রয়োজনীয় পরিভাষা</h2>')
H.append(f'''<table class="t"><tr><th>পরিভাষা</th><th>অর্থ</th><th>উদাহরণ ({cls(31, 10)} শ্রেণি)</th></tr>
<tr><td>শ্রেণিব্যাপ্তি</td><td class="l">যে সীমার মধ্যে উপাত্ত গোনা হয়</td><td>{cls(31, 10)}</td></tr>
<tr><td>নিম্নসীমা ও উচ্চসীমা</td><td class="l">শ্রেণির সবচেয়ে ছোট ও বড় মান</td><td>{m("31")} ও {m("40")}</td></tr>
<tr><td>শ্রেণির দৈর্ঘ্য ({m("h")})</td><td class="l">উচ্চসীমা − নিম্নসীমা + 1</td><td>{m("40 − 31 + 1 = 10")}</td></tr>
<tr><td>মধ্যবিন্দু</td><td class="l">{F("নিম্নসীমা + উচ্চসীমা", m("2"))}</td><td>{F(m("31 + 40"), m("2"))} = {m("35.5")}</td></tr>
<tr><td>শ্রেণিসীমানা</td><td class="l">নিম্নসীমা থেকে 0.5 বাদ, উচ্চসীমায় 0.5 যোগ — ফাঁক দূর করে</td><td>{m("30.5 − 40.5")}</td></tr>
<tr><td>গণসংখ্যা</td><td class="l">শ্রেণিতে কয়টি উপাত্ত পড়েছে</td><td>যেমন 4</td></tr>
<tr><td>ক্রমযোজিত গণসংখ্যা</td><td class="l">ঐ শ্রেণি পর্যন্ত সব গণসংখ্যার যোগফল</td><td>আগের মোট + এই শ্রেণির গণসংখ্যা</td></tr></table>''')

H.append('<h2>২. কাঁচা উপাত্ত থেকে গণসংখ্যা নিবেশন সারণি</h2>')
H.append('<p>কোনো শ্রেণির 30 জন শিক্ষার্থীর গণিতে প্রাপ্ত নম্বর:</p>')
H.append('<p style="text-align:center">' + m(', '.join(map(str, RAW))) + '</p>')
H.append(box('ধাপ ১ — পরিসর', f'পরিসর = (সর্বোচ্চ মান − সর্বনিম্ন মান) + 1 = {m("(77 − 36) + 1 = 42")}', 'y'))
H.append(box('ধাপ ২ — শ্রেণিসংখ্যা', f'শ্রেণির দৈর্ঘ্য 5 ধরলে শ্রেণিসংখ্যা = {F("পরিসর", "শ্রেণির দৈর্ঘ্য")} = {F(m("42"), m("5"))} = {m("8.4")} ≈ <b>9</b> (সবসময় পরের পূর্ণসংখ্যা নিতে হয়)', 'y'))
tally = lambda v: ('<s>||||</s> ' * (v // 5) + '|' * (v % 5)).strip()
rows = ''.join(f'<tr><td>{cls(l, 5)}</td><td class="tally">{tally(v)}</td><td>{m(str(v))}</td></tr>' for l, v in zip(LO2, F2))
H.append(box('ধাপ ৩ — ট্যালি চিহ্ন দিয়ে গণনা', f'<table class="t"><tr><th>শ্রেণিব্যাপ্তি</th><th>ট্যালি</th><th>গণসংখ্যা</th></tr>{rows}<tr><td><b>মোট</b></td><td></td><td><b>{m("30")}</b></td></tr></table>'
             '<p style="font-size:11pt">প্রতি চারটি দাগের পর পঞ্চমটি আড়াআড়ি টেনে 5 এর গুচ্ছ বানানো হয়। শেষে গণসংখ্যার যোগফল মোট উপাত্তের সমান কি না মিলিয়ে নাও।</p>', 'y'))

H.append('<h2>৩. কেন্দ্রীয় প্রবণতার সূত্র</h2>')
H.append(fm(f'অশ্রেণিকৃত উপাত্তের গড় {m("x̄")} = {F("উপাত্তগুলোর যোগফল", "উপাত্তের সংখ্যা")}', 'মধ্যক: ছোট থেকে বড় সাজিয়ে মাঝের মান (n জোড় হলে মাঝের দুটির গড়); প্রচুরক: সবচেয়ে বেশিবার আসা মান'))
H.append(fm(f'গড় (সংক্ষিপ্ত পদ্ধতি): {m("x̄ = a + ")}{F("Σ" + m("f") + "<sub>" + m("i") + "</sub>" + m("u") + "<sub>" + m("i") + "</sub>", m("n"))} × {m("h")}', f'{m("a")} = আনুমানিক গড় (সাধারণত মাঝের শ্রেণির মধ্যবিন্দু), {m("u")}<sub>{m("i")}</sub> = {F(m("x") + "<sub>" + m("i") + "</sub> − " + m("a"), m("h"))} — ধাপ বিচ্যুতি'))
H.append(fm(f'মধ্যক = {m("L + ")}({F(m("n"), m("2"))} − {m("F")}<sub>{m("c")}</sub>) × {F(m("h"), m("f") + "<sub>" + m("m") + "</sub>")}', f'{m("L")} = মধ্যক শ্রেণির নিম্নসীমানা, {m("F")}<sub>{m("c")}</sub> = মধ্যক শ্রেণির আগের শ্রেণির ক্রমযোজিত গণসংখ্যা, {m("f")}<sub>{m("m")}</sub> = মধ্যক শ্রেণির গণসংখ্যা'))
H.append(fm(f'প্রচুরক = {m("L + ")}{F(m("f") + "<sub>1</sub>", m("f") + "<sub>1</sub> + " + m("f") + "<sub>2</sub>")} × {m("h")}', f'{m("L")} = প্রচুরক শ্রেণির নিম্নসীমানা; {m("f")}<sub>1</sub> = প্রচুরক শ্রেণি − আগের শ্রেণির গণসংখ্যা; {m("f")}<sub>2</sub> = প্রচুরক শ্রেণি − পরের শ্রেণির গণসংখ্যা'))
H.append(box('কোন শ্রেণি কীভাবে চিনবে', f'<ul><li><b>মধ্যক শ্রেণি:</b> {F(m("n"), m("2"))} তম মানটি যে শ্রেণির ক্রমযোজিত গণসংখ্যায় প্রথম পড়ে।</li><li><b>প্রচুরক শ্রেণি:</b> যে শ্রেণির গণসংখ্যা সবচেয়ে বেশি।</li><li>{m("L")} সবসময় <b>সীমানা</b> (যেমন 60.5), সীমা (61) নয়।</li></ul>', 'o'))

st = A
H.append('<h2>৪. একটি নিবেশন থেকে সবকিছু (পূর্ণ উদাহরণ)</h2>')
H.append(f'<p>কোনো পরীক্ষায় 50 জন শিক্ষার্থীর প্রাপ্ত নম্বরের গণসংখ্যা নিবেশন নিচে দেওয়া হলো। এ থেকে ক্রমযোজিত গণসংখ্যা, গড়, মধ্যক, প্রচুরক এবং তিনটি লেখচিত্র তৈরি করি।</p>')
H.append(ftable(LO1, 10, F1, ('cls', 'mid', 'f', 'cf', 'u', 'fu')))
H.append(sv('ক. সংক্ষিপ্ত পদ্ধতিতে গড়', M, 'উপরের নিবেশনের গড় নির্ণয় কর।',
            [f'আনুমানিক গড় {m("a = 65.5")} (মাঝের শ্রেণির মধ্যবিন্দু), {m("h = 10")}, {m("n = 50")}', f'সারণি থেকে Σ{m("f")}<sub>{m("i")}</sub>{m("u")}<sub>{m("i")}</sub> = {m("−12 − 12 − 10 + 0 + 8 + 12 + 12 = −2")}',
             f'{m("x̄ = 65.5 + ")}{F(m("−2"), m("50"))} × {m("10 = 65.5 − 0.4 = 65.1")}'], m('65.1')))
H.append(sv('খ. মধ্যক', M, 'উপরের নিবেশনের মধ্যক নির্ণয় কর।',
            [f'{F(m("n"), m("2"))} = {m("25")}; ক্রমযোজিত গণসংখ্যা {m("4, 10, 20, 32, …")} — 25 তম মান {cls(61, 10)} শ্রেণিতে', f'{m("L = 60.5")}, {m("F")}<sub>{m("c")}</sub> = 20, {m("f")}<sub>{m("m")}</sub> = 12, {m("h = 10")}',
             f'মধ্যক = {m("60.5 + (25 − 20) × ")}{F(m("10"), m("12"))} = {m("60.5 + 4.17 = 64.67")} (প্রায়)'], f'{m("64.67")} (প্রায়)'))
H.append(sv('গ. প্রচুরক', M, 'উপরের নিবেশনের প্রচুরক নির্ণয় কর।',
            [f'সর্বোচ্চ গণসংখ্যা 12 ⇒ প্রচুরক শ্রেণি {cls(61, 10)}, {m("L = 60.5")}', f'{m("f")}<sub>1</sub> = {m("12 − 10 = 2")}, {m("f")}<sub>2</sub> = {m("12 − 8 = 4")}',
             f'প্রচুরক = {m("60.5 + ")}{F(m("2"), m("2 + 4"))} × {m("10 = 60.5 + 3.33 = 63.83")} (প্রায়)'], f'{m("63.83")} (প্রায়)'))

H.append('<h2>৫. লেখচিত্র</h2>')
H.append('<div class="row2"><div>' + box('আয়তলেখ ও গণসংখ্যা বহুভুজ', '<ol><li>x-অক্ষে শ্রেণিসীমানা, y-অক্ষে গণসংখ্যা নাও।</li><li>প্রতিটি শ্রেণির জন্য শ্রেণিসীমানাকে ভূমি ও গণসংখ্যাকে উচ্চতা ধরে আয়ত আঁকো — এটিই <b>আয়তলেখ</b>।</li><li>প্রতিটি আয়তের উপরের বাহুর মধ্যবিন্দু যোগ করো। দুই প্রান্তে শূন্য গণসংখ্যার একটি করে কাল্পনিক শ্রেণির মধ্যবিন্দু x-অক্ষে নিয়ে যুক্ত করলে <b>গণসংখ্যা বহুভুজ</b> হয়।</li></ol>', 'g') + '</div><div style="flex:0 0 335px">' + hist_poly(LO1, 10, F1) + '</div></div>')
H.append('<div class="row2"><div>' + box('অজিভ রেখা', f'<ol><li>x-অক্ষে শ্রেণির <b>উচ্চসীমানা</b>, y-অক্ষে <b>ক্রমযোজিত গণসংখ্যা</b> নাও।</li><li>প্রথম শ্রেণির নিম্নসীমানায় ক্রমযোজিত গণসংখ্যা 0 ধরে শুরু করো।</li><li>বিন্দুগুলো সাবলীলভাবে যুক্ত করো — রেখাটি সবসময় ঊর্ধ্বমুখী।</li><li>y-অক্ষে {F(m("n"), m("2"))} থেকে আনুভূমিক রেখা টেনে অজিভ ছেদ করা বিন্দু থেকে x-অক্ষে লম্ব টানলে আনুমানিক মধ্যক পাওয়া যায়।</li></ol>', 'g') + '</div><div style="flex:0 0 335px">' + ogive(LO1, 10, F1) + '</div></div>')
H.append(box('স্কেল নির্বাচন', 'লেখচিত্রের নিচে স্কেল লিখে দিতে হয়, যেমন: x-অক্ষে ছোট বর্গের 2 ঘর = 10 নম্বর, y-অক্ষে ছোট বর্গের 1 ঘর = 1 জন। শুরুর ফাঁকা অংশে ভাঙা দাগ (⌇) দিয়ে বোঝানো হয় যে অক্ষ শূন্য থেকে শুরু হয়নি।', 'o'))

H.append('<h2>৬. কাঁচা উপাত্তের সারণি থেকে গড়, মধ্যক, প্রচুরক</h2>')
H.append(f'<p>অনুচ্ছেদ ২ এর নিবেশন ({m("h = 5")}, {m("n = 30")}):</p>')
H.append(ftable(LO2, 5, F2, ('cls', 'mid', 'f', 'cf', 'u', 'fu'), extra=5))
H.append(sv('উদাহরণ', M, 'উপরের নিবেশনের গড়, মধ্যক ও প্রচুরক নির্ণয় কর।',
            [f'গড়: {m("a = 63")} ধরে Σ{m("f")}<sub>{m("i")}</sub>{m("u")}<sub>{m("i")}</sub> = {m("−30")} ⇒ {m("x̄ = 63 + ")}{F(m("−30"), m("30"))} × {m("5 = 58")}',
             f'মধ্যক: {F(m("n"), m("2"))} = 15 ⇒ মধ্যক শ্রেণি {cls(56, 5)}, {m("L = 55.5")}, {m("F")}<sub>{m("c")}</sub> = 11, {m("f")}<sub>{m("m")}</sub> = 5 ⇒ {m("55.5 + (15 − 11) × ")}{F(m("5"), m("5"))} = {m("59.5")}',
             f'প্রচুরক: শ্রেণি {cls(61, 5)} (গণসংখ্যা 6), {m("f")}<sub>1</sub> = 1, {m("f")}<sub>2</sub> = 1 ⇒ {m("60.5 + ")}{F(m("1"), m("2"))} × {m("5 = 63")}'],
            f'গড় {m("58")}, মধ্যক {m("59.5")}, প্রচুরক {m("63")}'))

H.append('<h2>৭. সৃজনশীল প্রশ্নের নমুনা (সমাধানসহ)</h2>')
H.append('<p>কোনো এলাকার 50টি পরিবারের মাসিক বিদ্যুৎ বিলের (শত টাকায়) গণসংখ্যা নিবেশন:</p>')
H.append('<table class="t"><tr><th>শ্রেণিব্যাপ্তি</th>' + ''.join(f'<td>{cls(l, 10)}</td>' for l in LO3) + '</tr><tr><th>গণসংখ্যা</th>' + ''.join(f'<td>{m(str(v))}</td>' for v in F3) + '</tr></table>')
H.append(sv('সৃজনশীল', M, 'ক) মধ্যক শ্রেণি নির্ণয় কর। &nbsp; খ) সংক্ষিপ্ত পদ্ধতিতে গড় নির্ণয় কর। &nbsp; গ) প্রচুরক নির্ণয় কর এবং প্রদত্ত উপাত্তের অজিভ রেখা আঁক।',
            [f'ক) ক্রমযোজিত গণসংখ্যা {m("3, 10, 21, 36, 45, 50")}; {F(m("n"), m("2"))} = 25 তম মান {cls(51, 10)} শ্রেণিতে ⇒ মধ্যক শ্রেণি {cls(51, 10)}',
             f'খ) {m("a = 55.5")}, {m("h = 10")}; {m("u")}<sub>{m("i")}</sub> = {m("−3, −2, −1, 0, 1, 2")} ⇒ Σ{m("f")}<sub>{m("i")}</sub>{m("u")}<sub>{m("i")}</sub> = {m("−9 − 14 − 11 + 0 + 9 + 10 = −15")}',
             f'{m("x̄ = 55.5 + ")}{F(m("−15"), m("50"))} × {m("10 = 55.5 − 3 = 52.5")} (শত টাকা)',
             f'গ) প্রচুরক শ্রেণি {cls(51, 10)}, {m("L = 50.5")}, {m("f")}<sub>1</sub> = {m("15 − 11 = 4")}, {m("f")}<sub>2</sub> = {m("15 − 9 = 6")} ⇒ প্রচুরক = {m("50.5 + ")}{F(m("4"), m("10"))} × {m("10 = 54.5")}',
             f'অজিভ: বিন্দু {m("(20.5, 0), (30.5, 3), (40.5, 10), (50.5, 21), (60.5, 36), (70.5, 45), (80.5, 50)")} — নিচের চিত্রের মতো'],
            f'ক) {cls(51, 10)} &nbsp; খ) {m("52.5")} &nbsp; গ) {m("54.5")}'))
H.append('<div style="text-align:center">' + ogive(LO3, 10, F3) + '</div>')

H.append('<h2>৮. বহুনির্বাচনি অনুশীলন</h2>')
def mcq(no, q, ops):
    w2 = max(len(_re.sub('<[^>]+>', '', o)) for o in ops) > 14
    return f'<div class="mcq"><b>{bn(no)}.</b> {q}<div class="op{" w2" if w2 else ""}">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
Q = [(f'{cls(31, 10)} শ্রেণির মধ্যবিন্দু কত?', [m('35'), m('35.5'), m('36'), m('40')]),
     (f'{cls(31, 10)} শ্রেণির দৈর্ঘ্য কত?', [m('9'), m('10'), m('11'), m('40')]),
     ('পরিসর 42 ও শ্রেণির দৈর্ঘ্য 5 হলে শ্রেণিসংখ্যা কত?', [m('8'), m('8.4'), m('9'), m('10')]),
     ('অজিভ রেখা আঁকতে x-অক্ষে কী নেওয়া হয়?', ['মধ্যবিন্দু', 'শ্রেণির উচ্চসীমানা', 'গণসংখ্যা', 'ক্রমযোজিত গণসংখ্যা']),
     ('আয়তলেখের আয়তের উচ্চতা কী নির্দেশ করে?', ['শ্রেণির দৈর্ঘ্য', 'মধ্যবিন্দু', 'গণসংখ্যা', 'ক্রমযোজিত গণসংখ্যা']),
     (f'প্রচুরকের সূত্রে {m("f")}<sub>1</sub> হলো —', ['প্রচুরক শ্রেণি ও আগের শ্রেণির গণসংখ্যার পার্থক্য', 'প্রচুরক শ্রেণি ও পরের শ্রেণির গণসংখ্যার পার্থক্য', 'প্রচুরক শ্রেণির গণসংখ্যা', 'মোট গণসংখ্যা']),
     (f'{m("3, 5, 7, 5, 9")} উপাত্তের প্রচুরক কত?', [m('3'), m('5'), m('7'), m('9')]),
     (f'{m("2, 4, 6, 8, 10")} উপাত্তের গড় কত?', [m('4'), m('5'), m('6'), m('8')]),
     (f'{m("4, 8, 6, 10, 12")} উপাত্তের মধ্যক কত?', [m('6'), m('8'), m('10'), m('12')]),
     (f'{m("n = 50")} হলে মধ্যক শ্রেণি নির্ণয়ে কোন মান খোঁজা হয়?', [m('25'), m('25.5'), m('50'), m('26')])]
for i, (q, o) in enumerate(Q): H.append(mcq(i + 1, q, o))
H.append(box('উত্তরমালা', '<div class="key" style="grid-template-columns:repeat(5,1fr)">' + ''.join(f'<div>{bn(i+1)}. {k}</div>' for i, k in enumerate('খখগখগকখগখক')) + '</div>'))

H.append('<h2>৯. নিজে করো (উত্তরসহ)</h2>')
H.append('<table class="t"><tr><th>শ্রেণিব্যাপ্তি</th>' + ''.join(f'<td>{cls(l, 10)}</td>' for l in [10, 20, 30, 40, 50]) + '</tr><tr><th>গণসংখ্যা</th>' + ''.join(f'<td>{m(str(v))}</td>' for v in [5, 8, 12, 9, 6]) + '</tr></table>')
H.append(box('অনুশীলনী', f'''<ol>
<li>উপরের নিবেশনের গড় সংক্ষিপ্ত পদ্ধতিতে নির্ণয় কর। <i>(উত্তর: 35.25)</i></li>
<li>উপরের নিবেশনের মধ্যক নির্ণয় কর। <i>(উত্তর: 35.33 প্রায়)</i></li>
<li>উপরের নিবেশনের প্রচুরক নির্ণয় কর। <i>(উত্তর: 35.21 প্রায়)</i></li>
<li>{m("12, 15, 11, 18, 15, 20, 14")} উপাত্তের গড়, মধ্যক ও প্রচুরক নির্ণয় কর। <i>(উত্তর: 15, 15, 15)</i></li>
<li>{cls(41, 10)} শ্রেণির মধ্যবিন্দু ও শ্রেণিসীমানা লেখ। <i>(উত্তর: 45.5; 40.5 − 50.5)</i></li>
<li>সর্বনিম্ন মান 23 ও সর্বোচ্চ মান 87 হলে শ্রেণির দৈর্ঘ্য 10 ধরে শ্রেণিসংখ্যা কত? <i>(উত্তর: 7)</i></li></ol>''', 'y'))
assert -(-(87 - 23 + 1) // 10) == 7

H.append('<h2>১০. শেষ মুহূর্তের রিভিশন</h2>')
H.append('<div class="row2"><div>' + box('যে ভুলগুলো এড়াবে', f'<ul><li>{m("L")} হিসেবে সীমা (61) নেওয়া — সঠিক সীমানা (60.5)</li><li>{m("F")}<sub>{m("c")}</sub> হিসেবে মধ্যক শ্রেণির নিজের ক্রমযোজিত গণসংখ্যা নেওয়া — নিতে হবে আগের শ্রেণির</li><li>শ্রেণিসংখ্যা ভগ্নাংশে রাখা — ঊর্ধ্ব পূর্ণসংখ্যা নাও</li><li>{m("u")}<sub>{m("i")}</sub> এর ঋণাত্মক চিহ্ন হারানো</li><li>লেখচিত্রে স্কেল লিখতে ভুলে যাওয়া</li></ul>', 'o') +
         '</div><div>' + box('এক নজরে', f'<ul><li>মধ্যবিন্দু = (নিম্নসীমা + উচ্চসীমা) ÷ 2</li><li>গড় = {m("a + ")}{F("Σ" + m("fu"), m("n"))} × {m("h")}</li><li>মধ্যক = {m("L + ")}({F(m("n"), m("2"))} − {m("F")}<sub>{m("c")}</sub>) × {F(m("h"), m("f") + "<sub>" + m("m") + "</sub>")}</li><li>প্রচুরক = {m("L + ")}{F(m("f") + "<sub>1</sub>", m("f") + "<sub>1</sub> + " + m("f") + "<sub>2</sub>")} × {m("h")}</li><li>আয়তলেখ: সীমানা বনাম গণসংখ্যা; অজিভ: উচ্চসীমানা বনাম ক্রমযোজিত</li></ul>', 'g') + '</div></div>')

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10-17.html'; open(hp, 'w', encoding='utf-8').write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">অংকবাড়ি+ · SSC সাধারণ গণিত · অধ্যায় ১৭: পরিসংখ্যান · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
