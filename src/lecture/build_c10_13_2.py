"""SSC সাধারণ গণিত অধ্যায় ১৩ (সসীম ধারা), অনুশীলনী ১৩.২ (গুণোত্তর ধারা) — লেকচার শীট (শুধু অ্যাপে পড়া, ফ্রী)।
ফন্ট: বাংলা কালপুরুষ (src/vendor/fonts/kalpurush.ttf, OFL), গণিত Latin Modern Roman (সিস্টেম ফন্ট)। প্রতি পাতায় "অংকবাড়ি+" জলছাপ।
চালাও: python3 src/lecture/build_c10_13_2.py → src/lecture/pdf/lecture-c10-13.2.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, re, base64, asyncio
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10-13.2.pdf')
KP = os.path.join(ROOT, 'src/vendor/fonts/kalpurush.ttf')
LOGO = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(ROOT, 'www/logo.png'), 'rb').read()).decode()

# ---------- উত্তর যাচাই ----------
assert 64 * Fr(1, 2) ** 7 == Fr(1, 2) and (3 ** 15 - 3) // 2 == 7174452 and 128 * Fr(1, 2) ** 8 == Fr(1, 2)
assert 2 * (1 - (-2) ** 7) // 3 == 86 and 2 * (2 ** 7 - 1) == 254 and (6 * 7 // 2) ** 2 == 441 and 20 * 21 // 2 == 210
assert sum(k ** 3 for k in range(1, 11)) == 55 ** 2 and 2485 ** 2 == 6175225 and 70 * 71 // 2 == 2485 and (12 * 13 // 2) ** 2 == 6084
assert 12 * (2 ** 7 - 1) == 1524 and 5 * 27 == 135 and 3 * 81 == 243 and 15 + 69 * 5 == 360

def F(n, d): return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'
def m(s):  # গণিত: একক বর্ণকে ইটালিক
    def it(mo):
        w = mo.group(0)
        return w if w in ('log', 'lt', 'gt', 'nbsp') else ''.join(f'<i>{c}</i>' for c in w)
    return '<span class="m">' + re.sub(r'(?<![&A-Za-z])[A-Za-z]+', it, s) + '</span>'
def sup(x): return f'<sup>{x}</sup>'
def box(t, b, c='g'): return f'<div class="box {c}"><div class="bt">{t}</div>{b}</div>'
def eqs(*rows): return '<div class="eqs">' + ''.join(f'<div>{r}</div>' for r in rows) + '</div>'
N = [0]
def fm(eq, note=''):
    N[0] += 1
    return f'<div class="fm"><div class="fn">{N[0]}</div><div class="fb"><div class="eq2">{eq}</div>{f"<div class=fx>{note}</div>" if note else ""}</div></div>'
def sv(head, lv, q, steps, ans):
    return f'''<div class="sv"><div class="svh"><span class="sn">{head}</span><span class="lv {lv[0]}">{lv[1]}</span></div><div class="q">{q}</div>
<div class="st">{"".join(f"<div class=s>{s}</div>" for s in steps)}</div><div class="ans">উত্তর: {ans}</div></div>'''
E = ('e', 'সহজ'); M = ('m', 'মধ্যম'); H_ = ('h', 'কঠিন')
BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
bn = lambda x: str(x).translate(BN)
TH = '∴'

CSS = f'''
@font-face{{font-family:K;src:url('file://{KP}');unicode-range:U+0964-0965,U+0980-09FF,U+200C-200D,U+25CC}}
*{{box-sizing:border-box}}
body{{font-family:K,'Latin Modern Roman',serif;color:#1d241d;font-size:12.6pt;line-height:1.6;margin:0}}
.m{{font-family:'Latin Modern Roman',K,serif;white-space:nowrap}}
.m i{{font-style:italic}}
sup{{font-size:.68em;line-height:0}}
h2{{break-after:avoid;font-weight:700;color:#1e6b3a;font-size:17pt;margin:14px 0 8px;padding:4px 12px;border-left:6px solid #e8a317;background:linear-gradient(90deg,#fff7e0,rgba(255,255,255,0) 70%);border-radius:0 10px 10px 0}}
h3{{break-after:avoid;color:#c0570a;font-size:13.5pt;margin:10px 0 4px}}
p{{margin:4px 0}}
.page{{page-break-after:always}}
.fr{{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.15;margin:0 2px}}
.fr>span:first-child{{border-bottom:1px solid currentColor;padding:0 3px 1px}}
.fr>span:last-child{{padding:1px 3px 0}}
.eqs{{margin:4px 0 4px 18px}}.eqs>div{{margin:3px 0}}
.box{{border-radius:12px;padding:8px 14px;margin:8px 0;break-inside:avoid;background:rgba(238,248,240,.85)}}
.box .bt{{font-weight:700;margin-bottom:3px}}
.box.g{{border:1.5px solid #8cc9a0}}.box.g .bt{{color:#1e6b3a}}
.box.y{{background:rgba(255,250,235,.9);border:1.5px solid #ecc85a}}.box.y .bt{{color:#9a6b00}}
.box.o{{background:rgba(255,243,230,.9);border:1.5px solid #f2b179}}.box.o .bt{{color:#c0570a}}
.fm{{display:flex;gap:10px;border:1.5px solid #ecc85a;background:rgba(255,253,245,.9);border-radius:12px;padding:6px 12px;margin:6px 0;break-inside:avoid}}
.fn{{flex:0 0 26px;height:26px;border-radius:50%;background:#e8a317;color:#fff;font-weight:700;display:grid;place-items:center;font-size:10pt;font-family:'Latin Modern Roman'}}
.fb{{flex:1}}.eq2{{font-size:13pt;color:#1e6b3a}}.fx{{font-size:11pt;color:#444}}
.sv{{border:1.5px solid #cfe5d5;border-radius:12px;padding:8px 14px;margin:9px 0;break-inside:avoid;background:rgba(255,255,255,.88)}}
.svh{{display:flex;justify-content:space-between;align-items:center}}
.sn{{font-weight:700;color:#1e6b3a}}
.lv{{font-size:10pt;font-weight:700;padding:0 10px;border-radius:999px}}
.lv.e{{background:#e3f5e8;color:#1e6b3a}}.lv.m{{background:#fff1d6;color:#9a6b00}}.lv.h{{background:#ffe4d1;color:#c0570a}}
.q{{font-weight:700;margin:2px 0 4px}}
.st .s{{margin:3px 0 3px 10px}}
.ans{{display:inline-block;background:#1e6b3a;color:#fff;border-radius:8px;padding:1px 12px;font-weight:700;margin-top:4px}}
.mcq{{break-inside:avoid;margin:7px 0}}
.mcq .op{{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:0 10px;padding-left:20px}}
.key{{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;text-align:center}}
.key div{{border:1px solid #ecc85a;border-radius:8px;padding:2px;background:#fffaeb}}
ul,ol{{margin:4px 0;padding-left:22px}}li{{margin:2px 0}}
.row2{{display:flex;gap:12px}}.row2>div{{flex:1}}
table.t{{border-collapse:collapse;margin:6px auto;font-size:12pt}}
table.t td,table.t th{{border:1px solid #b9d6c1;padding:4px 12px;text-align:center}}
table.t th{{background:#eef8f0;color:#1e6b3a}}
.wm{{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none;z-index:-1}}
.wm div{{transform:rotate(-35deg);font-size:96pt;font-weight:700;color:rgba(30,107,58,.07);white-space:nowrap;font-family:K}}
.wm div b{{color:rgba(227,38,27,.08)}}
.cover{{height:262mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:radial-gradient(circle at 50% 30%,#fff8e3,#fff 60%);border:3px solid #e8a317;border-radius:22px;position:relative}}
.cover img{{width:170px;height:170px;border-radius:32px;box-shadow:0 8px 24px rgba(160,110,0,.25)}}
.cv1{{margin-top:30px;font-size:20pt;font-weight:700;color:#c0570a}}
.cv2{{font-size:32pt;font-weight:700;color:#1e6b3a;line-height:1.25}}
.cv3{{font-size:14pt;color:#555;margin-top:4px}}
.cvbar{{display:flex;gap:10px;margin-top:28px;flex-wrap:wrap;justify-content:center}}
.cvbar span{{border:1.5px solid #8cc9a0;background:#eef8f0;color:#1e6b3a;border-radius:10px;padding:3px 12px;font-size:11.5pt;font-weight:700}}
.cvf{{position:absolute;bottom:16px;font-size:10pt;color:#888}}
.free{{margin-top:18px;background:#1e6b3a;color:#fff;border-radius:999px;padding:3px 18px;font-weight:700}}
'''

a, r, n = m('a'), m('r'), m('n')
H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC সাধারণ গণিত</div><div class="cv2">অধ্যায় ১৩: সসীম ধারা</div><div class="cv3">অনুশীলনী ১৩.২ · গুণোত্তর ধারা ও বিশেষ ধারার সমষ্টি</div>
<div class="cvbar"><span>সাধারণ পদ ও সমষ্টির সূত্র</span><span>Σn, Σn², Σn³ এর প্রমাণ</span><span>অনুশীলনী ১৩.২ এর সমাধান</span><span>MCQ ও রিভিশন</span></div>
<div class="free">ফ্রী লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

# ---------- ধারণা ----------
H.append('<h2>১. গুণোত্তর ধারা</h2>')
H.append(f'<p>কোনো ধারার যেকোনো পদ ও তার পূর্ববর্তী পদের অনুপাত সর্বদা সমান হলে ধারাটিকে <b>গুণোত্তর ধারা</b> বলে। এই সমান অনুপাতকে <b>সাধারণ অনুপাত</b> ({r}) বলে। যেমন {m("2 + 4 + 8 + 16 + ⋯")} ধারায় {r} = {F(m("4"), m("2"))} = {m("2")}।</p>')
H.append('<h3>১.১ গুণোত্তর ধারার সাধারণ পদ</h3>')
H.append(f'<p>মনে করি, যেকোনো গুণোত্তর ধারার প্রথম পদ {a}, সাধারণ অনুপাত {r}, তাহলে ধারাটির</p>')
H.append(eqs(f'প্রথম পদ = {m("a = ar")}{sup(m("1−1"))}, &nbsp; দ্বিতীয় পদ = {m("ar = ar")}{sup(m("2−1"))}',
              f'তৃতীয় পদ = {m("ar")}{sup(m("2"))} = {m("ar")}{sup(m("3−1"))}, &nbsp; চতুর্থ পদ = {m("ar")}{sup(m("3"))} = {m("ar")}{sup(m("4−1"))}',
              f'{TH} {n} তম পদ = {m("ar")}{sup(m("n−1"))}'))
H.append(f'<p>এই {n} তম পদকেই গুণোত্তর ধারার <b>সাধারণ পদ</b> বলা হয়। কোনো গুণোত্তর ধারার প্রথম পদ {a} ও সাধারণ অনুপাত {r} জানা থাকলে {n} তম পদে পর্যায়ক্রমে {m("r = 1, 2, 3, ⋯")} ইত্যাদি বসিয়ে ধারাটির যেকোনো পদ নির্ণয় করা যায়।</p>')
H.append('<h3>১.২ গুণোত্তর ধারার সমষ্টি নির্ণয়</h3>')
H.append(f'<p>মনে করি, গুণোত্তর ধারার প্রথম পদ {a}, সাধারণ অনুপাত {r} এবং পদ সংখ্যা {n}। যদি {n} সংখ্যক পদের সমষ্টি {m("S")}<sub>{n}</sub> হয়, তাহলে</p>')
H.append(eqs(f'{m("S")}<sub>{n}</sub> = {m("a + ar + ar")}{sup(m("2"))} + ⋯ + {m("ar")}{sup(m("n−1"))} ⋯ (1)',
              f'{m("r")} · {m("S")}<sub>{n}</sub> = {m("ar + ar")}{sup(m("2"))} + ⋯ + {m("ar")}{sup(m("n−1"))} + {m("ar")}{sup(n)} ⋯ (2) &nbsp;[(1) কে {r} দ্বারা গুণ করে]',
              f'বিয়োগ করে, {m("S")}<sub>{n}</sub> − {m("rS")}<sub>{n}</sub> = {m("a − ar")}{sup(n)} &nbsp; বা, {m("S")}<sub>{n}</sub>(1 − {r}) = {m("a")}(1 − {m("r")}{sup(n)})',
              f'{TH} {m("S")}<sub>{n}</sub> = {F(m("a(1 − r") + sup(n) + m(")"), m("1 − r"))}, যখন {m("r &lt; 1")}; &nbsp; একইভাবে {m("S")}<sub>{n}</sub> = {F(m("a(r") + sup(n) + m(" − 1)"), m("r − 1"))}, যখন {m("r &gt; 1")}'))
H.append(box('লক্ষণীয়', f'সাধারণ অনুপাত {m("r = 1")} হলে প্রত্যেক পদ = {a} এবং ধারাটি সমান্তর হয়। সুতরাং এক্ষেত্রে {m("S")}<sub>{n}</sub> = {m("a + a + a + ⋯")} {n} পদ পর্যন্ত = {m("an")}', 'y'))

H.append('<h2>২. ধারার বিভিন্ন সূত্র</h2>')
H.append(f'<h3>২.১ প্রথম {n} সংখ্যক স্বাভাবিক সংখ্যার বর্গের সমষ্টি</h3>')
H.append(f'<p>মনে করি, {m("S")}<sub>{n}</sub> = {m("1")}{sup("2")} + {m("2")}{sup("2")} + {m("3")}{sup("2")} + ⋯ + {m("n")}{sup("2")}। আমরা জানি, {m("r")}{sup("3")} − {m("(r − 1)")}{sup("3")} = {m("3r")}{sup("2")} − {m("3r + 1")}</p>')
H.append(f'<p>উপরের অভেদটিতে {m("r = 1, 2, 3, ⋯, n")} পর্যায়ক্রমে বসিয়ে যোগ করে পাই,</p>')
H.append(eqs(f'{m("n")}{sup("3")} − {m("0")}{sup("3")} = 3(1{sup("2")} + 2{sup("2")} + ⋯ + {m("n")}{sup("2")}) − 3(1 + 2 + ⋯ + {n}) + (1 + 1 + ⋯ + 1)',
              f'বা, {m("n")}{sup("3")} = {m("3S")}<sub>{n}</sub> − {F(m("3n(n + 1)"), m("2"))} + {n} &nbsp; [∵ {m("1 + 2 + ⋯ + n")} = {F(m("n(n + 1)"), m("2"))}]',
              f'বা, {m("3S")}<sub>{n}</sub> = {F(m("2n") + sup("3") + m(" + 3n") + sup("2") + m(" + n"), m("2"))} = {F(m("n(2n") + sup("2") + m(" + 3n + 1)"), m("2"))} = {F(m("n(n + 1)(2n + 1)"), m("2"))}',
              f'{TH} {m("S")}<sub>{n}</sub> = {F(m("n(n + 1)(2n + 1)"), m("6"))}'))
H.append(f'<h3>২.২ প্রথম {n} সংখ্যক স্বাভাবিক সংখ্যার ঘনের সমষ্টি</h3>')
H.append(f'<p>আমরা জানি, {m("(r + 1)")}{sup("2")} − {m("(r − 1)")}{sup("2")} = {m("4r")}; উভয়পক্ষকে {m("r")}{sup("2")} দ্বারা গুণ করে {m("(r + 1)")}{sup("2")}{m("r")}{sup("2")} − {m("r")}{sup("2")}{m("(r − 1)")}{sup("2")} = {m("4r")}{sup("3")}। {m("r = 1, 2, ⋯, n")} বসিয়ে যোগ করে পাই,</p>')
H.append(eqs(f'{m("(n + 1)")}{sup("2")} · {m("n")}{sup("2")} − 1{sup("2")} · 0{sup("2")} = 4(1{sup("3")} + 2{sup("3")} + ⋯ + {m("n")}{sup("3")}) = {m("4S")}<sub>{n}</sub>',
              f'{TH} {m("S")}<sub>{n}</sub> = {F(m("n") + sup("2") + m("(n + 1)") + sup("2"), m("4"))} = {{{F(m("n(n + 1)"), m("2"))}}}{sup("2")}'))
H.append('<h2>৩. প্রয়োজনীয় সূত্র (এক নজরে)</h2>')
H.append(fm(f'{n} তম পদ = {m("ar")}{sup(m("n−1"))}', 'সাধারণ অনুপাত r = (যেকোনো পদ) ÷ (তার আগের পদ)'))
H.append(fm(f'{m("S")}<sub>{n}</sub> = {F(m("a(1 − r") + sup(n) + m(")"), m("1 − r"))} ({m("r &lt; 1")}) &nbsp;&nbsp; {m("S")}<sub>{n}</sub> = {F(m("a(r") + sup(n) + m(" − 1)"), m("r − 1"))} ({m("r &gt; 1")})', 'r ঋণাত্মক হলে প্রথম সূত্রটি সুবিধাজনক'))
H.append(fm(f'{m("1 + 2 + 3 + ⋯ + n")} = {F(m("n(n + 1)"), m("2"))}'))
H.append(fm(f'{m("1")}{sup("2")} + {m("2")}{sup("2")} + ⋯ + {m("n")}{sup("2")} = {F(m("n(n + 1)(2n + 1)"), m("6"))}'))
H.append(fm(f'{m("1")}{sup("3")} + {m("2")}{sup("3")} + ⋯ + {m("n")}{sup("3")} = {{{F(m("n(n + 1)"), m("2"))}}}{sup("2")}', 'ঘনের সমষ্টি = (স্বাভাবিক সংখ্যার সমষ্টি)²'))
H.append(fm(f'{m("a, b, c")} গুণোত্তর ধারার ক্রমিক পদ হলে {m("b")}{sup("2")} = {m("ac")}', 'মাঝের পদ = দুই পাশের পদের গুণফলের বর্গমূল'))

# ---------- পাঠ্যবইয়ের উদাহরণ ----------
H.append('<div class="page"></div><h2>৪. পাঠ্যবইয়ের উদাহরণ</h2>')
H.append(sv('উদাহরণ ৭', E, f'{m("2 + 4 + 8 + 16 + ⋯")} ধারাটির 10 তম পদ কত?',
            [f'প্রথম পদ {m("a = 2")}, সাধারণ অনুপাত {m("r")} = {F(m("4"), m("2"))} = {m("2")} ⇒ গুণোত্তর ধারা',
             f'{TH} 10 তম পদ = {m("2 × 2")}{sup(m("10−1"))} = {m("2 × 2")}{sup("9")} = {m("1024")}'], m('1024')))
H.append(sv('উদাহরণ ৮', E, f'{m("128 + 64 + 32 + ⋯")} ধারাটির সাধারণ পদ কত?',
            [f'{m("a = 128")}, {m("r")} = {F(m("64"), m("128"))} = {F(m("1"), m("2"))}',
             f'সাধারণ পদ = {m("128 × ")}({F(m("1"), m("2"))}){sup(m("n−1"))} = {F(m("2") + sup("7"), m("2") + sup(m("n−1")))} = {F(m("1"), m("2") + sup(m("n−8")))}'], F(m("1"), m("2") + sup(m("n−8")))))
H.append(sv('উদাহরণ ৯', M, 'একটি গুণোত্তর ধারার প্রথম ও দ্বিতীয় পদ যথাক্রমে 27 এবং 9 হলে, ধারাটির পঞ্চম পদ এবং দশম পদ নির্ণয় করো।',
            [f'{m("a = 27")}, {m("r")} = {F(m("9"), m("27"))} = {F(m("1"), m("3"))}',
             f'পঞ্চম পদ = {m("27 × ")}({F(m("1"), m("3"))}){sup("4")} = {F(m("27"), m("81"))} = {F(m("1"), m("3"))}',
             f'দশম পদ = {m("27 × ")}({F(m("1"), m("3"))}){sup("9")} = {F(m("3") + sup("3"), m("3") + sup("9"))} = {F(m("1"), m("3") + sup("6"))} = {F(m("1"), m("729"))}'],
            f'{F(m("1"), m("3"))} ও {F(m("1"), m("729"))}'))
H.append(sv('উদাহরণ ১০', M, f'{m("12 + 24 + 48 + ⋯ + 768")} ধারাটির সমষ্টি কত?',
            [f'{m("a = 12")}, {m("r = 2")}; শেষ পদ {m("12 × 2")}{sup(m("n−1"))} = {m("768")} ⇒ {m("2")}{sup(m("n−1"))} = {m("64 = 2")}{sup("6")} ⇒ {m("n = 7")}',
             f'সমষ্টি = {F(m("12(2") + sup("7") + m(" − 1)"), m("2 − 1"))} = {m("12 × 127")} = {m("1524")}'], m('1524')))
H.append(sv('কাজ (পাঠ্যবই)', M, 'একজন ব্যক্তিকে ১লা এপ্রিল থেকে এক মাসের জন্য নিয়োগ করা হলো। প্রথম দিন এক পয়সা, দ্বিতীয় দিন দুই পয়সা, তৃতীয় দিন চার পয়সা — এই নিয়মে সাপ্তাহিক ছুটির দিনসহ এক মাস পর তিনি কত টাকা পাবেন?',
            [f'এপ্রিল মাস = 30 দিন; {m("a = 1")} পয়সা, {m("r = 2")}, {m("n = 30")}',
             f'মোট = {F(m("1(2") + sup("30") + m(" − 1)"), m("2 − 1"))} = {m("1073741823")} পয়সা = {m("10737418.23")} টাকা'], f'{m("10737418.23")} টাকা'))

# ---------- অনুশীলনী ----------
H.append('<h2>৫. অনুশীলনী ১৩.২ এর সমাধান</h2>')
H.append(sv('প্রশ্ন ১', E, f'{m("a, b, c")} ও {m("d")} সমান্তর ধারার চারটি ক্রমিক পদ হলে নিচের কোনটি সঠিক? &nbsp; ক) {m("b")} = {F(m("c + d"), m("2"))} &nbsp; খ) {m("a")} = {F(m("b + c"), m("2"))} &nbsp; গ) {m("c")} = {F(m("b + d"), m("2"))} &nbsp; ঘ) {m("d")} = {F(m("a + c"), m("2"))}',
            [f'সমান্তর ধারায় মাঝের পদ দুই পাশের পদের গড়: {m("c − b = d − c")} ⇒ {m("2c = b + d")}'], f'গ) {m("c")} = {F(m("b + d"), m("2"))}'))
H.append(sv('প্রশ্ন ২', E, f'{m("64 + 32 + 16 + 8 + ⋯")} ধারাটির অষ্টম পদ নির্ণয় করো।',
            [f'{m("a = 64")}, {m("r")} = {F(m("32"), m("64"))} = {F(m("1"), m("2"))}',
             f'অষ্টম পদ = {m("64 × ")}({F(m("1"), m("2"))}){sup("7")} = {F(m("64"), m("128"))} = {F(m("1"), m("2"))}'], F(m("1"), m("2"))))
H.append(sv('প্রশ্ন ৩', E, f'{m("3 + 9 + 27 + ⋯")} ধারাটির প্রথম চৌদ্দটি পদের সমষ্টি নির্ণয় করো।',
            [f'{m("a = 3")}, {m("r = 3 &gt; 1")}, {m("n = 14")}',
             f'{m("S")}<sub>14</sub> = {F(m("3(3") + sup("14") + m(" − 1)"), m("3 − 1"))} = {F(m("3(4782969 − 1)"), m("2"))} = {F(m("14348904"), m("2"))} = {m("7174452")}'], m('7174452')))
H.append(sv('প্রশ্ন ৪', E, f'{m("128 + 64 + 32 + ⋯")} ধারাটির কোন পদ {F(m("1"), m("2"))}?',
            [f'{m("a = 128 = 2")}{sup("7")}, {m("r")} = {F(m("1"), m("2"))}; ধরি {n} তম পদ = {F(m("1"), m("2"))}',
             f'{m("2")}{sup("7")} × {F(m("1"), m("2") + sup(m("n−1")))} = {F(m("1"), m("2"))} ⇒ {m("2")}{sup(m("8−n"))} = {m("2")}{sup(m("−1"))} ⇒ {m("8 − n = −1")} ⇒ {m("n = 9")}'], 'নবম পদ'))
H.append(sv('প্রশ্ন ৫', M, f'একটি গুণোত্তর ধারার পঞ্চম পদ {F(m("2√3"), m("9"))} এবং দশম পদ {F(m("8√2"), m("81"))} হলে, ধারাটির তৃতীয় পদ কত?',
            [f'{m("ar")}{sup("4")} = {F(m("2√3"), m("9"))} ⋯ (1), &nbsp; {m("ar")}{sup("9")} = {F(m("8√2"), m("81"))} ⋯ (2)',
             f'(2) ÷ (1): {m("r")}{sup("5")} = {F(m("8√2"), m("81"))} × {F(m("9"), m("2√3"))} = {F(m("4√2"), m("9√3"))} = ({F(m("2"), m("3"))}){sup("2")} · {F(m("√2"), m("√3"))} = ({F(m("√2"), m("√3"))}){sup("5")} ⇒ {m("r")} = {F(m("√2"), m("√3"))}',
             f'তৃতীয় পদ = {m("ar")}{sup("2")} = {F(m("ar") + sup("4"), m("r") + sup("2"))} = {F(m("2√3"), m("9"))} ÷ {F(m("2"), m("3"))} = {F(m("2√3"), m("9"))} × {F(m("3"), m("2"))} = {F(m("√3"), m("3"))} = {F(m("1"), m("√3"))}'], F(m("1"), m("√3"))))
H.append(sv('প্রশ্ন ৬', M, f'{F(m("1"), m("√2"))} − 1 + √2 − ⋯ ধারাটির কোন পদ {m("8√2")}?',
            [f'{m("a")} = {F(m("1"), m("√2"))}, {m("r")} = {m("−1")} ÷ {F(m("1"), m("√2"))} = {m("−√2")}',
             f'{n} তম পদ = {F(m("1"), m("√2"))}{m("(−√2)")}{sup(m("n−1"))} = {m("8√2")} ⇒ {m("(−√2)")}{sup(m("n−1"))} = {m("16 = (√2)")}{sup("8")} = {m("(−√2)")}{sup("8")}',
             f'{m("n − 1 = 8")} ⇒ {m("n = 9")}'], 'নবম পদ'))
H.append(sv('প্রশ্ন ৭', E, f'{m("5 + x + y + 135")} গুণোত্তর ধারাভুক্ত হলে, {m("x")} এবং {m("y")} এর মান নির্ণয় করো।',
            [f'{m("a = 5")}, চতুর্থ পদ {m("5r")}{sup("3")} = {m("135")} ⇒ {m("r")}{sup("3")} = {m("27")} ⇒ {m("r = 3")}',
             f'{m("x = 5 × 3 = 15")}, &nbsp; {m("y = 15 × 3 = 45")}'], f'{m("x = 15, y = 45")}'))
H.append(sv('প্রশ্ন ৮', M, f'{m("3 + x + y + z + 243")} গুণোত্তর ধারাভুক্ত হলে, {m("x, y")} এবং {m("z")} এর মান নির্ণয় করো।',
            [f'পঞ্চম পদ {m("3r")}{sup("4")} = {m("243")} ⇒ {m("r")}{sup("4")} = {m("81")} ⇒ {m("r = ±3")}',
             f'{m("r = 3")} হলে {m("x = 9, y = 27, z = 81")}; &nbsp; {m("r = −3")} হলে {m("x = −9, y = 27, z = −81")}'],
            f'{m("x = 9, y = 27, z = 81")} অথবা {m("x = −9, y = 27, z = −81")}'))
H.append(sv('প্রশ্ন ৯', E, f'{m("2 − 4 + 8 − 16 + ⋯")} ধারাটির প্রথম সাতটি পদের সমষ্টি কত?',
            [f'{m("a = 2")}, {m("r = −2 &lt; 1")}, {m("n = 7")}',
             f'{m("S")}<sub>7</sub> = {F(m("2{1 − (−2)") + sup("7") + m("}"), m("1 − (−2)"))} = {F(m("2(1 + 128)"), m("3"))} = {F(m("258"), m("3"))} = {m("86")}'], m('86')))
H.append(sv('প্রশ্ন ১০', M, f'{m("1 − 1 + 1 − 1 + ⋯")} ধারাটির {m("(2n + 1)")} সংখ্যক পদের সমষ্টি নির্ণয় করো।',
            [f'{m("a = 1")}, {m("r = −1")}; {m("S")} = {F(m("1{1 − (−1)") + sup(m("2n+1")) + m("}"), m("1 − (−1)"))} = {F(m("1 + 1"), m("2"))} = {m("1")} &nbsp; [∵ বিজোড় ঘাত: {m("(−1)")}{sup(m("2n+1"))} = −1]'], m('1')))
H.append(sv('প্রশ্ন ১১', E, f'{m("log2 + log4 + log8 + ⋯")} ধারাটির প্রথম দশটি পদের সমষ্টি কত?',
            [f'ধারাটি = {m("log2 + 2log2 + 3log2 + ⋯")} (সমান্তর, সাধারণ অন্তর {m("log2")})',
             f'সমষ্টি = {m("log2(1 + 2 + ⋯ + 10)")} = {F(m("10 × 11"), m("2"))}{m("log2")} = {m("55log2")}'], m('55 log2')))
H.append(sv('প্রশ্ন ১২', E, f'{m("2 + 4 + 8 + 16 + ⋯")} ধারাটির {n} সংখ্যক পদের সমষ্টি 254 হলে, {n} এর মান কত?',
            [f'{F(m("2(2") + sup(n) + m(" − 1)"), m("2 − 1"))} = {m("254")} ⇒ {m("2")}{sup(n)} − 1 = {m("127")} ⇒ {m("2")}{sup(n)} = {m("128 = 2")}{sup("7")} ⇒ {m("n = 7")}'], m('n = 7')))
H.append(sv('প্রশ্ন ১৩', E, f'{m("2 − 2 + 2 − 2 + ⋯")} ধারাটির {m("(2n + 2)")} সংখ্যক পদের সমষ্টি কত?',
            [f'{m("a = 2, r = −1")}; {m("S")} = {F(m("2{1 − (−1)") + sup(m("2n+2")) + m("}"), m("1 + 1"))} = {F(m("2(1 − 1)"), m("2"))} = {m("0")} &nbsp; [জোড় ঘাত ⇒ {m("(−1)")}{sup(m("2n+2"))} = 1]'], m('0')))
H.append(sv('প্রশ্ন ১৪', M, f'প্রথম {n} সংখ্যক স্বাভাবিক সংখ্যার ঘনের সমষ্টি 441 হলে, {n} এর মান নির্ণয় করো এবং ঐ সংখ্যাগুলোর সমষ্টি নির্ণয় করো।',
            [f'{{{F(m("n(n + 1)"), m("2"))}}}{sup("2")} = {m("441 = 21")}{sup("2")} ⇒ {F(m("n(n + 1)"), m("2"))} = {m("21")} ⇒ {m("n")}{sup("2")} + {m("n − 42 = 0")} ⇒ {m("(n + 7)(n − 6) = 0")}',
             f'{m("n")} স্বাভাবিক সংখ্যা ⇒ {m("n = 6")}; সংখ্যাগুলোর সমষ্টি = {F(m("6 × 7"), m("2"))} = {m("21")}'], f'{m("n = 6")}, সমষ্টি {m("21")}'))
H.append(sv('প্রশ্ন ১৫', E, f'দেখাও যে, {m("1")}{sup("3")} + {m("2")}{sup("3")} + {m("3")}{sup("3")} + ⋯ + {m("10")}{sup("3")} = {m("(1 + 2 + 3 + ⋯ + 10)")}{sup("2")}',
            [f'বামপক্ষ = {{{F(m("10 × 11"), m("2"))}}}{sup("2")} = {m("55")}{sup("2")} = {m("3025")}',
             f'ডানপক্ষ = {{{F(m("10 × 11"), m("2"))}}}{sup("2")} = {m("55")}{sup("2")} = {m("3025")} ⇒ বামপক্ষ = ডানপক্ষ'], 'দেখানো হলো'))
H.append(sv('প্রশ্ন ১৬', M, f'{F(m("1") + sup("3") + m(" + 2") + sup("3") + m(" + 3") + sup("3") + m(" + ⋯ + n") + sup("3"), m("1 + 2 + 3 + ⋯ + n"))} = 210 হলে, {n} এর মান কত?',
            [f'{F("{" + F(m("n(n + 1)"), m("2")) + "}" + sup("2"), F(m("n(n + 1)"), m("2")))} = {F(m("n(n + 1)"), m("2"))} = {m("210")}',
             f'{m("n")}{sup("2")} + {m("n − 420 = 0")} ⇒ {m("(n + 21)(n − 20) = 0")} ⇒ {m("n = 20")} ({m("n ≠ −21")})'], m('n = 20')))
H.append(sv('প্রশ্ন ১৭ (সৃজনশীল)', H_, 'দুপুর 1টা 15 মিনিটে 1 জন এস.এস.সি পরীক্ষার ফলাফল জানতে পারল। 1টা 20 মিনিটে জানল 8 জন, 1টা 25 মিনিটে জানল 27 জন। এভাবে ফলাফল ছড়িয়ে পড়ল। ক) উদ্দীপকের আলোকে প্যাটার্ন দুইটি লিখ। খ) ঠিক 2টা 10 মিনিটে কত জন এবং 2টা 10 মিনিট পর্যন্ত মোট কত জন ফলাফল জানতে পারবে? গ) কয়টার সময় 6175225 জন ফলাফল জানতে পারবে?',
            [f'ক) সময়: 1টা 15 মি., 1টা 20 মি., 1টা 25 মি., ⋯ (প্রতি 5 মিনিট পরপর); জনসংখ্যা: {m("1")}{sup("3")}, {m("2")}{sup("3")}, {m("3")}{sup("3")}, ⋯ অর্থাৎ {m("k")} তম বারে {m("k")}{sup("3")} জন',
             f'খ) 1টা 15 থেকে 2টা 10 = 55 মিনিট ⇒ {m("k")} = {F(m("55"), m("5"))} + 1 = {m("12")} তম বার ⇒ ঠিক 2টা 10 মিনিটে {m("12")}{sup("3")} = {m("1728")} জন',
             f'মোট = {m("1")}{sup("3")} + ⋯ + {m("12")}{sup("3")} = {{{F(m("12 × 13"), m("2"))}}}{sup("2")} = {m("78")}{sup("2")} = {m("6084")} জন',
             f'গ) {{{F(m("n(n + 1)"), m("2"))}}}{sup("2")} = {m("6175225 = 2485")}{sup("2")} ⇒ {m("n(n + 1) = 4970 = 70 × 71")} ⇒ {m("n = 70")}',
             f'70 তম বার = 1টা 15 মি. + {m("69 × 5")} মি. = 1টা 15 মি. + 5 ঘণ্টা 45 মি. = সন্ধ্যা 7টা'],
            f'খ) {m("1728")} জন, মোট {m("6084")} জন; গ) সন্ধ্যা 7টায়'))

# ---------- MCQ ----------
H.append('<h2>৬. বহুনির্বাচনি প্রশ্ন (নমুনা প্রশ্ন)</h2>')
def mcq(no, q, ops): return f'<div class="mcq"><b>{bn(no)}.</b> {q}<div class="op">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
H.append(mcq(1, f'{m("5, 8, 11, ⋯, 99")} অনুক্রমটির সাধারণ পদ কোনটি?', [m('2n + 1'), m('3n − 1'), m('3n + 1'), m('3n + 2')]))
H.append(mcq(2, f'{m("3 + 8 + 13 + ⋯ + 73")} ধারাটি — (i) একটি সসীম ধারা (ii) একটি সমান্তর ধারা (iii) এর 11 তম পদ 53; নিচের কোনটি সঠিক?', ['i ও ii', 'i ও iii', 'ii ও iii', 'i, ii ও iii']))
H.append(f'<p>নিচের ধারাটির ভিত্তিতে ৩ ও ৪ নং প্রশ্নের উত্তর দাও: {m("log2 + log4 + log8 + ⋯")}</p>')
H.append(mcq(3, 'ধারাটির সাধারণ অন্তর কোনটি?', [m('2'), m('4'), m('log2'), m('2log2')]))
H.append(mcq(4, 'ধারাটির সপ্তম পদ কোনটি?', [m('log32'), m('log64'), m('log128'), m('log256')]))
H.append(box('উত্তরমালা ও ব্যাখ্যা', '<div class="key"><div>১. ঘ</div><div>২. ঘ</div><div>৩. গ</div><div>৪. গ</div></div>' +
             f'<ul><li>১: {m("a = 5, d = 3")} ⇒ {n} তম পদ = {m("5 + (n − 1)3 = 3n + 2")}</li><li>২: 11 তম পদ = {m("3 + 10 × 5 = 53")} ⇒ তিনটিই সঠিক</li><li>৩: {m("log4 − log2 = log2")}; ৪: সপ্তম পদ = {m("7log2 = log2")}{sup("7")} = {m("log128")}</li></ul>'))

H.append('<h2>৭. সাধারণ ভুল ও শেষ মুহূর্তের রিভিশন</h2>')
H.append('<div class="row2"><div>' + box('যে ভুলগুলো হয়', f'<ul><li>{n} তম পদে {m("ar")}{sup(n)} লেখা — সঠিক {m("ar")}{sup(m("n−1"))}</li><li>{m("r")} ঋণাত্মক হলে চিহ্ন হারিয়ে ফেলা; {m("(−2)")}{sup("7")} = {m("−128")}</li><li>{m("r = 1")} হলে সমষ্টির সূত্র প্রয়োগ — তখন {m("S = na")}</li><li>{m("r")}{sup("4")} = 81 থেকে শুধু {m("r = 3")} নেওয়া — {m("r = ±3")}</li><li>log ধারাকে গুণোত্তর ভাবা — এটি সমান্তর</li></ul>', 'o') +
         '</div><div>' + box('এক নজরে', f'<ul><li>{m("r")} = পরের পদ ÷ আগের পদ</li><li>{m("(−1)")}{sup("জোড়")} = 1, {m("(−1)")}{sup("বিজোড়")} = −1</li><li>{m("a, b, c")} গুণোত্তর ⇒ {m("b")}{sup("2")} = {m("ac")}</li><li>ঘনের সমষ্টি পূর্ণবর্গ সংখ্যা: 1, 9, 36, 100, 225, 441, ⋯</li><li>{m("2")}{sup("10")} = 1024, {m("3")}{sup("5")} = 243</li></ul>', 'g') + '</div></div>')
H.append(box('নিজে করো (Self Test)', f'<ol><li>{m("1 + 3 + 9 + ⋯")} ধারার প্রথম 8 পদের সমষ্টি কত? <i>(উত্তর: 3280)</i></li><li>একটি গুণোত্তর ধারার তৃতীয় পদ 12 ও ষষ্ঠ পদ 96 হলে প্রথম পদ কত? <i>(উত্তর: 3)</i></li><li>{m("1")}{sup("2")} + {m("2")}{sup("2")} + ⋯ + {m("10")}{sup("2")} = কত? <i>(উত্তর: 385)</i></li><li>{m("4, x, 36")} গুণোত্তর হলে {m("x")} = ? <i>(উত্তর: ±12)</i></li></ol>', 'y'))
assert (3 ** 8 - 1) // 2 == 3280 and 12 // 4 == 3 and 10 * 11 * 21 // 6 == 385

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10-13.2.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#9a6b00;font-family:sans-serif">অংকবাড়ি+ · SSC সাধারণ গণিত · অনুশীলনী ১৩.২ · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
