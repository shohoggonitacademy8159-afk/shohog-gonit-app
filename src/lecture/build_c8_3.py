"""৮ম শ্রেণি গণিত, অধ্যায় ৩ (পরিমাপ): এককের তালিকা (পাঠ্যবই হুবহু) ও অধ্যায়ের সূত্রসমূহ — ফ্রী ডাউনলোডের লেকচার শীট।
চালাও: python3 src/lecture/build_c8_3.py  → src/lecture/pdf/lecture-c8-3.pdf ও www/pdf/study/lecture-c8-3.pdf
তারপর sh src/lecture/make_pages.sh (পাতার ছবি)। ফন্ট: @fontsource/hind-siliguri (FONTDIR)।"""
import os, sys, base64, shutil, asyncio
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTDIR = os.environ.get('FONTDIR', '/tmp/fs/package/files')
OUT = os.path.join(ROOT, 'src/lecture/pdf/lecture-c8-3.pdf')
LOGO = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(ROOT, 'www/logo.png'), 'rb').read()).decode()
UR = 'unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+1CD0,U+1CD2,U+1CD5-1CD6,U+1CD8,U+1CE1,U+1CEA,U+1CED,U+1CF2,U+1CF5-1CF7,U+200C-200D,U+20B9,U+25CC,U+A8F1;'
FF = ''.join(f"@font-face{{font-family:H;src:url('file://{FONTDIR}/hind-siliguri-{s}-{w}-normal.woff2') format('woff2');font-weight:{w};{UR if s=='bengali' else ''}}}"
             for s in ('bengali', 'latin') for w in (400, 600, 700))

CSS = FF + '''
*{box-sizing:border-box}
body{font-family:H,sans-serif;color:#1f2a1f;font-size:11.4pt;line-height:1.55;margin:0}
h2{break-after:avoid;font-weight:700;color:#1e6b3a;font-size:16pt;margin:14px 0 8px;padding:5px 12px;border-left:6px solid #e8a317;background:linear-gradient(90deg,#fff7e0,#fff 70%);border-radius:0 10px 10px 0}
h3{break-after:avoid;color:#c0570a;font-size:12.5pt;margin:10px 0 4px}
p{margin:4px 0}
.page{page-break-after:always}
table.u{border-collapse:collapse;margin:6px auto;break-inside:avoid;font-size:11pt}
table.u td,table.u th{border:1px solid #b9d6c1;padding:4px 10px}
table.u th{background:#eef8f0;color:#1e6b3a}
table.u td.eq{text-align:center;color:#888;border-left:none;border-right:none;padding:4px 2px}
table.u td.l{border-right:none}table.u td.r{border-left:none}
.unit{display:table;margin:8px auto;border:1.8px solid #1e6b3a;border-radius:8px;padding:3px 18px;font-weight:700;color:#1e6b3a;background:#f4faf5}
.box{border-radius:12px;padding:9px 14px;margin:8px 0;break-inside:avoid}
.box .bt{font-weight:700;margin-bottom:3px}
.box.g{background:#eef8f0;border:1.5px solid #8cc9a0}.box.g .bt{color:#1e6b3a}
.box.y{background:#fffaeb;border:1.5px solid #ecc85a}.box.y .bt{color:#9a6b00}
.box.o{background:#fff3e6;border:1.5px solid #f2b179}.box.o .bt{color:#c0570a}
.row2{display:flex;gap:14px;justify-content:center;align-items:flex-start}
.row2>div{flex:1}
.fm{display:flex;gap:10px;border:1.5px solid #ecc85a;background:#fffdf5;border-radius:12px;padding:6px 12px;margin:6px 0;break-inside:avoid}
.fn{flex:0 0 26px;height:26px;border-radius:50%;background:#e8a317;color:#fff;font-weight:700;display:grid;place-items:center;font-size:10pt}
.fb{flex:1}.eq2{font-size:12pt;font-weight:600;color:#1e6b3a}.fx{font-size:10.4pt;color:#444}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.05;font-size:.9em;margin:0 2px}
.fr>span:first-child{border-bottom:1.2px solid currentColor;padding:0 2px}
ul{margin:4px 0;padding-left:22px}li{margin:2px 0}
.cover{height:262mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:radial-gradient(circle at 50% 30%,#fff8e3,#fff 60%);border:3px solid #e8a317;border-radius:22px;position:relative}
.cover img{width:170px;height:170px;border-radius:32px;box-shadow:0 8px 24px rgba(160,110,0,.25)}
.cv1{margin-top:30px;font-size:19pt;font-weight:700;color:#c0570a}
.cv2{font-size:30pt;font-weight:700;color:#1e6b3a;line-height:1.25}
.cv3{font-size:13pt;color:#555;margin-top:4px}
.cvbar{display:flex;gap:10px;margin-top:28px;flex-wrap:wrap;justify-content:center}
.cvbar span{border:1.5px solid #8cc9a0;background:#eef8f0;color:#1e6b3a;border-radius:10px;padding:4px 12px;font-size:10.5pt;font-weight:600}
.cvf{position:absolute;bottom:16px;font-size:10pt;color:#888}
.free{margin-top:18px;background:#1e6b3a;color:#fff;border-radius:999px;padding:4px 18px;font-weight:700}
'''

def fr(n, d): return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'
def tbl(rows, head=None):
    h = f'<tr><th colspan="3">{head}</th></tr>' if head else ''
    return '<table class="u">' + h + ''.join(f'<tr><td class="l">{a}</td><td class="eq">=</td><td class="r">{b}</td></tr>' for a, b in rows) + '</table>'
def box(t, b, c='g'): return f'<div class="box {c}"><div class="bt">{t}</div>{b}</div>'
def unit(t): return f'<div class="unit">{t}</div>'
FN = [0]
def fm(eq, note=''):
    FN[0] += 1
    return f'<div class="fm"><div class="fn">{FN[0]}</div><div class="fb"><div class="eq2">{eq}</div>{f"<div class=fx>{note}</div>" if note else ""}</div></div>'

H = []
H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}">
<div class="cv1">৮ম শ্রেণি · গণিত</div><div class="cv2">অধ্যায় ৩: পরিমাপ</div><div class="cv3">পরিমাপের এককসমূহ ও অধ্যায়ের সূত্রসমূহ</div>
<div class="cvbar"><span>দৈর্ঘ্য · ওজন · তরল</span><span>ক্ষেত্রফল: মেট্রিক, ব্রিটিশ, দেশীয়</span><span>আয়তন ও খরচের সূত্র</span></div>
<div class="free">ফ্রী লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')

# ---------- ১. উপসর্গ ও দৈর্ঘ্য ----------
H.append('<h2>১. মেট্রিক পদ্ধতির উপসর্গ</h2>')
H.append('<p>গ্রিক ভাষা থেকে গুণিতকবোধক এবং ল্যাটিন ভাষা থেকে অংশবোধক শব্দ এককের নামের আগে উপসর্গ হিসেবে যুক্ত করা হয়েছে।</p>')
H.append('<p>গ্রিক ভাষায় ডেকা অর্থ ১০ গুণ, হেক্টো অর্থ ১০০ গুণ এবং কিলো অর্থ ১০০০ গুণ। ল্যাটিন ভাষায় ডেসি অর্থ দশমাংশ, সেন্টি অর্থ শতাংশ এবং মিলি অর্থ সহস্রাংশ।</p>')
H.append('<h2>২. দৈর্ঘ্য পরিমাপের এককাবলি (৩.৩)</h2>')
H.append('<div class="row2"><div>' + tbl([
    ('১০ মিলিমিটার (মি. মি.)', '১ সেন্টিমিটার (সে. মি.)'), ('১০ সেন্টিমিটার', '১ ডেসিমিটার (ডেসি.মি.)'),
    ('১০ ডেসিমিটার', '১ মিটার (মি.)'), ('১০ মিটার', '১ ডেকামিটার (ডেকা.মি.)'),
    ('১০ ডেকামিটার', '১ হেক্টোমিটার (হে. মি.)'), ('১০ হেক্টোমিটার', '১ কিলোমিটার (কি. মি.)')], 'মেট্রিক পদ্ধতি') +
    '</div><div>' + tbl([('১২ ইঞ্চি', '১ ফুট'), ('৩ ফুট', '১ গজ'), ('১৭৬০ গজ', '১ মাইল'), ('৬০৮০ ফুট', '১ নটিকেল মাইল'),
    ('২২০ গজ', '১ ফার্লং'), ('৮ ফার্লং', '১ মাইল')], 'ব্রিটিশ পদ্ধতি') + '</div></div>')
H.append(unit('দৈর্ঘ্য পরিমাপের একক : মিটার'))
H.append('<h2>৩. মেট্রিক ও ব্রিটিশ পরিমাপের সম্পর্ক (৩.৪)</h2>')
H.append('<div class="row2"><div>' + tbl([('১ ইঞ্চি', '২.৫৪ সে. মি. (প্রায়)'), ('১ গজ', '০.৯১৪৪ মি. (প্রায়)'), ('১ মাইল', '১.৬১ কি. মি. (প্রায়)')]) +
         '</div><div>' + tbl([('১ মিটার', '৩৯.৩৭ ইঞ্চি (প্রায়)'), ('১ কি. মি.', '০.৬২ মাইল (প্রায়)')]) + '</div></div>')
H.append('<p>মেট্রিক ও ব্রিটিশ পরিমাপের সম্পর্ক সঠিকভাবে নির্ণয় করা সম্ভব নয়। তাই এ সম্পর্ক আসন্ন মান হিসেবে কয়েক দশমিক স্থান পর্যন্ত মান নিয়ে প্রকাশ করা হয়।</p>')
H.append('<p>ছোট দৈর্ঘ্য পরিমাপের জন্য স্কেল ব্যবহৃত হয়। বড় দৈর্ঘ্য পরিমাপের জন্য ফিতা ব্যবহার করা হয়। ফিতা ৩০ মিটার বা ১০০ ফুট লম্বা হয়ে থাকে।</p>')

# ---------- ৪. ওজন ----------
H.append('<h2>৪. ওজন পরিমাপ (৩.৫)</h2><h3>ওজন পরিমাপের মেট্রিক এককাবলি</h3>')
H.append(tbl([('১০ মিলিগ্রাম (মি. গ্রা.)', '১ সেন্টিগ্রাম (সে. গ্রা.)'), ('১০ সেন্টিগ্রাম', '১ ডেসিগ্রাম (ডেসিগ্রা.)'),
              ('১০ ডেসিগ্রাম', '১ গ্রাম (গ্রা.)'), ('১০ গ্রাম', '১ ডেকাগ্রাম (ডেকা গ্রা.)'),
              ('১০ ডেকাগ্রাম', '১ হেক্টোগ্রাম (হে. গ্রা.)'), ('১০ হেক্টোগ্রাম', '১ কিলোগ্রাম (কে. জি.)')]))
H.append('<div class="row2"><div>' + unit('ওজন পরিমাপের একক : গ্রাম') + '</div><div>' + unit('১ কিলোগ্রাম বা ১ কে.জি. = ১০০০ গ্রাম') + '</div></div>')
H.append('<p>মেট্রিক পদ্ধতিতে ওজন পরিমাপের জন্য ব্যবহৃত আরও দুইটি একক আছে। অধিক পরিমাণ বস্তুর ওজন পরিমাপের জন্য কুইন্টাল ও মেট্রিক টন একক দুইটি ব্যবহার করা হয়।</p>')
H.append(tbl([('১০০ কিলোগ্রাম', '১ কুইন্টাল'), ('১০০০ কিলোগ্রাম', '১ মেট্রিক টন')]))

# ---------- ৫. তরল ----------
H.append('<h2>৫. তরল পদার্থের আয়তন পরিমাপ (৩.৬)</h2>')
H.append('<p>কোনো তরল পদার্থ কোনো ধারকের যতখানি জায়গা নিয়ে থাকে তা এর আয়তন। তরল পদার্থ যে পাত্রে রাখা হয় তা সেই পাত্রের আকার ধারণ করে। তাই তরল পদার্থের আয়তন মাপার জন্য লিটার মাপনি ব্যবহার করা হয়।</p>')
H.append('<h3>তরল পদার্থের আয়তন পরিমাপের মেট্রিক এককাবলি</h3>')
H.append(tbl([('১০ মিলিলিটার (মি. লি.)', '১ সেন্টিলিটার (সে. লি.)'), ('১০ সেন্টিলিটার', '১ ডেসিলিটার (ডেসি. লি.)'),
              ('১০ ডেসিলিটার', '১ লিটার (লি.)'), ('১০ লিটার', '১ ডেকালিটার (ডেকা লি.)'),
              ('১০ ডেকালিটার', '১ হেক্টোলিটার (হে. লি.)'), ('১০ হেক্টোলিটার', '১ কিলোলিটার (কি. লি.)')]))
H.append(unit('তরল পদার্থের আয়তন পরিমাপের একক : লিটার'))
H.append('<p><b>মন্তব্য :</b> ৪ ডিগ্রি সেলসিয়াস তাপমাত্রায় ১ ঘন সেন্টিমিটার (Cubic Centimetre) বিশুদ্ধ পানির ওজন ১ গ্রাম। Cubic Centimetre কে সংক্ষেপে ইংরেজিতে c. c. (সি.সি.) লেখা হয়।</p>')
H.append(unit('১ লিটার বিশুদ্ধ পানির ওজন ১ কিলোগ্রাম'))
H.append('<p>মেট্রিক এককাবলিতে যেকোনো একটি পরিমাপের এককাবলি জানা থাকলে অপরগুলো সহজে মনে রাখা যায়। দৈর্ঘ্যের এককাবলি জানা থাকলে ওজন ও তরল পদার্থের আয়তন পরিমাপের এককগুলো শুধু মিটারের জায়গায় \'গ্রাম\' বা \'লিটার\' বসালেই পাওয়া যায়।</p>')
H.append(box('আয়তন ও লিটারের সম্পর্ক', '<ul><li>১০০০ ঘন সে. মি. (সি.সি.) = ১ লিটার</li><li>১ ঘনমিটার = ১০০০০০০ ঘন সে. মি. = ১০০০ লিটার</li><li>১ ঘনমিটার বিশুদ্ধ পানির ওজন = ১০০০ কিলোগ্রাম</li></ul>', 'y'))

# ---------- ৬. ক্ষেত্রফল ----------
H.append('<h2>৬. ক্ষেত্রফল পরিমাপ (৩.৭)</h2>')
H.append(box('ক্ষেত্রফলের সূত্র', '<ul><li>আয়তাকার ক্ষেত্রের ক্ষেত্রফলের পরিমাপ = দৈর্ঘ্যের পরিমাপ × প্রস্থের পরিমাপ</li><li>বর্গাকার ক্ষেত্রের ক্ষেত্রফলের পরিমাপ = (বাহুর পরিমাপ)²</li><li>ত্রিভুজাকার ক্ষেত্রের ক্ষেত্রফলের পরিমাপ = ' + fr('১', '২') + ' × ভূমির পরিমাপ × উচ্চতার পরিমাপ</li></ul>'))
H.append(unit('ক্ষেত্রফল পরিমাপের একক : বর্গমিটার'))
H.append('<h3>ক্ষেত্রফল পরিমাপে মেট্রিক এককাবলি</h3>')
H.append(tbl([('১০০ বর্গসেন্টিমিটার (ব. সে. মি.)', '১ বর্গডেসিমিটার (ব. ডেসিমি.)'), ('১০০ বর্গডেসিমিটার', '১ বর্গমিটার (ব. মি.)'),
              ('১০০ বর্গমিটার', '১ এয়র (বর্গডেকামিটার)'), ('১০০ এয়র (বর্গডেকামিটার)', '১ হেক্টর বা ১ বর্গহেক্টোমিটার'),
              ('১০০ বর্গহেক্টোমিটার', '১ বর্গকিলোমিটার')]))
H.append('<div class="row2"><div><h3>ক্ষেত্রফল পরিমাপে ব্রিটিশ এককাবলি</h3>' +
         tbl([('১৪৪ বর্গইঞ্চি', '১ বর্গফুট'), ('৯ বর্গফুট', '১ বর্গগজ'), ('৪৮৪০ বর্গগজ', '১ একর'), ('১০০ শতক (ডেসিমল)', '১ একর')]) +
         '</div><div><h3>ক্ষেত্রফল পরিমাপে দেশীয় এককাবলি</h3>' +
         tbl([('১ বর্গহাত', '১ গণ্ডা'), ('২০ গণ্ডা', '১ ছটাক'), ('১৬ ছটাক', '১ কাঠা'), ('২০ কাঠা', '১ বিঘা')]) + '</div></div>')
H.append('<h3>ক্ষেত্রফল পরিমাপে মেট্রিক, ব্রিটিশ ও দেশীয় এককাবলির সম্পর্ক</h3>')
H.append(tbl([('১ বর্গহাত', '৩২৪ বর্গইঞ্চি'), ('১ বর্গগজ বা ৪ গণ্ডা', '৯ বর্গফুট = ০.৮৩৬ বর্গমিটার (প্রায়)'),
              ('১ কাঠা', '৭২০ বর্গফুট = ৮০ বর্গগজ = ৬৬.৮৯ বর্গমিটার (প্রায়)'), ('১ বিঘা', '১৬০০ বর্গগজ = ১৩৩৭.৮ বর্গমিটার (প্রায়)'),
              ('১ একর', '৩ বিঘা ৮ ছটাক = ৪০৪৬.৮৬ বর্গমিটার (প্রায়)'), ('১ শতক', '৪৩৫.৬ বর্গফুট = ১০০০ বর্গকড়ি (১০০ কড়ি = ৬৬ ফুট)'),
              ('১ বর্গমাইল', '১৯৩৬ বিঘা'), ('১ বর্গমিটার', '৪.৭৮ গণ্ডা (প্রায়) = ০.২৩৯ ছটাক (প্রায়)'), ('১ এয়র', '২৩.৯ ছটাক (প্রায়)')]))
H.append(box('আরও যা কাজে লাগে (পাঠ্যবইয়ের উদাহরণ থেকে)', '<ul><li>১ হেক্টর = ১০০০০ বর্গমিটার; ২.৪৭ একর = ১ হেক্টর (প্রায়)</li><li>১ বর্গগজ = ০.৯১৪৪ মি. × ০.৯১৪৪ মি. = ০.৮৩৬১২৭৩৬ বর্গমিটার</li><li>১ মিটার = ১০০ সে. মি. ⇒ ১ বর্গমিটার = ১০০০০ বর্গসেন্টিমিটার</li></ul>', 'y'))

# ---------- ৭. সূত্রসমূহ ----------
H.append('<div class="page"></div><h2>৭. অধ্যায়ের সূত্রসমূহ</h2>')
H.append('<p>ধরি, আয়তক্ষেত্রের দৈর্ঘ্য a, প্রস্থ b; বর্গক্ষেত্রের বাহু a; ঘনবস্তুর দৈর্ঘ্য l, প্রস্থ b, উচ্চতা h।</p>')
H.append('<h3>(ক) পরিসীমা ও কর্ণ</h3>')
H.append(fm('আয়তক্ষেত্রের পরিসীমা = 2(a + b)', 'দৈর্ঘ্য প্রস্থের k গুণ হলে a = kb ধরে সমাধান করা যায়'))
H.append(fm('বর্গক্ষেত্রের পরিসীমা = 4a'))
H.append(fm('আয়তক্ষেত্রের কর্ণ = √(a² + b²)'))
H.append(fm('বর্গক্ষেত্রের কর্ণ = √2 a'))
H.append('<h3>(খ) ক্ষেত্রফল</h3>')
H.append(fm('আয়তক্ষেত্রের ক্ষেত্রফল = a × b', 'দৈর্ঘ্য = ক্ষেত্রফল ÷ প্রস্থ, প্রস্থ = ক্ষেত্রফল ÷ দৈর্ঘ্য'))
H.append(fm('বর্গক্ষেত্রের ক্ষেত্রফল = a²', 'বাহু = √ক্ষেত্রফল'))
H.append(fm('ত্রিভুজক্ষেত্রের ক্ষেত্রফল = ' + fr('1', '2') + ' × ভূমি × উচ্চতা', 'উচ্চতা = 2 × ক্ষেত্রফল ÷ ভূমি'))
H.append('<h3>(গ) রাস্তা বা পথের ক্ষেত্রফল (রাস্তার প্রস্থ d)</h3>')
H.append(fm('বাইরে চারদিকে রাস্তা: (a + 2d)(b + 2d) − ab', 'বর্গক্ষেত্রে: (a + 2d)² − a²'))
H.append(fm('ভিতরে চারদিকে রাস্তা: ab − (a − 2d)(b − 2d)', 'বর্গক্ষেত্রে: a² − (a − 2d)²'))
H.append(fm('মাঝখান দিয়ে আড়াআড়ি দুটি রাস্তা: d·a + d·b − d²', 'দুই রাস্তার সংযোগস্থলের বর্গ (d²) দুবার গোনা হয়, তাই একবার বাদ'))
H.append('<h3>(ঘ) আয়তন ও ধারণক্ষমতা</h3>')
H.append(fm('আয়তাকার ঘনবস্তুর আয়তন = l × b × h'))
H.append(fm('ঘনকের আয়তন = a³'))
H.append(fm('চৌবাচ্চায় পানি (লিটার) = আয়তন (ঘন সে. মি.) ÷ 1000 = আয়তন (ঘনমিটার) × 1000', '১ লিটার পানির ওজন ১ কিলোগ্রাম'))
H.append(fm('বস্তুর ওজন = আয়তন × পানির তুলনায় ভারীত্ব × (১ ঘন সে. মি. পানির ওজন ১ গ্রাম)'))
H.append(fm('বস্তু ডুবালে পানির উচ্চতা বৃদ্ধি = বস্তুর আয়তন ÷ পাত্রের তলার ক্ষেত্রফল'))
H.append(fm('বইয়ের আয়তন = দৈর্ঘ্য × প্রস্থ × (পাতার সংখ্যা × একটি পাতার পুরুত্ব)'))
H.append('<h3>(ঙ) ঘরের দেয়াল, মেঝে ও চৌবাচ্চার তল</h3>')
H.append(fm('চার দেয়ালের ক্ষেত্রফল = 2(l + b) × h'))
H.append(fm('খোলা চৌবাচ্চার ভিতরের তলের ক্ষেত্রফল = 2(l + b)h + lb', 'চার দেয়াল + তলা'))
H.append(fm('দেয়ালের আয়তন = বাইরের মাপের আয়তন − ভিতরের মাপের আয়তন', 'বাইরের দৈর্ঘ্য = ভিতরের দৈর্ঘ্য + 2 × দেয়ালের পুরুত্ব'))
H.append(fm('প্রয়োজনীয় পাথর/টালি/মাদুরের সংখ্যা = মোট ক্ষেত্রফল ÷ একটির ক্ষেত্রফল'))
H.append('<h3>(চ) খরচ ও সময়</h3>')
H.append(fm('মোট খরচ = ক্ষেত্রফল × প্রতি বর্গএককের দর', 'বেড়া দিতে: পরিসীমা × প্রতি মিটারের দর'))
H.append(fm('পানি শূন্য/পূর্ণ করার সময় = পানির আয়তন ÷ প্রতি সেকেন্ডে সরানো পানির আয়তন'))
H.append(fm('দৌড়ের দূরত্ব = এক চক্করের দৈর্ঘ্য × চক্কর সংখ্যা'))
H.append(box('মনে রাখার কৌশল', '<ul><li>হিসাবের আগে সব মাপ একই এককে আনো (মি. ↔ সে. মি.)।</li><li>দৈর্ঘ্যে ১ ধাপ = ১০ গুণ, ক্ষেত্রফলে ১ ধাপ = ১০০ গুণ, আয়তনে ১ ধাপ = ১০০০ গুণ।</li><li>১ মিটার = ১০০ সে. মি., ১ বর্গমিটার = ১০০০০ বর্গ সে. মি., ১ ঘনমিটার = ১০০০০০০ ঘন সে. মি.</li><li>লিটারে উত্তর চাইলে ঘন সে. মি. কে ১০০০ দিয়ে ভাগ করো।</li></ul>', 'o'))

html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
hp = '/tmp/lecture-c8-3.html'; open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        await pg.pdf(path=OUT, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#9a6b00;font-family:sans-serif">অংকবাড়ি+ · ৮ম শ্রেণি গণিত · অধ্যায় ৩: পরিমাপ · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()
asyncio.run(main())
os.makedirs(os.path.join(ROOT, 'www/pdf/study'), exist_ok=True)
shutil.copy(OUT, os.path.join(ROOT, 'www/pdf/study/lecture-c8-3.pdf'))
print('ok', OUT, os.path.getsize(OUT) // 1024, 'KB')
