# 식품화학 A 덱: 교수님 퀴즈 2장(지방질 / 비타민·무기질)을 원문 그대로 앱 덱으로 옮긴다.
# 정답 근거는 2026 식품화학 강의노트 p.28-70 (숨은 빈칸 포함). 노트에 없는 답은 ⚠ 표시.
import json, sys, os

OUT = sys.argv[1]  # 저장소의 decks/foodchem 폴더

def blanks_items(tag, template, answers, page, note=""):
    """빈칸 여러 개 문장 → 빈칸 하나당 1문항. template의 {0},{1}.. 자리에 （①）를 넣는다."""
    nums = "①②③④⑤⑥⑦⑧⑨"
    shown = template.format(*[f"（{nums[i]}）" for i in range(len(answers))])
    done = template.format(*[f"「{a[0]}」" for a in answers])
    items = []
    for i, ans in enumerate(answers):
        head = f"{tag} ①에 들어갈 말은?" if len(answers) == 1 else f"{tag} {nums[i]}에 들어갈 말은?"
        items.append({
            "question": f"{head}\n\n{shown}",
            "answer": ans,
            "explanation": f"정답: {ans[0]}\n\n완성 문장:\n{done}\n\n근거: 강의노트 {page}" + (f"\n{note}" if note else ""),
        })
    return items

def one(tag, q, answer, expl, choices=None):
    d = {"question": f"{tag} {q}", "answer": answer, "explanation": expl}
    if choices:
        d["choices"] = choices
    return d

# ---------------- 퀴즈 ① 지방질 ----------------
L = []
T = lambda n: f"[퀴즈① {n}번]"
L += blanks_items(T(1), "지방질은 물에 녹지 않으나 유기 용매인 {0} 등에 녹는다.",
    [["ether, chloroform, acetone, benzene", "ether", "에테르", "chloroform", "클로로포름", "acetone", "아세톤", "benzene", "벤젠", "ether,chloroform,acetone,benzene"]],
    "p.37 '물과 같은 극성 용매에는 거의 녹지 않으나 비극성인 유기용매 (ether, chloroform, acetone, benzene)에 녹는 물질'",
    "넷 중 하나만 써도 정답으로 인정한다.")
L.append(one(T(2), "Fat과 Oil의 차이점은 무엇인가?",
    ["상온에서 고체는 Fat, 액체는 Oil", "상온에서고체액체", "고체액체", "상온고체액체", "Fat은고체Oil은액체", "지방은고체기름은액체"],
    "모범 답: 상온에서 고체인 것이 지방(Fat), 액체인 것이 기름(Oil)이다.\n(Fat은 포화지방산이 많아 융점이 높고 주로 동물성, Oil은 불포화지방산이 많아 융점이 낮고 주로 식물성)\n\n근거: 강의노트 p.37 '지방질의 분류 – 물리적 성상: 기름 (Oil) / 지방 (Fat)'\n⚠ 노트에는 이름만 있고 설명이 비어 있다. 모범 답은 일반 식품화학 내용으로 채움 — 수업 필기로 확인할 것.\n서술형이므로 뜻이 맞으면 '맞은 걸로 처리'를 누른다."))
L += blanks_items(T(3), "지방산은 분자 내에 이중 결합을 가지고 있지 않은 {0} 지방산과 이중 결합을 가지고 있는 {1} 지방산으로 분류한다.",
    [["포화", "포화지방산", "saturated"], ["불포화", "불포화지방산", "unsaturated"]],
    "p.38 '포화지방산: 분자 내에 이중결합을 가지고 있지 않음 / 불포화지방산: 분자 내에 이중결합을 가지고 있음'")
L += blanks_items(T(4), "다음 지방산의 일반 명칭과 계통 명칭은?\n(1) C16:0 일반명 {0}, 계통명 {1}\n(2) C18:2 일반명 {2}, 계통명 {3}",
    [["palmitic acid", "palmiticacid", "palmitic", "팔미트산", "팔미틱산"],
     ["hexadecanoic acid", "hexadecanoicacid", "헥사데칸산"],
     ["linoleic acid", "linoleicacid", "linoleic", "리놀레산"],
     ["9,12-octadecadienoic acid", "9,12-octadecadienoicacid", "octadecadienoic acid", "octadecadienoicacid"]],
    "p.39 'C16, Hexadecanoic acid = Palmitic acid' / '계통명: 9,12-octadecadienoic acid, 관용명: Linoleic acid'")
L += blanks_items(T(5), "불포화지방산은 이중결합의 형태에 따라 {0}형과 {1}형이 있다.",
    [["cis", "시스"], ["trans", "트랜스"]],
    "p.38 '불포화 지방산의 이중결합은 cis 아니면 trans형, 대부분은 불안정한 cis형을 취함'",
    "두 칸은 순서가 바뀌어도 된다(cis·trans).")
L.append(one(T(6), "생선에 많이 함유되어 있으며 오메가-3 지방산으로 건강기능식품에 이용되는 불포화지방산은? (두 가지)",
    ["EPA, DHA", "EPA,DHA", "DHA,EPA", "EPADHA", "DHAEPA", "EPA와DHA", "DHA와EPA"],
    "정답: EPA (Eicosapentaenoic acid, 20:5 n-3), DHA (Docosahexaenoic acid, 22:6 n-3)\n\n근거: 강의노트 p.39"))
L += blanks_items(T(7), "트라이글리세라이드(Triglyceride)는 1분자의 {0}과 3분자의 {1}이 {2} 결합으로 이루어져 있다.",
    [["글리세롤", "glycerol", "글리세린"], ["지방산", "fatty acid", "fattyacids", "fattyacid"], ["에스테르", "ester"]],
    "p.37 'Triglyceride = 1 Glycerol + 3 Fatty acids (FA)', 'Triglyceride = ESTERS of glycerol and 3 fatty acids'")
FA = ["Stearic acid", "Oleic acid", "Linoleic acid", "Linolenic acid"]
L.append(one(T(8), "다음 중 융점이 가장 낮은 지방산은?", "Linolenic acid",
    "정답: Linolenic acid (C18:3)\n\n같은 C18이면 이중결합이 많을수록 융점이 낮다.\nStearic acid C18:0 > Oleic acid C18:1 > Linoleic acid C18:2 > Linolenic acid C18:3 (융점 높은 순)\n\n근거: 강의노트 p.39 (리놀레산 C18:2, 리노렌산 C18:3)\n⚠ 노트의 '(2) 융점' 항목은 비어 있다. 이중결합↑ → 융점↓ 원리는 일반 식품화학 내용 — 수업 필기로 확인할 것.",
    choices=FA))
L.append(one(T(9), "위 지방산(Stearic acid, Oleic acid, Linoleic acid, Linolenic acid)을 이중결합 개수에 따라 나열하시오. (적은 것부터)",
    ["Stearic acid < Oleic acid < Linoleic acid < Linolenic acid", "stearicacid<oleicacid<linoleicacid<linolenicacid",
     "stearic<oleic<linoleic<linolenic", "stearicacid,oleicacid,linoleicacid,linolenicacid", "stearic,oleic,linoleic,linolenic",
     "linolenicacid>linoleicacid>oleicacid>stearicacid", "linolenic>linoleic>oleic>stearic"],
    "정답: Stearic acid (0개) < Oleic acid (1개) < Linoleic acid (2개) < Linolenic acid (3개)\n\n근거: 강의노트 p.39 (C18:0 Stearic acid, C18:2 Linoleic acid, C18:3 Linolenic acid)"))
L += blanks_items(T(10), "레시틴 = {0}",
    [["phosphatidyl choline", "phosphatidylcholine", "포스파티딜콜린", "PC"]],
    "p.40 '레시틴 (Lecithin) ▪ Phosphatidyl choline'")
L.append(one(T(11), "유지 가열 시 유지 표면에서 엷은 푸른 연기가 발생할 때의 온도를 무엇이라고 하는가?",
    ["발연점", "smoking point", "smokingpoint", "smoke point", "smokepoint"],
    "정답: 발연점 (Smoking point)\n글리세롤이 분해되어 acrolein 생성 → 나쁜 맛, 냄새. 튀김 식품에는 발연점이 높은 유지를 쓴다.\n(발연점 → 인화점 → 연소점 순으로 높아짐)\n\n근거: 강의노트 p.43"))
L += blanks_items(T(12), "{0}란 유지 1g 중에 함유된 free fatty acids를 중화하는데 필요한 KOH의 mg수로 표시되며 유지 품질 저하 정도를 나타내는 하나의 척도이다.",
    [["산가", "acid value", "acidvalue", "AV"]],
    "p.43 '(1) 산가 (Acid value): 유지 1g 중에 함유된 유리 지방산 (free fatty acids)을 중화하는 데 필요한 KOH의 mg수, 유지의 품질 저하 정도를 나타내는 척도'",
    "헷갈리는 짝: 비누화가 = 유지 1g을 비누화하는 데 필요한 KOH mg 수")
L += blanks_items(T(13), "불포화지방산에 수소를 첨가하여 융점이 높은 {0}으로 변화되면 액체 유지가 고체 형태의 지방으로 변화되는 현상을 {1}라고 한다.",
    [["포화지방산", "포화지방", "saturated fatty acid"], ["경화", "hardening", "경화(hardening)"]],
    "p.44 '경화(hardening): 불포화 지방산에 수소를 첨가하여 융점이 높은 포화지방산으로 변화되어 액체 유지가 고체 지방으로 변화 (마가린)'")
L += blanks_items(T(14), "식용유지 중 지방산은 공기 중의 산소를 흡수하여 산화가 일어나는데 이를 {0}라 한다. 이 과정 중 유지의 산소흡수속도가 매우 느린 어느 일정 기간을 {1}이라고 한다.",
    [["자동산화", "autoxidation", "자동산화(autoxidation)"], ["유도기간", "induction period", "inductionperiod"]],
    "p.45 '비효소적 산화형 산패: 자동산화 (Autoxidation) – 개요, 전파, 종결의 3단계로 진행 / 유도기간 (induction period): 유지를 저장하여 산패가 발생하기 직전까지의 기간'")
L.append(one(T(15), "유지의 산패 정도를 측정하는 방법을 쓰시오(2종).",
    ["과산화물가, TBA가", "과산화물가,TBA가", "TBA가,과산화물가", "과산화물가TBA가", "peroxidevalue,TBA", "과산화물가", "TBA가", "TBA"],
    "모범 답(아무거나 2가지): 과산화물가 (peroxide value), TBA (Thiobabituric acid)가\n\n노트의 측정 방법 전체:\n· CDA (conjugated dienoic acid) 측정법 — 자외선 분광광도법\n· Headspace oxygen 소거법\n· 과산화물가 (peroxide value) — 1차 생성물(hydroperoxide)\n· TBA가 — 2차 생성물 malonaldehyde, 적자색 @ 538 nm\n· 총 카르보닐 화합물 측정\n· AOM (active oxygen method) 법\n· Oven 시험법\n\n근거: 강의노트 p.46-47\n여러 답이 가능한 문제이므로 위 목록 중 2가지를 썼으면 '맞은 걸로 처리'를 누른다."))

# ---------------- 퀴즈 ② 비타민·무기질 ----------------
V = []
T = lambda n: f"[퀴즈② {n}번]"
V.append(one(T(1), "지방에 의해서 흡수가 증진되는 비타민을 모두 고르시오.\n① 비타민 K ② 비타민 C ③ Folic acid ④ 비타민 D ⑤ Niacin",
    "①④",
    "정답: ① 비타민 K, ④ 비타민 D\n\n지방에 의해 흡수가 증진 = 지용성 비타민 (A, D, E, K, F)\n비타민 C, Folic acid(B9), Niacin(B3)은 수용성.\n\n근거: 강의노트 p.49",
    choices=["①④", "①②④", "①④⑤", "③④", "①③④"]))
V += blanks_items(T(2), "β-Carotene은 {0}의 프로비타민이다.",
    [["비타민 A", "비타민a", "vitamina", "vitamin a", "레티놀", "retinol"]],
    "p.49 'Provitamin A (carotenoid) → Vitamin A (retinol)', '프로비타민 A: α-carotene, β-carotene, γ-carotene, β-cryptoxanthin'")
V.append(one(T(3), "뼈의 석회화 및 Ca과 P의 항상성 조절을 하는 비타민은 무엇인가?",
    ["비타민 D", "비타민d", "vitamind", "vitamin d", "칼시페롤", "calciferol"],
    "정답: 비타민 D (칼시페롤)\n칼슘과 인산을 결합시켜 인산칼슘 (Ca3(PO4)2)을 만들어 뼈에 침착 / 칼슘과 인의 흡수율을 높이고 혈액 내 일정 수준으로 유지. 결핍증: 구루병, 골연화증, 골다공증\n\n근거: 강의노트 p.50"))
V.append(one(T(4), "비타민 E 중 활성이 높은 순서대로 나열하시오.",
    ["α > β > γ > δ", "α>β>γ>δ", "a>b>g>d", "알파>베타>감마>델타", "α,β,γ,δ", "αβγδ",
     "α-tocopherol>β-tocopherol>γ-tocopherol>δ-tocopherol", "α->β->γ->δ-tocopherol"],
    "정답: α- (100%) > β- (50%) > γ- (26%) > δ- (10%) tocopherol\n\n⚠ 노트에는 순서가 두 가지 있다.\n· 생물학적 활성(비타민 E 효력): α > β > γ > δ ← '활성'을 물었으므로 이것\n· 산화방지 효과: δ > γ > β > α (반대 순서)\n시험에서 어느 쪽을 묻는지 문장을 꼭 확인할 것.\n\n근거: 강의노트 p.51"))
V.append(one(T(5), "혈액 응고(coagulation)와 관계 있는 비타민은 무엇인가?",
    ["비타민 K", "비타민k", "vitamink", "vitamin k"],
    "정답: 비타민 K\n생리적 기능: 출혈 방지(혈액 응고), 결핍증: 혈액응고 지연. K1 phylloquinone(녹색식물), K2 menaquinone(어육류)\n\n근거: 강의노트 p.51"))
TF = [
    ("(1) 대부분의 수용성 비타민은 체내에서 조효소로서 작용한다.", "T",
     "T — B1은 TPP, B2는 FAD·FMN, 니아신은 NAD·NADP, B6는 PLP, 판토텐산은 Coenzyme A 형태의 조효소로 작용한다.\n근거: 강의노트 p.52-54"),
    ("(2) 지용성 비타민은 체내에 거의 저장되지 않아 매일 섭취해야 좋다.", "F",
     "F — 지용성 비타민은 체내(지방조직·간)에 저장된다. 거의 저장되지 않아 매일 섭취해야 하는 것은 수용성 비타민이다.\n⚠ 저장 여부는 노트에 직접 적혀 있지 않음 — 일반 식품화학 내용."),
    ("(3) 비타민 E는 인체 세포막의 산화를 방지하는 기능이 있다.", "T",
     "T — 비타민 E의 생리적 기능: 항산화 효과, 불포화지방산·인지방질(세포막 성분)·비타민 A의 산화 억제, 세포의 노화 방지.\n근거: 강의노트 p.51"),
    ("(4) 니아신은 트립토판으로 전환될 수 있다.", "F",
     "F — 방향이 반대다. 트립토판이 체내에서 니아신으로 전환된다 (60mg 트립토판에서 1mg 니아신 생성).\n근거: 강의노트 p.49, p.52-53"),
]
for s, a, e in TF:
    V.append(one(T(6), f"비타민에 대한 설명이 옳은 지(T) 또는 틀린 지(F)를 표시하시오.\n\n{s}", a, e, choices=["T", "F"]))
V.append(one(T(7), "분자 내에 Cobalt 원자가 결합되어 있으며, 채식주의자에게 결핍되기 쉬운 비타민은 무엇인가?",
    ["비타민 B12", "비타민b12", "vitaminb12", "b12", "코발아민", "cobalamine", "cobalamin"],
    "정답: 비타민 B12 (Cobalamine, 코발아민)\n분자 중 Cobalt 함유, 결핍증: 악성빈혈. 동물성 식품(소·돼지 간)에 있고 식물성 식품에는 거의 함유되어 있지 않음 → 채식주의자 결핍.\n\n근거: 강의노트 p.54"))
V += blanks_items(T(8), "Riboflavin은 광선에 매우 불안정하여 분해되기 쉬운데 중성 또는 산성에서는 {0}이 되고, 알칼리성에서는 {1}으로 변화한다.",
    [["루미크롬", "lumichrome"], ["루미플라빈", "lumiflavin"]],
    "p.52-53 '리보플라빈의 광선에 의한 변화', '알칼리와 자외선에 쉽게 파괴됨'",
    "⚠ 노트의 '리보플라빈의 광선에 의한 변화' 그림이 비어 있다. 루미크롬(산성·중성)/루미플라빈(알칼리성)은 일반 식품화학 내용 — 수업 필기로 확인할 것.")
V.append(one(T(9), "비타민 B9의 다른 이름으로, 임산부에게 특히 중요한 비타민의 이름을 쓰시오.",
    ["엽산", "folic acid", "folicacid", "폴산", "folate"],
    "정답: 엽산 (Folic acid) — 비타민 B9, 비타민 M\n결핍증: 악성 빈혈, 임산부의 빈혈, 성장 불량. 급원: 브로콜리, 아스파라거스\n\n근거: 강의노트 p.54"))
V += blanks_items(T(10), "비타민 C는 식품 중에서 환원형인 {0}과 산화형인 {1}으로 존재한다.",
    [["L-ascorbic acid", "l-ascorbicacid", "ascorbic acid", "ascorbicacid", "아스코르브산"],
     ["L-dehydroascorbic acid", "l-dehydroascorbicacid", "dehydroascorbic acid", "dehydroascorbicacid", "디하이드로아스코르브산", "데히드로아스코르브산"]],
    "p.55 '환원형 (L-ascorbic acid): 비타민 C 작용 강함 / 산화형 (L-dehydroascorbic acid): 2,3-diketogluconic acid로 변화, 1/2 활성만 나타냄'")
V.append(one(T(11), "알칼리성 식품과 산성 식품은 어떻게 구분할 수 있는지 설명하시오.",
    ["식품이 체내에서 분해되었을 때 어떤 무기질이 남는가에 따라", "체내에서분해되었을때어떤무기질이남는가", "남는무기질", "체내에서분해된후남는무기질"],
    "모범 답: 산성식품과 알칼리성식품의 구분은 식품의 성분이나 맛에 의해 결정되는 것이 아니라, 식품이 체내에서 분해되었을 때 어떤 무기질이 남는가에 따라 결정된다.\n· 양이온(Na⁺, K⁺, Ca²⁺, Mg²⁺, Fe²⁺ …)을 형성하는 무기질 → 알칼리 생성 원소\n· 음이온(PO₄³⁻, SO₄²⁻, Cl⁻, Br⁻, I⁻)을 형성하는 무기질 → 산성 생성 원소\n\n근거: 강의노트 p.56\n서술형이므로 뜻이 맞으면 '맞은 걸로 처리'를 누른다."))
V.append(one(T(12), "식품 중 칼슘의 흡수를 저해하는 물질은 무엇인지 쓰시오.",
    ["수산, 피틴산, 섬유소", "수산", "옥살산", "oxalic acid", "oxalicacid", "피틴산", "피틴", "phytin", "phytic acid", "phyticacid", "섬유소", "수산,피틴산", "수산,피틴산,섬유소"],
    "정답: 시금치의 수산 (oxalic acid), 쌀겨 속의 피틴산 (phytin), 섬유소\n(반대로 단백질, 유당, 비타민 C, 비타민 D는 칼슘 흡수 증가. Ca:P = 1:1~2일 때 흡수율 가장 좋음)\n\n근거: 강의노트 p.57"))
V.append(one(T(13), "Na, K, Cl의 공통적인 생리작용은 무엇인가?",
    ["삼투압 조절", "삼투압조절", "삼투압", "삼투압과수분평형", "삼투압조절과산염기평형", "수분평형", "산염기평형"],
    "모범 답: 체액의 삼투압 조절(수분 평형)과 산·염기 평형 유지\n· Na: 세포외액의 주된 양이온 / Cl: 세포외액의 음이온 → 체액의 삼투압과 수분평형에 관여\n· K: 세포내액(97%), 체액의 산·염기 평형 유지, 세포의 삼투압 조절\n\n근거: 강의노트 p.58"))
V.append(one(T(14), "다음 중 연결이 옳지 않은 것은?", "S: glutathione peroxidase",
    "정답: S: glutathione peroxidase\nGlutathione peroxidase의 성분은 Se(셀레늄)이다 (항산화 작용, 비타민 E 절약작용). S(황)는 cysteine·cystine·methionine 등 아미노산·단백질의 구성성분.\n· I: 미역, 다시마, 간유, 대구, 굴 (갑상선 호르몬 티록신)\n· F: 골다공증 방지, 충치 발생 억제\n· Mg: 신경 흥분 억제, 효소 작용 촉진\n\n근거: 강의노트 p.58-60",
    choices=["I: 김, 미역, 다시마", "S: glutathione peroxidase", "F: 충치발생억제", "Mg: 신경흥분억제"]))

def save(name, deck_id, title, qs):
    for i, q in enumerate(qs, 1):
        q["id"] = i
    qs = [{"id": q["id"], **{k: v for k, v in q.items() if k != "id"}} for q in qs]
    deck = {"deckId": deck_id, "subject": "식품화학", "group": "A · 교수님 퀴즈 원문", "title": title, "questions": qs}
    path = os.path.join(OUT, name)
    json.dump(deck, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(path, len(qs), "문항")

os.makedirs(OUT, exist_ok=True)
save("quiz-lipid.json", "foodchem-quiz-lipid", "A · 퀴즈① 지방질 (원문 그대로)", L)
save("quiz-vit-min.json", "foodchem-quiz-vit-min", "A · 퀴즈② 비타민·무기질 (원문 그대로)", V)
