#!/usr/bin/env python3
"""প্রশ্ন নিজে থেকে অ্যাপে পাঠানো (অ্যাপ আপডেট ছাড়া) — `npm run build` শেষে চলে।
www/mcq.js ও www/sq.js কে বিষয় ধরে ছোট টুকরায় ভাগ করে:
  www/qd/index.json   {v: বিল্ড নম্বর, code: অ্যাপের কোডের ছাপ, imgs: চিত্র-তালিকার ছাপ, q: {'MCQ.c10h': ছাপ, …}}
  www/qd/<ছাপ>.txt     প্রতিটি টুকরা (encjs-এর মতো সংকেতে)
  www/qd/i-<ছাপ>.json  চিত্রের তালিকা {নাম: ছাপ}
  www/qd.js            এই সংস্করণের সাথে আসা প্রশ্নের ছাপ (অ্যাপ এর সাথে index.json মেলায়; src/part_qd.js)
qd/ ফোল্ডার শুধু ওয়েবসাইটে থাকে; APK ও OTA বান্ডেলে যায় শুধু qd.js।"""
import hashlib, json, os, pathlib, shutil, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent; www = root/'www'; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import encjs
H = lambda b, n=12: hashlib.sha256(b).hexdigest()[:n]
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
out = www/'qd'
if out.exists(): shutil.rmtree(out)
out.mkdir()
q = {}
for f in ('mcq.js', 'sq.js'):
    for name, val in encjs.decode_file(www/f).items():
        k = name.replace('SOHOG_', '')
        for cid, part in (val.items() if isinstance(val, dict) else [('', val)]):
            key = f'{k}.{cid}' if cid else k; h = H((key + J(part)).encode()); q[key] = h
            (out/f'{h}.txt').write_text(encjs.encode({'SOHOG_QDX': {'k': k, 'c': cid, 'd': part}}), encoding='utf-8')
imgs = {p.name: H(p.read_bytes(), 6) for p in sorted((www/'qimg').iterdir()) if p.is_file()}
ih = H(J(imgs).encode()); (out/f'i-{ih}.json').write_text(J(imgs), encoding='utf-8')
skip = {'build.js', 'qd.js', 'mcq.js', 'sq.js'}; c = hashlib.sha256()
for p in sorted(www.rglob('*')):   # কোডের ছাপ: প্রশ্ন, চিত্র ও শুধু-অনলাইন ফাইল বাদে সব
    r = p.relative_to(www).as_posix()
    if p.is_file() and r not in skip and r.split('/')[0] not in ('qd', 'qimg', 'pdf', 'ota') and not r.startswith('_'): c.update(r.encode() + b'\0' + p.read_bytes())
c.update(subprocess.run(['bash', str(root/'scripts/native-fp.sh')], capture_output=True).stdout)
v = int(os.environ.get('GITHUB_RUN_NUMBER') or 0); code = c.hexdigest()[:12]
(out/'index.json').write_text(J({'v': v, 'code': code, 'imgs': ih, 'q': q}), encoding='utf-8')
(www/'qd.js').write_text('/* src/qd_build.py */window.SOHOG_QD=' + J({'v': v, 'code': code, 'imgs': ih, 'q': q, 'i': imgs}) + ';\n', encoding='utf-8')
print('qd:', len(q), 'টুকরা,', len(imgs), 'চিত্র, code', code, 'v', v)
