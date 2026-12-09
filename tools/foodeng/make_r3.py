# 식품공학 3회전(적용) 덱 14개 생성 — 1회전과 같은 개념·핵심 문장, 새 문항(처음 보는 사례 + 중간고사 모양 빈칸·순서)
# 실행(저장소 맨 위): python3 tools/foodeng/make_r3.py
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from make_r1 import DECKS  # noqa: E402  (1회전 덱 구성 재사용)
from r1_common import make, save_cache  # noqa: E402
from r3_data_a import R3A  # noqa: E402
from r3_data_b import R3B  # noqa: E402
from r3_data_c import R3C  # noqa: E402

R3 = {**R3A, **R3B, **R3C}
names = {c["name"] for _, _, cs in DECKS for c in cs}
assert set(R3) == names, f"빠짐: {names - set(R3)} / 남음: {set(R3) - names}"

total = n_short = 0
for i, (fname, title, concepts) in enumerate(DECKS, 1):
    r3c = [dict(c, qs=R3[c["name"]]) for c in concepts]
    deck = make(fname.replace("r1-", "r3-"), f"foodeng-r3-{i:02d}", title.replace("1회전", "3회전"), r3c)
    total += len(deck["questions"])
    n_short += sum("choices" not in q for q in deck["questions"])
save_cache()
print(f"3회전 합계 {total}문항 (빈칸 단답 {n_short} · 객관식 {total - n_short})")
