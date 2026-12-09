# ৮ম শ্রেণি গণিত অধ্যায় ৭ (সেট) — ভেনচিত্র → www/qimg/c8_7_*.png
# বাংলা লেখা ঠিকভাবে জোড়া লাগাতে SVG কালপুরুষ ফন্টে Chromium (playwright) দিয়ে ছবি তোলা হয়। সাদা-কালো।
import os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'www', 'qimg') + '/'
FONT = 'file://' + os.path.abspath(os.path.join(HERE, '..', 'vendor', 'fonts', 'kalpurush.ttf'))
CSS = f"@font-face{{font-family:K;src:url('{FONT}')}} body{{margin:0;background:#fff}} .w{{display:inline-block;padding:6px}} svg text{{font-family:K,serif}} .it{{font-family:'DejaVu Serif',serif;font-style:italic}}"
def T(x, y, s, fs=18, it=False, w=''): return f'<text x="{x}" y="{y}" font-size="{fs}" text-anchor="middle" dominant-baseline="middle"{" class=it" if it else ""}{f" font-weight={w!r}" if w else ""}>{s}</text>'
HATCH = '<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#888" stroke-width="2.2"/></pattern>' \
        '<clipPath id="ca"><circle cx="175" cy="150" r="105"/></clipPath></defs>'
def venn2(la, lb, ra, rab, rb, out=None, U='U', shade=False, fs=18):
    """ra/rab/rb: প্রতিটি অংশের লেখা (তালিকা হলে লাইন ভাগ)। out: বাইরে (U এর ভেতরে) লেখা।"""
    o = f'<svg width="460" height="{325 if U else 290}">{HATCH}'
    if U: o += '<rect x="8" y="8" width="444" height="309" fill="none" stroke="#000" stroke-width="2"/>' + T(30, 30, U, 20, True) + '<g transform="translate(0,22)">'
    if shade: o += '<circle cx="285" cy="150" r="105" fill="url(#h)" clip-path="url(#ca)"/>'
    o += '<circle cx="175" cy="150" r="105" fill="none" stroke="#000" stroke-width="2.2"/><circle cx="285" cy="150" r="105" fill="none" stroke="#000" stroke-width="2.2"/>'
    o += T(120 if len(la) == 1 else 150, 52 if len(la) == 1 else 30, la, 20, len(la) == 1) + T(340 if len(lb) == 1 else 310, 52 if len(lb) == 1 else 30, lb, 20, len(lb) == 1)
    def blk(x, s):
        ls = s if isinstance(s, list) else [s]; y0 = 150 - (len(ls) - 1) * 13
        return ''.join(T(x, y0 + i * 26, l, fs, w='bold' if shade and x == 230 else '') for i, l in enumerate(ls))
    o += blk(118, ra) + blk(230, rab) + blk(342, rb)
    if out is not None: o += T(410, 268, out, fs)
    return o + ('</g>' if U else '') + '</svg>'
def venn3(lab, reg):
    """reg: a, b, c, ab, ac, bc, abc অংশের লেখা"""
    C = {'P': (185, 150), 'Q': (300, 150), 'R': (242, 245)}; r = 100
    o = '<svg width="490" height="390"><rect x="8" y="8" width="474" height="374" fill="none" stroke="#000" stroke-width="2"/>' + T(32, 32, 'U', 20, True)
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#000" stroke-width="2.2"/>' for x, y in C.values())
    o += T(100, 60, lab[0], 21, True) + T(385, 60, lab[1], 21, True) + T(242, 362, lab[2], 21, True)
    pos = {'a': (140, 120), 'b': (345, 120), 'c': (242, 292), 'ab': (242, 105), 'ac': (178, 215), 'bc': (306, 215), 'abc': (242, 180)}
    for k, (x, y) in pos.items():
        ls = reg.get(k, ''); ls = ls if isinstance(ls, list) else [ls]
        o += ''.join(T(x, y - (len(ls) - 1) * 12 + i * 24, l, 18) for i, l in enumerate(ls))
    return o + '</svg>'
FIG = {}
# ১ (উত্তর): A = {1,2,3,4,6,12}, B = {2,4,6,8,10}; A ∩ B ছায়া
FIG['c8_7_a1'] = venn2('A', 'B', ['1, 3', '12'], ['2, 4', '6'], ['8', '10'], U=None, shade=True)
# ৫ (উত্তর): ফুটবল 30, ক্রিকেট 25, উভয় 10, মোট 50
FIG['c8_7_a5'] = venn2('ফুটবল (F)', 'ক্রিকেট (C)', '20', '10', '15', out='5')
# ৬ (উত্তর): বাংলায় পাস 70%, ইংরেজিতে 80%, উভয়ে 60%
FIG['c8_7_a6'] = venn2('বাংলায় পাস (B)', 'ইংরেজিতে পাস (E)', '10%', '60%', '20%', out='10%')
# ৮ (উত্তর): P = {3,6,9,12,15}, Q = {5,10,15,20}, R = {1,3,5,15}
FIG['c8_7_a8'] = venn3(('P', 'Q', 'R'), {'a': ['6, 9', '12'], 'b': ['10', '20'], 'c': '1', 'ab': '', 'ac': '3', 'bc': '5', 'abc': '15'})
# সংক্ষিপ্ত ১৩: চা 25, কফি 20, উভয় 10, মোট 40
FIG['c8_7_s13'] = venn2('চা', 'কফি', '15', '10', '10', out='5')
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(device_scale_factor=2)
        for k, html in FIG.items():
            pg.set_content(f'<html><head><style>{CSS}</style></head><body><div class="w">{html}</div></body></html>'); pg.wait_for_timeout(300)
            pg.locator('.w').screenshot(path=OUT + k + '.png')
        b.close()
    print('c8_7 figs ok', len(FIG))
