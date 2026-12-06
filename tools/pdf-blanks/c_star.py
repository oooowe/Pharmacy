# ★ 별표 모아보기: 단원 덱에서 ★ 문제만 쪽 순서대로 다시 모은다
import c_protein, c_lipid, c_vitamin, c_mineral, c_color

STARS = [q for m in (c_protein, c_lipid, c_vitamin, c_mineral, c_color)
         for _, _, items in m.DECKS for q in items if q["question"].startswith("[★")]
n = (len(STARS) + 2) // 3
DECKS = [
    ("foodchem-full-star-1", "C★ · 별표 모아보기 1 (p.29–39 단백질·지방산)", STARS[:n]),
    ("foodchem-full-star-2", "C★ · 별표 모아보기 2 (p.39–46 지방산 이름·융점·산패)", STARS[n:2 * n]),
    ("foodchem-full-star-3", "C★ · 별표 모아보기 3 (p.47–70 항산화~갈변)", STARS[2 * n:]),
]
