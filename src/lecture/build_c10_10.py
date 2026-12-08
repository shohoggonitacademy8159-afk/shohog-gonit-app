"""SSC সাধারণ গণিত অধ্যায় ১০ (দূরত্ব ও উচ্চতা) — লেকচার শীট (শুধু অ্যাপে পড়ার জন্য, ফ্রী)।
কালপুরুষ ফন্ট, সব পাতা সাদা-কালো (সব রঙ ধূসরে রূপান্তর), প্রতি পাতায় "অংকবাড়ি+" জলছাপ।
চালাও: python3 src/lecture/build_c10_10.py → src/lecture/pdf/lecture-c10-10.pdf (gitignored), তারপর sh src/lecture/make_pages.sh"""
import os, base64, asyncio, math
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
exec(open(os.path.join(ROOT, 'src/lecture/build_c8_3.py'), encoding='utf-8').read().split("H = []")[0].split('"""', 2)[2])  # CSS, fr, tbl, box, unit, fm
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c10-10.pdf')
r3 = math.sqrt(3)
# সমাধানের মান যাচাই
V = {5: 26 * r3, 6: 20 * r3, 7: 9 * math.sqrt(2), 8: 20 / r3, 9: 12.5 * r3, 10: 30 * (3 + r3), 11: 16 * r3, 12: 128 * (2 - r3), 13: 24 + 12 * r3, 14: 192 + 96 * r3}
assert [round(V[k], 2) for k in sorted(V)] == [45.03, 34.64, 12.73, 11.55, 21.65, 141.96, 27.71, 34.30, 44.78, 358.28]

CSS += '''
.sv{border:1.5px solid #cfe5d5;border-radius:12px;padding:9px 13px;margin:9px 0;break-inside:avoid;background:#fff}
.svh{display:flex;justify-content:space-between;align-items:center;margin-bottom:3px}
.sn{font-weight:700;color:#1e6b3a}
.lv{font-size:9.5pt;font-weight:700;padding:1px 10px;border-radius:999px}
.lv.e{background:#e3f5e8;color:#1e6b3a}.lv.m{background:#fff1d6;color:#9a6b00}.lv.h{background:#ffe4d1;color:#c0570a}
.q{font-weight:600;margin-bottom:4px}
.svb{display:flex;gap:12px;align-items:flex-start}.svb .fig{flex:0 0 200px}.svb .st{flex:1}
ol.steps{margin:2px 0;padding-left:20px}
.ans{display:inline-block;background:#1e6b3a;color:#fff;border-radius:8px;padding:2px 12px;font-weight:600;margin-top:3px}
table.tr{border-collapse:collapse;margin:6px auto;text-align:center;font-size:11.5pt}
table.tr td,table.tr th{border:1px solid #b9d6c1;padding:4px 14px}
table.tr th{background:#eef8f0;color:#1e6b3a}
.mcq{break-inside:avoid;margin:7px 0}
.mcq .op{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:0 10px;padding-left:20px;font-size:10.8pt}
.key{display:grid;grid-template-columns:repeat(6,1fr);gap:4px;text-align:center}
.key div{border:1px solid #ecc85a;border-radius:8px;padding:2px;background:#fffaeb}
.two{columns:2;column-gap:22px}.two li{break-inside:avoid}
svg text{font-family:H,sans-serif;font-size:12px}
'''

# ---------- চিত্র ----------
def S(w, h, body): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
def L(a, b, dash=False, c='#1f2a1f', w=1.6): return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="{w}"{" stroke-dasharray=\"5 4\"" if dash else ""}/>'
def T(p, s, c='#1f2a1f', anchor='middle', size=12, bold=False): return f'<text x="{p[0]}" y="{p[1]}" fill="{c}" text-anchor="{anchor}" font-size="{size}"{" font-weight=\"700\"" if bold else ""}>{s}</text>'
def RA(p, dx, dy, s=9):  # সমকোণ চিহ্ন; dx,dy = ±1 দিক
    return f'<polyline points="{p[0]+dx*s},{p[1]} {p[0]+dx*s},{p[1]+dy*s} {p[0]},{p[1]+dy*s}" fill="none" stroke="#1f2a1f" stroke-width="1.1"/>'
def ARC(p, r, a1, a2, lab='', c='#c0570a'):  # কোণ (গাণিতিক দিকে ডিগ্রিতে, y উপরে)
    x1, y1 = p[0] + r * math.cos(math.radians(a1)), p[1] - r * math.sin(math.radians(a1))
    x2, y2 = p[0] + r * math.cos(math.radians(a2)), p[1] - r * math.sin(math.radians(a2))
    m = math.radians((a1 + a2) / 2); lx, ly = p[0] + (r + 15) * math.cos(m), p[1] - (r + 15) * math.sin(m) + 4
    return f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 0 {x2:.1f},{y2:.1f}" fill="none" stroke="{c}" stroke-width="1.4"/>' + (T((lx, ly), lab, c, size=11, bold=True) if lab else '')
def ang(a, b):  # a থেকে b এর দিক (ডিগ্রি)
    return math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))

def fig_one(th, top='A', base='B', obs='C', h='', d='', hyp='', dep=False, ground='', obj=''):
    B = (165, 150); A = (165, 150 - 115 * min(1.6, math.tan(math.radians(th))) / 1.0 if th != 45 else 35)
    if th == 30: A = (165, 80)
    if th == 60: A = (165, 30)
    if th == 45: A = (165, 55)
    C = (165 - (B[1] - A[1]) / math.tan(math.radians(th)), 150)
    g = L(C, B) + L(B, A) + L(C, A) + RA(B, -1, -1)
    if dep:
        H = (A[0] - 140, A[1]); g += L(A, H, dash=True, c='#888') + ARC(A, 26, 180, 180 + th, f'{th}°')
    else:
        g += ARC(C, 26, 0, th, f'{th}°')
    g += T((A[0] + 10, A[1] + 4), top, anchor='start', bold=True) + T((B[0] + 10, B[1] + 4), base, anchor='start', bold=True) + T((C[0] - 6, C[1] + 16), obs, bold=True)
    if h: g += T((B[0] + 10, (A[1] + B[1]) / 2 + 4), h, '#1e6b3a', 'start')
    if d: g += T(((B[0] + C[0]) / 2, 168), d, '#1e6b3a')
    if hyp: g += T(((A[0] + C[0]) / 2 - 12, (A[1] + C[1]) / 2 - 6), hyp, '#1e6b3a', 'end')
    return S(215, 178, g)

def fig_two(t1, t2, d='', h='', x='', labs=('A', 'B', 'C', 'D')):
    B = (195, 150); A = (195, 40); hh = B[1] - A[1]
    C = (B[0] - hh / math.tan(math.radians(t2)), 150); D = (B[0] - hh / math.tan(math.radians(t1)), 150)
    sc = 180 / (B[0] - D[0]) if B[0] - D[0] > 180 else 1
    if sc < 1:
        f = lambda p: (B[0] - (B[0] - p[0]) * sc, B[1] - (B[1] - p[1]) * sc); A, C, D = f(A), f(C), f(D)
    g = L(D, B) + L(B, A) + L(D, A) + L(C, A) + RA(B, -1, -1) + ARC(D, 24, 0, t1, f'{t1}°') + ARC(C, 22, 0, t2, f'{t2}°')
    g += T((A[0] + 8, A[1] + 4), labs[0], anchor='start', bold=True) + T((B[0] + 8, B[1] + 4), labs[1], anchor='start', bold=True)
    g += T((C[0], 168), labs[2], bold=True) + T((D[0], 168), labs[3], bold=True)
    if d: g += T(((C[0] + D[0]) / 2, 166), d, '#1e6b3a', size=11)
    if x: g += T(((C[0] + B[0]) / 2, 150 - 6), x, '#1e6b3a', size=11)
    if h: g += T((B[0] + 8, (A[1] + B[1]) / 2), h, '#1e6b3a', 'start', size=11)
    return S(215, 178, g)

def fig_break(mode):
    # mode 12: ভাঙা অংশ ভূমির সাথে 60°; mode 13: ভাঙা অংশ দণ্ডায়মান অংশের সাথে 30°
    B = (160, 150)
    if mode == 12: C = (160, 70); A = (160 - 80 / r3, 150)
    else: C = (160, 70); A = (160 - 80 / r3, 150)
    g = L(A, B) + L(B, C, w=3, c='#7a4b1c') + L(C, A, w=3, c='#7a4b1c') + RA(B, -1, -1)
    g += L(C, (160, 20), dash=True, c='#999')
    if mode == 12:
        g += ARC(A, 24, 0, 60, '60°') + T((B[0] + 8, 115), 'h', '#1e6b3a', 'start') + T(((A[0] + C[0]) / 2 - 8, (A[1] + C[1]) / 2), '64 − h', '#1e6b3a', 'end', size=11)
    else:
        g += ARC(C, 22, ang(C, A) % 360, 270, '30°')
        g += T(((A[0] + B[0]) / 2, 168), '12 মি.', '#1e6b3a') + T((B[0] + 8, 115), 'BC', '#1e6b3a', 'start') + T(((A[0] + C[0]) / 2 - 8, (A[1] + C[1]) / 2), 'AC', '#1e6b3a', 'end')
    g += T((A[0] - 6, A[1] + 16), 'A', bold=True) + T((B[0] + 8, B[1] + 4), 'B', anchor='start', bold=True) + T((C[0] + 8, C[1]), 'C', anchor='start', bold=True)
    return S(215, 178, g)

def sv(no, lv, q, fig, steps, ans):
    st = ''.join(f'<li>{s}</li>' for s in steps)
    return f'''<div class="sv"><div class="svh"><span class="sn">অনুশীলনী ১০ · প্রশ্ন {str(no).translate(str.maketrans('0123456789','০১২৩৪৫৬৭৮৯'))}</span><span class="lv {lv[0]}">{lv[1]}</span></div>
<div class="q">{q}</div><div class="svb"><div class="fig">{fig}</div><div class="st"><ol class="steps">{st}</ol><div class="ans">উত্তর: {ans}</div></div></div></div>'''
E = ('e', 'সহজ'); M = ('m', 'মধ্যম'); Hd = ('h', 'কঠিন')

H = []
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">SSC সাধারণ গণিত</div><div class="cv2">অধ্যায় ১০: দূরত্ব ও উচ্চতা</div><div class="cv3">Distance and Elevation</div>
<div class="cvbar"><span>উন্নতি ও অবনতি কোণ</span><span>অনুশীলনী ১০ এর সমাধান (চিত্রসহ)</span><span>MCQ ও শেষ মুহূর্তের রিভিশন</span></div>
<div class="free">ফ্রী লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

H.append('<h2>১. অধ্যায়ের পরিচিতি</h2>')
H.append('<p>অতি প্রাচীন কাল থেকেই দূরবর্তী কোনো বস্তুর দূরত্ব ও উচ্চতা নির্ণয় করতে ত্রিকোণমিতিক অনুপাতের প্রয়োগ করা হয়। যে সব পাহাড়, পর্বত, টাওয়ার, গাছের উচ্চতা এবং নদ-নদীর প্রস্থ সহজে মাপা যায় না সে সব ক্ষেত্রে উচ্চতা ও প্রস্থ ত্রিকোণমিতির সাহায্যে নির্ণয় করা যায়। এক্ষেত্রে সূক্ষ্মকোণের ত্রিকোণমিতিক অনুপাতের মান জেনে রাখা প্রয়োজন।</p>')
H.append('<div class="row2"><div>' + box('এ অধ্যায় শেষে তুমি পারবে', '<ul><li>ভূ-রেখা, ঊর্ধ্বরেখা, উল্লম্বতল, উন্নতি কোণ ও অবনতি কোণ ব্যাখ্যা করতে</li><li>ত্রিকোণমিতির সাহায্যে দূরত্ব ও উচ্চতা বিষয়ক সমস্যা সমাধান করতে</li><li>হাতে-কলমে দূরত্ব ও উচ্চতা বিষয়ক পরিমাপ করতে</li></ul>') +
         '</div><div>' + box('প্রয়োজনীয় পূর্বজ্ঞান (অধ্যায় ৯)', '<ul><li>সমকোণী ত্রিভুজের বাহুগুলোর নাম: অতিভুজ, লম্ব, ভূমি</li><li>sin, cos, tan এর সংজ্ঞা</li><li>30°, 45°, 60° কোণের ত্রিকোণমিতিক মান</li><li>√3 ≈ 1.732, √2 ≈ 1.414</li></ul>', 'y') + '</div></div>')

H.append('<h2>২. মূল ধারণা</h2>')
H.append('<h3>২.১ ভূ-রেখা, ঊর্ধ্বরেখা এবং উল্লম্বতল</h3>')
H.append('<p><b>ভূ-রেখা</b> হচ্ছে ভূমি তলে অবস্থিত যে কোনো সরলরেখা। ভূ-রেখাকে <b>শয়নরেখা</b>ও বলা হয়। <b>ঊর্ধ্বরেখা</b> হচ্ছে ভূমি তলের উপর লম্ব যে কোনো সরলরেখা। একে <b>উল্লম্ব রেখা</b>ও বলে। ভূমি তলের উপর লম্বভাবে অবস্থিত পরস্পরচ্ছেদী ভূ-রেখা ও ঊর্ধ্বরেখা একটি তল নির্দিষ্ট করে। এ তলকে <b>উল্লম্ব তল</b> বলে।</p>')
g = L((30, 150), (170, 150)) + L((170, 150), (170, 30)) + RA((170, 150), -1, -1) + T((24, 166), 'C', bold=True) + T((180, 154), 'B', bold=True) + T((180, 34), 'A', bold=True) + T((100, 168), 'CB: ভূ-রেখা', '#1e6b3a', size=11) + T((176, 95), 'BA: ঊর্ধ্বরেখা', '#1e6b3a', 'start', size=11)
g2 = L((20, 100), (220, 100)) + L((120, 100), (195, 35)) + L((120, 100), (190, 160)) + ARC((120, 100), 30, 0, 43, 'উন্নতি কোণ') + ARC((120, 100), 30, -40, 0, '') + T((180, 135), 'অবনতি কোণ', '#c0570a', size=11, bold=True) + T((114, 116), 'O', bold=True) + T((200, 32), 'P', bold=True) + T((196, 170), 'Q', bold=True) + T((14, 104), 'A', bold=True) + T((228, 104), 'B', bold=True)
H.append('<div class="row2"><div>' + S(300, 175, g) + '</div><div>' + S(245, 175, g2) + '</div></div>')
H.append('<h3>২.২ উন্নতি কোণ ও অবনতি কোণ</h3>')
H.append('<p>ভূমির সমান্তরাল AB একটি সরলরেখা। A, O, B, P, Q বিন্দুগুলো একই উল্লম্বতলে অবস্থিত। AB রেখার উপরের P বিন্দুটি AB রেখার সাথে ∠POB উৎপন্ন করে। এখানে O বিন্দুর সাপেক্ষে P বিন্দুর <b>উন্নতি কোণ</b> ∠POB। সুতরাং ভূতলের উপরের কোনো বিন্দু ভূমির সমান্তরাল রেখার সাথে যে কোণ উৎপন্ন করে তাকে উন্নতি কোণ বলা হয়।</p>')
H.append('<p>Q বিন্দু ভূ-রেখার সমান্তরাল AB রেখার নিচের দিকে অবস্থিত। এখানে O বিন্দুর সাপেক্ষে Q বিন্দুর <b>অবনতি কোণ</b> হচ্ছে ∠QOB। সুতরাং ভূতলের সমান্তরাল রেখার নিচের কোনো বিন্দু ভূ-রেখার সাথে যে কোণ উৎপন্ন করে তাকে অবনতি কোণ বলা হয়।</p>')
H.append(box('মনে রাখো', '<ul><li>উন্নতি কোণ: চোখ থেকে <b>উপরে</b> তাকালে; অবনতি কোণ: চোখ থেকে <b>নিচে</b> তাকালে। দুটোই মাপা হয় <b>ভূমির সমান্তরাল রেখা</b> থেকে।</li><li>A থেকে B এর উন্নতি কোণ = B থেকে A এর অবনতি কোণ (একান্তর কোণ)।</li><li>অবনতি কোণ কখনো উল্লম্ব রেখা থেকে মাপা হয় না।</li></ul>', 'o'))
H.append('<h3>২.৩ চিত্র অঙ্কনের কৌশল (বিশেষ দ্রষ্টব্য)</h3>')
H.append('<p>এ অধ্যায়ে সমস্যা সমাধানের ক্ষেত্রে আনুমানিক সঠিক চিত্র আবশ্যক। চিত্র অঙ্কনের সময় নিচের কৌশল অবলম্বন করা দরকার।</p>')
H.append('<ol><li>30° কোণ অঙ্কনের ক্ষেত্রে ভূমি &gt; লম্ব হবে।</li><li>45° কোণ অঙ্কনের ক্ষেত্রে ভূমি = লম্ব হবে।</li><li>60° কোণ অঙ্কনের ক্ষেত্রে ভূমি &lt; লম্ব হবে।</li></ol>')

H.append('<h2>৩. প্রয়োজনীয় সূত্র ও মান</h2>')
H.append('<table class="tr"><tr><th>কোণ</th><th>0°</th><th>30°</th><th>45°</th><th>60°</th><th>90°</th></tr>'
         f'<tr><th>sin</th><td>0</td><td>{fr("1","2")}</td><td>{fr("1","√2")}</td><td>{fr("√3","2")}</td><td>1</td></tr>'
         f'<tr><th>cos</th><td>1</td><td>{fr("√3","2")}</td><td>{fr("1","√2")}</td><td>{fr("1","2")}</td><td>0</td></tr>'
         f'<tr><th>tan</th><td>0</td><td>{fr("1","√3")}</td><td>1</td><td>√3</td><td>অসংজ্ঞায়িত</td></tr></table>')
H.append(fm('tan θ = ' + fr('লম্ব (উচ্চতা)', 'ভূমি (দূরত্ব)'), 'উচ্চতা ও দূরত্বের সম্পর্ক — সবচেয়ে বেশি লাগে'))
H.append(fm('sin θ = ' + fr('লম্ব', 'অতিভুজ'), 'মই, ভাঙা খুঁটি, সুতা ইত্যাদিতে অতিভুজ দেওয়া থাকলে'))
H.append(fm('cos θ = ' + fr('ভূমি', 'অতিভুজ'), 'অতিভুজ ও ভূমির সম্পর্ক'))
H.append(fm('উচ্চতা = দূরত্ব × tan θ,  দূরত্ব = উচ্চতা ÷ tan θ'))
H.append(fm('দুই স্থান থেকে উন্নতি কোণ α ও β (α &lt; β) এবং স্থান দুটির দূরত্ব d হলে: h = x tan β = (x + d) tan α', 'x = কাছের স্থান থেকে পাদদেশের দূরত্ব; দুই সমীকরণ থেকে x বের করে h'))
H.append(box('সমাধানের ধাপ', '<ol><li>প্রশ্ন পড়ে আনুমানিক সঠিক চিত্র আঁকো, সমকোণ চিহ্নিত করো।</li><li>জানা ও অজানা রাশি চিত্রে বসাও (অজানাকে x, h ধরো)।</li><li>কোণের সাপেক্ষে লম্ব, ভূমি, অতিভুজ চিনে sin, cos বা tan বেছে নাও।</li><li>সমীকরণ সমাধান করো; শেষে √3 ≈ 1.732 বসিয়ে আসন্ন মান দাও।</li></ol>', 'y'))

H.append('<div class="page"></div><h2>৪. অনুশীলনী ১০ এর সমাধান</h2>')
H.append(sv(5, E, 'একটি মিনারের পাদদেশ থেকে কিছু দূরে একটি স্থানে মিনারটির শীর্ষের উন্নতি 30° এবং মিনারটির উচ্চতা 26 মিটার হলে, মিনার থেকে ঐ স্থানটির দূরত্ব নির্ণয় করো।',
            fig_one(30, h='26 মি.', d='x'),
            ['মনে করি, মিনারের উচ্চতা AB = 26 মি., পাদদেশ B থেকে C স্থানের দূরত্ব BC = x মি., ∠ACB = 30°',
             'ΔABC এ tan 30° = AB/BC ⇒ 1/√3 = 26/x',
             'x = 26√3 = 26 × 1.732 = 45.03 (প্রায়)'], '45.03 মিটার (প্রায়)'))
H.append(sv(6, E, 'একটি গাছের পাদদেশ থেকে 20 মিটার দূরে ভূতলের কোনো বিন্দুতে গাছের চূড়ার উন্নতি কোণ 60° হলে, গাছটির উচ্চতা নির্ণয় করো।',
            fig_one(60, h='h', d='20 মি.'),
            ['মনে করি, গাছের উচ্চতা AB = h মি., BC = 20 মি., ∠ACB = 60°',
             'tan 60° = AB/BC ⇒ √3 = h/20', 'h = 20√3 = 20 × 1.732 = 34.64 (প্রায়)'], '34.64 মিটার (প্রায়)'))
H.append(sv(7, E, '18 মিটার দৈর্ঘ্য একটি মই ভূমির সাথে 45° কোণ উৎপন্ন করে দেওয়ালের ছাদ স্পর্শ করে। দেওয়ালটির উচ্চতা নির্ণয় করো।',
            fig_one(45, h='h', hyp='18 মি.'),
            ['মই AC = 18 মি. (অতিভুজ), দেওয়ালের উচ্চতা AB = h মি., ∠ACB = 45°',
             'sin 45° = AB/AC ⇒ 1/√2 = h/18', 'h = 18/√2 = 9√2 = 9 × 1.414 = 12.73 (প্রায়)'], '12.73 মিটার (প্রায়)'))
H.append(sv(8, M, 'একটি ঘরের ছাদের কোনো বিন্দুতে ঐ বিন্দু থেকে 20 মিটার দূরের ভূতলস্থ একটি বিন্দুর অবনতি কোণ 30° হলে, ঘরটির উচ্চতা নির্ণয় করো।',
            fig_one(30, h='h', d='20 মি.', dep=True),
            ['ছাদের বিন্দু A, ঘরের উচ্চতা AB = h মি., ভূতলের বিন্দু C, BC = 20 মি.',
             'A বিন্দুতে C এর অবনতি কোণ 30° ⇒ একান্তর কোণ হিসেবে ∠ACB = 30°',
             'tan 30° = AB/BC ⇒ 1/√3 = h/20 ⇒ h = 20/√3 = 20√3/3 = 11.55 (প্রায়)'], '11.55 মিটার (প্রায়)'))
H.append(sv(9, M, 'ভূতলে কোনো স্থানে একটি স্তম্ভের শীর্ষের উন্নতি 60°। ঐ স্থান থেকে 25 মিটার পিছিয়ে গেলে স্তম্ভটির উন্নতি কোণ 30° হয়। স্তম্ভটির উচ্চতা নির্ণয় করো।',
            fig_two(30, 60, d='25 মি.'),
            ['স্তম্ভ AB = h মি., প্রথম স্থান C (∠ACB = 60°), পিছিয়ে D (∠ADB = 30°), CD = 25 মি., BC = x মি.',
             'ΔABC: tan 60° = h/x ⇒ h = √3x … (1)', 'ΔABD: tan 30° = h/(x + 25) ⇒ h = (x + 25)/√3 … (2)',
             '(1) ও (2) ⇒ √3x = (x + 25)/√3 ⇒ 3x = x + 25 ⇒ x = 12.5', 'h = 12.5√3 = 21.65 (প্রায়)'], '21.65 মিটার (প্রায়)'))
H.append(sv(10, Hd, 'কোনো স্থান থেকে একটি মিনারের দিকে 60 মিটার এগিয়ে আসলে মিনারের শীর্ষ বিন্দুর উন্নতি 45° থেকে 60° হয়। মিনারটির উচ্চতা নির্ণয় করো।',
            fig_two(45, 60, d='60 মি.'),
            ['মিনার AB = h মি., প্রথম স্থান D (∠ADB = 45°), এগিয়ে C (∠ACB = 60°), DC = 60 মি., BC = x মি.',
             'ΔABC: h = x tan 60° = √3x … (1)', 'ΔABD: tan 45° = h/(x + 60) ⇒ h = x + 60 … (2)',
             '√3x = x + 60 ⇒ x = 60/(√3 − 1) = 30(√3 + 1)', 'h = √3 × 30(√3 + 1) = 30(3 + √3) = 141.96 (প্রায়)'], '141.96 মিটার (প্রায়)'))
H.append(sv(11, M, 'একটি নদীর তীর কোনো এক স্থানে দাঁড়িয়ে একজন লোক দেখল যে, ঠিক সোজাসুজি অপর তীরে অবস্থিত একটি টাওয়ারের উন্নতি কোণ 60°। ঐ স্থান থেকে 32 মিটার পিছিয়ে গেলে উন্নতি কোণ 30° হয়। টাওয়ারের উচ্চতা এবং নদীর বিস্তার নির্ণয় করো।',
            fig_two(30, 60, d='32 মি.'),
            ['টাওয়ার AB = h মি., নদীর বিস্তার BC = x মি., CD = 32 মি.',
             'ΔABC: h = √3x … (1);  ΔABD: h = (x + 32)/√3 … (2)',
             '3x = x + 32 ⇒ x = 16', 'h = 16√3 = 27.71 (প্রায়)'], 'উচ্চতা 27.71 মি. (প্রায়), নদীর বিস্তার 16 মি.'))
H.append(sv(12, Hd, '64 মিটার লম্বা একটি খুঁটি ভেঙে গিয়ে সম্পূর্ণ বিচ্ছিন্ন না হয়ে ভূমির সাথে 60° উৎপন্ন করে। খুঁটিটির ভাঙা অংশের দৈর্ঘ্য নির্ণয় করো।',
            fig_break(12),
            ['খুঁটি C বিন্দুতে ভেঙে A বিন্দুতে মাটি স্পর্শ করেছে। দণ্ডায়মান অংশ BC = h, ভাঙা অংশ AC = 64 − h, ∠CAB = 60°',
             'ΔABC: sin 60° = BC/AC ⇒ √3/2 = h/(64 − h)',
             'ভাঙা অংশ AC = l ধরলে h = l√3/2 এবং l + l√3/2 = 64 ⇒ l(2 + √3) = 128',
             'l = 128/(2 + √3) = 128(2 − √3) = 34.30 (প্রায়)'], '34.30 মিটার (প্রায়)'))
H.append(sv(13, Hd, 'একটি গাছ ঝড়ে এমনভাবে ভেঙে গেল যে, ভাঙা অংশ দন্ডায়মান অংশের সাথে 30° কোণ করে গাছের গোড়া থেকে 12 মিটার দূরে মাটি স্পর্শ করে। সম্পূর্ণ গাছটির দৈর্ঘ্য নির্ণয় করো।',
            fig_break(13),
            ['গাছ C বিন্দুতে ভেঙে A বিন্দুতে মাটি স্পর্শ করেছে। AB = 12 মি., ∠ACB = 30°',
             'ΔABC: sin 30° = AB/AC ⇒ 1/2 = 12/AC ⇒ AC = 24 মি. (ভাঙা অংশ)',
             'tan 30° = AB/BC ⇒ 1/√3 = 12/BC ⇒ BC = 12√3 = 20.78 মি. (দণ্ডায়মান অংশ)',
             'সম্পূর্ণ গাছ = AC + BC = 24 + 20.78 = 44.78 (প্রায়)'], '44.78 মিটার (প্রায়)'))
H.append(sv(14, M, 'চিত্রে, CD = 96 মিটার। ক) ∠CAD এর ডিগ্রি পরিমাপ নির্ণয় করো। খ) BC এর দৈর্ঘ্য নির্ণয় করো। গ) ΔACD এর পরিসীমা নির্ণয় করো।',
            fig_two(30, 60, d='96 মি.', x=''),
            ['ক) ΔACD এর বহিঃস্থ কোণ ∠ACB = ∠CAD + ∠ADC ⇒ 60° = ∠CAD + 30° ⇒ ∠CAD = 30°',
             'খ) ∠CAD = ∠ADC = 30° ⇒ AC = CD = 96 মি.; ΔABC: cos 60° = BC/AC ⇒ BC = 96 × 1/2 = 48 মি.',
             'গ) AB = AC sin 60° = 48√3; ΔABD: sin 30° = AB/AD ⇒ AD = 2AB = 96√3 = 166.28 মি.',
             'পরিসীমা = AC + CD + AD = 96 + 96 + 166.28 = 358.28 (প্রায়)'], 'ক) 30°  খ) 48 মি.  গ) 358.28 মি. (প্রায়)'))

H.append('<h2>৫. বহুনির্বাচনি প্রশ্ন (পাঠ্যবই)</h2>')
def mcq(n, q, ops): return f'<div class="mcq"><b>{n}.</b> {q}<div class="op">' + ''.join(f'<span>{c}) {o}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>'
H.append(mcq(1, 'একটি দণ্ডের দৈর্ঘ্যের বর্গ তার ছায়ার দৈর্ঘ্যের বর্গের এক তৃতীয়াংশ হলে ছায়ার প্রান্ত বিন্দুতে সূর্যের উন্নতি কোণ কত?', ['15°', '30°', '45°', '60°']))
H.append(mcq(2, 'চিত্রে (ΔBCD এ ∠B সমকোণ, BC = x মি., BD = 60 মি., ∠BCD = 60°) x এর মান কোনটি?', ['√3/60', '60/√3', '60√2', '60√3']))
H.append(mcq(3, 'O বিন্দুতে P বিন্দুর উন্নতি কোণ কোনটি? (P বিন্দু OA রেখার উপরের দিকে)', ['∠QOB', '∠POA', '∠QOA', '∠POB']))
H.append(mcq(4, 'অবনতি কোণের মান কত ডিগ্রি হলে, একটি খুঁটির দৈর্ঘ্য ও ছায়ার দৈর্ঘ্য সমান হবে?', ['30°', '45°', '60°', '90°']))
H.append(mcq(5, 'ভূ-রেখার অপর নাম কী?', ['লম্বরেখা', 'সমান্তরাল রেখা', 'শয়ন রেখা', 'ঊর্ধ্বরেখা']))
H.append(mcq(6, 'চিত্রে (AB = BC, ∠B সমকোণ, DA ∥ CB) — (i) ∠DAC অবনতি কোণ (ii) ∠ACB উন্নতি কোণ (iii) ∠DAC = ∠ACB; নিচের কোনটি সঠিক?', ['i ও ii', 'ii ও iii', 'i ও iii', 'i, ii ও iii']))
H.append(box('উত্তরমালা ও সংক্ষিপ্ত ব্যাখ্যা', '<div class="key"><div>১. খ</div><div>২. খ</div><div>৩. খ</div><div>৪. খ</div><div>৫. গ</div><div>৬. ঘ</div></div>'
             '<ul><li>১: দণ্ড² = ছায়া²/3 ⇒ দণ্ড/ছায়া = 1/√3 = tan 30°</li><li>২: tan 60° = BD/BC ⇒ x = 60/√3</li><li>৪: লম্ব = ভূমি হলে tan θ = 1 ⇒ θ = 45°</li><li>৬: DA ∥ CB হওয়ায় ∠DAC ও ∠ACB একান্তর কোণ, তাই তিনটিই সঠিক</li></ul>', 'g'))

H.append('<h2>৬. সাধারণ ভুল ও শেষ মুহূর্তের রিভিশন</h2>')
H.append('<div class="row2"><div>' + box('যে ভুলগুলো হয়', '<ul><li>অবনতি কোণ উল্লম্ব রেখা থেকে মাপা — ভুল, ভূমির সমান্তরাল থেকে মাপতে হয়।</li><li>অতিভুজ দেওয়া থাকলে tan ব্যবহার করা — sin বা cos লাগবে।</li><li>পিছিয়ে যাওয়া/এগিয়ে আসার প্রশ্নে দূরত্ব যোগ-বিয়োগ গুলিয়ে ফেলা।</li><li>ভাঙা গাছে মোট দৈর্ঘ্য = ভাঙা অংশ + দণ্ডায়মান অংশ, শুধু একটি লেখা।</li><li>চিত্র ছাড়া সমাধান — সৃজনশীলে চিত্রের নম্বর কাটা যায়।</li></ul>', 'o') +
         '</div><div>' + box('এক নজরে', '<ul><li>30°: উচ্চতা = দূরত্ব/√3</li><li>45°: উচ্চতা = দূরত্ব</li><li>60°: উচ্চতা = √3 × দূরত্ব</li><li>60° ও 30° থেকে, মাঝের দূরত্ব d: কাছের দূরত্ব = d/2, উচ্চতা = (√3/2)d</li><li>উন্নতি কোণ বাড়লে বস্তুর কাছে যাওয়া হয়</li><li>√3 ≈ 1.732, √2 ≈ 1.414, 1/√3 ≈ 0.577</li></ul>', 'g') + '</div></div>')
H.append(box('নিজে করো (Self Test)', '<ol><li>একটি টাওয়ারের পাদদেশ থেকে 50 মি. দূরে শীর্ষের উন্নতি কোণ 45° হলে, টাওয়ারের উচ্চতা কত? <i>(উত্তর: 50 মি.)</i></li><li>20 মি. লম্বা মই দেওয়ালের সাথে 60° কোণ করে থাকলে মইয়ের পাদদেশ থেকে দেওয়ালের দূরত্ব কত? <i>(উত্তর: 10√3 ≈ 17.32 মি.)</i></li><li>একটি স্তম্ভের ছায়া স্তম্ভের উচ্চতার √3 গুণ হলে সূর্যের উন্নতি কোণ কত? <i>(উত্তর: 30°)</i></li><li>60 মি. উঁচু পাহাড়ের চূড়া থেকে একটি নৌকার অবনতি কোণ 30° হলে নৌকাটি পাহাড়ের পাদদেশ থেকে কত দূরে? <i>(উত্তর: 60√3 ≈ 103.92 মি.)</i></li></ol>', 'y'))

# ---------- সাদা-কালো + কালপুরুষ + জলছাপ ----------
import re
def _g(r, g, b): return round(.299 * r + .587 * g + .114 * b)
def _gray(t):
    t = re.sub(r'#([0-9a-fA-F]{6})\b', lambda mo: '#%02x%02x%02x' % ((_g(*bytes.fromhex(mo.group(1))),) * 3), t)
    t = re.sub(r'#([0-9a-fA-F]{3})\b', lambda mo: '#%02x%02x%02x' % ((_g(*[int(ch * 2, 16) for ch in mo.group(1)]),) * 3), t)
    return re.sub(r'rgba?\((\d+),\s*(\d+),\s*(\d+)', lambda mo: 'rgba(%d,%d,%d' % ((_g(int(mo.group(1)), int(mo.group(2)), int(mo.group(3))),) * 3), t)
# ফন্ট: LFONT=kalpurush (মূল, অ্যাপে দেখায়) | nikosh | hind — ডাউনলোডের সময় ফন্ট বাছাই (www/pdf/lec/lecture-c10-10-<ফন্ট>/)
LFONT = os.environ.get('LFONT', 'kalpurush')
KP = {'kalpurush': os.path.join(ROOT, 'src/vendor/fonts/kalpurush.ttf'), 'nikosh': os.path.join(ROOT, 'www/fonts/nikosh.woff2'),
      'hind': os.path.join(FONTDIR, 'hind-siliguri-bengali-400-normal.woff2')}[LFONT]
KPW = os.path.join(ROOT,'src/vendor/fonts/kalpurush.ttf') if 'ROOT' in dir() else KP
if LFONT != 'kalpurush': OUT = OUT.replace('.pdf', f'-{LFONT}.pdf')
CSS = _gray(CSS) + f"""
@font-face{{font-family:K;src:url('file://{KP}')}}
@font-face{{font-family:WK;src:url('file://{KPW}')}}
body,svg text,table,th,td,.q,h1,h2,h3{{font-family:K,'Latin Modern Roman',serif!important}}
body{{color:#111;font-size:12pt}}
.ans,.lv{{background:#222!important;color:#fff!important}}
.wm{{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none;z-index:50}}
.wm div{{font-size:110pt;font-weight:700;white-space:nowrap;color:rgba(0,0,0,.09);transform:rotate(-38deg);font-family:WK!important}}
.wm div b{{color:rgba(0,0,0,.11)}}
img{{filter:grayscale(1)}}
"""
H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>'] + [_gray(x) for x in H]
html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
hp = '/tmp/lecture-c10-10.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">অংকবাড়ি+ · SSC সাধারণ গণিত · অধ্যায় ১০: দূরত্ব ও উচ্চতা · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
