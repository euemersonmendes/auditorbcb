/* Simplified & Guided Frontend for BCB 2026 Local Study System */
let BOOT = null;
let CURRENT_DISC = "E1";
let MAT_TAB = "teoria";
let CURRENT_VIDEO_CODE = "A01";
let CURRENT_PODCAST_CODE = "EP01";
let MEDIA_TAB = "videos";
let QUESTIONS = [];
let FLASHCARDS = [];
let FC_IDX = 0;
let FC_REVEALED = false;
let SIM_STATE = { active: false, name: "", qs: [], answers: {}, sec: 0, totalSec: 0, timer: null, finished: false, result: null };
let POM_SEC = 50 * 60, POM_INT = null, POM_RUN = false;
let ES_SEC = 60 * 60, ES_INT = null;

const ROUTE_HOURS = {
  "15h": { seg: "1h30", ter: "1h30", qua: "1h30", qui: "1h30", sex: "1h30", sab: "3h30", dom: "4h00" },
  "22h": { seg: "2h30", ter: "2h30", qua: "2h30", qui: "2h30", sex: "2h30", sab: "4h30", dom: "5h00" },
  "32h": { seg: "4h30", ter: "4h30", qua: "4h30", qui: "4h30", sex: "4h30", sab: "5h00", dom: "4h30" }
};

const DAY_PLAN = {
  seg: { title: "Segunda — Pilar A (Dados & Engenharia)", disc: "E1", sub: "E1 (SQL/OLAP/BD) ou E3 (Spark/Kafka/Airflow)", mins: 150, step3: "anki" },
  ter: { title: "Terça — Pilar B (Estatística & ML/IA)", disc: "E4", sub: "E4 (Cointegração/Causalidade) ou E6 (ML/LLMs/Defaults)", mins: 150, step3: "anki" },
  qua: { title: "Quarta — Português FGV 2026 & Inglês", disc: "G1", sub: "PT 2026: Semântica (15,4%), Morfologia (14,7%), Interpretação & Ortografia", mins: 150, step3: "anki" },
  qui: { title: "Quinta — Matéria Complementar + Revisão 7d", disc: "E2", sub: "E2 (pandas ddof=1 / dplyr), E5 (OLAP/REST), E7 (LGPD/Priv. Dif.) ou E8", mins: 150, step3: "erros" },
  sex: { title: "Sexta — RLM, Legislação (Casos) & Revisão 30d", disc: "G4", sub: "Casos concretos 8.112 / 8.429 art.17 / 12.846 + cruzamento LAI × LGPD", mins: 150, step3: "anki" },
  sab: { title: "Sábado — Caderno de Erros + Discursiva (−0,5/erro)", disc: "E7", sub: "1 discursiva 30L sem introdução + checar Seleção Vocabular (−0,5/erro)", mins: 240, step3: "disc" },
  dom: { title: "Domingo — Simulado Cronometrado & Correção", disc: "E6", sub: "Mini-Simulado (S04) ou Simulado Completo (S08/12/14)", mins: 270, step3: "sim" }
};

async function api(url, opts = {}) {
  const res = await fetch(url, { headers: { "Content-Type": "application/json" }, ...opts });
  if (res.status === 401) {
    window.location.href = "/login";
    throw new Error("Authentication required");
  }
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

function mediaUrl(relPath) {
  return (BOOT && BOOT.media_urls && BOOT.media_urls[relPath]) || `/media/${relPath}`;
}

function showView(id, btn) {
  closeDropdowns();
  const nav = document.getElementById("mainTopNav");
  if (nav) nav.classList.remove("mobile-open");
  document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
  document.querySelectorAll(".nav-btn").forEach(b => b.classList.remove("active"));
  document.getElementById(id).classList.add("active");
  if (btn) btn.classList.add("active");
  else {
    const match = document.querySelector(`.nav-btn[data-view="${id}"]`);
    if (match) match.classList.add("active");
  }
}

function toggleDropdown(id, ev) {
  if (ev) ev.stopPropagation();
  const target = document.getElementById(id);
  const wasOpen = target.classList.contains("open");
  closeDropdowns();
  if (!wasOpen) target.classList.add("open");
}

function closeDropdowns() {
  document.querySelectorAll(".dropdown-panel.open").forEach(el => el.classList.remove("open"));
}

function renderMegaMat() {
  const logoutBtn = document.getElementById("logoutBtn");
  if (logoutBtn && BOOT) logoutBtn.style.display = BOOT.auth_enabled ? "flex" : "none";
  const box = document.getElementById("megaMatBody");
  if (!box || !BOOT) return;
  const gerais = BOOT.disciplines.filter(d => d.module === "Gerais");
  const espec = BOOT.disciplines.filter(d => d.module === "Específicos");
  const mk = (d) => `<button class="mega-link" onclick="closeDropdowns();openMateria('${d.code}','teoria')"><span>${d.short}</span><small>${d.q_exam}q • ${d.tier}</small></button>`;
  box.innerHTML = `
    <div><div class="mega-head">Módulo I — Gerais (30q)</div>${gerais.map(mk).join("")}</div>
    <div><div class="mega-head">Módulo II — Específicos (60q)</div>${espec.map(mk).join("")}</div>
  `;
}

function formatMathUnicode(container) {
  if (!container) return;
  const mapSym = {
    "\\\\beta": "β", "\\\\alpha": "α", "\\\\lambda": "λ", "\\\\sigma": "σ", "\\\\mu": "μ",
    "\\\\xi": "ξ", "\\\\varepsilon": "ε", "\\\\theta": "θ", "\\\\chi": "χ", "\\\\rho": "ρ",
    "\\\\nu": "ν", "\\\\pi": "π", "\\\\Delta": "Δ", "\\\\sum": "∑", "\\\\neq": "≠",
    "\\\\le": "≤", "\\\\ge": "≥", "\\\\approx": "≈", "\\\\to": "→", "\\\\Rightarrow": "⇒",
    "\\\\leftrightarrow": "↔", "\\\\in": "∈", "\\\\forall": "∀", "\\\\exists": "∃",
    "\\\\neg": "¬", "\\\\land": "∧", "\\\\lor": "∨", "\\\\times": "×", "\\\\cdot": "·",
    "\\\\mid": "|", "\\\\pm": "±", "\\\\infty": "∞"
  };
  const cleanTex = (raw) => {
    let s = raw.replace(/\\text\{([^}]*)\}/g, "$1")
      .replace(/\\frac\{([^}]*)\}\{([^}]*)\}/g, "($1)/($2)")
      .replace(/\\sqrt\{([^}]*)\}/g, "√($1)")
      .replace(/\\binom\{([^}]*)\}\{([^}]*)\}/g, "C($1,$2)")
      .replace(/\\bar\{x\}/g, "x̄").replace(/\\hat\{\\beta\}/g, "β̂");
    for (const [k, v] of Object.entries(mapSym)) s = s.replace(new RegExp(k, "g"), v);
    return s.replace(/\\,/g, " ").replace(/\{,\}/g, ",");
  };
  container.querySelectorAll("p, li, td, th, div.opt-btn, div.explain, div.flash-front, div.flash-back").forEach(el => {
    if (el.querySelector("pre, code") || !el.innerHTML.includes("$")) return;
    el.innerHTML = el.innerHTML
      .replace(/\$\$([^$]+)\$\$/g, (_, m) => `<div style="text-align:center;font-family:Georgia,serif;font-weight:600;margin:6px 0;">${cleanTex(m)}</div>`)
      .replace(/\$([^$]+)\$/g, (_, m) => `<span style="font-family:Georgia,serif;font-weight:600;">${cleanTex(m)}</span>`);
  });
}

async function bootstrap() {
  BOOT = await api("/api/bootstrap");
  initSelectors();
  renderKPIs();
  renderMegaMat();
  renderTodayGuide();
  renderDashDiscs();
  renderDiscPills();
  renderVideosView();
  renderPodcastsView();
  await renderMateriaView();
  renderSimHistory();
  renderErrors();
  renderWeeks();
  renderFullEdital();
  renderLogs();
  populateEssayPrompts();
  renderEssaysHistory();
  calcRubric();
  calcScore();
  await loadQuestions();
  await loadFlashcards();
}

function initSelectors() {
  const discs = BOOT.disciplines.map(d => d.name);
  document.getElementById("qDisc").innerHTML = `<option value="ALL">Todas as Disciplinas</option>` + discs.map(d => `<option>${d}</option>`).join("");
  const plain = discs.map(d => `<option>${d}</option>`).join("");
  document.getElementById("errDisc").innerHTML = plain;
  document.getElementById("logDisc").innerHTML = plain;

  document.getElementById("selWeek").innerHTML = BOOT.weeks.map(w => `<option value="${w.w}">${w.w} (${w.p})</option>`).join("");
  document.getElementById("selWeek").value = BOOT.settings.current_week || "S01";
  document.getElementById("selRoute").value = BOOT.settings.route || "22h";
  const jsDays = ["dom", "seg", "ter", "qua", "qui", "sex", "sab"];
  document.getElementById("selDay").value = jsDays[new Date().getDay()];
}

function renderKPIs() {
  const examDate = new Date("2027-04-11T08:00:00-03:00");
  const diffDays = Math.max(0, Math.ceil((examDate - new Date()) / 86400000));
  document.getElementById("kpiDays").textContent = `${diffDays} dias`;
  const topCd = document.getElementById("topCountdown");
  if (topCd) topCd.textContent = `⏱ ${diffDays}d para a prova`;

  let done = 0;
  BOOT.topics.forEach(t => { if (t.status === "Concluído") done++; });
  const pct = (done / BOOT.topics.length) * 100;
  document.getElementById("kpiCov").textContent = `${pct.toFixed(1)}%`;
  document.getElementById("kpiCovSub").textContent = `${done} / ${BOOT.topics.length} tópicos concluídos`;

  document.getElementById("kpiQ").textContent = `${BOOT.counts.questions_answered} / ${BOOT.counts.questions_total} questões resolvidas`;
  document.getElementById("kpiAcc").textContent = BOOT.counts.questions_answered
    ? `${((BOOT.counts.questions_correct / BOOT.counts.questions_answered) * 100).toFixed(1)}%`
    : "--%";
  document.getElementById("kpiAnki").textContent = `${BOOT.counts.flashcards_due} cartões hoje`;
  document.getElementById("kpiHours").textContent = `${(BOOT.total_minutes / 60).toFixed(1)} h registradas`;
  document.getElementById("pillQ").textContent = BOOT.counts.questions_total;
  const optAll = document.getElementById("optAllSrc");
  if (optAll) optAll.textContent = `Todas as Fontes (${BOOT.counts.questions_total}q)`;
  const tabFc = document.getElementById("tabFcTitle");
  if (tabFc) tabFc.textContent = `🧠 Flashcards SM-2 (${BOOT.counts.flashcards_total} Cartões)`;
  document.getElementById("pillDue").textContent = BOOT.counts.flashcards_due;
  const vw = BOOT.counts.videos_watched || 0, vt = BOOT.counts.videos_total || 18;
  const pw = BOOT.counts.podcasts_listened || 0, pt = BOOT.counts.podcasts_total || 9;
  document.getElementById("pillVid").textContent = `${vw + pw}/${vt + pt}`;
  const vtc = document.getElementById("vidTabCount");
  if (vtc) vtc.textContent = `${vw}/${vt}`;
  const ptc = document.getElementById("podTabCount");
  if (ptc) ptc.textContent = `${pw}/${pt}`;
  const tabBanco = document.getElementById("tabBancoTitle");
  if (tabBanco) tabBanco.textContent = `🔎 Explorar Todas as ${BOOT.counts.questions_total} Questões`;
  const podMenu = document.getElementById("podMenuBadge");
  if (podMenu) podMenu.textContent = `${pt} EPs`;
  document.getElementById("errTabCount").textContent = BOOT.errors.length;
}

/* 1. HOJE (GUIA DIÁRIO) */
async function changeWeekSetting() {
  const val = document.getElementById("selWeek").value;
  BOOT.settings.current_week = val;
  await api("/api/settings", { method: "PATCH", body: JSON.stringify({ current_week: val }) });
  renderTodayGuide();
}
async function changeRouteSetting() {
  const val = document.getElementById("selRoute").value;
  BOOT.settings.route = val;
  await api("/api/settings", { method: "PATCH", body: JSON.stringify({ route: val }) });
  renderTodayGuide();
}

function getDailyDoneMap() {
  try { return JSON.parse(BOOT.settings.daily_done_json || "{}"); } catch { return {}; }
}

async function toggleDailyStep(stepKey) {
  const wk = document.getElementById("selWeek").value;
  const dy = document.getElementById("selDay").value;
  const map = getDailyDoneMap();
  const fullKey = `${wk}_${dy}_${stepKey}`;
  map[fullKey] = !map[fullKey];
  BOOT.settings.daily_done_json = JSON.stringify(map);
  await api("/api/settings", { method: "PATCH", body: JSON.stringify({ daily_done_json: BOOT.settings.daily_done_json }) });
  renderTodayGuide();
}

function renderTodayGuide() {
  const wkCode = document.getElementById("selWeek").value;
  const day = document.getElementById("selDay").value;
  const route = document.getElementById("selRoute").value;
  const wk = BOOT.weeks.find(x => x.w === wkCode) || BOOT.weeks[0];
  const dp = DAY_PLAN[day];
  const discObj = BOOT.disciplines.find(d => d.code === dp.disc) || BOOT.disciplines[0];
  const hrs = ROUTE_HOURS[route][day];
  const doneMap = getDailyDoneMap();
  const isDone = (k) => !!doneMap[`${wkCode}_${day}_${k}`];

  document.getElementById("heroWeekSummary").innerHTML =
    `<strong>${wk.w} (${wk.p}) • ${wk.f}</strong> — Específicos: ${wk.e} | Marco: <em>${wk.m}</em>`;

  let step3Action = `openFlashcardsForDisc('${discObj.code}')`;
  let step3Label = "Abrir Flashcards →";
  let step3Desc = `Revisar cartões SM-2 de ${discObj.short} (15–20 min).`;
  if (dp.step3 === "disc") {
    step3Action = `showView('v-revisao'); setRevTab('disc')`;
    step3Label = "Treinar Discursiva →";
    step3Desc = "Escrever 1 redação de 30 linhas sem introdução prolixa e checar Seleção Vocabular (−0,5 pt/erro).";
  } else if (dp.step3 === "sim") {
    step3Action = `showView('v-pratica'); setPraticaTab('sim')`;
    step3Label = "Abrir Simulado →";
    step3Desc = `Executar simulado cronometrado (${wk.m}).`;
  } else if (dp.step3 === "erros") {
    step3Action = `showView('v-pratica'); setPraticaTab('erros')`;
    step3Label = "Revisar Erros →";
    step3Desc = "Revisar questões marcadas no Caderno de Erros FGV (revisão 7 dias).";
  }

  document.getElementById("todaySteps").innerHTML = `
    <div class="step-box ${isDone('s1') ? 'done' : ''}">
      <div>
        <div class="step-num">Passo 1 • Teoria Enxuta (Carga do dia: ${hrs})</div>
        <div class="step-title">${dp.title}</div>
        <div class="step-desc">Foco: ${dp.sub}. Leia o guia teórico e marque os tópicos estudados.</div>
      </div>
      <div class="step-actions">
        <button class="btn-hero" onclick="openMateria('${discObj.code}','teoria')">Abrir Teoria →</button>
        <button class="btn-hero" onclick="openMateria('${discObj.code}','midia')">▶ Vídeo & Podcast</button>
        <button class="btn-hero-ghost" onclick="toggleDailyStep('s1')">${isDone('s1') ? '✓ Feito' : 'Marcar feito'}</button>
      </div>
    </div>
    <div class="step-box ${isDone('s2') ? 'done' : ''}">
      <div>
        <div class="step-num">Passo 2 • Questões Estilo FGV</div>
        <div class="step-title">Prática Imediata (${discObj.short})</div>
        <div class="step-desc">Resolva de 10 a 25 questões e salve qualquer erro no Caderno de Erros.</div>
      </div>
      <div class="step-actions">
        <button class="btn-hero" onclick="openMateria('${discObj.code}','questoes')">Fazer Questões →</button>
        <button class="btn-hero-ghost" onclick="toggleDailyStep('s2')">${isDone('s2') ? '✓ Feito' : 'Marcar feito'}</button>
      </div>
    </div>
    <div class="step-box ${isDone('s3') ? 'done' : ''}">
      <div>
        <div class="step-num">Passo 3 • Consolidação Ativa</div>
        <div class="step-title">Retenção / Discursiva / Simulado</div>
        <div class="step-desc">${step3Desc}</div>
      </div>
      <div class="step-actions">
        <button class="btn-hero" onclick="${step3Action}">${step3Label}</button>
        <button class="btn-hero-ghost" onclick="toggleDailyStep('s3')">${isDone('s3') ? '✓ Feito' : 'Marcar feito'}</button>
      </div>
    </div>
    <div class="step-box ${isDone('s4') ? 'done' : ''}">
      <div>
        <div class="step-num">Passo 4 • Fechar Sessão</div>
        <div class="step-title">Registrar Tempo Estudado</div>
        <div class="step-desc">Salve a sessão de hoje no banco SQLite e atualize seus tópicos do Edital.</div>
      </div>
      <div class="step-actions">
        <button class="btn-hero" onclick="quickLogToday('${discObj.name}', ${dp.mins})">+ Registrar Sessão</button>
        <button class="btn-hero-ghost" onclick="toggleDailyStep('s4')">${isDone('s4') ? '✓ Feito' : 'Marcar feito'}</button>
      </div>
    </div>
  `;
}

async function quickLogToday(discName, defaultMins) {
  const minsStr = prompt(`Quantos minutos você estudou em ${discName}?`, String(defaultMins));
  if (!minsStr) return;
  const mins = Math.max(5, Number(minsStr) || 60);
  const row = await api("/api/logs", { method: "POST", body: JSON.stringify({ discipline: discName, activity_type: "Roteiro Diário", minutes: mins }) });
  BOOT.logs.unshift(row);
  BOOT.total_minutes += row.minutes;
  renderLogs();
  renderKPIs();
  await toggleDailyStep("s4");
}

function renderDashDiscs() {
  const byDisc = {};
  BOOT.disciplines.forEach(d => { byDisc[d.code] = { ...d, tot: 0, done: 0, qd: 0, qc: 0 }; });
  BOOT.topics.forEach(t => {
    const dObj = BOOT.disciplines.find(x => x.name === t.d);
    if (!dObj) return;
    const b = byDisc[dObj.code];
    b.tot++;
    if (t.status === "Concluído") b.done++;
    b.qd += t.questions_done;
    b.qc += t.questions_correct;
  });
  document.getElementById("dashDiscs").innerHTML = BOOT.disciplines.map(d => {
    const v = byDisc[d.code];
    const pct = v.tot ? (v.done / v.tot) * 100 : 0;
    const acc = v.qd ? `${((v.qc / v.qd) * 100).toFixed(0)}%` : "--";
    return `<button class="disc-card-btn" onclick="openMateria('${d.code}', 'teoria')">
      <div class="disc-head"><span>${d.short}</span><span><span class="badge b-tier">${d.tier}</span> ${d.q_exam}q</span></div>
      <div class="progress-bar"><div class="progress-fill" style="width:${pct}%"></div></div>
      <div class="disc-meta"><span>${v.done}/${v.tot} tópicos</span><span>Acerto Edital: ${acc}</span></div>
    </button>`;
  }).join("");
}

/* 2. ESTUDAR POR MATÉRIA */
function openMateria(code, tab = "teoria") {
  CURRENT_DISC = code;
  MAT_TAB = tab;
  showView("v-materia");
  renderDiscPills();
  const tabIndex = { teoria: 0, edital: 1, questoes: 2, midia: 3 }[tab] || 0;
  const btns = document.querySelectorAll("#v-materia .subtab-btn");
  btns.forEach(b => b.classList.remove("active"));
  if (btns[tabIndex]) btns[tabIndex].classList.add("active");
  renderMateriaView();
}

function renderDiscPills() {
  document.getElementById("discPills").innerHTML = BOOT.disciplines.map(d =>
    `<button class="disc-pill ${d.code === CURRENT_DISC ? 'active' : ''}" onclick="openMateria('${d.code}', '${MAT_TAB}')">${d.short} (${d.q_exam}q)</button>`
  ).join("");
}

function setMatTab(tab, btn) {
  MAT_TAB = tab;
  document.querySelectorAll("#v-materia .subtab-btn").forEach(b => b.classList.remove("active"));
  if (btn) btn.classList.add("active");
  renderMateriaView();
}

async function renderMateriaView() {
  const d = BOOT.disciplines.find(x => x.code === CURRENT_DISC) || BOOT.disciplines[0];
  const box = document.getElementById("matContent");

  if (MAT_TAB === "teoria") {
    const extraBtns = (d.summary_docs || []).map(path =>
      `<button class="btn-outline" onclick="loadDocInto('${path}')">📄 Abrir Resumo/Apoio: ${path.split('/').pop()}</button>`
    ).join("");
    box.innerHTML = `<div class="filters">
        <button class="btn-solid" onclick="loadDocInto('${d.guide_doc}')">📖 Guia Teórico Principal (${d.short})</button>
        ${extraBtns}
      </div>
      <div id="matDocViewer" class="md-body">Carregando guia teórico...</div>`;
    await loadDocInto(d.guide_doc);
  } else if (MAT_TAB === "edital") {
    const rows = BOOT.topics.filter(t => t.d === d.name);
    box.innerHTML = `<p style="font-size:.84rem;color:var(--muted);">Mostrando apenas os <strong>${rows.length} tópicos oficiais</strong> de ${d.name}:</p>
      <div class="table-wrap"><table><thead><tr><th>Cód</th><th>Tópico</th><th>Prio.</th><th>Status</th><th>Teoria</th><th>D+7</th><th>D+30</th><th>Q</th><th>Ac</th><th>%</th></tr></thead><tbody>` +
      rows.map(t => topicRowHtml(t, false)).join("") + `</tbody></table></div>`;
  } else if (MAT_TAB === "questoes") {
    const data = await api(`/api/questions?discipline=${encodeURIComponent(d.name)}`);
    box.innerHTML = `<p style="font-size:.84rem;color:var(--muted);">Encontradas <strong>${data.total} questões estilo FGV</strong> para ${d.short} (Cadernos FGV + Inéditos + Simulados):</p><div id="matQList"></div>`;
    renderQuestionCards(data.questions, document.getElementById("matQList"), () => renderMateriaView());
  } else if (MAT_TAB === "midia") {
    const vidList = (d.videos || []).map((vPath, vIdx) => {
      const cat = (BOOT.videos_catalog || []).find(vc => vc.path === vPath);
      const vidId = `matVid_${d.code}_${vIdx}`;
      const wBtn = cat ? `<button class="${cat.watched ? 'btn-outline' : 'btn-solid'}" onclick="toggleVideoWatched('${cat.code}', ${!cat.watched})">${cat.watched ? '✓ Assistida' : 'Marcar como Assistida'}</button>` : "";
      const vOpen = cat ? `<button class="btn-outline" onclick="openVideoByCode('${cat.code}')">Abrir na Central (${BOOT.counts.videos_total || 18}) →</button>` : `<button class="btn-outline" onclick="showView('v-videos');setMediaTab('videos')">Ver Todas as Videoaulas →</button>`;
      const title = cat ? cat.title : vPath.split("/").pop();
      return `<div style="margin-bottom:14px;">
        <h3>🎬 ${title}</h3>
        <video id="${vidId}" controls style="width:100%;max-height:460px;border-radius:10px;background:#000;" src="${mediaUrl(vPath)}"></video>
        <div class="filters" style="margin-top:8px;">
          <button class="btn-outline" onclick="setVidSpeed('${vidId}', 1.0)">1.0x</button>
          <button class="btn-outline" onclick="setVidSpeed('${vidId}', 1.25)">1.25x</button>
          <button class="btn-outline" onclick="setVidSpeed('${vidId}', 1.5)">1.5x</button>
          <button class="btn-outline" onclick="setVidSpeed('${vidId}', 2.0)">2.0x</button>
          ${wBtn}
          ${vOpen}
        </div>
      </div>`;
    }).join("");
    const podList = (d.podcasts || []).map((pPath, idx) => {
      const pcat = (BOOT.podcasts_catalog || []).find(pc => pc.path === pPath);
      const podId = `matPod_${d.code}_${idx}`;
      const pBtn = pcat ? `<button class="${pcat.listened ? 'btn-outline' : 'btn-solid'}" onclick="togglePodcastListened('${pcat.code}', ${!pcat.listened})">${pcat.listened ? '✓ Ouvido' : 'Marcar como Ouvido'}</button>` : "";
      const pOpen = pcat ? `<button class="btn-outline" onclick="openPodcastByCode('${pcat.code}')">Abrir na Central (${BOOT.counts.podcasts_total || 9} EPs) →</button>` : "";
      const pTitle = pcat ? `${pcat.title} (${pcat.duration})` : pPath.split("/").pop();
      return `<div class="podcast-card-inline">
        <h3 style="margin-top:0;">🎧 ${pTitle}</h3>
        <audio id="${podId}" controls preload="metadata" class="podcast-audio" src="${mediaUrl(pPath)}"></audio>
        <div class="filters" style="margin-top:8px;margin-bottom:0;">
          <button class="btn-outline" onclick="skipAudio('${podId}', -15)">-15s</button>
          <button class="btn-outline" onclick="skipAudio('${podId}', 15)">+15s</button>
          <button class="btn-outline" onclick="setVidSpeed('${podId}', 1.0)">1.0x</button>
          <button class="btn-outline" onclick="setVidSpeed('${podId}', 1.25)">1.25x</button>
          <button class="btn-outline" onclick="setVidSpeed('${podId}', 1.5)">1.5x</button>
          <button class="btn-outline" onclick="setVidSpeed('${podId}', 2.0)">2.0x</button>
          ${pBtn}
          ${pOpen}
        </div>
      </div>`;
    }).join("");
    box.innerHTML = `
      <div class="filters">
        <button class="btn-solid" onclick="openFlashcardsForDisc('${d.code}')">🧠 Abrir Flashcards Anki desta Matéria (${d.anki_tags.join(', ')})</button>
        <button class="btn-outline" onclick="openSpecialDoc('Mapas_Mentais/Atlas_12_Mapas_Mentais_BCB_2026_FGV.html', 'Atlas de Mapas Mentais')">🗺 Abrir Atlas de Mapas Mentais</button>
        <button class="btn-outline" onclick="openSpecialDoc('edital-auditor_bcn-2026.pdf', 'Edital Oficial BCB')">📄 Abrir Edital PDF</button>
      </div>
      ${vidList}
      ${podList}`;
  }
}

async function loadDocInto(docPath) {
  const safePath = docPath.split("/").map(encodeURIComponent).join("/");
  const data = await api(`/api/docs/${safePath}`);
  const el = document.getElementById("matDocViewer");
  if (el) { el.innerHTML = data.html; formatMathUnicode(el); }
}

async function searchLibrary() {
  const q = document.getElementById("libSearch").value.trim();
  const resBox = document.getElementById("libSearchResults");
  if (q.length < 2) { resBox.innerHTML = ""; return; }
  const data = await api(`/api/docs/search?q=${encodeURIComponent(q)}`);
  if (!data.matches.length) { resBox.innerHTML = `<small style="color:var(--muted)">Nenhum resultado encontrado.</small>`; return; }
  resBox.innerHTML = `<div class="alert-box alert-info">` + data.matches.slice(0, 6).map(m =>
    `<div><a href="#" onclick="MAT_TAB='teoria';renderMateriaView().then(()=>loadDocInto('${m.id}'));return false;" style="font-weight:700;color:var(--primary)">${m.title}</a> — <small>L${m.hits[0].line}: ${m.hits[0].snippet}</small></div>`
  ).join("") + `</div>`;
}

/* EDITAL ROW HELPER */
function topicRowHtml(t, includeDisc = true) {
  const pCls = t.p === "Alta" ? "b-high" : (t.p === "Média" ? "b-med" : "b-comp");
  const acc = t.questions_done ? `${((t.questions_correct / t.questions_done) * 100).toFixed(0)}%` : "--";
  return `<tr>
    <td><strong>${t.c}</strong></td>
    ${includeDisc ? `<td>${t.d}</td>` : ""}
    <td>${t.t}</td>
    ${includeDisc ? "" : `<td><span class="badge ${pCls}">${t.p}</span></td>`}
    <td><select onchange="patchTopic('${t.c}', {status: this.value})">
      <option ${t.status === "Não Iniciado" ? "selected" : ""}>Não Iniciado</option>
      <option ${t.status === "Em Andamento" ? "selected" : ""}>Em Andamento</option>
      <option ${t.status === "Concluído" ? "selected" : ""}>Concluído</option>
    </select></td>
    <td style="text-align:center"><input type="checkbox" ${t.theory_done ? "checked" : ""} onchange="patchTopic('${t.c}', {theory_done: this.checked})"></td>
    <td style="text-align:center"><input type="checkbox" ${t.rev_7d ? "checked" : ""} onchange="patchTopic('${t.c}', {rev_7d: this.checked})"></td>
    <td style="text-align:center"><input type="checkbox" ${t.rev_30d ? "checked" : ""} onchange="patchTopic('${t.c}', {rev_30d: this.checked})"></td>
    <td><input type="number" class="num-in" min="0" value="${t.questions_done}" onchange="patchTopic('${t.c}', {questions_done: +this.value})"></td>
    <td><input type="number" class="num-in" min="0" value="${t.questions_correct}" onchange="patchTopic('${t.c}', {questions_correct: +this.value})"></td>
    <td><strong>${acc}</strong></td>
  </tr>`;
}

async function patchTopic(code, payload) {
  const updated = await api(`/api/topics/${code}`, { method: "PATCH", body: JSON.stringify(payload) });
  const t = BOOT.topics.find(x => x.c === code);
  if (t) {
    t.status = updated.status; t.theory_done = !!updated.theory_done;
    t.rev_7d = !!updated.rev_7d; t.rev_30d = !!updated.rev_30d;
    t.questions_done = updated.questions_done; t.questions_correct = updated.questions_correct;
  }
  renderKPIs();
  renderDashDiscs();
  renderFullEdital();
  if (document.getElementById("v-materia").classList.contains("active") && MAT_TAB === "edital") renderMateriaView();
}

function renderFullEdital() {
  const m = document.getElementById("edMod").value;
  const s = document.getElementById("edStat").value;
  const q = document.getElementById("edSearch").value.toLowerCase();
  const rows = BOOT.topics.filter(t =>
    (m === "ALL" || t.m === m) && (s === "ALL" || t.status === s) &&
    (!q || t.t.toLowerCase().includes(q) || t.c.toLowerCase().includes(q) || t.d.toLowerCase().includes(q))
  );
  document.getElementById("edBody").innerHTML = rows.map(t => topicRowHtml(t, true)).join("");
}

/* 3. PRÁTICA (SIMULADOS, BANCO E ERROS) */
function setPraticaTab(tab, btn) {
  document.getElementById("prSim").style.display = tab === "sim" ? "block" : "none";
  document.getElementById("prBanco").style.display = tab === "banco" ? "block" : "none";
  document.getElementById("prErros").style.display = tab === "erros" ? "block" : "none";
  const btns = document.querySelectorAll("#v-pratica .subtab-btn");
  btns.forEach(b => b.classList.remove("active"));
  if (btn) btn.classList.add("active");
  else {
    const idx = { sim: 0, banco: 1, erros: 2 }[tab] || 0;
    if (btns[idx]) btns[idx].classList.add("active");
  }
}

function renderQuestionCards(list, container, onChangeCb) {
  container.innerHTML = list.map((q, idx) => {
    const att = q.user_attempt;
    const opts = q.options.map(o => {
      let cls = "opt-btn";
      if (att) {
        if (o.letter === q.answer) cls += " correct";
        else if (o.letter === att.selected) cls += " wrong";
      }
      return `<button class="${cls}" onclick="answerQ('${q.id}', '${o.letter}', ${idx}, '${container.id}')"><strong>${o.letter})</strong> ${o.html}</button>`;
    }).join("");
    const exp = att ? `<div class="explain"><strong>Gabarito ${q.answer}:</strong> ${q.explanation_html} <button class="btn-outline" style="margin-left:8px;padding:3px 8px;font-size:.75rem;" onclick="saveQError('${q.id}')">+ Salvar no Caderno de Erros</button></div>` : "";
    return `<div class="q-card">
      <div class="q-meta"><span>${q.source_group} • Q${String(q.num).padStart(2,"0")} • ${q.discipline}</span><span>${q.topic}</span></div>
      <div class="md-body">${q.stem_html}</div>
      ${opts}${exp}
    </div>`;
  }).join("");
  formatMathUnicode(container);
  container._qList = list;
  container._onChange = onChangeCb;
}

async function answerQ(qid, letter, idx, containerId) {
  const res = await api("/api/questions/answer", { method: "POST", body: JSON.stringify({ question_id: qid, selected: letter }) });
  const container = document.getElementById(containerId);
  if (container && container._qList && container._qList[idx]) {
    container._qList[idx].user_attempt = { question_id: qid, selected: letter, is_correct: res.is_correct ? 1 : 0 };
  }
  BOOT = await api("/api/bootstrap");
  renderKPIs();
  if (container && container._onChange) container._onChange();
}

async function saveQError(qid) {
  const all = await api("/api/questions");
  const q = all.questions.find(x => x.id === qid);
  if (!q) return;
  const err = prompt("O que você errou / pegadinha FGV:", `Errei Q${q.num} (${q.topic})`);
  if (!err) return;
  const rule = prompt("Regra de ouro para nunca mais errar:", q.explanation_html.replace(/<[^>]+>/g, "").slice(0, 160));
  if (!rule) return;
  const created = await api("/api/errors", {
    method: "POST",
    body: JSON.stringify({ discipline: q.discipline, topic: q.topic, error_type: "Pegadinha FGV", mistake: err, golden_rule: rule })
  });
  BOOT.errors.unshift(created);
  renderErrors();
  renderKPIs();
  alert("Salvo no Caderno de Erros!");
}

async function loadQuestions() {
  const src = document.getElementById("qSrc").value;
  const disc = document.getElementById("qDisc").value;
  const q = document.getElementById("qSearch").value.trim();
  const data = await api(`/api/questions?source=${encodeURIComponent(src)}&discipline=${encodeURIComponent(disc)}&q=${encodeURIComponent(q)}`);
  QUESTIONS = data.questions;
  let ans = 0, hits = 0;
  QUESTIONS.forEach(x => { if (x.user_attempt) { ans++; if (x.user_attempt.is_correct) hits++; } });
  document.getElementById("qStatsLine").textContent = `${QUESTIONS.length} questões | Respondidas: ${ans} | Acertos: ${hits} (${ans ? ((hits/ans)*100).toFixed(0) : 0}%)`;
  renderQuestionCards(QUESTIONS, document.getElementById("qList"), loadQuestions);
}

async function resetPracticeAttempts() {
  const src = document.getElementById("qSrc").value;
  await api("/api/questions/reset", { method: "POST", body: JSON.stringify({ source: src }) });
  await loadQuestions();
}

async function startSimulado() {
  const name = document.getElementById("simSelect").value;
  const data = await api(`/api/questions?source=${encodeURIComponent(name)}`);
  clearInterval(SIM_STATE.timer);
  const mins = name.includes("45q") ? 150 : 300;
  SIM_STATE = { active: true, name, qs: data.questions, answers: {}, sec: mins * 60, totalSec: mins * 60, timer: null, finished: false, result: null };
  SIM_STATE.timer = setInterval(() => {
    if (SIM_STATE.sec > 0) { SIM_STATE.sec--; drawSimClock(); }
    else finishSimulado();
  }, 1000);
  drawSimClock();
  renderSimArena();
}
function drawSimClock() {
  const s = SIM_STATE.sec;
  document.getElementById("simClock").textContent = `${String(Math.floor(s/3600)).padStart(2,"0")}:${String(Math.floor((s%3600)/60)).padStart(2,"0")}:${String(s%60).padStart(2,"0")}`;
}
function renderSimArena() {
  const arena = document.getElementById("simArena");
  if (!SIM_STATE.active) { arena.innerHTML = ""; return; }
  const qHtml = SIM_STATE.qs.map((q, idx) => {
    const sel = SIM_STATE.answers[q.id];
    const det = SIM_STATE.result ? SIM_STATE.result.details[idx] : null;
    const opts = q.options.map(o => {
      let cls = "opt-btn";
      if (!SIM_STATE.finished && sel === o.letter) cls += " selected";
      if (SIM_STATE.finished && det) {
        if (o.letter === det.answer) cls += " correct";
        else if (o.letter === det.selected) cls += " wrong";
      }
      return `<button class="${cls}" ${SIM_STATE.finished ? "disabled" : ""} onclick="SIM_STATE.answers['${q.id}']='${o.letter}';renderSimArena()"><strong>${o.letter})</strong> ${o.html}</button>`;
    }).join("");
    const exp = SIM_STATE.finished ? `<div class="explain"><strong>Gabarito ${q.answer}:</strong> ${q.explanation_html}</div>` : "";
    return `<div class="q-card" id="simq_${q.num}"><div class="q-meta"><span>Questão ${String(q.num).padStart(2,"0")} • ${q.discipline}</span></div><div class="md-body">${q.stem_html}</div>${opts}${exp}</div>`;
  }).join("");
  const bubbles = SIM_STATE.qs.map((q, idx) => {
    let cls = "bubble";
    if (!SIM_STATE.finished && SIM_STATE.answers[q.id]) cls += " answered";
    if (SIM_STATE.finished && SIM_STATE.result) cls += SIM_STATE.result.details[idx].is_correct ? " ok" : " bad";
    return `<a class="${cls}" href="#simq_${q.num}">${q.num}</a>`;
  }).join("");
  let summary = "";
  if (SIM_STATE.finished && SIM_STATE.result) {
    const r = SIM_STATE.result.run;
    const bdRows = Object.entries(SIM_STATE.result.breakdown).map(([d, v]) => `<tr><td>${d}</td><td>${v.hits}/${v.total}</td><td>${((v.hits/v.total)*100).toFixed(0)}%</td></tr>`).join("");
    summary = `<div class="alert-box ${r.passed ? "alert-ok" : "alert-danger"}" style="margin-bottom:12px;">
      <strong>${r.sim_name}:</strong> Gerais ${r.gerais_hits}/${r.gerais_total} (mín. ${r.gerais_total/2}) • Específicos ${r.espec_hits}/${r.espec_total} (mín. ${r.espec_total/2}) → <strong>${r.passed ? "HABILITADO NOS CORTES" : "ELIMINADO NO CORTE"}</strong>
      <table style="margin-top:8px;"><thead><tr><th>Disciplina</th><th>Acertos</th><th>%</th></tr></thead><tbody>${bdRows}</tbody></table>
    </div>`;
  }
  arena.innerHTML = `${summary}<div class="sim-grid"><div>${qHtml}</div><div class="card" style="position:sticky;top:16px;">
    <h3>Cartão-Resposta (${Object.keys(SIM_STATE.answers).length}/${SIM_STATE.qs.length})</h3>
    <div class="bubble-board">${bubbles}</div>
    ${SIM_STATE.finished ? "" : `<button class="btn-solid" style="width:100%;margin-top:12px;" onclick="finishSimulado()">Finalizar e Corrigir</button>`}
  </div></div>`;
  formatMathUnicode(arena);
}
async function finishSimulado() {
  clearInterval(SIM_STATE.timer);
  const elapsed = Math.round((SIM_STATE.totalSec - SIM_STATE.sec) / 60);
  const res = await api("/api/simulados/submit", { method: "POST", body: JSON.stringify({ sim_name: SIM_STATE.name, answers: SIM_STATE.answers, elapsed_min: elapsed }) });
  SIM_STATE.finished = true; SIM_STATE.result = res;
  BOOT.simulado_runs.unshift(res.run);
  renderSimHistory();
  renderSimArena();
  window.scrollTo({ top: 0, behavior: "smooth" });
}
function renderSimHistory() {
  const sims = BOOT.simulado_runs;
  document.getElementById("simHistoryBox").innerHTML = sims.length
    ? `<h3>Histórico de Simulados</h3><table><thead><tr><th>Data</th><th>Simulado</th><th>Gerais</th><th>Específicos</th><th>Status</th></tr></thead><tbody>` +
      sims.map(s => `<tr><td>${s.created_at}</td><td>${s.sim_name}</td><td>${s.gerais_hits}/${s.gerais_total}</td><td>${s.espec_hits}/${s.espec_total}</td><td><span class="badge ${s.passed ? "b-ok" : "b-fail"}">${s.passed ? "HABILITADO" : "ELIMINADO"}</span></td></tr>`).join("") + `</tbody></table>`
    : "";
}

/* CADERNO DE ERROS */
function renderErrors() {
  document.getElementById("errBody").innerHTML = BOOT.errors.map(e => `<tr>
    <td>${e.created_at}</td><td>${e.discipline}</td><td>${e.topic}</td><td>${e.error_type}</td>
    <td>${e.mistake}</td><td><strong>${e.golden_rule}</strong></td>
    <td style="text-align:center"><input type="checkbox" ${e.reviewed ? "checked" : ""} onchange="toggleErr(${e.id}, this.checked)"></td>
    <td><button class="btn-danger" onclick="delErr(${e.id})">×</button></td>
  </tr>`).join("");
}
async function addError() {
  const row = await api("/api/errors", { method: "POST", body: JSON.stringify({ discipline: errDisc.value, topic: errTopic.value, error_type: errType.value, mistake: errMistake.value, golden_rule: errRule.value }) });
  BOOT.errors.unshift(row);
  errTopic.value = errMistake.value = errRule.value = "";
  renderErrors();
  renderKPIs();
}
async function toggleErr(id, rev) { await api(`/api/errors/${id}`, { method: "PATCH", body: JSON.stringify({ reviewed: rev }) }); }
async function delErr(id) {
  await api(`/api/errors/${id}`, { method: "DELETE" });
  BOOT.errors = BOOT.errors.filter(x => x.id !== id);
  renderErrors(); renderKPIs();
}

/* 4. REVISÃO (ANKI + DISCURSIVA) */
function setRevTab(tab, btn) {
  document.getElementById("revAnki").style.display = tab === "anki" ? "block" : "none";
  document.getElementById("revDisc").style.display = tab === "disc" ? "block" : "none";
  const btns = document.querySelectorAll("#v-revisao .subtab-btn");
  btns.forEach(b => b.classList.remove("active"));
  if (btn) btn.classList.add("active");
  else { const i = tab === "disc" ? 1 : 0; if (btns[i]) btns[i].classList.add("active"); }
}

async function openFlashcardsForDisc(code) {
  const d = BOOT.disciplines.find(x => x.code === code);
  showView("v-revisao");
  setRevTab("anki");
  if (d && d.anki_tags.length) {
    document.getElementById("fcTag").value = d.anki_tags[0];
    document.getElementById("fcOnlyDue").checked = false;
    await loadFlashcards();
  }
}

async function loadFlashcards() {
  const tag = document.getElementById("fcTag").value || "ALL";
  const due = document.getElementById("fcOnlyDue").checked ? "1" : "0";
  const data = await api(`/api/flashcards?tag=${encodeURIComponent(tag)}&due=${due}`);
  if (document.getElementById("fcTag").options.length === 0) {
    document.getElementById("fcTag").innerHTML = `<option value="ALL">Todas as Tags (${data.total})</option>` + data.tags.map(t => `<option>${t}</option>`).join("");
  }
  FLASHCARDS = data.cards; FC_IDX = 0; FC_REVEALED = false;
  renderFlashcard();
}
function renderFlashcard() {
  const stage = document.getElementById("fcStage");
  document.getElementById("fcCounter").textContent = `${FLASHCARDS.length} cartões na fila`;
  if (!FLASHCARDS.length) {
    stage.innerHTML = `<div class="alert-box alert-ok">Nenhum cartão pendente neste filtro! Desmarque "Apenas devidos hoje" para revisar livremente.</div>`;
    return;
  }
  const c = FLASHCARDS[FC_IDX % FLASHCARDS.length];
  stage.innerHTML = `<div class="flash-box">
    <div>
      <div style="display:flex;justify-content:space-between;font-size:.76rem;color:var(--muted);font-weight:700;">
        <span>${c.tag} • Cartão ${FC_IDX + 1}/${FLASHCARDS.length}</span>
        <span>Reps: ${c.reps} • Intervalo: ${c.interval_days}d</span>
      </div>
      <div class="flash-front">${c.front}</div>
      ${FC_REVEALED ? `<div class="flash-back">${c.back}</div>` : `<button class="btn-solid" onclick="revealCard()">Mostrar Resposta (Espaço)</button>`}
    </div>
    ${FC_REVEALED ? `<div class="grade-bar">
      <button class="btn-danger" onclick="gradeCard(1)">1 — Errei (1d)</button>
      <button class="btn-outline" onclick="gradeCard(2)">2 — Difícil</button>
      <button class="btn-solid" onclick="gradeCard(3)">3 — Bom</button>
      <button class="btn-outline" style="border-color:var(--ok);color:var(--ok);" onclick="gradeCard(4)">4 — Fácil</button>
    </div>` : ""}
  </div>`;
  formatMathUnicode(stage);
}
function revealCard() { FC_REVEALED = true; renderFlashcard(); }
async function gradeCard(grade) {
  const c = FLASHCARDS[FC_IDX % FLASHCARDS.length];
  await api("/api/flashcards/review", { method: "POST", body: JSON.stringify({ card_id: c.id, grade }) });
  if (document.getElementById("fcOnlyDue").checked) FLASHCARDS.splice(FC_IDX, 1);
  else FC_IDX = (FC_IDX + 1) % FLASHCARDS.length;
  FC_REVEALED = false;
  BOOT = await api("/api/bootstrap");
  renderKPIs(); renderFlashcard();
}

function populateEssayPrompts() {
  document.getElementById("esSelect").innerHTML = BOOT.essay_prompts.map((p, i) => `<option value="${i}">${p.title}</option>`).join("");
  selectEssayPrompt();
}
function selectEssayPrompt() {
  const p = BOOT.essay_prompts[Number(document.getElementById("esSelect").value || 0)];
  if (!p) return;
  document.getElementById("esPrompt").innerHTML = `<strong>Enunciado:</strong> ${p.prompt}`;
  document.getElementById("esModelBox").textContent = p.model_answer || "Use a rubrica ao lado.";
}
function toggleEssayModel() { const b = document.getElementById("esModelBox"); b.style.display = b.style.display === "none" ? "block" : "none"; }
function updateEssayLines() {
  const txt = document.getElementById("esText").value;
  let est = 0; (txt ? txt.split("\n") : []).forEach(l => { est += Math.max(1, Math.ceil(l.length / 88)); });
  const words = txt.trim() ? txt.trim().split(/\s+/).length : 0;
  document.getElementById("esLineInfo").innerHTML = `Linhas estimadas: <strong>${est}/30</strong> • Palavras: ${words} ${est > 30 ? "<span class='badge b-fail'>Excedeu 30 linhas!</span>" : "<span class='badge b-ok'>OK</span>"}`;
  return est;
}
function startEssayTimer(mins) {
  clearInterval(ES_INT); ES_SEC = mins * 60;
  ES_INT = setInterval(() => { if (ES_SEC > 0) ES_SEC--; document.getElementById("esClock").textContent = `${String(Math.floor(ES_SEC/60)).padStart(2,"0")}:${String(ES_SEC%60).padStart(2,"0")}`; }, 1000);
}
function syncPenalties() {
  const voc = Math.max(0, Number(document.getElementById("rVocErr")?.value || 0));
  const norm = Math.max(0, Number(document.getElementById("rNormErr")?.value || 0));
  const pen = Number((voc * 0.5 + norm * 0.25).toFixed(2));
  const rPenEl = document.getElementById("rPen");
  if (rPenEl) rPenEl.value = String(pen);
  calcRubric();
}
function calcRubric() {
  const tot = Math.max(0, Number(r1.value||0) + Number(r2.value||0) + Number(r3.value||0) - Number(rPen.value||0));
  const ok = tot >= 10;
  rBox.className = "alert-box " + (ok ? "alert-ok" : "alert-danger");
  rBox.innerHTML = `Nota: <strong>${tot.toFixed(1)} / 20,0</strong> — ${ok ? "APROVADO (>= 10,0)" : "ELIMINADO (< 10,0)"}`;
  return tot;
}
async function saveEssay() {
  const p = BOOT.essay_prompts[Number(document.getElementById("esSelect").value || 0)];
  const row = await api("/api/essays", { method: "POST", body: JSON.stringify({ prompt_id: p ? p.id : "livre", title: p ? p.title : "Livre", content: esText.value, lines_est: updateEssayLines(), score: calcRubric(), rubric: { r1: +r1.value, r2: +r2.value, r3: +r3.value, pen: +rPen.value } }) });
  BOOT.essays_history.unshift(row); renderEssaysHistory(); alert("Discursiva salva no SQLite!");
}
function renderEssaysHistory() {
  esHistory.innerHTML = BOOT.essays_history.map(e => `<div style="display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px solid var(--border)">
    <span><strong>${e.created_at}</strong> — ${e.title.slice(0,40)} (${e.lines_est}L)</span>
    <span><strong>${Number(e.score).toFixed(1)}/20</strong> <button class="btn-danger" onclick="delEssay(${e.id})">×</button></span>
  </div>`).join("") || "<em style='color:var(--muted)'>Nenhuma discursiva salva.</em>";
}
async function delEssay(id) { await api(`/api/essays/${id}`, { method: "DELETE" }); BOOT.essays_history = BOOT.essays_history.filter(x => x.id !== id); renderEssaysHistory(); }

/* 5. PLANO 15 SEMANAS, TIMER & NOTA */
function setPlanoTab(tab, btn) {
  document.getElementById("plWeeks").style.display = tab === "weeks" ? "block" : "none";
  document.getElementById("plEdital").style.display = tab === "edital73" ? "block" : "none";
  document.querySelectorAll("#v-plano .subtab-btn").forEach(b => b.classList.remove("active"));
  if (btn) btn.classList.add("active");
}
function renderWeeks() {
  wkBody.innerHTML = BOOT.weeks.map(w => `<tr>
    <td><strong>${w.w}</strong></td><td>${w.p}</td><td><span class="badge b-comp">${w.f}</span></td>
    <td>${w.e}</td><td>${w.g}</td><td>${w.m}</td><td>${w.meta}</td>
    <td style="text-align:center"><input type="checkbox" ${w.done ? "checked" : ""} onchange="toggleWeek('${w.w}', this.checked)"></td>
  </tr>`).join("");
}
async function toggleWeek(code, done) { await api(`/api/weeks/${code}`, { method: "PATCH", body: JSON.stringify({ done }) }); }
function setPom(mins) { clearInterval(POM_INT); POM_RUN = false; POM_SEC = mins * 60; pomBtn.textContent = "Iniciar"; drawPom(); }
function drawPom() { pomDisp.textContent = `${String(Math.floor(POM_SEC/60)).padStart(2,"0")}:${String(POM_SEC%60).padStart(2,"0")}`; }
function togglePom() {
  if (POM_RUN) { clearInterval(POM_INT); POM_RUN = false; pomBtn.textContent = "Retomar"; }
  else {
    POM_RUN = true; pomBtn.textContent = "Pausar";
    POM_INT = setInterval(() => { if (POM_SEC > 0) { POM_SEC--; drawPom(); } else { clearInterval(POM_INT); POM_RUN = false; pomBtn.textContent = "Iniciar"; alert("Bloco concluído!"); } }, 1000);
  }
}
async function addStudyLog() {
  const row = await api("/api/logs", { method: "POST", body: JSON.stringify({ discipline: logDisc.value, activity_type: logAct.value, minutes: +logMin.value }) });
  BOOT.logs.unshift(row); BOOT.total_minutes += row.minutes; renderLogs(); renderKPIs();
}
function renderLogs() {
  logHistory.innerHTML = BOOT.logs.map(l => `<div style="display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px solid var(--border)">
    <span><strong>${l.created_at}</strong> — ${l.discipline} (${l.activity_type})</span>
    <span><strong>${l.minutes}m</strong> <button class="btn-danger" onclick="delLog(${l.id}, ${l.minutes})">×</button></span>
  </div>`).join("") || "<em style='color:var(--muted)'>Sem registros.</em>";
}
async function delLog(id, mins) {
  await api(`/api/logs/${id}`, { method: "DELETE" });
  BOOT.logs = BOOT.logs.filter(x => x.id !== id); BOOT.total_minutes = Math.max(0, BOOT.total_minutes - mins);
  renderLogs(); renderKPIs();
}
function calcScore() {
  const g = Math.min(30, Math.max(0, +nGer.value||0)), e = Math.min(60, Math.max(0, +nEsp.value||0));
  const d1 = Math.min(20, Math.max(0, +nD1.value||0)), d2 = Math.min(20, Math.max(0, +nD2.value||0));
  const tit = Math.min(10, (+nAcad.value||0) + Math.min(5, Math.max(0, Math.floor(+nExp.value||0))));
  const tot = g + e + d1 + d2 + tit;
  const fails = [];
  if (g < 15) fails.push("Gerais < 15");
  if (e < 30) fails.push("Específicos < 30");
  if (d1 < 10) fails.push("D1 < 10");
  if (d2 < 10) fails.push("D2 < 10");
  nBox.className = "alert-box " + (fails.length ? "alert-danger" : "alert-ok");
  nBox.innerHTML = fails.length
    ? `<strong>ELIMINADO:</strong> ${fails.join(" | ")} — Total: ${tot.toFixed(1)}/140`
    : `<strong>APROVADO NOS CORTES</strong><br>Objetiva: ${g+e}/90 | Discursiva: ${(d1+d2).toFixed(1)}/40 | Títulos: ${tit}/10<br><strong>TOTAL: ${tot.toFixed(1)} / 140,0</strong>`;
}

function openSpecialDoc(relPath, title) {
  document.getElementById("mediaModalTitle").textContent = title || relPath;
  const fr = document.getElementById("mediaModalFrame");
  const md = document.getElementById("mediaModalMd");
  if (md) md.style.display = "none";
  if (fr) { fr.style.display = "block"; fr.src = mediaUrl(relPath); }
  document.getElementById("mediaModal").style.display = "block";
}

async function openDocModal(relPath, title) {
  document.getElementById("mediaModalTitle").textContent = title || relPath;
  const fr = document.getElementById("mediaModalFrame");
  const md = document.getElementById("mediaModalMd");
  if (fr) { fr.style.display = "none"; fr.src = "about:blank"; }
  if (md) {
    md.style.display = "block";
    md.innerHTML = "<p>Carregando documento...</p>";
    const safePath = relPath.split("/").map(encodeURIComponent).join("/");
    const data = await api(`/api/docs/${safePath}`);
    md.innerHTML = data.html;
    formatMathUnicode(md);
    md.scrollTop = 0;
  }
  document.getElementById("mediaModal").style.display = "block";
}

/* CENTRAL DE 12 VIDEOAULAS & 8 PODCASTS */
function setMediaTab(tab, btn) {
  MEDIA_TAB = tab === "podcasts" ? "podcasts" : "videos";
  const vPane = document.getElementById("mediaVideosPane");
  const pPane = document.getElementById("mediaPodcastsPane");
  if (vPane) vPane.style.display = MEDIA_TAB === "videos" ? "block" : "none";
  if (pPane) pPane.style.display = MEDIA_TAB === "podcasts" ? "block" : "none";
  document.querySelectorAll("#v-videos .subtab-btn").forEach(b => b.classList.remove("active"));
  if (btn) btn.classList.add("active");
  else {
    const targetBtn = document.getElementById(MEDIA_TAB === "podcasts" ? "tabBtnPodcasts" : "tabBtnVideos");
    if (targetBtn) targetBtn.classList.add("active");
  }
}

function setVidSpeed(elId, spd) {
  const el = document.getElementById(elId);
  if (el) el.playbackRate = spd;
}

function skipAudio(elId, secs) {
  const el = document.getElementById(elId);
  if (!el) return;
  const maxT = Number.isFinite(el.duration) ? el.duration : el.currentTime + 3600;
  el.currentTime = Math.min(maxT, Math.max(0, el.currentTime + secs));
}

function openVideoByCode(code) {
  CURRENT_VIDEO_CODE = code;
  showView("v-videos");
  setMediaTab("videos");
  renderVideosView();
}

function openPodcastByCode(code) {
  CURRENT_PODCAST_CODE = code;
  showView("v-videos");
  setMediaTab("podcasts");
  renderPodcastsView();
}

function renderVideosView() {
  const list = BOOT.videos_catalog || [];
  if (!list.length) return;
  const watchedCount = list.filter(v => v.watched).length;
  document.getElementById("vidProgressSub").textContent = `${watchedCount} / ${list.length} videoaulas concluídas`;
  const idx = Math.max(0, list.findIndex(v => v.code === CURRENT_VIDEO_CODE));
  const cur = list[idx] || list[0];
  CURRENT_VIDEO_CODE = cur.code;
  const nextVid = list[(idx + 1) % list.length];

  document.getElementById("mainVideoStage").innerHTML = `
    <div style="font-size:.76rem;color:var(--primary-2);font-weight:700;margin-bottom:4px;">${cur.axis} • ${cur.disc}</div>
    <h3 style="margin:0 0 8px;">${cur.title}</h3>
    <video id="hubVideoPlayer" controls style="width:100%;max-height:460px;border-radius:10px;background:#000;" src="${mediaUrl(cur.path)}"></video>
    <div class="filters" style="margin-top:10px;">
      <button class="btn-outline" onclick="setVidSpeed('hubVideoPlayer', 1.0)">1.0x</button>
      <button class="btn-outline" onclick="setVidSpeed('hubVideoPlayer', 1.25)">1.25x</button>
      <button class="btn-outline" onclick="setVidSpeed('hubVideoPlayer', 1.5)">1.5x</button>
      <button class="btn-outline" onclick="setVidSpeed('hubVideoPlayer', 2.0)">2.0x</button>
      <button class="${cur.watched ? 'btn-outline' : 'btn-solid'}" onclick="toggleVideoWatched('${cur.code}', ${!cur.watched})">
        ${cur.watched ? '✓ Aula Assistida (Desmarcar)' : '✓ Marcar como Assistida'}
      </button>
      <button class="btn-outline" onclick="openVideoByCode('${nextVid.code}')">Próxima (${nextVid.code}) →</button>
    </div>`;

  const grouped = {};
  list.forEach(v => { (grouped[v.axis] = grouped[v.axis] || []).push(v); });
  document.getElementById("vidPlaylist").innerHTML = Object.entries(grouped).map(([axis, items]) => {
    const rows = items.map(v => `
      <button class="vid-item ${v.code === cur.code ? 'active' : ''} ${v.watched ? 'watched' : ''}" onclick="openVideoByCode('${v.code}')">
        <div>
          <div style="font-size:.81rem;font-weight:700;color:var(--primary);">▶ ${v.title}</div>
          <div style="font-size:.73rem;color:var(--muted);">${v.disc}</div>
        </div>
        <span class="badge ${v.watched ? 'b-ok' : 'b-comp'}">${v.watched ? 'Assistida' : 'Pendente'}</span>
      </button>`).join("");
    return `<div style="font-size:.72rem;font-weight:800;text-transform:uppercase;color:var(--muted);margin:8px 4px 5px;">${axis}</div>${rows}`;
  }).join("");
}

async function toggleVideoWatched(code, watched) {
  await api(`/api/videos/${code}`, { method: "PATCH", body: JSON.stringify({ watched }) });
  const item = (BOOT.videos_catalog || []).find(v => v.code === code);
  if (item) item.watched = watched;
  BOOT.counts.videos_watched = (BOOT.videos_catalog || []).filter(v => v.watched).length;
  renderKPIs();
  renderVideosView();
  if (document.getElementById("v-materia").classList.contains("active") && MAT_TAB === "midia") renderMateriaView();
}

async function toggleRoteiroVideos() {
  const box = document.getElementById("vidRoteiroBox");
  if (box.style.display === "block") { box.style.display = "none"; return; }
  const data = await api("/api/docs/Videoaulas/Roteiros_e_Guia_12_Videoaulas_BCB.md");
  box.innerHTML = data.html;
  formatMathUnicode(box);
  box.style.display = "block";
}

function renderPodcastsView() {
  const list = BOOT.podcasts_catalog || [];
  if (!list.length) return;
  const listenedCount = list.filter(p => p.listened).length;
  const sub = document.getElementById("podProgressSub");
  if (sub) sub.textContent = `${listenedCount} / ${list.length} podcasts ouvidos`;
  const idx = Math.max(0, list.findIndex(p => p.code === CURRENT_PODCAST_CODE));
  const cur = list[idx] || list[0];
  CURRENT_PODCAST_CODE = cur.code;
  const nextEp = list[(idx + 1) % list.length];

  document.getElementById("mainPodcastStage").innerHTML = `
    <div class="podcast-hero">
      <div class="podcast-meta-row">
        <span class="podcast-chip">${cur.code}</span>
        <span class="podcast-chip">${cur.disc}</span>
        <span class="podcast-chip">⏱ ${cur.duration}</span>
        <span>${cur.axis}</span>
      </div>
      <h3>🎧 ${cur.title}</h3>
      <audio id="hubPodcastPlayer" controls preload="metadata" class="podcast-audio" src="${mediaUrl(cur.path)}"></audio>
    </div>
    <div class="filters" style="margin-top:10px;">
      <button class="btn-outline" onclick="skipAudio('hubPodcastPlayer', -15)">-15s</button>
      <button class="btn-outline" onclick="skipAudio('hubPodcastPlayer', 15)">+15s</button>
      <button class="btn-outline" onclick="setVidSpeed('hubPodcastPlayer', 1.0)">1.0x</button>
      <button class="btn-outline" onclick="setVidSpeed('hubPodcastPlayer', 1.25)">1.25x</button>
      <button class="btn-outline" onclick="setVidSpeed('hubPodcastPlayer', 1.5)">1.5x</button>
      <button class="btn-outline" onclick="setVidSpeed('hubPodcastPlayer', 2.0)">2.0x</button>
      <button class="${cur.listened ? 'btn-outline' : 'btn-solid'}" onclick="togglePodcastListened('${cur.code}', ${!cur.listened})">
        ${cur.listened ? '✓ Ouvido (Desmarcar)' : '✓ Marcar como Ouvido'}
      </button>
      <button class="btn-outline" onclick="openPodcastByCode('${nextEp.code}')">Próximo (${nextEp.code}) →</button>
    </div>`;

  const grouped = {};
  list.forEach(p => { (grouped[p.axis] = grouped[p.axis] || []).push(p); });
  document.getElementById("podPlaylist").innerHTML = Object.entries(grouped).map(([axis, items]) => {
    const rows = items.map(p => `
      <button class="vid-item ${p.code === cur.code ? 'active' : ''} ${p.listened ? 'watched' : ''}" onclick="openPodcastByCode('${p.code}')">
        <div>
          <div style="font-size:.81rem;font-weight:700;color:var(--primary);">🎧 ${p.title}</div>
          <div style="font-size:.73rem;color:var(--muted);">${p.disc} • ${p.duration}</div>
        </div>
        <span class="badge ${p.listened ? 'b-ok' : 'b-comp'}">${p.listened ? 'Ouvido' : 'Pendente'}</span>
      </button>`).join("");
    return `<div style="font-size:.72rem;font-weight:800;text-transform:uppercase;color:var(--muted);margin:8px 4px 5px;">${axis}</div>${rows}`;
  }).join("");
}

async function togglePodcastListened(code, listened) {
  await api(`/api/podcasts/${code}`, { method: "PATCH", body: JSON.stringify({ listened }) });
  const item = (BOOT.podcasts_catalog || []).find(p => p.code === code);
  if (item) item.listened = listened;
  BOOT.counts.podcasts_listened = (BOOT.podcasts_catalog || []).filter(p => p.listened).length;
  renderKPIs();
  renderPodcastsView();
  if (document.getElementById("v-materia").classList.contains("active") && MAT_TAB === "midia") renderMateriaView();
}

async function toggleGuiaPodcasts() {
  const box = document.getElementById("podGuiaBox");
  if (box.style.display === "block") { box.style.display = "none"; return; }
  const data = await api("/api/docs/Podcasts/Guia_Podcasts_Auditor_BCB_2026.md");
  box.innerHTML = data.html;
  formatMathUnicode(box);
  box.style.display = "block";
}

async function exportBackup() {
  const data = await api("/api/backup/export");
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }));
  a.download = "BCB_2026_SQLite_Backup.json";
  a.click();
}
async function importBackup(ev) {
  const f = ev.target.files[0]; if (!f) return;
  await api("/api/backup/import", { method: "POST", body: JSON.stringify(JSON.parse(await f.text())) });
  await bootstrap();
  alert("Backup restaurado!");
}

document.addEventListener("click", (e) => {
  if (!e.target.closest(".nav-item-wrap")) closeDropdowns();
});
document.getElementById("esText").addEventListener("input", updateEssayLines);
document.addEventListener("keydown", e => {
  if (!document.getElementById("v-revisao").classList.contains("active")) return;
  if (document.getElementById("revAnki").style.display === "none") return;
  if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA") return;
  if (e.code === "Space") { e.preventDefault(); if (!FC_REVEALED) revealCard(); }
  if (FC_REVEALED && ["1","2","3","4"].includes(e.key)) gradeCard(Number(e.key));
});

bootstrap();
