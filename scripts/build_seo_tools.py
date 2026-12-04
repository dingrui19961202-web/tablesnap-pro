#!/usr/bin/env python3
"""
Generate 16 live zero-backend SEO Web Tools (12 Data Converters + 4 Interactive SEO/Marketing Tools),
update sitemap.xml (19 URLs) and robots.txt for https://tablesnappro.xyz/.
100% client-side, zero server cost, internal cross-linking + contextual Pro upsells.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
TOOLS_DIR = os.path.join(DOCS, "tools")
os.makedirs(TOOLS_DIR, exist_ok=True)

CREEM_TABLESNAP = "https://www.creem.io/product/prod_bLa2hxUdL751ZTT4IKqsG"
CREEM_SITEAUDIT = "https://www.creem.io/product/prod_4UM90NNAmyBjKvUPbN62Lr"
CREEM_BUNDLE = "https://www.creem.io/product/prod_6e65iaefnTEux23nBBGNTg"
AMO_TABLESNAP = "https://addons.mozilla.org/en-US/firefox/addon/tablesnap-pro-excel/"
AMO_SITEAUDIT = "https://addons.mozilla.org/en-US/firefox/addon/siteaudit-snap-pro/"

BASE_CSS = """
:root { --bg:#070d19; --card:#0f172a; --panel:#111827; --border:#1e293b; --text:#f1f5f9; --muted:#94a3b8; --accent:#14b8a6; --indigo:#6366f1; }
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
textarea { min-height:185px; resize:vertical; }
.form-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:14px; margin-bottom:14px; }
.field label { display:block; font-size:12.5px; color:#cbd5e1; margin-bottom:5px; font-weight:600; }
.controls { display:flex; flex-wrap:wrap; gap:12px; align-items:center; justify-content:space-between; margin:14px 0; }
.opts { display:flex; flex-wrap:wrap; gap:14px; font-size:13px; color:#cbd5e1; }
.opts label { display:inline-flex; align-items:center; gap:5px; cursor:pointer; }
.opts input { accent-color:var(--accent); }
.btns { display:flex; flex-wrap:wrap; gap:8px; }
.btn { border:1px solid transparent; border-radius:8px; padding:9px 15px; font-size:13.5px; font-weight:700; cursor:pointer; text-decoration:none; display:inline-flex; align-items:center; gap:6px; }
.btn-primary { background:var(--accent); color:#042f2e; }
.btn-primary:hover { background:#0d9488; color:#fff; }
.btn-indigo { background:var(--indigo); color:#fff; }
.btn-indigo:hover { background:#4f46e5; }
.btn-sec { background:#1e293b; color:#f1f5f9; border-color:#334155; }
.btn-sec:hover { border-color:var(--accent); }
.status { font-size:13px; color:#2dd4bf; margin:8px 0; min-height:20px; }
.status.err { color:#f87171; }
.preview-box { max-height:290px; overflow:auto; border:1px solid var(--border); border-radius:10px; background:#060a14; margin-top:12px; }
table { width:100%; border-collapse:collapse; font-size:12.5px; }
th, td { border:1px solid #1e293b; padding:7px 10px; text-align:left; white-space:nowrap; }
th { background:#0f172a; color:#2dd4bf; position:sticky; top:0; }
pre.out-code { padding:14px; font-family:ui-monospace,Consolas,monospace; font-size:12.5px; color:#e2e8f0; white-space:pre-wrap; word-break:break-word; overflow:auto; }
.serp-box { background:#fff; color:#202124; border-radius:10px; padding:16px 18px; margin-bottom:14px; font-family:Arial,sans-serif; }
.serp-url { font-size:12px; color:#202124; margin-bottom:3px; }
.serp-title { font-size:19px; color:#1a0dab; font-weight:400; margin-bottom:4px; line-height:1.25; }
.serp-desc { font-size:13.5px; color:#4d5156; line-height:1.45; }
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

DATA_TOOLS = [
    {
        "slug": "html-table-to-excel.html",
        "short": "HTML Table → Excel",
        "title": "Free HTML Table to Excel (.xlsx) Converter Online — TableSnap",
        "h1": "HTML Table to Excel (.xlsx) & CSV Converter",
        "desc": "Paste any HTML table snippet to instantly convert it into a clean, styled Microsoft Excel (.xlsx) workbook or UTF-8 CSV — 100% locally in your browser.",
        "placeholder": "<table>\n  <tr><th>Product</th><th>Price</th><th>Stock</th></tr>\n  <tr><td>TableSnap Pro</td><td>$14.99</td><td>Unlimited</td></tr>\n</table>",
        "sample": "<table>\n  <thead><tr><th>Company</th><th>Plan</th><th>Price</th><th>Status</th></tr></thead>\n  <tbody>\n    <tr><td>Acme Cloud</td><td>Pro</td><td>$1,299.00</td><td>Active</td></tr>\n    <tr><td>Northstar AI</td><td>Enterprise</td><td>$4,500.00</td><td>Active</td></tr>\n    <tr><td>Northstar AI</td><td>Enterprise</td><td>$4,500.00</td><td>Active</td></tr>\n    <tr><td></td><td></td><td></td><td></td></tr>\n    <tr><td>Veridian Ops</td><td>Starter</td><td>$299.50</td><td>Trial</td></tr>\n  </tbody>\n</table>",
        "mode": "html",
        "out": "table",
        "faq": "Paste raw HTML containing a &lt;table&gt; tag. TableSnap cleans whitespace, strips currency symbols into numeric Excel cells, removes duplicates, and builds a native OOXML .xlsx file directly in your browser without uploading your data to any server."
    },
    {
        "slug": "json-to-excel.html",
        "short": "JSON → Excel (.xlsx)",
        "title": "Free JSON to Excel (.xlsx) & CSV Converter Online — TableSnap",
        "h1": "JSON to Excel (.xlsx) & CSV Converter (Auto-Flatten Nested JSON)",
        "desc": "Convert JSON arrays or nested API responses into clean Microsoft Excel (.xlsx) spreadsheets, UTF-8 CSV, or Markdown tables instantly. 100% private client-side processing.",
        "placeholder": '[{"name":"Alice","role":"Engineer","salary":"$120,000"}]',
        "sample": '[\n  {"id": 101, "customer": {"name": "Alice Chen", "country": "US"}, "amount": "$1,250.00", "tags": ["pro", "annual"]},\n  {"id": 102, "customer": {"name": "Liam Patel", "country": "UK"}, "amount": "$890.50", "tags": ["starter"]},\n  {"id": 103, "customer": {"name": "Kenji Sato", "country": "JP"}, "amount": "$2,400.00", "tags": ["pro", "team"]}\n]',
        "mode": "json",
        "out": "table",
        "faq": "Nested JSON objects are automatically flattened into dot-notation columns (e.g., customer.name, customer.country), arrays are cleanly joined, and numbers are stored as real Excel numeric cells."
    },
    {
        "slug": "csv-to-markdown.html",
        "short": "CSV / Excel → Markdown",
        "title": "Free CSV & Excel to Markdown Table Converter — TableSnap",
        "h1": "CSV / Excel Paste to Markdown Table Converter",
        "desc": "Paste cells directly from Excel, Google Sheets, or any CSV file and convert them into a clean GitHub-Flavored Markdown table in one click. Escapes pipe characters automatically.",
        "placeholder": "Name,Price,Status\nTableSnap Pro,$14.99,Active",
        "sample": "Feature,Free Tier,TableSnap Pro ($14.99)\nHTML Table Extraction,Up to 50 rows,Unlimited rows\nModern Div Card Lists,Preview only,Full extraction\nMulti-Page Stitch Buffer,No,Yes\nNative Excel (.xlsx) Export,No,Yes (styled + frozen header)\nData Privacy,100% Local,100% Local",
        "mode": "csv",
        "out": "markdown",
        "faq": "Works with both comma-separated CSV and tab-separated text copied straight from Microsoft Excel or Google Sheets. Automatically escapes literal | characters so your GitHub README or Notion doc never breaks."
    },
    {
        "slug": "clean-csv-online.html",
        "short": "Online CSV Cleaner",
        "title": "Free Online CSV Cleaner, Deduplicator & Excel Fixer — TableSnap",
        "h1": "Online CSV Cleaner, Deduplicator & UTF-8 Excel Fixer",
        "desc": "Fix messy CSV files in one click: remove duplicate rows, drop blank lines, trim spaces, strip currency symbols into pure numbers, and export UTF-8 BOM CSV or native Excel (.xlsx).",
        "placeholder": "Paste messy CSV data here...",
        "sample": "  Product  , Price , SKU , Region\n  Laptop Pro , \"$1,499.00\" , 00182 , US\n  Laptop Pro , \"$1,499.00\" , 00182 , US\n,,,\n  无线键盘  , \"¥399.00\" , 00419 , CN\n  Studio Monitor , \"€680.50\" , 00912 , EU",
        "mode": "csv",
        "out": "table",
        "faq": "Exports UTF-8 CSV with Byte Order Mark (BOM) so Microsoft Excel opens Chinese, Japanese, Korean, and European accents without garbled text — or download directly as a styled .xlsx workbook."
    },
    {
        "slug": "csv-to-json.html",
        "short": "CSV / Excel → JSON",
        "title": "Free CSV & Excel to JSON Converter Online (Auto-Type) — TableSnap",
        "h1": "CSV / Excel Paste to Clean JSON Converter",
        "desc": "Convert CSV files or cells pasted from Excel & Google Sheets into formatted JSON arrays with automatic number & boolean type detection. 100% private in-browser tool.",
        "placeholder": "id,name,price,in_stock\n1,Mechanical Keyboard,149.99,true",
        "sample": "id,name,category,price,in_stock\n101,Mechanical Pro 75,Keyboards,$149.00,true\n102,UltraWide 34 OLED,Monitors,$699.00,true\n103,USB-C Dock Gen4,Accessories,$89.50,false",
        "mode": "csv",
        "out": "json",
        "faq": "Automatically detects comma, tab, or semicolon delimiters, strips currency symbols when number cleaning is enabled, and converts numeric and true/false columns into native JSON types instead of strings."
    },
    {
        "slug": "json-to-csv.html",
        "short": "JSON → UTF-8 CSV",
        "title": "Free Nested JSON to CSV Converter Online (UTF-8 BOM) — TableSnap",
        "h1": "Nested JSON to UTF-8 CSV Converter (Excel-Safe)",
        "desc": "Flatten complex nested JSON API payloads into clean, RFC-4180 compliant UTF-8 BOM CSV files that open cleanly in Microsoft Excel with zero garbled characters.",
        "placeholder": '[{"user":{"name":"Alice","city":"Tokyo"},"total":420}]',
        "sample": '{\n  "orders": [\n    {"order_id": "ORD-901", "buyer": {"name": "Sofia Rossi", "tier": "Pro"}, "total": "$240.00", "paid": true},\n    {"order_id": "ORD-902", "buyer": {"name": "Wei Zhang", "tier": "Studio"}, "total": "$580.00", "paid": true},\n    {"order_id": "ORD-903", "buyer": {"name": "Noah Meyer", "tier": "Free"}, "total": "$0.00", "paid": false}\n  ]\n}',
        "mode": "json",
        "out": "table",
        "faq": "Handles top-level arrays or wrapped API responses like { data: [...] } or { orders: [...] }. Outputs UTF-8 with BOM so international names open properly in Excel on Windows and macOS."
    },
    {
        "slug": "tsv-to-excel.html",
        "short": "TSV / Sheets → Excel",
        "title": "Free TSV & Tab-Separated Text to Excel (.xlsx) Converter — TableSnap",
        "h1": "TSV / Tab-Separated Data to Excel (.xlsx) Converter",
        "desc": "Paste tab-separated output from SQL clients, terminal logs, Notion, or Google Sheets and download a styled Microsoft Excel (.xlsx) workbook with frozen headers in one click.",
        "placeholder": "Keyword\tClicks\tCTR\ntable to excel\t1420\t6.4%",
        "sample": "Keyword\tMonthly Volume\tClicks\tAvg CPC\nhtml table to excel\t18100\t1420\t$1.45\njson to xlsx online\t14800\t1180\t$1.10\ncsv cleaner deduplicate\t9900\t860\t$0.95\nwebsite seo audit chrome\t12400\t1050\t$2.30",
        "mode": "csv",
        "out": "table",
        "faq": "Auto-detects tab-delimited (TSV) rows pasted from database consoles (psql, MySQL, BigQuery), spreadsheets, or BI dashboards and converts numbers cleanly into Excel numeric cells."
    },
    {
        "slug": "markdown-table-to-csv.html",
        "short": "Markdown → CSV / Excel",
        "title": "Free Markdown Table to CSV & Excel (.xlsx) Converter — TableSnap",
        "h1": "Markdown Table to CSV & Excel (.xlsx) Converter",
        "desc": "Convert GitHub README, Notion, Obsidian, or ChatGPT Markdown tables straight into clean Excel (.xlsx), UTF-8 CSV, or JSON in your browser. Zero upload.",
        "placeholder": "| Tool | Price | Local |\n| --- | --- | --- |\n| TableSnap | $14.99 | Yes |",
        "sample": "| Plan | Price | Devices | Offline Mode |\n| --- | --- | --- | --- |\n| Free Extension | $0 | Unlimited | 100% Local |\n| TableSnap Pro | $14.99 | 3 Devices | 100% Local |\n| SiteAudit Snap Pro | $19.99 | 3 Devices | 100% Local |\n| Studio All-Access | $29.99 | 5 Devices | 100% Local |",
        "mode": "markdown_in",
        "out": "table",
        "faq": "Perfect for turning AI-generated tables (ChatGPT, Claude, Gemini) or GitHub docs into editable Excel spreadsheets. Automatically ignores alignment separator rows (:---:) and unescapes \\| pipes."
    },
    {
        "slug": "sql-insert-to-csv.html",
        "short": "SQL INSERT → CSV / Excel",
        "title": "Free SQL INSERT to CSV & Excel (.xlsx) Converter Online — TableSnap",
        "h1": "SQL INSERT Statements to CSV & Excel (.xlsx) Converter",
        "desc": "Paste MySQL, PostgreSQL, or SQLite INSERT INTO statements and instantly turn them into an Excel (.xlsx) spreadsheet, CSV, or JSON array without spinning up a database.",
        "placeholder": "INSERT INTO users (id, name, plan) VALUES (1, 'Alice', 'Pro'), (2, 'Bob', 'Free');",
        "sample": "INSERT INTO customers (id, company, country, mrr_usd, status) VALUES\n(1, 'Acme Labs', 'US', 499.00, 'active'),\n(2, 'Kestrel IO', 'DE', 1290.50, 'active'),\n(3, 'O''Reilly Media', 'US', 850.00, 'trial'),\n(4, 'Sakura Tech', 'JP', NULL, 'paused');",
        "mode": "sql_in",
        "out": "table",
        "faq": "Parses multi-row VALUES tuples, escaped single quotes (''), NULL values, and quoted column names across MySQL, Postgres, and SQLite dumps entirely inside your browser."
    },
    {
        "slug": "csv-to-sql-insert.html",
        "short": "CSV / Excel → SQL INSERT",
        "title": "Free CSV & Excel to SQL INSERT Generator Online — TableSnap",
        "h1": "CSV / Excel to SQL INSERT Statements Generator",
        "desc": "Paste spreadsheet rows or CSV data and generate clean, properly escaped SQL INSERT INTO statements for PostgreSQL, MySQL, or SQLite in one click.",
        "placeholder": "id,name,email\n1,Alice,alice@example.com",
        "sample": "sku,product_name,price_usd,active\nTS-001,TableSnap Pro Lifetime,14.99,1\nSA-002,SiteAudit Snap Pro,19.99,1\nALL-003,TableSnap Studio All-Access,29.99,1",
        "mode": "csv",
        "out": "sql",
        "faq": "Automatically quotes string values, escapes embedded apostrophes (' -> ''), leaves numeric columns unquoted, and maps empty cells to SQL NULL so your seed scripts run cleanly on first try."
    },
    {
        "slug": "xml-to-excel.html",
        "short": "XML / Sitemap → Excel",
        "title": "Free XML & Sitemap to Excel (.xlsx) & CSV Converter — TableSnap",
        "h1": "XML Feed & Sitemap to Excel (.xlsx) & CSV Converter",
        "desc": "Convert RSS feeds, XML product catalogs, SOAP responses, or XML sitemaps into clean Microsoft Excel (.xlsx) spreadsheets and CSV files locally in your browser.",
        "placeholder": "<products><item id=\"1\"><name>Widget</name><price>19.99</price></item></products>",
        "sample": '<?xml version="1.0" encoding="UTF-8"?>\n<catalog>\n  <product sku="TS-101"><name>TableSnap Pro</name><category>Data</category><price>14.99</price></product>\n  <product sku="SA-202"><name>SiteAudit Snap Pro</name><category>SEO</category><price>19.99</price></product>\n  <product sku="ST-303"><name>Studio All-Access</name><category>Bundle</category><price>29.99</price></product>\n</catalog>',
        "mode": "xml_in",
        "out": "table",
        "faq": "Extracts both XML element text and attributes (@sku, @id), handles nested tags via dot notation, and exports straight to styled Excel (.xlsx) or UTF-8 CSV without uploading confidential feeds."
    },
    {
        "slug": "yaml-to-json-csv.html",
        "short": "YAML → JSON & Excel",
        "title": "Free YAML to JSON, CSV & Excel (.xlsx) Converter Online — TableSnap",
        "h1": "YAML List to JSON, CSV & Excel (.xlsx) Converter",
        "desc": "Convert YAML lists and DevOps/config inventories into pretty JSON, UTF-8 CSV, or Excel (.xlsx) workbooks instantly — 100% client-side with zero uploads.",
        "placeholder": "- name: web-01\n  region: us-east\n  tier: prod",
        "sample": "- service: api-gateway\n  region: us-east-1\n  replicas: 4\n  monthly_cost: $180\n- service: license-worker\n  region: global-edge\n  replicas: 1\n  monthly_cost: $0\n- service: docs-cdn\n  region: global-edge\n  replicas: 1\n  monthly_cost: $0",
        "mode": "yaml_in",
        "out": "json",
        "faq": "Great for turning Kubernetes manifests, GitHub Actions matrices, or pricing YAML files into shareable JSON or Excel tables for engineering and finance reviews."
    },
]

SEO_TOOLS_META = [
    ("meta-tag-generator.html", "SEO Meta & OG Tag Generator", "Generate SEO meta tags, OpenGraph & Twitter cards with live Google SERP preview."),
    ("schema-jsonld-generator.html", "Schema JSON-LD Generator", "Build valid Schema.org JSON-LD (Software, Product, FAQ, Article) with instant validation."),
    ("robots-txt-generator.html", "robots.txt & AI Bot Builder", "Generate clean robots.txt files with Googlebot, GPTBot, ClaudeBot & Sitemap rules."),
    ("utm-link-builder.html", "Batch UTM Link Builder", "Create campaign UTM tracking URLs in bulk and export directly to Excel (.xlsx) or CSV."),
]


def render_related(current_slug):
    cards = []
    all_links = [(t["slug"], t["short"]) for t in DATA_TOOLS] + [(s, label) for s, label, _ in SEO_TOOLS_META]
    picked = [x for x in all_links if x[0] != current_slug][:8]
    for slug, label in picked:
        cards.append(f'<a class="rel-card" href="{slug}">{label} &rarr;</a>')
    return '<section class="related"><h2>More Free Local Tools</h2><div class="rel-grid">' + "".join(cards) + '</div></section>'


def render_data_tool_page(t):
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

    extra_btn = ""
    if t["out"] == "json":
        extra_btn = '<button id="btnCopyJson" class="btn btn-sec">Copy JSON</button>'
    elif t["out"] == "sql":
        extra_btn = '<button id="btnCopySql" class="btn btn-sec">Copy SQL</button>'
    else:
        extra_btn = '<button id="btnCopyMd" class="btn btn-sec">Copy Markdown</button>'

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
        <a href="../index.html#free-tools">All 16 Tools</a>
        <a href="../siteaudit.html">SiteAudit Snap</a>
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
          {extra_btn}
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
        <a class="btn btn-sec" href="{AMO_TABLESNAP}" target="_blank" rel="noreferrer">Install Extension</a>
        <a class="btn btn-primary" href="{CREEM_TABLESNAP}" target="_blank" rel="noreferrer">Get Pro ($14.99 Lifetime)</a>
      </div>
    </section>

    {render_related(t['slug'])}

    <section class="faq">
      <h2>How It Works &amp; Privacy</h2>
      <p>{t['faq']}</p>
    </section>

    <footer>
      <span>&copy; 2026 TableSnap Studio · tablesnappro.xyz</span>
      <div><a href="../index.html">Home</a> &nbsp;·&nbsp; <a href="../siteaudit.html">SiteAudit Snap</a> &nbsp;·&nbsp; <a href="../privacy.html">Privacy Policy</a></div>
    </footer>
  </div>

  <script type="module">
    import {{
      buildXlsx, cleanTable, downloadFile, parseCSV, parseHtmlTable, parseJsonToTable,
      parseMarkdownTable, parseSqlInsert, parseXmlToTable, parseSimpleYaml,
      toCSV, toMarkdown, toJsonString, toSqlInsert
    }} from "./tool-bundle.js";
    const MODE = "{t['mode']}";
    const OUT = "{t['out']}";
    const SAMPLE = {repr(t['sample'])};
    const input = document.getElementById("inputArea");
    const status = document.getElementById("status");
    const preview = document.getElementById("previewBox");

    function getParsed() {{
      const txt = input.value.trim();
      if (!txt) return null;
      let raw;
      if (MODE === "html") raw = parseHtmlTable(txt);
      else if (MODE === "json") raw = parseJsonToTable(txt);
      else if (MODE === "markdown_in") raw = parseMarkdownTable(txt);
      else if (MODE === "sql_in") raw = parseSqlInsert(txt);
      else if (MODE === "xml_in") raw = parseXmlToTable(txt);
      else if (MODE === "yaml_in") raw = parseSimpleYaml(txt);
      else raw = parseCSV(txt);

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
        if (OUT === "markdown" || OUT === "json" || OUT === "sql") {{
          const pre = document.createElement("pre");
          pre.className = "out-code";
          pre.textContent = OUT === "markdown"
            ? toMarkdown(data.headers, data.rows)
            : OUT === "json"
              ? toJsonString(data.headers, data.rows, true)
              : toSqlInsert(data.headers, data.rows, "imported_data");
          preview.appendChild(pre);
        }} else {{
          const tbl = document.createElement("table");
          const thead = document.createElement("thead");
          const hr = document.createElement("tr");
          data.headers.forEach(h => {{ const th = document.createElement("th"); th.textContent = h; hr.appendChild(th); }});
          thead.appendChild(hr); tbl.appendChild(thead);
          const tbody = document.createElement("tbody");
          data.rows.slice(0, 60).forEach(r => {{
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

    const btnMd = document.getElementById("btnCopyMd");
    if (btnMd) btnMd.onclick = async () => {{
      const d = getParsed(); if (!d) return;
      await navigator.clipboard.writeText(toMarkdown(d.headers, d.rows));
      status.textContent = `Copied Markdown table (${{d.rows.length}} rows)!`;
    }};
    const btnJson = document.getElementById("btnCopyJson");
    if (btnJson) btnJson.onclick = async () => {{
      const d = getParsed(); if (!d) return;
      await navigator.clipboard.writeText(toJsonString(d.headers, d.rows, true));
      status.textContent = `Copied JSON (${{d.rows.length}} objects)!`;
    }};
    const btnSql = document.getElementById("btnCopySql");
    if (btnSql) btnSql.onclick = async () => {{
      const d = getParsed(); if (!d) return;
      await navigator.clipboard.writeText(toSqlInsert(d.headers, d.rows, "imported_data"));
      status.textContent = `Copied SQL INSERT (${{d.rows.length}} rows)!`;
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


def render_seo_shell(slug, title, h1, desc, workspace_html, script_js, faq_text):
    schema = f'''<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebApplication",
  "name": "{h1}",
  "url": "https://tablesnappro.xyz/tools/{slug}",
  "applicationCategory": "DeveloperApplication",
  "operatingSystem": "Any",
  "offers": {{ "@type": "Offer", "price": "0", "priceCurrency": "USD" }}
}}
</script>'''
    return f'''<!DOCTYPE html>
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
        <a href="../index.html#free-tools">All 16 Tools</a>
        <a href="../siteaudit.html">SiteAudit Snap Pro</a>
        <a href="../index.html#pricing" style="color:#a5b4fc;">All-Access ($29.99)</a>
      </div>
    </nav>

    <section class="head">
      <div class="pill seo">FREE TECHNICAL SEO TOOL · 100% LOCAL</div>
      <h1>{h1}</h1>
      <p class="lead">{desc}</p>
    </section>

    <section class="workspace">{workspace_html}</section>

    <section class="upsell seo">
      <div>
        <h3>Audit any live webpage's SEO, Pixels, Schema &amp; WCAG in 1 click</h3>
        <p>SiteAudit Snap Pro checks Meta/OG tags, JSON-LD Schema, GA4/GTM/Meta/TikTok tracking pixels, and exports printable client PDF/HTML audit reports locally.</p>
      </div>
      <div class="btns">
        <a class="btn btn-sec" href="{AMO_SITEAUDIT}" target="_blank" rel="noreferrer">Install SiteAudit Snap</a>
        <a class="btn btn-indigo" href="{CREEM_SITEAUDIT}" target="_blank" rel="noreferrer">Get Pro ($19.99 Lifetime)</a>
      </div>
    </section>

    {render_related(slug)}

    <section class="faq">
      <h2>Best Practices &amp; Privacy</h2>
      <p>{faq_text}</p>
    </section>

    <footer>
      <span>&copy; 2026 TableSnap Studio · tablesnappro.xyz</span>
      <div><a href="../index.html">Home</a> &nbsp;·&nbsp; <a href="../siteaudit.html">SiteAudit Snap</a> &nbsp;·&nbsp; <a href="../privacy.html">Privacy Policy</a></div>
    </footer>
  </div>
  <script type="module">{script_js}</script>
</body>
</html>
'''


def build_seo_interactive_tools():
    # 13. Meta Tag & OpenGraph Generator
    meta_ws = '''
      <div class="form-grid">
        <div class="field"><label>Page Title (<span id="titleLen">0</span>/60 chars)</label><input type="text" id="mTitle" value="SiteAudit Snap Pro — Instant Technical SEO &amp; Pixel Audit" /></div>
        <div class="field"><label>Canonical URL</label><input type="url" id="mUrl" value="https://tablesnappro.xyz/siteaudit.html" /></div>
        <div class="field"><label>OpenGraph Image URL (1200×630)</label><input type="url" id="mImg" value="https://tablesnappro.xyz/og-cover.png" /></div>
        <div class="field"><label>Site / Brand Name</label><input type="text" id="mSite" value="TableSnap Studio" /></div>
      </div>
      <div class="field" style="margin-bottom:14px;"><label>Meta Description (<span id="descLen">0</span>/155 chars)</label><textarea id="mDesc" style="min-height:76px;">Audit on-page SEO, OpenGraph, Schema JSON-LD, GA4/Meta pixels, and WCAG accessibility in one click. Export printable client reports locally.</textarea></div>
      <div class="serp-box">
        <div class="serp-url" id="sUrl"></div>
        <div class="serp-title" id="sTitle"></div>
        <div class="serp-desc" id="sDesc"></div>
      </div>
      <div class="controls">
        <div id="status" class="status"></div>
        <div class="btns"><button id="btnCopy" class="btn btn-indigo">Copy Meta + OG HTML</button></div>
      </div>
      <div class="preview-box"><pre id="outCode" class="out-code"></pre></div>
    '''
    meta_js = '''
      const esc = s => String(s).replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
      function update() {
        const t = document.getElementById("mTitle").value.trim();
        const d = document.getElementById("mDesc").value.trim();
        const u = document.getElementById("mUrl").value.trim();
        const img = document.getElementById("mImg").value.trim();
        const site = document.getElementById("mSite").value.trim();
        document.getElementById("titleLen").textContent = t.length;
        document.getElementById("descLen").textContent = d.length;
        document.getElementById("sUrl").textContent = u || "https://example.com/";
        document.getElementById("sTitle").textContent = t.slice(0, 65) || "Page Title Preview";
        document.getElementById("sDesc").textContent = d.slice(0, 160) || "Meta description preview...";
        const code = [
          `<title>${esc(t)}</title>`,
          `<meta name="description" content="${esc(d)}" />`,
          u ? `<link rel="canonical" href="${esc(u)}" />` : "",
          `<meta property="og:type" content="website" />`,
          site ? `<meta property="og:site_name" content="${esc(site)}" />` : "",
          `<meta property="og:title" content="${esc(t)}" />`,
          `<meta property="og:description" content="${esc(d)}" />`,
          u ? `<meta property="og:url" content="${esc(u)}" />` : "",
          img ? `<meta property="og:image" content="${esc(img)}" />` : "",
          `<meta name="twitter:card" content="summary_large_image" />`,
          `<meta name="twitter:title" content="${esc(t)}" />`,
          `<meta name="twitter:description" content="${esc(d)}" />`,
          img ? `<meta name="twitter:image" content="${esc(img)}" />` : ""
        ].filter(Boolean).join("\\n");
        document.getElementById("outCode").textContent = code;
        const okT = t.length >= 30 && t.length <= 60;
        const okD = d.length >= 110 && d.length <= 160;
        document.getElementById("status").textContent = `Title: ${okT ? "Optimal" : "Aim for 30-60 chars"} · Description: ${okD ? "Optimal" : "Aim for 110-160 chars"}`;
      }
      ["mTitle","mDesc","mUrl","mImg","mSite"].forEach(id => document.getElementById(id).oninput = update);
      document.getElementById("btnCopy").onclick = async () => {
        await navigator.clipboard.writeText(document.getElementById("outCode").textContent);
        document.getElementById("status").textContent = "Copied full Meta, OpenGraph & Twitter Card HTML!";
      };
      update();
    '''
    with open(os.path.join(TOOLS_DIR, "meta-tag-generator.html"), "w", encoding="utf-8") as f:
        f.write(render_seo_shell(
            "meta-tag-generator.html",
            "Free SEO Meta Tag & OpenGraph Generator with Google SERP Preview — TableSnap",
            "SEO Meta Tag, OpenGraph & Twitter Card Generator",
            "Build pixel-checked SEO titles, meta descriptions, canonical links, OpenGraph, and Twitter Card tags with an instant Google SERP preview. 100% local.",
            meta_ws, meta_js,
            "Google typically displays ~55-60 characters of a title tag and ~150-160 characters of a meta description. Including og:image and twitter:card improves social share CTR across X, LinkedIn, Slack, and Discord."
        ))

    # 14. Schema JSON-LD Generator
    schema_ws = '''
      <div class="form-grid">
        <div class="field"><label>Schema Type</label>
          <select id="sType">
            <option value="SoftwareApplication">SoftwareApplication (SaaS / Extension)</option>
            <option value="Product">Product (E-Commerce)</option>
            <option value="FAQPage">FAQPage (Rich Snippets)</option>
            <option value="Article">Article / Blog Post</option>
          </select>
        </div>
        <div class="field"><label>Name / Headline</label><input type="text" id="sName" value="TableSnap Pro" /></div>
        <div class="field"><label>URL</label><input type="url" id="sUrl" value="https://tablesnappro.xyz/" /></div>
        <div class="field"><label>Price (USD) / Author</label><input type="text" id="sExtra" value="14.99" /></div>
      </div>
      <div class="field" style="margin-bottom:12px;"><label>Description (or FAQ pairs: Q | A per line for FAQPage)</label><textarea id="sDesc" style="min-height:95px;">One-click browser extension to extract, clean, and export web tables and card lists to Excel (.xlsx) locally.</textarea></div>
      <div class="controls">
        <div id="status" class="status">Valid Schema.org JSON-LD ready to paste into &lt;head&gt;</div>
        <div class="btns"><button id="btnCopy" class="btn btn-indigo">Copy &lt;script&gt; JSON-LD</button></div>
      </div>
      <div class="preview-box"><pre id="outCode" class="out-code"></pre></div>
    '''
    schema_js = '''
      function build() {
        const type = document.getElementById("sType").value;
        const name = document.getElementById("sName").value.trim();
        const url = document.getElementById("sUrl").value.trim();
        const extra = document.getElementById("sExtra").value.trim();
        const desc = document.getElementById("sDesc").value.trim();
        let obj;
        if (type === "SoftwareApplication") {
          obj = { "@context": "https://schema.org", "@type": "SoftwareApplication", name, url, description: desc, applicationCategory: "ProductivityApplication", operatingSystem: "Windows, macOS, Linux", offers: { "@type": "Offer", price: extra || "0", priceCurrency: "USD" } };
        } else if (type === "Product") {
          obj = { "@context": "https://schema.org", "@type": "Product", name, url, description: desc, offers: { "@type": "Offer", price: extra || "19.99", priceCurrency: "USD", availability: "https://schema.org/InStock" } };
        } else if (type === "FAQPage") {
          const pairs = desc.split(/\\r?\\n/).filter(Boolean).map(line => {
            const parts = line.split("|");
            return { "@type": "Question", name: (parts[0] || line).trim(), acceptedAnswer: { "@type": "Answer", text: (parts[1] || "See full documentation on our site.").trim() } };
          });
          obj = { "@context": "https://schema.org", "@type": "FAQPage", mainEntity: pairs };
        } else {
          obj = { "@context": "https://schema.org", "@type": "Article", headline: name, url, description: desc, author: { "@type": "Person", name: extra || "Editorial Team" }, datePublished: "2026-12-04" };
        }
        const scriptTag = '<script type="application/ld+json">\\n' + JSON.stringify(obj, null, 2) + '\\n</' + 'script>';
        document.getElementById("outCode").textContent = scriptTag;
      }
      ["sType","sName","sUrl","sExtra","sDesc"].forEach(id => document.getElementById(id).oninput = build);
      document.getElementById("sType").onchange = () => {
        if (document.getElementById("sType").value === "FAQPage") {
          document.getElementById("sDesc").value = "Is TableSnap Pro 100% local? | Yes, all extraction and .xlsx export run directly inside your browser.\\nDoes it require a subscription? | No, it is a one-time lifetime license.";
        }
        build();
      };
      document.getElementById("btnCopy").onclick = async () => {
        await navigator.clipboard.writeText(document.getElementById("outCode").textContent);
        document.getElementById("status").textContent = "Copied valid JSON-LD <script> snippet!";
      };
      build();
    '''
    with open(os.path.join(TOOLS_DIR, "schema-jsonld-generator.html"), "w", encoding="utf-8") as f:
        f.write(render_seo_shell(
            "schema-jsonld-generator.html",
            "Free Schema.org JSON-LD Generator (Software, Product, FAQ, Article) — TableSnap",
            "Schema.org JSON-LD Structured Data Generator",
            "Generate Google-compliant JSON-LD structured data for SoftwareApplication, Product, FAQPage, and Article rich snippets in seconds. Zero server upload.",
            schema_ws, schema_js,
            "Structured data in JSON-LD format helps Google, Bing, and AI search engines understand your product pricing, ratings, FAQs, and authorship for rich search snippets."
        ))

    # 15. robots.txt Generator
    rob_ws = '''
      <div class="form-grid">
        <div class="field"><label>Sitemap URL</label><input type="url" id="rSitemap" value="https://tablesnappro.xyz/sitemap.xml" /></div>
        <div class="field"><label>Disallow Paths (comma-separated)</label><input type="text" id="rDisallow" value="/admin/, /private/, /tmp/" /></div>
      </div>
      <div class="controls">
        <div class="opts">
          <label><input type="checkbox" id="bGpt" /> Block GPTBot (OpenAI)</label>
          <label><input type="checkbox" id="bClaude" /> Block ClaudeBot (Anthropic)</label>
          <label><input type="checkbox" id="bCc" /> Block CCBot (Common Crawl)</label>
          <label><input type="checkbox" id="bPerp" /> Allow OAI-SearchBot &amp; PerplexityBot</label>
        </div>
        <div class="btns">
          <button id="btnCopy" class="btn btn-sec">Copy robots.txt</button>
          <button id="btnDl" class="btn btn-indigo">Download robots.txt</button>
        </div>
      </div>
      <div id="status" class="status">Ready to drop into your site root (/robots.txt)</div>
      <div class="preview-box"><pre id="outCode" class="out-code"></pre></div>
    '''
    rob_js = '''
      import { downloadFile } from "./tool-bundle.js";
      function build() {
        const sm = document.getElementById("rSitemap").value.trim();
        const dis = document.getElementById("rDisallow").value.split(",").map(s => s.trim()).filter(Boolean);
        const lines = ["User-agent: *", "Allow: /"];
        dis.forEach(p => lines.push("Disallow: " + p));
        if (document.getElementById("bGpt").checked) lines.push("", "User-agent: GPTBot", "Disallow: /");
        if (document.getElementById("bClaude").checked) lines.push("", "User-agent: ClaudeBot", "Disallow: /");
        if (document.getElementById("bCc").checked) lines.push("", "User-agent: CCBot", "Disallow: /");
        if (document.getElementById("bPerp").checked) {
          lines.push("", "User-agent: OAI-SearchBot", "Allow: /", "", "User-agent: PerplexityBot", "Allow: /");
        }
        if (sm) lines.push("", "Sitemap: " + sm);
        document.getElementById("outCode").textContent = lines.join("\\n") + "\\n";
      }
      ["rSitemap","rDisallow","bGpt","bClaude","bCc","bPerp"].forEach(id => {
        const el = document.getElementById(id);
        el.oninput = build; el.onchange = build;
      });
      document.getElementById("btnCopy").onclick = async () => {
        await navigator.clipboard.writeText(document.getElementById("outCode").textContent);
        document.getElementById("status").textContent = "Copied robots.txt to clipboard!";
      };
      document.getElementById("btnDl").onclick = () => {
        downloadFile(document.getElementById("outCode").textContent, "robots.txt", "text/plain;charset=utf-8");
      };
      build();
    '''
    with open(os.path.join(TOOLS_DIR, "robots-txt-generator.html"), "w", encoding="utf-8") as f:
        f.write(render_seo_shell(
            "robots-txt-generator.html",
            "Free robots.txt Generator & AI Crawler Rules Builder — TableSnap",
            "robots.txt Generator & AI Bot Rules Builder",
            "Create a standards-compliant robots.txt with custom Disallow paths, XML Sitemap directive, and optional rules for GPTBot, ClaudeBot, CCBot, and AI search crawlers.",
            rob_ws, rob_js,
            "Place robots.txt in the root of your domain (https://yourdomain.com/robots.txt). Allowing search crawlers while explicitly listing your Sitemap accelerates Google and Bing indexing."
        ))

    # 16. Batch UTM Campaign Link Builder + Excel/CSV Export
    utm_ws = '''
      <div class="form-grid">
        <div class="field"><label>Base Destination URL</label><input type="url" id="uBase" value="https://tablesnappro.xyz/" /></div>
        <div class="field"><label>utm_campaign</label><input type="text" id="uCamp" value="launch_2026" /></div>
        <div class="field"><label>utm_medium</label><input type="text" id="uMed" value="social" /></div>
      </div>
      <div class="field" style="margin-bottom:12px;"><label>Sources &amp; Optional Content Variants (one per line: source, content)</label><textarea id="uLines" style="min-height:110px;">reddit, r_excel_post
hackernews, show_hn
twitter, launch_thread
producthunt, maker_comment
newsletter, weekly_digest</textarea></div>
      <div class="controls">
        <div id="status" class="status"></div>
        <div class="btns">
          <button id="btnCopy" class="btn btn-sec">Copy All URLs</button>
          <button id="btnCsv" class="btn btn-sec">Download CSV</button>
          <button id="btnXlsx" class="btn btn-primary">Download Excel (.xlsx)</button>
        </div>
      </div>
      <div id="previewBox" class="preview-box"></div>
    '''
    utm_js = '''
      import { buildXlsx, downloadFile, toCSV } from "./tool-bundle.js";
      function compute() {
        const base = document.getElementById("uBase").value.trim();
        const camp = document.getElementById("uCamp").value.trim();
        const med = document.getElementById("uMed").value.trim();
        const lines = document.getElementById("uLines").value.split(/\\r?\\n/).map(s => s.trim()).filter(Boolean);
        const headers = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "final_url"];
        const rows = [];
        for (const line of lines) {
          const parts = line.split(",").map(s => s.trim());
          const src = parts[0] || "";
          const content = parts[1] || "";
          try {
            const u = new URL(base);
            if (src) u.searchParams.set("utm_source", src);
            if (med) u.searchParams.set("utm_medium", med);
            if (camp) u.searchParams.set("utm_campaign", camp);
            if (content) u.searchParams.set("utm_content", content);
            rows.push([src, med, camp, content, u.toString()]);
          } catch {}
        }
        return { headers, rows };
      }
      function render() {
        const { headers, rows } = compute();
        const box = document.getElementById("previewBox");
        box.replaceChildren();
        const tbl = document.createElement("table");
        const thead = document.createElement("thead");
        const hr = document.createElement("tr");
        headers.forEach(h => { const th = document.createElement("th"); th.textContent = h; hr.appendChild(th); });
        thead.appendChild(hr); tbl.appendChild(thead);
        const tb = document.createElement("tbody");
        rows.forEach(r => {
          const tr = document.createElement("tr");
          r.forEach(c => { const td = document.createElement("td"); td.textContent = c; tr.appendChild(td); });
          tb.appendChild(tr);
        });
        tbl.appendChild(tb); box.appendChild(tbl);
        document.getElementById("status").textContent = `Generated ${rows.length} clean UTM tracking URLs ready for GA4 & Excel`;
      }
      ["uBase","uCamp","uMed","uLines"].forEach(id => document.getElementById(id).oninput = render);
      document.getElementById("btnCopy").onclick = async () => {
        const { rows } = compute();
        await navigator.clipboard.writeText(rows.map(r => r[4]).join("\\n"));
        document.getElementById("status").textContent = `Copied ${rows.length} UTM links!`;
      };
      document.getElementById("btnCsv").onclick = () => {
        const { headers, rows } = compute();
        downloadFile(toCSV(headers, rows), "utm_campaign_links.csv", "text/csv;charset=utf-8");
      };
      document.getElementById("btnXlsx").onclick = () => {
        const { headers, rows } = compute();
        downloadFile(buildXlsx(headers, rows, "UTM_Links"), "utm_campaign_links.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet");
      };
      render();
    '''
    with open(os.path.join(TOOLS_DIR, "utm-link-builder.html"), "w", encoding="utf-8") as f:
        f.write(render_seo_shell(
            "utm-link-builder.html",
            "Free Batch UTM Campaign Link Builder + Excel (.xlsx) Export — TableSnap",
            "Batch UTM Campaign Link Builder & Excel Exporter",
            "Generate bulk GA4 UTM tracking URLs for Reddit, X, LinkedIn, newsletters, and paid ads, then export your full tracking sheet straight to Excel (.xlsx) or CSV.",
            utm_ws, utm_js,
            "Consistent lowercase utm_source, utm_medium, and utm_campaign parameters prevent fragmented channel reports in Google Analytics 4. Export your sheet to .xlsx to share with your marketing team."
        ))


for t in DATA_TOOLS:
    with open(os.path.join(TOOLS_DIR, t["slug"]), "w", encoding="utf-8") as f:
        f.write(render_data_tool_page(t))

build_seo_interactive_tools()

all_tool_slugs = [t["slug"] for t in DATA_TOOLS] + [s for s, _, _ in SEO_TOOLS_META]
urls = [
    "https://tablesnappro.xyz/",
    "https://tablesnappro.xyz/privacy.html",
    "https://tablesnappro.xyz/siteaudit.html",
] + [f"https://tablesnappro.xyz/tools/{slug}" for slug in all_tool_slugs]

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sitemap += f"  <url><loc>{u}</loc><lastmod>2026-12-04</lastmod></url>\n"
sitemap += "</urlset>\n"

with open(os.path.join(DOCS, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap)

with open(os.path.join(DOCS, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\nSitemap: https://tablesnappro.xyz/sitemap.xml\n")

print(f"Generated {len(all_tool_slugs)} live SEO web tools + sitemap.xml ({len(urls)} URLs) + robots.txt")
