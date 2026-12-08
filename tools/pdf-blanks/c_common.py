# C 덱(전범위 암기 퀴즈) 공통 도구
# 문제 하나 = Q(표시, 쪽, 질문, 정답, 노트 원문[, 덧붙일 설명, 선지])
#   표시: "★" 교수님 별표 / "◆" 빨간 밑줄 / "" 그 밖
#   정답: 문자열 또는 [대표 정답, 인정 답...]  — 여러 개를 모두 써야 하는 답은 ALL(...)
import itertools, re

SWAP = [("글로블린", "글로불린"), ("리신", "라이신"), ("펩티드", "펩타이드")]


def show(t):
    """화면에 보이는 글: 펩티드 → 펩타이드 (사용자 요청)"""
    return t.replace("펩티드", "펩타이드")


def spell(a):
    """표기 차이(글로블린/글로불린, 리신/라이신, 펩티드/펩타이드)를 모두 인정"""
    out = {a}
    for x, y in SWAP:
        for s in list(out):
            if x in s:
                out.add(s.replace(x, y))
            if y in s:
                out.add(s.replace(y, x))
    return out


class ALL:
    """여러 개를 모두 써야 맞는 답. 순서는 상관없음. 항목마다 (한글, 영어) 같은 다른 표기 허용."""

    def __init__(self, *items, sep=", ", ordered=False):
        self.ordered = ordered
        self.items = [it if isinstance(it, (tuple, list)) else (it,) for it in items]
        self.sep = sep

    def main(self):
        return self.sep.join(it[0] for it in self.items)

    def forms(self):
        out = []
        width = max(len(it) for it in self.items)
        cols = [[it[min(k, len(it) - 1)] for it in self.items] for k in range(width)]
        if all(len(it) <= 2 for it in self.items) and len(self.items) <= 4:
            cols = [list(c) for c in itertools.product(*self.items)]
        for col in cols:
            perms = [col] if self.ordered or len(col) > 5 else itertools.permutations(col)
            for p in perms:
                out.append(",".join(p))
                out.append("".join(p))
        return out


def SEQ(*items, sep=", "):
    """순서대로 써야 맞는 답"""
    return ALL(*items, sep=sep, ordered=True)


def answers(ans):
    if isinstance(ans, ALL):
        main, rest = ans.main(), ans.forms()
    elif isinstance(ans, str):
        main, rest = ans, []
    else:
        main, rest = None, []
        for a in ans:
            if isinstance(a, ALL):
                if main is None:
                    main = a.main()
                rest += a.forms()
            else:
                if main is None:
                    main = a
                rest.append(a)
    seen, out = set(), []
    for a in [main] + rest:
        for v in sorted(spell(a), key=lambda s: (s != a, s)):
            k = re.sub(r"\s+", "", v).lower()
            if k not in seen:
                seen.add(k)
                out.append(v)
    return show(main), out


MARK_NOTE = {"★": "★ 교수님 별표 항목", "◆": "◆ 교수님 강조(빨간 밑줄) 항목"}


def Q(mark, page, q, ans, src, extra="", choices=None, source=None, tag=None):
    main, alts = answers(ans)
    tag = tag or f"[{mark + ' ' if mark else ''}p.{page}]"
    expl = f"정답: {main}"
    if extra:
        expl += f"\n\n{extra}"
    where = source or f"강의노트 p.{page}"
    expl += f"\n\n근거: {where}\n'{src}'"
    if mark:
        expl += f"\n\n{MARK_NOTE[mark]}"
    d = {"question": show(f"{tag} {q}"), "explanation": show(expl)}
    if choices:
        choices = [show(c) for c in choices]
        assert main in choices, (q, main, choices)
        d["answer"] = main
        d["choices"] = choices
    else:
        d["answer"] = alts if len(alts) > 1 else alts[0]
    return d


def deck(deck_id, title, items, group="C · 전범위 암기"):
    assert len(items) <= 30, (deck_id, len(items))
    qs = []
    for i, it in enumerate(items, 1):
        it = dict(it)
        it["id"] = i
        qs.append({k: it[k] for k in ("id", "question", "answer", "choices", "explanation") if k in it})
    return {"deckId": deck_id, "subject": "식품화학", "group": group, "title": title, "questions": qs}
