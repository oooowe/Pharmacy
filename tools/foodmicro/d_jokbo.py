# D · 족보 대비: 족보(2학기 기말 복원, 문장만) 17문항을 그대로 살리고, 같은 축으로 바꾼 문제를 덧붙인다.
# 족보에는 보기·정답이 없어서 보기는 노트 본문으로 만들었다. API ZYM은 노트에 없어 ⚠ 표시.
from common import M, S, IMG

ZYM_NOTE = ("⚠ 노트에 없는 내용이에요. API ZYM 키트 제조사(bioMérieux)의 공개 설명을 바탕으로 만들었어요. "
            "수업에서 다르게 들었다면 수업 내용을 따르세요.")

J = "족보 원문"
V = "족보 변형"

D1 = [
    M("고압증기멸균", "고압증기멸균 살균 시간과 온도는?",
      "121℃, 15분", ["100℃, 15분", "121℃, 60분", "134℃, 5분", "80℃, 30분"],
      "내생포자까지 비활성화하는 조건 = 121℃에서 15분.", J),
    M("획선도말", "그림에 나와 있는 도말법은?\n" + IMG["streak"],
      "획선도말(streaking)", ["평판도말(spreading)", "주입평판법", "단순염색"],
      "백금이로 선을 긋고, 방향을 바꿔(45–150°) 다시 긋는 그림 → 획선도말.", J),
    M("평판도말", "그림에 나와 있는 도말법은?\n" + IMG["spread"],
      "평판도말(spreading)", ["획선도말(streaking)", "계대배양", "연속 희석"],
      "시료를 떨어뜨리고 유리도말봉(ㄱ자 막대)으로 전체에 편 그림 → 평판도말.", V),
    M("획선도말", "획선도말법에 사용되는 도구는?",
      "백금이", ["유리도말봉", "1회용 스프레더", "마이크로 피펫", "볼텍스 믹서"],
      "획선도말 = 백금이(접종구). 유리도말봉·스프레더는 평판도말.", J),
    M("평판도말", "평판도말법에 사용되는 도구는?",
      "유리도말봉", ["백금이", "접종루프", "이쑤시개", "계수기"], "", V),
    M("PCR 단계", "PCR의 단계로 알맞은 것은?",
      "변성(Denaturation) → 결합(Annealing) → 신장(Elongation)",
      ["결합(Annealing) → 변성(Denaturation) → 신장(Elongation)", "변성(Denaturation) → 신장(Elongation) → 결합(Annealing)",
       "신장(Elongation) → 변성(Denaturation) → 결합(Annealing)", "결합(Annealing) → 신장(Elongation) → 변성(Denaturation)"], "", J),
    M("PCR 단계", "PCR의 결합 반응에 대한 설명으로 옳은 것은?",
      "약 55–65℃에서 primer가 단일가닥 DNA의 상보적 서열에 결합한다",
      ["약 92–95℃에서 두 가닥 DNA가 단일가닥으로 분리된다", "약 72℃에서 DNA 중합효소가 상보적 염기를 합성한다",
       "약 55–65℃에서 DNA 중합효소가 primer를 분해한다", "약 92–95℃에서 primer가 상보적 서열에 결합한다"],
      "결합(Annealing) = 온도를 낮춰 primer가 붙는 단계. 실험 프로그램에서는 54℃ 45초.", J),
    M("PCR 단계", "PCR의 변성 반응에 대한 설명으로 옳은 것은?",
      "약 92–95℃의 열로 두 가닥 DNA를 단일가닥으로 떨어뜨린다",
      ["약 55–65℃에서 primer가 상보적 서열에 결합한다", "약 72℃에서 DNA 중합효소가 새 가닥을 합성한다",
       "약 4℃에서 DNA를 보관한다"], "", V),
    M("전기영동", "전기영동에서 이동속도에 영향을 주지 않는 요인은?",
      "DNA를 넣은 튜브의 종류", ["DNA 크기", "agarose 농도", "DNA 형태", "전압"],
      "노트의 요인: DNA 크기, agarose 농도, DNA 형태, 전압, buffer 조성. 이 다섯 개를 통째로 외우자.", J),
    M("전기영동",
      "전기영동 시 주의사항으로 옳은 것 두 가지는?\n"
      "ㄱ. agarose 용액을 60℃ 정도로 식힌 후 DNA 염색시약을 넣는다\n"
      "ㄴ. gel을 casting tray에 부을 때 기포가 생기지 않게 조심한다\n"
      "ㄷ. gel은 buffer 밖으로 드러나게 TAE buffer를 조금만 붓는다\n"
      "ㄹ. DNA size marker는 마지막 well에만 넣는다",
      "ㄱ, ㄴ", ["ㄱ, ㄷ", "ㄴ, ㄹ", "ㄷ, ㄹ", "ㄱ, ㄹ"],
      "ㄷ: gel이 잠길 정도로 buffer를 붓는다. ㄹ: size marker는 첫 번째 well.\n"
      "그 밖의 주의: loading 할 때 gel이 찢어지지 않게 조심, 100 V에서 약 15분.", J),
    M("Catalase test", "Catalase test 실험에서 사용되는 용액은?",
      "3% 과산화수소수(H₂O₂)", ["3% 수산화칼륨(KOH)", "TMPD 시약", "0.5% methylene blue", "Safranin O"], "", J),
    M("KOH test", "KOH test에서 사용되는 용액은?",
      "3% 수산화칼륨(KOH) 용액", ["3% 과산화수소수(H₂O₂)", "TMPD 시약", "95% 에탄올", "0.85% 식염수"], "", J),
    M("Oxidase test", "Oxidase test에서 사용되는 시약은?",
      "TMPD 시약", ["3% 과산화수소수(H₂O₂)", "3% 수산화칼륨(KOH)", "Crystal violet", "Iodine 용액"], "TMPD = tetramethyl-p-phenylenediamine.", V),
    M("BLAST", "BLAST의 Enter Query Sequence 섹션에 어떤 것을 입력해야 하는가?",
      "분석할 16S rRNA gene 염기서열(약 1,500 bp)", ["찾고 싶은 균의 학명", "논문 제목(PubMed)", "16S ribosomal RNA 데이터베이스 이름", "PCR primer 이름(27F, 1492R)"],
      "Query = 내가 알고 싶은 서열. DB 이름은 Choose Search Set에서 고른다.", J),
    M("BLAST", "BLAST의 Choose Search Set 섹션에서 선택하는 데이터베이스는?",
      "16S ribosomal RNA sequences (Bacteria and Archaea)", ["Human genomic plus transcript sequences", "PubMed literature database (articles)", "Protein Data Bank proteins (PDB)"],
      "rRNA/ITS databases → 16S ribosomal RNA sequences (Bacteria and Archaea).", V),
    M("API ZYM", "API ZYM kit의 첫 번째 well은 무엇을 검출하는가?",
      "대조(control) — 기질 없음", ["Alkaline phosphatase", "Lipase (C14)", "β-galactosidase"],
      ZYM_NOTE + "\n20개 칸 중 1번 칸은 기질이 없는 대조(control)이고, 나머지 19칸이 효소 19가지를 본다(2번 칸이 alkaline phosphatase).", J),
    M("API ZYM", "ZYM A 시약의 용도로 올바른 것은?",
      "배양 후 ZYM B와 함께 넣어 색을 내는 검출 시약", ["배양 전에 세균을 풀어 주는 현탁(희석)액", "스트립을 쓰기 전 멸균하는 소독용 시약", "그람음성균의 세포벽을 녹여 점성을 내는 시약"],
      ZYM_NOTE + "\n배양(37℃ 약 4시간) 후 각 칸에 ZYM A 1방울 + ZYM B 1방울 → 약 5분 뒤 색의 세기로 판정. "
      "ZYM A(계면활성제 포함)는 ZYM B의 발색 염료(Fast Blue BB)가 잘 녹아 반응하게 돕는다.", J),
    S("계대배양", "세포증식 방법의 하나로 주기적으로 새로운 배지에 이식하는 것은?",
      ["계대배양", "계대 배양", "subculture"], "4강 본문: 계대배양은 주기적으로 새 배지에 이식하여 균주를 건강히 보존하고 세포의 대를 이어감.", "족보 단답"),
    S("PCR 재료·증폭", "PCR을 5회 반복하면 이론상 몇 배의 유전자가 증폭되는가? (숫자만)",
      ["32", "32배", "2^5", "2⁵"], "2⁵ = 2×2×2×2×2 = 32.", "족보 단답"),
    S("PCR 재료·증폭", "PCR을 4회 반복하면 이론상 몇 배의 유전자가 증폭되는가? (숫자만)",
      ["16", "16배", "2^4", "2⁴"], "2⁴ = 16.", "변형 단답"),
    S("Catalase test", "Catalase test에서 기포가 발생하면 양성인가, 음성인가?",
      ["양성", "catalase 양성", "positive", "+"], IMG["catalase"], "족보 단답"),
    S("KOH test", "KOH test에서 점성을 띠면 그람양성균인가, 그람음성균인가?",
      ["그람음성균", "그람음성", "음성", "gram negative", "gram-negative"], IMG["koh"], "족보 단답"),
    S("KOH test", "KOH test에서 점성이 없으면 그람양성균인가, 그람음성균인가?",
      ["그람양성균", "그람양성", "양성", "gram positive", "gram-positive"], "", "변형 단답"),
    S("Oxidase test", "Oxidase test에서 10초 이내 보라색으로 변하면 양성인가, 음성인가?",
      ["양성", "oxidase 양성", "positive", "+"], IMG["oxidase"], "변형 단답"),
    S("API ZYM", "API ZYM kit는 몇 가지 효소의 활성을 빠르게 검사할 수 있는가? (숫자만)",
      ["19", "19가지", "19개"], ZYM_NOTE + "\n칸은 20개지만 1번은 대조라서 효소는 19가지.", "족보 단답"),
]

D2 = [  # API ZYM (⚠ 노트 밖)
    M("API ZYM", "API ZYM kit로 알 수 있는 것은?",
      "미생물이 가진 여러 효소의 활성", ["미생물의 16S rRNA 염기서열", "시료 1 g당 세균 수", "세포의 형태와 배열"], ZYM_NOTE),
    M("API ZYM", "API ZYM 스트립의 칸 구성으로 옳은 것은?",
      "20칸 = 대조 1칸 + 효소 19칸", ["20칸 = 효소 20칸", "19칸 = 대조 1칸 + 효소 18칸", "10칸 = 효소 10칸"], ZYM_NOTE),
    M("API ZYM", "API ZYM에서 1번 칸(첫 번째 well)의 역할은?",
      "기질이 없는 대조(control)", ["alkaline phosphatase 검출", "β-glucosidase 검출", "산소 기포 확인"], ZYM_NOTE),
    M("API ZYM", "ZYM A와 ZYM B 시약은 언제 넣는가?",
      "균 현탁액을 넣고 배양한 뒤", ["균을 넣기 전에", "멸균하기 전에", "넣지 않고 보관만 한다"],
      ZYM_NOTE + "\n현탁액을 각 칸에 넣고 37℃에서 약 4시간 배양 → ZYM A·ZYM B 한 방울씩 → 약 5분 뒤 판정."),
    M("API ZYM", "API ZYM의 결과를 판정하는 방법은?",
      "각 칸의 색 세기(0–5)를 본다", ["기포가 생기는지 본다", "끈적하게 늘어나는지 본다", "콜로니 수를 센다"], ZYM_NOTE),
    S("API ZYM", "API ZYM에서 ZYM B와 함께 배양 후 넣는 검출 시약의 이름은? (영어+알파벳)",
      ["ZYM A", "zyma", "zym a"], ZYM_NOTE, "단답"),
]
