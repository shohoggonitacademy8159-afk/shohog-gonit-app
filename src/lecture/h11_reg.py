"""LECTURES.h11 এ অনুশীলনীর শীট যোগ/হালনাগাদ (wd:1 = Word ফাইল আছে)। ব্যবহার: python3 src/lecture/h11_reg.py <কোড> "<শিরোনাম>" ...জোড়ায় জোড়ায়
যেমন: h11_reg.py 1A "ম্যাট্রিক্স — অনুশীলনী ১(A) (...)" 1B "..." — পৃষ্ঠা ও KB PDF থেকে নেওয়া হয়।"""
import os, re, sys, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, 'src/app-source.html'); s = open(P, encoding='utf-8').read()
i = s.index('const LECTURES='); j = s.index('};\n', i) + 1
L = s[i:j]
args = sys.argv[1:]
for code, title in zip(args[::2], args[1::2]):
    f = f'lecture-h11-{code}.pdf'; pdf = os.path.join(ROOT, 'src/lecture/pdf', f)
    pages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    kb = os.path.getsize(pdf) // 1024; ch = re.match(r'\d+', code).group(0)
    ent = f"{{f:'{f}',t:'{title}',p:{pages},kb:{kb},wd:1}}"
    if f"f:'{f}'" in L:
        L = re.sub(r"\{f:'" + re.escape(f) + r"'[^}]*\}", ent, L)
    else:
        hm = re.search(r'h11:\{', L)
        if not hm: L = L[:-2] + ',h11:{}}'; hm = re.search(r'h11:\{', L)
        k0 = hm.end(); depth = 1; k = k0
        while depth: depth += {'{': 1, '}': -1}.get(L[k], 0); k += 1
        body = L[k0:k - 1]
        cm = re.search(r'(^|,)' + ch + r':\[', body)
        if cm:
            # অনুশীলনীর শীটগুলো ক্রমানুসারে, অধ্যায়ের পুরো শীটের আগে
            st = cm.end(); en = body.index(']', st)
            items = re.findall(r'\{[^}]*\}', body[st:en])
            ex = [x for x in items if re.search(r"lecture-h11-\d+[A-Z]\.pdf", x)] + [ent]
            ex.sort(key=lambda x: re.search(r"lecture-h11-\d+([A-Z])\.pdf", x).group(1))
            rest = [x for x in items if not re.search(r"lecture-h11-\d+[A-Z]\.pdf", x)]
            body = body[:st] + ','.join(ex + rest) + body[en:]
        else:
            parts = [x for x in [body] if x] + [f'{ch}:[{ent}]']
            body = ','.join(parts)
        L = L[:k0] + body + L[k - 1:]
    print(code, pages, 'পৃষ্ঠা', kb, 'KB')
s = s[:i] + L + s[j:]
open(P, 'w', encoding='utf-8').write(s)
