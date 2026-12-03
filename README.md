# TableSnap Pro

One-click browser extension to extract, clean, stitch, and export any HTML table or repeating card list to **Excel (`.xlsx`)**, **UTF-8 CSV**, **Markdown**, or **JSON** — 100% locally in your browser.

- **Homepage:** https://dingrui19961202-web.github.io/tablesnap-pro/
- **Privacy Policy:** https://dingrui19961202-web.github.io/tablesnap-pro/privacy.html

## Highlights
- **HTML Tables + Modern Card Lists**: Handles `colspan`/`rowspan` tables AND modern React/Tailwind repeating `<div>` card lists.
- **Visual Element Picker**: Hover any table or list on a webpage to preview row/column counts and click to capture.
- **Built-in Data Cleaner**: Trim whitespace, drop empty rows, deduplicate, extract embedded URLs, toggle columns, and strip currency symbols into clean numbers.
- **Multi-Page Stitch Buffer**: Capture paginated lists across pages into one clean master spreadsheet.
- **Zero Server Tracking**: All extraction, cleaning, and native `.xlsx` OOXML workbook generation run strictly client-side.

## Local Development & Verification
```bash
node tests/test_core.mjs
python scripts/build_assets_and_pack.py
```
Load unpacked folder in Edge/Chrome (`edge://extensions` or `chrome://extensions` → Developer Mode → Load unpacked).
