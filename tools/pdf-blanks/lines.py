# 빈칸 노트의 모든 줄을 (쪽, 들여쓰기 x0, 문장, 숨은 빈칸 위치) 로 뽑는다.
# 흰색 글자(non_stroking_color == 1) = 교수님이 비운 빈칸의 정답.
import sys, json, pdfplumber

def is_white(c):
    col = c.get('non_stroking_color')
    if col is None: return False
    col = list(col) if isinstance(col, (list, tuple)) else [col]
    return len(col) > 0 and all(abs(float(v) - 1.0) < 1e-6 for v in col)

SYM = {'\uf061': 'α', '\uf062': 'β', '\uf067': 'γ', '\uf064': 'δ', '\uf06d': 'μ', '➔': '→'}
pdf = pdfplumber.open(sys.argv[1])
out = []
for i, pg in enumerate(pdf.pages):
    rows = {}
    for ch in pg.chars:
        if ch['top'] < 60 or ch['top'] > pg.height - 50:  # 머리글·쪽번호 제외
            continue
        rows.setdefault(round(ch['top'] / 3), []).append(ch)
    for k in sorted(rows):
        chs = sorted(rows[k], key=lambda c: c['x0'])
        # 글머리 기호(Wingdings) 제거
        bullet = any(c['text'].strip() in ('▪', '•') for c in chs[:2])
        chs = [c for c in chs if c['text'].strip() != '▪']
        for c in chs:
            c['text'] = SYM.get(c['text'], c['text'])
        if not chs: continue
        segs = []  # [텍스트, 흰색여부]
        prev = None
        for c in chs:
            w = is_white(c)
            sp = prev is not None and c['x0'] - prev['x1'] > 1.5
            if segs and segs[-1][1] == w:
                segs[-1][0] += (' ' if sp else '') + c['text']
            else:
                if sp and segs: segs[-1][0] += ' '
                segs.append([c['text'], w])
            prev = c
        segs = [[' '.join(t.split()) if t.strip() else ' ', w] for t, w in segs]
        text = ''.join(t if not w else t for t, w in segs)
        if not ''.join(t for t, _ in segs).strip(): continue
        out.append({'page': i + 28, 'x0': round(chs[0]['x0']), 'x1': round(max(c['x1'] for c in chs)),
                    'bullet': bullet, 'segs': segs})
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False)
print(len(out), 'lines;', sum(1 for o in out for s in o['segs'] if s[1] and s[0].strip()), 'blank segs')
