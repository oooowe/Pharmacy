# 기출 원문 덱(A) 생성: python3 tools/haccp/make_past.py  (저장소 최상위에서 실행)
# past_data.py 의 데이터를 decks/haccp/past-<연도>.json 으로 쓴다.
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from past_data import PAST  # noqa: E402

OUT = "decks/haccp"


def short(text, n=32):
    # 보기 풀이에서 긴 보기는 앞부분만 보여 준다(앱이 보기 순서를 섞으므로 번호 대신 글자로 가리킴)
    return text if len(text) <= n else text[:n] + "…"


def build(year):
    data = PAST[year]
    qs = []
    for d in data["qs"]:
        c = d["c"]
        ans = c[d["a"] - 1]
        src = "원문에 표기된 정답" if d["given"] else "원문에 정답이 없어 해설로 확정"
        lines = [f"정답: {ans}", f"({src})"]
        if d.get("recon"):
            lines.append(f"(재구성: {d['recon']})")
        lines += ["", "해설:", d["exp"], "", "보기 풀이:"]
        for choice, note in zip(c, d["notes"]):
            lines.append(f"· {short(choice)} → {note}")
        qs.append({
            "id": d["n"],
            "question": f"[{year} 3회 {d['n']}번] {d['q']}",
            "choices": c,
            "answer": ans,
            "explanation": "\n".join(lines),
        })
        assert len(c) == len(d["notes"]), (year, d["n"])
    return {
        "deckId": f"haccp-past-{year}",
        "subject": "스마트 HACCP",
        "title": f"A · 기출 {data['title']} (원문 그대로)",
        "questions": qs,
    }


os.makedirs(OUT, exist_ok=True)
for y in sorted(PAST, reverse=True):
    deck = build(y)
    path = f"{OUT}/past-{y}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, indent=1)
    print(path, len(deck["questions"]))
