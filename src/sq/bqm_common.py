# এসএসসি সাধারণ গণিত ২০২৩–২০২৫ বোর্ডের বহুনির্বাচনি (৩০টি) — gen_bqm_<sid>.py এর সাধারণ অংশ।
# MQ = [(নং, অধ্যায়, মান, প্রশ্ন, [৪ অপশন], সঠিক সূচক, ব্যাখ্যা)] → MITEMS [(অধ্যায়, প্রশ্ন)], M (সেটের 'm')
# b = '<sid>_m<নং>' (স্থায়ী পরিচয়); অধ্যায়ের MCQ-তে src/mcq/ext/L4_c10_<ch>.json হয়ে আগের সব প্রশ্নের পরে বসে।
MI = "\nনিচের কোনটি সঠিক?"
OPT3 = ["i ও ii", "i ও iii", "ii ও iii", "i, ii ও iii"]
def FIG(sid, no): return f"\n[[চিত্র:qimg/{sid}m_{no}.png]]"
def build(MQ, SID, TAG):
    assert [r[0] for r in MQ] == list(range(1, len(MQ) + 1)) and len(MQ) == 30, SID
    items = []
    for no, ch, lv, q_, o_, a_, e_ in MQ:
        assert len(o_) == 4 and len(set(o_)) == 4 and 0 <= a_ < 4 and lv in ('সহজ', 'মধ্যম', 'কঠিন') and 1 <= ch <= 17, (SID, no)
        items.append((ch, {'q': q_ + TAG, 'o': o_, 'a': a_, 'e': e_, 'lv': lv, 'b': f'{SID}_m{no}'}))
    return items, [{'ch': ch, 'b': it['b']} for ch, it in items]
