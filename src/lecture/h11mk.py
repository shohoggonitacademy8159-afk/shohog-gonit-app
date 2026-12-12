"""লেকচার শীটের ছোট মার্কআপ → (ক) PDF-এর HTML, (খ) Word (.docx, ম্যাট্রিক্স/ভগ্নাংশ Word-এর নিজস্ব সমীকরণে)।
মার্কআপ: **মোটা**, $গণিত$; গণিতের ভেতরে \\f{লব}{হর}, \\m{a, b; c, d} (ম্যাট্রিক্স), \\d{a, b; c, d} (নির্ণায়ক)।"""
import re, html as _h

SUP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁻ᵀᵗⁱʲⁿᵏ⁺ᐟˣʰˢᶠ⁽⁾ᵍᵃᵐᶻᵇᶜᵒ', '0123456789−Ttijnk+/xhsf()gamzbco'))
SUB = dict(zip('₀₁₂₃₄₅₆₇₈₉ᵢⱼₙₘₓᵣₚₐ', '0123456789ijnmxrpa'))
FNSPLIT = re.compile(r'(cosec|cos|sin|tan|cot|sec|log|ln)')
UPRIGHT = {'adj', 'det', 'Det', 'tr', 'Tr', 'sin', 'cos', 'tan', 'cot', 'sec', 'cosec', 'log', 'ln', 'lim', 'max', 'min', 'arg', 'cm', 'km', 'kg'}

# ---------- পার্সার ----------
def _brace(s, i):
    """s[i] == '{' → মিলানো '}' এর সূচক"""
    d = 0
    for j in range(i, len(s)):
        if s[j] == '{': d += 1
        elif s[j] == '}':
            d -= 1
            if d == 0: return j
    raise ValueError('বন্ধনী মেলেনি: ' + s)
def _split(s, ch):
    out, d, cur = [], 0, ''
    for c in s:
        if c == '{': d += 1
        elif c == '}': d -= 1
        if c == ch and d == 0: out.append(cur); cur = ''
        else: cur += c
    out.append(cur); return out
def pmath(s):
    """গণিতের লেখা → নোড: ('mt', লেখা) | ('f', নোড, নোড) | ('mx', 'm'|'d', সারি[[নোড]])"""
    out, i, buf = [], 0, ''
    while i < len(s):
        if s.startswith('\\f{', i):
            if buf: out.append(('mt', buf)); buf = ''
            j = _brace(s, i + 2); k = _brace(s, j + 1)
            out.append(('f', pmath(s[i + 3:j]), pmath(s[j + 2:k]))); i = k + 1
        elif s.startswith('\\I{', i):
            if buf: out.append(('mt', buf)); buf = ''
            j = _brace(s, i + 2); k2 = _brace(s, j + 1)
            out.append(('int', pmath(s[i + 3:j]), pmath(s[j + 2:k2]))); i = k2 + 1
        elif s.startswith('\\L{', i):
            if buf: out.append(('mt', buf)); buf = ''
            j = _brace(s, i + 2); out.append(('lim', pmath(s[i + 3:j]))); i = j + 1
        elif s.startswith('\\v{', i) or s.startswith('\\h{', i):
            if buf: out.append(('mt', buf)); buf = ''
            j = _brace(s, i + 2); out.append(('acc', s[i + 1], pmath(s[i + 3:j]))); i = j + 1
        elif s.startswith('\\m{', i) or s.startswith('\\d{', i):
            if buf: out.append(('mt', buf)); buf = ''
            j = _brace(s, i + 2); body = s[i + 3:j]
            rows = [[pmath(c.strip()) for c in _split(r, ',')] for r in _split(body, ';')]
            assert len({len(r) for r in rows}) == 1, body
            out.append(('mx', s[i + 1], rows)); i = j + 1
        else: buf += s[i]; i += 1
    if buf: out.append(('mt', buf))
    return out
def parse(s):
    """সাধারণ লেখা → নোড: ('t', লেখা, মোটা?) | ('math', নোড)"""
    out = []
    for k, part in enumerate(re.split(r'(\$[^$]*\$)', s)):
        if part.startswith('$') and part.endswith('$') and len(part) > 1: out.append(('math', pmath(part[1:-1])))
        else:
            for q, t in enumerate(part.split('**')):
                if t: out.append(('t', t, q % 2 == 1))
    return out

# ---------- HTML ----------
def _supsub_html(t):
    t = t.replace('′', '<span class="pr">′</span>').replace('″', '<span class="pr">″</span>')
    t = re.sub('[' + ''.join(SUP) + ']+', lambda mo: '<sup>' + ''.join(SUP[c] for c in mo.group(0)) + '</sup>', t)
    return re.sub('[' + ''.join(SUB) + ']+', lambda mo: '<sub>' + ''.join(SUB[c] for c in mo.group(0)) + '</sub>', t)
def _mt_html(t):
    t = _h.escape(t, quote=False)
    def it(mo):
        w = mo.group(0)
        if w in UPRIGHT: return w
        return ''.join(p_ if p_ in UPRIGHT else ''.join(f'<i>{c}</i>' for c in p_) for p_ in FNSPLIT.split(w) if p_)
    t = re.sub(r'(?<![&A-Za-z])[A-Za-z]+(?![A-Za-z;])', it, t)
    return _supsub_html(t)
def _mh(nodes):
    o = ''
    for n in nodes:
        if n[0] == 'mt': o += _mt_html(n[1])
        elif n[0] == 'f': o += f'<span class="fr"><span>{_mh(n[1])}</span><span>{_mh(n[2])}</span></span>'
        elif n[0] == 'int': o += f'<span class="int"><span class="is">∫</span><span class="il"><span>{_mh(n[2])}</span><span>{_mh(n[1])}</span></span></span>'
        elif n[0] == 'lim': o += f'<span class="lim"><span class="lt">lim</span><span class="lb">{_mh(n[1])}</span></span>'
        elif n[0] == 'acc': o += f'<span class="acc {"av" if n[1] == "v" else "ah"}"><span class="ak">{"→" if n[1] == "v" else "^"}</span><span>{_mh(n[2])}</span></span>'
        else:
            k, rows = n[1], n[2]
            cells = ''.join(f'<span>{_mh(c)}</span>' for r in rows for c in r)
            o += f'<span class="mx {"b" if k == "m" else "d"}"><span class="g" style="grid-template-columns:repeat({len(rows[0])},auto)">{cells}</span></span>'
    return o
def to_html(s):
    if '\n' in s: return '<br>'.join(to_html(z) for z in s.split('\n'))
    o = ''
    for n in parse(s):
        if n[0] == 't':
            t = _supsub_html(_h.escape(n[1], quote=False))
            o += f'<b>{t}</b>' if n[2] else t
        else: o += f'<span class="m">{_mh(n[1])}</span>'
    return o
MX_CSS = '''
.mx{display:inline-flex;align-items:stretch;vertical-align:middle;margin:2px 3px;line-height:1.3}
.mx .g{display:grid;gap:0 14px;padding:1px 6px;justify-items:center;align-items:center}
.mx::before,.mx::after{content:'';flex:0 0 5px;border:1.3px solid currentColor}
.mx.b::before{border-right:none}.mx.b::after{border-left:none}
.mx.d::before,.mx.d::after{flex:0 0 0;border-width:0 0 0 1.3px}
.mx .fr{font-size:.95em}
.dl{margin:3px 0 3px 10px}
.pr{font-style:normal;margin-left:.14em}
.int{display:inline-flex;align-items:center;vertical-align:middle;margin-right:.18em;margin-left:.06em}
.int .is{font-size:1.6em;line-height:1}
.int .il{display:inline-flex;flex-direction:column;justify-content:space-between;font-size:.62em;line-height:1.05;margin-left:.08em;align-self:stretch;padding:.1em 0}
.lim{display:inline-table;text-align:center;margin-right:2px}
.lim .lt{display:table-row;line-height:1.1}
.lim .lb{display:table-row;font-size:.62em;line-height:1.1}
.acc{display:inline-block;text-align:center;line-height:1.05;vertical-align:baseline}
.acc .ak{display:block;font-size:.7em;line-height:.62;height:.62em;font-style:normal;overflow:visible}
.acc.ah .ak{font-size:.72em;line-height:.7;height:.5em}
'''

# ---------- DOCX (OMML) ----------
FONT = 'Kalpurush'
def _x(t): return _h.escape(t, quote=False)
def rpr(b=False, i=False, sz=None, va=None, color=None):
    o = f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}" w:eastAsia="{FONT}"/>'
    if b: o += '<w:b/><w:bCs/>'
    if i: o += '<w:i/><w:iCs/>'
    if color: o += f'<w:color w:val="{color}"/>'
    if sz: o += f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
    if va: o += f'<w:vertAlign w:val="{va}"/>'
    return '<w:rPr>' + o + '</w:rPr>'
def wr(t, **k): return f'<w:r>{rpr(**k)}<w:t xml:space="preserve">{_x(t)}</w:t></w:r>'
def _runs_text(t, b=False, it=False, sz=None, color=None):
    """লেখা → w:r; ঊর্ধ্ব/নিম্নলিপি অক্ষর আলাদা রানে"""
    o = ''
    for mo in re.finditer('([' + ''.join(SUP) + ']+)|([' + ''.join(SUB) + ']+)|([^' + ''.join(SUP) + ''.join(SUB) + ']+)', t):
        if mo.group(1): o += wr(''.join(SUP[c] for c in mo.group(1)), b=b, i=False, sz=sz, va='superscript', color=color)
        elif mo.group(2): o += wr(''.join(SUB[c] for c in mo.group(2)), b=b, i=it, sz=sz, va='subscript', color=color)
        else: o += wr(mo.group(3), b=b, i=it, sz=sz, color=color)
    return o
def _mt_runs(t, b=False, sz=None, color=None):
    """গণিতের লেখা (সমীকরণের বাইরে): একক ইংরেজি বর্ণ ইটালিক"""
    o = ''
    for mo in re.finditer(r'[A-Za-z]+|[^A-Za-z]+', t):
        w = mo.group(0)
        if not re.match('[A-Za-z]', w) or w in UPRIGHT: o += _runs_text(w, b=b, it=False, sz=sz, color=color); continue
        for p_ in FNSPLIT.split(w):
            if p_: o += _runs_text(p_, b=b, it=p_ not in UPRIGHT, sz=sz, color=color)
    return o
def _mr(t, it=False, sz=None, b=False):
    pr = f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>' + ('<w:b/>' if b else '') + ('<w:i/>' if it else '') + (f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>' if sz else '')
    return f'<m:r><m:rPr><m:nor/></m:rPr><w:rPr>{pr}</w:rPr><m:t xml:space="preserve">{_x(t)}</m:t></m:r>'
def _om_plain(t, sz, b):
    o = ''
    for mo in re.finditer(r'[A-Za-z]+|[^A-Za-z]+', t):
        w = mo.group(0)
        if not re.match('[A-Za-z]', w) or w in UPRIGHT: o += _mr(w, it=False, sz=sz, b=b); continue
        for p_ in FNSPLIT.split(w):
            if p_: o += _mr(p_, it=p_ not in UPRIGHT, sz=sz, b=b)
    return o
def _om_text(t, sz, b):
    """সমীকরণের ভেতরে বন্ধনী ( ) কে Word-এর নিজস্ব বন্ধনী (m:d) বানাই — LibreOffice-এও ঠিক দেখায়"""
    out, i = '', 0
    while i < len(t):
        if t[i] == '(':
            d = 0
            for j in range(i, len(t)):
                d += t[j] == '('; d -= t[j] == ')'
                if d == 0: break
            if d == 0:
                out += f'<m:d><m:dPr><m:ctrlPr/></m:dPr><m:e>{_om_text(t[i + 1:j], sz, b) or _mr(" ", sz=sz)}</m:e></m:d>'; i = j + 1; continue
        k = i + 1
        while k < len(t) and t[k] != '(': k += 1
        out += _om_plain(t[i:k], sz, b); i = k
    return out
def _om(nodes, sz, b=False):
    o = ''
    for n in nodes:
        if n[0] == 'mt': o += _om_text(n[1], sz, b)
        elif n[0] == 'int': o += f'<m:nary><m:naryPr><m:chr m:val="∫"/><m:limLoc m:val="subSup"/></m:naryPr><m:sub>{_om(n[1], sz, b) or _mr(" ", sz=sz)}</m:sub><m:sup>{_om(n[2], sz, b) or _mr(" ", sz=sz)}</m:sup><m:e>{_mr(" ", sz=sz)}</m:e></m:nary>'
        elif n[0] == 'lim': o += f'<m:func><m:fName><m:limLow><m:e>{_mr("lim", sz=sz, b=b)}</m:e><m:lim>{_om(n[1], sz, b)}</m:lim></m:limLow></m:fName><m:e>{_mr(" ", sz=sz)}</m:e></m:func>'
        elif n[0] == 'acc': o += f'<m:acc><m:accPr><m:chr m:val="{"⃗" if n[1] == "v" else "̂"}"/></m:accPr><m:e>{_om(n[2], sz, b)}</m:e></m:acc>'
        elif n[0] == 'f': o += f'<m:f><m:num>{_om(n[1], sz, b) or _mr(" ", sz=sz)}</m:num><m:den>{_om(n[2], sz, b) or _mr(" ", sz=sz)}</m:den></m:f>'
        else:
            k, rows = n[1], n[2]; nc = len(rows[0])
            beg, end = ('[', ']') if k == 'm' else ('|', '|')
            mrs = ''.join('<m:mr>' + ''.join(f'<m:e>{_om(c, sz, b) or _mr(" ", sz=sz)}</m:e>' for c in r) + '</m:mr>' for r in rows)
            o += (f'<m:d><m:dPr><m:begChr m:val="{beg}"/><m:endChr m:val="{end}"/></m:dPr><m:e><m:m><m:mPr><m:mcs><m:mc><m:mcPr><m:count m:val="{nc}"/>'
                  f'<m:mcJc m:val="center"/></m:mcPr></m:mc></m:mcs></m:mPr>{mrs}</m:m></m:e></m:d>').replace('<m:mPr><m:mcs>', '<m:mPr><m:cGpRule m:val="3"/><m:cGp m:val="10"/><m:mcs>')
    return o
def to_runs(s, b=False, sz=None, color=None):
    if '\n' in s: return '<w:r><w:br/></w:r>'.join(to_runs(z, b, sz, color) for z in s.split('\n'))
    o = ''
    for n in parse(s):
        if n[0] == 't': o += _runs_text(n[1], b=b or n[2], sz=sz, color=color)
        else:
            for m in n[1]:
                if m[0] == 'mt': o += _mt_runs(m[1], b=b, sz=sz, color=color)
                else: o += f'<m:oMath>{_om([m], sz, b)}</m:oMath>'
    return o
