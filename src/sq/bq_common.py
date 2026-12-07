# gen_bq_<বোর্ড><সাল>.py এর সাধারণ শেষাংশ (exec দিয়ে চলে): TAG, SQ, CQ, TITLE, SID, ORDER ('sc' = আগে সংক্ষিপ্ত, 'cs' = আগে সৃজনশীল) থেকে
# SITEMS (অধ্যায়ের সংক্ষিপ্ত), ITEMS (অধ্যায়ের সৃজনশীল) ও SET (প্রশ্নব্যাংকের পূর্ণ সেট) বানায়।
SEC = {'ক': 'বীজগণিত', 'খ': 'জ্যামিতি', 'গ': 'ত্রিকোণমিতি ও পরিমিতি', 'ঘ': 'পরিসংখ্যান'}
def tagged(t): return t + ('\n' + TAG.strip() if '|' in t.split('\n')[-1] else TAG)
SITEMS, ITEMS = [], []
for L_, ch, lv, q_, a_ in SQ: SITEMS.append((ch, {'n': f'{SID}_{L_}', 'q': tagged(q_), 'a': a_, 'lv': lv, 'ex': 'বোর্ড'}))
for no, ch, sec, st, p_, a_ in CQ:
    assert len(p_) == 3 and a_.count('ক)') == 1 and a_.count('খ)') == 1 and a_.count('গ)') == 1 and a_.index('ক)') < a_.index('খ)') < a_.index('গ)'), no
    ITEMS.append((ch, {'n': f'{SID}_{no}', 'ex': 'বোর্ড', 'stem': tagged(st), 'p': p_, 'a': a_}))
assert len(SITEMS) == 15 and len(ITEMS) == 8, (len(SITEMS), len(ITEMS))
SET = {'id': SID, 'cid': 'c10', 'kind': 'board', 'title': TITLE, 'meta': 'এসএসসি · গণিত · বিষয় কোড ১০৯', 'mins': 150, 'marks': 70, 'tag': TAG.strip(), 'order': ORDER,
       'sNote': 'যে কোনো দশটি প্রশ্নের উত্তর দাও: ২×১০ = ২০', 'cNote': 'প্রতিটি বিভাগ থেকে কমপক্ষে একটি করে মোট পাঁচটি প্রশ্নের উত্তর দাও: ১০×৫ = ৫০',
       's': [{'ch': ch, 'n': it['n'], 'l': it['n'].split('_')[1]} for ch, it in SITEMS],
       'c': [{'ch': ch, 'n': it['n'], 'no': no, 'sec': sec + '-বিভাগ: ' + SEC[sec]} for (ch, it), (no, _, sec, *_r) in zip(ITEMS, CQ)]}
