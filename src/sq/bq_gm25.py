# এসএসসি সাধারণ গণিত ২০২৫ (শুধু সৃজনশীল, ১১টি প্রশ্ন, যেকোনো ৭টি) — gen_bq_dh25/my25/rj25 এর সাধারণ অংশ: ITEMS ও প্রশ্নব্যাংক SET তৈরি
SEC = [('ক', 'বীজগণিত', (1, 2, 3)), ('খ', 'জ্যামিতি', (4, 5, 6)), ('গ', 'ত্রিকোণমিতি ও পরিমিতি', (7, 8, 9)), ('ঘ', 'পরিসংখ্যান', (10, 11))]
def _sec(no): return next(f'{a}-বিভাগ: {b}' for a, b, nos in SEC if no in nos)
def make(Q, sid, tag, title, npre=None):   # npre: প্রশ্নের n এর উপসর্গ (না দিলে sid)
    npre = npre or sid
    def tagged(t): return t + ('\n' + tag.strip() if '|' in t.split('\n')[-1] else tag)
    items, cs = [], []
    for ch, no, st, p_, ans in Q:
        if st.startswith('@'):   # অন্য ফাইলে আগে থেকে থাকা একই বোর্ড প্রশ্ন (নম্বর বদলায় না): শুধু সেটে যোগ
            cs.append({'ch': ch, 'n': st[1:], 'no': no, 'sec': _sec(no)}); continue
        bad = [ans[max(0, i - 12):i + 2] for k in ('ক)', 'খ)', 'গ)') for i in [j for j in range(len(ans)) if ans.startswith(k, j)]]
        assert len(p_) == 3 and [ans.count(k) for k in ('ক)', 'খ)', 'গ)')] == [1, 1, 1] and ans.index('ক)') < ans.index('খ)') < ans.index('গ)'), (sid, no, bad)
        items.append((ch, {'n': f'{npre}_{no}', 'ex': 'বোর্ড', 'stem': tagged(st), 'p': p_, 'a': ans}))
        cs.append({'ch': ch, 'n': f'{npre}_{no}', 'no': no, 'sec': _sec(no)})
    assert [q[1] for q in Q] == list(range(1, 12))
    SET = {'id': sid, 'cid': 'c10', 'kind': 'board', 'title': title, 'meta': 'এসএসসি · গণিত · বিষয় কোড ১০৯', 'mins': 150, 'marks': 70, 'tag': tag.strip(),
           'sNote': '', 'cNote': 'ক বিভাগ (বীজগণিত) থেকে দুটি, খ বিভাগ (জ্যামিতি) থেকে দুটি, গ বিভাগ (ত্রিকোণমিতি ও পরিমিতি) থেকে দুটি এবং ঘ বিভাগ (পরিসংখ্যান) থেকে একটি করে মোট সাতটি প্রশ্নের উত্তর দাও: ১০×৭ = ৭০',
           's': [], 'm': [], 'c': cs}
    return items, SET
