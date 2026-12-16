# F-3 · 안 외워지는 단어만(2026-12-16 사용자 요청): 8개 단어를 방향·형식만 바꿔 3~4번씩 반복. 해설에 외우는 법.
from common import M, S

SA_ = "외우는 법: 소다(sodium) + 식초(acetate = 아세트산) → 시큼하게 해서 경쟁균을 쫓아낸다. MRS = 유산균 배지."
PF = "외우는 법: Petri(패트리디쉬 접시) + film(필름) = 접시를 얇은 필름으로 만든 건조필름배지. AC = Aerobic Count(호기성 세균 수 세기)."
TZ = "외우는 법: 'Tetrazolium은 Total count(균 수 세기)' — 둘 다 T. Petrifilm 안에 들어 있어 콜로니를 붉게 물들여 세기 쉽게 한다."
ST = "외우는 법: Staph = 포도송이(포도상구균) → 포도 탄산처럼 거품 뽀글 = 양성 / Strep = 사슬(연쇄상구균) → 사슬에 묶여 조용 = 음성."
TM = "외우는 법: T-M-P-D = 'Ten seconds → Make Purple → Done' → 10초 안에 보라색이면 양성. (tetrazolium과 헷갈리지 말기: tetrazolium은 Petrifilm·균 수)"
CY = "외우는 법: Oxidase test는 이름 그대로 cytochrome c 'oxidase'를 찾는 시험. 시토크롬 c(전자전달계 마지막 단계)가 전자를 산소에 넘긴다."
GR = "외우는 법: '크·아·알·사' = 크리스탈 바이올렛 → 아이오딘 → 알코올 → 사프라닌. 보라로 칠하고(크) → 아이(아)가 꽉 잡고 → 알코올로 씻고 → 사프라닌으로 붉게."

G = [
    # sodium acetate
    S("배지 종류", "MRS 배지에서 다른 경쟁 세균을 저해하는 성분은? (영어)", ["sodium acetate", "sodiumacetate", "아세트산나트륨"], SA_),
    M("배지 종류", "Sodium acetate가 들어 있어 경쟁 세균을 저해하는 배지는?", "MRS 배지", ["Nutrient 배지", "Petrifilm AC", "1% agarose gel"], SA_),
    M("배지 종류", "MRS 배지의 경쟁균 저해 성분으로 옳은 것은?", "Sodium acetate", ["Tetrazolium", "TMPD", "Safranin"], SA_),
    # Petrifilm AC
    S("일반세균수", "일반세균수 측정에 쓰는 건조필름배지 이름은? (영어)", ["Petrifilm AC", "petrifilm", "petrifilmac", "Petrifilm AC plate", "페트리필름"], PF),
    M("일반세균수", "Petrifilm AC는 어떤 실험에 쓰는가?", "일반세균수 측정", ["계대배양", "Oxidase test", "전기영동"], PF),
    M("일반세균수", "Petrifilm AC에서 AC의 뜻은?", "Aerobic Count(호기성 세균 수)", ["Acid Culture(산성 배양)", "Agar Colony(한천 콜로니)", "Anaerobic Check(혐기 확인)"], PF),
    # tetrazolium
    S("일반세균수", "Petrifilm에서 콜로니를 발색시키는 지시제는? (영어)", ["tetrazolium", "테트라졸륨"], TZ),
    M("일반세균수", "Tetrazolium이 하는 일은?", "Petrifilm에서 콜로니를 발색시켜 세기 쉽게 함", ["Oxidase test에서 10초 안에 보라색으로 변함", "MRS에서 경쟁 세균을 저해함", "Gram 염색에서 붉게 대조염색함"], TZ),
    M("일반세균수", "건조필름배지(Petrifilm)에 들어 있는 지시제는?", "Tetrazolium", ["TMPD", "Sodium acetate", "Methylene blue"], TZ),
    # Staph / Strep
    S("Catalase test", "Catalase test 양성인 균 속(genus)은? (영어)", ["Staphylococcus", "스타필로코커스", "스타필로 코커스", "포도상구균"], ST),
    S("Catalase test", "Catalase test 음성인 균 속(genus)은? (영어)", ["Streptococcus", "스트렙토코커스", "스트렙토 코커스", "연쇄상구균"], ST),
    M("Catalase test", "3% H₂O₂를 떨어뜨렸더니 즉시 거품이 났다. 이 균일 가능성이 큰 것은?", "Staphylococcus", ["Streptococcus", "둘 다 아님", "알 수 없음"], ST),
    M("Catalase test", "3% H₂O₂를 떨어뜨렸는데 기포가 거의 없었다. 이 균일 가능성이 큰 것은?", "Streptococcus", ["Staphylococcus", "둘 다 양성이라 판단 불가", "그람음성균"], ST),
    M("Catalase test", "Catalase test 결과가 바르게 짝지어진 것은?", "Staphylococcus + / Streptococcus −", ["Staphylococcus − / Streptococcus +", "Staphylococcus + / Streptococcus +", "Staphylococcus − / Streptococcus −"], ST),
    # TMPD
    S("Oxidase test", "Oxidase test에 쓰는 시약은? (영어 약자 4글자)", ["TMPD", "TMPD 시약", "TMPD시약"], TM),
    M("Oxidase test", "TMPD 시약을 쓰는 시험은?", "Oxidase test", ["Catalase test", "KOH test", "일반세균수 측정"], TM),
    M("Oxidase test", "TMPD 시약으로 양성 판정하는 기준은?", "10초 이내 보라색", ["즉시 기포 발생", "끈적한 점성", "붉은색 콜로니"], TM),
    M("Oxidase test", "시험과 시약이 바르게 짝지어진 것은?", "Oxidase — TMPD / 세균수 — tetrazolium", ["Oxidase — tetrazolium / 세균수 — TMPD", "Oxidase — 3% H₂O₂ / 세균수 — TMPD", "Oxidase — TMPD / 세균수 — 3% KOH"], TM),
    # cytochrome c oxidase
    S("Oxidase test", "Oxidase test가 확인하는 효소는? (영어)", ["cytochrome c oxidase", "cytochromecoxidase", "시토크롬c산화효소", "시토크롬c옥시데이스"], CY),
    M("Oxidase test", "cytochrome c oxidase가 하는 일은?", "전자를 산소에 넘겨 물을 만듦", ["과산화수소를 물과 산소로 분해함", "콜로니를 붉게 발색시킴", "DNA를 상보적으로 합성함"], CY),
    M("Oxidase test", "효소와 시험이 바르게 짝지어진 것은?", "cytochrome c oxidase — Oxidase test", ["cytochrome c oxidase — Catalase test", "catalase — Oxidase test", "DNA polymerase — Oxidase test"], CY),
    # Gram 순서
    S("Gram 염색", "Gram 염색 순서는? (→ 로 이어서, 탈색은 '알코올')", ["Crystal violet → Iodine → 알코올 → Safranin", "crystalviolet→iodine→알코올→safranin", "crystalviolet→iodine→ethanol→safranin", "crystalviolet→iodine→에탄올→safranin", "크리스탈바이올렛→아이오딘→알코올→사프라닌"], GR),
    M("Gram 염색", "Gram 염색에서 두 번째로 쓰는 시약은?", "Iodine", ["Crystal violet", "알코올", "Safranin"], GR),
    M("Gram 염색", "Gram 염색에서 마지막(네 번째)으로 쓰는 시약은?", "Safranin", ["Crystal violet", "Iodine", "알코올"], GR),
    M("Gram 염색", "Gram 염색 순서로 옳은 것은?", "Crystal violet → Iodine → 알코올 → Safranin", ["Iodine → Crystal violet → 알코올 → Safranin", "Crystal violet → 알코올 → Iodine → Safranin", "Safranin → Iodine → 알코올 → Crystal violet"], GR),
    S("Gram 염색", "Crystal violet → Iodine → ( ) → Safranin. 빈칸은?", ["알코올", "에탄올", "95% 에탄올", "ethanol", "alcohol", "아세톤"], GR),
]
