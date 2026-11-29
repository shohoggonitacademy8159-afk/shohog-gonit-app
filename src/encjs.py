"""প্রশ্নব্যাংকের ফাইল (www/mcq.js, www/sq.js) সংকেতে লেখা: JSON → deflate → XOR (কী-স্ট্রিম) → base64।
ফাইল খুললে প্রশ্ন পড়া যায় না; অ্যাপ www/dec.js দিয়ে চালু হওয়ার সময় খুলে window.SOHOG_* বানায়।
(পুরোপুরি গোপন নয় — অ্যাপের ভেতরেই খোলার নিয়ম আছে — তবে সহজে কপি করা বন্ধ হয়।)"""
import json, zlib, base64, pathlib
SEED = 0x5A17C3B9

def _xor(b: bytes) -> bytes:
    x = SEED; out = bytearray(len(b))
    for i, c in enumerate(b):
        x ^= (x << 13) & 0xFFFFFFFF; x ^= x >> 17; x ^= (x << 5) & 0xFFFFFFFF
        out[i] = c ^ (x & 0xFF)
    return bytes(out)

def encode(obj_map: dict) -> str:
    raw = json.dumps(obj_map, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    co = zlib.compressobj(9, zlib.DEFLATED, -15); comp = co.compress(raw) + co.flush()
    return base64.b64encode(_xor(comp)).decode('ascii')

def write(path, obj_map: dict, note=''):
    pathlib.Path(path).write_text(f'/* {note} — সংকেতে রাখা; src/encjs.py */\nSOHOG_DEC("{encode(obj_map)}");\n', encoding='utf-8')

def decode_file(path) -> dict:
    s = pathlib.Path(path).read_text(encoding='utf-8'); b = s[s.index('SOHOG_DEC("') + 11:s.rindex('")')]
    return json.loads(zlib.decompress(_xor(base64.b64decode(b)), -15).decode('utf-8'))
