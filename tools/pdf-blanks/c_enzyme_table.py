# C 참고 덱: 교재 표 8-3(식품과 관련된 주요 효소), 표 8-4(식품산업별 효소) — 비중 낮은 참고용
from c_common import Q, ALL

S3 = "교재 표 8-3 식품과 관련된 주요 효소"
S4 = "교재 표 8-4 식품산업별 적용되는 효소 및 역할"
T3, T4 = "[참고 · 표 8-3]", "[참고 · 표 8-4]"

E = [
    Q("", 0, "전분 → 맥아당(말토오스)·덱스트린으로 분해해 빵·맥주·시럽에 쓰는 효소는?", ["amylase", "아밀라아제", "α-amylase"],
      "amylase – 빵류: 효모 발효를 위한 말토오스 함량 증가 / 맥주: 전분 → 말토오스 / 시럽: 전분 → 저분자 덱스트린", source=S3, tag=T3),
    Q("", 0, "설탕 → 포도당 + 과당으로 분해하는 효소는? (꿀, 크림 캔디)", ["invertase", "인버타아제", "인버테이스"],
      "invertase – 꿀: 설탕 → 포도당 + 과당 / 캔디: 초콜릿을 입힌 연질 크림 캔디의 제조", source=S3, tag=T3),
    Q("", 0, "유당(락토오스)을 분해해 유당불내증 환자용 우유에 쓰는 효소는?", ["lactase", "락타아제", "β-galactosidase", "베타갈락토시다아제"],
      "lactase – 락토오스 → 갈락토오스 + 포도당 / 우유: 유당불내증 환자를 위한 락토오스 제거 / 표 8-4 유가공: β-galactosidase(lactase)", source=S3, tag=T3),
    Q("", 0, "감귤 주스의 쓴맛 성분 나린진을 분해하는 효소는?", ["naringinase", "나린지나아제"],
      "naringinase – 감귤류: 나린진(naringin)의 가수분해로 주스의 쓴맛 제거", source=S3, tag=T3),
    Q("", 0, "맥주에서 폴리페놀성 화합물을 제거하는 효소는?", ["tannase", "탄나아제"], "tannase – 맥주: 폴리페놀성 화합물의 제거", source=S3, tag=T3),
    Q("", 0, "고기를 연하게 하는(연육) 식물성 단백질 분해효소 세 가지는?",
      ALL(("papain", "파파인"), ("bromelain", "브로멜라인"), ("ficin", "피신")),
      "표 8-4 육가공: bromelain, papain, ficin – 연육 효과 / 맥주 제조: papain, bromelain, ficin – 저온 혼탁 개선",
      "papain은 파파야, bromelain은 파인애플, ficin은 무화과에서 얻어요.", source=S4, tag=T4),
    Q("", 0, "치즈 제조에서 우유를 응고시키는 효소는?", ["chymosin", "키모신", "rennin", "레닌"],
      "표 8-4 치즈가공: chymosin, mucorpepsin, endothiapepsin – 우유 응고, 단백질 분해",
      "chymosin = rennin이에요. 노트 p.63에서 가수분해 효소의 예로 나온 rennin과 같은 효소예요.", source=S4, tag=T4),
    Q("", 0, "우유의 저온살균이 잘 되었는지 검정하는 데 쓰는 효소는?", ["phosphatase", "포스파타아제", "alkaline phosphatase"],
      "phosphatases – 우유: 저온살균 효과의 검정", source=S3, tag=T3),
    Q("", 0, "채소의 데치기(blanching) 효과를 검정하는 데 쓰는 효소는?", "peroxidase",
      "peroxidases – 채소, 과실류: 데치기(blanching) 효과의 검정 / catalase – 채소류: 데치기 효과의 검정",
      "catalase도 같은 용도로 쓰이지만, 대표는 열에 가장 강한 peroxidase예요.",
      choices=["peroxidase", "lactase", "invertase", "naringinase"], source=S3, tag=T3),
    Q("", 0, "glucose oxidase와 함께 써서 산소·포도당을 없애 갈변·산화를 막는 효소는?", ["catalase", "카탈라아제"],
      "catalase – 다양한 식품: glucose oxidase와 함께 사용하여 포도당이나 산소를 제거함으로써 갈변 또는 산화를 억제 / 표 8-4 조미료: 마요네즈 변색 방지", source=S3, tag=T3),
    Q("", 0, "polyphenol oxidase(PPO)가 차·커피·건포도에서 하는 작용은?", "긍정적 – 성숙·발효·숙성 중 갈변 촉진",
      "polyphenol oxidase – 긍정적: 차, 커피, 건포도의 성숙, 발효, 숙성 과정 중 갈변 촉진 / 부정적: 과실·채소류의 갈변, 불쾌취, 비타민 손실",
      choices=["긍정적 – 성숙·발효·숙성 중 갈변 촉진", "부정적 – 과실의 갈변과 비타민 손실"], source=S3, tag=T3),
    Q("", 0, "과일주스에서 착즙 수율을 높이고 청징(맑게)하는 효소는?", ["pectinase", "펙티나아제", "pectic enzyme", "펙틴 분해효소"],
      "pectic enzymes – 긍정적: 과실주스 착즙수율 증진, 혼탁 방지 / 포도주 청징 / 부정적: 감귤주스에서 펙틴물질의 분해 및 분리, 과실류의 과도한 연화",
      source=S3, tag=T3),
    Q("", 0, "lipase가 '부정적'으로 작용하는 경우는?", "우유·유지의 가수분해형 산패",
      "lipase – 긍정적: 치즈 숙성 및 고유의 향미 부여 / 부정적: 곡류 갈변, 우유·유제품·유지의 가수분해형 산패",
      choices=["치즈 숙성과 향미 부여", "우유·유지의 가수분해형 산패", "밀크초콜릿의 향미 생성"], source=S3, tag=T3),
    Q("", 0, "채소·과실에서 비타민 C를 파괴하는 효소는?", ["ascorbic acid oxidase", "ascorbinase", "아스코르브산 산화효소"],
      "ascorbic acid oxidase – 채소, 과실류: 비타민 C(아스코르브산)의 파괴",
      "노트 p.55의 'ascorbinase에 의해 산화되어 dehydroascorbic acid가 됨'과 같은 내용이에요.", source=S3, tag=T3),
    Q("", 0, "육류·어류에서 티아민(비타민 B1)을 파괴하는 효소는?", ["thiaminase", "티아미나아제", "aneurinase"],
      "thiaminase – 육류, 어류: 티아민(thiamine)의 파괴", "노트 p.52에도 '조개류, 민물고기 내장 등의 thiaminase(aneurinase)에 의해 분해'로 나와요.", source=S3, tag=T3),
    Q("", 0, "채소에서 필수지방산과 비타민 A를 파괴하고, 제빵에서는 밀가루 표백에 쓰는 효소는?", ["lipoxygenase", "리폭시게나아제", "lipoxidase"],
      "lipoxygenase – 채소류: 필수지방산과 비타민 A의 파괴, 불쾌취 발생 / 표 8-4 제빵: 밀가루 표백", source=S3, tag=T3),
    Q("", 0, "제빵에서 반죽 강화제로 쓰는 효소는?", ["transglutaminase", "트랜스글루타미나아제"],
      "표 8-4 제빵: transglutaminase – 반죽 강화제", source=S4, tag=T4),
    Q("", 0, "전분당 생산에서 포도당을 과당으로 이성화하는 효소는?", ["glucose isomerase", "글루코스 이성화효소", "포도당 이성화효소"],
      "표 8-4 전분당 생산: α-amylase, glucoamylase, pullulanase, β-amylase, glucose isomerase – 전분의 액화와 당화, 포도당의 이성화",
      "노트 p.63에서 이성화 효소(Isomerase)의 예로 나온 효소예요.", source=S4, tag=T4),
]

DECKS = [("foodchem-full-enzyme-table", "C · 식품 효소 참고 (교재 표 8-3·8-4)", E)]
