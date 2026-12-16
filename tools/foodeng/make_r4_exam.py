# 식품공학 4회전(섞기) 덱 + 실전 모의고사 덱 생성
# - 4회전: 개념마다 1문항 + 강의 넘나드는 비교 문항을, 정해진 순서로 섞어 6덱에 나눔(모든 덱에 13~24강이 섞임)
# - 실전: 3회분 × 25문항. 문제 앞에는 개념 이름 대신 "[실전 N회]"만 붙임(실제 시험처럼). 해설엔 핵심 문장 유지
# 실행(저장소 맨 위): python3 tools/foodeng/make_r4_exam.py
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
from make_r1 import DECKS as R1_DECKS  # noqa: E402
from make_formulas import DECKS as F_DECKS  # noqa: E402
from r1_common import build, save_cache  # noqa: E402
from common import write_deck  # noqa: E402
from r4_data import R4, EXTRA  # noqa: E402
from exam_data import EXAMS  # noqa: E402

CONCEPTS = {c["name"]: c for _, _, cs in R1_DECKS + F_DECKS for c in cs}
r1_names = {c["name"] for _, _, cs in R1_DECKS for c in cs}
assert set(R4) == r1_names, f"4회전 빠짐: {r1_names - set(R4)} / 남음: {set(R4) - r1_names}"


def one(name, q):
    """개념 하나 + 문항 하나 → 완성된 문항 딕셔너리(태그·출처·핵심 포함)"""
    assert name in CONCEPTS, f"모르는 개념: {name}"
    return build([dict(CONCEPTS[name], qs=[q])])[0]


# ── 4회전 ──
items = [one(n, q) for n, q in R4.items()] + [one(n, q) for n, q in EXTRA]
random.Random(20261210).shuffle(items)  # 고정 시드: 다시 만들어도 같은 덱 구성(문제 id 유지)
N = 6
total4 = 0
for k in range(N):
    part = items[k::N]
    deck = write_deck(f"decks/foodeng/r4-{k + 1:02d}-mixed.json", f"foodeng-r4-{k + 1:02d}",
                      f"4회전 · 섞기 {'①②③④⑤⑥'[k]} (13~24강 전체)", part)
    total4 += len(deck["questions"])

# ── 실전 모의고사 ──
total_e = 0
for k, exam in enumerate(EXAMS, 1):
    qs = []
    for name, q in exam:
        item = one(name, q)
        c = CONCEPTS[name]
        item["question"] = item["question"].replace(f"[{c['unit']} · {c['name']}]", f"[실전 {k}회]", 1)
        qs.append(item)
    deck = write_deck(f"decks/foodeng/exam-{k}.json", f"foodeng-exam-{k}", {4: f"실전 모의고사 4회 (중간고사 유형, {len(qs)}문항)", 5: f"실전 모의고사 5회 (나올 것 같은 핵심만, {len(qs)}문항)"}.get(k, f"실전 모의고사 {k}회 (13~24강, {len(qs)}문항)"), qs)
    total_e += len(deck["questions"])

save_cache()
print(f"4회전 {total4}문항 ({N}덱) · 실전 {total_e}문항 ({len(EXAMS)}회)")
