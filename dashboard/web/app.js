/* Tela Kids dashboard (vanilla JS). Data: /api/*, media: /media?p=, thumbs: /thumb, /img. */
"use strict";
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const S = {
  lang: localStorage.getItem("tk_lang") || "th",
  theme: localStorage.getItem("tk_theme") || "light",
  sys: null, stories: null, story: null, slug: null, part: null, tab: "timeline", take: null, compare: null,
  filter: "all", find: "", select: false, selected: new Set(), autoplay: false, playAll: false,
  libFilter: localStorage.getItem("tk_lib") || "all", dirty: false, fixes: [], route: "",
};
const MAIN = "t768";
const SEC = 8;

function t(k, vars) {
  let s = (I18N[S.lang] && I18N[S.lang][k]) || I18N.th[k] || k;
  if (vars) for (const [a, b] of Object.entries(vars)) s = s.replace("{" + a + "}", b);
  return s;
}
function esc(s) { return String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
function pad(n) { return String(n).padStart(2, "0"); }
function mmss(s) {
  if (s == null) return "–"; s = Math.round(s);
  return s >= 3600 ? Math.floor(s / 3600) + ":" + pad(Math.floor(s % 3600 / 60)) + ":" + pad(s % 60) : Math.floor(s / 60) + ":" + pad(s % 60);
}
function media(p, v) { return "/media?p=" + encodeURIComponent(p) + (v ? "&v=" + Math.round(v) : ""); }
function img(p, w) { return "/img?p=" + encodeURIComponent(p) + "&w=" + (w || 400); }
async function get(u) { const r = await fetch(u); const j = await r.json(); if (!r.ok) throw new Error(j.error || r.status); return j; }
async function post(u, b) {
  const r = await fetch(u, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(b || {}) });
  const j = await r.json(); if (!r.ok) throw new Error(j.error || r.status); return j;
}
let toastT;
function toast(msg, err) {
  let el = $(".toast"); if (!el) { el = document.createElement("div"); document.body.append(el); }
  el.className = "toast" + (err ? " err" : ""); el.textContent = msg; clearTimeout(toastT);
  toastT = setTimeout(() => el.remove(), err ? 6000 : 2600);
}
function lightbox(src) {
  const d = document.createElement("div"); d.className = "lightbox"; d.innerHTML = `<img src="${src}">`;
  d.onclick = () => d.remove(); document.body.append(d);
}
const ICON = {
  speak: '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
  play: '<svg width="13" height="13" viewBox="0 0 24 24"><path d="M7 4l14 8-14 8z" fill="currentColor"/></svg>',
  stop: '<svg width="12" height="12" viewBox="0 0 24 24"><rect x="5" y="5" width="14" height="14" fill="currentColor"/></svg>',
  dl: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v12m0 0l-5-5m5 5l5-5M4 21h16"/></svg>',
  redo: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 12a8 8 0 1 1-3-6.2M20 4v5h-5"/></svg>',
  x: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  ok: '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M5 12l5 5L20 7"/></svg>',
};

/* ------------------------------------------------------------------ shell */
function applyLang() {
  document.documentElement.lang = S.lang;
  $$("[data-t]").forEach(e => e.textContent = t(e.dataset.t));
  $("#lang").value = S.lang;
}
function applyTheme() { document.documentElement.dataset.theme = S.theme; }
$("#lang").onchange = e => { S.lang = e.target.value; localStorage.setItem("tk_lang", S.lang); applyLang(); render(true); renderTop(); };
$("#theme").onclick = () => { S.theme = S.theme === "dark" ? "light" : "dark"; localStorage.setItem("tk_theme", S.theme); applyTheme(); };

function renderTop() {
  const s = S.sys, el = $("#top");
  if (!s) { el.innerHTML = `<span class="muted">${t("loading")}</span>`; return; }
  const tl = (s.tela || [])[0];
  let gpu;
  if (s.gpu_ok === false) gpu = `<span class="dot bad"></span>${t("gpu")} <b>${t("gpu_lost")}</b>`;
  else if (tl) gpu = `<span class="dot run"></span>${t("gpu")} <b>${esc(tl.project || "?")}${tl.slug ? " · " + esc(tl.slug) + " p" + pad(tl.part) : ""}</b>`;
  else if ((s.scripts || []).length) gpu = `<span class="dot warn"></span>${t("gpu")} <b>${esc(s.scripts[0].project)} · ${esc(s.scripts[0].script)}</b>`;
  else gpu = `<span class="dot ok"></span>${t("gpu")} <b>${t("gpu_free")}</b>`;
  const okc = s.commit_free_gb >= s.need_gb;
  el.innerHTML = `
    <div class="it"><span class="dot ${s.tela_installed ? "ok" : "bad"}"></span><b>${t(s.tela_installed ? "tela_ok" : "tela_missing")}</b></div>
    <div class="it">${gpu}</div>
    <div class="it"><span class="dot ${s.comfy && s.comfy.length ? "warn" : ""}"></span>${t("comfy")} <b>${t(s.comfy && s.comfy.length ? "comfy_on" : "comfy_off")}</b></div>
    <div class="it gate ${okc ? "ok" : "bad"}">${t("commit")} <b>${s.commit_free_gb}</b> / ${t("need")} ${s.need_gb} GB</div>
    <div class="it">${t("ram")} <b>${s.ram_used_gb} / ${s.ram_total_gb} GB</b></div>
    <div class="it">${t("vram")} <b>${s.vram_used_gb ?? "–"} / ${s.vram_total_gb ?? "–"} GB</b></div>
    ${s.dry_run ? `<span class="dry">${t("dry")}</span>` : ""}
    <span class="spacer"></span>
    <button class="qbtn" onclick="location.hash='#/jobs'">${t("queue")} ${s.queue}</button>`;
  const q = $("#qcount"); q.hidden = !s.queue; q.textContent = s.queue;
}
async function pollSys() {
  try { S.sys = await get("/api/system"); renderTop(); } catch (e) { /* server restarting */ }
}

/* ------------------------------------------------------------------ router */
function parseHash() {
  const h = location.hash.replace(/^#\/?/, "").split("/");
  if (h[0] === "story" && h[1]) return { page: "story", slug: h[1], part: h[2] ? +h[2] : null };
  if (["jobs", "fixes", "settings"].includes(h[0])) return { page: h[0] };
  return { page: "library" };
}
window.addEventListener("hashchange", () => render());
async function render(soft) {
  const r = parseHash();
  $$(".nav a").forEach(a => a.classList.toggle("on", a.dataset.nav === (r.page === "story" ? "library" : r.page)));
  const key = r.page + (r.slug || "");
  const pageChanged = key !== S.route; S.route = key;
  if (r.page === "library") return pageLibrary();
  if (r.page === "story") return pageStory(r, pageChanged, soft);
  if (r.page === "jobs") return pageJobs();
  if (r.page === "fixes") return pageFixes();
  if (r.page === "settings") return pageSettings();
}

/* ------------------------------------------------------------------ library */
function stageChips(st) {
  const done = st.rendered >= st.parts && st.parts > 0;
  const items = [
    ["st_script", st.script], ["st_voices", st.voices], ["st_cast", st.cast], ["st_music", st.music],
    ["st_render", done ? true : st.rendered > 0 ? "p" : false],
    ["st_review", st.approved >= st.parts ? true : st.approved > 0 ? "p" : false],
    ["st_assemble", st.assembled], ["st_post", st.post_text], ["st_posted", st.posted]];
  return `<div class="stages">${items.map(([k, v]) => `<span class="${v === true ? "y" : v ? "p" : ""}">${t(k)}</span>`).join("")}</div>`;
}
function libGroup(s) {
  const st = s.stages || {};
  if (!st.rendered && !st.assembled) return "script";
  if (st.assembled && st.approved >= st.parts) return "done";
  if (st.assembled) return "review";
  return "work";
}
async function pageLibrary() {
  const v = $("#view");
  if (!S.stories) v.innerHTML = `<div class="empty-note">${t("loading")}</div>`;
  let drafts = [];
  try { [S.stories, drafts] = await Promise.all([get("/api/stories"), get("/api/drafting")]); } catch (e) { return toast(e.message, true); }
  if (parseHash().page !== "library") return;
  const counts = { all: S.stories.length, work: 0, review: 0, done: 0, script: 0 };
  S.stories.forEach(s => counts[libGroup(s)]++);
  const list = S.stories.filter(s => S.libFilter === "all" || libGroup(s) === S.libFilter);
  v.innerHTML = `
    <div class="libhead"><h1>${t("nav_library")}</h1>
      <div class="seg">${["all", "work", "review", "done", "script"].map(k =>
        `<button data-f="${k}" class="${S.libFilter === k ? "on" : ""}">${t("f_" + k)} ${counts[k]}</button>`).join("")}</div>
      <span style="flex:1"></span><button class="btn pri" id="newstory">+ ${t("new_story")}</button></div>
    <div class="grid">${drafts.map(x => `<div class="card story draft" onclick="location.hash='#/jobs'"><div class="cover empty">${ICON.redo} ${t("drafting")}</div>
      <div class="body"><div class="t">${esc(x.title)}</div><div class="meta"><span>${esc(x.slug)}</span><span>${esc(x.backend || "")}</span>
      <span class="pill ${x.status === "running" ? "running" : "queued"}">${t("j_" + x.status)}</span></div></div></div>`).join("")}${list.map(storyCard).join("")}</div>`;
  $("#newstory", v).onclick = newStoryDialog;
  $$(".seg button", v).forEach(b => b.onclick = () => { S.libFilter = b.dataset.f; localStorage.setItem("tk_lib", S.libFilter); pageLibrary(); });
  $$(".story", v).forEach(c => c.onclick = () => location.hash = "#/story/" + c.dataset.slug);
}
function storyCard(s) {
  if (s.error) return `<div class="card story" data-slug="${s.slug}"><div class="body"><div class="t">${esc(s.slug)}</div><div class="small" style="color:var(--bad)">${esc(s.error)}</div></div></div>`;
  const st = s.stages, n = st.parts || 1;
  return `<div class="card story" data-slug="${s.slug}">
    <div class="cover ${s.cast_img ? "" : "empty"}" ${s.cast_img ? `style="background-image:url('${img(s.cast_img, 640)}')"` : ""}>${s.cast_img ? "" : t("st_cast") + " –"}</div>
    <div class="body">
      <div class="t">${s.episode ? `<span class="muted">${t("ep")} ${s.episode} · </span>` : ""}${esc(s.title)}</div>
      <div class="meta"><span>${mmss(s.final_s || s.length_s)}</span><span>${s.parts} ${t("parts")}</span>
        <span>${t("rendered")} ${st.rendered}/${st.parts}</span><span>${t("approved")} ${st.approved}/${st.parts}</span>
        ${s.fixes ? `<span style="color:var(--bad)">${t("fixes")} ${s.fixes}</span>` : ""}</div>
      <div class="bar"><i class="a" style="width:${st.approved / n * 100}%"></i><i class="r" style="width:${Math.max(st.rendered - st.approved, 0) / n * 100}%"></i></div>
      ${stageChips(st)}
    </div></div>`;
}

/* ------------------------------------------------------------------ story page */
function pstate(p) {
  if (p.job) return p.job;
  if (!p.has_main) return "missing";
  const s = p.review && p.review.status;
  return s === "ok" ? "ok" : s === "fix" ? "fix" : "review";
}
function pillOf(st) { return `<span class="pill ${st}">${t("s_" + st)}</span>`; }
function partOf(n) { return S.story && S.story.parts.find(p => p.n === n); }
function curPart() { return partOf(S.part); }
function takeOf(p, tag) { return p && p.takes.find(x => x.tag === tag); }

async function loadStory(slug) {
  const d = await get("/api/story/" + slug);
  S.story = d; S.slug = slug; return d;
}
async function pageStory(r, pageChanged, soft) {
  const v = $("#view");
  if (pageChanged || !S.story || S.story.slug !== r.slug) {
    v.innerHTML = `<div class="empty-note">${t("loading")}</div>`;
    S.selected.clear(); S.select = false; S.tab = S.tab || "timeline";
    try { await loadStory(r.slug); } catch (e) { v.innerHTML = `<div class="empty-note">${esc(e.message)}</div>`; return; }
    if (!r.part) S.tab = S.story.parts.some(p => p.has_main) ? (S.tab === "prep" ? "timeline" : S.tab) : "prep";
  }
  const d = S.story;
  const want = r.part && partOf(r.part) ? r.part : (S.part && partOf(S.part) && !pageChanged ? S.part : d.parts[0].n);
  const partChanged = want !== S.part || pageChanged;
  S.part = want;
  if (partChanged) { S.take = null; S.compare = null; S.dirty = false; }
  const p = curPart();
  if (!S.take || !takeOf(p, S.take)) S.take = p.takes.length ? p.takes[0].tag : null;
  if (pageChanged || soft || !$("#shead")) renderStoryShell();
  if (S.tab === "timeline") {
    if (partChanged || soft || !$("#lp")) { renderLeft(true); renderPlayer(); }
    renderRight(); renderTimeline(partChanged);
  }
}
function renderStoryShell() {
  const d = S.story, v = $("#view");
  const tabs = ["prep", "timeline", "script", "cast", "qc", "post"];
  v.innerHTML = `
    <div class="crumb"><a href="#/">${t("all_stories")}</a> › <span>${d.episode ? t("ep") + " " + d.episode + " · " : ""}${esc(d.title)}</span></div>
    <div class="shead" id="shead"><h1>${esc(d.title)}</h1>
      <div class="tabs">${tabs.map(k => `<a href="javascript:void 0" data-tab="${k}" class="${S.tab === k ? "on" : ""}">${t("tab_" + k)}</a>`).join("")}</div>
      <div class="right">
        ${d.prev ? `<a class="btn" href="#/story/${d.prev}">‹ ${t("prev_story")}</a>` : ""}
        ${d.next ? `<a class="btn" href="#/story/${d.next}">${t("next_story")} ›</a>` : ""}
      </div></div>
    <div id="tabview"></div>`;
  $$(".tabs a", v).forEach(a => a.onclick = () => { S.tab = a.dataset.tab; renderStoryShell(); if (S.tab === "timeline") { renderLeft(true); renderPlayer(); renderRight(); renderTimeline(true); } });
  const tv = $("#tabview");
  if (S.tab === "timeline") {
    tv.innerHTML = `<div class="editor"><div class="card pane" id="lp"></div><div class="card player" id="pl"></div><div class="card pane rpane" id="rp"></div></div>
      <div class="card tl" id="tl"></div>`;
  } else if (S.tab === "script") tabScript(tv);
  else if (S.tab === "cast") tabCast(tv);
  else if (S.tab === "qc") tabQC(tv);
  else if (S.tab === "post") tabPost(tv);
  else if (S.tab === "prep") tabPrep(tv);
}
function goPart(n, autoplay) { S.autoplay = !!autoplay; location.hash = `#/story/${S.slug}/${n}`; }
function locked(p) { return !!p.job; }

/* left: the part */
function renderLeft(force) {
  const p = curPart(), el = $("#lp");
  if (!el || !p) return;
  if (!force && (S.dirty || el.contains(document.activeElement))) { $("#lp-pill").outerHTML = `<span id="lp-pill">${pillOf(pstate(p))}</span>`; return; }
  const d = S.story, tk = takeOf(p, S.take), ov = p.override && Object.keys(p.override).length;
  const who = p.who.length ? p.who.map(c => {
    const b = d.boards.find(x => x.endsWith("/" + c + ".png"));
    return `<span class="chip" title="${esc(d.cast[c] || "")}">${b ? `<img src="${img(b, 64)}">` : ""}${esc(c)}</span>`;
  }).join("") : `<span class="muted small">${t("nobody")}</span>`;
  const lines = p.lines.length ? p.lines.map(l => `<div class="line" style="border-color:${l.color}"><small style="color:${l.color}">${l.who === "N" ? t("line_narr") : esc(l.who)}</small>${esc(l.text)}</div>`).join("") : `<span class="muted small">${t("no_lines")}</span>`;
  el.innerHTML = `
    <div class="hd"><b title="${esc(p.summary)}">${pad(p.n)} ${esc(p.summary)}</b><span id="lp-pill">${pillOf(pstate(p))}</span></div>
    <div class="small muted">S${pad(p.act)} ${esc(p.act_name)} · ${SEC} ${t("seconds")}${p.dialogue ? " · " + ICON.speak : ""}</div>
    <div><div class="lbl">${t("who")}</div><div class="chips">${who}</div></div>
    <div><div class="lbl">${t("lines")}</div><div class="lines">${lines}</div></div>
    <div><div class="lbl">${t("shot_text")} ${ov ? `<span class="pill edit">${t("edited")}</span>` : ""}</div>
      <textarea id="shot" rows="8" ${locked(p) ? "disabled" : ""}>${esc(p.shot)}</textarea></div>
    <div style="display:flex;gap:8px;align-items:end">
      <div style="width:120px"><div class="lbl">${t("seed")}</div><input type="number" id="seed" value="${p.seed}" ${locked(p) ? "disabled" : ""}></div>
      <button class="btn pri" id="save" ${locked(p) ? "disabled" : ""}>${t("save")}</button>
      ${ov ? `<button class="btn" id="reset" ${locked(p) ? "disabled" : ""}>${t("reset")}</button>` : ""}
    </div>
    ${locked(p) ? `<div class="small muted">${t("busy_part")}</div>` : ""}
    <details><summary>sound · retention</summary><div class="small" style="margin-top:6px"><b>sound:</b> ${esc(p.sound)}<br><b>retention:</b> ${esc(p.retention || "–")}</div></details>
    ${tk && tk.prompt ? `<details id="pu"><summary>${t("prompt_used")} (${esc(tk.tag)})</summary><pre class="box" style="margin-top:6px">${t("loading")}</pre></details>` : ""}`;
  $$("#shot,#seed", el).forEach(i => i.oninput = () => { S.dirty = true; });
  const pu = $("#pu", el);
  if (pu) pu.ontoggle = async () => { if (pu.open) { const r = await fetch(media(tk.prompt, tk.mtime)); $("pre", pu).textContent = await r.text(); } };
  $("#save", el).onclick = async () => {
    try {
      await post("/api/override", { slug: S.slug, part: p.n, fields: { shot: $("#shot").value, seed: $("#seed").value } });
      S.dirty = false; toast(t("saved")); await refreshStory(true);
    } catch (e) { toast(e.message, true); }
  };
  const rs = $("#reset", el);
  if (rs) rs.onclick = async () => { try { await post("/api/override", { slug: S.slug, part: p.n, reset: true }); S.dirty = false; await refreshStory(true); } catch (e) { toast(e.message, true); } };
}

/* center: player + takes */
function renderPlayer() {
  const p = curPart(), el = $("#pl");
  if (!el || !p) return;
  const tk = takeOf(p, S.take), main = takeOf(p, MAIN);
  const cmp = S.compare && takeOf(p, S.compare);
  let screen;
  if (!tk) {
    screen = `<div class="empty"><div>${t("no_take")}</div>${p.job ? pillOf(p.job) : `<button class="btn pri" id="renderone">${ICON.play} ${t("render_this")}</button>`}</div>`;
  } else if (cmp) {
    screen = `<div class="half"><em>${esc(tk.tag)}</em><video id="va" src="${media(tk.file, tk.mtime)}" muted playsinline></video></div>
              <div class="half"><em>${esc(cmp.tag)}</em><video id="vb" src="${media(cmp.file, cmp.mtime)}" muted playsinline></video></div>`;
  } else {
    screen = `<video id="va" src="${media(tk.file, tk.mtime)}" controls playsinline ${S.autoplay ? "autoplay" : ""}></video>`;
  }
  const sub = p.lines.map(l => `<span style="color:${l.color};font-weight:600">${l.who === "N" ? "" : esc(l.who) + ": "}</span>${esc(l.text)}`).join("<br>");
  el.innerHTML = `<div class="screen">${screen}</div>
    <div class="subline">${sub || `<span class="muted small">${t("no_lines")}</span>`}</div>
    <div class="takes">${p.takes.map(x => {
      const isMain = x.tag === MAIN;
      const lab = isMain ? `${esc(x.tag)} <span class="ck">✓</span>${x.same_as ? ` <span class="muted small">= ${esc(x.same_as.replace(MAIN, "") || x.same_as)}</span>` : ""}` : esc(x.tag.replace(MAIN, "") || x.tag);
      return `<button class="take ${x.tag === S.take ? "on" : ""}" data-tag="${x.tag}" title="${esc(x.tag)}">${lab}</button>`;
    }).join("")}
    <span class="grow"></span>
    ${cmp ? `<button class="btn sm" id="cmpplay">${ICON.play} A+B</button>` : ""}
    ${p.has_main ? `<button class="btn sm" id="newtake" ${locked(p) ? "disabled" : ""}>${ICON.redo} ${t("new_take")}</button>` : ""}</div>`;
  $$(".take", el).forEach(b => b.onclick = () => { S.take = b.dataset.tag; if (S.compare === S.take) S.compare = null; renderPlayer(); renderRight(); renderLeft(!S.dirty); });
  const v = $("#va", el);
  if (v && !cmp) v.onended = () => { if (S.playAll) nextPlayable(); };
  const rb = $("#renderone", el);
  if (rb) rb.onclick = () => queueJobs("render", [p.n]);
  const nt = $("#newtake", el);
  if (nt) nt.onclick = () => queueJobs("reroll", [p.n]);
  const cp = $("#cmpplay", el);
  if (cp) cp.onclick = () => { const a = $("#va"), b = $("#vb"); a.currentTime = 0; b.currentTime = 0; a.play(); b.play(); };
  S.autoplay = false;
  S._takeSig = p.takes.map(x => x.tag + x.size).join() + "|" + (p.job || "");
}
function nextPlayable() {
  const ps = S.story.parts, i = ps.findIndex(x => x.n === S.part);
  const nx = ps.slice(i + 1).find(x => x.has_main);
  if (nx) goPart(nx.n, true); else { S.playAll = false; renderTimeline(); }
}

/* right: review */
function renderRight() {
  const p = curPart(), el = $("#rp");
  if (!el || !p) return;
  const tk = takeOf(p, S.take), st = (p.review || {}).status, rv = p.review || {};
  const others = p.takes.filter(x => x.tag !== S.take);
  const keepText = $("#fixreq") ? $("#fixreq").value : null;
  el.innerHTML = `
    <div class="rv">
      <button class="btn ok ${st === "ok" ? "on" : ""}" id="b-ok" ${p.has_main ? "" : "disabled"}>${ICON.ok} ${t("approve")}</button>
      <button class="btn bad ${st === "fix" ? "on" : ""}" id="b-fix" ${p.has_main ? "" : "disabled"}>${ICON.x} ${t("reject")}</button>
      <select class="btn" id="b-cmp" ${others.length ? "" : "disabled"} title="${t("compare_with")}">
        <option value="">${t("compare")}</option>${others.map(x => `<option value="${x.tag}" ${S.compare === x.tag ? "selected" : ""}>A/B ${esc(x.tag)}</option>`).join("")}</select>
    </div>
    ${tk && tk.tag !== MAIN ? `<button class="btn pri" id="b-pick" ${locked(p) ? "disabled" : ""}>${ICON.ok} ${t("use_take")} (${esc(tk.tag)})</button>` : ""}
    <div><div class="lbl">${t("fix_label")} ${rv.fix_at ? `<span class="muted">· ${esc(rv.fix_at)}${rv.fix_done ? " · " + t("fix_done") : ""}</span>` : ""}</div>
      <textarea id="fixreq" rows="3" placeholder="${esc(t("ask_fix"))}">${esc(keepText ?? rv.fix_request ?? "")}</textarea>
      <div style="margin-top:6px;display:flex;justify-content:flex-end"><button class="btn" id="b-send">${t("send_fix")}</button></div></div>
    ${tk ? `<div><div class="lbl">${t("stats")} · ${esc(tk.tag)}</div><div class="kv" id="stats"><span>…</span><b></b></div></div>` : ""}
    ${tk && tk.qc ? `<div><div class="lbl">${t("qc_sheet")}</div><img class="qcimg" src="${img(tk.qc, 640)}" data-full="${media(tk.qc, tk.mtime)}"></div>` : ""}`;
  const setStatus = async (status) => {
    try { await post("/api/review", { slug: S.slug, part: p.n, status: (p.review || {}).status === status ? "" : status }); await refreshStory(); }
    catch (e) { toast(e.message, true); }
  };
  $("#b-ok", el).onclick = () => setStatus("ok");
  $("#b-fix", el).onclick = () => setStatus("fix");
  $("#b-cmp", el).onchange = e => { S.compare = e.target.value || null; renderPlayer(); };
  const pk = $("#b-pick", el);
  if (pk) pk.onclick = async () => {
    if (!confirm(t("confirm_pick", { tag: tk.tag, n: p.n }))) return;
    try { await post("/api/pick", { slug: S.slug, part: p.n, tag: tk.tag, note: $("#fixreq").value }); S.take = MAIN; await refreshStory(true); }
    catch (e) { toast(e.message, true); }
  };
  $("#b-send", el).onclick = async () => {
    const txt = $("#fixreq").value.trim(); if (!txt) return;
    try { await post("/api/review", { slug: S.slug, part: p.n, status: "fix", fix_request: txt }); toast(t("saved")); await refreshStory(); loadFixCount(); }
    catch (e) { toast(e.message, true); }
  };
  const q = $(".qcimg", el); if (q) q.onclick = () => lightbox(q.dataset.full);
  if (tk) get(`/api/story/${S.slug}/stats/${p.n}/${tk.tag}`).then(s => {
    const box = $("#stats"); if (!box) return;
    const rows = [[t("render_time"), s.tela_s ? Math.round(s.tela_s) + " " + t("seconds") : "–"],
      [t("peak"), s.job_peak_gb ? s.job_peak_gb + " GB" : "–"], [t("vram_peak"), s.vram_peak_gb ? s.vram_peak_gb + " GB" : "–"],
      [t("min_commit"), s.min_commit_free_gb ? s.min_commit_free_gb + " GB" : "–"], [t("seed"), String(p.seed) + (p.override && p.override.seed ? " *" : "")]];
    box.innerHTML = rows.map(([a, b]) => `<span>${a}</span><b>${b}</b>`).join("");
  }).catch(() => {});
}

/* bottom: timeline */
function matches(p) {
  const st = pstate(p);
  const f = S.filter;
  if (f === "review" && st !== "review") return false;
  if (f === "ok" && st !== "ok") return false;
  if (f === "fix" && st !== "fix") return false;
  if (f === "missing" && !(st === "missing" || st === "queued" || st === "running")) return false;
  if (f === "multi" && p.takes.length < 2) return false;
  if (f === "dialogue" && !p.dialogue) return false;
  if (S.find) {
    const hay = (p.summary + " " + p.shot + " " + p.lines.map(l => l.text).join(" ") + " " + p.who.join(" ")).toLowerCase();
    if (!hay.includes(S.find.toLowerCase()) && String(p.n) !== S.find.trim()) return false;
  }
  return true;
}
function renderTimeline(scroll) {
  const el = $("#tl"), d = S.story;
  if (!el) return;
  const n = d.parts.length, ok = d.parts.filter(p => pstate(p) === "ok").length;
  const missing = d.parts.filter(p => !p.has_main && !p.job).length;
  const acts = [];
  d.parts.forEach(p => { let a = acts.find(x => x.act === p.act); if (!a) acts.push(a = { act: p.act, name: p.act_name, parts: [] }); a.parts.push(p); });
  const findFocus = document.activeElement && document.activeElement.id === "tlfind";
  el.innerHTML = `
    <div class="tlbar">
      <span class="sum">${mmss(n * SEC)} · ${n} ${t("clips")}</span>
      <button class="btn ${S.playAll ? "" : "pri"}" id="playall">${S.playAll ? ICON.stop : ICON.play} ${t("play_all")}</button>
      ${d.outputs.final ? `<a class="btn" href="${media(d.outputs.final, d.outputs.final_mtime)}" target="_blank">${ICON.dl} ${t("mp4")} ${mmss(d.outputs.final_s)}</a>` : `<span class="btn" style="opacity:.5">${t("no_final")}</span>`}
      <span class="ok-n">${t("approved")} ${ok}/${n}</span>
      <span style="flex:1"></span>
      <input type="text" id="tlfind" placeholder="${t("find")}" value="${esc(S.find)}">
      <select id="tlfilter">${["all", "review", "ok", "fix", "missing", "multi", "dialogue"].map(k => `<option value="${k}" ${S.filter === k ? "selected" : ""}>${t("fl_" + k)}</option>`).join("")}</select>
      <button class="btn ${S.select ? "pri" : ""}" id="selmode">${t("select")}</button>
      <button class="btn" id="missing" ${missing ? "" : "disabled"}>${t("render_missing")}${missing ? " " + missing : ""}</button>
      <button class="btn" id="qcgrid">${t("qc_grid")}</button>
      <button class="btn" id="assemble" ${missing ? "disabled" : ""}>${t("assemble")}</button>
      <button class="btn" id="okall">${t("approve_all")}</button>
    </div>
    ${S.select ? `<div class="selbar"><b>${t("sel_n", { n: S.selected.size })}</b>
      <button class="btn sm" id="sel-rr" ${S.selected.size ? "" : "disabled"}>${ICON.redo} ${t("sel_reroll")}</button>
      <button class="btn sm" id="sel-ok" ${S.selected.size ? "" : "disabled"}>${t("sel_ok")}</button>
      <button class="btn sm" id="sel-clear">${t("sel_clear")}</button></div>` : ""}
    <div class="track">${acts.map(a => {
      const vis = a.parts.filter(matches);
      if (!vis.length) return "";
      return `<div class="act"><span class="an">S${pad(a.act)} ${esc(a.name)}</span><div class="clips">${vis.map(clipCard).join("")}</div></div>`;
    }).join("") || `<div class="muted" style="padding:20px">–</div>`}</div>`;
  $("#playall").onclick = () => {
    S.playAll = !S.playAll; renderTimeline();
    if (S.playAll) { const p = curPart(); if (p.has_main) { S.take = MAIN; S.autoplay = true; renderPlayer(); } else nextPlayable(); }
    else { const v = $("#va"); if (v) v.pause(); }
  };
  const fi = $("#tlfind"); fi.oninput = () => { S.find = fi.value; renderTimeline(); };
  if (findFocus) { fi.focus(); fi.setSelectionRange(fi.value.length, fi.value.length); }
  $("#tlfilter").onchange = e => { S.filter = e.target.value; renderTimeline(); };
  $("#selmode").onclick = () => { S.select = !S.select; S.selected.clear(); renderTimeline(); };
  $("#missing").onclick = () => queueJobs("missing");
  $("#qcgrid").onclick = () => queueJobs("qc", S.select && S.selected.size ? [...S.selected] : null);
  $("#assemble").onclick = () => { if (confirm(t("confirm_assemble"))) queueJobs("assemble"); };
  $("#okall").onclick = async () => { if (!confirm(t("confirm_approve_all"))) return; await post("/api/review/all", { slug: S.slug, status: "ok" }); refreshStory(); };
  if (S.select) {
    $("#sel-rr").onclick = () => queueJobs("reroll", [...S.selected]);
    $("#sel-ok").onclick = async () => { for (const n of S.selected) await post("/api/review", { slug: S.slug, part: n, status: "ok" }); S.selected.clear(); refreshStory(); };
    $("#sel-clear").onclick = () => { S.selected.clear(); renderTimeline(); };
  }
  $$(".clip", el).forEach(c => c.onclick = () => {
    const n = +c.dataset.n;
    if (S.select) { S.selected.has(n) ? S.selected.delete(n) : S.selected.add(n); renderTimeline(); return; }
    goPart(n);
  });
  const tr = $(".track", el);
  if (scroll) { const on = $(".clip.on", el); if (on) tr.scrollLeft = on.offsetLeft - tr.offsetLeft - tr.clientWidth / 2 + on.offsetWidth / 2; }
  else if (S._trackX != null) tr.scrollLeft = S._trackX;
  tr.onscroll = () => { S._trackX = tr.scrollLeft; };
}
function clipCard(p) {
  const st = pstate(p), main = takeOf(p, MAIN);
  const th = main ? `style="background-image:url('/thumb/${S.slug}/${p.n}/${MAIN}?v=${Math.round(main.mtime)}')"` : "";
  const tag = main && main.same_as ? main.same_as.replace(MAIN, "") : "";
  return `<div class="clip ${p.n === S.part ? "on" : ""} ${S.selected.has(p.n) ? "sel" : ""}" data-n="${p.n}">
    <div class="th" ${th}>${pillOf(st)}${tag ? `<span class="tg">${esc(tag)}</span>` : ""}${p.dialogue ? `<span class="spk">${ICON.speak}</span>` : ""}</div>
    <div class="cb"><b>${pad(p.n)} ${esc(p.summary)}</b><small>${SEC} ${t("seconds")} · ${p.takes.length} ${t("takes")}${p.review && p.review.fix_request ? " · ✎" : ""}</small></div></div>`;
}
async function refreshStory(full) {
  if (!S.slug) return;
  try { await loadStory(S.slug); } catch (e) { return; }
  if (parseHash().page !== "story") return;
  const p = curPart();
  if (!p) return;
  if (S.take && !takeOf(p, S.take)) S.take = p.takes.length ? p.takes[0].tag : null;
  if (S.tab !== "timeline") return;
  if (full) { renderLeft(true); renderPlayer(); }
  else {
    renderLeft(false);
    const sig = p.takes.map(x => x.tag + x.size).join() + "|" + (p.job || "");
    if (sig !== S._takeSig) { const v = $("#va"); if (!v || v.paused) renderPlayer(); }
    S._takeSig = sig;
  }
  if (!$("#fixreq") || document.activeElement !== $("#fixreq")) renderRight();
  renderTimeline();
}
async function queueJobs(kind, parts) {
  const d = S.story;
  let n = 0;
  if (kind === "reroll") n = parts.length;
  if (kind === "render") n = parts.length;
  if (kind === "missing") n = d.parts.filter(p => !p.has_main && !p.job).length;
  const mins = Math.round(n * 260 / 60);
  if (kind === "reroll" && !confirm(t("confirm_reroll", { n, m: mins }))) return;
  if ((kind === "missing" || kind === "render") && !confirm(t("confirm_missing", { n, m: mins }))) return;
  try {
    const r = await post("/api/jobs", { kind, slug: S.slug, parts });
    toast(`${t("queued_ok")}: ${r.jobs.length} job`);
    S.selected.clear(); S.select = false; pollSys(); refreshStory();
  } catch (e) { toast(e.message, true); }
}

/* other tabs */
async function tabScript(tv) {
  const d = S.story;
  tv.innerHTML = `<div class="two"><div class="card pane"><h2>storyboard.md</h2><pre class="box" id="sb" style="max-height:70vh">${t("loading")}</pre></div>
    <div class="card pane"><h2>${t("moral")}</h2><div>${esc(d.moral)}</div>
      ${d.risk.length ? `<h3 style="margin-top:10px">${t("risk")}</h3><ul class="small">${d.risk.map(r => `<li>${esc(r)}</li>`).join("")}</ul>` : ""}
      <table class="t"><tr><th>#</th><th>${t("lines")}</th></tr>${d.parts.map(p => `<tr><td><a href="#/story/${d.slug}/${p.n}" onclick="S.tab='timeline'">${pad(p.n)}</a></td><td>${p.lines.map(l => `<span style="color:${l.color};font-weight:600">${l.who === "N" ? "" : esc(l.who) + ": "}</span>${esc(l.text)}`).join("<br>") || `<span class="muted">${esc(p.summary)}</span>`}</td></tr>`).join("")}</table></div></div>`;
  const r = await get(`/api/story/${d.slug}/text/storyboard`);
  $("#sb").textContent = r.text || t("none");
}
function tabCast(tv) {
  const d = S.story, cast = d.boards.find(b => b.endsWith("/cast.jpg"));
  const picked = Object.keys(d.cast);
  tv.innerHTML = `<div class="card pane">
    ${cast ? `<img class="qcimg" src="${img(cast, 1600)}" data-full="${media(cast)}">` : ""}
    <table class="t">${picked.map(c => `<tr><td><b>${esc(c)}</b></td><td class="small">${esc(d.cast[c])}</td></tr>`).join("")}</table>
    <h3>boards</h3><div class="boards">${d.boards.filter(b => !b.endsWith("cast.jpg")).map(b => `<figure><img src="${img(b, 340)}" data-full="${media(b)}"><figcaption>${esc(b.split("/").pop())}</figcaption></figure>`).join("")}</div></div>`;
  $$("img[data-full]", tv).forEach(i => i.onclick = () => lightbox(i.dataset.full));
}
function tabQC(tv) {
  const d = S.story;
  tv.innerHTML = `<div class="two"><div class="card pane"><h2>${t("qc_grids")}</h2>
      ${d.grids.length ? d.grids.map(g => `<figure style="margin:0"><img class="qcimg" src="${img(g, 900)}" data-full="${media(g)}"><figcaption class="small muted">${esc(g.split("/").pop())}</figcaption></figure>`).join("") : t("none")}</div>
    <div class="card pane"><h2>${t("reroll_list")}</h2><pre class="box" style="max-height:75vh">${esc(d.reroll_list || t("none"))}</pre></div></div>`;
  $$("img[data-full]", tv).forEach(i => i.onclick = () => lightbox(i.dataset.full));
}
async function tabPost(tv) {
  const d = S.story, o = d.outputs;
  tv.innerHTML = `<div class="two"><div class="card pane"><h2>${t("final_video")}</h2>
      ${o.final ? `<video src="${media(o.final, o.final_mtime)}" controls style="width:100%;border-radius:10px;background:#000"></video>
        <div class="small muted">${esc(o.final)} · ${mmss(o.final_s)}${o.share ? ` · share: <a href="${media(o.share)}" target="_blank">${esc(o.share.split("/").pop())}</a>` : ""}</div>` : t("no_final")}
      <label style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="posted" ${d.posted ? "checked" : ""}> ${t("posted")} ${d.posted_at ? `<span class="muted small">${esc(d.posted_at)}</span>` : ""}</label></div>
    <div class="card pane"><div class="hd"><b>youtube.txt</b><button class="btn sm" id="copy">${t("copy")}</button></div><pre class="box" id="yt" style="max-height:72vh">${t("loading")}</pre></div></div>`;
  $("#posted").onchange = async e => { await post("/api/posted", { slug: d.slug, posted: e.target.checked }); };
  const r = await get(`/api/story/${d.slug}/text/youtube`);
  $("#yt").textContent = r.text || t("no_text");
  $("#copy").onclick = async () => { await navigator.clipboard.writeText(r.text || ""); toast(t("copied")); };
}

/* ------------------------------------------------------------------ jobs */
function jobTitle(j) {
  return `<b>${esc(j.slug)}</b> <span class="muted">· ${esc(j.label || j.kind)}</span>${j.dry ? ` <span class="dry" style="font-size:11px">DRY</span>` : ""}`;
}
async function pageJobs() {
  const v = $("#view");
  let r;
  try { r = await get("/api/jobs"); } catch (e) { return toast(e.message, true); }
  if (parseHash().page !== "jobs") return;
  const running = r.jobs.filter(j => j.status === "running");
  const queued = r.jobs.filter(j => j.status === "queued" || j.status === "waiting");
  const hist = r.jobs.filter(j => !["running", "queued", "waiting"].includes(j.status)).reverse().slice(0, 40);
  const ext = r.external || [];
  const extKey = new Set(ext.map(e => e.slug + "/" + e.tag));
  const extHtml = ext.map(e => {
    const pct = e.parts.length ? Math.round(e.done.length / e.parts.length * 100) : 0;
    const st = e.state === "wait_commit" ? `${t("x_wait_commit")} (${e.commit_free_gb} / ${e.need_gb} GB)` : t("x_" + e.state);
    const chips = e.parts.map(n => `<span class="pill ${e.done.includes(n) ? "ok" : n === e.current ? "running" : "missing"}">p${pad(n)}</span>`).join(" ");
    return `<div class="h"><b>${esc(e.slug)}</b> <span class="muted">· ${t("x_render")} ${esc(e.tag)} ${esc(e.size)}</span>
        <span class="pill ${e.state === "rendering" ? "running" : "missing"}">${esc(st)}</span>
        <span class="muted">${e.done.length}/${e.parts.length}${e.current ? " · p" + pad(e.current) : ""}${e.eta_s ? ` · ${t("eta")} ${mmss(e.eta_s)} · ${e.avg_s} ${t("seconds")} ${t("per_part")}` : ""}</span>
        <span style="flex:1"></span><span class="small muted">${t("x_outside")} · pid ${e.pid}</span></div>
      <div class="pbar"><i style="width:${pct}%"></i></div>
      <div style="display:flex;flex-wrap:wrap;gap:4px;margin:6px 0">${chips}</div>
      ${e.log ? `<pre class="box">${esc(e.log)}</pre>` : ""}`;
  }).join("");
  const outside = [...r.tela.filter(x => !extKey.has(x.slug + "/" + x.tag)).map(x => `tela.exe pid ${x.pid} · <b>${esc(x.project || "?")}</b> ${esc(x.slug || "")} ${x.part ? "p" + pad(x.part) : ""} ${esc(x.tag || "")}`),
    ...r.comfy.map(pid => `ComfyUI pid ${pid}`),
    ...r.scripts.map(x => `${esc(x.script)} pid ${x.pid} · <b>${esc(x.project)}</b> <span class="muted small">${esc(x.cmd.replace(/^.*?python(w)?(\.exe)?"?\s+(-u\s+)?/i, "").slice(0, 140))}</span>`)];
  v.innerHTML = `<div class="libhead"><h1>${t("nav_jobs")}</h1></div>
    <div class="jobs">
      <div class="card job"><h2>${t("jobs_running")}</h2>${running.length ? running.map(j => {
        const pr = j.progress || {}, pct = pr.total ? Math.round(pr.done / pr.total * 100) : null;
        return `<div class="h">${jobTitle(j)} <span class="pill running">${t("j_running")}</span>
            ${pr.total ? `<span class="muted">${pr.done}/${pr.total} · ${pr.current ? "p" + pad(pr.current) + " · " : ""}${t("eta")} ${mmss(pr.eta_s)} · ${pr.avg_s} ${t("seconds")} ${t("per_part")}</span>` : ""}
            <span style="flex:1"></span><button class="btn bad sm" data-stop="${j.id}">${ICON.stop} ${t("stop")}</button></div>
          ${pct != null ? `<div class="pbar"><i style="width:${pct}%"></i></div>` : ""}
          <pre class="box" data-log="${j.id}">…</pre>`;
      }).join("") : ""}${extHtml}${running.length || ext.length ? "" : `<div class="muted">${t("no_jobs")}</div>`}</div>
      <div class="card job"><h2>${t("jobs_queued")} ${queued.length}</h2>${queued.length ? queued.map((j, i) => `<div class="jrow"><div class="g">${jobTitle(j)}
          <div class="small muted">${t("j_" + j.status)}${j.wait_reason ? " · " + t("waiting_for") + " " + esc(j.wait_reason) : ""} · ${esc(j.created)}</div></div>
          <button class="btn sm" data-mv="${i}:-1" ${i ? "" : "disabled"}>${t("up")}</button><button class="btn sm" data-mv="${i}:1" ${i < queued.length - 1 ? "" : "disabled"}>${t("down")}</button>
          <button class="btn sm bad" data-cancel="${j.id}">${t("cancel")}</button></div>`).join("") : `<div class="muted">${t("no_jobs")}</div>`}</div>
      <div class="card job"><h2>${t("jobs_outside")}</h2>${outside.length ? outside.map(x => `<div class="jrow"><div class="g">${x}</div></div>`).join("") : `<div class="muted">${t("outside_none")}</div>`}</div>
      <div class="card job"><div class="h"><h2 style="margin:0">${t("jobs_history")}</h2><span style="flex:1"></span>${hist.length ? `<button class="btn sm" id="clearh">${t("clear")}</button>` : ""}</div>
        ${hist.map(j => `<div class="jrow"><div class="g">${jobTitle(j)}<div class="small muted">${esc(j.started || j.created)} → ${esc(j.ended || "")}${j.error ? " · " + esc(j.error) : ""}${j.progress && j.progress.total ? ` · ${j.progress.done}/${j.progress.total}` : ""}</div></div>
          <span class="pill ${j.status === "done" ? "ok" : j.status === "failed" ? "fix" : "missing"}">${t("j_" + j.status)}</span>
          <button class="btn sm" data-showlog="${j.id}">${t("log")}</button></div><pre class="box" data-log2="${j.id}" hidden></pre>`).join("") || `<div class="muted">–</div>`}</div>
    </div>`;
  $$("[data-log]", v).forEach(async el => { const x = await get(`/api/jobs/${el.dataset.log}/log?lines=30`); el.textContent = x.text; el.scrollTop = 1e6; });
  $$("[data-stop]", v).forEach(b => b.onclick = async () => { if (!confirm(t("confirm_stop"))) return; try { await post(`/api/jobs/${b.dataset.stop}/cancel`); pageJobs(); } catch (e) { toast(e.message, true); } });
  $$("[data-cancel]", v).forEach(b => b.onclick = async () => { await post(`/api/jobs/${b.dataset.cancel}/cancel`); pageJobs(); });
  $$("[data-mv]", v).forEach(b => b.onclick = async () => {
    const [i, dir] = b.dataset.mv.split(":").map(Number), ids = queued.map(j => j.id);
    [ids[i], ids[i + dir]] = [ids[i + dir], ids[i]]; await post("/api/jobs/reorder", { ids }); pageJobs();
  });
  $$("[data-showlog]", v).forEach(b => b.onclick = async () => {
    const pre = $(`[data-log2="${b.dataset.showlog}"]`, v); pre.hidden = !pre.hidden;
    if (!pre.hidden) { const x = await get(`/api/jobs/${b.dataset.showlog}/log?lines=60`); pre.textContent = x.text; }
  });
  const ch = $("#clearh", v); if (ch) ch.onclick = async () => { await post("/api/jobs/clear"); pageJobs(); };
}

/* ------------------------------------------------------------------ fixes */
async function loadFixCount() {
  try { S.fixes = await get("/api/fixes"); const n = S.fixes.filter(f => !f.fix_done).length; const el = $("#fcount"); el.hidden = !n; el.textContent = n; } catch (e) { }
}
async function pageFixes() {
  await loadFixCount();
  const v = $("#view");
  v.innerHTML = `<div class="libhead"><h1>${t("nav_fixes")}</h1></div><div class="card pane">
    ${S.fixes.length ? `<table class="t"><tr><th></th><th>story</th><th>#</th><th>${t("fix_label")}</th><th></th></tr>
      ${S.fixes.map(f => `<tr style="${f.fix_done ? "opacity:.5" : ""}"><td><input type="checkbox" data-done="${f.slug}:${f.part}" ${f.fix_done ? "checked" : ""} title="${t("fix_done")}"></td>
        <td>${esc(f.slug)}</td><td>${pad(f.part)}</td><td>${esc(f.fix_request || "–")}<div class="small muted">${esc(f.fix_at || f.updated || "")}</div></td>
        <td><a class="btn sm" href="#/story/${f.slug}/${f.part}">${t("open")}</a></td></tr>`).join("")}</table>` : `<div class="empty-note">${t("fixes_none")}</div>`}</div>`;
  $$("[data-done]", v).forEach(c => c.onchange = async () => {
    const [slug, part] = c.dataset.done.split(":"); await post("/api/fix/done", { slug, part: +part, done: c.checked }); pageFixes();
  });
}

/* ------------------------------------------------------------------ settings */
async function pageSettings() {
  const s = await get("/api/settings"), v = $("#view");
  const f = [["size", "s_size", "text"], ["cap", "s_cap", "number"], ["vram", "s_vram", "text"], ["need_gb", "s_need", "number"],
    ["wait_max", "s_wait", "number"], ["attempts", "s_attempts", "number"], ["quiet_s", "s_quiet", "number"], ["no_quotes", "s_quotes", "checkbox"]];
  v.innerHTML = `<div class="libhead"><h1>${t("nav_settings")}</h1></div><div class="card pane" style="max-width:760px">
    <h2>${t("settings_title")}</h2><div class="small muted">${t("settings_note")}</div>
    <div class="form">${f.map(([k, l, ty]) => `<label for="s-${k}">${t(l)}</label>${ty === "checkbox"
      ? `<input type="checkbox" id="s-${k}" ${s[k] ? "checked" : ""} style="justify-self:start">`
      : `<input type="${ty}" id="s-${k}" value="${esc(s[k])}" step="any">`}`).join("")}</div>
    <div><button class="btn pri" id="ssave">${t("save")}</button></div></div>`;
  $("#ssave").onclick = async () => {
    const b = {}; f.forEach(([k, , ty]) => { const el = $("#s-" + k); b[k] = ty === "checkbox" ? el.checked : ty === "number" ? Number(el.value) : el.value; });
    try { await post("/api/settings", b); toast(t("saved")); pollSys(); } catch (e) { toast(e.message, true); }
  };
}

/* ------------------------------------------------------------------ keys + polling */
document.addEventListener("keydown", e => {
  if (parseHash().page !== "story" || S.tab !== "timeline") return;
  if (["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName)) return;
  const ps = S.story.parts.filter(matches), i = ps.findIndex(p => p.n === S.part);
  if (e.key === "ArrowRight" && i < ps.length - 1) { goPart(ps[i + 1].n); e.preventDefault(); }
  if (e.key === "ArrowLeft" && i > 0) { goPart(ps[i - 1].n); e.preventDefault(); }
});
applyTheme(); applyLang(); renderTop(); render(); pollSys(); loadFixCount();
setInterval(pollSys, 5000);
setInterval(() => {
  const r = parseHash();
  if (document.hidden) return;
  if (r.page === "story" && S.tab === "prep") { const tv = $("#tabview"); if (tv && !tv.contains(document.activeElement)) tabPrep(tv, true); }
  else if (r.page === "story") refreshStory();
  else if (r.page === "jobs") pageJobs();
}, 6000);


/* ------------------------------------------------------------------ new story + prep */
async function newStoryDialog() {
  let outs = [], ai = { default: "claude", list: [] };
  try { [outs, ai] = await Promise.all([get("/api/outlines"), get("/api/ai")]); } catch (e) { return toast(e.message, true); }
  const d = document.createElement("div"); d.className = "lightbox modal";
  const free = outs.filter(o => !o.exists);
  d.innerHTML = `<div class="card dlg" onclick="event.stopPropagation()">
    <h2>${t("new_story")}</h2>
    <label>${t("ns_from")}<select id="ns-o"><option value="">${t("ns_custom")}</option>${free.map(o => `<option value="${o.slug}">#${o.num} ${esc(o.title)} · ${esc(o.ages)}</option>`).join("")}</select></label>
    <pre class="box small" id="ns-otext" hidden></pre>
    <label>${t("ns_title")}<input id="ns-t" placeholder="The Magic Paintbrush"></label>
    <label>${t("ns_slug")}<input id="ns-s" placeholder="magic-paintbrush"></label>
    <label>${t("ns_notes")}<textarea id="ns-n" rows="4" placeholder="${t("ns_notes_ph")}"></textarea></label>
    <div class="row2"><label>${t("ns_ai")}<select id="ns-b">${ai.list.map(b => `<option value="${b.id}" ${b.id === ai.default ? "selected" : ""} ${b.ok ? "" : "disabled"}>${t("ai_" + b.id)}${b.ok ? "" : " – " + t("ai_missing")}</option>`).join("")}</select></label>
      <label>${t("ns_model")}<input id="ns-m" list="ns-ml" placeholder="${t("ns_model_ph")}"><datalist id="ns-ml"></datalist></label></div>
    <div class="small muted" id="ns-lane"></div>
    <div class="acts"><button class="btn" id="ns-x">${t("cancel")}</button><button class="btn pri" id="ns-go">${t("ns_go")}</button></div></div>`;
  d.onclick = () => d.remove(); document.body.append(d);
  const slugify = x => x.toLowerCase().replace(/^the\s+/, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 40);
  let slugEdited = false;
  $("#ns-s", d).oninput = () => slugEdited = true;
  $("#ns-t", d).oninput = e => { if (!slugEdited) $("#ns-s", d).value = slugify(e.target.value); };
  $("#ns-o", d).onchange = e => {
    const o = free.find(x => x.slug === e.target.value), box = $("#ns-otext", d);
    box.hidden = !o; if (!o) return;
    box.textContent = o.text; $("#ns-t", d).value = o.title; $("#ns-s", d).value = o.slug; slugEdited = true;
  };
  const syncB = () => {
    const b = ai.list.find(x => x.id === $("#ns-b", d).value) || {};
    $("#ns-ml", d).innerHTML = (b.models || []).filter(Boolean).map(m => `<option value="${esc(m)}">`).join("");
    $("#ns-lane", d).textContent = t(b.lane === "gpu" ? "ns_lane_gpu" : "ns_lane_ai");
  };
  $("#ns-b", d).onchange = syncB; syncB();
  $("#ns-x", d).onclick = () => d.remove();
  $("#ns-go", d).onclick = async () => {
    try {
      await post("/api/story_new", { title: $("#ns-t", d).value, slug: $("#ns-s", d).value, notes: $("#ns-n", d).value,
        outline: $("#ns-o", d).value, backend: $("#ns-b", d).value, model: $("#ns-m", d).value });
      d.remove(); toast(t("ns_queued")); location.hash = "#/jobs";
    } catch (e) { toast(e.message, true); }
  };
}

async function tabPrep(tv, soft) {
  let p, ai;
  try { [p, ai] = await Promise.all([get(`/api/story/${S.slug}/prep`), get("/api/ai")]); } catch (e) { tv.innerHTML = `<div class="empty-note">${esc(e.message)}</div>`; return; }
  if (S.tab !== "prep") return;
  const sig = JSON.stringify(p);
  if (soft && tv.dataset.sig === sig) return;
  tv.dataset.sig = sig;
  const busy = k => (p.active[k] || []).length ? `<span class="pill ${p.active[k][0].status === "running" ? "running" : "queued"}">${t("j_" + p.active[k][0].status)}</span>` : "";
  const isBusy = k => (p.active[k] || []).length > 0;
  const done = x => x ? `<span class="pill ok">${ICON.ok} ${t("done")}</span>` : `<span class="pill missing">${t("not_yet")}</span>`;
  const b = p.boards, chars = b.chars, haveC = chars.length && chars.every(c => c.cands.length);
  const allPicked = chars.length && chars.every(c => c.picked);
  const sfxDone = p.sfx.every(x => x.done) && p.music.every(x => x.done);
  const vDone = p.voices.total && p.voices.done >= p.voices.total;
  const ready = p.approved && vDone && b.cast && sfxDone;
  const aiOpts = (ai.list || []).map(x => `<option value="${x.id}" ${x.id === (p.ai.backend || ai.default) ? "selected" : ""} ${x.ok ? "" : "disabled"}>${t("ai_" + x.id)}</option>`).join("");
  S.picks = S.picks || {};
  tv.innerHTML = `<div class="prep">
    <div class="card pane step"><div class="h"><b>1. ${t("pr_script")}</b> ${busy("story")}
        ${p.approved ? `<span class="pill ok">${ICON.ok} ${t("pr_approved")}</span>` : `<span class="pill review">${t("pr_wait_approve")}</span>`}
        <span style="flex:1"></span><a class="btn sm" href="javascript:void 0" onclick="S.tab='script';renderStoryShell()">${t("pr_read")}</a>
        ${p.approved ? (p.ai.backend ? `<button class="btn sm" id="pr-unapp">${t("pr_unapprove")}</button>` : "") : `<button class="btn ok sm" id="pr-app" ${isBusy("story") ? "disabled" : ""}>${ICON.ok} ${t("pr_approve")}</button>`}</div>
      <div class="small muted">${p.ai.backend ? `${t("pr_by")} ${t("ai_" + p.ai.backend)}${p.ai.model ? " (" + esc(p.ai.model) + ")" : ""} · ${t("pr_rounds")} ${p.ai.rounds ?? "–"}${p.ai.ok === false ? ` · <span style="color:var(--bad)">${t("pr_check_fail")}</span>` : ""}` : t("pr_hand")}</div>
      <div class="rev"><textarea id="pr-notes" rows="2" placeholder="${t("pr_rev_ph")}"></textarea>
        <select id="pr-b">${aiOpts}</select><button class="btn sm" id="pr-rev" ${isBusy("story") ? "disabled" : ""}>${ICON.redo} ${t("pr_revise")}</button></div></div>

    <div class="card pane step"><div class="h"><b>2. ${t("pr_voices")}</b> ${busy("voices")} ${done(vDone)}
        <span class="muted">${p.voices.done}/${p.voices.total}</span><span style="flex:1"></span>
        <button class="btn sm" data-job="voices" ${isBusy("voices") ? "disabled" : ""}>${ICON.redo} ${t("pr_make_voices")}</button></div>
      <div class="small muted">${t("pr_voices_note")}</div></div>

    <div class="card pane step"><div class="h"><b>3. ${t("pr_boards")}</b> ${busy("boards")} ${busy("pick")} ${done(b.cast && allPicked)}
        <span style="flex:1"></span>
        <button class="btn sm" data-job="boards" ${isBusy("boards") ? "disabled" : ""}>${ICON.redo} ${haveC ? t("pr_boards_again") : t("pr_make_boards")}</button>
        ${haveC ? `<button class="btn pri sm" id="pr-pick" ${isBusy("pick") ? "disabled" : ""}>${t("pr_use_picks")}</button>` : ""}</div>
      <div class="small muted">${p.approved ? t("pr_gpu_note") : t("pr_approve_first")}</div>
      ${chars.map(c => `<div class="bchar"><div class="bn"><b>${esc(c.key)}</b><div class="small muted">${esc(c.desc)}</div></div>
        <div class="bc">${c.cands.map(x => `<img src="${img(x.img, 260)}" data-c="${c.key}" data-n="${x.n}" class="${(S.picks[S.slug + c.key] || 0) === x.n ? "on" : ""}" title="${x.n} · seed ${x.seed}">`).join("") || `<span class="muted small">${t("not_yet")}</span>`}
        ${c.picked ? `<div class="pk"><img src="${img(c.picked, 260)}"><span class="small">${t("pr_current")}</span></div>` : ""}</div></div>`).join("")}
      ${b.cast ? `<img class="cast" src="${img(b.cast, 900)}">` : ""}</div>

    <div class="card pane step"><div class="h"><b>4. ${t("pr_sound")}</b> ${busy("music")} ${done(sfxDone)}<span style="flex:1"></span>
        <button class="btn sm" data-job="music" ${isBusy("music") ? "disabled" : ""}>${ICON.redo} ${t("pr_make_sound")}</button></div>
      <div class="chips">${[...p.sfx.map(x => ["sfx", x]), ...p.music.map(x => ["music", x])].map(([k, x]) => `<span class="pill ${x.done ? "ok" : "missing"}">${k === "music" ? "♪" : "~"} ${esc(x.name)}</span>`).join(" ")}</div></div>

    <div class="card pane step"><div class="h"><b>5. ${t("pr_render")}</b> ${done(S.story.parts.every(x => x.has_main))}<span style="flex:1"></span>
        <button class="btn pri sm" id="pr-render" ${ready ? "" : "disabled"}>${t("pr_render_all")}</button></div>
      <div class="small muted">${ready ? t("pr_render_note") : t("pr_not_ready")}</div></div>
  </div>`;
  const job = async (kind, extra) => { try { await post("/api/jobs", { slug: S.slug, kind, ...(extra || {}) }); toast(t("queued_ok")); tabPrep(tv); } catch (e) { toast(e.message, true); } };
  $$("[data-job]", tv).forEach(x => x.onclick = () => {
    if (["boards", "music"].includes(x.dataset.job) && !p.approved && !confirm(t("pr_confirm_unapproved"))) return;
    job(x.dataset.job);
  });
  $$(".bc img[data-c]", tv).forEach(im => im.onclick = () => { S.picks[S.slug + im.dataset.c] = +im.dataset.n; tv.dataset.sig = ""; tabPrep(tv); });
  const pk = $("#pr-pick", tv); if (pk) pk.onclick = () => {
    const picks = {}; chars.forEach(c => { if (S.picks[S.slug + c.key]) picks[c.key] = S.picks[S.slug + c.key]; });
    if (chars.some(c => !picks[c.key] && !c.picked)) return toast(t("pr_pick_all"), true);
    if (!Object.keys(picks).length) return toast(t("pr_pick_all"), true);
    job("pick", { picks });
  };
  const ap = $("#pr-app", tv); if (ap) ap.onclick = async () => { await post("/api/approve_script", { slug: S.slug, approved: true }); tabPrep(tv); };
  const un = $("#pr-unapp", tv); if (un) un.onclick = async () => { await post("/api/approve_script", { slug: S.slug, approved: false }); tabPrep(tv); };
  $("#pr-rev", tv).onclick = () => job("revise", { notes: $("#pr-notes", tv).value, backend: $("#pr-b", tv).value });
  const rd = $("#pr-render", tv); if (rd) rd.onclick = () => job("missing");
}
