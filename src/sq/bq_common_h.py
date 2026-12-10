# উচ্চতর গণিত বোর্ড প্রশ্নের লিখিত অংশের সাধারণ শেষাংশ (exec দিয়ে চলে): TAG, SID, SQ, CQ, ORDER ও আগে থেকে থাকা SET (MCQ অংশ 'm' সহ) থেকে
# SITEMS (অধ্যায়ের সংক্ষিপ্ত), ITEMS (অধ্যায়ের সৃজনশীল) বানায় এবং SET এ লিখিত অংশ ('s', 'c') যোগ করে।
# SQ = [(অক্ষর, অধ্যায়, মান, প্রশ্ন, সমাধান)] ৭টি; CQ = [(নং, অধ্যায়, বিভাগ, উদ্দীপক, [ক, খ, গ], সমাধান)] ৭টি
SECH = {'ক': 'বীজগণিত', 'খ': 'জ্যামিতি ও ভেক্টর', 'গ': 'ত্রিকোণমিতি ও সম্ভাবনা'}
def tagged(t): return t + ('\n' + TAG.strip() if '|' in t.split('\n')[-1] else TAG)
SITEMS, ITEMS = [], []
for L_, ch, lv, q_, a_ in SQ: SITEMS.append((ch, {'n': f'{SID}_{L_}', 'q': tagged(q_), 'a': a_, 'lv': lv, 'ex': 'বোর্ড'}))
for no, ch, sec, st, p_, a_ in CQ:
    import re as _re
    _bad = [a_[max(0, m_.start() - 25):m_.end()] for k_ in ('ক)', 'খ)', 'গ)') for m_ in _re.finditer(_re.escape(k_), a_) if a_.count(k_) > 1]
    assert len(p_) == 3 and a_.count('ক)') == 1 and a_.count('খ)') == 1 and a_.count('গ)') == 1 and a_.index('ক)') < a_.index('খ)') < a_.index('গ)'), (no, _bad)
    ITEMS.append((ch, {'n': f'{SID}_c{no}', 'ex': 'বোর্ড', 'stem': tagged(st), 'p': p_, 'a': a_}))
assert len(SITEMS) == 7 and len(ITEMS) == 7, (len(SITEMS), len(ITEMS))
import re as _re2; _sc = _re2.search(r'\(সেট ([^)]+)\)', SET.get('meta', ''))
SET.update({'meta': 'এসএসসি · উচ্চতর গণিত · বিষয় কোড ১২৬' + (f' · MCQ সেট {_sc.group(1)}' if _sc else ''), 'mins': 155, 'marks': 50, 'order': ORDER,
       'sNote': 'যে কোনো পাঁচটি প্রশ্নের উত্তর দাও: ২×৫ = ১০', 'cNote': 'প্রতিটি বিভাগ থেকে কমপক্ষে একটি করে মোট চারটি প্রশ্নের উত্তর দাও: ১০×৪ = ৪০',
       's': [{'ch': ch, 'n': it['n'], 'l': it['n'].split('_')[1]} for ch, it in SITEMS],
       'c': [{'ch': ch, 'n': it['n'], 'no': no, 'sec': sec + '-বিভাগ: ' + SECH[sec]} for (ch, it), (no, _, sec, *_r) in zip(ITEMS, CQ)]})
