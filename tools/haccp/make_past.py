# 기출 원문 덱(A) 생성: python3 tools/haccp/make_past.py  (저장소 최상위에서 실행)
# past_data.py 의 데이터를 decks/haccp/past-<연도>.json 으로 쓴다.
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from past_data import PAST  # noqa: E402
import past_data_2025  # noqa: E402,F401  (2025년 제1·2회를 PAST에 추가)
import past_data_extra  # noqa: E402,F401  (슬라이드·문제집 추가 기출 3문항)
import past_data_wisaengsa  # noqa: E402,F401  (위생사 2025 제47회)
import past_data_ws_2022  # noqa: E402,F401  (위생사 2022 제44회)
import past_data_ws_2021  # noqa: E402,F401  (위생사 2021 제43회)
import past_data_ws_2020  # noqa: E402,F401  (위생사 2020 제42회)

# 덱 키 → (문제 앞 표시, deckId, 파일명). 2025(제3회)는 처음 만든 덱이라 deckId를 그대로 둔다.
META = {
    "2025-1": ("2025 1회", "haccp-past-2025-1", "past-2025-1.json"),
    "2025-2": ("2025 2회", "haccp-past-2025-2", "past-2025-2.json"),
    2025: ("2025 3회", "haccp-past-2025", "past-2025.json"),
    2024: ("2024 3회", "haccp-past-2024", "past-2024.json"),
    2023: ("2023 3회", "haccp-past-2023", "past-2023.json"),
    "extra": ("추가 기출", "haccp-past-extra", "past-extra.json"),
    "w47-food": ("위생사 47회 2교시", "haccp-ws47-food", "ws47-food.json"),
    "w47-law": ("위생사 47회", "haccp-ws47-law", "ws47-law.json"),
    "w44-food": ("위생사 44회 2교시", "haccp-ws44-food", "ws44-food.json"),
    "w44-law": ("위생사 44회", "haccp-ws44-law", "ws44-law.json"),
    "w43-food": ("위생사 43회 2교시", "haccp-ws43-food", "ws43-food.json"),
    "w43-law": ("위생사 43회", "haccp-ws43-law", "ws43-law.json"),
    "w42-food": ("위생사 42회 2교시", "haccp-ws42-food", "ws42-food.json"),
    "w42-law": ("위생사 42회", "haccp-ws42-law", "ws42-law.json"),
}

# 홈 화면 묶음(group)과 푸는 순서 번호 — 사용자 요청 "추천대로 정리"(2026-12-10).
# 1단계 HACCP 핵심 → 2단계 최신(2025) 기출 → 3단계 이전 기출. 덱 순서는 decks/index.json 순서를 따른다.
G1, G2, G3 = "1단계 · HACCP 핵심 (먼저)", "2단계 · 최신 기출 2025", "3단계 · 이전 기출 2024~2020"
STEP = {
    "2025-1": (G2, "2-1"), "2025-2": (G2, "2-2"), 2025: (G2, "2-3"),
    "w47-food": (G2, "2-4"), "w47-law": (G2, "2-5"), "extra": (G2, "2-6"),
    2024: (G3, "3-1"), 2023: (G3, "3-2"),
    "w44-food": (G3, "3-3"), "w43-food": (G3, "3-4"), "w42-food": (G3, "3-5"),
    "w44-law": (G3, "3-6"), "w43-law": (G3, "3-7"), "w42-law": (G3, "3-8"),
}


def group_of(key):
    return STEP[key][0]


def title_of(key, title):
    t = f"{STEP[key][1]} · 기출 {title}"
    if str(key).endswith("-law"):
        t += " — 시간 없으면 생략"
    return t

# 다른 회차와 같은 문제(보기 4개가 같거나 보기 하나만 다르고 정답이 같음)는 새 회차 덱에서 뺀다.
# (뺀 문제 키, 번호) → (남겨 둔 문제 키, 번호). 남긴 문제 해설에는 '반복 출제'를 적는다. (사용자 요청 2026-12-08)
DUP = {
    ("2025-1", 16): (2023, 3),   # 식품공전 총칙 ( ) = 국제식품규격위원회 — 오답 보기 하나만 다름
    ("2025-2", 2): (2025, 13),   # 식품위생감시원 직무가 아닌 것
    ("2025-2", 3): ("2025-1", 17),  # HACCP 팀장 책무가 아닌 것
    ("2025-2", 4): (2023, 9),    # 살모넬라 옳지 않은 것
    ("2025-2", 14): (2023, 10),  # cold chain 어패류 → 호냉균 (보기 표기만 조금 다름)
    ("2025-2", 18): (2025, 6),   # 입실 개인위생처리 순서
}
REPEAT = {}
for (k, n), keep in DUP.items():
    REPEAT.setdefault(keep, []).append(f"{META[k][0]} {n}번")

# 덱에는 없지만 사진(회차 미상 문제집 페이지)에서 같은 문제가 또 보인 경우 (2026-12-08 사진 20장)
for keep in [("2025-1", 8), ("2025-2", 5)]:
    REPEAT.setdefault(keep, []).append("문제집의 다른 회차(보기 순서만 다름)")

OUT = "decks/haccp"


def short(text, n=32):
    # 보기 풀이에서 긴 보기는 앞부분만 보여 준다(앱이 보기 순서를 섞으므로 번호 대신 글자로 가리킴)
    return text if len(text) <= n else text[:n] + "…"


def build(year):
    data = PAST[year]
    label, deck_id, _ = META[year]
    qs = []
    for d in data["qs"]:
        if (year, d["n"]) in DUP:
            continue
        c = d["c"]
        ans = c[d["a"] - 1]
        src = d.get("src") or ("원문에 표기된 정답" if d["given"] else "원문에 정답이 없어 해설로 확정")
        lines = [f"정답: {ans}", f"({src})"]
        if (year, d["n"]) in REPEAT:
            lines.append("(반복 출제: " + ", ".join(REPEAT[(year, d["n"])]) + "에도 같은 문제)")
        if d.get("recon"):
            lines.append(f"(재구성: {d['recon']})")
        lines += ["", "해설:", d["exp"], "", "보기 풀이:"]
        for choice, note in zip(c, d["notes"]):
            lines.append(f"· {short(choice)} → {note}")
        qs.append({
            "id": d.get("id", d["n"]),
            "question": f"[{d.get('tag') or label + ' ' + str(d['n']) + '번'}] {d['q']}",
            "choices": c,
            "answer": ans,
            "explanation": "\n".join(lines),
        })
        assert len(c) == len(d["notes"]), (year, d["n"])
    return {
        "deckId": deck_id,
        "subject": "스마트 HACCP",
        "group": group_of(year),
        "title": title_of(year, data["title"]),
        "questions": qs,
    }


os.makedirs(OUT, exist_ok=True)
for y in META:
    deck = build(y)
    path = f"{OUT}/{META[y][2]}"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, indent=1)
    print(path, len(deck["questions"]))


# HACCP 핵심 모음: 위 덱들에서 HACCP 원칙·선행요건·위생관리 문항만 한 덱으로 모은다 (사용자 요청 2026-12-10).
# 문항 내용은 원래 덱과 같고, 기록(정답률)은 이 덱 따로 쌓인다. 순서 = 12절차 흐름 → 선행요건 → 위생관리.
CORE = [
    ("w47-food", 74), (2023, 5), (2024, 13), ("2025-1", 2), ("w47-food", 75),
    ("2025-1", 1), ("2025-1", 17), (2025, 4), ("2025-2", 17), (2025, 3),
    (2025, 18), ("extra", 3), ("2025-2", 10), (2023, 14),
    ("2025-2", 20), ("2025-1", 3), ("2025-1", 15), ("2025-2", 7), (2023, 7),
    ("2025-1", 8), (2025, 5), (2025, 6), ("2025-2", 9), (2025, 9),
    ("2025-1", 10), (2024, 15), (2025, 8), ("extra", 1),
    # 2026-12-10 추가(사용자 요청 "핵심 모음에도 넣었어?"). 기존 문항 번호(기록)를 지키려고 뒤에 붙인다.
    ("extra", 6), ("w44-law", 318), ("w43-food", 75), ("w42-food", 75), ("w43-food", 74), ("w42-food", 74),
    ("extra", 4), ("w44-food", 75), ("w44-food", 74),
    ("extra", 5), ("w44-law", 8), ("w43-law", 11),
]
core_qs = []
for k, n in CORE:
    src = next(q for q in build(k)["questions"] if q["id"] == n)
    core_qs.append(dict(src, id=len(core_qs) + 1))
core = {
    "deckId": "haccp-core",
    "subject": "스마트 HACCP",
    "group": G1,
    "title": "1-1 · HACCP 핵심 모음 (기출 중 HACCP 원칙·선행요건·위생관리·인증 대상)",
    "questions": core_qs,
}
with open(f"{OUT}/core.json", "w", encoding="utf-8") as f:
    json.dump(core, f, ensure_ascii=False, indent=1)
print(f"{OUT}/core.json", len(core_qs))

# 식중독균 모음 → 비슷한 균끼리 20문항씩 두 덱 (사용자 요청 2026-12-13 "비슷한것끼리 나눠서 20개 20개로")
# ① 독소형·포자형성균(황색포도상구균, 보툴리눔, 웰치, 세레우스, 히스타민) ② 감염형균(살모넬라, 비브리오, 대장균, 캠필로박터, 여시니아, 리스테리아)
GERM_DECKS = [
    ("haccp-germs-toxin", "germs-1-toxin.json", "2-7 · 식중독균 ① 독소형·포자형성균 (황색포도상구균·보툴리눔·웰치·세레우스)", [
        (2025, 16), ("w43-food", 52),                                              # 감염형·독소형 구별
        ("w47-food", 52), (2025, 2), ("2025-1", 12), ("w44-food", 50), ("w42-food", 50), ("w43-law", 324),  # 황색포도상구균
        ("w47-food", 53), ("2025-1", 9), ("2025-2", 15), (2023, 1), ("w42-food", 51), ("w44-law", 324),    # 보툴리눔
        (2023, 11), ("w43-food", 53),                                              # 치사율
        ("w44-food", 51), ("w42-food", 46),                                        # 웰치
        ("w42-food", 52), ("w42-food", 53)]),                                      # 세레우스, 히스타민
    ("haccp-germs-infect", "germs-2-infect.json", "2-8 · 식중독균 ② 감염형균 (살모넬라·비브리오·대장균·캠필로박터·여시니아·리스테리아)", [
        ("w47-food", 47), (2023, 9), ("w44-law", 322),                             # 살모넬라
        ("w47-food", 48), (2025, 14), ("w44-food", 47), ("w42-food", 47),          # 장염비브리오
        ("2025-1", 18), (2025, 19), ("w43-food", 49), ("w43-law", 323), ("w42-food", 48),  # 장출혈성대장균
        ("w47-food", 50), ("w44-food", 48), ("w43-food", 51),                      # 캠필로박터
        ("w47-food", 51), ("w44-food", 49), ("w42-food", 49),                      # 여시니아
        ("w47-food", 49), ("w43-food", 48)]),                                      # 리스테리아
]
for deck_id, fname, title, items in GERM_DECKS:
    assert len(items) == 20 and len(set(items)) == 20
    qs = []
    for k, n in items:
        src = next(q for q in build(k)["questions"] if q["id"] == n)
        qs.append(dict(src, id=len(qs) + 1))
    with open(f"{OUT}/{fname}", "w", encoding="utf-8") as f:
        json.dump({"deckId": deck_id, "subject": "스마트 HACCP", "group": G2, "title": title, "questions": qs},
                  f, ensure_ascii=False, indent=1)
    print(f"{OUT}/{fname}", len(qs))
