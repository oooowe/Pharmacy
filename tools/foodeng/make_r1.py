# 식품공학 1회전(각인) 덱 14개 생성
# 실행(저장소 맨 위): FOODENG_PDF_DIR=<슬라이드 PDF 폴더> python3 tools/foodeng/make_r1.py
#   PDF 폴더가 없으면 tools/foodeng/pages.json 에 저장된 쪽 번호를 쓴다.
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from r1_common import make, save_cache  # noqa: E402
import r1_data_a as A  # noqa: E402
import r1_data_b as B  # noqa: E402
import r1_data_c as Cc  # noqa: E402

DECKS = [
    ("r1-01-grinding.json", "1회전 · 13강 분쇄 원리·분쇄 동력", A.D01),
    ("r1-02-powder-mills.json", "1회전 · 13강 가루 분석·분쇄기①", A.D02),
    ("r1-03-mills-mixing.json", "1회전 · 13강 분쇄기②·혼합 원리", A.D03),
    ("r1-04-mixers-agitators.json", "1회전 · 13·15강 고체 혼합기·교반기", A.D04),
    ("r1-05-power-emulsion.json", "1회전 · 15·16강 교반 동력·기액·유화", A.D05),
    ("r1-06-sedimentation.json", "1회전 · 16강 침강", B.D06),
    ("r1-07-cleaning.json", "1회전 · 17강 정선", B.D07),
    ("r1-08-centrifuge-filtration.json", "1회전 · 17·18강 원심분리·여과 원리", B.D08),
    ("r1-09-filters-membrane.json", "1회전 · 18·19강 여과기·압착·막분리 원리", B.D09),
    ("r1-10-membrane-tech.json", "1회전 · 19강 막 기술·성능·모듈", B.D10),
    ("r1-11-fouling-dialysis.json", "1회전 · 19·20강 막오염·투석·전기투석", Cc.D11),
    ("r1-12-ionexchange-extraction.json", "1회전 · 21·22강 이온교환·전기집진·추출 기초", Cc.D12),
    ("r1-13-solvent.json", "1회전 · 23강 용매 성질·추출의 한계", Cc.D13),
    ("r1-14-adsorption.json", "1회전 · 24강 흡착", Cc.D14),
]

if __name__ == "__main__":
    total = 0
    for i, (fname, title, concepts) in enumerate(DECKS, 1):
        deck = make(fname, f"foodeng-r1-{i:02d}", title, concepts)
        total += len(deck["questions"])
    save_cache()
    print(f"합계 {total}문항, 개념 {sum(len(d[2]) for d in DECKS)}개")
