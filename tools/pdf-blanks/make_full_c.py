# C 덱(전범위 암기 퀴즈) 생성: python3 make_full_c.py <저장소 decks/foodchem>
import json, os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c_common import deck
OUT = sys.argv[1]
UNITS = sys.argv[2:] or ["c_protein"]
made = []
for u in UNITS:
    for did, title, items, *grp in importlib.import_module(u).DECKS:
        fn = did.replace("foodchem-", "") + ".json"
        json.dump(deck(did, title, items, *grp), open(os.path.join(OUT, fn), "w"), ensure_ascii=False, indent=1)
        made.append((fn, len(items)))
for fn, n in made: print(fn, n)
print("총", sum(n for _, n in made), "문항")
