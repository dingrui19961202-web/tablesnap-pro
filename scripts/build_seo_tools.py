#!/usr/bin/env python3
"""Generate 4 live zero-backend SEO Web Tools + sitemap.xml + robots.txt for tablesnappro.xyz."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
TOOLS_DIR = os.path.join(DOCS, "tools")
os.makedirs(TOOLS_DIR, exist_ok=True)

CREEM_URL = "https://www.creem.io/product/prod_bLa2hxUdL751ZTT4IKqsG"
AMO_URL = "https://addons.mozilla.org/en-US/firefox/addon/tablesnap-pro-excel/"

BASE_CSS = """
:root { --bg:#070d19; --card:#0f172a; --panel:#111827; --border:#1e293b; --text:#f1f5f9; --muted:#94a3b8; --accent:#14b8a6; }
* { box-sizing:border-box; margin:0; padding:0; }
body { background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif; line-height:1.6; }
.wrap { max-width:980px; margin:0 auto; padding:0 20px; }
nav { display:flex; justify-content:space-between; align-items:center; padding:18px 0; border-bottom:1px solid var(--border); flex-wrap:wrap; gap:12px; }
.brand { font-weight:800; font-size:18px; color:#f8fafc; text-decoration:none; display:flex; align-items:center; gap:8px; }
.dot { width:12px; height:12px; border-radius:3px; background:linear-gradient(135deg,#14b8a6,#38bdf8); display:inline-block; }
nav .links a { color:var(--muted); text-decoration:none; margin-left:18px; font-size:13.5px; font-weight:500; }
nav .links a:hover { color:#fff; }
.head { padding:38px 0 22px; }
.pill { display:inline-block; font-size:11px; font-weight:700; color:#2dd4bf; background:rgba(20,184,166,.12); border:1px solid rgba(20,184,166,.35); padding:3px 10px; border-radius:999px; margin-bottom:12px; }
h1 { font-size:32px; line-height:1.2; margin-bottom:10px; }
.lead { color:var(--muted); font-size:15.5px; max-width:720px; }
.workspace { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:20px; margin:18px 0 26px; }
textarea { width:100%; min-height:190px; background:#060a14; color:#e2e8f0; border:1px solid var(--border); border-radius:10px; padding:14px; font-family:ui-monospace,SFMono-Regular,Consolas,monospace; font-size:13px; resize:vertical; }
.controls { display:flex; flex-wrap:wrap; gap:12px; align-items:center; justify-content:space-between; margin:14px 0; }
.opts { display:flex; flex-wrap:wrap; gap:14px; font-size:13px; color:#cbd5e1; }
.opts label { display:inline-flex; align-items:center; gap:5px; cursor:pointer; }
.opts input { accent-color:var(--accent); }
.btns { display:flex; flex-wrap:wrap; gap:8px; }
.btn { border:1px solid transparent; border-radius:8px; padding:9px 15px; font-size:13.5px; font-weight:700; cursor:pointer; text-decoration:none; display:inline-flex; align-items:center; gap:6px; }
.btn-primary { background:var(--accent); color:#042f2e; }
.btn-primary:hover { background:#0d9488; color:#fff; }
.btn-sec { background:#1e293b; color:#f1f5f9; border-color:#334155; }
.btn-sec:hover { border-color:var(--accent); }
.status { font-size:13px; color:#2dd4bf; margin:8px 0; min-height:20px; }
.status.err { color:#f87171; }
.preview-box { max-height:260px; overflow:auto; border:1px solid var(--border); border-radius:10px; background:#060a14; margin-top:12px; }
table { width:100%; border-collapse:collapse; font-size:12.5px; }
th, td { border:1px solid #1e293b; padding:7px 10px; text-align:left; white-space:nowrap; }
th { background:#0f172a; color:#2dd4bf; position:sticky; top:0; }
pre.out-md { padding:14px; font-family:ui-monospace,Consolas,monospace; font-size:12.5px; color:#e2e8f0; white-space:pre; overflow:auto; }
.upsell { background:linear-gradient(135deg,rgba(20,184,166,.12),rgba(15,23,42,.95)); border:1px solid rgba(20,184,166,.4); border-radius:14px; padding:22px; margin:24px 0 40px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px; }
.upsell h3 { font-size:18px; margin-bottom:4px; }
.upsell p { color:var(--muted); font-size:14px; max-width:560px; }
.faq { margin:10px 0 48px; }
.faq h2 { font-size:20px; margin-bottom:12px; }
.faq p { color:var(--muted); font-size:14px; margin-bottom:14px; }
footer { border-top:1px solid var(--border); padding:24px 0; color:var(--muted); font-size:13px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px; }
footer a { color:var(--muted); text-decoration:none; }
"""

TOOLS = [
    {
        "slug": "html-table-to-excel.html",
        "title": "Free HTML Table to Excel (.xlsx) Converter Online — TableSnap",
        "h1": "HTML Table to Excel (.xlsx) & CSV Converter",
        "desc": "Paste any HTML table snippet or upload an .html file to instantly convert it into a clean, styled Microsoft Excel (.xlsx) workbook or UTF-8 CSV — 100% locally in your browser.",
        "placeholder": "<table>\n  <tr><th>Product</th><th>Price</th><th>Stock</th></tr>\n  <tr><td>TableSnap Pro</td><td>$14.99</td><td>Unlimited</td></tr>\n  <tr><td>SiteAudit Snap</td><td>$19.99</td><td>Unlimited</td></tr>\n</table>",
        "sample": "<table>\n  <thead><tr><th>Company</th><th>Plan</th><th>Price</th><th>Status</th></tr></thead>\n  <tbody>\n    <tr><td>Acme Cloud</td><td>Pro</td><td>$1,299.00</td><td>Active</td></tr>\n    <tr><td>Northstar AI</td><td>Enterprise</td><td>$4,500.00</td><td>Active</td></tr>\n    <tr><td>Northstar AI</td><td>Enterprise</td><td>$4,500.00</td><td>Active</td></tr>\n    <tr><td></td><td></td><td></td><td></td></tr>\n    <tr><td>Veridian Ops</td><td>Starter</td><td>$299.50</td><td>Trial</td></tr>\n  </tbody>\n</table>",
        "mode": "html",
        "faq": "Paste raw HTML containing a &lt;table&gt; tag. TableSnap cleans whitespace, strips currency symbols into numeric Excel cells, removes duplicates, and builds a native OOXML .xlsx file directly in your browser without uploading your data to any server."
    },
    {
        "slug": "json-to-excel.html",
        "title": "Free JSON to Excel (.xlsx) & CSV Converter Online — TableSnap",
        "h1": "JSON to Excel (.xlsx) & CSV Converter (Auto-Flatten Nested JSON)",
        "desc": "Convert JSON arrays or nested API responses into clean Microsoft Excel (.xlsx) spreadsheets, UTF-8 CSV, or Markdown tables instantly. 100% private client-side processing.",
        "placeholder": '[{"name":"Alice","role":"Engineer","salary":"$120,000"}]',
        "sample": '[\n  {"id": 101, "customer": {"name": "Alice Chen", "country": "US"}, "amount": "$1,250.00", "tags": ["pro", "annual"]},\n  {"id": 102, "customer": {"name": "Liam Patel", "country": "UK"}, "amount": "$890.50", "tags": ["starter"]},\n  {"id": 103, "customer": {"name": "Kenji Sato", "country": "JP"}, "amount": "$2,400.00", "tags": ["pro", "team"]}\n]',
        "mode": "json",
        "faq": "Nested JSON objects are automatically flattened into dot-notation columns (e.g., customer.name, customer.country), arrays are cleanly joined, and numbers are stored as real Excel numeric cells."
    },
    {
        "slug": "csv-to-markdown.html",
        "title": "Free CSV & Excel to Markdown Table Converter — TableSnap",
        "h1": "CSV / Excel Paste to Markdown Table Converter",
        "desc": "Paste cells directly from Excel, Google Sheets, or any CSV file and convert them into a clean GitHub-Flavored Markdown table in one click. Escapes pipe characters automatically.",
        "placeholder": "Name,Price,Status\nTableSnap Pro,$14.99,Active",
        "sample": "Feature,Free Tier,TableSnap Pro ($14.99)\nHTML Table Extraction,Up to 50 rows,Unlimited rows\nModern Div Card Lists,Preview only,Full extraction\nMulti-Page Stitch Buffer,No,Yes\nNative Excel (.xlsx) Export,No,Yes (styled + frozen header)\nData Privacy,100% Local,100% Local",
        "mode": "markdown",
        "faq": "Works with both comma-separated CSV and tab-separated text copied straight from Microsoft Excel or Google Sheets. Automatically escapes literal | characters so your GitHub README or Notion doc never breaks."
    },
    {
        "slug": "clean-csv-online.html",
        "title": "Free Online CSV Cleaner, Deduplicator & Excel Fixer — TableSnap",
        "h1": "Online CSV Cleaner, Deduplicator & UTF-8 Excel Fixer",
        "desc": "Fix messy CSV files in one click: remove duplicate rows, drop blank lines, trim spaces, strip currency symbols into pure numbers, and export UTF-8 BOM CSV or native Excel (.xlsx) with zero Chinese/Unicode garbling.",
        "placeholder": "Paste messy CSV data here...",
        "sample": "  Product  , Price , SKU , Region\n  Laptop Pro , \"$1,499.00\" , 00182 , US\n  Laptop Pro , \"$1,499.00\" , 00182 , US\n,,,\n  无线键盘  , \"¥399.00\" , 00419 , CN\n  Studio Monitor , \"€680.50\" , 00912 , EU",
        "mode": "csv",
        "faq": "Exports UTF-8 CSV with Byte Order Mark (BOM) so Microsoft Excel opens Chinese, Japanese, Korean, and European accents without garbled text — or download directly as a styled .xlsx workbook."
    }
]


def render_tool_page(t):
    schema = f'''<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebApplication",
  "name": "{t['h1']}",
  "url": "https://tablesnappro.xyz/tools/{t['slug']}",
  "applicationCategory": "UtilitiesApplication",
  "operatingSystem": "Any",
  "offers": {{ "@type": "Offer", "price": "0", "priceCurrency": "USD" }}
}}
</script>'''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{t['title']}</title>
  <meta name="description" content="{t['desc']}" />
  <link rel="canonical" href="https://tablesnappro.xyz/tools/{t['slug']}" />
  {schema}
  <style>{BASE_CSS}</style>
</head>
<body>
  <div class="wrap">
    <nav>
      <a class="brand" href="../index.html"><span class="dot"></span>TableSnap Studio</a>
      <div class="links">
        <a href="html-table-to-excel.html">HTML &rarr; Excel</a>
        <a href="json-to-excel.html">JSON &rarr; Excel</a>
        <a href="csv-to-markdown.html">CSV &rarr; Markdown</a>
        <a href="clean-csv-online.html">CSV Cleaner</a>
        <a href="../index.html#pricing" style="color:#2dd4bf;">Pro ($14.99)</a>
      </div>
    </nav>

    <section class="head">
      <div class="pill">100% CLIENT-SIDE · ZERO UPLOAD · INSTANT</div>
      <h1>{t['h1']}</h1>
      <p class="lead">{t['desc']}</p>
    </section>

    <section class="workspace">
      <textarea id="inputArea" placeholder="{t['placeholder'].replace('"', '&quot;')}"></textarea>
      <div class="controls">
        <div class="opts">
          <label><input type="checkbox" id="oTrim" checked /> Trim whitespace</label>
          <label><input type="checkbox" id="oEmpty" checked /> Drop empty rows</label>
          <label><input type="checkbox" id="oDedupe" checked /> Deduplicate</label>
          <label><input type="checkbox" id="oNums" checked /> Clean numbers ($/¥/€)</label>
        </div>
        <div class="btns">
          <button id="btnSample" class="btn btn-sec">Load Sample</button>
          <button id="btnCopyMd" class="btn btn-sec">Copy Markdown</button>
          <button id="btnCsv" class="btn btn-sec">Download CSV</button>
          <button id="btnXlsx" class="btn btn-primary">Download Excel (.xlsx)</button>
        </div>
      </div>
      <div id="status" class="status"></div>
      <div id="previewBox" class="preview-box"></div>
    </section>

    <section class="upsell">
      <div>
        <h3>Want 1-click capture directly on any webpage — no copy-paste?</h3>
        <p>TableSnap Pro automatically detects HTML tables &amp; modern repeating card lists, stitches multi-page results, and exports clean .xlsx right inside your browser.</p>
      </div>
      <div class="btns">
        <a class="btn btn-sec" href="{AMO_URL}" target="_blank" rel="noreferrer">Install Extension</a>
        <a class="btn btn-primary" href="{CREEM_URL}" target="_blank" rel="noreferrer">Get Pro ($14.99 Lifetime)</a>
      </div>
    </section>

    <section class="faq">
      <h2>How It Works &amp; Privacy</h2>
      <p>{t['faq']}</p>
    </section>

    <footer>
      <span>&copy; 2026 TableSnap Studio · tablesnappro.xyz</span>
      <div><a href="../index.html">Home</a> &nbsp;·&nbsp; <a href="../privacy.html">Privacy Policy</a></div>
    </footer>
  </div>

  <script type="module">
    import {{ buildXlsx, cleanTable, downloadFile, parseCSV, parseHtmlTable, parseJsonToTable, toCSV, toMarkdown }} from "./tool-bundle.js";
    const MODE = "{t['mode']}";
    const SAMPLE = {repr(t['sample'])};
    const input = document.getElementById("inputArea");
    const status = document.getElementById("status");
    const preview = document.getElementById("previewBox");

    function getParsed() {{
      const txt = input.value.trim();
      if (!txt) return null;
      const raw = MODE === "html" ? parseHtmlTable(txt) : MODE === "json" ? parseJsonToTable(txt) : parseCSV(txt);
      return cleanTable(raw.headers, raw.rows, {{
        trim: document.getElementById("oTrim").checked,
        dropEmpty: document.getElementById("oEmpty").checked,
        dedupe: document.getElementById("oDedupe").checked,
        cleanNumbers: document.getElementById("oNums").checked
      }});
    }}

    function refresh() {{
      preview.replaceChildren();
      try {{
        const data = getParsed();
        if (!data || !data.headers.length) {{
          status.className = "status";
          status.textContent = "Paste data above or click 'Load Sample' to preview.";
          return;
        }}
        status.className = "status";
        status.textContent = `Ready: ${{data.rows.length}} clean rows × ${{data.headers.length}} columns (100% processed locally)`;
        if (MODE === "markdown") {{
          const pre = document.createElement("pre");
          pre.className = "out-md";
          pre.textContent = toMarkdown(data.headers, data.rows);
          preview.appendChild(pre);
        }} else {{
          const tbl = document.createElement("table");
          const thead = document.createElement("thead");
          const hr = document.createElement("tr");
          data.headers.forEach(h => {{ const th = document.createElement("th"); th.textContent = h; hr.appendChild(th); }});
          thead.appendChild(hr); tbl.appendChild(thead);
          const tbody = document.createElement("tbody");
          data.rows.slice(0, 50).forEach(r => {{
            const tr = document.createElement("tr");
            r.forEach(c => {{ const td = document.createElement("td"); td.textContent = c; tr.appendChild(td); }});
            tbody.appendChild(tr);
          }});
          tbl.appendChild(tbody); preview.appendChild(tbl);
        }}
      }} catch (e) {{
        status.className = "status err";
        status.textContent = "Parse error: " + e.message;
      }}
    }}

    document.getElementById("btnSample").onclick = () => {{ input.value = SAMPLE; refresh(); }};
    ["oTrim","oEmpty","oDedupe","oNums"].forEach(id => document.getElementById(id).onchange = refresh);
    input.oninput = refresh;

    document.getElementById("btnCopyMd").onclick = async () => {{
      const d = getParsed(); if (!d) return;
      await navigator.clipboard.writeText(toMarkdown(d.headers, d.rows));
      status.textContent = `Copied Markdown table (${{d.rows.length}} rows) to clipboard!`;
    }};
    document.getElementById("btnCsv").onclick = () => {{
      const d = getParsed(); if (!d) return;
      downloadFile(toCSV(d.headers, d.rows), "tablesnap_clean.csv", "text/csv;charset=utf-8");
    }};
    document.getElementById("btnXlsx").onclick = () => {{
      const d = getParsed(); if (!d) return;
      downloadFile(buildXlsx(d.headers, d.rows, "TableSnap"), "tablesnap_clean.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet");
    }};

    input.value = SAMPLE;
    refresh();
  </script>
</body>
</html>
'''


for t in TOOLS:
    with open(os.path.join(TOOLS_DIR, t["slug"]), "w", encoding="utf-8") as f:
        f.write(render_tool_page(t))

# Generate sitemap.xml & robots.txt
urls = [
    "https://tablesnappro.xyz/",
    "https://tablesnappro.xyz/privacy.html",
    "https://tablesnappro.xyz/siteaudit.html",
] + [f"https://tablesnappro.xyz/tools/{t['slug']}" for t in TOOLS]

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sitemap += f"  <url><loc>{u}</loc><lastmod>2026-12-04</lastmod></url>\n"
sitemap += "</urlset>\n"

with open(os.path.join(DOCS, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap)

with open(os.path.join(DOCS, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\nSitemap: https://tablesnappro.xyz/sitemap.xml\n")

print(f"Generated {len(TOOLS)} live SEO web tools + sitemap.xml ({len(urls)} URLs) + robots.txt")
