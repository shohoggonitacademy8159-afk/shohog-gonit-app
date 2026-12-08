"""প্রো (নিজস্ব ব্র্যান্ড) লেকচার শীটের জন্য জলছাপ-মাস্ক: www/pdf/lec/<নাম>/wm.png
পাতার ছবিতে "অংকবাড়ি+" জলছাপ আধা-স্বচ্ছ কালো (α ≈ ০.০৯–০.১১) — দেখা মান = আসল × (১ − α)।
মাস্কে রাখা হয় W = ২৫৫ × (১ − α); অ্যাপ প্রো PDF বানানোর সময় প্রতিটি পিক্সেল = দেখা × ২৫৫ / W করে জলছাপ তুলে ফেলে।
জলছাপ শুধু CSS দিয়ে আলাদা করে এঁকে নেওয়া হয় (একই ফন্ট/মাপ/অবস্থান), তারপর প্রতিটি শীটের সাথে মিলিয়ে (প্রয়োজনে Chrome এর shrink-to-fit স্কেল খুঁজে) মাস্ক লেখা হয়।
যে শীটে জলছাপ নেই (পুরোনো রঙিন শীট) সেখানে মাস্ক লেখা হয় না। চালাও: python3 src/lecture/make_wm_masks.py [ফোল্ডার...] (make_pages.sh এর পরে)"""
import os, sys, glob, asyncio, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as nd
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'src/lecture'))
_s = open(os.path.join(ROOT, 'src/lecture/build_c10_12_1.py'), encoding='utf-8').read().split('"""', 2)[2]
exec(_s.split("\nH = ['<div class=\"wm\">")[0])
html = f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wm"><div>অংকবাড়ি<b>+</b></div></div><div style="height:500mm"></div></body></html>'
open('/tmp/wmonly.html', 'w', encoding='utf-8').write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file:///tmp/wmonly.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path='/tmp/wmonly.pdf', format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'})
        await b.close()
asyncio.run(main())
subprocess.run(['pdftoppm', '-r', '130', '-gray', '-f', '2', '-l', '2', '/tmp/wmonly.pdf', '/tmp/wmonly'], check=True)
R = 1 - np.asarray(Image.open(glob.glob('/tmp/wmonly*.pgm')[0]), dtype=np.float32) / 255
TOL = float(os.environ.get('WMTOL', '5'))  # ঘন লেখার শীটে (যেমন c10-10) WMTOL=5.5
def T(s, ty, tx): return nd.affine_transform(R, [1 / s, 1 / s], offset=[-ty / s, -tx / s], order=1)
def err(mx, t):
    m = (t > 0.03) | ((mx < 245) & (mx > 215))
    return float(np.mean(np.abs(mx[m] - 255 * (1 - t[m]))))
def fit(mx):
    best = (err(mx, R), 1, 0, 0)
    if best[0] < TOL: return best
    for s in np.arange(0.80, 1.0, 0.01):
        for dy in range(-30, 31, 6):
            for dx in range(-30, 31, 6):
                ty, tx = 761 - 761 * s + dy, 538 - 538 * s + dx; e = err(mx, T(s, ty, tx))
                if e < best[0]: best = (e, s, ty, tx)
    e, s, ty, tx = best
    for s2 in np.arange(s - 0.01, s + 0.0101, 0.002):
        for ty2 in np.arange(ty - 6, ty + 6.1, 1):
            for tx2 in np.arange(tx - 6, tx + 6.1, 1):
                e2 = err(mx, T(s2, ty2, tx2))
                if e2 < best[0]: best = (e2, s2, ty2, tx2)
    return best
for d in sorted(glob.glob(os.path.join(ROOT, 'www/pdf/lec/*/'))):
    if len(sys.argv) > 1 and os.path.basename(d[:-1]) not in sys.argv[1:]: continue
    n = os.path.basename(d[:-1]); P = sorted(glob.glob(d + 'p*.jpg'))[1:]
    mx = np.stack([np.asarray(Image.open(p).convert('L'), dtype=np.float32) for p in P]).max(0)
    m = R > 0.03
    if np.mean(np.abs(mx[m] - 255)) < 2:
        if os.path.exists(d + 'wm.png'): os.remove(d + 'wm.png')
        print(n, 'জলছাপ নেই'); continue
    e, s, ty, tx = fit(mx)
    if e > TOL: print(n, 'মেলেনি!', e); continue
    a = R if s == 1 else T(s, ty, tx)
    Image.fromarray((255 * (1 - np.clip(a, 0, 0.3))).round().astype(np.uint8)).save(d + 'wm.png', optimize=True)
    print(n, 'মাস্ক', round(e, 1), round(float(s), 3))
