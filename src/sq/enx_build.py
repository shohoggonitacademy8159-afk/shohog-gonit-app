# ইংরেজি অনলাইন পরীক্ষার প্রশ্নব্যাংক (Part A, স্বয়ংক্রিয় নম্বর): src/sq/cq_<cid>_<ch>.json থেকে কাঠামোবদ্ধ task তৈরি।
# প্রতিটি ফাঁকা/প্রশ্ন = ১ নম্বর (ফলাফলের নম্বর পূর্ণসংখ্যা)। লিখিত অংশ (Short answer, Summary, Poem, Writing) বাদ।
# build_sq.py এটি import করে www/sq.js-এ SOHOG_ENX হিসেবে লেখে।
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
L = 'abcdefghijklmnop'
ROMAN = {'i': 0, 'ii': 1, 'iii': 2, 'iv': 3, 'v': 4, 'vi': 5, 'vii': 6, 'viii': 7, 'ix': 8, 'x': 9}
POS = ['noun', 'pronoun', 'adjective', 'verb', 'adverb', 'preposition', 'conjunction', 'interjection']

# কোন কোর্সের কোন অধ্যায় কোন ধরনের (Part A, স্বয়ংক্রিয় নম্বরযোগ্য)
PLAN = {
    'c6e': {1: 'pos', 2: 'gap', 3: 'subst', 4: 'gap', 5: 'sent', 6: 'punct'},
    'c7e': {1: 'gap', 2: 'subst', 3: 'gap', 5: 'sent', 6: 'punct'},   # ৪ Narration: শিক্ষার্থীর পরীক্ষায় আপাতত লুকানো
    'c8e': {1: 'gap', 2: 'gap', 3: 'gap', 4: 'gap', 5: 'gap', 6: 'subst', 8: 'sent', 9: 'punct', 14: 'pos', 15: 'sent', 16: 'sent'},   # ১৭ Narration: লুকানো
    'c6e1': {1: 'read', 2: 'read', 3: 'read', 4: 'match', 5: 'order'},
    'c7e1': {1: 'read', 2: 'read', 3: 'read', 4: 'match', 5: 'order'},
    'c8e1': {1: 'read', 2: 'read', 3: 'read', 4: 'match', 5: 'order'},
    'c9e': {1: 'gap', 2: 'subst', 3: 'gap', 4: 'sent', 5: 'sent', 6: 'gap', 7: 'gap', 8: 'gap', 9: 'punct'},   # এসএসসি ২য় পত্র; ১০–১২ Writing (লিখিত) বাদ
    'c9e1': {1: 'read', 2: 'gap', 3: 'read', 5: 'order'},   # এসএসসি ১ম পত্র; ৪ তিন কলামের Matching এখনো স্বয়ংক্রিয় নম্বরে নয়, ৬–৯ লিখিত
}

class Skip(Exception): pass

def alts(v):
    """'has been living / has lived', 'followed (or enforced)' → গ্রহণযোগ্য উত্তরের তালিকা"""
    v = v.strip().rstrip(';').strip()
    out = []
    m = re.match(r'^(.*?)\s*\((?:or|also)\s+([^)]*)\)\s*$', v)
    if m: v = m.group(1); out += [x.strip() for x in re.split(r'\s*/\s*|\s+or\s+', m.group(2)) if x.strip()]
    out = [x.strip() for x in re.split(r'\s+/\s+|\s*/\s*(?=[A-Za-z×])', v) if x.strip()] + out
    return [x for x in out if x]

def letter_answers(a):
    """'(a) the (b) a\n(c) ...' → {'a': 'the', ...}"""
    a = '\n'.join(l for l in a.split('\n') if not re.match(r'\s*(Extra|Note)', l, re.I))
    pos = [(m.start(), m.end(), m.group(1)) for m in re.finditer(r'\(([a-p])\)', a)]
    res = {}
    for i, (s, e, k) in enumerate(pos):
        v = a[e: pos[i + 1][0] if i + 1 < len(pos) else len(a)].strip()
        res[k] = re.sub(r'\s+', ' ', v)
    return res

def blanks_text(t):
    """'(a) ___' → '⟦0⟧' ; ক্লু '(article)' থাকলে রেখে দেয়"""
    keys = []
    def rep(m):
        keys.append(m.group(1)); return '⟦%d⟧' % (len(keys) - 1)
    t2 = re.sub(r'\(([a-p])\)\s*_{2,}', rep, t)
    return t2, keys

def parse_box(stem):
    m = re.search(r'\[\[box:([^\]]*)\]\]', stem)
    if not m: return None, stem
    return [w.strip() for w in m.group(1).split('|') if w.strip()], stem.replace(m.group(0), '').strip()

def split_head(stem):
    lines = stem.split('\n'); return lines[0].strip(), '\n'.join(lines[1:]).strip()

def gap_part(head, body, ans, box):
    text, keys = blanks_text(body)
    if not keys: raise Skip('no blanks')
    A = letter_answers(ans)
    items = []
    for k in keys:
        if k not in A: raise Skip('missing ans ' + k)
        v = A[k]
        v = re.sub(r'^[^—=]*?\s[—=]\s', '', v) if ' — ' in v and box is None and False else v
        items.append({'acc': alts(v)})
    if box:
        for it in items:
            if not any(x.lower() in [b.lower() for b in box] or x in ('×', 'x') for x in it['acc']):
                # বক্সের শব্দ বাদে অন্য রূপ (যেমন verb-এর রূপ) — টাইপ করতে হবে
                return {'t': 'gap', 'h': head, 'text': text, 'box': box, 'type': 1, 'items': items}
        return {'t': 'gap', 'h': head, 'text': text, 'box': box, 'items': items}
    return {'t': 'gap', 'h': head, 'text': text, 'box': None, 'items': items}

def sent_part(head, body, ans):
    qs = re.findall(r'^\(([a-p])\)\s*(.+)$', body, re.M)
    if not qs: raise Skip('no sentences')
    A = letter_answers(ans)
    items = []
    for k, q in qs:
        if k not in A: raise Skip('missing ' + k)
        items.append({'q': q.strip(), 'acc': [re.sub(r'\s+', ' ', x) for x in re.split(r'\s+/\s+', A[k]) if x.strip()]})
    return {'t': 'sent', 'h': head, 'items': items}

def pos_part(head, body, ans):
    keys = []
    def rep(m):
        keys.append((m.group(1), m.group(2))); return '⟦%d⟧' % (len(keys) - 1)
    text = re.sub(r'\(([a-p])\)\s*\[\[u:([^\]]+)\]\]', rep, body)
    if not keys: raise Skip('no pos')
    A = letter_answers(ans)
    items = []
    for k, w in keys:
        v = A.get(k, '')
        m = re.search(r'[—=:-]\s*([A-Za-z]+)', v)
        p = (m.group(1) if m else v.split()[-1]).lower()
        if p not in POS: raise Skip('pos ' + p)
        items.append({'w': w, 'a': POS.index(p)})
    return {'t': 'pos', 'h': head, 'text': text, 'items': items}

def subst_part(head, body, ans):
    m = re.search(r'\[\[stab:([^\]]*)\]\]', body)
    if m: cols = [[c.strip() for c in col.split(';;') if c.strip()] for col in m.group(1).split('||')]
    else:
        m = re.search(r'\[\[table:([^\]]*)\]\]', body)
        if not m: raise Skip('no stab')
        rows = [[c.strip() for c in r.split('|')] for r in m.group(1).split(';;')]
        n = max(len(r) for r in rows)
        cols = [[r[j] for r in rows if j < len(r) and r[j]] for j in range(n)]
    if len(cols) < 2: raise Skip('cols')
    key = []
    for l in ans.split('\n'):
        l = re.sub(r'^\s*(\(\w\)|\d+[.)]|[ivx]+[.)])\s*', '', l).strip()
        if l: key.append(l)
    if len(key) < 3: raise Skip('subst key')
    return {'t': 'subst', 'h': head, 'cols': cols, 'key': key}

def punct_part(head, body, ans):
    raw = body.strip(); key = ans.strip()
    if not raw or not key: raise Skip('punct')
    return {'t': 'punct', 'h': head, 'raw': raw, 'key': key}

def match_part(head, body, ans):
    m = re.search(r'\[\[ht:([^\]]*)\]\]', body)
    if not m: raise Skip('match ht')
    rows = [[c.strip() for c in r.split('|')] for r in m.group(1).split(';;')]
    hdr, rows = rows[0], rows[1:]
    if len(hdr) != 2: raise Skip('match cols %d' % len(hdr))
    A = [re.sub(r'^\(?[a-p]\)\s*', '', r[0]).strip() for r in rows if r[0]]
    B = [re.sub(r'^\(?[ivx]+\)\s*', '', r[1]).strip() for r in rows if len(r) > 1 and r[1]]
    keyB = [re.match(r'^\(?([ivx]+)\)', r[1]).group(1) for r in rows if len(r) > 1 and r[1]]
    mp = dict(re.findall(r'\(([a-p])\s*\+\s*([ivx]+)\)', ans))
    if len(mp) < len(A): raise Skip('match ans')
    items = []
    for i, _ in enumerate(A):
        r = mp[L[i]]
        if r not in keyB: raise Skip('match key')
        items.append({'a': keyB.index(r)})
    return {'t': 'match', 'h': head, 'A': A, 'B': B, 'items': items}

def order_part(head, body, ans):
    sents = re.findall(r'^\(([a-p])\)\s*(.+)$', body, re.M)
    m = re.search(r'\[\[ht:[^;]*;;([^\]]*)\]\]', ans)
    if not sents or not m: raise Skip('order')
    key = [c.strip().lower() for c in m.group(1).split('|') if c.strip()]
    if sorted(key) != sorted(k for k, _ in sents): raise Skip('order key')
    return {'t': 'order', 'h': head, 'sents': [{'l': k, 's': s.strip()} for k, s in sents], 'key': key}

def read_parts(stem, ans):
    """১ম পত্রের passage: [[q: ...]] অংশে ভাগ — MCQ, gap, synonym, table, T/F রাখা; লিখিত অংশ বাদ"""
    i = stem.find('[[q:')
    if i < 0: raise Skip('no q')
    passage = stem[:i].strip()
    passage = re.sub(r'^Read the (text|passage)[^\n]*\n', '', passage).strip()
    secs = re.split(r'\[\[q:\s*([^|\]]*)\|([^\]]*)\]\]', stem[i:])
    # secs: ['', head, marks, body, head, marks, body...]
    ansecs = {}
    st = {}
    for m in re.finditer(r'(?:^|\n)([A-C])\.\s*', ans):
        ansecs[m.group(1)] = m.end(); st[m.group(1)] = m.start()
    keys = sorted(ansecs, key=lambda k: ansecs[k])
    A = {}
    for j, k in enumerate(keys):
        end = st[keys[j + 1]] if j + 1 < len(keys) else len(ans)
        A[k] = ans[ansecs[k]:end].strip()
    parts = []
    for j in range(1, len(secs), 3):
        head, body = secs[j].strip(), secs[j + 2].strip()
        lab = head[0]; h = re.sub(r'^[A-C]\.\s*', '', head)
        a = A.get(lab, '')
        if '[[o:' in body:
            qs = re.findall(r'^\(([a-p])\)\s*(.+?)\n\[\[o:([^\]]*)\]\]', body, re.M)
            am = re.findall(r'\(([a-p])\)\s*([ivx]+)\)', a)
            amd = dict(am)
            items = []
            for k, q, o in qs:
                if k not in amd: raise Skip('mcq ans')
                items.append({'q': q.strip(), 'o': [x.strip() for x in o.split('|')], 'a': ROMAN[amd[k]]})
            parts.append({'t': 'mcq', 'h': h, 'items': items})
        elif '___' in body:
            parts.append(gap_part(h, body, a, None))
        elif re.search(r'\((Synonym|Antonym)\)', body):
            qs = re.findall(r'^\(([a-p])\)\s*(.+)$', body, re.M); AA = letter_answers(a); items = []
            for k, q in qs:
                v = AA[k]; v = v.split('—', 1)[1] if '—' in v else v
                items.append({'q': q.strip(), 'acc': alts(v)})
            parts.append({'t': 'list', 'h': h, 'items': items})
        elif '[[ht:' in body and '…' in body:
            m = re.search(r'\[\[ht:([^\]]*)\]\]', body)
            rows = [[c.strip() for c in r.split('|')] for r in m.group(1).split(';;')]
            AA = dict((r, re.sub(r'\s+', ' ', v).strip()) for r, v in re.findall(r'\(([ivx]+)\)\s*(.*?)(?=\s*\([ivx]+\)|$)', a, re.S))
            items = []; grid = []
            for r in rows[1:]:
                row = []
                for c in r:
                    mm = re.match(r'^\(([ivx]+)\)\s*…+', c)
                    if mm:
                        if mm.group(1) not in AA: raise Skip('tbl ans')
                        row.append('⟦%d⟧' % len(items)); items.append({'acc': alts(AA[mm.group(1)])})
                    else: row.append(c)
                grid.append(row)
            parts.append({'t': 'tbl', 'h': h, 'head': rows[0], 'rows': grid, 'items': items})
        elif re.search(r'True|False', h):
            qs = re.findall(r'^\(([a-p])\)\s*(.+)$', body, re.M); AA = letter_answers(a); items = []
            for k, q in qs:
                v = AA.get(k, '')
                if not re.match(r'(True|False)', v): raise Skip('tf')
                items.append({'q': q.strip(), 'a': v.startswith('True')})
            parts.append({'t': 'tf', 'h': 'Write True or False.', 'items': items})
        # বাকি (Short answer, Summary) লিখিত — বাদ
    if not parts: raise Skip('no auto parts')
    return passage, parts

def task_marks(t):
    m = 0
    for p in t['parts']:
        if p['t'] == 'subst': m += min(5, len(p['key']))
        elif p['t'] == 'punct': m += 10
        elif p['t'] == 'order': m += len(p['key'])
        else: m += len(p['items'])
    return m

def convert(cid, ch, kind, x):
    stem, ans = x['stem'], x['a']
    head, body = split_head(stem)
    t = {'n': x['n'], 'lv': x.get('lv') or 'মধ্যম'}
    if kind == 'gap':
        box, body = parse_box(body)
        if box is None:
            box, stem2 = parse_box(stem); head, body = split_head(stem2) if box else (head, body)
        t['parts'] = [gap_part(head, body, ans, box)]
    elif kind == 'sent': t['parts'] = [sent_part(head, body, ans)]
    elif kind == 'pos': t['parts'] = [pos_part(head, body, ans)]
    elif kind == 'subst': t['parts'] = [subst_part(head, body, ans)]
    elif kind == 'punct': t['parts'] = [punct_part(head, body, ans)]
    elif kind == 'match': t['parts'] = [match_part(head, body, ans)]
    elif kind == 'order': t['parts'] = [order_part(head, body, ans)]
    elif kind == 'read':
        t['p'], t['parts'] = read_parts(stem, ans)
    t['m'] = task_marks(t)
    return t

def build(verbose=False):
    out = {}; skipped = []
    for cid, plan in PLAN.items():
        for ch, kind in plan.items():
            f = os.path.join(HERE, 'cq_%s_%d.json' % (cid, ch))
            if not os.path.exists(f): continue
            for x in json.load(open(f, encoding='utf-8')):
                try:
                    t = convert(cid, ch, kind, x)
                    out.setdefault(cid, {}).setdefault(str(ch), []).append(t)
                except Skip as e:
                    skipped.append((cid, ch, x['n'], str(e)))
                except Exception as e:
                    skipped.append((cid, ch, x['n'], 'ERR ' + repr(e)))
    if verbose:
        for s in skipped: print('skip', *s)
        for cid in out: print(cid, {ch: len(v) for ch, v in out[cid].items()})
    return out, skipped

if __name__ == '__main__':
    o, s = build(True)
    if len(sys.argv) > 1:
        cid, ch, n = sys.argv[1:4]
        print(json.dumps([t for t in o[cid][ch] if t['n'] == n], ensure_ascii=False, indent=1))
