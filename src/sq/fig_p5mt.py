# প্রাথমিক বৃত্তি মডেল টেস্ট–১ (৫ম শ্রেণি গণিত) এর চিত্র → www/qimg/p5mt1_*.png
# বাংলা লেখা ঠিকভাবে জোড়া লাগাতে SVG/HTML কালপুরুষ ফন্টে Chromium (playwright) দিয়ে ছবি তোলা হয়।
import os, math
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'www', 'qimg') + '/'
FONT = 'file://' + os.path.abspath(os.path.join(HERE, '..', 'vendor', 'fonts', 'kalpurush.ttf'))
CSS = f"@font-face{{font-family:K;src:url('{FONT}')}} body{{margin:0;background:#fff;font-family:K,serif}} .w{{display:inline-block;padding:8px}} svg text{{font-family:K}} .it{{font-family:'DejaVu Serif',serif;font-style:italic}}"
P = lambda cx, cy, r, d: (cx + r*math.cos(math.radians(d)), cy - r*math.sin(math.radians(d)))
def L(a, b, w=2): return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#000" stroke-width="{w}"/>'
def T(p, s, dx=0, dy=0, fs=20, it=False): return f'<text x="{p[0]+dx:.1f}" y="{p[1]+dy:.1f}" font-size="{fs}" text-anchor="middle" dominant-baseline="middle"{" class=it" if it else ""}>{s}</text>'
FIG = {}
# ১০ (ক): AB ব্যাস ৫ সে.মি., কেন্দ্র O, জ্যা CD, ব্যাসার্ধ OE
cx, cy, r = 160, 150, 110; A, B, C, D, E = P(cx, cy, r, 180), P(cx, cy, r, 0), P(cx, cy, r, 140), P(cx, cy, r, 60), P(cx, cy, r, -70)
FIG['p5mt1_10a'] = f'<svg width="320" height="300"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#000" stroke-width="2"/>{L(A,B)}{L(C,D)}{L((cx,cy),E)}<circle cx="{cx}" cy="{cy}" r="3.5"/>' \
    + T(A, 'A', -16, 0, it=True) + T(B, 'B', 16, 0, it=True) + T(C, 'C', -10, -14, it=True) + T(D, 'D', 10, -14, it=True) + T(E, 'E', 8, 16, it=True) + T((cx, cy), 'O', 0, -16, it=True) \
    + T((cx - 55, cy), '৫ সে.মি.', 0, 16, 16) + T(((C[0]+D[0])/2, (C[1]+D[1])/2), 'জ্যা', 0, -16, 16) + T(((cx+E[0])/2, (cy+E[1])/2), 'ব্যাসার্ধ', 36, 0, 16) + '</svg>'
# ১০ (অথবা): বর্গ ABCD (বাহু ৪ সে.মি.), কর্ণ AC ও BD
x0, y0, s = 50, 30, 200; A, B, C, D = (x0, y0 + s), (x0 + s, y0 + s), (x0 + s, y0), (x0, y0)
rm = ''.join(f'<polyline points="{v[0]+dx*16},{v[1]} {v[0]+dx*16},{v[1]+dy*16} {v[0]},{v[1]+dy*16}" fill="none" stroke="#000" stroke-width="1.5"/>' for v, dx, dy in [(A, 1, -1), (B, -1, -1), (C, -1, 1), (D, 1, 1)])
FIG['p5mt1_10b'] = f'<svg width="300" height="290">{L(A,B)}{L(B,C)}{L(C,D)}{L(D,A)}{L(A,C,1.6)}{L(B,D,1.6)}{rm}' + T(A, 'A', -14, 10, it=True) + T(B, 'B', 14, 10, it=True) + T(C, 'C', 14, -8, it=True) + T(D, 'D', -14, -8, it=True) + T((x0 + s/2, y0 + s/2), 'O', 0, -18, it=True) + T((x0 + s/2, y0 + s), '৪ সে.মি.', 0, 20, 16) + '</svg>'
# ১১ (উত্তর): ট্যালি সারণি ও স্তম্ভলেখ
fr = [('আম', 12), ('কাঁঠাল', 5), ('লিচু', 8), ('কলা', 5)]; BD = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
def tally(n):
    g, r_ = divmod(n, 5); o = ''; x = 6
    for _ in range(g): o += ''.join(L((x + k*9, 6), (x + k*9, 34), 2) for k in range(4)) + L((x - 5, 30), (x + 32, 10), 2); x += 52
    o += ''.join(L((x + k*9, 6), (x + k*9, 34), 2) for k in range(r_)); return f'<svg width="170" height="40">{o}</svg>'
rows = ''.join(f'<tr><td>{nm}</td><td style="text-align:left">{tally(n)}</td><td>{str(n).translate(BD)}</td></tr>' for nm, n in fr)
FIG['p5mt1_11a'] = f'<table style="border-collapse:collapse;font-size:20px" border="1" cellpadding="6"><tr><th>ফলের নাম</th><th>ট্যালি চিহ্ন</th><th>শিক্ষার্থীর সংখ্যা</th></tr>{rows}<tr><th colspan="2">মোট</th><th>৩০</th></tr></table>'
W, H, ox, oy, sc = 420, 300, 70, 250, 15; bars = ''
for i, (nm, n) in enumerate(fr):
    x = ox + 30 + i*85; bars += f'<rect x="{x}" y="{oy - n*sc}" width="44" height="{n*sc}" fill="#ddd" stroke="#000" stroke-width="1.6"/>' + T((x + 22, oy), nm, 0, 18, 17) + T((x + 22, oy - n*sc), str(n).translate(BD), 0, -12, 15)
grid = ''.join(L((ox, oy - v*sc), (W - 10, oy - v*sc), .5).replace('#000', '#bbb') + T((ox, oy - v*sc), str(v).translate(BD), -16, 0, 14) for v in range(0, 15, 2))
FIG['p5mt1_11b'] = f'<svg width="{W}" height="{H+40}">{grid}{L((ox, oy), (W - 10, oy))}{L((ox, oy), (ox, 20))}{bars}' + T((W/2 + 30, oy + 46), 'প্রিয় ফল', 0, 0, 16) + f'<text x="18" y="{oy/2+20}" font-size="16" text-anchor="middle" transform="rotate(-90 18 {oy/2+20})">শিক্ষার্থীর সংখ্যা</text></svg>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(device_scale_factor=2)
    for k, html in FIG.items():
        pg.set_content(f'<html><head><style>{CSS}</style></head><body><div class="w">{html}</div></body></html>'); pg.wait_for_timeout(300)
        pg.locator('.w').screenshot(path=OUT + k + '.png')
    b.close()
print('p5mt1 figs ok')
