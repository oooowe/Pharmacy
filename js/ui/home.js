// 홈 화면은 두 가지 모양이 있다.
//   - 과목 선택 화면(subject 없음): 과목 목록 + 기록 백업 버튼 + 형식 오류 경고
//   - 과목 페이지(subject 있음): 그 과목의 덱 목록. 덱을 클릭하면 퀴즈 시작
//     덱 파일에 "group"(묶음 이름)이 있는 과목은 한 단계 더 나눈다:
//     과목 페이지 = 묶음 목록(+ 묶음 없는 덱) → 묶음을 누르면 그 묶음의 덱 목록
// 어느 과목·묶음을 보여줄지는 main.js가 주소의 #과목명/묶음 을 읽어서 정해준다.

import { getDeckSummary, getDeckLastPlayed, exportAll, importAll } from "../storage.js";

// entries: main.js의 buildDeckEntries()가 만든 배열.
//   - { path, fatal }                                  → 덱 전체 제외, 경고로만 표시
//   - { path, deck, questionErrors, validQuestions }    → 정상 표시 대상 (문제별 오류는 있을 수 있음)
// subject: 보여줄 과목명. 없거나 존재하지 않는 과목이면 과목 선택 화면을 그린다.
// group: 보여줄 묶음 이름. 없거나 그 과목에 없는 묶음이면 과목 페이지를 그린다.
// callbacks: { onSelectSubject(subject|null, group?), onSelectDeck(entry), onImported() }
export function renderHome(container, entries, subject, group, callbacks) {
  container.innerHTML = "";
  const bySubject = groupBySubject(entries);

  if (subject && bySubject.has(subject)) {
    const decks = bySubject.get(subject);
    const byGroup = groupByGroup(decks);
    if (group && byGroup.has(group)) {
      // 묶음 페이지: "← 과목명" 으로 돌아간다
      renderDeckPage(container, group, `← ${subject}`, () => callbacks.onSelectSubject(subject), byGroup.get(group), callbacks);
    } else if (byGroup.size > 0) {
      renderGroupPage(container, subject, byGroup, decks.filter((e) => !e.deck.group), callbacks);
    } else {
      renderDeckPage(container, subject, "← 과목 목록", () => callbacks.onSelectSubject(null), decks, callbacks);
    }
    return;
  }

  const title = document.createElement("h1");
  title.textContent = "퀴즈 학습";
  container.appendChild(title);

  renderBackupControls(container, callbacks);
  renderErrorBox(container, entries);
  renderSubjectList(container, bySubject, callbacks);
}

// 정상인 덱들을 과목별로 묶는다. (오류가 있어도 정상 문제가 하나라도 있으면 포함)
// Map은 넣은 순서를 지키므로 과목 순서는 index.json에 처음 나온 순서가 된다.
function groupBySubject(entries) {
  const bySubject = new Map();
  for (const e of entries.filter((e) => !e.fatal)) {
    const subject = e.deck.subject;
    if (!bySubject.has(subject)) bySubject.set(subject, []);
    bySubject.get(subject).push(e);
  }
  return bySubject;
}

// 한 과목의 덱들을 묶음(deck.group)별로 나눈다. 묶음이 없는 덱은 넣지 않는다.
// 묶음 순서도 index.json에 처음 나온 순서를 따른다.
function groupByGroup(decks) {
  const byGroup = new Map();
  for (const e of decks.filter((e) => e.deck.group)) {
    if (!byGroup.has(e.deck.group)) byGroup.set(e.deck.group, []);
    byGroup.get(e.deck.group).push(e);
  }
  return byGroup;
}

// 묶음이 있는 과목의 페이지: 묶음 목록(덱 수·문제 수) + 묶음 없는 덱은 그 아래에 그대로.
function renderGroupPage(container, subject, byGroup, ungrouped, callbacks) {
  appendBackAndHeading(container, subject, "← 과목 목록", () => callbacks.onSelectSubject(null));

  const list = document.createElement("ul");
  list.className = "deck-list subject-list";
  for (const [group, decks] of byGroup) {
    list.appendChild(renderCountItem(group, decks, () => callbacks.onSelectSubject(subject, group)));
  }
  container.appendChild(list);

  if (ungrouped.length > 0) {
    const rest = document.createElement("ul");
    rest.className = "deck-list";
    for (const e of ungrouped) rest.appendChild(renderDeckItem(e, callbacks));
    container.appendChild(rest);
  }
}

// 이름 + "덱 N개 · M문제" 한 줄짜리 목록 항목 (과목 목록·묶음 목록이 같이 쓴다)
function renderCountItem(name, decks, onClick) {
  const item = document.createElement("li");
  item.className = "deck-item";

  const titleEl = document.createElement("div");
  titleEl.className = "deck-title";
  titleEl.textContent = name;

  const countEl = document.createElement("div");
  countEl.className = "deck-count";
  const questionCount = decks.reduce((n, e) => n + e.validQuestions.length, 0);
  countEl.textContent = `덱 ${decks.length}개 · ${questionCount}문제`;

  item.appendChild(titleEl);
  item.appendChild(countEl);
  const when = renderWhenLine(decks.map((e) => e.deck.deckId));
  if (when) item.appendChild(when);
  item.addEventListener("click", onClick);
  return item;
}

// 주어진 덱들 중 가장 최근에 푼 시각을 "마지막 풀이 12월 6일(토) 16:30 · 오늘" 한 줄로 만든다.
// 중간에 그만둔 덱도 포함. 한 번도 안 풀었으면 null (줄을 아예 안 그림).
function renderWhenLine(deckIds) {
  const times = deckIds
    .map((id) => getDeckLastPlayed(id))
    .filter(Boolean)
    .map((t) => new Date(t))
    .filter((d) => !Number.isNaN(d.getTime()));
  if (times.length === 0) return null;
  const last = new Date(Math.max(...times));

  const line = document.createElement("div");
  line.className = "deck-when";
  line.textContent = `마지막 풀이 ${formatWhen(last)}`;
  return line;
}

// 날짜를 휴대폰 시간대(로컬) 기준으로 "12월 6일(토) 16:30 · 오늘/어제/N일 전" 형태로 바꾼다.
function formatWhen(d) {
  const days = ["일", "월", "화", "수", "목", "금", "토"];
  const hh = String(d.getHours()).padStart(2, "0");
  const mm = String(d.getMinutes()).padStart(2, "0");
  const startOf = (x) => new Date(x.getFullYear(), x.getMonth(), x.getDate()).getTime();
  const diffDays = Math.round((startOf(new Date()) - startOf(d)) / 86400000);
  const ago = diffDays <= 0 ? "오늘" : diffDays === 1 ? "어제" : `${diffDays}일 전`;
  return `${d.getMonth() + 1}월 ${d.getDate()}일(${days[d.getDay()]}) ${hh}:${mm} · ${ago}`;
}

// 과목 선택 화면의 과목 목록. 과목마다 덱 수와 문제 수를 보여준다.
function renderSubjectList(container, bySubject, callbacks) {
  const list = document.createElement("ul");
  list.className = "deck-list subject-list";

  for (const [subject, decks] of bySubject) {
    list.appendChild(renderCountItem(subject, decks, () => callbacks.onSelectSubject(subject)));
  }
  container.appendChild(list);
}

// 위쪽 뒤로가기 버튼 + 제목
function appendBackAndHeading(container, title, backLabel, onBack) {
  const backBtn = document.createElement("button");
  backBtn.type = "button";
  backBtn.className = "back-button";
  backBtn.textContent = backLabel;
  backBtn.addEventListener("click", onBack);
  container.appendChild(backBtn);

  const heading = document.createElement("h1");
  heading.textContent = title;
  container.appendChild(heading);
}

// 덱 목록 페이지(과목 페이지 또는 묶음 페이지): 뒤로가기 버튼, 제목, 덱 목록.
function renderDeckPage(container, title, backLabel, onBack, decks, callbacks) {
  appendBackAndHeading(container, title, backLabel, onBack);

  const list = document.createElement("ul");
  list.className = "deck-list";
  for (const e of decks) {
    list.appendChild(renderDeckItem(e, callbacks));
  }
  container.appendChild(list);
}

// "기록 내보내기(JSON 다운로드)" / "기록 불러오기" 버튼.
// localStorage 접근은 하지 않고 storage.js의 exportAll/importAll만 호출한다.
function renderBackupControls(container, callbacks) {
  const box = document.createElement("div");
  box.className = "backup-controls";

  const exportBtn = document.createElement("button");
  exportBtn.type = "button";
  exportBtn.textContent = "기록 내보내기";
  exportBtn.addEventListener("click", () => {
    const data = exportAll();
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const today = new Date().toISOString().slice(0, 10);

    const link = document.createElement("a");
    link.href = url;
    link.download = `quizapp-backup-${today}.json`;
    link.click();
    URL.revokeObjectURL(url);
  });

  const importLabel = document.createElement("label");
  importLabel.className = "import-label";
  importLabel.textContent = "기록 불러오기";

  const importInput = document.createElement("input");
  importInput.type = "file";
  importInput.accept = "application/json";
  importInput.hidden = true;
  importInput.addEventListener("change", async () => {
    const file = importInput.files[0];
    importInput.value = ""; // 같은 파일을 다시 골라도 change가 발생하게 초기화
    if (!file) return;

    try {
      const data = JSON.parse(await file.text());
      const ok = window.confirm("지금 가지고 있는 기록을 불러온 파일 내용으로 덮어씁니다. 계속할까요?");
      if (!ok) return;
      if (!importAll(data)) {
        window.alert("이 파일은 퀴즈 기록 백업 파일이 아닙니다. 기존 기록은 그대로 두었습니다.");
        return;
      }
      window.alert("기록을 불러왔습니다.");
      callbacks.onImported();
    } catch (err) {
      console.error("[home] 기록 불러오기 실패:", err);
      window.alert("불러오기에 실패했습니다. 올바른 백업 파일(JSON)인지 확인해주세요.");
    }
  });

  importLabel.appendChild(importInput);
  box.appendChild(exportBtn);
  box.appendChild(importLabel);
  container.appendChild(box);
}

// 덱 전체 오류(fatal)와 문제별 오류를 "파일명 (+ id) : 이유" 형태로 모아 보여준다.
function renderErrorBox(container, entries) {
  const lines = [];

  for (const e of entries) {
    if (e.fatal) {
      lines.push(`⚠️ ${e.path}: ${e.fatal}`);
    } else if (e.questionErrors && e.questionErrors.length > 0) {
      for (const qe of e.questionErrors) {
        lines.push(`⚠️ ${e.path} (id ${qe.id}): ${qe.reasons.join(", ")}`);
      }
    }
  }

  if (lines.length === 0) return;

  const box = document.createElement("div");
  for (const text of lines) {
    const line = document.createElement("div");
    line.className = "deck-error";
    line.textContent = text;
    box.appendChild(line);
  }
  container.appendChild(box);
}

function renderDeckItem(entry, callbacks) {
  const { deck, validQuestions, questionErrors } = entry;

  const item = document.createElement("li");
  item.className = "deck-item";

  const titleEl = document.createElement("div");
  titleEl.className = "deck-title";
  titleEl.textContent = deck.title ?? "(제목 없음)";

  const countEl = document.createElement("div");
  countEl.className = "deck-count";
  const total = deck.questions.length;
  countEl.textContent =
    questionErrors.length > 0
      ? `${validQuestions.length}문제 (전체 ${total}개 중 형식 오류 ${questionErrors.length}개 제외)`
      : `${total}문제`;

  item.appendChild(titleEl);
  item.appendChild(countEl);
  item.appendChild(renderScoreLine(deck.deckId));
  const when = renderWhenLine([deck.deckId]);
  if (when) item.appendChild(when);

  item.addEventListener("click", () => callbacks.onSelectDeck(entry));

  return item;
}

// 덱의 최근/최고 점수를 한 줄로 보여준다. 아직 한 번도 안 풀었으면 안내 문구만 표시.
function renderScoreLine(deckId) {
  const { recent, best } = getDeckSummary(deckId);
  const line = document.createElement("div");
  line.className = "deck-score";

  if (!recent) {
    // 끝까지 푼 적은 없지만 몇 문제 푼 기록이 있으면 '중간까지 풂'으로 구분한다.
    line.textContent = getDeckLastPlayed(deckId) ? "중간까지 풂 (끝까지 풀면 점수 기록)" : "아직 풀지 않음";
    return line;
  }

  const pct = (s) => (s.total > 0 ? Math.round((s.correct / s.total) * 100) : 0);
  const fmt = (s) => `${s.correct}/${s.total} (${pct(s)}%)`;
  line.textContent = `최근 ${fmt(recent)} · 최고 ${fmt(best)}`;
  return line;
}
