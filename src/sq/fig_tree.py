# বইয়ের মতো Probability tree (উপর থেকে নিচে): ধাপের নাম বক্সে, ফলাফল বৃত্তে/ডিম্বাকারে, শাখায় ফলাফলের নাম ও (থাকলে) সম্ভাবনা ভগ্নাংশ।
# N(t, kids, shape, mark): kids = [(শাখার নাম, সম্ভাবনা 'a/b' বা None, শিশু N)]; shape: 'box' | 'circle' | 'oval'; mark=True হলে অনুকূল (মোটা রেখা + ✔)
# বক্স/ডিম্বের মাপ ব্রাউজারে লেখার মাপ দেখে ঠিক হয় (FIT_JS)।
def N(t, kids=(), shape='box', mark=False, w=1): return {'t': t, 'k': list(kids), 's': shape, 'm': mark, 'w': w}   # w: পাতার জন্য কত ঘর জায়গা
def _esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')
def _frac(x, y, s, fs=12, anchor='middle'):
    a, b = s.split('/'); w = max(len(a), len(b))*fs*.6 + 4
    cx = x if anchor == 'middle' else (x + w/2 if anchor == 'start' else x - w/2)
    return (f'<text x="{cx}" y="{y - 3}" font-size="{fs}" text-anchor="middle">{a}</text>'
            f'<line x1="{cx - w/2}" y1="{y}" x2="{cx + w/2}" y2="{y}" stroke="#000" stroke-width="1"/>'
            f'<text x="{cx}" y="{y + fs}" font-size="{fs}" text-anchor="middle">{b}</text>')
def book_tree(root, sp=60, dy=78, fs=13, efs=13, r=21, fw=None, inner_min=34):
    leaves = []; cur = [0.0]
    def walk(n, d):
        n['d'] = d
        if not n['k']: n['x'] = cur[0] + n['w']*sp/2; cur[0] += n['w']*sp; leaves.append(n)
        else:
            for *_, c in n['k']: walk(c, d + 1)
            n['x'] = (n['k'][0][2]['x'] + n['k'][-1][2]['x'])/2
        n['y'] = 24 + d*dy
    walk(root, 0); W = cur[0]; H = max(l['y'] for l in leaves) + r + 22
    o = []
    def half_h(n): return r if n['s'] == 'circle' else (r - 4 if n['s'] == 'oval' else 13)
    def draw(n):
        for i, (nm, pr, c) in enumerate(n['k']):
            x0, y0, x1, y1 = n['x'], n['y'] + half_h(n), c['x'], c['y'] - half_h(c)
            bold = c.get('m') or any(g.get('m') for g in _desc(c))
            o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#000" stroke-width="{2.2 if bold and fw else 1.2}"/>')
            t = .5 if len(n['k']) <= 3 else .42; mx, my = x0 + (x1 - x0)*t, y0 + (y1 - y0)*t
            k = len(n['k']); side = -1 if i < (k - 1)/2 else (1 if i > (k - 1)/2 else 0)
            if pr and abs(mx - x0) < inner_min and len(nm) > 2:   # জায়গা কম, লম্বা নাম: বাবার কাছাকাছি, নাম ও নিচে ভগ্নাংশ বাইরের দিকে
                mx, my = x0 + (x1 - x0)*.3, y0 + (y1 - y0)*.3; anc = "end" if side < 0 else "start"
                o.append(f'<text x="{mx + side*9}" y="{my}" font-size="{efs}" text-anchor="{anc}" font-style="italic">{_esc(nm)}</text>')
                o.append(_frac(mx + side*14, my + 15, pr, fs=11, anchor=anc))
            elif pr:   # নাম বাইরের দিকে, ভগ্নাংশ ভেতরের দিকে
                o.append(f'<text x="{mx + side*10}" y="{my - 4}" font-size="{efs}" text-anchor="{"end" if side < 0 else ("start" if side > 0 else "middle")}" font-style="italic">{_esc(nm)}</text>')
                if abs(mx - x0) >= inner_min: o.append(_frac(mx - side*12, my + 2, pr, fs=11, anchor='start' if side < 0 else ('end' if side > 0 else 'middle')))
                else: o.append(_frac(mx + side*(16 + len(nm)*8), my - 6, pr, fs=11, anchor='end' if side < 0 else 'start'))   # জায়গা কম, ছোট নাম (H/T): নামের পাশে
            else:
                o.append(f'<text x="{mx + (side or 1)*9}" y="{my + 4}" font-size="{efs}" text-anchor="{"end" if side < 0 else "start"}" font-style="italic">{_esc(nm)}</text>')
            draw(c)
        sw = 2.4 if n['m'] else 1.2
        if n['s'] == 'circle':
            o.append(f'<circle cx="{n["x"]}" cy="{n["y"]}" r="{r}" fill="#fff" stroke="#000" stroke-width="{sw}"/>')
            o.append(f'<text x="{n["x"]}" y="{n["y"] + 4.5}" font-size="{fs}" text-anchor="middle" font-style="italic">{_esc(n["t"])}</text>')
        else:
            o.append(f'<g class="fit" data-s="{n["s"]}" data-sw="{sw}"><text x="{n["x"]}" y="{n["y"] + 4.5}" font-size="{fs}" text-anchor="middle">{_esc(n["t"])}</text></g>')
        if n['m']: o.append(f'<text x="{n["x"]}" y="{n["y"] + half_h(n) + 15}" font-size="13" text-anchor="middle">✔</text>')
    draw(root)
    pad = 16   # ডিম্ব/বক্স কিনারায় কেটে না যায়
    return f'<svg width="{W + 2*pad}" height="{H}"><g transform="translate({pad},0)">{"".join(o)}</g></svg>'
def _desc(n):
    out = []
    for *_, c in n['k']: out.append(c); out += _desc(c)
    return out
# ব্রাউজারে চালাতে হবে: বক্স/ডিম্বকে লেখার মাপে আঁকে (লেখার পেছনে সাদা ভরাট)
FIT_JS = """document.querySelectorAll('g.fit').forEach(g=>{const t=g.querySelector('text'),b=t.getBBox(),ns='http://www.w3.org/2000/svg';
let e;if(g.dataset.s==='oval'){e=document.createElementNS(ns,'ellipse');e.setAttribute('cx',b.x+b.width/2);e.setAttribute('cy',b.y+b.height/2);e.setAttribute('rx',b.width/2+11);e.setAttribute('ry',b.height/2+6);}
else{e=document.createElementNS(ns,'rect');e.setAttribute('x',b.x-7);e.setAttribute('y',b.y-4);e.setAttribute('width',b.width+14);e.setAttribute('height',b.height+8);}
e.setAttribute('fill','#fff');e.setAttribute('stroke','#000');e.setAttribute('stroke-width',g.dataset.sw);g.insertBefore(e,t);});"""
