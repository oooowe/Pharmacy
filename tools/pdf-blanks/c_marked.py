# ★ 별표 + ◆ 밑줄 모아보기: 단원 덱에서 ★·◆ 문제만 쪽 순서대로 다시 모은다 (시험 직전용)
import re
import c_protein, c_lipid, c_vitamin, c_mineral, c_color

G = "★◆ 별표·밑줄 모아보기"
ALLQ = [q for m in (c_protein, c_lipid, c_vitamin, c_mineral, c_color)
        for _, _, items in m.DECKS for q in items if q["question"][:2] in ("[★", "[◆")]


def page(q):
    return int(re.match(r"\[[★◆] p\.(\d+)", q["question"]).group(1))


ALLQ.sort(key=page)  # 같은 쪽 안에서는 원래 순서 유지(stable)
k = -(-len(ALLQ) // 28)
n = -(-len(ALLQ) // k)
UNIT = [(35, "단백질"), (48, "지방질"), (55, "비타민"), (61, "무기질"), (64, "효소"), (70, "색·갈변")]


def topic(a, b):
    names = []
    for lo, hi in ((29, 35), (36, 48), (49, 55), (56, 61), (62, 64), (65, 70)):
        if a <= hi and b >= lo:
            names.append(dict(UNIT)[hi])
    return "·".join(names)


DECKS = []
for i in range(k):
    part = ALLQ[i * n:(i + 1) * n]
    a, b = page(part[0]), page(part[-1])
    DECKS.append((f"foodchem-marked-{i + 1}", f"★◆ {i + 1} · p.{a}–{b} {topic(a, b)}", part, G))
