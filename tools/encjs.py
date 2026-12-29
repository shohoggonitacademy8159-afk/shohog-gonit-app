"""প্রশ্নব্যাংকের ফাইল (www/mcq.js, www/sq.js) সংকেতে লেখা: JSON → deflate → XOR (কী-স্ট্রিম) → base64।
ফাইল খুললে প্রশ্ন পড়া যায় না; অ্যাপ www/dec.js দিয়ে চালু হওয়ার সময় খুলে window.SOHOG_* বানায়।
(পুরোপুরি গোপন নয় — অ্যাপের ভেতরেই খোলার নিয়ম আছে — তবে সহজে কপি করা বন্ধ হয়।)"""
import json, re, zlib, base64, pathlib
SEED = 0x5A17C3B9

def _xor(b: bytes) -> bytes:
    x = SEED; out = bytearray(len(b))
    for i, c in enumerate(b):
        x ^= (x << 13) & 0xFFFFFFFF; x ^= x >> 17; x ^= (x << 5) & 0xFFFFFFFF
        out[i] = c ^ (x & 0xFF)
    return bytes(out)

def _absfix(o):
    # পাশাপাশি দুই লাইনে |x| < 5 ধরনের পরম মান থাকলে অ্যাপ সারণি ভাবে; সেখানে | এর বদলে ∣ (U+2223)
    if isinstance(o, dict): return {k: _absfix(v) for k, v in o.items()}
    if isinstance(o, list): return [_absfix(v) for v in o]
    if isinstance(o, str) and '|' in o and '\n' in o:
        L = o.split('\n'); row = [l.count('|') > 0 and not l.strip().startswith('|') and not re.search(r'=|\|\s*\(', l) for l in L]
        for i, l in enumerate(L):
            if row[i] and re.search(r'\|[^|]{1,20}\|\s*[<>≥≤]', l) and ((i and row[i-1]) or (i + 1 < len(L) and row[i+1])): L[i] = l.replace('|', '∣')
        return '\n'.join(L)
    return o

def encode(obj_map: dict) -> str:
    raw = json.dumps(_absfix(obj_map), ensure_ascii=False, separators=(',', ':'))
    raw = re.sub(r'(?<=[A-Z])\\\\(?=[A-Z])', r' \\\\ ', raw)   # সেটের অন্তর A\B → A \ B (ফাঁক ছাড়া থাকলে অ্যাপ \B কে TeX ধরে মুছে ফেলে)
    # ভেক্টরের ভগ্নাংশ (a⃗ + b⃗)/2, a⃗/|a⃗|: অ্যাপের ভগ্নাংশ-ঘরে ⃗ থাকলে লেখা ভেঙে যায়, তাই ভাগ চিহ্ন
    raw = re.sub(r'(\([^()"/\\]*\u20d7[^()"/\\]*\)|\u20d7\|?)/(?=[\w(|√])', r'\1 ÷ ', raw)
    raw = re.sub(r'(?<=[\w)|])/(?=\(?\|?[A-Za-z]{1,2}\u20d7)', ' ÷ ', raw)
    raw = re.sub(r'∫₀\^π/([0-9]) ', r'∫[0→π/\1] ', raw)   # সীমার ঘাতে ভগ্নাংশ ভেঙে যায়
    raw = raw.encode('utf-8')
    co = zlib.compressobj(9, zlib.DEFLATED, -15); comp = co.compress(raw) + co.flush()
    return base64.b64encode(_xor(comp)).decode('ascii')

def write(path, obj_map: dict, note=''):
    pathlib.Path(path).write_text(f'/* {note} — সংকেতে রাখা; src/encjs.py */\nSOHOG_DEC("{encode(obj_map)}");\n', encoding='utf-8')

def decode_file(path) -> dict:
    s = pathlib.Path(path).read_text(encoding='utf-8'); b = s[s.index('SOHOG_DEC("') + 11:s.rindex('")')]
    return json.loads(zlib.decompress(_xor(base64.b64decode(b)), -15).decode('utf-8'))
