// 新制多益 90 天全方位備考系統 前端核心邏輯
const state = {
  curriculum: null,
  vocabUnits: [],
  grammarUnits: [],
  listeningUnits: [],
  progress: null,

  // Indexes
  vocabMap: {},
  wordById: {},
  grammarMap: {},
  grammarQMap: {},
  listeningMap: {},
  listeningQMap: {},

  // UI state
  activeTab: "dashboard",
  phaseFilter: "all",
  selectedDay: 1,

  // Vocab UI
  currentVocabUnitId: "v01",
  vocabMode: "flashcard", // flashcard | list | quiz
  vocabSearchQuery: "",
  fcIndex: 0,
  fcFlipped: false,
  listMaskMode: "none", // none | zh | en
  vocabQuizItems: [],
  vocabQuizAnswers: {},

  // Grammar UI
  currentGrammarUnitId: "g01",
  grammarAnswers: {},
  timerActive: false,
  timerSeconds: 20,
  timerInterval: null,

  // Listening UI
  currentListeningLabId: "l01",
  listeningAnswers: {},
  passageScriptVisible: false,

  // Weakness & Mock UI
  weakSubtab: "words", // words | grammar | listening | mock
  weakRetryAnswers: {},
  mockScope: "current_week",
  mockQuestions: [],
  mockAnswers: {},
  mockSubmitted: false,
};

// ==================== 初始化與 API / 雲端雙模同步 ====================
let isCloudStaticMode = false;
const LOCAL_STORAGE_KEY = "toeic_90days_cloud_progress_v1";

function getDefaultProgress() {
  return {
    current_day: 1,
    streak_days: 0,
    last_study_date: null,
    completed_days: [],
    word_status: {},
    grammar_completed: [],
    grammar_wrong_questions: [],
    listening_completed: [],
    listening_wrong_questions: [],
    quiz_history: [],
  };
}

async function loadBundleWithFallback() {
  try {
    const res = await fetch("/api/bundle", { cache: "no-store" });
    if (res.ok) {
      const ct = res.headers.get("content-type") || "";
      if (ct.includes("application/json")) {
        return await res.json();
      }
    }
  } catch (_) {
    // 進入 GitHub Pages / 靜態雲端模式
  }

  isCloudStaticMode = true;
  const [curriculum, vocab_units, grammar_units, listening_units] = await Promise.all([
    fetch("./data/curriculum_90days.json").then((r) => r.json()),
    fetch("./data/vocab_units.json").then((r) => r.json()),
    fetch("./data/grammar_units.json").then((r) => r.json()),
    fetch("./data/listening_units.json").then((r) => r.json()),
  ]);

  let progress = getDefaultProgress();
  try {
    const saved = localStorage.getItem(LOCAL_STORAGE_KEY);
    if (saved) {
      progress = { ...progress, ...JSON.parse(saved) };
    }
  } catch (_) {}

  return { curriculum, vocab_units, grammar_units, listening_units, progress };
}

async function initApp() {
  try {
    const bundle = await loadBundleWithFallback();

    state.curriculum = bundle.curriculum;
    state.vocabUnits = bundle.vocab_units;
    state.grammarUnits = bundle.grammar_units;
    state.listeningUnits = bundle.listening_units;
    state.progress = bundle.progress;

    if (isCloudStaticMode) {
      const syncEl = document.getElementById("sync-status");
      if (syncEl) {
        syncEl.innerHTML = `<span class="dot online"></span><span>雲端 24h 模式（進度自動存於本機裝置）</span>`;
      }
    }

    // 確保欄位齊全
    state.progress.completed_days = state.progress.completed_days || [];
    state.progress.word_status = state.progress.word_status || {};
    state.progress.grammar_completed = state.progress.grammar_completed || [];
    state.progress.grammar_wrong_questions = state.progress.grammar_wrong_questions || [];
    state.progress.listening_completed = state.progress.listening_completed || [];
    state.progress.listening_wrong_questions = state.progress.listening_wrong_questions || [];
    state.progress.quiz_history = state.progress.quiz_history || [];

    // 支援網址參數 ?day=X（從 Discord 訊息點進來直接跳到當日課表！）
    const urlParams = new URLSearchParams(window.location.search);
    const paramDay = parseInt(urlParams.get("day") || "", 10);
    if (paramDay >= 1 && paramDay <= 90) {
      state.selectedDay = paramDay;
    } else {
      state.selectedDay = state.progress.current_day || 1;
    }
    syncUnitsWithDay(state.selectedDay);

    buildIndexes();
    syncUnitsWithDay(state.selectedDay);
    populateSelectors();
    bindGlobalEvents();
    renderAll();
  } catch (err) {
    console.error("載入題庫失敗:", err);
    showToast("⚠️ 題庫載入失敗，請檢查網路或本機伺服器狀態");
  }
}

function buildIndexes() {
  state.vocabUnits.forEach((u) => {
    state.vocabMap[u.unit_id] = u;
    u.words.forEach((w) => {
      state.wordById[w.id] = { ...w, unit_id: u.unit_id, unit_title: u.title_zh };
    });
  });

  state.grammarUnits.forEach((g) => {
    state.grammarMap[g.unit_id] = g;
    g.questions.forEach((q) => {
      state.grammarQMap[q.id] = { ...q, unit_id: g.unit_id, unit_title: g.title };
    });
  });

  state.listeningUnits.forEach((l) => {
    state.listeningMap[l.lab_id] = l;
    l.dictations.forEach((d) => {
      state.listeningQMap[d.id] = { kind: "dictation", ...d, lab_id: l.lab_id, lab_title: l.title, accent: l.accent };
    });
    l.part2_drills.forEach((p) => {
      state.listeningQMap[p.id] = { kind: "part2", ...p, lab_id: l.lab_id, lab_title: l.title, accent: l.accent };
    });
  });
}

async function saveProgress(silent = false) {
  if (isCloudStaticMode) {
    const todayStr = new Date().toISOString().slice(0, 10);
    if (state.progress.last_study_date !== todayStr) {
      state.progress.streak_days = (state.progress.streak_days || 0) + 1;
      state.progress.last_study_date = todayStr;
    }
    try {
      localStorage.setItem(LOCAL_STORAGE_KEY, JSON.stringify(state.progress));
    } catch (_) {}
    updateStatsAndBadges();
    if (!silent) showToast("✓ 進度已儲存至目前裝置瀏覽器");
    return;
  }

  try {
    const res = await fetch("/api/progress", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(state.progress),
    });
    const data = await res.json();
    if (data.ok && data.progress) {
      state.progress = data.progress;
    }
    updateStatsAndBadges();
    if (!silent) showToast("✓ 學習進度已同步儲存");
  } catch (e) {
    console.error("儲存失敗:", e);
  }
}

function syncUnitsWithDay(dayNum) {
  const dayObj = state.curriculum.days.find((d) => d.day === dayNum);
  if (!dayObj) return;
  if (dayObj.vocab_unit_id) state.currentVocabUnitId = dayObj.vocab_unit_id;
  else if (dayObj.review_vocab_ids && dayObj.review_vocab_ids.length) {
    state.currentVocabUnitId = dayObj.review_vocab_ids[0];
  }
  if (dayObj.grammar_unit_id) state.currentGrammarUnitId = dayObj.grammar_unit_id;
  if (dayObj.listening_lab_id) state.currentListeningLabId = dayObj.listening_lab_id;
}

// ==================== 多國口音語音引擎 ====================
let cachedVoices = [];
if ("speechSynthesis" in window) {
  const loadV = () => { cachedVoices = window.speechSynthesis.getVoices(); };
  loadV();
  window.speechSynthesis.onvoiceschanged = loadV;
}

function speakText(text, overrideAccent = null, onEnd = null) {
  if (!("speechSynthesis" in window)) {
    showToast("您的瀏覽器不支援語音合成功能");
    return;
  }
  window.speechSynthesis.cancel();
  const clean = text.replace(/_______/g, "blank").replace(/\[.*?\]/g, "");
  const utter = new SpeechSynthesisUtterance(clean);
  const targetLang = overrideAccent || document.getElementById("accent-select").value || "en-US";
  const rate = parseFloat(document.getElementById("rate-select").value || "1.0");

  utter.lang = targetLang;
  utter.rate = rate;

  if (!cachedVoices.length) cachedVoices = window.speechSynthesis.getVoices();
  let match = cachedVoices.find((v) => v.lang.toLowerCase() === targetLang.toLowerCase());
  if (!match) {
    const prefix = targetLang.split("-")[1]?.toLowerCase();
    match = cachedVoices.find((v) => v.lang.toLowerCase().includes(prefix));
  }
  if (!match) {
    match = cachedVoices.find((v) => v.lang.toLowerCase().startsWith("en"));
  }
  if (match) utter.voice = match;
  if (onEnd) utter.onend = onEnd;

  window.speechSynthesis.speak(utter);
}

function playPart2Sequence(drill, accent = null) {
  if (!("speechSynthesis" in window)) return;
  window.speechSynthesis.cancel();

  const segments = [
    drill.question_en,
    `A. ${drill.options_en[0]}`,
    `B. ${drill.options_en[1]}`,
    `C. ${drill.options_en[2]}`,
  ];

  let idx = 0;
  function nextSeg() {
    if (idx >= segments.length) return;
    const txt = segments[idx++];
    speakText(txt, accent, () => {
      setTimeout(nextSeg, 550);
    });
  }
  nextSeg();
}

// ==================== 全域事件與導覽 ====================
function populateSelectors() {
  const vSel = document.getElementById("vocab-unit-select");
  vSel.innerHTML = state.vocabUnits
    .map((u) => `<option value="${u.unit_id}">Unit ${u.unit_num}｜${u.title_zh} (${u.words.length}詞)</option>`)
    .join("");
  vSel.value = state.currentVocabUnitId;

  const gSel = document.getElementById("grammar-unit-select");
  gSel.innerHTML = state.grammarUnits
    .map((g, i) => {
      const done = state.progress.grammar_completed.includes(g.unit_id) ? "✓ " : "";
      return `<option value="${g.unit_id}">${done}G${String(i + 1).padStart(2, "0")} [P${g.phase}] ${g.title}</option>`;
    })
    .join("");
  gSel.value = state.currentGrammarUnitId;

  const lSel = document.getElementById("listening-unit-select");
  lSel.innerHTML = state.listeningUnits
    .map((l, i) => {
      const done = state.progress.listening_completed.includes(l.lab_id) ? "✓ " : "";
      return `<option value="${l.lab_id}">${done}L${String(i + 1).padStart(2, "0")} [${l.accent_label}] ${l.title}</option>`;
    })
    .join("");
  lSel.value = state.currentListeningLabId;
}

function switchTab(tabName) {
  state.activeTab = tabName;
  stopGrammarTimer();

  document.querySelectorAll(".nav-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.tab === tabName);
  });
  document.querySelectorAll(".tab-panel").forEach((p) => {
    p.classList.toggle("active", p.id === `tab-${tabName}`);
  });

  if (tabName === "dashboard") renderDashboard();
  if (tabName === "vocab") renderVocabTab();
  if (tabName === "grammar") renderGrammarTab();
  if (tabName === "listening") renderListeningTab();
  if (tabName === "weakness") renderWeaknessTab();
}

function bindGlobalEvents() {
  document.querySelectorAll(".nav-btn").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  document.getElementById("test-voice-btn").addEventListener("click", () => {
    speakText("Welcome to your ninety-day TOEIC preparation program. Let's aim for the gold certificate!");
  });

  document.getElementById("stat-weak-card").addEventListener("click", () => {
    switchTab("weakness");
  });

  // Phase filter pills
  document.getElementById("phase-filters").addEventListener("click", (e) => {
    const btn = e.target.closest(".pill");
    if (!btn) return;
    state.phaseFilter = btn.dataset.phase;
    document.querySelectorAll("#phase-filters .pill").forEach((p) => p.classList.toggle("active", p === btn));
    renderDaysGrid();
  });

  // Vocab controls
  document.getElementById("vocab-unit-select").addEventListener("change", (e) => {
    state.currentVocabUnitId = e.target.value;
    state.vocabSearchQuery = "";
    document.getElementById("vocab-search-input").value = "";
    state.fcIndex = 0;
    state.fcFlipped = false;
    if (state.vocabMode === "quiz") buildVocabQuiz();
    renderVocabTab();
  });

  document.getElementById("vocab-search-input").addEventListener("input", (e) => {
    state.vocabSearchQuery = e.target.value.trim();
    state.fcIndex = 0;
    state.fcFlipped = false;
    renderVocabTab();
  });

  document.getElementById("vocab-mode-switch").addEventListener("click", (e) => {
    const btn = e.target.closest(".seg-btn");
    if (!btn) return;
    state.vocabMode = btn.dataset.vmode;
    document.querySelectorAll("#vocab-mode-switch .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
    if (state.vocabMode === "quiz") buildVocabQuiz();
    renderVocabTab();
  });

  // Grammar controls
  document.getElementById("grammar-unit-select").addEventListener("change", (e) => {
    state.currentGrammarUnitId = e.target.value;
    stopGrammarTimer();
    renderGrammarTab();
  });

  document.getElementById("btn-start-timer").addEventListener("click", () => {
    if (state.timerActive) {
      stopGrammarTimer();
      renderGrammarTab();
    } else {
      startGrammarTimer();
    }
  });

  document.getElementById("btn-toggle-grammar-done").addEventListener("click", () => {
    const gid = state.currentGrammarUnitId;
    const arr = state.progress.grammar_completed;
    const idx = arr.indexOf(gid);
    if (idx >= 0) arr.splice(idx, 1);
    else arr.push(gid);
    populateSelectors();
    renderGrammarTab();
    saveProgress();
  });

  // Listening controls
  document.getElementById("listening-unit-select").addEventListener("change", (e) => {
    state.currentListeningLabId = e.target.value;
    state.passageScriptVisible = false;
    renderListeningTab();
  });

  document.getElementById("btn-use-lab-accent").addEventListener("click", () => {
    const lab = state.listeningMap[state.currentListeningLabId];
    if (lab) {
      document.getElementById("accent-select").value = lab.accent;
      showToast(`🎙️ 已切換為 ${lab.accent_label}`);
      speakText(`Accent switched to ${lab.accent_label.split(" ")[0]}.`);
    }
  });

  document.getElementById("btn-toggle-listening-done").addEventListener("click", () => {
    const lid = state.currentListeningLabId;
    const arr = state.progress.listening_completed;
    const idx = arr.indexOf(lid);
    if (idx >= 0) arr.splice(idx, 1);
    else arr.push(lid);
    populateSelectors();
    renderListeningTab();
    saveProgress();
  });

  // Weakness subtabs
  document.getElementById("weak-subtabs").addEventListener("click", (e) => {
    const btn = e.target.closest(".seg-btn");
    if (!btn) return;
    state.weakSubtab = btn.dataset.wtab;
    document.querySelectorAll("#weak-subtabs .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
    renderWeaknessTab();
  });

  // Keyboard shortcuts for flashcards
  document.addEventListener("keydown", (e) => {
    if (state.activeTab !== "vocab" || state.vocabMode !== "flashcard") return;
    if (["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)) return;

    const list = getActiveWordList();
    if (!list.length) return;
    const currWord = list[state.fcIndex];

    if (e.code === "Space") {
      e.preventDefault();
      state.fcFlipped = !state.fcFlipped;
      renderVocabTab();
    } else if (e.code === "ArrowRight") {
      e.preventDefault();
      state.fcIndex = (state.fcIndex + 1) % list.length;
      state.fcFlipped = false;
      renderVocabTab();
    } else if (e.code === "ArrowLeft") {
      e.preventDefault();
      state.fcIndex = (state.fcIndex - 1 + list.length) % list.length;
      state.fcFlipped = false;
      renderVocabTab();
    } else if (e.key === "s" || e.key === "S") {
      speakText(currWord.word);
    } else if (e.key === "1") {
      markWordStatus(currWord.id, "learning", true);
    } else if (e.key === "2") {
      markWordStatus(currWord.id, "mastered", true);
    }
  });
}

// ==================== 統計與整體渲染 ====================
function renderAll() {
  updateStatsAndBadges();
  renderDashboard();
}

function getWeakWords() {
  return Object.entries(state.progress.word_status)
    .filter(([, st]) => st === "learning" || st === "starred")
    .map(([wid]) => state.wordById[wid])
    .filter(Boolean);
}

function updateStatsAndBadges() {
  const dayObj = state.curriculum.days.find((d) => d.day === state.selectedDay) || state.curriculum.days[0];
  document.getElementById("header-day-badge").textContent = `Day ${String(dayObj.day).padStart(2, "0")} (第 ${dayObj.week} 週)`;
  document.getElementById("header-phase-text").textContent = dayObj.phase_name;

  const masteredCnt = Object.values(state.progress.word_status).filter((s) => s === "mastered").length;
  const gDone = state.progress.grammar_completed.length;
  const lDone = state.progress.listening_completed.length;
  const weakWordsCnt = getWeakWords().length;
  const gWrongCnt = state.progress.grammar_wrong_questions.length;
  const lWrongCnt = state.progress.listening_wrong_questions.length;
  const totalWeak = weakWordsCnt + gWrongCnt + lWrongCnt;

  // Sidebar pills
  document.getElementById("nav-vocab-count").textContent = `${masteredCnt}/1320`;
  document.getElementById("nav-grammar-count").textContent = `${gDone}/36`;
  document.getElementById("nav-listening-count").textContent = `${lDone}/24`;
  document.getElementById("nav-weak-count").textContent = totalWeak;

  // Dashboard stats
  document.getElementById("stat-streak").textContent = `${state.progress.streak_days || 0} 天`;
  document.getElementById("stat-completed-days").textContent = `已完成 ${state.progress.completed_days.length} / 90 天課表`;
  document.getElementById("stat-vocab-mastered").textContent = masteredCnt;
  const glPct = Math.round(((gDone + lDone) / 60) * 100);
  document.getElementById("stat-gl-progress").textContent = `${glPct}%`;
  document.getElementById("stat-gl-detail").textContent = `文法 ${gDone}/36 ｜ 聽力 ${lDone}/24`;
  document.getElementById("stat-weak-total").textContent = totalWeak;
  document.getElementById("stat-weak-detail").textContent = `單字 ${weakWordsCnt} · 文法 ${gWrongCnt} · 聽力 ${lWrongCnt} (點擊練習 →)`;

  // Weakness subtab counts
  document.getElementById("wtab-words-cnt").textContent = weakWordsCnt;
  document.getElementById("wtab-grammar-cnt").textContent = gWrongCnt;
  document.getElementById("wtab-listening-cnt").textContent = lWrongCnt;
}

// ==================== TAB 1: 90天學習總覽 ====================
function renderDashboard() {
  const dayObj = state.curriculum.days.find((d) => d.day === state.selectedDay) || state.curriculum.days[0];
  const isDone = state.progress.completed_days.includes(dayObj.day);
  const hero = document.getElementById("today-mission-card");

  let actionButtons = "";
  if (dayObj.vocab_unit_id) {
    actionButtons += `<button class="hero-btn" onclick="openDayVocab('${dayObj.vocab_unit_id}')">🃏 背誦今日 20 單字</button>`;
  }
  if (dayObj.grammar_unit_id) {
    actionButtons += `<button class="hero-btn secondary" onclick="openDayGrammar('${dayObj.grammar_unit_id}')">⚡ 進入今日文法秒殺</button>`;
  }
  if (dayObj.listening_lab_id) {
    actionButtons += `<button class="hero-btn secondary" onclick="openDayListening('${dayObj.listening_lab_id}')">🎧 進入今日聽力盲聽室</button>`;
  }
  if (dayObj.type === "weekly_review") {
    actionButtons += `<button class="hero-btn" onclick="openWeeklyMock(${dayObj.week})">🏆 開始第 ${dayObj.week} 週三合一週考</button>`;
  }
  if (dayObj.type === "buffer_day") {
    actionButtons += `<button class="hero-btn" onclick="switchTab('weakness')">📓 前往錯題本掃除弱點</button>`;
  }

  actionButtons += `<button class="hero-btn ${isDone ? "done" : "secondary"}" onclick="toggleDayComplete(${dayObj.day})">
    ${isDone ? "✓ 今日已打卡完成 (點擊可取消)" : "✅ 完成今日課表打卡"}
  </button>`;

  hero.innerHTML = `
    <div>
      <div class="hero-badge-row">
        <span class="hero-chip">${dayObj.phase_name}</span>
        <span class="hero-chip">${dayObj.type_label}</span>
        <span class="hero-chip">⏱️ 預計 ${dayObj.estimated_minutes} 分鐘</span>
      </div>
      <div class="hero-title">${dayObj.title}</div>
      <div class="hero-summary">${dayObj.summary}</div>
      <div class="hero-actions">${actionButtons}</div>
    </div>
  `;

  renderDaysGrid();
}

function renderDaysGrid() {
  const grid = document.getElementById("days-grid");
  const days = state.curriculum.days.filter((d) =>
    state.phaseFilter === "all" ? true : String(d.phase) === String(state.phaseFilter)
  );

  grid.innerHTML = days
    .map((d) => {
      const isDone = state.progress.completed_days.includes(d.day);
      const isCurr = d.day === state.selectedDay;
      return `
        <div class="day-card ${isCurr ? "current" : ""} ${isDone ? "completed" : ""}" onclick="selectDayCard(${d.day})">
          <div class="day-top">
            <span class="day-num">Day ${String(d.day).padStart(2, "0")} ${isDone ? "✅" : ""}</span>
            <span class="type-badge type-${d.type}">${d.type_label}</span>
          </div>
          <div class="day-title">${d.title.split("｜")[1] || d.title}</div>
          <div class="day-desc">${d.summary}</div>
        </div>
      `;
    })
    .join("");
}

window.selectDayCard = function (dayNum) {
  state.selectedDay = dayNum;
  state.progress.current_day = dayNum;
  syncUnitsWithDay(dayNum);
  populateSelectors();
  updateStatsAndBadges();
  renderDashboard();
  saveProgress(true);
  window.scrollTo({ top: 0, behavior: "smooth" });
};

window.toggleDayComplete = function (dayNum) {
  const arr = state.progress.completed_days;
  const idx = arr.indexOf(dayNum);
  if (idx >= 0) {
    arr.splice(idx, 1);
  } else {
    arr.push(dayNum);
    if (dayNum < 90) {
      state.selectedDay = dayNum + 1;
      state.progress.current_day = dayNum + 1;
      syncUnitsWithDay(state.selectedDay);
      populateSelectors();
    }
  }
  renderDashboard();
  saveProgress();
};

window.openDayVocab = function (vid) {
  state.currentVocabUnitId = vid;
  state.fcIndex = 0;
  state.fcFlipped = false;
  document.getElementById("vocab-unit-select").value = vid;
  switchTab("vocab");
};

window.openDayGrammar = function (gid) {
  state.currentGrammarUnitId = gid;
  document.getElementById("grammar-unit-select").value = gid;
  switchTab("grammar");
};

window.openDayListening = function (lid) {
  state.currentListeningLabId = lid;
  document.getElementById("listening-unit-select").value = lid;
  switchTab("listening");
};

window.openWeeklyMock = function (weekNum) {
  state.weakSubtab = "mock";
  state.mockScope = `week_${weekNum}`;
  document.querySelectorAll("#weak-subtabs .seg-btn").forEach((b) =>
    b.classList.toggle("active", b.dataset.wtab === "mock")
  );
  generateMockExam(state.mockScope);
  switchTab("weakness");
};

// ==================== TAB 2: 單字與慣用語館 ====================
function getActiveWordList() {
  if (state.vocabSearchQuery) {
    const q = state.vocabSearchQuery.toLowerCase();
    return Object.values(state.wordById)
      .filter((w) => w.word.toLowerCase().includes(q) || w.meaning_zh.includes(q))
      .slice(0, 80);
  }
  const unit = state.vocabMap[state.currentVocabUnitId];
  return unit ? unit.words : [];
}

function renderVocabTab() {
  const container = document.getElementById("vocab-view-container");
  const list = getActiveWordList();

  if (!list.length) {
    container.innerHTML = `<div class="content-card"><p>找不到符合「${escapeHtml(state.vocabSearchQuery)}」的單字。</p></div>`;
    return;
  }

  if (state.vocabMode === "flashcard") {
    if (state.fcIndex >= list.length) state.fcIndex = 0;
    const w = list[state.fcIndex];
    const st = state.progress.word_status[w.id] || "unseen";
    const stars = "★".repeat(w.star_rating || 4);

    container.innerHTML = `
      <div class="flashcard-stage">
        <div class="fc-progress-bar">
          <span>${state.vocabSearchQuery ? `搜尋結果 (${list.length}筆)` : state.vocabMap[state.currentVocabUnitId].title_zh}</span>
          <span>第 ${state.fcIndex + 1} / ${list.length} 字 ｜ 狀態：${formatWordStatus(st)}</span>
        </div>

        <div class="flashcard-box" id="fc-box-card">
          <div class="fc-top-badges">
            <span class="type-badge type-vocab_grammar">${w.level} · ${w.score_range} 分 ｜ ${stars}</span>
            <button class="btn btn-sm btn-outline" id="fc-speak-word-btn">🔊 發音 (S)</button>
          </div>

          <div class="fc-word-main">
            <h2>${escapeHtml(w.word)}</h2>
            <span class="fc-pos">${escapeHtml(w.pos)}</span>
          </div>

          ${
            !state.fcFlipped
              ? `<div class="fc-flip-hint">👆 點擊卡片或按 <kbd>空白鍵</kbd> 翻開中文釋義、詞性家族與商務例句</div>`
              : `
            <div class="fc-back-details">
              <div class="fc-meaning">${escapeHtml(w.meaning_zh)}</div>
              ${
                w.word_forms && w.word_forms.length
                  ? `<div class="fc-forms">🔄 詞形變化家族：${escapeHtml(w.word_forms.join(" ｜ "))}</div>`
                  : ""
              }
              <div class="fc-example-box">
                <div class="fc-example-en">
                  <span>1. ${escapeHtml(w.example_en)}</span>
                  <button class="btn btn-sm btn-outline" id="fc-speak-ex1">🔊</button>
                </div>
                <div class="fc-example-zh">${escapeHtml(w.example_zh)}</div>
              </div>
              ${
                w.example2_en
                  ? `
              <div class="fc-example-box">
                <div class="fc-example-en">
                  <span>2. ${escapeHtml(w.example2_en)}</span>
                  <button class="btn btn-sm btn-outline" id="fc-speak-ex2">🔊</button>
                </div>
                <div class="fc-example-zh">${escapeHtml(w.example2_zh)}</div>
              </div>`
                  : ""
              }
              ${
                w.exam_tip
                  ? `<div class="fc-tip-box">💡 <strong>多益考點秘笈：</strong>${escapeHtml(w.exam_tip)}</div>`
                  : ""
              }
            </div>
          `
          }
        </div>

        <div class="fc-controls">
          <button class="btn btn-outline" id="fc-prev-btn">← 上一字</button>
          <button class="btn btn-gold" id="fc-mark-learn">🔥 還不熟・加入複習 (1)</button>
          <button class="btn btn-success" id="fc-mark-master">✅ 已熟記 (2)</button>
          <button class="btn btn-outline" id="fc-next-btn">下一字 →</button>
        </div>
        <div class="shortcut-bar">
          鍵盤快捷鍵：<kbd>Space</kbd> 翻面 ｜ <kbd>←</kbd><kbd>→</kbd> 切換單字 ｜ <kbd>S</kbd> 朗讀單字 ｜ <kbd>1</kbd> 加入待複習 ｜ <kbd>2</kbd> 標記已熟記
        </div>
      </div>
    `;

    document.getElementById("fc-box-card").addEventListener("click", (e) => {
      if (e.target.closest("button")) return;
      state.fcFlipped = !state.fcFlipped;
      renderVocabTab();
    });
    document.getElementById("fc-speak-word-btn").addEventListener("click", () => speakText(w.word));
    document.getElementById("fc-prev-btn").addEventListener("click", () => {
      state.fcIndex = (state.fcIndex - 1 + list.length) % list.length;
      state.fcFlipped = false;
      renderVocabTab();
    });
    document.getElementById("fc-next-btn").addEventListener("click", () => {
      state.fcIndex = (state.fcIndex + 1) % list.length;
      state.fcFlipped = false;
      renderVocabTab();
    });
    document.getElementById("fc-mark-learn").addEventListener("click", () => markWordStatus(w.id, "learning", true));
    document.getElementById("fc-mark-master").addEventListener("click", () => markWordStatus(w.id, "mastered", true));
    if (state.fcFlipped) {
      document.getElementById("fc-speak-ex1")?.addEventListener("click", () => speakText(w.example_en));
      document.getElementById("fc-speak-ex2")?.addEventListener("click", () => speakText(w.example2_en));
    }
  } else if (state.vocabMode === "list") {
    container.innerHTML = `
      <div style="margin-bottom:12px; display:flex; gap:8px; align-items:center;">
        <span style="font-size:13px; font-weight:700;">遮罩自測模式 (滑鼠移過即可透視)：</span>
        <button class="btn btn-sm ${state.listMaskMode === "none" ? "btn-primary" : "btn-outline"}" onclick="setListMask('none')">全部顯示</button>
        <button class="btn btn-sm ${state.listMaskMode === "zh" ? "btn-primary" : "btn-outline"}" onclick="setListMask('zh')">🙈 遮住中文考字義</button>
        <button class="btn btn-sm ${state.listMaskMode === "en" ? "btn-primary" : "btn-outline"}" onclick="setListMask('en')">🙈 遮住英文練回憶</button>
      </div>
      <div class="vocab-list-card">
        ${list
          .map((w) => {
            const st = state.progress.word_status[w.id] || "unseen";
            return `
            <div class="vocab-row">
              <div>
                <strong class="${state.listMaskMode === "en" ? "masked-blur" : ""}" style="font-size:16px;">${escapeHtml(w.word)}</strong>
                <button class="btn btn-sm btn-outline" style="margin-left:6px; padding:2px 7px;" onclick="speakWordById('${w.id}')">🔊</button>
              </div>
              <div><span class="type-badge type-vocab_grammar">${escapeHtml(w.pos)}</span></div>
              <div class="${state.listMaskMode === "zh" ? "masked-blur" : ""}">
                <div style="font-weight:700;">${escapeHtml(w.meaning_zh)}</div>
                <div style="font-size:12.5px; color:#64748b;">${escapeHtml(w.example_en)}</div>
              </div>
              <div style="display:flex; gap:6px; justify-content:flex-end;">
                <button class="btn btn-sm ${st === "learning" ? "btn-gold" : "btn-outline"}" onclick="markWordStatus('${w.id}','learning',false)">🔥</button>
                <button class="btn btn-sm ${st === "mastered" ? "btn-success" : "btn-outline"}" onclick="markWordStatus('${w.id}','mastered',false)">✅</button>
              </div>
            </div>
          `;
          })
          .join("")}
      </div>
    `;
  } else if (state.vocabMode === "quiz") {
    renderVocabQuizView(container);
  }
}

window.setListMask = function (mode) {
  state.listMaskMode = mode;
  renderVocabTab();
};

window.speakWordById = function (wid) {
  const w = state.wordById[wid];
  if (w) speakText(w.word);
};

window.markWordStatus = function (wid, status, advanceCard) {
  state.progress.word_status[wid] = status;
  if (advanceCard) {
    const list = getActiveWordList();
    if (list.length) {
      state.fcIndex = (state.fcIndex + 1) % list.length;
      state.fcFlipped = false;
    }
  }
  renderVocabTab();
  saveProgress(true);
};

function formatWordStatus(st) {
  if (st === "mastered") return "✅ 已熟記";
  if (st === "learning" || st === "starred") return "🔥 待複習";
  return "⚪ 未標記";
}

function maskWordInSentence(sentence, word) {
  const base = word.trim();
  const escaped = base.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const regex = new RegExp(`\\b${escaped}\\w*`, "i");
  if (regex.test(sentence)) {
    return sentence.replace(regex, "_______");
  }
  return `${sentence} (請選出對應字義的單字)`;
}

function buildVocabQuiz() {
  const unit = state.vocabMap[state.currentVocabUnitId];
  if (!unit) return;
  const pool = [...unit.words];
  shuffleArray(pool);
  const picked = pool.slice(0, Math.min(10, pool.length));

  state.vocabQuizAnswers = {};
  state.vocabQuizItems = picked.map((target, i) => {
    const distractors = unit.words.filter((x) => x.id !== target.id);
    shuffleArray(distractors);
    const opts = [target, ...distractors.slice(0, 3)];
    shuffleArray(opts);
    return {
      qid: `vq_${i}`,
      wordObj: target,
      stem: maskWordInSentence(target.example_en || target.meaning_zh, target.word),
      zh_hint: target.example_zh || target.meaning_zh,
      options: opts.map((o) => o.word),
      answer: opts.findIndex((o) => o.id === target.id),
    };
  });
}

function renderVocabQuizView(container) {
  if (!state.vocabQuizItems.length) buildVocabQuiz();

  const answeredCnt = Object.keys(state.vocabQuizAnswers).length;
  const correctCnt = state.vocabQuizItems.filter((q) => state.vocabQuizAnswers[q.qid] === q.answer).length;

  container.innerHTML = `
    <div class="content-card" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
      <div>
        <h3>✍️ 本單元商務例句填空測驗 (共 ${state.vocabQuizItems.length} 題)</h3>
        <p style="font-size:13px; color:#64748b;">答錯的單字將自動收錄至「🔥 待複習單字卡」！目前已答 ${answeredCnt} 題，答對 ${correctCnt} 題。</p>
      </div>
      <button class="btn btn-primary" onclick="rebuildAndRenderVocabQuiz()">🔄 重新隨機出題</button>
    </div>
    ${state.vocabQuizItems
      .map((q, idx) => {
        const chosen = state.vocabQuizAnswers[q.qid];
        const isAnswered = chosen !== undefined;
        return `
          <div class="question-card">
            <div class="q-stem">${idx + 1}. ${escapeHtml(q.stem)}</div>
            <div class="options-list">
              ${q.options
                .map((opt, oi) => {
                  let cls = "";
                  if (isAnswered) {
                    if (oi === q.answer) cls = "correct";
                    else if (oi === chosen) cls = "wrong";
                  }
                  return `<button class="opt-btn ${cls}" ${isAnswered ? "disabled" : ""} onclick="answerVocabQuiz('${q.qid}', ${oi})">(${String.fromCharCode(65 + oi)}) ${escapeHtml(opt)}</button>`;
                })
                .join("")}
            </div>
            ${
              isAnswered
                ? `<div class="explanation-box">
                    <strong>正解：${escapeHtml(q.wordObj.word)} (${escapeHtml(q.wordObj.pos)} ${escapeHtml(q.wordObj.meaning_zh)})</strong><br/>
                    中文句意：${escapeHtml(q.zh_hint)}
                  </div>`
                : ""
            }
          </div>
        `;
      })
      .join("")}
  `;
}

window.rebuildAndRenderVocabQuiz = function () {
  buildVocabQuiz();
  renderVocabTab();
};

window.answerVocabQuiz = function (qid, optIdx) {
  state.vocabQuizAnswers[qid] = optIdx;
  const item = state.vocabQuizItems.find((x) => x.qid === qid);
  if (item) {
    if (optIdx !== item.answer) {
      state.progress.word_status[item.wordObj.id] = "learning";
      showToast(`已將「${item.wordObj.word}」加入待複習單字本`);
    }
    saveProgress(true);
  }
  renderVocabTab();
};

// ==================== TAB 3: 文法秒殺教室 ====================
function startGrammarTimer() {
  stopGrammarTimer();
  state.timerActive = true;
  state.timerSeconds = 20;
  document.getElementById("btn-start-timer").textContent = "⏹️ 停止 20 秒倒數";
  renderGrammarTab();

  state.timerInterval = setInterval(() => {
    state.timerSeconds -= 1;
    const bar = document.getElementById("grammar-timer-fill");
    const txt = document.getElementById("grammar-timer-text");
    if (bar && txt) {
      const pct = Math.max(0, (state.timerSeconds / 20) * 100);
      bar.style.width = `${pct}%`;
      bar.style.background = state.timerSeconds <= 5 ? "#dc2626" : "#2563eb";
      txt.textContent = state.timerSeconds > 0 ? `⏱️ Part 5 秒殺倒數：剩餘 ${state.timerSeconds} 秒` : "⏰ 20 秒時間到！考場上這題該出手囉！";
    }
    if (state.timerSeconds <= 0) {
      clearInterval(state.timerInterval);
      state.timerInterval = null;
    }
  }, 1000);
}

function stopGrammarTimer() {
  if (state.timerInterval) {
    clearInterval(state.timerInterval);
    state.timerInterval = null;
  }
  state.timerActive = false;
  const btn = document.getElementById("btn-start-timer");
  if (btn) btn.textContent = "⏱️ 開啟每題 20 秒實戰倒數";
}

function renderGrammarTab() {
  const unit = state.grammarMap[state.currentGrammarUnitId];
  if (!unit) return;

  const isDone = state.progress.grammar_completed.includes(unit.unit_id);
  const doneBtn = document.getElementById("btn-toggle-grammar-done");
  doneBtn.textContent = isDone ? "✓ 已掌握本單元 (點擊取消)" : "✓ 標記本單元已掌握";
  doneBtn.className = isDone ? "btn btn-outline" : "btn btn-success";

  const container = document.getElementById("grammar-view-container");
  container.innerHTML = `
    <div class="content-card">
      <div style="display:flex; gap:10px; align-items:center; margin-bottom:8px;">
        <span class="type-badge type-vocab_grammar">第 ${unit.phase} 階段 · ${escapeHtml(unit.category)}</span>
        ${isDone ? `<span class="type-badge type-buffer_day">✅ 已掌握</span>` : ""}
      </div>
      <h2 style="font-size:22px; margin-bottom:10px;">${escapeHtml(unit.title)}</h2>

      <div class="shortcut-banner">
        <strong>⚡ 20 秒考場秒殺口訣</strong>
        <div>${escapeHtml(unit.shortcut_rule)}</div>
      </div>

      <h3 style="font-size:15px; margin:16px 0 8px;">📌 核心文法公式與必背搭配：</h3>
      <ul class="key-points-list">
        ${unit.key_points.map((kp) => `<li>${escapeHtml(kp)}</li>`).join("")}
      </ul>

      <div class="trap-banner">
        <strong>⚠️ ${escapeHtml(unit.common_traps)}</strong>
      </div>
    </div>

    ${
      state.timerActive
        ? `
      <div class="content-card" style="padding:14px 20px;">
        <div style="display:flex; justify-content:space-between; margin-bottom:6px; font-weight:700; font-size:14px;">
          <span id="grammar-timer-text">⏱️ Part 5 秒殺倒數：剩餘 ${state.timerSeconds} 秒</span>
          <button class="btn btn-sm btn-outline" onclick="reset20sTimer()">🔄 重設 20 秒</button>
        </div>
        <div class="timer-bar-wrap">
          <div class="timer-bar-fill" id="grammar-timer-fill" style="width:${(state.timerSeconds / 20) * 100}%"></div>
        </div>
      </div>
    `
        : ""
    }

    <h3 style="margin-bottom:12px;">✍️ Part 5 / 6 實戰演練 (答錯自動收錄進文法錯題本)</h3>
    ${unit.questions
      .map((q, i) => {
        const chosen = state.grammarAnswers[q.id];
        const isAnswered = chosen !== undefined;
        return `
          <div class="question-card">
            <div class="q-stem">Q${i + 1}. ${escapeHtml(q.stem)}</div>
            <div class="options-list">
              ${q.options
                .map((opt, oi) => {
                  let cls = "";
                  if (isAnswered) {
                    if (oi === q.answer) cls = "correct";
                    else if (oi === chosen) cls = "wrong";
                  }
                  return `<button class="opt-btn ${cls}" ${isAnswered ? "disabled" : ""} onclick="answerGrammarQ('${q.id}', ${oi})">(${String.fromCharCode(65 + oi)}) ${escapeHtml(opt)}</button>`;
                })
                .join("")}
            </div>
            ${
              isAnswered
                ? `<div class="explanation-box">
                    <strong>${chosen === q.answer ? "🎉 答對秒殺！" : "❌ 答錯了，已加入文法錯題本！"}</strong><br/>
                    詳解：${escapeHtml(q.explanation)}
                  </div>`
                : ""
            }
          </div>
        `;
      })
      .join("")}
  `;
}

window.reset20sTimer = function () {
  startGrammarTimer();
};

window.answerGrammarQ = function (qid, optIdx) {
  state.grammarAnswers[qid] = optIdx;
  const q = state.grammarQMap[qid];
  if (q && optIdx !== q.answer) {
    if (!state.progress.grammar_wrong_questions.includes(qid)) {
      state.progress.grammar_wrong_questions.push(qid);
    }
    saveProgress(true);
  }
  if (state.timerActive) {
    state.timerSeconds = 20;
  }
  renderGrammarTab();
};

// ==================== TAB 4: 多國口音聽力室 ====================
function renderListeningTab() {
  const lab = state.listeningMap[state.currentListeningLabId];
  if (!lab) return;

  const isDone = state.progress.listening_completed.includes(lab.lab_id);
  const doneBtn = document.getElementById("btn-toggle-listening-done");
  doneBtn.textContent = isDone ? "✓ 已完成本組聽力 (點擊取消)" : "✓ 標記本組聽力已完成";
  doneBtn.className = isDone ? "btn btn-outline" : "btn btn-success";

  const container = document.getElementById("listening-view-container");

  container.innerHTML = `
    <div class="content-card">
      <div style="display:flex; gap:10px; align-items:center; margin-bottom:8px;">
        <span class="type-badge type-vocab_listening">第 ${lab.phase} 階段 · 推薦口音：${escapeHtml(lab.accent_label)}</span>
        ${isDone ? `<span class="type-badge type-buffer_day">✅ 已完成</span>` : ""}
      </div>
      <h2 style="font-size:22px; margin-bottom:10px;">${escapeHtml(lab.title)}</h2>
      <div class="shortcut-banner">
        <strong>🎧 新制多益聽力破題心法</strong>
        <div>${escapeHtml(lab.listening_tip)}</div>
      </div>
    </div>

    <!-- 第一關：商務關鍵句盲聽克漏字 -->
    <h3 style="margin-bottom:12px;">第一關：商務連音與近音字盲聽克漏字</h3>
    ${lab.dictations
      .map((d, i) => {
        const chosen = state.listeningAnswers[d.id];
        const isAnswered = chosen !== undefined;
        return `
          <div class="question-card">
            <div class="blind-audio-box">
              <span>🔊 <strong>聽寫訓練 ${i + 1}</strong>：點擊播放整句語音，選出空格中聽到的關鍵字</span>
              <button class="btn btn-sm btn-primary" onclick="playDictation('${d.id}')">▶️ 播放語音 (${lab.accent.split("-")[1]})</button>
            </div>
            <div class="q-stem">${escapeHtml(d.masked_en)}</div>
            <div class="options-list">
              ${d.choices
                .map((c, ci) => {
                  let cls = "";
                  if (isAnswered) {
                    if (c === d.answer) cls = "correct";
                    else if (ci === chosen) cls = "wrong";
                  }
                  return `<button class="opt-btn ${cls}" ${isAnswered ? "disabled" : ""} onclick="answerListeningDict('${d.id}', ${ci})">(${String.fromCharCode(65 + ci)}) ${escapeHtml(c)}</button>`;
                })
                .join("")}
            </div>
            ${
              isAnswered
                ? `<div class="explanation-box">
                    <strong>完整原句：</strong>${escapeHtml(d.full_en)}<br/>
                    <strong>中文翻譯：</strong>${escapeHtml(d.zh)}
                  </div>`
                : ""
            }
          </div>
        `;
      })
      .join("")}

    <!-- 第二關：Part 2 純語音盲聽應答模擬 -->
    <h3 style="margin:24px 0 12px;">第二關：Part 2 考場純語音盲聽模擬 (作答後解鎖逐字稿與陷阱解析)</h3>
    ${lab.part2_drills
      .map((p, i) => {
        const chosen = state.listeningAnswers[p.id];
        const isAnswered = chosen !== undefined;
        return `
          <div class="question-card">
            <div class="blind-audio-box">
              <div>
                <strong>🔒 Part 2 實戰盲聽 Q${i + 1}</strong>
                <div style="font-size:12px; color:#94a3b8;">如同真實考場，作答前隱藏題幹與選項文字！</div>
              </div>
              <div style="display:flex; gap:8px;">
                <button class="btn btn-sm btn-primary" onclick="playPart2ById('${p.id}')">▶️ 連續播放整題 (Q + A/B/C)</button>
                <button class="btn btn-sm btn-outline" style="background:transparent; color:#fff; border-color:#475569;" onclick="playPart2StemOnly('${p.id}')">🔁 只重聽題幹</button>
              </div>
            </div>

            <div class="options-list">
              ${[0, 1, 2]
                .map((oi) => {
                  const letter = String.fromCharCode(65 + oi);
                  let cls = "";
                  if (isAnswered) {
                    if (oi === p.answer) cls = "correct";
                    else if (oi === chosen) cls = "wrong";
                  }
                  const label = isAnswered
                    ? `(${letter}) ${escapeHtml(p.options_en[oi])}`
                    : `(${letter}) 點擊選擇選項 ${letter} (盲聽作答)`;
                  return `<button class="opt-btn ${cls}" ${isAnswered ? "disabled" : ""} onclick="answerListeningPart2('${p.id}', ${oi})">${label}</button>`;
                })
                .join("")}
            </div>

            ${
              isAnswered
                ? `<div class="explanation-box">
                    <strong>🔓 題幹原文：</strong>${escapeHtml(p.question_en)}（${escapeHtml(p.question_zh)}）
                    <button class="btn btn-sm btn-outline" style="margin-left:8px; padding:2px 8px;" onclick="playPart2ById('${p.id}')">🔊 重聽整題</button>
                    <ul style="margin:8px 0 8px 18px;">
                      <li>(A) ${escapeHtml(p.options_en[0])} — ${escapeHtml(p.options_zh[0])}</li>
                      <li>(B) ${escapeHtml(p.options_en[1])} — ${escapeHtml(p.options_zh[1])}</li>
                      <li>(C) ${escapeHtml(p.options_en[2])} — ${escapeHtml(p.options_zh[2])}</li>
                    </ul>
                    <strong>破題解析：</strong>${escapeHtml(p.explanation)}
                  </div>`
                : ""
            }
          </div>
        `;
      })
      .join("")}

    <!-- 第三關：Part 3/4 短對話與廣播理解 -->
    <h3 style="margin:24px 0 12px;">第三關：${escapeHtml(lab.passage_drill.type)} 同義替換實戰</h3>
    <div class="content-card">
      <div class="blind-audio-box">
        <div>
          <strong>🎙️ ${escapeHtml(lab.passage_drill.type)}</strong>
          <div style="font-size:12px; color:#94a3b8;">建議先掃描下方兩道英文題幹，再點擊播放音檔作答！</div>
        </div>
        <div style="display:flex; gap:8px;">
          <button class="btn btn-sm btn-primary" onclick="playPassageScript('${lab.lab_id}')">▶️ 播放對話／廣播</button>
          <button class="btn btn-sm btn-outline" style="background:transparent; color:#fff; border-color:#475569;" onclick="togglePassageScript()">
            ${state.passageScriptVisible ? "🙈 隱藏逐字稿" : "👁️ 展開中英逐字稿"}
          </button>
        </div>
      </div>

      ${
        state.passageScriptVisible
          ? `<div class="script-reveal"><strong>英文原文：</strong>\n${escapeHtml(lab.passage_drill.script_en)}\n\n<strong>中文翻譯：</strong>\n${escapeHtml(lab.passage_drill.script_zh)}</div>`
          : ""
      }

      ${lab.passage_drill.questions
        .map((pq, qi) => {
          const pqId = `${lab.passage_drill.id}_q${qi}`;
          const chosen = state.listeningAnswers[pqId];
          const isAnswered = chosen !== undefined;
          return `
            <div class="question-card" style="margin-top:12px;">
              <div class="q-stem">Q${qi + 1}. ${escapeHtml(pq.stem)}</div>
              <div class="options-list">
                ${pq.options
                  .map((opt, oi) => {
                    let cls = "";
                    if (isAnswered) {
                      if (oi === pq.answer) cls = "correct";
                      else if (oi === chosen) cls = "wrong";
                    }
                    return `<button class="opt-btn ${cls}" ${isAnswered ? "disabled" : ""} onclick="answerPassageQ('${pqId}', ${oi}, ${pq.answer})">(${String.fromCharCode(65 + oi)}) ${escapeHtml(opt)}</button>`;
                  })
                  .join("")}
              </div>
              ${
                isAnswered
                  ? `<div class="explanation-box"><strong>解析：</strong>${escapeHtml(pq.explanation)}</div>`
                  : ""
              }
            </div>
          `;
        })
        .join("")}
    </div>
  `;
}

window.playDictation = function (did) {
  const item = state.listeningQMap[did];
  if (item) speakText(item.full_en, item.accent);
};

window.answerListeningDict = function (did, ci) {
  state.listeningAnswers[did] = ci;
  const item = state.listeningQMap[did];
  if (item && item.choices[ci] !== item.answer) {
    if (!state.progress.listening_wrong_questions.includes(did)) {
      state.progress.listening_wrong_questions.push(did);
    }
    saveProgress(true);
  }
  renderListeningTab();
};

window.playPart2ById = function (pid) {
  const item = state.listeningQMap[pid];
  if (item) playPart2Sequence(item, item.accent);
};

window.playPart2StemOnly = function (pid) {
  const item = state.listeningQMap[pid];
  if (item) speakText(item.question_en, item.accent);
};

window.answerListeningPart2 = function (pid, oi) {
  state.listeningAnswers[pid] = oi;
  const item = state.listeningQMap[pid];
  if (item && oi !== item.answer) {
    if (!state.progress.listening_wrong_questions.includes(pid)) {
      state.progress.listening_wrong_questions.push(pid);
    }
    saveProgress(true);
  }
  renderListeningTab();
};

window.playPassageScript = function (labId) {
  const lab = state.listeningMap[labId];
  if (!lab) return;
  const cleaned = lab.passage_drill.script_en
    .replace(/\[.*?\]\n?/g, "")
    .replace(/\b(Woman|Man):\s*/g, "");
  speakText(cleaned, lab.accent);
};

window.togglePassageScript = function () {
  state.passageScriptVisible = !state.passageScriptVisible;
  renderListeningTab();
};

window.answerPassageQ = function (pqId, oi, ans) {
  state.listeningAnswers[pqId] = oi;
  renderListeningTab();
};

// ==================== TAB 5: 三科錯題本 & 綜合週考 ====================
function renderWeaknessTab() {
  const container = document.getElementById("weakness-view-container");

  if (state.weakSubtab === "words") {
    const weakWords = getWeakWords();
    if (!weakWords.length) {
      container.innerHTML = `<div class="content-card"><h3>🎉 目前沒有待複習的弱點單字！</h3><p style="color:#64748b; margin-top:6px;">在單字館點擊「🔥 還不熟」或測驗答錯的單字都會自動匯集到這裡。</p></div>`;
      return;
    }
    container.innerHTML = `
      <div class="vocab-list-card">
        ${weakWords
          .map(
            (w) => `
          <div class="vocab-row">
            <div>
              <strong style="font-size:16px;">${escapeHtml(w.word)}</strong>
              <button class="btn btn-sm btn-outline" style="margin-left:6px; padding:2px 7px;" onclick="speakWordById('${w.id}')">🔊</button>
              <div style="font-size:11px; color:#64748b;">${escapeHtml(w.unit_title)}</div>
            </div>
            <div><span class="type-badge type-vocab_grammar">${escapeHtml(w.pos)}</span></div>
            <div>
              <div style="font-weight:700;">${escapeHtml(w.meaning_zh)}</div>
              <div style="font-size:12.5px; color:#64748b;">${escapeHtml(w.example_en)}</div>
            </div>
            <div style="text-align:right;">
              <button class="btn btn-sm btn-success" onclick="graduateWord('${w.id}')">✅ 已記熟移出</button>
            </div>
          </div>
        `
          )
          .join("")}
      </div>
    `;
  } else if (state.weakSubtab === "grammar") {
    const wrongIds = state.progress.grammar_wrong_questions;
    if (!wrongIds.length) {
      container.innerHTML = `<div class="content-card"><h3>🎉 文法錯題本是空的！</h3><p style="color:#64748b; margin-top:6px;">你在文法秒殺教室答錯的題目會自動收錄於此供考前重刷。</p></div>`;
      return;
    }
    container.innerHTML = wrongIds
      .map((qid, i) => {
        const q = state.grammarQMap[qid];
        if (!q) return "";
        const retryAns = state.weakRetryAnswers[qid];
        const isAnswered = retryAns !== undefined;
        return `
          <div class="question-card">
            <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
              <span class="type-badge type-vocab_grammar">來源：${escapeHtml(q.unit_title)}</span>
              <button class="btn btn-sm btn-outline" onclick="removeGrammarWrong('${qid}')">🗑️ 移出錯題本</button>
            </div>
            <div class="q-stem">${i + 1}. ${escapeHtml(q.stem)}</div>
            <div class="options-list">
              ${q.options
                .map((opt, oi) => {
                  let cls = "";
                  if (isAnswered) {
                    if (oi === q.answer) cls = "correct";
                    else if (oi === retryAns) cls = "wrong";
                  }
                  return `<button class="opt-btn ${cls}" ${isAnswered ? "disabled" : ""} onclick="retryWeakGrammar('${qid}', ${oi})">(${String.fromCharCode(65 + oi)}) ${escapeHtml(opt)}</button>`;
                })
                .join("")}
            </div>
            ${
              isAnswered
                ? `<div class="explanation-box">
                    <strong>${retryAns === q.answer ? "🎉 重練答對！" : "❌ 還是選錯囉，再看一次口訣解析："}</strong><br/>
                    ${escapeHtml(q.explanation)}
                  </div>`
                : ""
            }
          </div>
        `;
      })
      .join("");
  } else if (state.weakSubtab === "listening") {
    const wrongIds = state.progress.listening_wrong_questions;
    if (!wrongIds.length) {
      container.innerHTML = `<div class="content-card"><h3>🎉 聽力錯題本是空的！</h3><p style="color:#64748b; margin-top:6px;">聽寫或 Part 2 盲聽答錯的題目會自動收錄於此。</p></div>`;
      return;
    }
    container.innerHTML = wrongIds
      .map((lid, i) => {
        const item = state.listeningQMap[lid];
        if (!item) return "";
        const retryAns = state.weakRetryAnswers[lid];
        const isAnswered = retryAns !== undefined;

        if (item.kind === "dictation") {
          return `
            <div class="question-card">
              <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                <span class="type-badge type-vocab_listening">聽寫重練 · ${escapeHtml(item.lab_title)}</span>
                <button class="btn btn-sm btn-outline" onclick="removeListeningWrong('${lid}')">🗑️ 移出錯題本</button>
              </div>
              <div class="blind-audio-box">
                <span>${escapeHtml(item.masked_en)}</span>
                <button class="btn btn-sm btn-primary" onclick="playDictation('${lid}')">▶️ 播放語音</button>
              </div>
              <div class="options-list">
                ${item.choices
                  .map((c, ci) => {
                    let cls = "";
                    if (isAnswered) {
                      if (c === item.answer) cls = "correct";
                      else if (ci === retryAns) cls = "wrong";
                    }
                    return `<button class="opt-btn ${cls}" ${isAnswered ? "disabled" : ""} onclick="retryWeakListening('${lid}', ${ci})">(${String.fromCharCode(65 + ci)}) ${escapeHtml(c)}</button>`;
                  })
                  .join("")}
              </div>
              ${isAnswered ? `<div class="explanation-box">${escapeHtml(item.full_en)}（${escapeHtml(item.zh)}）</div>` : ""}
            </div>
          `;
        } else {
          return `
            <div class="question-card">
              <div style="display:flex; justify-content:space-between; margin-bottom:8px;">
                <span class="type-badge type-vocab_listening">Part 2 盲聽重練 · ${escapeHtml(item.lab_title)}</span>
                <button class="btn btn-sm btn-outline" onclick="removeListeningWrong('${lid}')">🗑️ 移出錯題本</button>
              </div>
              <div class="blind-audio-box">
                <span>🔒 點擊播放整題盲聽重測</span>
                <button class="btn btn-sm btn-primary" onclick="playPart2ById('${lid}')">▶️ 播放 Question + A/B/C</button>
              </div>
              <div class="options-list">
                ${[0, 1, 2]
                  .map((oi) => {
                    let cls = "";
                    if (isAnswered) {
                      if (oi === item.answer) cls = "correct";
                      else if (oi === retryAns) cls = "wrong";
                    }
                    const txt = isAnswered ? `(${String.fromCharCode(65 + oi)}) ${escapeHtml(item.options_en[oi])}` : `(${String.fromCharCode(65 + oi)}) 盲聽選 ${String.fromCharCode(65 + oi)}`;
                    return `<button class="opt-btn ${cls}" ${isAnswered ? "disabled" : ""} onclick="retryWeakListening('${lid}', ${oi})">${txt}</button>`;
                  })
                  .join("")}
              </div>
              ${isAnswered ? `<div class="explanation-box"><strong>題目：</strong>${escapeHtml(item.question_en)}<br/><strong>解析：</strong>${escapeHtml(item.explanation)}</div>` : ""}
            </div>
          `;
        }
      })
      .join("");
  } else if (state.weakSubtab === "mock") {
    renderMockHub(container);
  }
}

window.graduateWord = function (wid) {
  state.progress.word_status[wid] = "mastered";
  saveProgress();
  renderWeaknessTab();
};

window.retryWeakGrammar = function (qid, oi) {
  state.weakRetryAnswers[qid] = oi;
  renderWeaknessTab();
};

window.removeGrammarWrong = function (qid) {
  state.progress.grammar_wrong_questions = state.progress.grammar_wrong_questions.filter((x) => x !== qid);
  delete state.weakRetryAnswers[qid];
  saveProgress();
  renderWeaknessTab();
};

window.retryWeakListening = function (lid, oi) {
  state.weakRetryAnswers[lid] = oi;
  renderWeaknessTab();
};

window.removeListeningWrong = function (lid) {
  state.progress.listening_wrong_questions = state.progress.listening_wrong_questions.filter((x) => x !== lid);
  delete state.weakRetryAnswers[lid];
  saveProgress();
  renderWeaknessTab();
};

// ==================== 三合一綜合週考 ====================
function generateMockExam(scope) {
  state.mockScope = scope;
  state.mockAnswers = {};
  state.mockSubmitted = false;

  let vUnits = state.vocabUnits;
  let gUnits = state.grammarUnits;
  let lUnits = state.listeningUnits;

  if (scope.startsWith("week_")) {
    const w = parseInt(scope.split("_")[1], 10) || 1;
    const weekDay6 = state.curriculum.days.find((d) => d.week === w && d.type === "weekly_review");
    if (weekDay6) {
      vUnits = weekDay6.review_vocab_ids.map((id) => state.vocabMap[id]).filter(Boolean);
      gUnits = weekDay6.review_grammar_ids.map((id) => state.grammarMap[id]).filter(Boolean);
      lUnits = weekDay6.review_listening_ids.map((id) => state.listeningMap[id]).filter(Boolean);
    }
  }

  const allWords = vUnits.flatMap((u) => u.words);
  const allGrammarQs = gUnits.flatMap((g) => g.questions);
  const allPart2s = lUnits.flatMap((l) => l.part2_drills.map((p) => ({ ...p, accent: l.accent })));

  shuffleArray(allWords);
  shuffleArray(allGrammarQs);
  shuffleArray(allPart2s);

  const mockList = [];

  // 7 Vocab questions
  allWords.slice(0, 7).forEach((w, idx) => {
    const others = allWords.filter((x) => x.id !== w.id);
    shuffleArray(others);
    const opts = [w, ...others.slice(0, 3)];
    shuffleArray(opts);
    mockList.push({
      mqid: `m_v_${idx}`,
      section: "單字填空",
      stem: maskWordInSentence(w.example_en, w.word),
      options: opts.map((o) => o.word),
      answer: opts.findIndex((o) => o.id === w.id),
      explanation: `${w.word} (${w.pos} ${w.meaning_zh}) — ${w.example_zh}`,
    });
  });

  // 5 Grammar questions
  allGrammarQs.slice(0, 5).forEach((gq, idx) => {
    mockList.push({
      mqid: `m_g_${idx}`,
      section: "文法秒殺",
      stem: gq.stem,
      options: gq.options,
      answer: gq.answer,
      explanation: gq.explanation,
    });
  });

  // 3 Listening Part 2 questions
  allPart2s.slice(0, 3).forEach((lp, idx) => {
    mockList.push({
      mqid: `m_l_${idx}`,
      section: "Part 2 盲聽",
      part2Obj: lp,
      stem: "🔊 點擊右側按鈕盲聽題幹與 A/B/C 三選項後作答",
      options: ["選項 A", "選項 B", "選項 C"],
      realOptions: lp.options_en,
      answer: lp.answer,
      explanation: `題目：${lp.question_en}（${lp.question_zh}）｜ ${lp.explanation}`,
    });
  });

  state.mockQuestions = mockList;
}

function renderMockHub(container) {
  if (!state.mockQuestions.length) {
    const currWeek = Math.min(12, Math.ceil(state.selectedDay / 7));
    generateMockExam(`week_${currWeek}`);
  }

  let weekOptions = `<option value="all" ${state.mockScope === "all" ? "selected" : ""}>全範圍 90 天綜合隨機抽題</option>`;
  for (let w = 1; w <= 12; w++) {
    const sel = state.mockScope === `week_${w}` ? "selected" : "";
    weekOptions += `<option value="week_${w}" ${sel}>第 ${w} 週範圍驗收考 (Day ${(w - 1) * 7 + 1}~${w * 7})</option>`;
  }

  let scoreBanner = "";
  if (state.mockSubmitted) {
    const correct = state.mockQuestions.filter((q) => state.mockAnswers[q.mqid] === q.answer).length;
    const pct = Math.round((correct / state.mockQuestions.length) * 100);
    scoreBanner = `
      <div class="shortcut-banner" style="margin-bottom:18px;">
        <strong>🏆 測驗批改結果：${correct} / ${state.mockQuestions.length} 題正確（正確率 ${pct}%）</strong>
        <div>成績已儲存至進度紀錄！建議檢視下方詳解鞏固弱點。</div>
      </div>
    `;
  }

  container.innerHTML = `
    <div class="content-card" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
      <div>
        <h3>🏆 三合一綜合模擬週考 (共 15 題：7 單字 + 5 文法 + 3 盲聽)</h3>
        <p style="font-size:13px; color:#64748b;">選擇週次範圍即可隨時產生考卷驗收實力！</p>
      </div>
      <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
        <select id="mock-scope-select">${weekOptions}</select>
        <button class="btn btn-primary" onclick="regenMockFromSelect()">🔄 產生新考卷</button>
      </div>
    </div>

    ${scoreBanner}

    ${state.mockQuestions
      .map((q, i) => {
        const chosen = state.mockAnswers[q.mqid];
        return `
          <div class="question-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
              <span class="type-badge type-vocab_grammar">第 ${i + 1} 題 · ${q.section}</span>
              ${
                q.part2Obj
                  ? `<button class="btn btn-sm btn-primary" onclick="playMockAudio(${i})">▶️ 播放盲聽音檔</button>`
                  : ""
              }
            </div>
            <div class="q-stem">${escapeHtml(q.stem)}</div>
            <div class="options-list">
              ${q.options
                .map((opt, oi) => {
                  let cls = "";
                  if (state.mockSubmitted) {
                    if (oi === q.answer) cls = "correct";
                    else if (oi === chosen) cls = "wrong";
                  } else if (oi === chosen) {
                    cls = "correct";
                  }
                  const label = state.mockSubmitted && q.realOptions
                    ? `(${String.fromCharCode(65 + oi)}) ${escapeHtml(q.realOptions[oi])}`
                    : `(${String.fromCharCode(65 + oi)}) ${escapeHtml(opt)}`;
                  return `<button class="opt-btn ${cls}" ${state.mockSubmitted ? "disabled" : ""} onclick="selectMockOpt('${q.mqid}', ${oi})">${label}</button>`;
                })
                .join("")}
            </div>
            ${
              state.mockSubmitted
                ? `<div class="explanation-box">${escapeHtml(q.explanation)}</div>`
                : ""
            }
          </div>
        `;
      })
      .join("")}

    ${
      !state.mockSubmitted
        ? `<div style="text-align:center; margin-top:20px;">
            <button class="btn btn-success" style="padding:12px 32px; font-size:16px;" onclick="submitMockExam()">📝 交卷批改並儲存成績</button>
          </div>`
        : ""
    }
  `;
}

window.regenMockFromSelect = function () {
  const val = document.getElementById("mock-scope-select").value;
  generateMockExam(val);
  renderWeaknessTab();
};

window.playMockAudio = function (idx) {
  const q = state.mockQuestions[idx];
  if (q && q.part2Obj) playPart2Sequence(q.part2Obj, q.part2Obj.accent);
};

window.selectMockOpt = function (mqid, oi) {
  state.mockAnswers[mqid] = oi;
  renderWeaknessTab();
};

window.submitMockExam = function () {
  state.mockSubmitted = true;
  const correct = state.mockQuestions.filter((q) => state.mockAnswers[q.mqid] === q.answer).length;
  state.progress.quiz_history.push({
    date: new Date().toISOString().slice(0, 10),
    scope: state.mockScope,
    score: correct,
    total: state.mockQuestions.length,
  });
  saveProgress();
  renderWeaknessTab();
  window.scrollTo({ top: 0, behavior: "smooth" });
};

// ==================== 工具函式 ====================
function shuffleArray(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
}

function escapeHtml(str) {
  if (!str) return "";
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

let toastTimer = null;
function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove("show"), 2400);
}

document.addEventListener("DOMContentLoaded", initApp);
