# বোর্ডের MCQ অংশের সাধারণ লেজ: MQ = [(নং, অধ্যায়, মান, প্রশ্ন, [৪ অপশন], সঠিক সূচক, ব্যাখ্যা)], MSID (যেমন 'cu26') → MITEMS ও SET['m']
assert [r[0] for r in MQ] == list(range(1, len(MQ) + 1))
MITEMS = []
for no, ch, lv, q_, o_, a_, e_ in MQ:
    assert len(o_) == 4 and len(set(o_)) == 4 and 0 <= a_ < 4, no
    MITEMS.append((ch, {'q': q_ + TAG, 'o': o_, 'a': a_, 'e': e_, 'lv': lv, 'b': f'{MSID}_m{no}'}))
SET['m'] = [{'ch': ch, 'b': it['b']} for ch, it in MITEMS]
