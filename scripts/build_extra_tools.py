#!/usr/bin/env python3
"""
Appends 10 high-search-intent client-side Dev / Data / SEO power tools to tablesnappro.xyz/tools/
(expanding total from 16 -> 26 live free tools) and updates sitemap.xml (30 URLs).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
TOOLS_DIR = os.path.join(DOCS, "tools")

CREEM_TABLESNAP = "https://www.creem.io/product/prod_bLa2hxUdL751ZTT4IKqsG"
CREEM_SITEAUDIT = "https://www.creem.io/product/prod_4UM90NNAmyBjKvUPbN62Lr"
CREEM_BUNDLE = "https://www.creem.io/product/prod_6e65iaefnTEux23nBBGNTg"
AMO_TABLESNAP = "https://addons.mozilla.org/en-US/firefox/addon/tablesnap-pro-excel/"
AMO_SITEAUDIT = "https://addons.mozilla.org/en-US/firefox/addon/siteaudit-snap-pro/"

BASE_CSS = """
:root { --bg:#070d19; --card:#0f172a; --border:#1e293b; --text:#f1f5f9; --muted:#94a3b8; --accent:#14b8a6; --indigo:#6366f1; }
* { box-sizing:border-box; margin:0; padding:0; }
body { background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif; line-height:1.6; }
.wrap { max-width:980px; margin:0 auto; padding:0 20px; }
nav { display:flex; justify-content:space-between; align-items:center; padding:18px 0; border-bottom:1px solid var(--border); flex-wrap:wrap; gap:12px; }
.brand { font-weight:800; font-size:18px; color:#f8fafc; text-decoration:none; display:flex; align-items:center; gap:8px; }
.dot { width:12px; height:12px; border-radius:3px; background:linear-gradient(135deg,#14b8a6,#38bdf8); display:inline-block; }
nav .links a { color:var(--muted); text-decoration:none; margin-left:16px; font-size:13.5px; font-weight:500; }
nav .links a:hover { color:#fff; }
.head { padding:34px 0 18px; }
.pill { display:inline-block; font-size:11px; font-weight:700; color:#2dd4bf; background:rgba(20,184,166,.12); border:1px solid rgba(20,184,166,.35); padding:3px 10px; border-radius:999px; margin-bottom:12px; }
.pill.seo { color:#a5b4fc; background:rgba(99,102,241,.14); border-color:rgba(99,102,241,.4); }
h1 { font-size:31px; line-height:1.2; margin-bottom:10px; }
.lead { color:var(--muted); font-size:15.5px; max-width:740px; }
.workspace { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:20px; margin:18px 0 26px; }
textarea, input[type="text"], input[type="url"], select { width:100%; background:#060a14; color:#e2e8f0; border:1px solid var(--border); border-radius:9px; padding:11px 13px; font-family:ui-monospace,SFMono-Regular,Consolas,monospace; font-size:13px; }
textarea { min-height:150px; resize:vertical; }
.two-col { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:14px; margin-bottom:12px; }
.field label { display:block; font-size:12.5px; color:#cbd5e1; margin-bottom:5px; font-weight:600; }
.controls { display:flex; flex-wrap:wrap; gap:12px; align-items:center; justify-content:space-between; margin:14px 0; }
.opts { display:flex; flex-wrap:wrap; gap:14px; font-size:13px; color:#cbd5e1; }
.opts label { display:inline-flex; align-items:center; gap:5px; cursor:pointer; }
.btns { display:flex; flex-wrap:wrap; gap:8px; }
.btn { border:1px solid transparent; border-radius:8px; padding:9px 15px; font-size:13.5px; font-weight:700; cursor:pointer; text-decoration:none; display:inline-flex; align-items:center; gap:6px; }
.btn-primary { background:var(--accent); color:#042f2e; }
.btn-indigo { background:var(--indigo); color:#fff; }
.btn-sec { background:#1e293b; color:#f1f5f9; border-color:#334155; }
.status { font-size:13px; color:#2dd4bf; margin:8px 0; min-height:20px; }
.status.err { color:#f87171; }
.preview-box { max-height:310px; overflow:auto; border:1px solid var(--border); border-radius:10px; background:#060a14; margin-top:12px; }
table { width:100%; border-collapse:collapse; font-size:12.5px; }
th, td { border:1px solid #1e293b; padding:7px 10px; text-align:left; white-space:nowrap; }
th { background:#0f172a; color:#2dd4bf; position:sticky; top:0; }
pre.out-code { padding:14px; font-family:ui-monospace,Consolas,monospace; font-size:12.5px; color:#e2e8f0; white-space:pre-wrap; word-break:break-word; overflow:auto; }
.upsell { background:linear-gradient(135deg,rgba(20,184,166,.12),rgba(15,23,42,.95)); border:1px solid rgba(20,184,166,.4); border-radius:14px; padding:22px; margin:24px 0 30px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px; }
.upsell.seo { background:linear-gradient(135deg,rgba(99,102,241,.16),rgba(15,23,42,.95)); border-color:rgba(99,102,241,.45); }
.upsell h3 { font-size:18px; margin-bottom:4px; }
.upsell p { color:var(--muted); font-size:14px; max-width:560px; }
.related { margin:10px 0 34px; }
.related h2 { font-size:18px; margin-bottom:12px; }
.rel-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:10px; }
.rel-card { background:var(--card); border:1px solid var(--border); border-radius:10px; padding:12px 14px; text-decoration:none; color:var(--text); font-size:13.5px; font-weight:600; }
.rel-card:hover { border-color:var(--accent); color:#2dd4bf; }
.faq { margin:10px 0 44px; }
.faq h2 { font-size:19px; margin-bottom:10px; }
.faq p { color:var(--muted); font-size:14px; margin-bottom:12px; }
footer { border-top:1px solid var(--border); padding:24px 0; color:var(--muted); font-size:13px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px; }
footer a { color:var(--muted); text-decoration:none; }
"""

CROSS_LINKS = [
    ("html-table-to-excel.html", "HTML Table → Excel"),
    ("json-to-excel.html", "JSON → Excel (.xlsx)"),
    ("csv-to-markdown.html", "CSV → Markdown"),
    ("clean-csv-online.html", "Online CSV Cleaner"),
    ("sql-insert-to-csv.html", "SQL INSERT → CSV"),
    ("meta-tag-generator.html", "SEO Meta & OG Generator"),
    ("schema-jsonld-generator.html", "Schema JSON-LD Builder"),
    ("utm-link-builder.html", "Batch UTM Link Builder"),
]


def render_page(slug, title, h1, desc, ws, js, faq, theme="data"):
    is_seo = (theme == "seo")
    pill = "FREE TECHNICAL SEO & DEV TOOL · 100% LOCAL" if is_seo else "100% CLIENT-SIDE · ZERO UPLOAD · INSTANT"
    upsell_block = (
        f'''<section class="upsell seo"><div><h3>Audit any webpage's SEO, Pixels, Schema &amp; WCAG in 1 click</h3><p>SiteAudit Snap Pro inspects live pages locally and exports executive PDF/HTML, CSV &amp; JSON client reports.</p></div><div class="btns"><a class="btn btn-sec" href="{AMO_SITEAUDIT}" target="_blank" rel="noreferrer">Install SiteAudit Snap</a><a class="btn btn-indigo" href="{CREEM_SITEAUDIT}" target="_blank" rel="noreferrer">Get Pro ($19.99)</a></div></section>'''
        if is_seo else
        f'''<section class="upsell"><div><h3>Automate web tables &amp; IDE data exports in 1 click</h3><p>Get TableSnap Pro (browser) + SheetSnap VSX (Cursor/VS Code) + SiteAudit Snap Pro with one $29.99 lifetime pass.</p></div><div class="btns"><a class="btn btn-sec" href="../sheetsnap.html">SheetSnap IDE Extension</a><a class="btn btn-primary" href="{CREEM_BUNDLE}" target="_blank" rel="noreferrer">All-Access Pass ($29.99)</a></div></section>'''
    )
    rel = "".join(f'<a class="rel-card" href="{s}">{n} &rarr;</a>' for s, n in CROSS_LINKS if s != slug)[:8]
    rel_html = f'<section class="related"><h2>More Free Local Tools</h2><div class="rel-grid">' + "".join(f'<a class="rel-card" href="{s}">{n} &rarr;</a>' for s, n in CROSS_LINKS if s != slug) + '</div></section>'
    schema = f'''<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebApplication","name":"{h1}","url":"https://tablesnappro.xyz/tools/{slug}","applicationCategory":"DeveloperApplication","operatingSystem":"Any","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}}}}</script>'''

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="https://tablesnappro.xyz/tools/{slug}" />
  {schema}
  <style>{BASE_CSS}</style>
</head>
<body>
  <div class="wrap">
    <nav>
      <a class="brand" href="../index.html"><span class="dot"></span>TableSnap Studio</a>
      <div class="links">
        <a href="../index.html#free-tools">All 26 Free Tools</a>
        <a href="../sheetsnap.html">SheetSnap VSX</a>
        <a href="../siteaudit.html">SiteAudit Snap</a>
        <a href="../index.html#pricing" style="color:#2dd4bf;">All-Access ($29.99)</a>
      </div>
    </nav>
    <section class="head">
      <div class="pill{" seo" if is_seo else ""}">{pill}</div>
      <h1>{h1}</h1>
      <p class="lead">{desc}</p>
    </section>
    <section class="workspace">{ws}</section>
    {upsell_block}
    {rel_html}
    <section class="faq"><h2>How It Works &amp; Privacy</h2><p>{faq}</p></section>
    <footer>
      <span>&copy; 2026 TableSnap Studio · tablesnappro.xyz</span>
      <div><a href="../index.html">Home</a> &nbsp;·&nbsp; <a href="../sheetsnap.html">SheetSnap VSX</a> &nbsp;·&nbsp; <a href="../privacy.html">Privacy</a></div>
    </footer>
  </div>
  <script type="module">{js}</script>
</body>
</html>
'''
    with open(os.path.join(TOOLS_DIR, slug), "w", encoding="utf-8") as f:
        f.write(html)


NEW_SLUGS = []

# 17. JSON Formatter, Minifier & Excel Exporter
render_page(
    "json-formatter-validator.html",
    "Free JSON Formatter, Validator, Minifier & Excel Exporter — TableSnap",
    "JSON Formatter, Validator & Excel (.xlsx) Converter",
    "Beautify, minify, validate syntax errors, and export any JSON array or nested API response straight to styled Excel (.xlsx) — 100% locally in your browser.",
    '''<textarea id="inJson">{"studio":"TableSnap","products":[{"name":"TableSnap Pro","price":14.99,"local":true},{"name":"SiteAudit Snap","price":19.99,"local":true},{"name":"SheetSnap VSX","price":29.99,"local":true}]}</textarea>
    <div class="controls">
      <div id="status" class="status"></div>
      <div class="btns">
        <button id="bFmt" class="btn btn-sec">Format (2 Spaces)</button>
        <button id="bMin" class="btn btn-sec">Minify</button>
        <button id="bCopy" class="btn btn-sec">Copy JSON</button>
        <button id="bXlsx" class="btn btn-primary">Export Array to Excel (.xlsx)</button>
      </div>
    </div>
    <div class="preview-box"><pre id="out" class="out-code"></pre></div>''',
    '''import { buildXlsx, downloadFile, parseJsonToTable } from "./tool-bundle.js";
    const el = document.getElementById("inJson"), out = document.getElementById("out"), st = document.getElementById("status");
    function run(indent = 2) {
      try {
        const obj = JSON.parse(el.value);
        out.textContent = JSON.stringify(obj, null, indent);
        st.className = "status"; st.textContent = `Valid JSON (${out.textContent.length} chars, 100% local)`;
      } catch (e) { st.className = "status err"; st.textContent = "JSON Syntax Error: " + e.message; out.textContent = ""; }
    }
    document.getElementById("bFmt").onclick = () => run(2);
    document.getElementById("bMin").onclick = () => run(0);
    document.getElementById("bCopy").onclick = async () => { await navigator.clipboard.writeText(out.textContent); st.textContent = "Copied formatted JSON!"; };
    document.getElementById("bXlsx").onclick = () => {
      try { const d = parseJsonToTable(el.value); downloadFile(buildXlsx(d.headers, d.rows, "JSON_Data"), "json_export.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"); }
      catch (e) { st.className = "status err"; st.textContent = e.message; }
    };
    el.oninput = () => run(2); run(2);''',
    "Validates JSON strictly inside your browser without uploading API tokens, customer PII, or production payloads to any cloud server."
)
NEW_SLUGS.append("json-formatter-validator.html")

# 18. CSV Merger & Deduplicator
render_page(
    "csv-splitter-merger.html",
    "Free Online CSV Merger & Duplicate Remover to Excel (.xlsx) — TableSnap",
    "Online CSV Merger & Duplicate Remover (Export .xlsx)",
    "Merge two CSV files or spreadsheet lists, automatically align matching headers, remove duplicate rows, and download a single clean Excel (.xlsx) or UTF-8 CSV.",
    '''<div class="two-col">
      <div class="field"><label>CSV List A</label><textarea id="csvA">email,name,plan
alice@acme.io,Alice Chen,Pro
bob@kestrel.dev,Bob Patel,Free
carol@north.ai,Carol Li,Pro</textarea></div>
      <div class="field"><label>CSV List B</label><textarea id="csvB">email,name,plan
bob@kestrel.dev,Bob Patel,Free
dave@helix.co,Dave Kim,Studio
eve@stratos.io,Eve Park,Pro</textarea></div>
    </div>
    <div class="controls">
      <div class="opts"><label><input type="checkbox" id="oDedupe" checked /> Remove exact duplicate rows</label></div>
      <div class="btns">
        <button id="bCsv" class="btn btn-sec">Download Merged CSV</button>
        <button id="bXlsx" class="btn btn-primary">Download Merged Excel (.xlsx)</button>
      </div>
    </div>
    <div id="status" class="status"></div>
    <div id="preview" class="preview-box"></div>''',
    '''import { buildXlsx, cleanTable, downloadFile, parseCSV, toCSV } from "./tool-bundle.js";
    function merge() {
      const a = parseCSV(document.getElementById("csvA").value);
      const b = parseCSV(document.getElementById("csvB").value);
      const headers = Array.from(new Set([...a.headers, ...b.headers]));
      const mapRows = (src) => src.rows.map(r => headers.map(h => { const idx = src.headers.indexOf(h); return idx >= 0 ? (r[idx] ?? "") : ""; }));
      const combined = [...mapRows(a), ...mapRows(b)];
      return cleanTable(headers, combined, { trim: true, dropEmpty: true, dedupe: document.getElementById("oDedupe").checked });
    }
    function render() {
      const d = merge(), box = document.getElementById("preview"); box.replaceChildren();
      const tbl = document.createElement("table"), thd = document.createElement("thead"), hr = document.createElement("tr");
      d.headers.forEach(h => { const th = document.createElement("th"); th.textContent = h; hr.appendChild(th); });
      thd.appendChild(hr); tbl.appendChild(thd);
      const tb = document.createElement("tbody");
      d.rows.slice(0, 100).forEach(r => { const tr = document.createElement("tr"); r.forEach(c => { const td = document.createElement("td"); td.textContent = c; tr.appendChild(td); }); tb.appendChild(tr); });
      tbl.appendChild(tb); box.appendChild(tbl);
      document.getElementById("status").textContent = `Merged cleanly: ${d.rows.length} rows × ${d.headers.length} columns`;
    }
    ["csvA","csvB","oDedupe"].forEach(id => { const el = document.getElementById(id); el.oninput = render; el.onchange = render; });
    document.getElementById("bCsv").onclick = () => { const d = merge(); downloadFile(toCSV(d.headers, d.rows), "merged_clean.csv", "text/csv;charset=utf-8"); };
    document.getElementById("bXlsx").onclick = () => { const d = merge(); downloadFile(buildXlsx(d.headers, d.rows, "Merged"), "merged_clean.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"); };
    render();''',
    "Combines CSV lists by matching column names (even if columns are in a different order), deduplicates rows, and exports Excel-safe UTF-8 BOM CSV or .xlsx locally."
)
NEW_SLUGS.append("csv-splitter-merger.html")

# 19. Base64 Encoder / Decoder
render_page(
    "base64-encoder-decoder.html",
    "Free Base64 Encoder & Decoder Online (UTF-8 Safe, Local) — TableSnap",
    "UTF-8 Safe Base64 Encoder & Decoder",
    "Encode or decode UTF-8 text, JSON, API auth headers, and Unicode strings to Base64 or Base64URL instantly — 100% offline in your browser.",
    '''<textarea id="inTxt">{"product":"TableSnap Studio","price":29.99,"currency":"USD"}</textarea>
    <div class="controls">
      <div id="status" class="status">Ready</div>
      <div class="btns">
        <button id="bEnc" class="btn btn-primary">Encode → Base64</button>
        <button id="bDec" class="btn btn-sec">Decode Base64 → Text</button>
        <button id="bCopy" class="btn btn-sec">Copy Output</button>
      </div>
    </div>
    <div class="preview-box"><pre id="out" class="out-code"></pre></div>''',
    '''const inp = document.getElementById("inTxt"), out = document.getElementById("out"), st = document.getElementById("status");
    const enc = () => { try { const bytes = new TextEncoder().encode(inp.value); let bin = ""; bytes.forEach(b => bin += String.fromCharCode(b)); out.textContent = btoa(bin); st.className = "status"; st.textContent = "Encoded UTF-8 → Base64"; } catch (e) { st.className = "status err"; st.textContent = e.message; } };
    const dec = () => { try { const bin = atob(inp.value.trim().replace(/-/g, "+").replace(/_/g, "/")); const bytes = Uint8Array.from(bin, c => c.charCodeAt(0)); out.textContent = new TextDecoder().decode(bytes); st.className = "status"; st.textContent = "Decoded Base64 → UTF-8"; } catch (e) { st.className = "status err"; st.textContent = "Invalid Base64: " + e.message; } };
    document.getElementById("bEnc").onclick = enc; document.getElementById("bDec").onclick = dec;
    document.getElementById("bCopy").onclick = async () => { await navigator.clipboard.writeText(out.textContent); st.textContent = "Copied!"; };
    enc();''',
    "Uses browser-native TextEncoder/TextDecoder so Chinese, Japanese, emoji, and accented UTF-8 characters encode and decode without corruption."
)
NEW_SLUGS.append("base64-encoder-decoder.html")

# 20. Local JWT Decoder & Expiry Inspector
render_page(
    "jwt-decoder-inspector.html",
    "Free Local JWT Decoder & Expiration Inspector (Zero Upload) — TableSnap",
    "100% Local JWT Token Decoder & Claim Inspector",
    "Inspect JSON Web Token (JWT) headers, payload claims, and human-readable iat/exp expiration timestamps securely inside your browser — never sends tokens to any server.",
    '''<textarea id="inJwt" style="min-height:95px;">eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ1c3JfMTAxIiwibmFtZSI6IkFsaWNlIENoZW4iLCJwbGFuIjoic3R1ZGlvX3BybyIsImlhdCI6MTc5NjM0MDAwMCwiZXhwIjoxOTI3ODc2MDAwfQ.signature_placeholder</textarea>
    <div id="status" class="status"></div>
    <div class="two-col">
      <div class="preview-box"><pre id="outH" class="out-code"></pre></div>
      <div class="preview-box"><pre id="outP" class="out-code"></pre></div>
    </div>''',
    '''function b64Url(s) {
      const p = s.replace(/-/g, "+").replace(/_/g, "/");
      const bin = atob(p + "=".repeat((4 - (p.length % 4)) % 4));
      return new TextDecoder().decode(Uint8Array.from(bin, c => c.charCodeAt(0)));
    }
    function run() {
      const st = document.getElementById("status");
      try {
        const parts = document.getElementById("inJwt").value.trim().split(".");
        if (parts.length < 2) throw new Error("JWT must have header.payload.signature parts.");
        const h = JSON.parse(b64Url(parts[0])), p = JSON.parse(b64Url(parts[1]));
        document.getElementById("outH").textContent = "// HEADER\\n" + JSON.stringify(h, null, 2);
        document.getElementById("outP").textContent = "// PAYLOAD\\n" + JSON.stringify(p, null, 2);
        let expMsg = "";
        if (p.exp) { const dt = new Date(p.exp * 1000); expMsg = ` · Expires: ${dt.toISOString()} (${dt.getTime() > Date.now() ? "ACTIVE" : "EXPIRED"})`; }
        st.className = "status"; st.textContent = `Decoded locally (alg=${h.alg || "unknown"})${expMsg}`;
      } catch (e) { st.className = "status err"; st.textContent = e.message; }
    }
    document.getElementById("inJwt").oninput = run; run();''',
    "Never paste production authentication tokens into server-backed websites. This inspector decodes Base64URL strictly in client-side memory with zero network calls."
)
NEW_SLUGS.append("jwt-decoder-inspector.html")

# 21. URL Query Parameter Parser to Table / Excel
render_page(
    "url-encoder-query-parser.html",
    "Free URL Query String Parser to Excel (.xlsx) & URL Encoder — TableSnap",
    "URL Query String Parser to Table / Excel & Encoder",
    "Paste one or dozens of URLs (analytics links, ad URLs, webhooks) to parse every query parameter into a clean comparison table and export directly to Excel (.xlsx).",
    '''<textarea id="inUrls">https://tablesnappro.xyz/?utm_source=reddit&utm_medium=social&utm_campaign=launch_2026
https://tablesnappro.xyz/siteaudit.html?utm_source=twitter&utm_medium=thread&utm_campaign=seo_audit
https://tablesnappro.xyz/sheetsnap.html?utm_source=github&utm_medium=readme&utm_campaign=vsx_launch</textarea>
    <div class="controls">
      <div id="status" class="status"></div>
      <div class="btns">
        <button id="bCsv" class="btn btn-sec">Download CSV</button>
        <button id="bXlsx" class="btn btn-primary">Download Excel (.xlsx)</button>
      </div>
    </div>
    <div id="preview" class="preview-box"></div>''',
    '''import { buildXlsx, downloadFile, toCSV } from "./tool-bundle.js";
    function parseUrls() {
      const lines = document.getElementById("inUrls").value.split(/\\r?\\n/).map(s => s.trim()).filter(Boolean);
      const keys = new Set(["host", "pathname"]);
      const objs = [];
      for (const l of lines) {
        try {
          const u = new URL(l);
          const o = { host: u.host, pathname: u.pathname };
          for (const [k, v] of u.searchParams.entries()) { keys.add(k); o[k] = v; }
          objs.push(o);
        } catch {}
      }
      const headers = Array.from(keys);
      return { headers, rows: objs.map(o => headers.map(h => o[h] ?? "")) };
    }
    function render() {
      const d = parseUrls(), box = document.getElementById("preview"); box.replaceChildren();
      const tbl = document.createElement("table"), thd = document.createElement("thead"), hr = document.createElement("tr");
      d.headers.forEach(h => { const th = document.createElement("th"); th.textContent = h; hr.appendChild(th); });
      thd.appendChild(hr); tbl.appendChild(thd);
      const tb = document.createElement("tbody");
      d.rows.forEach(r => { const tr = document.createElement("tr"); r.forEach(c => { const td = document.createElement("td"); td.textContent = c; tr.appendChild(td); }); tb.appendChild(tr); });
      tbl.appendChild(tb); box.appendChild(tbl);
      document.getElementById("status").textContent = `Parsed ${d.rows.length} URLs across ${d.headers.length} columns`;
    }
    document.getElementById("inUrls").oninput = render;
    document.getElementById("bCsv").onclick = () => { const d = parseUrls(); downloadFile(toCSV(d.headers, d.rows), "url_params.csv", "text/csv;charset=utf-8"); };
    document.getElementById("bXlsx").onclick = () => { const d = parseUrls(); downloadFile(buildXlsx(d.headers, d.rows, "URL_Params"), "url_params.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"); };
    render();''',
    "Great for marketing analysts and developers auditing bulk UTM tags, redirect parameters, or affiliate URLs in Excel."
)
NEW_SLUGS.append("url-encoder-query-parser.html")

# 22. Cron Expression Generator & Explainer
render_page(
    "cron-expression-parser.html",
    "Free Cron Expression Generator & Schedule Explainer — TableSnap",
    "Cron Expression Generator & Human-Readable Explainer",
    "Build and decode standard 5-field UNIX/Linux/GitHub Actions cron schedules with instant human-readable breakdown and common one-click presets.",
    '''<div class="two-col">
      <div class="field"><label>5-Field Cron Expression (min hour dom mon dow)</label><input type="text" id="inCron" value="0 */2 * * *" /></div>
      <div class="field"><label>Quick Preset</label><select id="preset">
        <option value="0 */2 * * *">Every 2 hours (0 */2 * * *)</option>
        <option value="*/15 * * * *">Every 15 minutes (*/15 * * * *)</option>
        <option value="0 9 * * 1-5">Weekdays at 09:00 (0 9 * * 1-5)</option>
        <option value="0 0 * * *">Daily at midnight (0 0 * * *)</option>
        <option value="0 0 * * 0">Weekly Sunday midnight (0 0 * * 0)</option>
        <option value="0 0 1 * *">Monthly on 1st (0 0 1 * *)</option>
      </select></div>
    </div>
    <div id="status" class="status"></div>
    <div class="preview-box"><pre id="out" class="out-code"></pre></div>''',
    '''const names = ["Minute (0-59)", "Hour (0-23)", "Day of Month (1-31)", "Month (1-12)", "Day of Week (0-6, Sun=0)"];
    function descPart(val, unit) {
      if (val === "*") return `every ${unit}`;
      if (val.startsWith("*/")) return `every ${val.slice(2)} ${unit}s`;
      if (val.includes("-")) return `${unit}s ${val}`;
      if (val.includes(",")) return `${unit}s ${val}`;
      return `at ${unit} ${val}`;
    }
    function run() {
      const raw = document.getElementById("inCron").value.trim();
      const p = raw.split(/\\s+/);
      const st = document.getElementById("status"), out = document.getElementById("out");
      if (p.length !== 5) { st.className = "status err"; st.textContent = "Expected exactly 5 space-separated fields."; out.textContent = ""; return; }
      st.className = "status"; st.textContent = `Valid 5-field cron: runs ${descPart(p[0], "minute")}, ${descPart(p[1], "hour")}, ${descPart(p[2], "day")}, ${descPart(p[3], "month")}, ${descPart(p[4], "weekday")}`;
      out.textContent = p.map((v, i) => `${names[i].padEnd(28)}: ${v}  (${descPart(v, names[i].split(" ")[0].toLowerCase())})`).join("\\n");
    }
    document.getElementById("inCron").oninput = run;
    document.getElementById("preset").onchange = e => { document.getElementById("inCron").value = e.target.value; run(); };
    run();''',
    "Compatible with Linux crontab, GitHub Actions schedule triggers, Cloudflare Workers Cron Triggers, and Kubernetes CronJobs."
)
NEW_SLUGS.append("cron-expression-parser.html")

# 23. Regex Tester & Match-to-Excel Extractor
render_page(
    "regex-tester-extractor.html",
    "Free Regex Tester & Match-to-Excel (.xlsx) / CSV Extractor — TableSnap",
    "Regex Tester & Structured Match-to-Excel Extractor",
    "Test JavaScript regular expressions live, preview capture groups in a clean table, and export every extracted email, SKU, price, or log match directly to Excel (.xlsx).",
    '''<div class="two-col">
      <div class="field"><label>Regular Expression Pattern</label><input type="text" id="rxPat" value="([\\w.-]+@[\\w.-]+\\.\\w+)\\s*-\\s*\\$([0-9,.]+)" /></div>
      <div class="field"><label>Flags</label><input type="text" id="rxFlags" value="gm" /></div>
    </div>
    <div class="field"><label>Source Text / Logs</label><textarea id="rxTxt">Order #101: alice@acme.io - $149.00
Order #102: bob.patel@kestrel.dev - $1,250.50
Order #103: carol@northstar.ai - $29.99</textarea></div>
    <div class="controls">
      <div id="status" class="status"></div>
      <div class="btns">
        <button id="bCsv" class="btn btn-sec">Export Matches CSV</button>
        <button id="bXlsx" class="btn btn-primary">Export Matches to Excel (.xlsx)</button>
      </div>
    </div>
    <div id="preview" class="preview-box"></div>''',
    '''import { buildXlsx, downloadFile, toCSV } from "./tool-bundle.js";
    function extract() {
      const pat = document.getElementById("rxPat").value;
      let flags = document.getElementById("rxFlags").value.replace(/[^gimsuy]/g, "");
      if (!flags.includes("g")) flags += "g";
      const re = new RegExp(pat, flags);
      const matches = Array.from(document.getElementById("rxTxt").value.matchAll(re));
      const maxG = matches.reduce((m, x) => Math.max(m, x.length), 1);
      const headers = ["full_match", ...Array.from({ length: maxG - 1 }, (_, i) => `group_${i + 1}`)];
      const rows = matches.map(m => headers.map((_, i) => m[i] ?? ""));
      return { headers, rows };
    }
    function render() {
      const st = document.getElementById("status"), box = document.getElementById("preview"); box.replaceChildren();
      try {
        const d = extract();
        st.className = "status"; st.textContent = `Found ${d.rows.length} matches (${d.headers.length - 1} capture groups)`;
        const tbl = document.createElement("table"), thd = document.createElement("thead"), hr = document.createElement("tr");
        d.headers.forEach(h => { const th = document.createElement("th"); th.textContent = h; hr.appendChild(th); });
        thd.appendChild(hr); tbl.appendChild(thd);
        const tb = document.createElement("tbody");
        d.rows.slice(0, 100).forEach(r => { const tr = document.createElement("tr"); r.forEach(c => { const td = document.createElement("td"); td.textContent = c; tr.appendChild(td); }); tb.appendChild(tr); });
        tbl.appendChild(tb); box.appendChild(tbl);
      } catch (e) { st.className = "status err"; st.textContent = "Regex Error: " + e.message; }
    }
    ["rxPat","rxFlags","rxTxt"].forEach(id => document.getElementById(id).oninput = render);
    document.getElementById("bCsv").onclick = () => { const d = extract(); downloadFile(toCSV(d.headers, d.rows), "regex_matches.csv", "text/csv;charset=utf-8"); };
    document.getElementById("bXlsx").onclick = () => { const d = extract(); downloadFile(buildXlsx(d.headers, d.rows, "Matches"), "regex_matches.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"); };
    render();''',
    "Extract emails, invoice IDs, server log timestamps, or prices from messy text dumps directly into structured Excel columns without writing Python scripts."
)
NEW_SLUGS.append("regex-tester-extractor.html")

# 24. HTTP Security Headers & CSP Builder (SEO/Audit cluster)
render_page(
    "http-header-security-checker.html",
    "Free HTTP Security Headers & CSP Policy Generator — TableSnap",
    "HTTP Security Headers & Content-Security-Policy Generator",
    "Generate production-ready security headers (HSTS, CSP, X-Frame-Options, Referrer-Policy, Permissions-Policy) for Nginx, Cloudflare Workers, Vercel, and Netlify.",
    '''<div class="two-col">
      <div class="field"><label>Allowed Script Origins (space-separated)</label><input type="text" id="hScr" value="'self' https://www.googletagmanager.com" /></div>
      <div class="field"><label>Output Format</label><select id="hFmt">
        <option value="headers">Cloudflare Pages / Netlify (_headers)</option>
        <option value="nginx">Nginx (add_header)</option>
        <option value="vercel">Vercel (vercel.json)</option>
      </select></div>
    </div>
    <div class="controls">
      <div class="opts">
        <label><input type="checkbox" id="oHsts" checked /> Strict-Transport-Security (HSTS)</label>
        <label><input type="checkbox" id="oFrame" checked /> X-Frame-Options: DENY</label>
        <label><input type="checkbox" id="oNosniff" checked /> X-Content-Type-Options: nosniff</label>
      </div>
      <div class="btns"><button id="bCopy" class="btn btn-indigo">Copy Security Config</button></div>
    </div>
    <div id="status" class="status">Ready to paste into your server or CDN config</div>
    <div class="preview-box"><pre id="out" class="out-code"></pre></div>''',
    '''function build() {
      const scr = document.getElementById("hScr").value.trim() || "'self'";
      const fmt = document.getElementById("hFmt").value;
      const hdrs = [
        ["Content-Security-Policy", `default-src 'self'; script-src ${scr}; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; frame-ancestors 'none';`],
        ["Referrer-Policy", "strict-origin-when-cross-origin"],
        ["Permissions-Policy", "camera=(), microphone=(), geolocation=()"]
      ];
      if (document.getElementById("oHsts").checked) hdrs.unshift(["Strict-Transport-Security", "max-age=63072000; includeSubDomains; preload"]);
      if (document.getElementById("oFrame").checked) hdrs.push(["X-Frame-Options", "DENY"]);
      if (document.getElementById("oNosniff").checked) hdrs.push(["X-Content-Type-Options", "nosniff"]);

      let text = "";
      if (fmt === "headers") text = "/*\\n" + hdrs.map(([k, v]) => `  ${k}: ${v}`).join("\\n");
      else if (fmt === "nginx") text = hdrs.map(([k, v]) => `add_header ${k} "${v}" always;`).join("\\n");
      else text = JSON.stringify({ headers: [{ source: "/(.*)", headers: hdrs.map(([key, value]) => ({ key, value })) }] }, null, 2);
      document.getElementById("out").textContent = text;
    }
    ["hScr","hFmt","oHsts","oFrame","oNosniff"].forEach(id => { const el = document.getElementById(id); el.oninput = build; el.onchange = build; });
    document.getElementById("bCopy").onclick = async () => { await navigator.clipboard.writeText(document.getElementById("out").textContent); document.getElementById("status").textContent = "Copied security headers config!"; };
    build();''',
    "Strong security headers protect visitors from clickjacking and XSS while improving Lighthouse & technical site audit scores.",
    theme="seo"
)
NEW_SLUGS.append("http-header-security-checker.html")

# 25. XML Sitemap Generator from URL List (SEO cluster)
render_page(
    "sitemap-xml-generator.html",
    "Free XML Sitemap Generator from URL List (Google & Bing Ready) — TableSnap",
    "XML Sitemap Generator from URL List",
    "Paste your site URLs to instantly generate a valid sitemaps.org XML sitemap ready for Google Search Console, Bing Webmaster Tools, and IndexNow.",
    '''<div class="field"><label>Page URLs (one full https:// URL per line)</label><textarea id="inU">https://tablesnappro.xyz/
https://tablesnappro.xyz/siteaudit.html
https://tablesnappro.xyz/sheetsnap.html
https://tablesnappro.xyz/tools/html-table-to-excel.html</textarea></div>
    <div class="controls">
      <div id="status" class="status"></div>
      <div class="btns">
        <button id="bCopy" class="btn btn-sec">Copy XML</button>
        <button id="bDl" class="btn btn-indigo">Download sitemap.xml</button>
      </div>
    </div>
    <div class="preview-box"><pre id="out" class="out-code"></pre></div>''',
    '''import { downloadFile } from "./tool-bundle.js";
    const esc = s => s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
    function build() {
      const today = new Date().toISOString().slice(0, 10);
      const urls = Array.from(new Set(document.getElementById("inU").value.split(/\\r?\\n/).map(s => s.trim()).filter(s => /^https?:\\/\\//i.test(s))));
      const xml = '<?xml version="1.0" encoding="UTF-8"?>\\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\\n' +
        urls.map(u => `  <url><loc>${esc(u)}</loc><lastmod>${today}</lastmod></url>`).join("\\n") + '\\n</urlset>\\n';
      document.getElementById("out").textContent = xml;
      document.getElementById("status").textContent = `Generated valid sitemap.xml with ${urls.length} unique URLs`;
    }
    document.getElementById("inU").oninput = build;
    document.getElementById("bCopy").onclick = async () => { await navigator.clipboard.writeText(document.getElementById("out").textContent); document.getElementById("status").textContent = "Copied sitemap.xml!"; };
    document.getElementById("bDl").onclick = () => downloadFile(document.getElementById("out").textContent, "sitemap.xml", "application/xml;charset=utf-8");
    build();''',
    "Deduplicates URLs automatically, escapes XML ampersands, and stamps today's ISO lastmod date for fast Google Search Console discovery.",
    theme="seo"
)
NEW_SLUGS.append("sitemap-xml-generator.html")

# 26. CSV & Line List Diff Checker + Excel Export
render_page(
    "diff-checker-csv-text.html",
    "Free CSV & List Diff Checker Online (Export Changes to Excel) — TableSnap",
    "CSV & Line List Diff Checker (Export Added/Removed to Excel)",
    "Compare two CSV lists, SKU inventories, or email exports locally to find added, removed, and unchanged items — then export the diff report straight to Excel (.xlsx).",
    '''<div class="two-col">
      <div class="field"><label>Old List / Yesterday's Export</label><textarea id="oldL">SKU-101,TableSnap Pro,14.99
SKU-102,Legacy Widget,9.99
SKU-103,SiteAudit Snap,19.99</textarea></div>
      <div class="field"><label>New List / Today's Export</label><textarea id="newL">SKU-101,TableSnap Pro,14.99
SKU-103,SiteAudit Snap,19.99
SKU-104,SheetSnap VSX,29.99</textarea></div>
    </div>
    <div class="controls">
      <div id="status" class="status"></div>
      <div class="btns">
        <button id="bCsv" class="btn btn-sec">Export Diff CSV</button>
        <button id="bXlsx" class="btn btn-primary">Export Diff Excel (.xlsx)</button>
      </div>
    </div>
    <div id="preview" class="preview-box"></div>''',
    '''import { buildXlsx, downloadFile, toCSV } from "./tool-bundle.js";
    function diff() {
      const a = new Set(document.getElementById("oldL").value.split(/\\r?\\n/).map(s => s.trim()).filter(Boolean));
      const b = new Set(document.getElementById("newL").value.split(/\\r?\\n/).map(s => s.trim()).filter(Boolean));
      const rows = [];
      for (const x of b) if (!a.has(x)) rows.push(["ADDED", x]);
      for (const x of a) if (!b.has(x)) rows.push(["REMOVED", x]);
      for (const x of b) if (a.has(x)) rows.push(["UNCHANGED", x]);
      return { headers: ["change_type", "row_value"], rows };
    }
    function render() {
      const d = diff(), box = document.getElementById("preview"); box.replaceChildren();
      const added = d.rows.filter(r => r[0] === "ADDED").length;
      const rem = d.rows.filter(r => r[0] === "REMOVED").length;
      const same = d.rows.filter(r => r[0] === "UNCHANGED").length;
      document.getElementById("status").textContent = `Added: ${added} · Removed: ${rem} · Unchanged: ${same}`;
      const tbl = document.createElement("table"), thd = document.createElement("thead"), hr = document.createElement("tr");
      d.headers.forEach(h => { const th = document.createElement("th"); th.textContent = h; hr.appendChild(th); });
      thd.appendChild(hr); tbl.appendChild(thd);
      const tb = document.createElement("tbody");
      d.rows.forEach(r => { const tr = document.createElement("tr"); r.forEach(c => { const td = document.createElement("td"); td.textContent = c; tr.appendChild(td); }); tb.appendChild(tr); });
      tbl.appendChild(tb); box.appendChild(tbl);
    }
    ["oldL","newL"].forEach(id => document.getElementById(id).oninput = render);
    document.getElementById("bCsv").onclick = () => { const d = diff(); downloadFile(toCSV(d.headers, d.rows), "list_diff.csv", "text/csv;charset=utf-8"); };
    document.getElementById("bXlsx").onclick = () => { const d = diff(); downloadFile(buildXlsx(d.headers, d.rows, "Diff_Report"), "list_diff.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"); };
    render();''',
    "Instantly spot newly added leads, removed products, or changed rows across two CSV exports without complex Excel VLOOKUP formulas."
)
NEW_SLUGS.append("diff-checker-csv-text.html")

# Rebuild complete sitemap.xml covering all 30 URLs!
existing_tools = sorted([f for f in os.listdir(TOOLS_DIR) if f.endswith(".html")])
urls = [
    "https://tablesnappro.xyz/",
    "https://tablesnappro.xyz/siteaudit.html",
    "https://tablesnappro.xyz/sheetsnap.html",
    "https://tablesnappro.xyz/envguard.html",
    "https://tablesnappro.xyz/tokenmeter.html",
    "https://tablesnappro.xyz/privacy.html",
] + [f"https://tablesnappro.xyz/tools/{slug}" for slug in existing_tools]

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sitemap += f"  <url><loc>{u}</loc><lastmod>2026-12-04</lastmod></url>\n"
sitemap += "</urlset>\n"

with open(os.path.join(DOCS, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap)

print(f"Generated {len(NEW_SLUGS)} new power tools! Total tools={len(existing_tools)}, Total sitemap URLs={len(urls)}")
