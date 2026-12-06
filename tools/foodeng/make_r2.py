# 식품공학 2회전(구별) 덱 14개 생성 — 1회전과 같은 개념·핵심 문장, 새 문항(O/X·짝 구별)
# 실행(저장소 맨 위): python3 tools/foodeng/make_r2.py
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from make_r1 import DECKS  # noqa: E402  (1회전 덱 구성 재사용)
from r1_common import make, save_cache  # noqa: E402
from r2_data_a import R2A  # noqa: E402
from r2_data_b import R2B  # noqa: E402
from r2_data_c import R2C  # noqa: E402

R2 = {**R2A, **R2B, **R2C}
names = {c["name"] for _, _, cs in DECKS for c in cs}
assert set(R2) == names, f"빠짐: {names - set(R2)} / 남음: {set(R2) - names}"

total = ox_o = ox_x = 0
for i, (fname, title, concepts) in enumerate(DECKS, 1):
    r2c = [dict(c, qs=R2[c["name"]]) for c in concepts]
    deck = make(fname.replace("r1-", "r2-"), f"foodeng-r2-{i:02d}", title.replace("1회전", "2회전"), r2c)
    total += len(deck["questions"])
    for q in deck["questions"]:
        if q.get("choices") == ["O", "X"]:
            ox_o += q["answer"] == "O"
            ox_x += q["answer"] == "X"
save_cache()
print(f"2회전 합계 {total}문항 (O/X {ox_o + ox_x}: O {ox_o} · X {ox_x})")
