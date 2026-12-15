# 식품미생물학실험 덱 생성 공통 도구
# - 개념(핵심 문장)을 한 곳에 두고, 모든 회전의 해설 끝에 같은 핵심 문장을 붙인다.
# - 객관식 보기 길이 점검(정답만 확연히 긴 보기 경고)도 여기서 한다.
import json
import os

# 개념 이름 → (강, 핵심 문장)
CORE = {
    "고압증기멸균": ("2강", "고압증기멸균은 121℃에서 15분 — 내생포자(endospore)까지 죽이는 조건이다."),
    "배지 종류": ("2강", "Nutrient는 범용 배지, MRS는 유산균 배지(sodium acetate로 경쟁균 억제, pH 6.2–6.5)."),
    "배지 만들기": ("2강", "agar는 상온에서 안 녹음 → 121℃ 15분 멸균 → 80℃ 이하에서 열고 → 45–50℃로 식혀 약 25 mL 분주 → 굳으면 뒤집어 보관."),
    "순수 분리": ("3강", "순수 분리 = 섞인 균을 단일 콜로니로 떼어 냄 — 단일 콜로니는 미생물 하나에서 출발했다고 본다."),
    "획선도말": ("3강", "획선도말(streaking) = 백금이를 벌겋게 화염살균하며 45–150° 각도로 선을 이어 그어 균을 묽힘 → 순수 분리."),
    "평판도말": ("3강", "평판도말(spreading) = 시료 약 0.1 mL를 유리도말봉으로 배지 전체에 고르게 펴 바름 → 총 개체수·성장 패턴 관찰."),
    "시료 용액": ("3강", "시료 용액 = 멸균 0.85% 식염수 9 mL + 시료 1 g(액체는 1 mL), 배양은 뚜껑이 아래로 오게."),
    "계대배양": ("4강", "계대배양 = 주기적으로 새 배지에 옮겨 균주를 건강히 보존하고 대를 잇는 것(순수분리 확인도 됨)."),
    "콜로니·세포 형태": ("4강", "콜로니는 모양·크기·색상·질감으로, 세포는 형태·크기·배열로 미생물을 구별한다."),
    "단순염색": ("4강", "단순염색 = 음전하(핵산·산성 다당류)에 양전하 염료(0.5% methylene blue)가 붙음 — 뒷면 화염 열고정, 1–2분 염색."),
    "일반세균수": ("4강", "일반세균수 = 10배 연속 희석 → Petrifilm AC에 1 mL → 35℃ 24–48시간 → 25–250개 판 계수, CFU/g = 콜로니 수 ÷ 접종 g × 희석배수."),
    "Gram 염색": ("5강", "Gram 염색 = Crystal violet → Iodine → 알코올 탈색 → Safranin; 양성은 보라(두꺼운 펩티도글리칸), 음성은 붉은색."),
    "KOH test": ("5강", "3% KOH에 섞어 끈적(점성)하면 그람음성 — 얇은 세포벽이 녹아 DNA가 흘러나온다."),
    "Catalase test": ("5강", "Catalase = 3% H₂O₂를 물과 산소로 분해 → 즉시 기포면 양성(Staphylococcus +, Streptococcus −)."),
    "Oxidase test": ("5강", "Oxidase = TMPD 시약이 10초 안에 보라색이면 양성 — cytochrome c oxidase(전자전달계 마지막 단계)."),
    "PCR 단계": ("6강", "PCR = 변성(92–95℃) → 결합(55–65℃, primer 결합) → 신장(72℃, DNA 중합효소)."),
    "PCR 재료·증폭": ("6강", "PCR n회 → 이론상 2ⁿ배; 재료 = 주형(콜로니)·primer(27F/1492R)·내열성 DNA 중합효소·완충액·dNTP 4종."),
    "전기영동": ("6강", "전기영동 = DNA를 크기로 분리, 작은 DNA가 빨리 감; 속도 요인 = DNA 크기·agarose 농도·DNA 형태·전압·buffer 조성."),
    "BLAST": ("6강", "BLAST = NCBI → Nucleotide BLAST → Enter Query Sequence에 16S rRNA gene 서열(약 1,500 bp) → 16S ribosomal RNA DB."),
    "API ZYM": ("⚠ 노트 밖", "API ZYM = 19가지 효소 활성을 한 번에 보는 키트; 1번 칸은 기질 없는 대조, 반응 뒤 ZYM A·ZYM B를 떨어뜨려 색으로 판정."),
}

IMG = {
    "streak": "[[img:foodmicro/images/streak.jpg|획선도말 그림]]",
    "spread": "[[img:foodmicro/images/spread.jpg|평판도말 그림]]",
    "colony": "[[img:foodmicro/images/colony-shapes.jpg|콜로니 형태 분류]]",
    "cells": "[[img:foodmicro/images/cell-shapes.jpg|세균 세포 형태]]",
    "gram": "[[img:foodmicro/images/gram-result.jpg|Gram 염색 결과(왼쪽 보라 구균, 오른쪽 붉은 간균)]]",
    "koh": "[[img:foodmicro/images/koh.jpg|KOH test — 접종루프를 들면 실처럼 늘어남]]",
    "catalase": "[[img:foodmicro/images/catalase.jpg|Catalase test 양성(왼쪽)·음성(오른쪽)]]",
    "oxidase": "[[img:foodmicro/images/oxidase.jpg|Oxidase test 양성(왼쪽)·음성(오른쪽)]]",
}

WARN = []


def _exp(concept, exp):
    unit, core = CORE[concept]
    body = exp.strip()
    return (body + "\n\n" if body else "") + f"핵심: {core}"


def _tag(concept, kind=""):
    unit, _ = CORE[concept]
    return f"[{unit} · {concept}{(' · ' + kind) if kind else ''}] "


def M(concept, q, ans, wrongs, exp="", kind=""):
    """객관식: ans 정답, wrongs 오답 목록"""
    choices = [ans] + list(wrongs)
    assert len(set(choices)) == len(choices), (q, choices)
    return {"concept": concept, "question": _tag(concept, kind) + q, "choices": choices,
            "answer": ans, "explanation": _exp(concept, exp)}


def S(concept, q, answers, exp="", kind="단답"):
    """주관식(단답): answers 첫 항목이 대표 정답"""
    if isinstance(answers, str):
        answers = [answers]
    return {"concept": concept, "question": _tag(concept, kind) + q, "answer": answers,
            "explanation": _exp(concept, f"정답: {answers[0]}\n" + exp)}


def _plain(t):
    import re
    return re.sub(r"\[\[img:[^\]]*\]\]", "", t)


def check_len(deck_id, q):
    ch = q.get("choices")
    if not ch:
        return
    a = len(_plain(q["answer"]))
    w = max(len(_plain(c)) for c in ch if c != q["answer"])
    if a >= w * 1.4 and a - w >= 8:
        WARN.append(f"{deck_id}: 정답만 긺 — {q['question'][:40]}")


def deck(out_dir, file, deck_id, group, title, items):
    assert len(items) <= 30, (deck_id, len(items))
    qs = []
    for i, it in enumerate(items, 1):
        q = {"id": i, "question": it["question"]}
        if "choices" in it:
            q["choices"] = it["choices"]
        q["answer"] = it["answer"]
        q["explanation"] = it["explanation"]
        check_len(deck_id, q)
        qs.append(q)
    d = {"deckId": deck_id, "subject": "식품미생물학실험", "group": group,
         "title": f"{title} ({len(qs)}문항)", "questions": qs}
    with open(os.path.join(out_dir, file), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return f"foodmicro/{file}"
