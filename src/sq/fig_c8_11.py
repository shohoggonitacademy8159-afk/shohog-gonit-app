# ৮ম শ্রেণি গণিত অধ্যায় ১১ (তথ্য ও উপাত্ত) — সৃজনশীলের চিত্র ও সারণি → www/qimg/c8_11_*.png
# বাংলা লেখা ঠিকভাবে জোড়া লাগাতে SVG/HTML কালপুরুষ ফন্টে Chromium (playwright) দিয়ে ছবি তোলা হয়। সাদা-কালো।
import os, math
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'www', 'qimg') + '/'
FONT = 'file://' + os.path.abspath(os.path.join(HERE, '..', 'vendor', 'fonts', 'kalpurush.ttf'))
CSS = (f"@font-face{{font-family:K;src:url('{FONT}')}} body{{margin:0;background:#fff;font-family:K,serif}} .w{{display:inline-block;padding:8px}} svg text{{font-family:K}}"
       " table{border-collapse:collapse;font-size:19px} td,th{border:1.5px solid #000;padding:5px 12px;text-align:center} th{background:#eee}")
def L(a, b, w=2, c='#000', dash=''): return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray={dash!r}" if dash else ""}/>'
def T(p, s, dx=0, dy=0, fs=16, anc='middle', rot=None):
    r = f' transform="rotate({rot} {p[0]+dx:.1f} {p[1]+dy:.1f})"' if rot is not None else ''
    return f'<text x="{p[0]+dx:.1f}" y="{p[1]+dy:.1f}" font-size="{fs}" text-anchor="{anc}" dominant-baseline="middle"{r}>{s}</text>'
def table(head, rows, foot=None):
    h = ''.join(f'<th>{x}</th>' for x in head); b = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows)
    f = '<tr>' + ''.join(f'<th>{x}</th>' for x in foot) + '</tr>' if foot else ''
    return f'<table><tr>{h}</tr>{b}{f}</table>'
def hist(bounds, freq, xl, yl, ymax, ystep, poly=False):
    """bounds: শ্রেণিসীমানা (n+1), freq: গণসংখ্যা (n)। poly=True হলে গণসংখ্যা বহুভুজ (দুই পাশে শূন্য শ্রেণির মধ্যবিন্দু পর্যন্ত)"""
    h = bounds[1] - bounds[0]; xs = ([bounds[0] - h] if poly else []) + list(bounds) + ([bounds[-1] + h] if poly else [])
    x0v = xs[0] - h * .6; x1v = xs[-1] + h * .3; ox, oy, W, Hh = 70, 300, 520, 270
    X = lambda v: ox + (v - x0v) / (x1v - x0v) * (W - ox - 10); Y = lambda v: oy - v / ymax * Hh
    o = ''.join(L((ox, Y(v)), (W - 10, Y(v)), .6, '#bbb') + T((ox, Y(v)), v, -12, 0, 14, 'end') for v in range(0, ymax + 1, ystep))
    for i, f in enumerate(freq):
        a, b = X(bounds[i]), X(bounds[i + 1]); o += f'<rect x="{a:.1f}" y="{Y(f):.1f}" width="{b-a:.1f}" height="{oy-Y(f):.1f}" fill="#e2e2e2" stroke="#000" stroke-width="1.6"/>'
        if not poly: o += T(((a + b) / 2, Y(f)), f, 0, -11, 15)
    for v in xs if poly else bounds: o += T((X(v), oy), v, 0, 16, 14) + L((X(v), oy), (X(v), oy + 5), 1.4)
    if poly:
        pts = [(X(bounds[0] - h / 2), oy)] + [(X((bounds[i] + bounds[i + 1]) / 2), Y(f)) for i, f in enumerate(freq)] + [(X(bounds[-1] + h / 2), oy)]
        o += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="#000" stroke-width="2.4"/>' + ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>' for x, y in pts)
    # অক্ষের শুরুতে ভাঙা চিহ্ন (মূলবিন্দু থেকে প্রথম সীমানা পর্যন্ত বাদ)
    zz = f'<polyline points="{ox+8},{oy} {ox+13},{oy-7} {ox+20},{oy+7} {ox+25},{oy}" fill="#fff" stroke="#000" stroke-width="1.6"/>'
    return (f'<svg width="{W}" height="{oy+58}">{o}{L((ox, oy), (W - 10, oy))}{L((ox, oy), (ox, 18))}{zz}'
            + T(((ox + W) / 2, oy + 42), xl, 0, 0, 16) + T((20, oy / 2 + 20), yl, 0, 0, 16, rot=-90) + '</svg>')
def pie(items, R=130, title=''):
    cx, cy = 250, 190; o = ''; a0 = 90; pat = ['#fff', '#d4d4d4', '#9e9e9e', '#ececec', '#bdbdbd', '#f5f5f5']
    for i, it in enumerate(items):
        nm, deg = it[0], it[1]; lab = it[2] if len(it) > 2 else f'{deg}°'
        a1 = a0 - deg; p0 = (cx + R * math.cos(math.radians(a0)), cy - R * math.sin(math.radians(a0))); p1 = (cx + R * math.cos(math.radians(a1)), cy - R * math.sin(math.radians(a1)))
        o += f'<path d="M{cx},{cy} L{p0[0]:.1f},{p0[1]:.1f} A{R},{R} 0 {1 if deg > 180 else 0} 1 {p1[0]:.1f},{p1[1]:.1f} Z" fill="{pat[i % 6]}" stroke="#000" stroke-width="1.8"/>'
        am = math.radians((a0 + a1) / 2); rr = R * .62 if deg >= 45 else R + 40; o += T((cx + rr * math.cos(am), cy - rr * math.sin(am)), nm, 0, -9, 15) + T((cx + rr * math.cos(am), cy - rr * math.sin(am)), lab, 0, 10, 15)
        a0 = a1
    return f'<svg width="500" height="{2*cy+(20 if title else 0)}">{o}' + (T((cx, 2 * cy), title, 0, 0, 16) if title else '') + '</svg>'
FIG = {}
# ১ (উত্তর): গণসংখ্যা নিবেশন সারণি + আয়তলেখ
cls = ['41 − 45', '46 − 50', '51 − 55', '56 − 60', '61 − 65', '66 − 70']; f1 = [3, 5, 6, 7, 5, 4]
tal = lambda n: '<span style="font-family:DejaVu Sans;letter-spacing:1px">' + ('<s>||||</s> ' * (n // 5)) + '|' * (n % 5) + '</span>'
FIG['c8_11_a1t'] = table(['শ্রেণিব্যাপ্তি', 'ট্যালি চিহ্ন', 'গণসংখ্যা'], [[c, tal(f), f] for c, f in zip(cls, f1)], ['', 'মোট', 30])
FIG['c8_11_a1h'] = hist([40.5, 45.5, 50.5, 55.5, 60.5, 65.5, 70.5], f1, 'প্রাপ্ত নম্বর (শ্রেণিসীমানা)', 'গণসংখ্যা', 8, 1)
# ৩ (উত্তর): পাই চিত্র (পরিবারের ব্যয়)
FIG['c8_11_a3'] = pie([('খাদ্য', 120), ('শিক্ষা', 60), ('বাসাভাড়া', 90), ('চিকিৎসা', 30), ('অন্যান্য', 60)], title='পরিবারের মাসিক ব্যয়ের পাই চিত্র')
# ৪ (উদ্দীপক): শ্রেণিবিন্যস্ত সারণি; (উত্তর) মধ্যবিন্দু, ক্রমযোজিত ও fx
c4 = ['30 − 39', '40 − 49', '50 − 59', '60 − 69', '70 − 79', '80 − 89']; f4 = [4, 7, 12, 9, 5, 3]; m4 = [34.5, 44.5, 54.5, 64.5, 74.5, 84.5]
FIG['c8_11_q4'] = table(['নম্বর (শ্রেণিব্যাপ্তি)', 'শিক্ষার্থীর সংখ্যা'], [[c, f] for c, f in zip(c4, f4)], ['মোট', 40])
cum = [sum(f4[:i + 1]) for i in range(6)]
FIG['c8_11_a4b'] = table(['শ্রেণিব্যাপ্তি', 'গণসংখ্যা', 'ক্রমযোজিত গণসংখ্যা'], [[c, f, k] for c, f, k in zip(c4, f4, cum)])
fx = lambda a, b: f'{a*b:g}'
FIG['c8_11_a4c'] = table(['শ্রেণিব্যাপ্তি', 'মধ্যবিন্দু (xᵢ)', 'গণসংখ্যা (fᵢ)', 'fᵢxᵢ'], [[c, f'{m:g}', f, fx(m, f)] for c, m, f in zip(c4, m4, f4)], ['', 'মোট', 'n = 40', 'Σfᵢxᵢ = 2310'])
# ৫ (উদ্দীপক): আয়তলেখ; (উত্তর) গণসংখ্যা বহুভুজ ও সারণি
f5 = [5, 8, 12, 10, 5]; b5 = [20.5, 30.5, 40.5, 50.5, 60.5, 70.5]
FIG['c8_11_q5'] = hist(b5, f5, 'দৈনিক টিফিন খরচ (টাকা)', 'শিক্ষার্থীর সংখ্যা', 14, 2)
FIG['c8_11_a5'] = hist(b5, f5, 'দৈনিক টিফিন খরচ (টাকা)', 'শিক্ষার্থীর সংখ্যা', 14, 2, poly=True)
c5 = ['21 − 30', '31 − 40', '41 − 50', '51 − 60', '61 − 70']; m5 = [25.5, 35.5, 45.5, 55.5, 65.5]
FIG['c8_11_a5t'] = table(['শ্রেণিব্যাপ্তি', 'মধ্যবিন্দু (xᵢ)', 'গণসংখ্যা (fᵢ)', 'fᵢxᵢ'], [[c, f'{m:g}', f, fx(m, f)] for c, m, f in zip(c5, m5, f5)], ['', 'মোট', 'n = 40', 'Σfᵢxᵢ = 1840'])
# ৬ (উদ্দীপক): প্রিয় খেলার পাই চিত্র (কোণ অজানা x)
FIG['c8_11_q6'] = pie([('ফুটবল', 110), ('ক্রিকেট', 130), ('হকি', 30), ('ব্যাডমিন্টন', 30, 'x°'), ('দাবা', 60, '2x°')], title='720 জন শিক্ষার্থীর প্রিয় খেলা')
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(device_scale_factor=2)
        for k, html in FIG.items():
            pg.set_content(f'<html><head><style>{CSS}</style></head><body><div class="w">{html}</div></body></html>'); pg.wait_for_timeout(300)
            pg.locator('.w').screenshot(path=OUT + k + '.png')
        b.close()
    print('c8_11 figs ok', len(FIG))
