/* Zscaler News & Updates — front end.
   Reads data/news.json (written by the weekly refresh job), renders the weekly panel,
   competitive callouts and the searchable feed, and keeps bookmarks + notes on this device,
   optionally synced to the private GitHub repo tbamo13/zscaler-news-notes.
   All page content is built with textContent / DOM APIs (never innerHTML) so nothing in the
   data file can run as code. */
(function () {
  "use strict";

  const CONFIG = {
    dataUrl: document.documentElement.dataset.src || "data/news.json",
    refreshUrl: "https://github.com/tbamo13/zscaler-news/actions/workflows/refresh.yml",
    notesRepo: "tbamo13/zscaler-news-notes",
    notesPath: "notes.json",
    sample: document.documentElement.dataset.sample === "1",
  };

  const CATS = {
    "release-notes": { label: "Release notes", icon: "ic-release" },
    "announcements": { label: "Product announcements", icon: "ic-announce" },
    "threatlabz": { label: "ThreatLabz research", icon: "ic-threat" },
    "corporate": { label: "Corporate news", icon: "ic-corp" },
    "advisories": { label: "Service advisories", icon: "ic-advisory" },
  };

  const TABS = {
    product: { label: "Product Updates", cats: ["release-notes", "announcements"] },
    corporate: { label: "Corporate News", cats: ["corporate"] },
    threats: { label: "Threat Insights", cats: ["threatlabz"] },
    datacenters: { label: "Data Center Alerts and Updates", cats: [] },  // built from the Trust portal, not from cards
  };
  const tabOf = (it) => Object.keys(TABS).find((k) => TABS[k].cats.includes(it.category)) || "product";
  const SECTIONS = ["ZIA", "ZPA", "ZDX", "Client Connector", "Browser", "DLP", "SecOps", "Branch", "Cloud & Workloads", "AI Security", "Identity", "Other products"];
  // fallback when an item has no section (older data): map product labels to sections
  const PRODUCT_SECTION = [
    [/browser isolation|zero trust browser|\bbrowser\b/i, "Browser"], [/dlp|dspm|casb|sspm|data protection|workflow automation/i, "DLP"],
    [/client connector/i, "Client Connector"], [/\bzdx\b/i, "ZDX"], [/\bzpa\b|app connector|private service edge/i, "ZPA"],
    [/\bzia\b/i, "ZIA"], [/agentic soc|exposure|vulnerability|risk360|deception|itdr|identity protection/i, "SecOps"],
    [/zero trust branch/i, "Branch"], [/zero trust cloud|cloud connector|microsegmentation|workload/i, "Cloud & Workloads"],
    [/\bai\b/i, "AI Security"], [/authentication service|zidentity/i, "Identity"],
  ];
  function sectionOf(it) {
    if (it.section && SECTIONS.includes(it.section)) return it.section;
    const p = (it.products || []).join(" ") + " " + it.title;
    for (const [re, sec] of PRODUCT_SECTION) if (re.test(p)) return sec;
    return "Other products";
  }
  const secId = (s) => "sec-" + s.toLowerCase().replace(/[^a-z0-9]+/g, "-");

  const LS = {
    tab: "zn.tab",
    lastSeen: "zn.lastSeen",
    store: "zn.store.v1",
    token: "zn.ghToken",
  };
  const SS = { prev: "zn.prevVisit" };

  const $ = (id) => document.getElementById(id);
  const safeLS = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* storage unavailable */ } },
    del(k) { try { localStorage.removeItem(k); } catch (e) { /* ignore */ } },
  };
  const safeSS = {
    get(k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { sessionStorage.setItem(k, v); } catch (e) { /* ignore */ } },
  };

  // ---------- tiny DOM helper ----------
  function h(tag, attrs, ...kids) {
    const el = document.createElement(tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) {
        if (v === null || v === undefined || v === false) continue;
        if (k === "class") el.className = v;
        else if (k === "text") el.textContent = v;
        else if (k.startsWith("on") && typeof v === "function") el.addEventListener(k.slice(2), v);
        else el.setAttribute(k, v === true ? "" : String(v));
      }
    }
    for (const kid of kids.flat()) {
      if (kid === null || kid === undefined || kid === false) continue;
      el.appendChild(typeof kid === "string" ? document.createTextNode(kid) : kid);
    }
    return el;
  }
  const icon = (cls) => h("span", { class: "ic " + cls, "aria-hidden": "true" });

  function safeUrl(u) {
    try {
      const url = new URL(u);
      return url.protocol === "https:" ? url.href : null;
    } catch (e) { return null; }
  }
  function host(u) { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (e) { return ""; } }

  // ---------- dates ----------
  const DAY = 86400000;
  function parseDate(s) { const d = s ? new Date(s) : null; return d && !isNaN(d) ? d : null; }
  const fmtDate = (d) => d ? d.toLocaleDateString(undefined, { month: "short", day: "numeric", year: "numeric" }) : "";
  function weekStart(d) { const x = new Date(d); x.setHours(0, 0, 0, 0); x.setDate(x.getDate() - x.getDay()); return x; }

  // ---------- state ----------
  let DATA = { items: [] };
  let ITEMS = [];
  const F = { q: "", range: 90, onlyNew: false, onlyComp: false, onlySaved: false, onlyNotes: false };
  let TAB = "product";
  let PREV_VISIT = 0;

  // ---------- "new since last visit" ----------
  function initVisit() {
    let prev = safeSS.get(SS.prev);
    if (prev === null) {
      prev = safeLS.get(LS.lastSeen) || "0";
      safeSS.set(SS.prev, prev);
      safeLS.set(LS.lastSeen, String(Date.now()));
    }
    PREV_VISIT = Number(prev) || 0;
  }
  const isNew = (it) => !it.backfill && PREV_VISIT > 0 && (parseDate(it.added)?.getTime() || 0) > PREV_VISIT;

  // ---------- bookmarks + notes store ----------
  // Shape: { v:1, items: { [id]: { b: bool, n: string, u: epoch ms } } }  (u = last change, newest wins)
  function loadStore() {
    try { const s = JSON.parse(safeLS.get(LS.store) || "null"); if (s && s.items) return s; } catch (e) { /* reset */ }
    return { v: 1, items: {} };
  }
  let STORE = loadStore();
  function saveStore() { safeLS.set(LS.store, JSON.stringify(STORE)); }
  const rec = (id) => STORE.items[id] || { b: false, n: "", u: 0 };
  function setRec(id, patch) {
    STORE.items[id] = Object.assign({}, rec(id), patch, { u: Date.now() });
    saveStore();
    Sync.schedule();
  }
  function mergeStores(a, b) {
    const out = { v: 1, items: {} };
    const ids = new Set([...Object.keys(a.items || {}), ...Object.keys(b.items || {})]);
    for (const id of ids) {
      const x = (a.items || {})[id], y = (b.items || {})[id];
      out.items[id] = !x ? y : !y ? x : ((y.u || 0) > (x.u || 0) ? y : x);
    }
    return out;
  }

  // ---------- GitHub sync for notes ----------
  const Sync = (function () {
    let timer = null, busy = false, again = false;
    const token = () => safeLS.get(LS.token) || "";
    const api = () => `https://api.github.com/repos/${CONFIG.notesRepo}/contents/${CONFIG.notesPath}`;
    const headers = () => ({
      Authorization: "Bearer " + token(),
      Accept: "application/vnd.github+json",
      "X-GitHub-Api-Version": "2022-11-28",
    });
    const b64enc = (str) => { const bytes = new TextEncoder().encode(str); let bin = ""; bytes.forEach((b) => (bin += String.fromCharCode(b))); return btoa(bin); };
    const b64dec = (b64) => { const bin = atob(b64.replace(/\s/g, "")); const bytes = Uint8Array.from(bin, (c) => c.charCodeAt(0)); return new TextDecoder().decode(bytes); };

    function setUI(state, label) {
      const dot = $("syncDot");
      dot.className = "sync-dot" + (state ? " " + state : "");
      $("syncLabel").textContent = label;
    }
    function idle() { setUI(token() ? "ok" : "", token() ? "Synced" : "This device only"); }

    async function pull() {
      const r = await fetch(api(), { headers: headers(), cache: "no-store" });
      if (r.status === 404) return { remote: { v: 1, items: {} }, sha: null };
      if (r.status === 401 || r.status === 403) throw new Error("GitHub refused the token (check it can read and write zscaler-news-notes).");
      if (!r.ok) throw new Error("GitHub returned " + r.status + ".");
      const j = await r.json();
      let remote = { v: 1, items: {} };
      try { remote = JSON.parse(b64dec(j.content || "")); } catch (e) { /* treat as empty */ }
      return { remote, sha: j.sha };
    }
    async function push(sha) {
      const body = { message: "Update bookmarks and notes", content: b64enc(JSON.stringify(STORE, null, 1)) };
      if (sha) body.sha = sha;
      const r = await fetch(api(), { method: "PUT", headers: Object.assign({ "Content-Type": "application/json" }, headers()), body: JSON.stringify(body) });
      if (r.status === 409 || r.status === 422) return false; // changed elsewhere; caller retries
      if (r.status === 401 || r.status === 403) throw new Error("GitHub refused the token (check Contents: Read and write on zscaler-news-notes).");
      if (r.status === 404) throw new Error("Repo zscaler-news-notes not found, or the token can't see it.");
      if (!r.ok) throw new Error("GitHub returned " + r.status + ".");
      return true;
    }
    async function run() {
      if (!token()) { idle(); return { ok: true, local: true }; }
      if (busy) { again = true; return { ok: true, queued: true }; }
      busy = true; setUI("busy", "Syncing…");
      try {
        for (let attempt = 0; attempt < 3; attempt++) {
          const { remote, sha } = await pull();
          const before = JSON.stringify(STORE);
          STORE = mergeStores(STORE, remote);
          saveStore();
          if (JSON.stringify(STORE) !== before) render();
          if (JSON.stringify(mergeStores(remote, STORE)) === JSON.stringify(remote) && sha) break; // remote already current
          if (await push(sha)) break;
        }
        idle();
        return { ok: true };
      } catch (e) {
        setUI("err", "Sync problem");
        return { ok: false, error: e.message || String(e) };
      } finally {
        busy = false;
        if (again) { again = false; schedule(); }
      }
    }
    function schedule() { clearTimeout(timer); if (token()) { setUI("busy", "Saving…"); timer = setTimeout(run, 1500); } }
    return { run, schedule, idle, token, setUI };
  })();

  // ---------- data ----------
  async function load() {
    let data;
    const inline = document.getElementById("zn-data"); // used only by the offline preview file
    try {
      if (inline) {
        data = JSON.parse(inline.textContent);
      } else {
        const r = await fetch(CONFIG.dataUrl, { cache: "no-cache" });
        if (!r.ok) throw new Error(r.status);
        data = await r.json();
      }
    } catch (e) {
      data = { items: [], error: true };
    }
    DATA = data || { items: [] };
    let items = (DATA.items || []).slice();
    // backfilled months live in their own files (site/data/backfill-*.json), listed by the publish step
    if (!data.error && !CONFIG.sample && !inline) {
      try {
        const base = CONFIG.dataUrl.replace(/[^/]*$/, "");
        const ir = await fetch(base + "backfill-index.json", { cache: "no-cache" });
        const files = ir.ok ? await ir.json() : [];
        const parts = await Promise.all((Array.isArray(files) ? files : []).filter((f) => /^backfill-[\w-]+\.json$/.test(f)).map(async (f) => {
          try { const r = await fetch(base + f, { cache: "no-cache" }); return r.ok ? (await r.json()).items || [] : []; } catch (e) { return []; }
        }));
        const have = new Set(items.map((i) => i && i.id));
        parts.flat().forEach((i) => { if (i && !have.has(i.id)) { i.backfill = true; items.push(i); have.add(i.id); } });
      } catch (e) { /* the backfill is optional */ }
    }
    // service advisories used to be cards; the Data Center tab now builds them from the Trust portal
    ITEMS = items.filter((it) => it && it.id && it.title && safeUrl(it.url) && it.category !== "advisories");
    ITEMS.sort((a, b) => (parseDate(b.published)?.getTime() || 0) - (parseDate(a.published)?.getTime() || 0));
    HL = highlightWindow();
  }

  // ---------- highlights: the latest 4 weeks (Sunday to Saturday, by Zscaler's publish date) ----------
  let HL = { weeks: [], from: 0, latest: 0 };
  function highlightWindow() {
    const hl = ITEMS.filter((it) => it.highlight && parseDate(it.published));
    if (!hl.length) return { weeks: [], from: 0, latest: 0 };
    const latest = Math.max(...hl.map((it) => weekStart(parseDate(it.published)).getTime()));
    const weeks = [0, 1, 2, 3].map((n) => { const d = new Date(latest); d.setDate(d.getDate() - 7 * n); return d.getTime(); });
    return { weeks, from: weeks[3], latest };
  }
  const hlWeek = (it) => (it.highlight && parseDate(it.published)) ? weekStart(parseDate(it.published)).getTime() : null;
  const isHighlight = (it) => { const w = hlWeek(it); return w !== null && w >= HL.from; };
  const isLatestHighlight = (it) => hlWeek(it) === HL.latest;

  // ---------- rendering ----------
  function itemText(it) {
    const r = rec(it.id);
    return [it.title, it.summary, (it.bullets || []).join(" "), it.applies, it.competitive?.line, (it.products || []).join(" "), it.section, CATS[it.category]?.label, host(it.url), r.n].join(" ").toLowerCase();
  }
  function passes(it, tab) {
    const r = rec(it.id);
    if (tabOf(it) !== (tab || TAB)) return false;
    if (F.range) { const d = parseDate(it.published); if (!d || Date.now() - d.getTime() > F.range * DAY) return false; }
    if (F.onlyNew && !isNew(it)) return false;
    if (F.onlyComp && !it.competitive) return false;
    if (F.onlySaved && !r.b) return false;
    if (F.onlyNotes && !(r.n || "").trim()) return false;
    if (F.q) { const t = itemText(it); if (!F.q.split(/\s+/).every((w) => t.includes(w))) return false; }
    return true;
  }

  function renderHeader() {
    const up = parseDate(DATA.updated);
    $("updatedLine").textContent = up ? "Updated " + fmtDate(up) : (DATA.error ? "Couldn't load updates" : "No updates yet");
    $("refreshBtn").href = CONFIG.refreshUrl;
    if (CONFIG.sample) {
      const b = $("sampleBanner");
      b.hidden = false;
      b.textContent = "Preview with sample cards: written by hand from verified Zscaler sources for layout review. Real cards come from the weekly run.";
    }
  }

  function jumpTo(id) {
    // open the card's tab, make sure the card is visible, then scroll to it
    const it = ITEMS.find((x) => x.id === id);
    if (it && tabOf(it) !== TAB) setTab(tabOf(it), true);
    const el = document.getElementById("card-" + id);
    if (!el || el.offsetParent === null) { clearFilters(); F.range = 0; $("range").value = "0"; renderFeed(); }
    const target = document.getElementById("card-" + id);
    if (target) { target.scrollIntoView({ behavior: "smooth", block: "start" }); target.classList.remove("flash"); void target.offsetWidth; target.classList.add("flash"); }
  }

  function renderWeek() {
    const run = DATA.latestRun || null;
    const runItems = run ? ITEMS.filter((it) => it.runId === run.id) : [];
    const stats = $("weekStats"); stats.textContent = "";
    $("highlights").textContent = "";
    if (!ITEMS.length) {
      $("weekEyebrow").textContent = "Getting started";
      $("weekTitle").textContent = "Your first weekly update is on the way";
      $("weekLede").textContent = "The refresh job runs every Sunday at 8:00 PM Eastern, and you approve each update before it goes live. Use Refresh now to run it sooner.";
      return;
    }
    const start = run ? parseDate(run.windowStart) : null, end = run ? parseDate(run.windowEnd || run.finished) : null;
    $("weekEyebrow").textContent = "This week" + (end ? " · " + fmtDate(end) : "");
    $("weekTitle").textContent = run && run.headline ? run.headline : "What's new across Zscaler";
    $("weekLede").textContent = (start && end ? `Latest update covers ${fmtDate(start)} to ${fmtDate(end)}. ` : "") + "Highlights from the last 4 weeks: select one to jump to the full card.";
    const pool = runItems.length ? runItems : ITEMS.slice(0, 12);
    const counts = {};
    pool.forEach((it) => (counts[it.category] = (counts[it.category] || 0) + 1));
    const byTab = (t) => pool.filter((i) => tabOf(i) === t).length;
    const statDefs = [["Updates", pool.length], ["Product updates", byTab("product")], ["Corporate news", byTab("corporate")], ["Threat insights", byTab("threats")], ["Data center alerts", dcPosts().length], ["Competitive", pool.filter((i) => i.competitive).length]];
    statDefs.forEach(([k, v]) => stats.appendChild(h("div", { class: "stat" }, h("b", { text: String(v) }), h("span", { text: k }))));
    const wrap = $("highlights");
    if (!HL.weeks.length) {
      pool.slice(0, 4).forEach((it) => wrap.appendChild(hlBox(it)));
      return;
    }
    HL.weeks.forEach((w, n) => {
      const items = ITEMS.filter((it) => hlWeek(it) === w).sort((a, b) => (b.importance || 0) - (a.importance || 0));
      const head = h("div", { class: "hl-week-head" },
        n === 0 ? h("span", { class: "pill-latest", text: "Latest" }) : null,
        h("b", { text: "Week of " + fmtDate(new Date(w)) }),
        h("span", { class: "hl-n", text: items.length ? `${items.length} highlight${items.length === 1 ? "" : "s"}` : "" }));
      wrap.appendChild(head);
      if (!items.length) { wrap.appendChild(h("p", { class: "hl-none", text: "No highlights for this week yet." })); return; }
      if (n === 0) {
        const grid = h("div", { class: "hl-grid" });
        items.forEach((it) => grid.appendChild(hlBox(it)));
        wrap.appendChild(grid);
      } else {
        const list = h("div", { class: "hl-rows" });
        items.forEach((it) => list.appendChild(h("button", { class: "hl-row", type: "button", onclick: () => jumpTo(it.id) },
          h("span", { class: "t", text: it.title }),
          h("span", { class: "m", text: (tabOf(it) === "product" ? sectionOf(it) : TABS[tabOf(it)].label) + " · " + fmtDate(parseDate(it.published)) }))));
        wrap.appendChild(list);
      }
    });
  }
  function hlBox(it) {
    return h("button", { class: "hl", type: "button", onclick: () => jumpTo(it.id) },
      h("span", { class: "k", text: TABS[tabOf(it)].label + (tabOf(it) === "product" ? " · " + sectionOf(it) : "") + " · " + fmtDate(parseDate(it.published)) }),
      h("b", { text: it.title }),
      h("p", { text: it.summary || "" }),
      it.competitive ? h("span", { class: "hl-comp", text: "Competitive (from the source)" }) : null);
  }

  // ---------- Your clouds & New York data centers ----------
  const ET_FMT = { timeZone: "America/New_York", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" };
  function fmtWindow(p) {
    const s = parseDate(p.start), e = parseDate(p.end);
    if (!s) return p.published ? "Posted " + fmtDate(parseDate(p.published)) : "";
    const a = s.toLocaleString("en-US", ET_FMT);
    if (!e || e.getTime() === s.getTime()) return a + " ET";
    const sameDay = s.toLocaleDateString("en-US", { timeZone: "America/New_York" }) === e.toLocaleDateString("en-US", { timeZone: "America/New_York" });
    return a + " – " + (sameDay ? e.toLocaleTimeString("en-US", { timeZone: "America/New_York", hour: "numeric", minute: "2-digit" }) : e.toLocaleString("en-US", ET_FMT)) + " ET";
  }
  function statusClass(st) {
    if (st === "Upcoming" || st === "Postponed") return "upcoming";
    if (["In Progress", "Investigating", "Identified", "Monitoring"].includes(st)) return "active";
    if (["Completed", "Resolved", "Window ended"].includes(st)) return "done";
    return "";
  }
  // Posts written by the current rules carry section + customerImpact. Older data (before the Dec 2026 rules) is
  // read cautiously: closed posts are hidden, advisories about CVEs count as security posts.
  const OPEN = ["Upcoming", "In Progress", "Investigating", "Identified", "Monitoring", "Postponed"];
  function dcPosts() {
    const mc = DATA.myClouds;
    if (!mc) return [];
    return (mc.posts || []).map((p) => {
      if (p.section) return p;
      if (p.status && !OPEN.includes(p.status)) return null;
      const sec = !p.status && /\bCVEs?\b|CVE-\d|vulnerab|\bflaws?\b/i.test(p.title) ? "security" : "event";
      return Object.assign({}, p, { section: sec, customerImpact: !!p.impact, impactNote: p.impact || null });
    }).filter(Boolean);
  }
  let showAllTrust = false;
  function trustItem(p) {
    const url = safeUrl(p.url);
    const dcLabel = p.datacenter ? p.datacenter + (p.tier === "secondary" ? " · major issues only" : "") : null;
    return h("li", { class: p.customerImpact ? "impact" : null },
      h("span", { class: "tstat " + statusClass(p.status), text: p.status || (p.section === "security" ? "Security" : p.category || "Advisory") }),
      h("div", { class: "tbody" },
        h("div", { class: "tbadges" },
          p.customerImpact ? h("span", { class: "badge-impact", text: "Customer impact" }) : null,
          dcLabel ? h("span", { class: "badge-ny" + (p.tier === "secondary" ? " secondary" : ""), text: dcLabel }) : null),
        url ? h("a", { class: "t", href: url, target: "_blank", rel: "noopener noreferrer" }, p.title) : h("b", { text: p.title }),
        h("div", { class: "tmeta" },
          h("span", { text: p.category }),
          fmtWindow(p) ? h("span", { text: "· " + fmtWindow(p) }) : null,
          ...(p.clouds || []).map((c) => h("span", { class: "tag", text: c }))),
        p.customerImpact && p.impactNote ? h("p", { class: "timpact", text: "Impact: " + p.impactNote }) : null,
        p.summary ? h("p", { class: "tsum", text: p.summary }) : null));
  }
  function renderClouds() {
    const mc = DATA.myClouds;
    $("cloudSection").hidden = !mc;
    if (!mc) return;
    const chips = $("cloudChips"); chips.textContent = "";
    (mc.clouds || []).forEach((c) => chips.appendChild(h("span", { class: "cloud-chip", text: c })));
    chips.appendChild(h("span", { class: "cloud-chip", text: "New York III · New York IV" }));
    chips.appendChild(h("span", { class: "cloud-chip muted", text: "Chicago · Washington DC · Boston: major issues" }));

    const grid = $("relGrid"); grid.textContent = "";
    (mc.releases || []).forEach((r) => {
      const url = safeUrl(r.url || "");
      const kids = [h("b", { text: `${r.product} · ${r.cloud}` }), "Latest release deployed", h("span", { class: "d", text: r.lastDeployed ? fmtDate(parseDate(r.lastDeployed + "T12:00:00")) : "Not available" })];
      grid.appendChild(url ? h("a", { class: "rel", href: url, target: "_blank", rel: "noopener noreferrer" }, kids) : h("div", { class: "rel" }, kids));
    });

    const posts = dcPosts();
    const events = posts.filter((p) => p.section !== "security");
    const security = posts.filter((p) => p.section === "security");
    const list = $("trustList"); list.textContent = "";
    const shown = showAllTrust ? events : events.slice(0, 8);
    if (!events.length) list.appendChild(h("li", null, h("span", { class: "tstat done", text: "All clear" }), h("div", { class: "tbody" }, "Nothing open right now for your clouds or data centers.")));
    shown.forEach((p) => list.appendChild(trustItem(p)));
    $("eventCount").textContent = events.length ? `(${events.length})` : "";
    const more = $("trustMore");
    more.hidden = events.length <= 8;
    more.textContent = showAllTrust ? "Show fewer" : `Show all ${events.length}`;
    more.onclick = () => { showAllTrust = !showAllTrust; renderClouds(); };

    const sl = $("securityList"); sl.textContent = "";
    if (!security.length) sl.appendChild(h("li", null, h("span", { class: "tstat done", text: "None" }), h("div", { class: "tbody" }, "No security advisories for your clouds in the last 30 days.")));
    security.forEach((p) => sl.appendChild(trustItem(p)));
    $("securityCount").textContent = security.length ? `(${security.length})` : "";

    const live = $("cloudLive"); live.textContent = "";
    live.append("Live status: ", ...(mc.clouds || []).flatMap((c, i) => [i ? " · " : "", h("a", { href: `https://trust.zscaler.com/${c}/cloud-status`, target: "_blank", rel: "noopener noreferrer" }, c)]));
    const up = parseDate(mc.updated);
    $("cloudSub").textContent = "From Zscaler's Trust portal, filtered to your clouds and data centers, plus the latest release deployed to each cloud." + (up ? " As of " + fmtDate(up) + "." : "");
  }

  function renderComp() {
    const comp = ITEMS.filter((it) => it.competitive && it.competitive.line).slice(0, 6);
    $("compSection").hidden = !comp.length;
    const row = $("compRow"); row.textContent = "";
    comp.forEach((it) =>
      row.appendChild(h("article", { class: "comp" },
        h("span", { class: "vs", text: "Competitive · " + (tabOf(it) === "product" ? sectionOf(it) : TABS[tabOf(it)].label) + " · " + fmtDate(parseDate(it.published)) }),
        h("b", { text: it.title }),
        h("p", { text: it.competitive.line }),
        h("button", { class: "jump", type: "button", onclick: () => jumpTo(it.id) }, "Read the full card →"))));
  }

  function renderTabs() {
    for (const k of Object.keys(TABS)) {
      const btn = $("tab-" + k), on = k === TAB;
      btn.setAttribute("aria-selected", String(on));
      btn.tabIndex = on ? 0 : -1;
      const n = k === "datacenters" ? dcPosts().length : ITEMS.filter((it) => passes(it, k)).length;
      $("n-" + k).textContent = n ? String(n) : "";
    }
    const bar = $("tabs"), cur = $("tab-" + TAB);  // keep the selected tab visible when the row scrolls sideways
    if (cur.offsetLeft < bar.scrollLeft || cur.offsetLeft + cur.offsetWidth > bar.scrollLeft + bar.clientWidth) bar.scrollLeft = cur.offsetLeft - 16;
    $("cloudSection").hidden = TAB !== "datacenters" || !DATA.myClouds;
    $("filters").hidden = TAB === "datacenters";  // the Data Center tab has no cards to search or filter
    $("panel").setAttribute("aria-labelledby", "tab-" + TAB);
    $("q").placeholder = "Search " + TABS[TAB].label + ": titles, summaries, products, CVEs…  (press / )";
  }

  function setTab(k, quiet) {
    if (!TABS[k]) k = "product";
    TAB = k;
    safeLS.set(LS.tab, k);
    if (location.hash !== "#" + k) history.replaceState(null, "", "#" + k);
    renderFeed();
    if (!quiet) $("tabs").scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function copyText(it) {
    const lines = [it.title];
    if (it.summary) lines.push("", it.summary);
    if ((it.bullets || []).length) lines.push("", ...it.bullets.map((b) => "• " + b));
    if (it.applies) lines.push("", "How does this apply: " + it.applies);
    if (it.competitive?.line) lines.push("", "Competitive: " + it.competitive.line);
    lines.push("", "Source: " + it.url);
    return lines.join("\n");
  }
  async function doCopy(it) {
    const text = copyText(it);
    try { await navigator.clipboard.writeText(text); toast("Copied summary and link"); }
    catch (e) {
      const ta = h("textarea", { class: "sr", "aria-hidden": "true" }); ta.value = text; document.body.appendChild(ta); ta.select();
      try { document.execCommand("copy"); toast("Copied summary and link"); } catch (x) { toast("Copy didn't work in this browser"); }
      ta.remove();
    }
  }

  // advisory cards: show only the customers' clouds, plus a count of the rest
  const MY_CLOUDS = ["zscalertwo.net", "zscalerthree.net", "private.zscaler.com", "zpatwo.net"];
  function cloudTags(it) {
    const all = it.clouds || [];
    if (!all.length) return [];
    const mine = (DATA.myClouds && DATA.myClouds.clouds) || MY_CLOUDS;
    const hit = all.filter((c) => mine.includes(c));
    const rest = all.length - hit.length;
    return [...hit.map((c) => h("span", { class: "tag tag-cloud", text: c })),
      rest ? h("span", { class: "tag", title: all.filter((c) => !mine.includes(c)).join(", "), text: `+${rest} more cloud${rest === 1 ? "" : "s"}` }) : null];
  }

  function card(it) {
    const r = rec(it.id);
    const cat = CATS[it.category] || { label: "Update", icon: "ic-release" };
    const pub = parseDate(it.published);
    const url = safeUrl(it.url);
    const el = h("article", { class: "card", id: "card-" + it.id });

    const top = h("div", { class: "card-top" },
      h("span", { class: "cat" }, icon(cat.icon), cat.label),
      ...(it.products || []).filter((p) => p !== sectionOf(it)).map((p) => h("span", { class: "tag", text: p })),
      isHighlight(it) ? h("span", { class: "badge-hl", text: isLatestHighlight(it) ? "Highlight · Latest" : "Highlight" }) : null,
      it.competitive ? h("span", { class: "badge-comp", text: "Competitive" }) : null,
      isNew(it) ? h("span", { class: "badge-new", text: "New" }) : null,
      pub ? h("span", { text: fmtDate(pub) }) : null,
      ...cloudTags(it));
    el.appendChild(top);
    el.appendChild(h("h3", null, h("a", { href: url, target: "_blank", rel: "noopener noreferrer" }, it.title)));
    if (it.summary) el.appendChild(h("p", { class: "summary", text: it.summary }));
    if ((it.bullets || []).length) el.appendChild(h("ul", { class: "tech" }, it.bullets.map((b) => h("li", { text: b }))));
    if (it.applies) el.appendChild(h("div", { class: "applies" }, h("b", { text: "How does this apply" }), it.applies));
    if (it.competitive && it.competitive.line) {
      el.appendChild(h("div", { class: "compline" }, h("b", { text: "Competitive angle · from the source" }), it.competitive.line));
    }

    // personal note (view mode)
    const noteView = h("div", { class: "note-view", hidden: !(r.n || "").trim() }, h("b", { text: "My note" }), h("span", { text: r.n || "" }));
    el.appendChild(noteView);
    const noteBox = h("div", { class: "note-box", hidden: true });
    const ta = h("textarea", { "aria-label": "Note for " + it.title, placeholder: "Add a private note (who to share it with, follow-ups…)" });
    const noteStatus = h("span", { text: "" });
    noteBox.append(ta, h("div", { class: "note-row" }, noteStatus,
      h("button", { class: "btn", type: "button", onclick: () => { noteBox.hidden = true; } }, "Cancel"),
      h("button", { class: "btn primary", type: "button", onclick: () => {
        setRec(it.id, { n: ta.value.trim() });
        noteBox.hidden = true; noteView.hidden = !ta.value.trim(); noteView.lastChild.textContent = ta.value.trim();
        noteBtn.setAttribute("aria-pressed", String(!!ta.value.trim()));
        toast(ta.value.trim() ? "Note saved" : "Note removed");
      } }, "Save note")));
    el.appendChild(noteBox);

    const check = it.check || {};
    const checkLabel = check.status === "verified" ? "Fact-checked against source" : "Auto-checked against source";
    const bmBtn = h("button", { class: "act", type: "button", "aria-pressed": String(!!r.b), title: "Bookmark",
      onclick: () => { const on = !rec(it.id).b; setRec(it.id, { b: on }); bmBtn.setAttribute("aria-pressed", String(on)); bmBtn.lastChild.textContent = on ? "Saved" : "Save"; toast(on ? "Bookmarked" : "Bookmark removed"); } },
      icon("ic-star"), r.b ? "Saved" : "Save");
    const noteBtn = h("button", { class: "act", type: "button", "aria-pressed": String(!!(r.n || "").trim()), title: "Add or edit a note",
      onclick: () => { ta.value = rec(it.id).n || ""; noteBox.hidden = !noteBox.hidden; if (!noteBox.hidden) ta.focus(); } }, "Note");
    const copyBtn = h("button", { class: "act", type: "button", title: "Copy a clean summary and link", onclick: () => doCopy(it) }, "Copy");

    el.appendChild(h("div", { class: "card-foot" },
      h("span", { class: "src" }, "Source: ", h("a", { href: url, target: "_blank", rel: "noopener noreferrer" }, it.sourceName || host(url))),
      h("span", { class: "check" + (check.status === "verified" ? " verified" : ""), title: check.note || "", text: checkLabel }),
      h("span", { class: "actions" }, bmBtn, noteBtn, copyBtn)));
    return el;
  }

  function renderFeed() {
    renderTabs();
    const feed = $("feed"); feed.textContent = "";
    const list = ITEMS.filter((it) => passes(it));
    const active = F.q || F.onlyNew || F.onlyComp || F.onlySaved || F.onlyNotes || F.range !== 90;
    $("resultCount").textContent = `${list.length} ${list.length === 1 ? "update" : "updates"} in ${TABS[TAB].label}`;
    $("clearFilters").hidden = !active;
    $("markSeen").hidden = !ITEMS.some(isNew);
    ["fNew", "fComp", "fSaved", "fNotes"].forEach((id, i) => $(id).setAttribute("aria-pressed", String([F.onlyNew, F.onlyComp, F.onlySaved, F.onlyNotes][i])));
    if (TAB === "datacenters") renderClouds();

    // section jump chips (Product Updates only)
    const chips = $("secChips"); chips.textContent = "";
    chips.hidden = TAB !== "product" || !list.length;
    const bySec = {};
    if (TAB === "product") {
      list.forEach((it) => (bySec[sectionOf(it)] = bySec[sectionOf(it)] || []).push(it));
      SECTIONS.forEach((sec) => {
        const n = (bySec[sec] || []).length;
        chips.appendChild(h("button", { class: "chip", type: "button", disabled: n ? null : true,
          onclick: () => document.getElementById(secId(sec))?.scrollIntoView({ behavior: "smooth", block: "start" }) },
          sec, h("span", { class: "n", text: " " + n })));
      });
    }

    if (TAB === "datacenters") return;  // the Data Center tab is built from the Trust portal above
    if (!ITEMS.length && TAB !== "datacenters") {
      feed.appendChild(h("div", { class: "empty" }, h("b", { text: DATA.error ? "Updates couldn't be loaded" : "No updates yet" }),
        DATA.error ? "Check your connection and reload the page." : "The first weekly run will fill this tab after you approve it."));
      return;
    }
    if (!list.length) {
      feed.appendChild(h("div", { class: "empty" }, h("b", { text: "Nothing matches in " + TABS[TAB].label }),
        active ? h("button", { class: "linkbtn", type: "button", onclick: () => { clearFilters(); renderFeed(); } }, "Clear filters") : "Try a longer date range."));
      return;
    }

    if (TAB === "product") {
      SECTIONS.filter((sec) => bySec[sec]).forEach((sec) => {
        const items = bySec[sec];
        feed.appendChild(h("div", { class: "prod-sec", id: secId(sec) },
          h("div", { class: "prod-head" }, h("h3", { text: sec }), h("span", { text: `${items.length} ${items.length === 1 ? "update" : "updates"}` }))));
        items.forEach((it) => feed.appendChild(card(it)));
      });
      return;
    }
    let lastWeek = null;
    for (const it of list) {
      const d = parseDate(it.published);
      const wk = d ? weekStart(d).getTime() : 0;
      if (wk !== lastWeek) { lastWeek = wk; feed.appendChild(h("p", { class: "week-label", text: d ? "Week of " + fmtDate(weekStart(d)) : "Undated" })); }
      feed.appendChild(card(it));
    }
  }

  function clearFilters() {
    F.q = ""; F.range = 90; F.onlyNew = F.onlyComp = F.onlySaved = F.onlyNotes = false;
    $("q").value = ""; $("range").value = "90";
  }

  function render() { renderHeader(); renderWeek(); renderComp(); renderFeed(); }

  let toastTimer = null;
  function toast(msg) { const t = $("toast"); t.textContent = msg; t.hidden = false; clearTimeout(toastTimer); toastTimer = setTimeout(() => (t.hidden = true), 2200); }

  // ---------- events ----------
  function wire() {
    let qTimer;
    $("q").addEventListener("input", (e) => { clearTimeout(qTimer); qTimer = setTimeout(() => { F.q = e.target.value.trim().toLowerCase(); renderFeed(); }, 120); });
    document.querySelectorAll(".tab").forEach((btn) => btn.addEventListener("click", () => setTab(btn.dataset.tab, true)));
    $("tabs").addEventListener("keydown", (e) => {
      const keys = Object.keys(TABS), i = keys.indexOf(TAB);
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        e.preventDefault();
        const k = keys[(i + (e.key === "ArrowRight" ? 1 : keys.length - 1)) % keys.length];
        setTab(k, true); $("tab-" + k).focus();
      }
    });
    window.addEventListener("hashchange", () => { const k = location.hash.slice(1); if (TABS[k] && k !== TAB) setTab(k, true); });
    $("range").addEventListener("change", (e) => { F.range = Number(e.target.value); renderFeed(); });
    $("fNew").addEventListener("click", () => { F.onlyNew = !F.onlyNew; renderFeed(); });
    $("fComp").addEventListener("click", () => { F.onlyComp = !F.onlyComp; renderFeed(); });
    $("fSaved").addEventListener("click", () => { F.onlySaved = !F.onlySaved; renderFeed(); });
    $("fNotes").addEventListener("click", () => { F.onlyNotes = !F.onlyNotes; renderFeed(); });
    $("clearFilters").addEventListener("click", () => { clearFilters(); renderFeed(); });
    $("markSeen").addEventListener("click", () => { PREV_VISIT = Date.now(); safeSS.set(SS.prev, String(PREV_VISIT)); F.onlyNew = false; render(); toast("Marked all as seen"); });
    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && !/input|textarea|select/i.test(document.activeElement?.tagName || "")) { e.preventDefault(); $("q").focus(); }
    });

    const dlg = $("syncDlg");
    const status = (msg) => ($("syncStatus").textContent = msg);
    $("syncBtn").addEventListener("click", () => {
      $("tokenInput").value = "";
      status(Sync.token() ? "Connected to zscaler-news-notes. Bookmarks and notes sync across your devices." : "Not connected. Saving on this device only.");
      if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", "");
    });
    $("saveTokenBtn").addEventListener("click", async () => {
      const t = $("tokenInput").value.trim();
      if (!t) { status("Paste a token first."); return; }
      safeLS.set(LS.token, t); $("tokenInput").value = "";
      status("Connecting…");
      const res = await Sync.run();
      if (res.ok) status("Connected. Bookmarks and notes now sync across your devices.");
      else { safeLS.del(LS.token); Sync.idle(); status("Couldn't connect: " + res.error + " The token was not kept."); }
    });
    $("syncNowBtn").addEventListener("click", async () => {
      if (!Sync.token()) { status("Not connected yet. Paste a token and choose Save and connect."); return; }
      status("Syncing…"); const res = await Sync.run();
      status(res.ok ? "Up to date." : "Sync problem: " + res.error);
    });
    $("disconnectBtn").addEventListener("click", () => { safeLS.del(LS.token); Sync.idle(); status("Disconnected. Your bookmarks and notes stay on this device; the copy in GitHub is untouched."); });
  }

  // ---------- start ----------
  async function start() {
    initVisit();
    const hashTab = location.hash.slice(1);
    TAB = TABS[hashTab] ? hashTab : (TABS[safeLS.get(LS.tab)] ? safeLS.get(LS.tab) : "product");
    wire();
    Sync.idle();
    await load();
    render();
    if (Sync.token()) Sync.run();
    if ("serviceWorker" in navigator && !CONFIG.sample && location.protocol === "https:") {
      navigator.serviceWorker.register("sw.js").catch(() => { /* offline support is optional */ });
    }
  }
  start();
})();
