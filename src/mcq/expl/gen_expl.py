"""MCQ ব্যাখ্যা তৈরি: python3 gen_expl.py c10 3 → expl/c10_3.json (n → ব্যাখ্যা)।
এটি শুধু অ্যাপে দেখানো (del নয়) প্রশ্নের 'e' বদলায়; প্রশ্ন, অপশন, উত্তর ও নম্বর অপরিবর্তিত।"""
import sys, json, re, pathlib, importlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT / 'src'))
from xlib import *
import hcore, hform, hword
HANDLERS = [hform.h_numsq, hform.h_sqdiff, hform.h_cubediff, hform.h_perfsq, hform.h_cubeof, hform.h_coef, hform.h_valab,
            hcore.h_pq, hcore.h_kval, hcore.h_remainder, hcore.h_peval, hcore.h_factor, hcore.h_onefactor,
            hform.h_cond, hcore.h_identity_k, hcore.h_expand, hword.h_word]
ROM = ['i', 'ii', 'iii']
def run(it):
    for h in HANDLERS:
        r = h(it)
        if r: return r
    return None
def stmt_question(st, right):
    """বিবৃতিকে প্রশ্নে রূপান্তর; right = সঠিক মান/রাশি (লেখা)"""
    st = st.strip().rstrip('।')
    m = re.match(r'^(.* হলে,? [a-z]) = (\S+)$', st)
    if m: return m.group(1) + ' = কত?', m.group(2)
    m = re.match(r'^(.*হার) (\S+%)$', st)
    if m: return m.group(1) + ' কত?', m.group(2)
    for rx, rep in [(r'^(.*এর (?:একটি )?উৎপাদক) (.+)$', r'\1 কোনটি?'), (r'^(.*ভাগশেষ) (\S+)$', r'\1 কত?'), (r'^(.*সহগ) (\S+)$', r'\1 কত?'),
                    (r'^(.*জনসংখ্যা) (\d+) হবে$', r'\1 কত হবে?'), (r'^(.*চক্রবৃদ্ধি মূলধন) (\d+)$', r'\1 কত?')]:
        m = re.match(rx, st)
        if m: return re.sub(rx, rep, st), m.group(2)
    m = re.match(r'^(.*) = ([^=]+)$', st)
    if m: return m.group(1) + ' = কত?', m.group(2)
    return None, None
def stmt_explain(st, ok, fix):
    try: return _stmt_explain(st, ok, fix)
    except AssertionError: raise
    except Exception: return None
def _stmt_explain(st, ok, fix):
    q, val = stmt_question(st, None)
    if q is None: return None
    right = val if ok else fix
    if right is None: return None
    if 'চক্রবৃদ্ধি মূলধন কত?' in q and 'বছরে' in q: q = q.replace('একই আসলে একই হারে 2 বছরের চক্রবৃদ্ধি মূলধন কত?', 'একই আসলে একই হারে 2 বছরের চক্রবৃদ্ধি মূলধন কত?')
    fake = {'n': 0, 'q': q, 'o': [right], 'a': 0}
    # অভেদ (দুই পাশেই চলক, শর্ত নেই)
    if 'হলে' not in q and q.endswith(' = কত?') and not re.search(r'উৎপাদক|ভাগশেষ|সহগ|সূত্রের', q) and not hcore.BN.search(q[:-6] + str(val)):
        lt = q[:-len(' = কত?')]
        try: L = S(lt); G = S(val)
        except Exception: L = G = None
        if L is not None and (L.free_symbols or G.free_symbols):
            if ok:
                assert same(L, G)
                if isinstance(L, (sp.Pow, sp.Mul)): return hcore.expand_steps(L) + "\nযা প্রদত্ত রূপের সাথে মিলে যায়।"
                return f"{val} বিস্তার করলে {P(sp.expand(G))} হয়, যা {lt} এর সমান।"
            assert not same(L, G)
            lx = P(sp.expand(L)); gx = P(sp.expand(G)) if G.free_symbols else N(G)
            return (f"প্রদত্ত ডানপক্ষ {val} বিস্তার করলে হয় {gx}, যা {lt}" + ('' if lx.replace(' ', '') == lt.replace(' ', '') else f" (= {lx})") + " এর সমান নয়।" + f"\nসঠিক রূপে থাকবে: {fix}")
    try:
        r = run(fake)
    except Exception as e:
        return None
    if not r: return None
    return r[0] if ok else r[0] + f"\n∴ প্রদত্ত {val} সঠিক নয়।"
STMT = {}
def man_stmt(st, ok, fix):
    k = st.strip().rstrip('।')
    if k in STMT: return STMT[k]
    NOSTMT.append(k); return 'তথ্যটি সংজ্ঞা/সূত্রের সাথে মিলে যায়।' if ok else f'সঠিক হবে: {fix}।'
NOSTMT = []
def h_mp(it, old):
    lines = it['q'].split('\n'); sts = []
    for ln in lines:
        m = re.match(r'^(i|ii|iii)\. (.+)$', ln.strip())
        if m: sts.append(m.group(2))
    if len(sts) != 3: return None
    marks = {}
    for m in re.finditer(r'\b(i{1,3}) (সঠিক|ভুল)(?: \(সঠিক: (.+?)\))?(?:;|।|$)', old):
        marks[m.group(1)] = (m.group(2) == 'সঠিক', m.group(3))
    if len(marks) != 3: return None
    blocks = []
    for r, st in zip(ROM, sts):
        ok, fix = marks[r]
        ex = stmt_explain(st, ok, fix)
        if ex is None: ex = man_stmt(st, ok, fix)
        head = f"{r}. {'সঠিক ✔' if ok else 'ভুল ✘'}" + ('' if ok else f" (সঠিক মান/রূপ: {fix})")
        blocks.append(head + '\n' + '\n'.join('   ' + l for l in ex.strip().split('\n')))
    good = {r for r in ROM if marks[r][0]}
    def setof(o): return set(re.findall(r'i{1,3}', o))
    assert setof(it['o'][it['a']]) == good, ('mp', it['n'])
    wr = []
    for i, o in enumerate(it['o']):
        if i == it['a']: continue
        s = setof(o); bad = sorted(s - good, key=ROM.index); miss = sorted(good - s, key=ROM.index)
        why = []
        if bad: why.append(' ও '.join(bad) + ' নং তথ্য ভুল, তাই এই অপশন গ্রহণযোগ্য নয়')
        if miss: why.append(' ও '.join(miss) + ' নং তথ্য সঠিক হলেও বাদ পড়েছে')
        wr.append((o, '; '.join(why) + '।'))
    return 'প্রতিটি তথ্য যাচাই করি:\n' + '\n'.join(blocks), wr
def main(cid, ch):
    import encjs
    bank = encjs.decode_file(str(ROOT / 'www/mcq.js'))['SOHOG_MCQ']
    items = [q for q in bank[cid][ch] if not q.get('del')]
    man = importlib.import_module(f'man_{cid}_{ch}'); STMT.update(getattr(man, 'STMT', {}))
    out, miss, fail = {}, [], []
    of = HERE / f'{cid}_{ch}.json'
    prev = json.loads(of.read_text(encoding='utf-8')) if of.exists() else {}
    OLD = getattr(man, 'OLD', {})
    for it in items:
        old = OLD.get(it['n'], prev.get('_old', {}).get(str(it['n']), it.get('e', '')))
        r = None
        if it['n'] in man.M: r = man.M[it['n']]
        else:
            try: r = h_mp(it, old) if it.get('mp') else run(it)
            except Exception as e: fail.append((it['n'], repr(e)[:150])); continue
        if not r: miss.append(it['n']); continue
        steps, wr = r
        if isinstance(wr, dict): wr = [(it['o'][i], w) for i, w in sorted(wr.items())]
        assert len(wr) == len(it['o']) - 1, ('wr', it['n'])
        out[str(it['n'])] = fmt('', it['o'][it['a']], steps, wr)
    out['_old'] = {str(it['n']): OLD.get(it['n'], prev.get('_old', {}).get(str(it['n']), it.get('e', ''))) for it in items}
    of.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print('done', len(out) - 1, 'missing', len(miss), miss[:200]); print('fail', len(fail)); print('NOSTMT', NOSTMT); [print(f) for f in fail]
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
