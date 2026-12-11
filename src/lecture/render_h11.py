"""লেকচার শীটের ব্লক → PDF (HTML + Chromium) এবং Word (.docx; ম্যাট্রিক্স/ভগ্নাংশ Word-সমীকরণে, কালপুরুষ ফন্ট এমবেড করা, সাদা-কালো, জলছাপ)।"""
import os, re, io, uuid, zipfile, asyncio, html as _h
from h11mk import to_html, to_runs, MX_CSS, rpr, wr, FONT
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯'); bn = lambda v: str(v).translate(BN)
LVN = {'e': 'সহজ', 'm': 'মধ্যম', 'h': 'কঠিন'}

# ================= HTML / PDF =================
def _css():
    g = {'__file__': os.path.join(HERE, 'build_c10_12_1.py'), '__name__': 'x'}
    src = open(os.path.join(HERE, 'build_c10_12_1.py'), encoding='utf-8').read().split('"""', 2)[2]
    exec(src.split("\n# ---------- লেখচিত্র")[0], g)
    return g['CSS'], g['LOGO']
def html_doc(B):
    CSS, LOGO = _css()
    CSS += MX_CSS + '''
.svh .src{font-size:10pt;color:#333;border:1px solid #888;border-radius:6px;padding:0 6px;margin-left:6px}
.mcq .op.w2{grid-template-columns:1fr 1fr}
.key{grid-template-columns:repeat(7,1fr)}
table.t td.l{text-align:left}
.fb .eq2 .mx,.st .mx{margin:3px 3px}
'''
    H = ['<div class="wm"><div>অংকবাড়ি<b>+</b></div></div>']
    for blk in B:
        t = blk[0]
        if t == 'cover':
            _, l1, l2, l3, bar = blk
            H.append(f'''<div class="page"><div class="cover"><img src="{LOGO}"><div class="cv1">{l1}</div><div class="cv2">{l2}</div><div class="cv3">{l3}</div>
<div class="cvbar">{"".join(f"<span>{x}</span>" for x in bar)}</div><div class="free">অংকবাড়ি+ এর নিজস্ব লেকচার শীট</div><div class="cvf">Lecture Sheet · অংকবাড়ি+</div></div></div>''')
        elif t == 'h2': H.append(f'<h2>{to_html(blk[1])}</h2>')
        elif t == 'h3': H.append(f'<h3>{to_html(blk[1])}</h3>')
        elif t == 'p': H.append(f'<p>{to_html(blk[1])}</p>')
        elif t == 'lines': H.append('<div class="eqs">' + ''.join(f'<div>{to_html(x)}</div>' for x in blk[1]) + '</div>')
        elif t == 'box':
            _, ti, kind, items, lst = blk
            tag = 'ol' if lst == 'ol' else 'ul'
            H.append(f'<div class="box {kind}"><div class="bt">{to_html(ti)}</div><{tag}>' + ''.join(f'<li>{to_html(x)}</li>' for x in items) + f'</{tag}></div>')
        elif t == 'fm':
            _, n, eq, note = blk
            H.append(f'<div class="fm"><div class="fn">{n}</div><div class="fb"><div class="eq2">{to_html(eq)}</div>{f"<div class=fx>{to_html(note)}</div>" if note else ""}</div></div>')
        elif t == 'ex':
            _, head, lv, q, steps, ans, src = blk
            H.append(f'''<div class="sv"><div class="svh"><span class="sn">{head}</span><span><span class="lv {lv}">{LVN[lv]}</span>{f'<span class="src">{src}</span>' if src else ''}</span></div>
<div class="q">{to_html(q)}</div><div class="st">{"".join(f"<div class=s>{to_html(x)}</div>" for x in steps)}</div><div class="ans">উত্তর: {to_html(ans)}</div></div>''')
        elif t == 'table':
            _, head, rows, w = blk
            cg = ''.join(f'<col style="width:{x}%">' for x in w) if w else ''
            H.append(f'<table class="t" style="width:100%"><colgroup>{cg}</colgroup><tr>' + ''.join(f'<th>{to_html(x)}</th>' for x in head) + '</tr>' +
                     ''.join('<tr>' + ''.join(f'<td{" class=l" if j == 1 else ""}>{to_html(x)}</td>' for j, x in enumerate(r)) + '</tr>' for r in rows) + '</table>')
        elif t == 'mcq':
            _, n, q, ops = blk
            w2 = ' w2' if any(len(re.sub(r'\\[mdf]|[{};$, ]', '', o)) > 14 for o in ops) else ''
            H.append(f'<div class="mcq"><b>{bn(n)}.</b> {to_html(q)}<div class="op{w2}">' + ''.join(f'<span>{c}) {to_html(o)}</span>' for c, o in zip('কখগঘ', ops)) + '</div></div>')
        elif t == 'key':
            H.append('<div class="box y"><div class="bt">উত্তরমালা</div><div class="key">' + ''.join(f'<div>{bn(i + 1)}. {k}</div>' for i, k in enumerate(blk[1])) + '</div></div>')
        elif t == 'img':
            _, path, wmm, cap = blk
            import base64 as _b64
            H.append(f'<div style="text-align:center;margin:6px 0;break-inside:avoid"><img src="data:image/png;base64,{_b64.b64encode(open(path, "rb").read()).decode()}" style="width:{wmm}mm"><div style="font-size:11pt">{to_html(cap)}</div></div>')
        elif t == 'two':
            H.append('<div class="row2">' + ''.join(f'<div><div class="box {kd}"><div class="bt">{ti}</div><ul>' + ''.join(f'<li>{to_html(x)}</li>' for x in it) + '</ul></div></div>' for ti, it, kd in blk[1:]) + '</div>')
    return f'<!doctype html><html lang="bn"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(H)}</body></html>'
async def _pdf(hp, out, foot):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
        await pg.pdf(path=out, format='A4', print_background=True, margin={'top': '13mm', 'bottom': '15mm', 'left': '13mm', 'right': '13mm'},
                     display_header_footer=True, header_template='<span></span>',
                     footer_template=f'<div style="font-size:8px;width:100%;text-align:center;color:#555;font-family:sans-serif">{foot} · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        await b.close()

# ================= DOCX =================
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office"')
def _fix(s): return s.replace('&nbsp;', ' ')
def P(runs, jc=None, ind=0, before=40, after=40, keep=False, shade=None, border=None, sz=None):
    pp = ('<w:keepNext/>' if keep else '') + (border or '') + (f'<w:shd w:val="clear" w:color="auto" w:fill="{shade}"/>' if shade else '')
    pp += f'<w:spacing w:before="{before}" w:after="{after}" w:line="300" w:lineRule="auto"/>'
    if ind: pp += f'<w:ind w:left="{ind}"/>'
    if jc: pp += f'<w:jc w:val="{jc}"/>'
    return f'<w:p><w:pPr>{pp}</w:pPr>{runs}</w:p>'
def R(s, **k): return to_runs(_fix(s), **k)
def cellxml(paras, w, fill=None, borders=True, vmid=False):
    bd = '<w:tcBorders>' + ''.join(f'<w:{e} w:val="single" w:sz="8" w:color="7F7F7F"/>' for e in ('top', 'left', 'bottom', 'right')) + '</w:tcBorders>' if borders else \
         '<w:tcBorders>' + ''.join(f'<w:{e} w:val="nil"/>' for e in ('top', 'left', 'bottom', 'right')) + '</w:tcBorders>'
    return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{bd}' + (f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else '') +
            '<w:tcMar><w:top w:w="60" w:type="dxa"/><w:left w:w="120" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tcMar>' + ('<w:vAlign w:val="center"/>' if vmid else '') +
            f'</w:tcPr>{"".join(paras) or P("")}</w:tc>')
def tablexml(rows, widths, borders=True, cant_split=True, header=False):
    o = f'<w:tbl><w:tblPr><w:tblW w:w="{sum(widths)}" w:type="dxa"/><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>' + ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths) + '</w:tblGrid>'
    for i, r in enumerate(rows):
        trp = ('<w:cantSplit/>' if cant_split else '') + ('<w:tblHeader/>' if header and i == 0 else '')
        o += f'<w:tr><w:trPr>{trp}</w:trPr>' + ''.join(r) + '</w:tr>'
    return o + '</w:tbl>' + P('', before=0, after=60)
W = 9900   # লেখার প্রস্থ (dxa)
def boxxml(title, paras, fill='F2F2F2'):
    return tablexml([[cellxml([P(wr(title, b=True, sz=24), before=0, after=40, keep=True)] + paras, W, fill)]], [W])
def li_runs(i, it, ordered): return (wr(f'{bn(i + 1)}. ' if ordered else '• ', b=ordered) + R(it))
def docx_body(B):
    X = []
    for blk in B:
        t = blk[0]
        if t == 'cover':
            _, l1, l2, l3, bar = blk
            X.append('__LOGO__')
            X.append(P(wr(l1, b=True, sz=36), jc='center', before=400, after=120))
            X.append(P(wr(l2, b=True, sz=64), jc='center', before=0, after=160))
            X.append(P(wr(l3, sz=26), jc='center', before=0, after=360))
            X.append(P(wr('  ·  '.join(bar), b=True, sz=22), jc='center', before=0, after=360))
            X.append(P(wr(' অংকবাড়ি+ এর নিজস্ব লেকচার শীট ', b=True, sz=26, color='FFFFFF'), jc='center', shade='222222', before=0, after=0))
            X.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
        elif t == 'h2':
            bd = '<w:pBdr><w:left w:val="single" w:sz="36" w:space="6" w:color="555555"/></w:pBdr>'
            X.append(P(R(blk[1], b=True, sz=32), before=280, after=120, keep=True, shade='ECECEC', border=bd))
        elif t == 'h3': X.append(P(R(blk[1], b=True, sz=27), before=160, after=60, keep=True))
        elif t == 'p': X.append(P(R(blk[1])))
        elif t == 'lines': X += [P(R(x), ind=360) for x in blk[1]]
        elif t == 'box':
            _, ti, kind, items, lst = blk
            X.append(boxxml(ti, [P(li_runs(i, it, lst == 'ol'), ind=0, before=20, after=20) for i, it in enumerate(items)]))
        elif t == 'fm':
            _, n, eq, note = blk
            c1 = cellxml([P(wr(bn(n), b=True, sz=24, color='FFFFFF'), jc='center', before=0, after=0)], 500, '444444', vmid=True)
            c2 = cellxml([P(R(eq, sz=25), before=20, after=20)] + ([P(R(note, sz=21), before=0, after=20)] if note else []), W - 500, 'FAFAFA')
            X.append(tablexml([[c1, c2]], [500, W - 500]))
        elif t == 'ex':
            _, head, lv, q, steps, ans, src = blk
            hd = wr(head, b=True, sz=25) + wr('   [' + LVN[lv] + ']', b=True, sz=21) + (wr(f'   {src}', sz=21) if src else '')
            ps = [P(hd, before=0, after=40, keep=True), P(R(q, b=True), before=0, after=60)]
            ps += [P(R(x), ind=240, before=20, after=20) for x in steps]
            bd = '<w:pBdr><w:left w:val="single" w:sz="24" w:space="4" w:color="222222"/></w:pBdr>'
            ps.append(P(wr(' উত্তর: ', b=True) + R(ans, b=True), shade='E0E0E0', border=bd, before=60, after=20))
            X.append(tablexml([[cellxml(ps, W)]], [W], cant_split=False))
        elif t == 'table':
            _, head, rows, w = blk
            ws = [round(W * x / sum(w)) for x in w] if w else [W // len(head)] * len(head)
            hr = [cellxml([P(R(h_, b=True), jc='center', before=0, after=0)], ws[j], 'E6E6E6') for j, h_ in enumerate(head)]
            br = [[cellxml([P(R(x), jc=None if j == 1 else 'center', before=0, after=0)], ws[j]) for j, x in enumerate(r_)] for r_ in rows]
            X.append(tablexml([hr] + br, ws, header=True))
        elif t == 'mcq':
            _, n, q, ops = blk
            X.append(P(wr(f'{bn(n)}. ', b=True) + R(q), before=80, after=20, keep=True))
            long_ = any(len(re.sub(r'\\[mdf]|[{};$, ]', '', o)) > 14 for o in ops)
            cols = 2 if long_ else 4; ws = [(W - 300) // cols] * cols
            cells = [cellxml([P(wr(f'{c}) ') + R(o), before=0, after=0)], ws[0], borders=False) for c, o in zip('কখগঘ', ops)]
            X.append(tablexml([cells[i:i + cols] for i in range(0, 4, cols)], ws, borders=False).replace(P('', before=0, after=60), ''))
        elif t == 'key':
            ks = blk[1]; cols = 7; ws = [W // cols] * cols
            cells = [cellxml([P(wr(f'{bn(i + 1)}. {k_}', b=True), jc='center', before=0, after=0)], ws[0]) for i, k_ in enumerate(ks)]
            while len(cells) % cols: cells.append(cellxml([], ws[0]))
            X.append(P(wr('উত্তরমালা', b=True, sz=25), before=160, after=60, keep=True))
            X.append(tablexml([cells[i:i + cols] for i in range(0, len(cells), cols)], ws))
        elif t == 'img':
            _, path, wmm, cap = blk
            X.append(f'__IMG__{path}|{wmm}')
            if cap: X.append(P(R(cap, sz=21), jc='center', before=0, after=80))
        elif t == 'two':
            cs = []
            for ti, it, kd in blk[1:]:
                cs.append(cellxml([P(wr(ti, b=True, sz=24), before=0, after=40)] + [P(li_runs(i, x, False), before=10, after=10) for i, x in enumerate(it)], W // 2, 'F2F2F2'))
            X.append(tablexml([cs], [W // 2, W // 2]))
    return X

def _obfuscate(data, key_guid):
    h = key_guid.replace('-', '').replace('{', '').replace('}', '')
    key = bytes(int(h[i:i + 2], 16) for i in range(0, 32, 2))[::-1]
    b = bytearray(data)
    for i in range(32): b[i] ^= key[i % 16]
    return bytes(b)
def build_docx(B, out, foot, logo_png):
    from docx import Document
    from docx.shared import Mm, Pt
    from docx.oxml import parse_xml
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    d = Document()
    sec = d.sections[0]; sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin = sec.right_margin = Mm(16); sec.top_margin = Mm(15); sec.bottom_margin = Mm(16); sec.header_distance = Mm(8); sec.footer_distance = Mm(8)
    # পূর্বনির্ধারিত ফন্ট
    st = d.styles['Normal']; st.font.name = FONT; st.font.size = Pt(12)
    rp = st.element.get_or_add_rPr()
    rf = rp.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts')
    for a_ in ('ascii', 'hAnsi', 'cs', 'eastAsia'): rf.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}' + a_, FONT)
    rp.append(parse_xml(f'<w:szCs {NS} w:val="24"/>')); rp.append(parse_xml(f'<w:lang {NS} w:val="en-US" w:bidi="bn-BD"/>'))
    body = d.element.body; sectPr = body[-1]
    for xml in docx_body(B):
        if xml == '__LOGO__':
            p_ = d.add_paragraph(); p_.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_.paragraph_format.space_before = Pt(90)
            p_.add_run().add_picture(logo_png, width=Mm(45)); body.remove(p_._p); sectPr.addprevious(p_._p); continue
        if xml.startswith('__IMG__'):
            path, wmm = xml[7:].rsplit('|', 1)
            p_ = d.add_paragraph(); p_.alignment = WD_ALIGN_PARAGRAPH.CENTER; p_.paragraph_format.keep_with_next = True
            p_.add_run().add_picture(path, width=Mm(float(wmm))); body.remove(p_._p); sectPr.addprevious(p_._p); continue
        el = parse_xml(f'<w:body {NS}>{xml}</w:body>')
        for ch in list(el): sectPr.addprevious(ch)
    # জলছাপ (প্রতি পাতায়) ও পাদটীকা
    hp = sec.header.paragraphs[0]._p
    hp.append(parse_xml(f'''<w:r {NS}><w:pict><v:shapetype id="_x0000_t136" coordsize="21600,21600" o:spt="136" adj="10800" path="m@7,l@8,m@5,21600l@6,21600e">
<v:formulas><v:f eqn="sum #0 0 10800"/><v:f eqn="prod #0 2 1"/><v:f eqn="sum 21600 0 @1"/><v:f eqn="sum 0 0 @2"/><v:f eqn="sum 21600 0 @3"/><v:f eqn="if @0 @3 0"/><v:f eqn="if @0 21600 @1"/><v:f eqn="if @0 0 @2"/><v:f eqn="if @0 @4 21600"/><v:f eqn="mid @5 @6"/><v:f eqn="mid @8 @5"/><v:f eqn="mid @7 @8"/><v:f eqn="mid @6 @7"/><v:f eqn="sum @6 0 @5"/></v:formulas>
<v:path textpathok="t" o:connecttype="custom" o:connectlocs="@9,0;@10,10800;@11,21600;@12,10800" o:connectangles="270,180,90,0"/><v:textpath on="t" fitshape="t"/><o:lock v:ext="edit" text="t" shapetype="t"/></v:shapetype>
<v:shape id="WM1" o:spid="_x0000_s2049" type="#_x0000_t136" style="position:absolute;margin-left:0;margin-top:0;width:460pt;height:120pt;rotation:315;z-index:-251654144;mso-position-horizontal:center;mso-position-horizontal-relative:margin;mso-position-vertical:center;mso-position-vertical-relative:margin" o:allowincell="f" fillcolor="#bfbfbf" stroked="f">
<v:fill opacity=".35"/><v:textpath style="font-family:&quot;{FONT}&quot;;font-size:1pt" string="অংকবাড়ি+"/></v:shape></w:pict></w:r>'''))
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp._p.append(parse_xml(f'<w:r {NS}>{rpr(sz=16, color="555555")}<w:t xml:space="preserve">{_h.escape(foot)} · পৃষ্ঠা </w:t></w:r>'))
    for xml in (f'<w:r {NS}><w:fldChar w:fldCharType="begin"/></w:r>', f'<w:r {NS}>{rpr(sz=16, color="555555")}<w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>',
                f'<w:r {NS}><w:fldChar w:fldCharType="separate"/></w:r>', f'<w:r {NS}>{rpr(sz=16, color="555555")}<w:t>1</w:t></w:r>', f'<w:r {NS}><w:fldChar w:fldCharType="end"/></w:r>'):
        fp._p.append(parse_xml(xml))
    d.core_properties.title = 'ম্যাট্রিক্স ও নির্ণায়ক — লেকচার শীট'; d.core_properties.author = 'অংকবাড়ি+'
    bio = io.BytesIO(); d.save(bio)
    # কালপুরুষ ফন্ট এমবেড (যেকোনো কম্পিউটারে একই রকম দেখাবে)
    guid = '{' + str(uuid.uuid4()).upper() + '}'
    font = open(os.path.join(ROOT, 'src/vendor/fonts/kalpurush.ttf'), 'rb').read()
    zin = zipfile.ZipFile(bio); zout = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        data = zin.read(it.filename)
        if it.filename == '[Content_Types].xml':
            data = data.replace(b'</Types>', b'<Default Extension="odttf" ContentType="application/vnd.openxmlformats-officedocument.obfuscatedFont"/></Types>')
        elif it.filename == 'word/fontTable.xml':
            s_ = data.decode('utf-8')
            if 'xmlns:r=' not in s_.split('>', 2)[1]: s_ = s_.replace('<w:fonts ', '<w:fonts xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
            s_ = s_.replace('</w:fonts>', f'<w:font w:name="{FONT}"><w:charset w:val="00"/><w:family w:val="auto"/><w:pitch w:val="variable"/>'
                            f'<w:embedRegular r:id="rIdKp1" w:fontKey="{guid}"/></w:font></w:fonts>')
            data = s_.encode('utf-8')
        elif it.filename == 'word/settings.xml':
            s_ = data.decode('utf-8'); s_ = re.sub(r'(<w:zoom[^>]*/>)', r'\1<w:embedTrueTypeFonts/>', s_, 1); assert 'embedTrueTypeFonts' in s_; s_ = re.sub(r'<w:zoom(?![^>]*w:percent)', '<w:zoom w:percent="100"', s_); data = s_.encode('utf-8')
        zout.writestr(it.filename, data)
    zout.writestr('word/_rels/fontTable.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                  '<Relationship Id="rIdKp1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" Target="fonts/kalpurush.odttf"/></Relationships>')
    zout.writestr('word/fonts/kalpurush.odttf', _obfuscate(font, guid)); zout.close()

def run(B, name, foot):
    out_dir = os.path.join(HERE, 'pdf'); os.makedirs(out_dir, exist_ok=True)
    html = html_doc(B); hp = f'/tmp/{name}.html'
    open(hp, 'w', encoding='utf-8').write(__import__('radfix').fix(html))
    pdf = os.path.join(out_dir, name + '.pdf'); asyncio.run(_pdf(hp, pdf, foot))
    from PIL import Image
    lg = '/tmp/logo_gray.png'; Image.open(os.path.join(ROOT, 'www/logo.png')).convert('LA').save(lg)
    dx = os.path.join(out_dir, name + '.docx'); build_docx(B, dx, foot, lg)
    print('ok', pdf, os.path.getsize(pdf) // 1024, 'KB;', dx, os.path.getsize(dx) // 1024, 'KB')
