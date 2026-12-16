# 식품미생물학실험 덱 전부 만들기 + decks/index.json 갱신
# 실행: python3 tools/foodmicro/make_all.py   (저장소 맨 위 폴더에서)
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import common
from a_basic import A1, A2, A3
from b_round1 import B1, B2, B3
from c_round2 import C1, C2, C3
from d_jokbo import D1, D2, D3
from e_mock import E1
from f_short import F1, F2
from g_hard import G

OUT = "decks/foodmicro"
os.makedirs(OUT, exist_ok=True)

GA, GB, GC, GD, GE = "A · 기본 개념", "B · 1회전 외우기", "C · 2회전 구별", "D · 족보 대비", "E · 실전 모의"
GF = "F · 단답 총정리"
SPEC = [
    ("basic-1.json", "foodmicro-basic-1", GA, "A-1 · 2·3강 멸균·배지·도말", A1),
    ("basic-2.json", "foodmicro-basic-2", GA, "A-2 · 4강 계대배양·관찰·세균수", A2),
    ("basic-3.json", "foodmicro-basic-3", GA, "A-3 · 5·6강 염색·시험·PCR", A3),
    ("r1-1.json", "foodmicro-r1-1", GB, "1회전 · 2·3강", B1),
    ("r1-2.json", "foodmicro-r1-2", GB, "1회전 · 4강", B2),
    ("r1-3.json", "foodmicro-r1-3", GB, "1회전 · 5·6강", B3),
    ("r2-1.json", "foodmicro-r2-1", GC, "2회전 · 2·3강", C1),
    ("r2-2.json", "foodmicro-r2-2", GC, "2회전 · 4강", C2),
    ("r2-3.json", "foodmicro-r2-3", GC, "2회전 · 5·6강", C3),
    ("jokbo-1.json", "foodmicro-jokbo-1", GD, "D-1 · 기말 족보 + 변형", D1),
    ("jokbo-zym.json", "foodmicro-jokbo-zym", GD, "D-2 · API ZYM ⚠노트 밖", D2),
    ("jokbo-2.json", "foodmicro-jokbo-2", GD, "D-3 · 족보 스타일 2탄", D3),
    ("mock-1.json", "foodmicro-mock-1", GE, "실전 모의 · 전 범위", E1),
    ("short-1.json", "foodmicro-short-1", GF, "단답 총정리 1 · 2·3·4강", F1),
    ("short-2.json", "foodmicro-short-2", GF, "단답 총정리 2 · 5·6강·API ZYM", F2),
    ("short-3.json", "foodmicro-short-3", GF, "단답 총정리 3 · 안 외워지는 단어만", G),
]

paths = [common.deck(OUT, f, did, g, t, items) for f, did, g, t, items in SPEC]

idx_path = "decks/index.json"
idx = json.load(open(idx_path, encoding="utf-8"))
idx["decks"] = [p for p in idx["decks"] if not p.startswith("foodmicro/")] + paths
with open(idx_path, "w", encoding="utf-8") as f:
    json.dump(idx, f, ensure_ascii=False, indent=2)
    f.write("\n")

total = sum(len(s[4]) for s in SPEC)
mc = sum(1 for s in SPEC for q in s[4] if "choices" in q)
print(f"덱 {len(SPEC)}개, 문항 {total}개 (객관식 {mc}, 단답 {total - mc})")
for w in common.WARN:
    print("⚠ 보기 길이:", w)
