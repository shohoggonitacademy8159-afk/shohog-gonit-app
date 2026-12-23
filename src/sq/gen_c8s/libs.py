"""৮ম বিজ্ঞান (c8s) সৃজনশীল: cq_c8s_N.json — n = b1…b18, ৪ অংশ (ক–ঘ)।"""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
def save(ch, items):
    out = []
    for i, (ex, lv, stem, p, a) in enumerate(items, 1):
        assert len(p) == 4 and len(a) == 4, (ch, i)
        out.append({"n": f"b{i}", "ex": ex, "stem": stem, "p": list(p), "a": '\n'.join(f"{k}) {t}" for k, t in zip('কখগঘ', a)), "lv": lv})
    assert len(out) == 18, (ch, len(out))
    json.dump(out, open(D + f'cq_c8s_{ch}.json', 'w'), ensure_ascii=False, indent=1); print(ch, len(out))
