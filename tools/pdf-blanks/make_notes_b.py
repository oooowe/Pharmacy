# 식품화학 B 덱: 강의노트(빈칸 노트)의 숨은 빈칸을 그대로 빈칸 문제로 만든다.
# 입력: lines.py 가 만든 lines.json / 출력: decks/foodchem/notes-*.json
import json, re, sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reading_ko import KO as READ_KO, ALSO as READ_ALSO

LINES, OUT = sys.argv[1], sys.argv[2]
NUMS = "①②③④⑤⑥⑦⑧⑨"

# ---- 1. 줄을 〔정답〕 표시 문자열로 ----
raw = json.load(open(LINES, encoding="utf-8"))
L = []
for o in raw:
    t = "".join(("〔" + s.strip() + "〕") if w and s.strip() else s for s, w in o["segs"])
    t = re.sub(r"\s+", " ", t).strip()
    t = t.replace("〕 〔", "〕 〔")
    L.append({"page": o["page"], "x0": o["x0"], "x1": o.get("x1", 0), "bullet": o.get("bullet", False), "t": t})

# ---- 2. 추출 오류 고치기 (쪽, 원래 글, 고친 글) ----
FIX = [
    (28, "아미노산의〔NH〕→ 음이온", "아미노산의〔NH₃⁺〕→ 음이온"),
    (28, "〔a-helix〕", "〔α-helix〕"), (28, "〔b-sheet〕", "〔β-sheet〕"),
    (29, "〔산성〕: -NH +", "〔산성〕: -NH₃⁺"),
    (34, "〔트립신 저〕", "〔트립신 저해 물질〕"),
    (34, "〔<13%〕", "〔<10%〕"),
    (37, "〔(ether, chloroform, acetone,〕", "(〔ether, chloroform, acetone, benzene〕)"),
    (37, "〔기름〕 〔(Oil)〕", "〔기름 (Oil)〕"),
    (39, "〔Octadecane → Octadecanoic acid〕", "Octadecane → 〔Octadecanoic acid〕"),
    (43, "〔발연점 (Smoking〕point)", "〔발연점 (Smoking point)〕"),
    (43, "〔인화점 (Flash〕point)", "〔인화점 (Flash point)〕"),
    (43, "〔연소점 (Fire〕point)", "〔연소점 (Fire point)〕"),
    (45, "〔산패 (rancidity〕)", "〔산패 (rancidity)〕"),
    (47, "〔세사몰 (sesamol〕)", "〔세사몰 (sesamol)〕"),
    (48, "〔고시폴 (Gossypol〕)", "〔고시폴 (Gossypol)〕"),
    (49, "Provitamin D〔(ergosterol)〕→ Vitamin D〔(ergocarciferol)〕", "Provitamin D₂〔(ergosterol)〕→ Vitamin D₂〔(ergocalciferol)〕"),
    (49, "Provitamin D〔(cholesterol)〕→ Vitamin D〔(cholecalciferol)〕", "Provitamin D₃〔(cholesterol)〕→ Vitamin D₃〔(cholecalciferol)〕"),
    (49, "〔carotenoids.〕", "〔carotenoids〕"),
    (50, "〔Vitamin D (ergocalciferol)〕", "〔Vitamin D₂ (ergocalciferol)〕"),
    (50, "〔Vitamin D (cholecalciferol)〕", "〔Vitamin D₃ (cholecalciferol)〕"),
    (50, "(Ca (PO ) )", "(Ca₃(PO₄)₂)"),
    (51, "〔a-〕(100%) >〔b-〕(50%) >〔g-〕(26%) >〔d-〕(10%)", "생물학적 활성 (비타민 E 효력): 〔α-〕(100%) >〔β-〕(50%) >〔γ-〕(26%) >〔δ-〕(10%)"),
    (51, "〔d- > g- > b- > a-tocopherol〕", "산화방지 효과: 〔δ- > γ- > β- > α-tocopherol〕"),
    (51, "〔a-tocopherol 1 mg〕", "〔α-tocopherol 1 mg〕"),
    (51, "〔비타민 K〕(phylloquinone)", "〔비타민 K₁〕(phylloquinone)"),
    (51, "〔비타민 K〕(menaquinone)", "〔비타민 K₂〕(menaquinone)"),
    (52, "〔티아민〕(비타민 B )", "〔티아민〕(비타민 B₁)"),
    (52, "〔리보플라빈 (비타민 B〕", "〔리보플라빈〕 (비타민 B₂)"),
    (53, "〔니아신 (비타민 B〕", "〔니아신〕 (비타민 B₃)"),
    (53, "〔우유, 유제품,〕간", "〔우유, 유제품〕, 간"),
    (53, "〔Pyridoxine (피리독신):〕pyridine", "〔Pyridoxine (피리독신)〕: pyridine"),
    (54, "〔판토텐산〕(비타민 B )", "〔판토텐산〕(비타민 B₅)"),
    (54, "〔pantoic acid + b-alanine〕", "〔pantoic acid + β-alanine〕"),
    (54, "〔Cobalamine (코발아민):〕분자 중", "〔Cobalamine (코발아민)〕: 분자 중"),
    (55, "〔환원형 (L-ascorbic acid〕)", "〔환원형〕 (L-ascorbic acid)"),
    (55, "〔산화형 (L-dehydroascorbic acid〕)", "〔산화형〕 (L-dehydroascorbic acid)"),
    (56, "〔Ca, P, S, K, Na, Cl,〕 〔Mg〕", "〔Ca, P, S, K, Na, Cl, Mg〕"),
    (57, "(Ca (PO ) ) 또는〔탄산염〕(CaCO )", "(Ca₃(PO₄)₂) 또는〔탄산염〕(CaCO₃)"),
    (57, "〔피틴산 (phytin), 섬유소〕", "〔피틴산 (phytin)〕, 섬유소"),
    (60, "〔비타민 B (코발아민)〕", "〔비타민 B₁₂ (코발아민)〕"),
]
ENZYME = [
    (62, "단순단백질 효소", "〔단순단백질 효소〕"), (62, "홀로엔자임 (holoenzyme)", "〔홀로엔자임 (holoenzyme)〕"),
    (62, "활성화 에너지를 낮추어", "〔활성화 에너지〕를 낮추어"),
    (62, "보결족 (prosthetic group)", "〔보결족 (prosthetic group)〕"), (62, "있는 조효소 (coenzyme)", "있는 〔조효소 (coenzyme)〕"),
    (62, "기질 특이성:", "〔기질 특이성〕:"), (62, "작용 특이성:", "〔작용 특이성〕:"), (62, "–ase를", "〔–ase〕를"),
    (63, "크게 6가지로", "크게 〔6가지〕로"),
    (63, "산화 환원 효소 (", "〔산화 환원 효소〕 ("), (63, "전이 효소 (", "〔전이 효소〕 ("), (63, "가수분해 효소 (H", "〔가수분해 효소〕 (H"),
    (63, "제거 효소 (", "〔제거 효소〕 ("), (63, "이성화 효소 (", "〔이성화 효소〕 ("), (63, "합성 효소 (", "〔합성 효소〕 ("),
    (64, "불포화 지방의 산화 촉매", "〔불포화 지방〕의 산화 촉매"), (64, "생콩이나 콩나물 비린 내", "〔생콩이나 콩나물 비린 내〕"),
    (64, "peptide결합을", "〔peptide결합〕을"), (64, "산과 알코올 생성", "〔산과 알코올〕 생성"),
]
FIX += ENZYME
DROP_PATTERNS = [r"^〔[0-9+]{1,2}〕$"]          # 떨어져 나온 아래첨자·위첨자 줄
MERGE_NEXT = [(34, "〔트립신 저해 물질〕"), (37, "(〔ether, chloroform, acetone, benzene〕)")]

for p, a, b in FIX:
    hit = [x for x in L if x["page"] == p and a in x["t"]]
    if not hit:
        print("⚠ 고치기 실패:", p, a); continue
    hit[0]["t"] = hit[0]["t"].replace(a, b, 1)
# 잘린 줄 다음 줄(〔해 물질〕…, 〔benzene)〕…)을 앞 줄에 붙이고 정답 표시는 없앤다
for p, key in MERGE_NEXT:
    i = next(i for i, x in enumerate(L) if x["page"] == p and key in x["t"])
    nxt = L[i + 1]["t"]
    nxt = re.sub(r"^〔[^〕]*〕\s*", "", nxt)
    L[i]["t"] = L[i]["t"] + " " + nxt
    L[i + 1]["t"] = ""
L = [x for x in L if x["t"] and not any(re.match(d, x["t"]) for d in DROP_PATTERNS)]

# 표기 통일(사용자 요청): 펩티드 → 펩타이드. 정답은 '펩티드'로 써도 인정(answers 참고)
for x in L:
    x["t"] = x["t"].replace("펩티드", "펩타이드")

# 화학식(아래첨자가 따로 떨어진 것) 직접 고치기
FORMULA = [
    (39, "CH (CH ) COOH", "CH₃(CH₂)₁₆COOH"),
    (39, "CH -(CH ) -CH=CH-CH -CH=CH-(CH ) COOH", "CH₃-(CH₂)₄-CH=CH-CH₂-CH=CH-(CH₂)₇COOH"),
    (42, "C H OH", "C₂₉H₄₉OH"), (42, "C H OH", "C₂₈H₄₃OH"), (42, "C H OH", "C₂₇H₄₅OH"),
    (42, "비타민 D 로", "비타민 D₂로"),
    (29, "-NH , -NH,", "-NH₂, -NH,"),
    (49, "비타민 A (레티놀, retinol), 비타민 A (3-dehydroretinol)", "비타민 A₁ (레티놀, retinol), 비타민 A₂ (3-dehydroretinol)"),
]
for p, a, b in FORMULA:
    hit = [x for x in L if x["page"] == p and a in x["t"]]
    if hit: hit[0]["t"] = hit[0]["t"].replace(a, b, 1)

# 숫자만 있는 줄 = 바로 위 줄의 아래첨자(비타민 B₁₂ 등) → 위 줄에 붙이고 지운다
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
for i, x in enumerate(L):
    plain = re.sub(r"[〔〕\s]", "", x["t"])
    if i and re.fullmatch(r"\d{1,2}", plain) and L[i - 1]["page"] == x["page"]:
        prev = L[i - 1]["t"]
        new = re.sub(r"(비타민 |Vitamin |Provitamin )([BDK])(?![₀-₉])", lambda m: m.group(1) + m.group(2) + plain.translate(SUB), prev, count=1)
        if new != prev:
            L[i - 1]["t"] = new
        x["t"] = ""
# 글자가 거의 없는 조각 줄(쪽번호, '2+ -', '3 2 16' 등) 지우기 — 빈칸 있는 줄은 남긴다
L = [x for x in L if x["t"] and ("〔" in x["t"] or len(re.findall(r"[가-힣A-Za-z]", x["t"])) >= 2)]

# 오른쪽 끝까지 찬 줄 다음에 글머리 없이 이어지는 줄 = 같은 문장이 넘어간 것 → 합친다 (예: 킬레이 / 트 결합)
def joiner(a, b):
    first = b.split(" ")[0]
    if re.search(r"[가-힣]$", a) and re.match(r"[가-힣]", b) and len(first) <= 2 and " " in b:
        return a + b          # 단어 중간에서 끊긴 것: 킬레이+트
    return a + " " + b
NO_MERGE = [(43, "유지의 품질 저하")]   # 글머리 기호가 다른 줄 높이에 잡혀 넘어간 줄처럼 보이는 것
merged, MERGE_LOG = [], []
for x in L:
    p = merged[-1] if merged else None
    if (p and p["page"] == x["page"] and p["x1"] >= 505 and not x["bullet"] and x["x0"] > p["x0"] + 3 and x["page"] != 30
            and not any(x["page"] == pp and x["t"].startswith(k) for pp, k in NO_MERGE)
            and not re.match(r"^(→|–|•|\(?\d+\)|\d+\.)", x["t"])):
        MERGE_LOG.append((p["page"], p["t"][-25:], x["t"][:25]))
        p["t"] = joiner(p["t"], x["t"]); p["x1"] = x["x1"]
        continue
    merged.append(x)
L = merged

# 한글 빈칸 바로 뒤 괄호 속 영어 빈칸은 같은 말 → 한 빈칸으로 (1차 구조 (primary structure): 둘 중 하나만 써도 정답)
for x in L:
    x["t"] = re.sub(r"〔([^〕]*[가-힣][^〕]*)〕\s*\(\s*〔([A-Za-z][^〕]*)〕\s*([^)]*)\)",
                    lambda m: "〔" + m.group(1).strip() + " (" + (m.group(2).strip() + " " + m.group(3).strip()).strip() + ")〕", x["t"])

# 시험 범위는 p.28 '단백질의 구조'부터
START = next(i for i, x in enumerate(L) if x["page"] == 28 and x["t"].strip() == "단백질의 구조")

# ---- 3. 문제 만들기 ----
def answers(blank):
    """정답 하나에 대해 인정할 표기들: 전체 / 괄호 앞 / 괄호 안 / 괄호 빼고"""
    v = [blank]
    b = blank.strip()
    if b.startswith("(") and b.endswith(")"):
        b = b[1:-1]
    v.append(b)
    m = re.match(r"^(.*?)\s*\((.*)\)\s*$", b)
    if m:
        v += [m.group(1), m.group(2), m.group(1) + m.group(2)]
    KO = [("α", "알파"), ("β", "베타"), ("γ", "감마"), ("δ", "델타"), ("helix", "헬릭스"), ("sheet", "시트")]
    more = []
    for s in v:
        k = s
        for a, b in KO:
            k = k.replace(a, b)
        if k != s:
            more += [k, k.replace("-", " "), k.replace("-", "")]
        if "-" in s:
            more.append(s.replace("-", ""))
    v += more
    v += [t.replace("펩타이드", "펩티드") for t in v if "펩타이드" in t]
    v += [t.replace("글로블린", "글로불린") for t in v if "글로블린" in t]   # 노트 표기 '글로블린', 일반 표기 '글로불린' 둘 다 정답
    v += [t.replace("글로불린", "글로블린") for t in v if "글로불린" in t]
    v += [t.replace("리신", "라이신") for t in v if "리신" in t and "라이신" not in t]   # 노트 '리신', 일반 '라이신'
    v += [t.replace("라이신", "리신") for t in v if "라이신" in t]
    # 비슷한 표기도 정답으로 (사용자 요청: '산성' 대신 '산'을 써도 정답)
    extra = []
    for s0 in v:
        cand = [s0]
        if re.search(r"[가-힣](성|형|적)$", s0) and len(s0) <= 6:      # 산성→산, 환원형→환원, 효소적→효소
            cand.append(s0[:-1])
        if re.search(r"[A-Za-z가-힣]기$", s0) and len(s0) >= 4:        # carboxyl기→carboxyl
            cand.append(s0[:-1])
        for c in list(cand):
            if "알칼리" in c: cand.append(c.replace("알칼리", "염기"))
            if "°C" in c:
                cand += [c.replace("°C", ""), c.replace("°C", "도"), c.replace("°C", "").replace("~", "-"), c.replace("°C", "도").replace("~", "-")]
        for c in list(cand):                                          # 나열 답은 순서 무관
            items = [t.strip() for t in c.split(",")]
            if 2 <= len(items) <= 4 and all(items):
                cand += [", ".join(pp) for pp in itertools.permutations(items)]
        extra += cand
    v += extra
    out = []
    for s in v:
        s = s.strip(" ,.:")
        if s and s not in out and not re.fullmatch(r"[\d\s+]+", s):
            out.append(s)
    return out

def mask(t):
    return re.sub(r"〔[^〕]*〕", "（　　）", t)

def fill(t):
    """문맥 줄의 빈칸은 답을 채워서 보여 준다(사용자 요청: 위 빈칸까지 비어 있으면 보기 힘듦)"""
    return re.sub(r"〔([^〕]*)〕", r"\1", t)

def chapter(p):
    if p <= 36: return "단백질"
    if p <= 48: return "지방질"
    if p <= 55: return "비타민"
    if p <= 61: return "무기질"
    if p <= 64: return "효소"
    if p <= 67: return "식품의 색"
    return "갈변"

def topic(i):
    """위로 올라가며 가장 가까운 큰 제목(왼쪽 끝, 번호·화살표로 시작하지 않는 짧은 줄)"""
    if L[i]["x0"] <= 60 and not re.match(r"^[(\d→]", L[i]["t"]):
        return ""  # 이 줄 자체가 빈칸 제목
    for j in range(i - 1, max(-1, i - 90), -1):
        t = L[j]["t"]
        if L[j]["x0"] <= 60 and "〔" in t and not re.match(r"^[(\d]", t):
            return fill(t)
        if L[j]["x0"] <= 60 and "〔" not in t and len(t) < 40 and not re.match(r"^[\d(→–•:]", t):
            return t
    return ""

def hide_english(t):
    """빈칸 바로 뒤 괄호 속 영어(같은 말의 영어 이름)는 문제에서 가린다 — 보고 맞히기 쉬워서.
    (albuminoid) → 괄호째 삭제 / (chlorophyllide, 선명한 녹색, 수용성) → (선명한 녹색, 수용성)"""
    def repl(m):
        parts = [q.strip() for q in m.group(2).split(",")]
        while parts and re.fullmatch(r"[A-Za-z][A-Za-z0-9 .\-]*", parts[0]):
            parts.pop(0)
        return m.group(1) + (f" ({', '.join(parts)})" if parts else "")
    return re.sub(r"(〔[^〕]*[가-힣][^〕]*〕)\s*\(([^()〔〕]*)\)", repl, t)

Q = []
for i, x in enumerate(L):
    blanks = re.findall(r"〔([^〕]*)〕", x["t"])
    if not blanks or i < START: continue
    # 문맥: 위쪽 부모 줄 2개(들여쓰기가 더 작은 줄)
    ctx_up, cur = [], x["x0"]
    for j in range(i - 1, max(-1, i - 25), -1):
        if L[j]["page"] < x["page"] - 1: break
        if L[j]["t"].startswith("→") or L[j]["t"].startswith("–") or L[j]["x0"] < 40: continue
        if L[j]["x0"] < cur - 5:
            ctx_up.insert(0, L[j]["t"]); cur = L[j]["x0"]
            if len(ctx_up) == 2: break
    # 아래 설명 줄 3개까지 (더 들여쓴 줄 또는 바로 이어지는 → 줄)
    ctx_down = []
    for j in range(i + 1, min(len(L), i + 8)):
        if L[j]["page"] != x["page"] and L[j]["x0"] <= x["x0"] + 5: break
        if L[j]["x0"] > x["x0"] + 5 or (L[j]["t"].startswith("→") and not L[j]["bullet"]):
            ctx_down.append(L[j]["t"])
            if len(ctx_down) == 3: break
        else:
            break
    shown = hide_english(x["t"])
    for k in range(len(blanks)):
        shown = re.sub(r"〔[^〕]*〕", f"（{NUMS[k]}）" if len(blanks) > 1 else "（ ? ）", shown, count=1)
    done_line = re.sub(r"〔([^〕]*)〕", r"「\1」", x["t"])
    body = "\n".join(["· " + fill(c) for c in ctx_up] + ["▶ " + shown] + ["   · " + fill(c) for c in ctx_down])
    full = "\n".join(["· " + fill(c) for c in ctx_up] + ["▶ " + done_line] + ["   · " + fill(c) for c in ctx_down])
    src = "(노트에 빈칸이 없어 핵심어를 골라 비움)" if 62 <= x["page"] <= 64 else "(교수님 빈칸)"
    for k, b in enumerate(blanks):
        tp = topic(i)
        tp = f" · {tp}" if tp and tp != chapter(x["page"]) else ""
        head = f"[{chapter(x['page'])}{tp} · p.{x['page']}] " + (f"{NUMS[k]}에 들어갈 말은?" if len(blanks) > 1 else "( ? )에 들어갈 말은?")
        ans = answers(b)
        # 문제에서 가린 영어 이름도 정답으로 인정 (예: 알부미노이드 ↔ albuminoid)
        m_en = re.search(re.escape("〔" + b + "〕") + r"\s*\(([^()〔〕]*)\)", x["t"])
        if m_en and re.search(r"[가-힣]", b):
            for part in [q.strip() for q in m_en.group(1).split(",")]:
                if re.fullmatch(r"[A-Za-z][A-Za-z0-9 .\-]*", part):
                    if part not in ans: ans.append(part)
                else:
                    break
        rk = lambda t: f"{t} ({READ_KO[t]})" if t in READ_KO else t
        if b in READ_KO:   # 한국어 읽기로 써도 정답
            if "," in b:   # 나열 답(lysine, arginine): 읽기도 통째로, 순서만 무관
                items = [t.strip() for t in READ_KO[b].split(",")]
                reads = [", ".join(pp) for pp in itertools.permutations(items)] if len(items) <= 4 else [READ_KO[b]]
            else:
                reads = READ_KO[b].split(", ")
            for r in reads + READ_ALSO.get(b, []):
                for rr in (r, r.replace("글로블린", "글로불린"), r.replace("라이신", "리신")):
                    if rr not in ans: ans.append(rr)
        lines = [f"정답: {rk(b)}"]
        if len(ans) > 1:
            nice = [a for a in ans if a == b or not re.search(r"[가-힣][A-Za-z]|[A-Za-z][가-힣]|[αβγδ][A-Za-z]|^[(]|[)]$", a)]
            if len(nice) > 1:
                nice = list(dict.fromkeys(nice))
                lines.append("인정하는 답: " + " / ".join(nice[:8]) + (" 등" if len(nice) > 8 else ""))
        if len(blanks) > 1:
            lines.append("같은 줄 빈칸 정답: " + ", ".join(f"{NUMS[m]} {rk(bb)}" for m, bb in enumerate(blanks)))
        lines += ["", "노트 원문 (빈칸 채움):", full, "", f"근거: 강의노트 p.{x['page']} {src}"]
        Q.append({"page": x["page"], "question": head + "\n\n" + body, "answer": ans, "explanation": "\n".join(lines)})

# ---- 4. 덱으로 나누기 (단원별, 30문항 이하, 노트 순서 유지) ----
GROUPS = [("protein", "단백질", 28, 36), ("lipid", "지방질", 37, 48), ("vitamin", "비타민", 49, 55),
          ("mineral", "무기질", 56, 61), ("enzyme", "효소", 62, 64), ("color-browning", "색·갈변", 65, 70)]
os.makedirs(OUT, exist_ok=True)
made = []
for key, name, a, b in GROUPS:
    qs = [q for q in Q if a <= q["page"] <= b]
    n = -(-len(qs) // 30)
    size = -(-len(qs) // n)
    for k in range(n):
        part = qs[k * size:(k + 1) * size]
        pages = f"p.{part[0]['page']}–{part[-1]['page']}"
        suffix = f"-{k + 1}" if n > 1 else ""
        title = f"B · 노트 빈칸 {name}{'(직접 고른 빈칸)' if key == 'enzyme' else ''}{f' {k + 1}' if n > 1 else ''} ({pages})"
        deck = {"deckId": f"foodchem-notes-{key}{suffix}", "subject": "식품화학", "group": "B · 노트 빈칸", "title": title,
                "questions": [{"id": m + 1, "question": q["question"], "answer": q["answer"], "explanation": q["explanation"]}
                              for m, q in enumerate(part)]}
        fn = f"notes-{key}{suffix}.json"
        json.dump(deck, open(os.path.join(OUT, fn), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        made.append(f"foodchem/{fn}")
        print(fn, len(part), title)
print("DECKS", json.dumps(made))
for m in MERGE_LOG: print("MERGE", m)
print("총", len(Q), "문항")
