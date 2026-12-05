"""লেকচার শীটের বর্গমূল চিহ্ন: '√' অক্ষর + আলাদা দাগের বদলে একটানা চিহ্ন (ছোট টিক → নিচে → উপরে → সরাসরি উপরের দাগে জোড়া)।
fix(html): <svg>/<style> এর বাইরে যেখানে '√' এর পরে সংখ্যা, (…), ভগ্নাংশ বা <span>/<i> আছে, সেটিকে rad() দিয়ে মুড়ে দেয় এবং CSS যোগ করে।
সব build_*.py নিজের HTML লেখার আগে এটি চালায়।"""
import re
CSS = ('.rad{display:inline-flex;align-items:stretch;white-space:nowrap;vertical-align:-.12em;line-height:1.15}'
       '.rad>svg{flex:0 0 .6em;width:.6em;height:auto;overflow:visible;margin-right:-.01em}'
       '.rad>.rb{border-top:1.25px solid currentColor;padding:.1em .12em 0 .06em}')
HOOK = ('<svg viewBox="0 0 10 20" preserveAspectRatio="none" aria-hidden="true"><path d="M0.6 12 L2.8 10.6 L5.6 19.3 L9.5 0.62 L10.8 0.62" '
        'fill="none" stroke="currentColor" stroke-width="1.25" vector-effect="non-scaling-stroke" stroke-linejoin="round" stroke-linecap="round"/></svg>')
def rad(inner): return f'<span class="rad">{HOOK}<span class="rb">{inner}</span></span>'

def _elem(s, i):
    """s[i] এ শুরু হওয়া <tag …> … </tag> এর শেষ সূচক (ভারসাম্য রেখে)।"""
    tag = re.match(r'<([a-zA-Z0-9]+)', s[i:]).group(1); depth = 0; j = i
    op, cl = re.compile(rf'<{tag}\b'), f'</{tag}>'
    while j < len(s):
        mo = op.match(s, j)
        if mo: depth += 1; j = s.index('>', j) + 1; continue
        if s.startswith(cl, j):
            depth -= 1; j += len(cl)
            if depth == 0: return j
            continue
        j += 1
    return -1
def _paren(s, i):
    """s[i] == '(' বা '{' — ট্যাগের ভেতরের লেখা বাদ দিয়ে মিলানো বন্ধনীর সূচক।"""
    d = 0; j = i; o = s[i]; c = ')' if o == '(' else '}'
    while j < len(s):
        if s[j] == '<': j = s.index('>', j) + 1; continue
        if s[j] == o: d += 1
        elif s[j] == c:
            d -= 1
            if d == 0: return j
        j += 1
    return -1

def _fix_text(s):
    out = []; i = 0
    while True:
        k = s.find('√', i)
        if k < 0: out.append(s[i:]); break
        out.append(s[i:k]); j = k + 1; done = False
        pre = ''
        while s.startswith('</span>', j) or s.startswith('</i>', j):     # m("…√") + F(…) — চিহ্নটি স্প্যানের শেষে
            t = '</span>' if s.startswith('</span>', j) else '</i>'; pre += t; j += len(t)
        if s.startswith('<span class="rt">', k - 17) and False: pass
        if s.startswith('<span', j) or s.startswith('<i>', j) or s.startswith('<b>', j):
            e = _elem(s, j)
            if e > 0:
                inner = s[j:e]
                if inner.startswith('<i>'):      # একটানা অক্ষর-সংখ্যা: √<i>a</i>… নয়, শুধু প্রথম বর্ণ
                    pass
                out.append(pre + rad(inner)); i = e; done = True
        elif j < len(s) and s[j] in '({':
            e = _paren(s, j)
            if e > 0:
                inner = s[j + 1:e]
                bal = inner.count('<span') == inner.count('</span>') and (inner.find('</span>') < 0 or inner.find('<span') < inner.find('</span>'))
                if bal: out.append(pre + rad(inner))
                else:   # বন্ধনী m-স্প্যানের সীমা পেরিয়ে গেছে: স্প্যান বন্ধ করে মুড়ে আবার খুলি
                    out.append(pre + '</span>' + rad('<span class="m">' + inner + '</span>') + '<span class="m">')
                i = e + 1; done = True
        else:
            mo = re.match(r'[0-9]+(?:\.[0-9]+)?|[\u0980-\u09FF]+', s[j:])
            if mo: out.append(pre + rad(mo.group(0))); i = j + mo.end(); done = True
        if not done: out.append('√' + pre); i = j
    return ''.join(out)

def fix(html):
    parts = re.split(r'(<svg\b.*?</svg>|<style\b.*?</style>)', html, flags=re.S)
    html = ''.join(p if (p.startswith('<svg') or p.startswith('<style')) else _fix_text(p) for p in parts)
    return html.replace('</style>', CSS + '</style>', 1)
