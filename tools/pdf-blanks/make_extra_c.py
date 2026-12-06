# C+ 보충 덱: B 덱(노트 빈칸) 문제 중 정답이 C 덱 문제·정답·선지에 한 번도 안 나오는 것만 모은다.
# python3 make_extra_c.py <저장소 decks/foodchem>
import json, glob, os, re, sys
D = sys.argv[1]
n = lambda s: re.sub(r"[\s()（）\[\]·,]", "", s).lower()
seen = []
for f in glob.glob(os.path.join(D, "full-*.json")):
    if "star" in f or "extra" in f:
        continue
    for q in json.load(open(f))["questions"]:
        a = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
        seen.append(n(q["question"] + " " + " ".join(a) + " " + " ".join(q.get("choices", []))))
C = " ".join(seen)
miss = []
for f in glob.glob(os.path.join(D, "notes-*.json")):
    for q in json.load(open(f))["questions"]:
        a = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
        if not any(len(n(x)) >= 2 and n(x) in C for x in a):
            page = int(re.search(r"p\.(\d+)", q["question"]).group(1))
            miss.append((page, q))
miss.sort(key=lambda t: t[0])
half = (len(miss) + 1) // 2
parts = [miss[:half], miss[half:]]
for i, part in enumerate(parts, 1):
    pages = f"p.{part[0][0]}–{part[-1][0]}"
    qs = []
    for k, (_, q) in enumerate(part, 1):
        q = dict(q); q["id"] = k
        q["question"] = "[보충] " + q["question"]
        qs.append(q)
    deck = {"deckId": f"foodchem-full-extra-{i}", "subject": "식품화학", "group": "C · 전범위 암기",
            "title": f"C+ · 보충 {i} (B 빈칸 중 C에 없던 것, {pages})", "questions": qs}
    json.dump(deck, open(os.path.join(D, f"full-extra-{i}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"full-extra-{i}.json", len(qs), pages)
