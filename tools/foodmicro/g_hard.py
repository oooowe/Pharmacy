# F-3 · 영어 단어 쓰기(2026-12-16 사용자 요청 수정): 객관식 없이, 단어 자체를 영어로 써서 외우는 단답만.
# 정답은 영어 철자만 인정(대소문자·띄어쓰기는 앱이 무시). 단어마다 단서를 바꿔 3번씩.
from common import S

def W(concept, q, ans, extra=""):
    return S(concept, q + " (영어로)", ans, extra, "단어 쓰기")

G = [
    # sodium acetate
    W("배지 종류", "MRS 배지에서 다른 경쟁 세균을 저해하는 성분은?", ["sodium acetate"], "소다(sodium) + 식초(acetate)."),
    W("배지 종류", "유산균 배지 MRS에 들어 있는 '아세트산나트륨'을 영어로 쓰면?", ["sodium acetate"]),
    W("배지 종류", "S로 시작하는 MRS의 경쟁균 저해 성분 두 단어는?", ["sodium acetate"]),
    # Petrifilm AC
    W("일반세균수", "일반세균수 측정에 쓰는 건조필름배지 이름은? (AC 포함)", ["Petrifilm AC", "Petrifilm AC plate"], "Petri(접시) + film, AC = Aerobic Count."),
    W("일반세균수", "영양원·한천 대체 겔·지시제가 든 sample-ready 배지 'Petrifilm ○○ plate'의 전체 이름은?", ["Petrifilm AC", "Petrifilm AC plate"]),
    W("일반세균수", "10⁻¹~10⁻⁷ 희석액을 1 mL씩 분주하는 필름 배지는?", ["Petrifilm AC", "Petrifilm AC plate"]),
    # tetrazolium
    W("일반세균수", "Petrifilm에서 콜로니를 발색시키는 지시제는?", ["tetrazolium"], "Tetrazolium = Total count(균 수) — 둘 다 T."),
    W("일반세균수", "35℃ 24–48시간 배양 후 콜로니를 색으로 보이게 하는 지시제는?", ["tetrazolium"]),
    W("일반세균수", "건조필름배지에 들어 있는 'T'로 시작하는 지시제는?", ["tetrazolium"]),
    # Staphylococcus
    W("Catalase test", "Catalase test 양성인 균 속(genus)은?", ["Staphylococcus"], "Staph = 포도송이 → 거품 뽀글 = 양성."),
    W("Catalase test", "3% H₂O₂에 즉시 기포가 나는 포도상구균의 속 이름은?", ["Staphylococcus"]),
    W("Catalase test", "Catalase test에서 Streptococcus와 반대 결과(양성)를 보이는 속은?", ["Staphylococcus"]),
    # Streptococcus
    W("Catalase test", "Catalase test 음성인 균 속(genus)은?", ["Streptococcus"], "Strep = 사슬 → 묶여서 조용 = 음성."),
    W("Catalase test", "3% H₂O₂에 기포가 없는 연쇄상구균의 속 이름은?", ["Streptococcus"]),
    W("Catalase test", "Catalase test에서 Staphylococcus와 반대 결과(음성)를 보이는 속은?", ["Streptococcus"]),
    # TMPD
    W("Oxidase test", "Oxidase test에 쓰는 시약의 약자(4글자)는?", ["TMPD"], "Ten seconds → Make Purple → Done."),
    W("Oxidase test", "10초 이내 보라색으로 변하면 양성인 시약은? (약자)", ["TMPD"]),
    W("Oxidase test", "tetramethyl-p-phenylenediamine의 약자는?", ["TMPD"]),
    # cytochrome c oxidase
    W("Oxidase test", "Oxidase test가 확인하는 효소는?", ["cytochrome c oxidase"]),
    W("Oxidase test", "전자전달계 마지막 단계에서 전자를 산소에 넘겨 물을 만드는 효소는?", ["cytochrome c oxidase"]),
    W("Oxidase test", "TMPD 시약을 산화시켜 보라색을 내는 효소는?", ["cytochrome c oxidase"]),
    # Gram 염색 시약 (각각 + 전체)
    W("Gram 염색", "Gram 염색에서 첫 번째로 쓰는 보라색 염료는?", ["Crystal violet"], "크·아·알·사."),
    W("Gram 염색", "Gram 염색에서 두 번째로 쓰는 매염제는?", ["Iodine"], "크·아·알·사."),
    W("Gram 염색", "Gram 염색에서 마지막에 쓰는 붉은 대조염색 염료는?", ["Safranin", "Safranin O"], "크·아·알·사."),
    S("Gram 염색", "Gram 염색 순서를 쓰시오. (→ 로 이어서, 탈색은 '알코올')",
      ["Crystal violet → Iodine → 알코올 → Safranin", "Crystal violet → Iodine → alcohol → Safranin", "Crystal violet → Iodine → ethanol → Safranin"],
      "크·아·알·사 = Crystal violet → Iodine → 알코올 → Safranin.", "단어 쓰기"),
    S("Gram 염색", "Crystal violet → ( ) → 알코올 → Safranin. 빈칸은? (영어로)", ["Iodine"], "", "단어 쓰기"),
    # NCBI
    W("BLAST", "BLAST 홈페이지를 운영하는 미국 국립생물공학정보센터의 약자는?", ["NCBI"], "National Center for Biotechnology Information."),
    W("BLAST", "PubMed·GenBank를 가지고 있고 BLAST 검색을 하는 기관의 약자는?", ["NCBI"]),
    W("BLAST", "16S rRNA gene 서열을 검색하려고 접속하는 사이트(기관) 약자는?", ["NCBI"]),
    W("BLAST", "NCBI의 full name은?", ["National Center for Biotechnology Information"]),
]
