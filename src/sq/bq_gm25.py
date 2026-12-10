# এসএসসি সাধারণ গণিত ২০২৫ (শুধু সৃজনশীল, ১১টি প্রশ্ন, যেকোনো ৭টি) — gen_bq_dh25/my25/rj25 এর সাধারণ অংশ: ITEMS ও প্রশ্নব্যাংক SET তৈরি
SEC = [('ক', 'বীজগণিত', (1, 2, 3)), ('খ', 'জ্যামিতি', (4, 5, 6)), ('গ', 'ত্রিকোণমিতি ও পরিমিতি', (7, 8, 9)), ('ঘ', 'পরিসংখ্যান', (10, 11))]
def _sec(no): return next(f'{a}-বিভাগ: {b}' for a, b, nos in SEC if no in nos)
SUP = '²³⁴⁵⁶⁷⁸⁹¹⁰'
def fixpow(t):
    """'(x + 1)²/(…)' কে '((x + 1)²)/(…)' করে — নইলে ভগ্নাংশের লবে শুধু ² বসে"""
    i = 0
    while i < len(t):
        if t[i] == ')' and i + 1 < len(t) and t[i + 1] in SUP:
            k = i + 1
            while k < len(t) and t[k] in SUP: k += 1
            if k < len(t) and t[k] == '/':
                d, j = 0, i
                while j >= 0:
                    d += t[j] == ')'; d -= t[j] == '('
                    if d == 0: break
                    j -= 1
                if j >= 0 and not (j > 0 and t[j - 1] == '(' and t[k - 1:k + 1] and False):
                    t = t[:j] + '(' + t[j:k] + ')' + t[k:]; i = k + 2; continue
        i += 1
    j = t.find('/√(')
    while j >= 0:   # '/√(…)' কে '/(√(…))' — নইলে হরে শুধু √ বসে
        d, k = 0, j + 2
        while k < len(t):
            d += t[k] == '('; d -= t[k] == ')'
            if d == 0: break
            k += 1
        t = t[:j + 1] + '(' + t[j + 1:k + 1] + ')' + t[k + 1:]; j = t.find('/√(', j + 3)
    return t
def make(Q, sid, tag, title, npre=None):   # npre: প্রশ্নের n এর উপসর্গ (না দিলে sid)
    npre = npre or sid
    def tagged(t): return t + ('\n' + tag.strip() if '|' in t.split('\n')[-1] else tag)
    items, cs = [], []
    for ch, no, st, p_, ans in Q:
        if st.startswith('@'):   # অন্য ফাইলে আগে থেকে থাকা একই বোর্ড প্রশ্ন (নম্বর বদলায় না): শুধু সেটে যোগ
            cs.append({'ch': ch, 'n': st[1:], 'no': no, 'sec': _sec(no)}); continue
        bad = [ans[max(0, i - 12):i + 2] for k in ('ক)', 'খ)', 'গ)') for i in [j for j in range(len(ans)) if ans.startswith(k, j)]]
        assert len(p_) == 3 and [ans.count(k) for k in ('ক)', 'খ)', 'গ)')] == [1, 1, 1] and ans.index('ক)') < ans.index('খ)') < ans.index('গ)'), (sid, no, bad)
        items.append((ch, {'n': f'{npre}_{no}', 'ex': 'বোর্ড', 'stem': fixpow(tagged(st)), 'p': [fixpow(x) for x in p_], 'a': fixpow(ans)}))
        cs.append({'ch': ch, 'n': f'{npre}_{no}', 'no': no, 'sec': _sec(no)})
    assert [q[1] for q in Q] == list(range(1, 12))
    SET = {'id': sid, 'cid': 'c10', 'kind': 'board', 'title': title, 'meta': 'এসএসসি · গণিত · বিষয় কোড ১০৯', 'mins': 150, 'marks': 70, 'tag': tag.strip(),
           'sNote': '', 'cNote': 'ক বিভাগ (বীজগণিত) থেকে দুটি, খ বিভাগ (জ্যামিতি) থেকে দুটি, গ বিভাগ (ত্রিকোণমিতি ও পরিমিতি) থেকে দুটি এবং ঘ বিভাগ (পরিসংখ্যান) থেকে একটি করে মোট সাতটি প্রশ্নের উত্তর দাও: ১০×৭ = ৭০',
           's': [], 'm': [], 'c': cs}
    return items, SET
