import { CONFIG } from "./config.js";
import { applyCleaningPipeline, toCSV, toJSON, toMarkdown, toTSV, toXLSX } from "./cleaner.js";
import { activateLicenseKey, deactivateLicense, revalidateIfNeeded } from "./license.js";

const BUFFER_STORAGE_KEY = "tablesnap_multipage_buffer_v1";

let state = {
  isPro: false,
  licenseKey: "",
  pageTitle: "",
  datasets: [],
  activeIndex: 0,
  selectedCols: [],
  usingBuffer: false,
  buffer: { headers: [], rows: [], pages: 0 }
};

const $ = (id) => document.getElementById(id);

function showToast(msg, duration = 2200) {
  const el = $("toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => el.classList.add("hidden"), duration);
}

function getCurrentRawDataset() {
  if (state.usingBuffer) {
    return {
      id: "buffer",
      kind: "table",
      label: `Multi-Page Buffer (${state.buffer.pages} pages)`,
      headers: state.buffer.headers,
      rows: state.buffer.rows
    };
  }
  return state.datasets[state.activeIndex] || null;
}

function getCleanOptions(enforceLimit = true) {
  return {
    selectedCols: state.selectedCols,
    trimWhitespace: $("optTrim").checked,
    dropEmptyRows: $("optDropEmpty").checked,
    deduplicate: $("optDedupe").checked,
    cleanNumbers: state.isPro && $("optCleanNums").checked,
    rowLimit: (!state.isPro && enforceLimit) ? CONFIG.FREE_ROW_LIMIT : Infinity
  };
}

function syncProUI() {
  const badge = $("planBadge");
  if (state.isPro) {
    badge.textContent = "PRO";
    badge.className = "badge badge-pro";
    $("btnUpgrade").textContent = "Pro ✓";
    $("licenseForm").classList.add("hidden");
    $("licenseActiveBox").classList.remove("hidden");
    $("buyLink").classList.add("hidden");
    $("maskedKey").textContent = state.licenseKey
      ? `${state.licenseKey.slice(0, 6)}••••${state.licenseKey.slice(-4)}`
      : "ACTIVE";
    document.querySelectorAll(".tag-pro, .tag-pro-inv").forEach((el) => el.classList.add("hidden"));
  } else {
    badge.textContent = "FREE";
    badge.className = "badge badge-free";
    $("btnUpgrade").textContent = "Pro";
    $("licenseForm").classList.remove("hidden");
    $("licenseActiveBox").classList.add("hidden");
    $("buyLink").classList.remove("hidden");
    document.querySelectorAll(".tag-pro, .tag-pro-inv").forEach((el) => el.classList.remove("hidden"));
  }
  $("buyLink").href = CONFIG.CHECKOUT_URL;
}

function renderBufferBar() {
  $("bufferCount").textContent = String(state.buffer.rows.length);
  $("bufferPages").textContent = String(state.buffer.pages);
  const hasBuf = state.buffer.rows.length > 0;
  $("btnUseBuffer").classList.toggle("hidden", !hasBuf);
  $("btnClearBuffer").classList.toggle("hidden", !hasBuf);
  $("btnUseBuffer").textContent = state.usingBuffer ? "Back to Page" : "Export Buffer";
}

function renderDatasets() {
  const list = $("datasetList");
  list.replaceChildren();
  $("datasetCount").textContent = String(state.datasets.length);

  state.datasets.forEach((ds, idx) => {
    const card = document.createElement("div");
    card.className = `ds-card ${!state.usingBuffer && idx === state.activeIndex ? "active" : ""}`;
    const isLockedList = ds.kind === "list" && !state.isPro;

    const top = document.createElement("div");
    top.className = "ds-top";
    const kindSpan = document.createElement("span");
    kindSpan.className = `ds-kind ${ds.kind}`;
    kindSpan.textContent = `${ds.kind}${isLockedList ? " · PRO" : ""}`;
    const dimsSpan = document.createElement("span");
    dimsSpan.className = "ds-dims";
    dimsSpan.textContent = `${ds.rowCount}×${ds.colCount}`;
    top.append(kindSpan, dimsSpan);

    const lbl = document.createElement("div");
    lbl.className = "ds-label";
    lbl.title = ds.label;
    lbl.textContent = ds.label;

    card.append(top, lbl);
    card.addEventListener("click", async () => {
      state.usingBuffer = false;
      state.activeIndex = idx;
      state.selectedCols = ds.headers.map((_, i) => i);
      renderBufferBar();
      renderDatasets();
      renderColumns();
      renderPreview();
      await highlightOnTab(ds.id);
    });
    list.appendChild(card);
  });
}

function renderColumns() {
  const ds = getCurrentRawDataset();
  const sec = $("colSection");
  const wrap = $("colPills");
  if (!ds || !ds.headers.length) {
    sec.classList.add("hidden");
    return;
  }
  sec.classList.remove("hidden");
  wrap.replaceChildren();
  ds.headers.forEach((h, i) => {
    const pill = document.createElement("button");
    const on = state.selectedCols.includes(i);
    pill.className = `col-pill ${on ? "on" : ""}`;
    pill.textContent = h || `Col ${i + 1}`;
    pill.title = h || `Col ${i + 1}`;
    pill.addEventListener("click", () => {
      if (state.selectedCols.includes(i)) {
        if (state.selectedCols.length > 1) {
          state.selectedCols = state.selectedCols.filter((x) => x !== i);
        }
      } else {
        state.selectedCols = [...state.selectedCols, i].sort((a, b) => a - b);
      }
      renderColumns();
      renderPreview();
    });
    wrap.appendChild(pill);
  });
}

function renderPreview() {
  const ds = getCurrentRawDataset();
  const table = $("previewTable");
  const empty = $("emptyState");
  const btns = ["btnCopy", "btnCsv", "btnMd", "btnJson", "btnXlsx"];

  if (!ds || !ds.headers.length) {
    table.classList.add("hidden");
    empty.classList.remove("hidden");
    $("limitNotice").classList.add("hidden");
    btns.forEach((b) => ($(b).disabled = true));
    return;
  }

  const cleaned = applyCleaningPipeline(ds, getCleanOptions(true));
  table.classList.remove("hidden");
  empty.classList.add("hidden");
  btns.forEach((b) => ($(b).disabled = false));

  const head = $("previewHead");
  const body = $("previewBody");
  head.replaceChildren();
  body.replaceChildren();

  const htr = document.createElement("tr");
  cleaned.headers.forEach((h) => {
    const th = document.createElement("th");
    th.textContent = h;
    th.title = h;
    htr.appendChild(th);
  });
  head.appendChild(htr);

  const previewSlice = cleaned.rows.slice(0, 30);
  for (const row of previewSlice) {
    const tr = document.createElement("tr");
    for (const cell of row) {
      const td = document.createElement("td");
      td.textContent = cell;
      td.title = cell;
      tr.appendChild(td);
    }
    body.appendChild(tr);
  }

  if (cleaned.truncated) {
    $("totalRowsHint").textContent = String(cleaned.totalCleanRows);
    $("limitNotice").classList.remove("hidden");
  } else {
    $("limitNotice").classList.add("hidden");
  }
}

async function getActiveTab() {
  const tabs = await chrome.tabs.query({ active: true, currentWindow: true });
  return tabs[0] || null;
}

async function ensureExtractorInjected(tabId) {
  await chrome.scripting.executeScript({
    target: { tabId },
    files: ["src/extractor.js"]
  });
}

async function highlightOnTab(datasetId) {
  try {
    const tab = await getActiveTab();
    if (!tab || !tab.id) return;
    await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: (id) => window.__TABLESNAP_EXTRACTOR__?.highlightElementById(id),
      args: [datasetId]
    });
  } catch {
    // Ignore restricted chrome:// pages
  }
}

async function scanActiveTab() {
  const tab = await getActiveTab();
  if (!tab || !tab.id || /^(chrome|edge|about|chrome-extension|moz-extension):/i.test(tab.url || "")) {
    $("pageMeta").textContent = "Open any webpage to snap tables";
    state.datasets = [];
    renderDatasets();
    renderColumns();
    renderPreview();
    return;
  }

  const includeLinks = $("optLinks").checked;
  $("pageMeta").textContent = `Scanning ${new URL(tab.url).hostname}...`;

  try {
    await ensureExtractorInjected(tab.id);
    const [{ result }] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: (inc) => window.__TABLESNAP_EXTRACTOR__?.detectAllDatasets(inc),
      args: [includeLinks]
    });

    const datasets = result?.datasets || [];
    // Also surface last visually picked dataset if from this exact URL
    const stored = await chrome.storage.local.get(["tablesnap_last_picked"]);
    const picked = stored.tablesnap_last_picked;
    if (picked && picked.pageUrl === tab.url) {
      datasets.unshift({ ...picked, label: `Picked: ${picked.label}` });
      await chrome.storage.local.remove(["tablesnap_last_picked"]);
    }

    state.pageTitle = result?.pageTitle || tab.title || "tablesnap";
    state.datasets = datasets;
    state.activeIndex = 0;
    state.usingBuffer = false;
    state.selectedCols = datasets[0] ? datasets[0].headers.map((_, i) => i) : [];

    $("pageMeta").textContent = new URL(tab.url).hostname;
    renderBufferBar();
    renderDatasets();
    renderColumns();
    renderPreview();
  } catch (err) {
    $("pageMeta").textContent = "Cannot access this restricted page";
    state.datasets = [];
    renderDatasets();
    renderColumns();
    renderPreview();
  }
}

function openProDrawer(reasonMsg = "") {
  $("proDrawer").classList.remove("hidden");
  if (reasonMsg) {
    $("licenseStatus").className = "status-msg";
    $("licenseStatus").textContent = reasonMsg;
  }
}

function requirePro(featureName) {
  if (state.isPro) return true;
  openProDrawer(`${featureName} is a TableSnap Pro feature ($14.99 lifetime).`);
  return false;
}

function safeFileBase() {
  const raw = (state.pageTitle || "tablesnap").replace(/[^a-zA-Z0-9\u4e00-\u9fa5_-]+/g, "_").slice(0, 36);
  const ts = new Date().toISOString().slice(0, 10);
  return `${raw || "tablesnap"}_${ts}`;
}

function downloadBlob(blob, filename) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1500);
}

function checkListAccess(ds) {
  if (ds && ds.kind === "list" && !state.isPro) {
    return requirePro("Smart Card/List extraction");
  }
  return true;
}

async function init() {
  const lic = await revalidateIfNeeded();
  state.isPro = Boolean(lic.active);
  state.licenseKey = lic.key || "";

  const bufStore = await chrome.storage.local.get([BUFFER_STORAGE_KEY]);
  if (bufStore[BUFFER_STORAGE_KEY]) {
    state.buffer = bufStore[BUFFER_STORAGE_KEY];
  }

  syncProUI();
  renderBufferBar();

  // Event bindings
  $("btnRescan").addEventListener("click", scanActiveTab);
  $("btnUpgrade").addEventListener("click", () => $("proDrawer").classList.toggle("hidden"));
  $("btnCloseDrawer").addEventListener("click", () => $("proDrawer").classList.add("hidden"));
  $("btnNoticeUpgrade").addEventListener("click", () => openProDrawer("Unlock unlimited rows with Pro."));

  $("btnActivate").addEventListener("click", async () => {
    const key = $("licenseInput").value;
    $("licenseStatus").className = "status-msg";
    $("licenseStatus").textContent = "Activating...";
    const res = await activateLicenseKey(key);
    if (res.ok) {
      state.isPro = true;
      state.licenseKey = res.state.key;
      syncProUI();
      renderDatasets();
      renderPreview();
      $("licenseStatus").className = "status-msg ok";
      $("licenseStatus").textContent = "✓ TableSnap Pro activated!";
    } else {
      $("licenseStatus").className = "status-msg";
      $("licenseStatus").textContent = res.error;
    }
  });

  $("btnDeactivate").addEventListener("click", async () => {
    await deactivateLicense();
    state.isPro = false;
    state.licenseKey = "";
    syncProUI();
    renderDatasets();
    renderPreview();
    showToast("License deactivated on this device");
  });

  $("btnPick").addEventListener("click", async () => {
    const tab = await getActiveTab();
    if (!tab || !tab.id) return;
    try {
      await ensureExtractorInjected(tab.id);
      await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: (inc) => window.__TABLESNAP_EXTRACTOR__?.startVisualPicker(inc),
        args: [$("optLinks").checked]
      });
      window.close();
    } catch {
      showToast("Cannot run picker on this restricted page");
    }
  });

  ["optTrim", "optDropEmpty", "optDedupe"].forEach((id) =>
    $(id).addEventListener("change", renderPreview)
  );
  $("optLinks").addEventListener("change", scanActiveTab);
  $("optCleanNums").addEventListener("change", (e) => {
    if (e.target.checked && !requirePro("Clean Numbers formatter")) {
      e.target.checked = false;
      return;
    }
    renderPreview();
  });

  $("btnAllCols").addEventListener("click", () => {
    const ds = getCurrentRawDataset();
    if (!ds) return;
    state.selectedCols = ds.headers.map((_, i) => i);
    renderColumns();
    renderPreview();
  });

  $("btnAppend").addEventListener("click", async () => {
    if (!requirePro("Multi-Page Capture Buffer")) return;
    const ds = state.datasets[state.activeIndex];
    if (!ds) return;
    const cleaned = applyCleaningPipeline(ds, getCleanOptions(false));
    if (state.buffer.headers.length === 0) {
      state.buffer.headers = cleaned.headers;
    }
    state.buffer.rows.push(...cleaned.rows);
    state.buffer.pages += 1;
    await chrome.storage.local.set({ [BUFFER_STORAGE_KEY]: state.buffer });
    renderBufferBar();
    showToast(`Appended ${cleaned.rows.length} rows (${state.buffer.rows.length} total)`);
  });

  $("btnUseBuffer").addEventListener("click", () => {
    state.usingBuffer = !state.usingBuffer;
    const ds = getCurrentRawDataset();
    state.selectedCols = ds ? ds.headers.map((_, i) => i) : [];
    renderBufferBar();
    renderDatasets();
    renderColumns();
    renderPreview();
  });

  $("btnClearBuffer").addEventListener("click", async () => {
    state.buffer = { headers: [], rows: [], pages: 0 };
    state.usingBuffer = false;
    await chrome.storage.local.remove([BUFFER_STORAGE_KEY]);
    const ds = getCurrentRawDataset();
    state.selectedCols = ds ? ds.headers.map((_, i) => i) : [];
    renderBufferBar();
    renderDatasets();
    renderColumns();
    renderPreview();
    showToast("Multi-page buffer cleared");
  });

  $("btnCopy").addEventListener("click", async () => {
    const ds = getCurrentRawDataset();
    if (!ds || !checkListAccess(ds)) return;
    const { headers, rows } = applyCleaningPipeline(ds, getCleanOptions(true));
    await navigator.clipboard.writeText(toTSV(headers, rows));
    showToast(`Copied ${rows.length} rows (paste directly into Excel / Sheets)`);
  });

  $("btnCsv").addEventListener("click", () => {
    const ds = getCurrentRawDataset();
    if (!ds || !checkListAccess(ds)) return;
    const { headers, rows } = applyCleaningPipeline(ds, getCleanOptions(true));
    const csv = toCSV(headers, rows);
    downloadBlob(new Blob([csv], { type: "text/csv;charset=utf-8" }), `${safeFileBase()}.csv`);
    showToast(`Exported ${rows.length} rows to CSV`);
  });

  $("btnMd").addEventListener("click", async () => {
    const ds = getCurrentRawDataset();
    if (!ds || !checkListAccess(ds)) return;
    const { headers, rows } = applyCleaningPipeline(ds, getCleanOptions(true));
    const md = toMarkdown(headers, rows);
    await navigator.clipboard.writeText(md);
    showToast(`Copied Markdown table (${rows.length} rows)`);
  });

  $("btnJson").addEventListener("click", () => {
    if (!requirePro("JSON export")) return;
    const ds = getCurrentRawDataset();
    if (!ds) return;
    const { headers, rows } = applyCleaningPipeline(ds, getCleanOptions(false));
    const txt = toJSON(headers, rows);
    downloadBlob(new Blob([txt], { type: "application/json;charset=utf-8" }), `${safeFileBase()}.json`);
    showToast(`Exported ${rows.length} rows to JSON`);
  });

  $("btnXlsx").addEventListener("click", () => {
    if (!requirePro("Native Excel (.xlsx) export")) return;
    const ds = getCurrentRawDataset();
    if (!ds) return;
    const { headers, rows } = applyCleaningPipeline(ds, getCleanOptions(false));
    const bytes = toXLSX(headers, rows, "TableSnap");
    downloadBlob(
      new Blob([bytes], { type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" }),
      `${safeFileBase()}.xlsx`
    );
    showToast(`Exported ${rows.length} rows to Excel (.xlsx)`);
  });

  await scanActiveTab();
}

init();
