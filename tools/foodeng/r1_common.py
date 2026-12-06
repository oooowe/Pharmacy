# 1회전(각인) 공통: 개념·문항 데이터 형식과 덱 조립
# 개념 = dict(unit, name, core, lec, kw, qs)
#   lec: 강의 키(아래 LECTURES), kw: 출처 쪽을 찾을 슬라이드 속 글자
#   qs: M(...) 객관식 / S(...) 단답 목록
import json
import os
import subprocess

from common import write_deck

HERE = os.path.dirname(__file__)
PAGES_CACHE = os.path.join(HERE, "pages.json")
PDF_DIR = os.environ.get("FOODENG_PDF_DIR", "")

LECTURES = {
    "13-1": ("13강 분쇄①", "abf1e2cf"),
    "13-2": ("13강 분쇄②(분쇄기)", "a0f081f6"),
    "13m": ("13강 혼합①", "8686ce51"),
    "15": ("15강 혼합②", "cdf63e81"),
    "16": ("16강 유화·침강", "2037cb24"),
    "17": ("17강 정선·원심분리", "a0ee609a"),
    "18": ("18강 여과·압착", "2442293f"),
    "19": ("19강 막분리", "ac123dba"),
    "20": ("20강 막분리②", "afed4acd"),
    "21": ("21강 이온교환·전기집진", "87a70529"),
    "22": ("22강 추출①", "70b7f15f"),
    "23": ("23강 추출②", "37f6f120"),
    "24": ("24강 흡착", "f5c3313c"),
}


def M(q, ans, wrongs, why=""):
    return ("m", q, ans, wrongs, why)


def S(q, answers, why=""):
    return ("s", q, answers, why)


def OX(statement, ok, why=""):
    """O/X 문항: ok=True면 정답 O. X 문항의 why에는 바른 문장을 적는다"""
    return ("ox", statement, ok, why)


def C(unit, name, core, lec, kw, qs):
    return dict(unit=unit, name=name, core=core, lec=lec, kw=kw, qs=qs)


_cache = json.load(open(PAGES_CACHE, encoding="utf-8")) if os.path.exists(PAGES_CACHE) else {}


def page_of(lec, kw):
    """슬라이드 PDF에서 kw가 처음 나오는 쪽 번호 (PDF가 없으면 저장해 둔 값 사용)"""
    key = f"{lec}|{kw}"
    if key in _cache:
        return _cache[key]
    p = None
    if PDF_DIR:
        prefix = LECTURES[lec][1]
        files = [f for f in os.listdir(PDF_DIR) if f.startswith(prefix)]
        if files:
            path = os.path.join(PDF_DIR, files[0])
            n = int(next(l.split()[-1] for l in subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout.splitlines() if l.startswith("Pages")))
            squash = lambda s: "".join(s.split())
            for i in range(1, n + 1):
                t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), path, "-"], capture_output=True, text=True).stdout
                if squash(kw) in squash(t):
                    p = i
                    break
    if p is None:
        print(f"  ⚠ 쪽 못 찾음: {lec} '{kw}'")
    _cache[key] = p
    return p


def save_cache():
    with open(PAGES_CACHE, "w", encoding="utf-8") as f:
        json.dump(_cache, f, ensure_ascii=False, indent=1, sort_keys=True)


def build(concepts):
    out = []
    for c in concepts:
        label = LECTURES[c["lec"]][0]
        p = page_of(c["lec"], c["kw"])
        src = f"출처: {label}" + (f" p.{p}" if p else "")
        tag = f"{c['unit']} · {c['name']}"
        for item in c["qs"]:
            if item[0] == "ox":
                _, st, ok, why = item
                ans = "O" if ok else "X"
                body = (f"\n\n바른 문장: {why}" if why else "") if not ok else (f"\n\n{why}" if why else "\n\n옳은 문장이다.")
                expl = f"정답: {ans}{body}\n\n{src}\n\n핵심: {c['core']}"
                out.append({"question": f"[{tag}] 옳으면 O, 틀리면 X\n\n{st}", "choices": ["O", "X"], "answer": ans, "explanation": expl})
            elif item[0] == "m":
                _, q, ans, wrongs, why = item
                expl = f"정답: {ans}" + (f"\n\n{why}" if why else "") + f"\n\n{src}\n\n핵심: {c['core']}"
                out.append({"question": f"[{tag}] {q}", "choices": [ans] + list(wrongs), "answer": ans, "explanation": expl})
            else:
                _, q, answers, why = item
                expl = f"정답: {answers[0]}" + (f"\n\n{why}" if why else "") + f"\n\n{src}\n\n핵심: {c['core']}"
                out.append({"question": f"[{tag}] {q}", "answer": answers, "explanation": expl})
    return out


def make(fname, deck_id, title, concepts):
    return write_deck(os.path.join("decks/foodeng", fname), deck_id, title, build(concepts))
