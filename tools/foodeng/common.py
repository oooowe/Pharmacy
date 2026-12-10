# 식품공학 덱 생성 공통 도구
# - num(): 숫자 정답의 여러 표기(반올림·단위·쉼표)를 만들어 준다 (앱은 공백 제거·소문자화만 하므로 표기를 미리 넣어 둔다)
# - mcq(), short(): 문항 딕셔너리 만들기
# - write_deck(): 덱 저장 + 보기 길이 점검(정답만 확연히 긴 보기 경고)
import json
import re
import os

SUBJECT = "식품공학"


def num(values, units=()):
    """values: 인정할 숫자 표기 목록, units: 붙여도 되는 단위 목록"""
    out = []
    for v in values:
        forms = {v, v.replace(",", "")}
        for f in list(forms):
            out.append(f)
            for u in units:
                out.append(f + u)
    seen, res = set(), []
    for a in out:
        k = a.replace(" ", "").lower()
        if k not in seen:
            seen.add(k)
            res.append(a)
    return res


def mcq(tag, question, answer, wrongs, expl, core):
    return {
        "question": f"[{tag}] {question}",
        "choices": [answer] + list(wrongs),
        "answer": answer,
        "explanation": f"{expl}\n\n핵심: {core}",
    }


def short(tag, question, answers, expl, core):
    return {
        "question": f"[{tag}] {question}",
        "answer": answers,
        "explanation": f"{expl}\n\n핵심: {core}",
    }


def length_warnings(deck):
    """정답 보기가 오답 중 가장 긴 것의 1.4배 이상이고 8자 이상 길면 경고"""
    warns = []
    for q in deck["questions"]:
        ch = q.get("choices")
        if not ch or ch == ["O", "X"] or set(ch) == {"O", "X"}:
            continue
        a = q["answer"]
        longest_wrong = max(len(c) for c in ch if c != a)
        if len(a) >= longest_wrong * 1.4 and len(a) - longest_wrong >= 8:
            warns.append(f"  id {q['id']}: 정답만 긺 ({len(a)} vs {longest_wrong})")
    return warns


def group_of(title):
    """앱에서 과목 안 묶음(group): 제목 앞의 'N회전'·'식의 의미'·'예제 계산'. 새 회전 덱도 자동으로 묶인다."""
    m = re.match(r"(\d+회전)", title)
    if m:
        return m.group(1)
    if title.startswith("실전 모의고사"):
        return "실전 모의고사"
    if title.startswith("식의 의미"):
        return "식의 의미"
    if title.startswith("예제 계산"):
        return "예제 계산 (참고용 · 계산은 시험에 안 나옴)"
    return None


def write_deck(path, deck_id, title, questions):
    for i, q in enumerate(questions, 1):
        q["id"] = i
    deck = {
        "deckId": deck_id,
        "subject": SUBJECT,
        **({"group": group_of(title)} if group_of(title) else {}),
        "title": title,
        "questions": [
            {k: q[k] for k in ("id", "question", "choices", "answer", "explanation") if k in q}
            for q in questions
        ],
    }
    assert len(questions) <= 30, f"{path}: {len(questions)}문항 (30 초과)"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, indent=2)
        f.write("\n")
    w = length_warnings(deck)
    print(f"{path}: {len(questions)}문항" + (" — 보기 길이 경고\n" + "\n".join(w) if w else ""))
    return deck
