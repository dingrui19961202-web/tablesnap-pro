/**
 * Shared client-side converter & cleaner engine for TableSnap Studio free SEO web tools.
 * 100% local in browser, zero external servers.
 */
const CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let i = 0; i < 256; i++) {
    let c = i;
    for (let k = 0; k < 8; k++) c = (c & 1) ? (0xedb88320 ^ (c >>> 1)) : (c >>> 1);
    t[i] = c >>> 0;
  }
  return t;
})();

function crc32(bytes) {
  let crc = 0xffffffff;
  for (let i = 0; i < bytes.length; i++) crc = CRC_TABLE[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}
function encUTF8(s) { return new TextEncoder().encode(s); }
function xmlEsc(v) {
  return String(v ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")
    .replace(/"/g,"&quot;").replace(/'/g,"&apos;").replace(/[\x00-\x08\x0B\x0C\x0E-\x1F]/g,"");
}
function colLetter(idx) {
  let l = "", n = idx + 1;
  while (n > 0) { const r = (n - 1) % 26; l = String.fromCharCode(65 + r) + l; n = Math.floor((n - 1) / 26); }
  return l;
}
function isNum(v) {
  if (typeof v === "number") return Number.isFinite(v);
  const s = String(v ?? "").trim();
  if (!s || s.length > 15 || /^0\d+/.test(s)) return false;
  return /^-?\d+(\.\d+)?$/.test(s);
}

export function buildXlsx(headers, rows, sheetName = "Sheet1") {
  const all = [headers, ...rows];
  const widths = headers.map((h, ci) => {
    let m = Math.max(10, String(h ?? "").length + 3);
    for (let r = 0; r < Math.min(rows.length, 200); r++) {
      m = Math.max(m, Math.min(50, String((rows[r] && rows[r][ci]) ?? "").length + 2));
    }
    return m;
  });
  const colsXml = widths.map((w, i) => `<col min="${i+1}" max="${i+1}" width="${w.toFixed(1)}" customWidth="1"/>`).join("");
  const rowXml = all.map((row, ri) => {
    const rNum = ri + 1, isH = ri === 0;
    const cells = headers.map((_, ci) => {
      const raw = (row && row[ci]) ?? "";
      const ref = `${colLetter(ci)}${rNum}`;
      if (!isH && isNum(raw)) return `<c r="${ref}"><v>${Number(String(raw).trim())}</v></c>`;
      return `<c r="${ref}" t="inlineStr"${isH ? ' s="1"' : ""}><is><t xml:space="preserve">${xmlEsc(raw)}</t></is></c>`;
    }).join("");
    return `<row r="${rNum}">${cells}</row>`;
  }).join("");

  const files = [
    { name: "[Content_Types].xml", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/></Types>` },
    { name: "_rels/.rels", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>` },
    { name: "xl/workbook.xml", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="${xmlEsc(sheetName)}" sheetId="1" r:id="rId1"/></sheets></workbook>` },
    { name: "xl/_rels/workbook.xml.rels", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>` },
    { name: "xl/styles.xml", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF0F766E"/><bgColor indexed="64"/></patternFill></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1"/></cellXfs></styleSheet>` },
    { name: "xl/worksheets/sheet1.xml", data: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>${colsXml}</cols><sheetData>${rowXml}</sheetData></worksheet>` }
  ];

  const localParts = [], centralParts = [];
  let offset = 0;
  for (const f of files) {
    const nb = encUTF8(f.name), db = encUTF8(f.data), crc = crc32(db), sz = db.length;
    const loc = new Uint8Array(30 + nb.length), lv = new DataView(loc.buffer);
    lv.setUint32(0, 0x04034b50, true); lv.setUint16(4, 20, true); lv.setUint16(6, 0x0800, true);
    lv.setUint16(12, 0x5421, true); lv.setUint32(14, crc, true); lv.setUint32(18, sz, true);
    lv.setUint32(22, sz, true); lv.setUint16(26, nb.length, true); loc.set(nb, 30);
    localParts.push(loc, db);

    const cen = new Uint8Array(46 + nb.length), cv = new DataView(cen.buffer);
    cv.setUint32(0, 0x02014b50, true); cv.setUint16(4, 20, true); cv.setUint16(6, 20, true);
    cv.setUint16(8, 0x0800, true); cv.setUint16(14, 0x5421, true); cv.setUint32(16, crc, true);
    cv.setUint32(20, sz, true); cv.setUint32(24, sz, true); cv.setUint16(28, nb.length, true);
    cv.setUint32(42, offset, true); cen.set(nb, 46);
    centralParts.push(cen);
    offset += loc.length + sz;
  }
  const cSz = centralParts.reduce((a, b) => a + b.length, 0);
  const eocd = new Uint8Array(22), ev = new DataView(eocd.buffer);
  ev.setUint32(0, 0x06054b50, true); ev.setUint16(8, files.length, true);
  ev.setUint16(10, files.length, true); ev.setUint32(12, cSz, true); ev.setUint32(16, offset, true);
  const out = new Uint8Array(offset + cSz + 22);
  let pos = 0;
  for (const p of [...localParts, ...centralParts, eocd]) { out.set(p, pos); pos += p.length; }
  return out;
}

export function parseCSV(text) {
  const s = text.replace(/^\uFEFF/, "").trim();
  if (!s) return { headers: [], rows: [] };
  const firstLine = s.split(/\r?\n/)[0] || "";
  const tabCount = firstLine.split("\t").length;
  const commaCount = firstLine.split(",").length;
  const semiCount = firstLine.split(";").length;
  const delim = tabCount >= commaCount && tabCount > 1 ? "\t" : (semiCount > commaCount && semiCount > 1 ? ";" : ",");
  const rows = [];
  let row = [], cell = "", inQuotes = false;
  for (let i = 0; i < s.length; i++) {
    const ch = s[i], nx = s[i + 1];
    if (inQuotes) {
      if (ch === '"' && nx === '"') { cell += '"'; i++; }
      else if (ch === '"') inQuotes = false;
      else cell += ch;
    } else {
      if (ch === '"') inQuotes = true;
      else if (ch === delim) { row.push(cell); cell = ""; }
      else if (ch === "\r" && nx === "\n") { row.push(cell); rows.push(row); row = []; cell = ""; i++; }
      else if (ch === "\n") { row.push(cell); rows.push(row); row = []; cell = ""; }
      else cell += ch;
    }
  }
  if (cell !== "" || row.length > 0) { row.push(cell); rows.push(row); }
  const maxC = rows.reduce((m, r) => Math.max(m, r.length), 0);
  const norm = rows.map((r) => { const x = [...r]; while (x.length < maxC) x.push(""); return x; });
  return { headers: norm[0] || [], rows: norm.slice(1) };
}

export function parseHtmlTable(html) {
  const doc = new DOMParser().parseFromString(html, "text/html");
  const table = doc.querySelector("table");
  if (!table) throw new Error("No <table> element found in the pasted HTML.");
  const trs = Array.from(table.querySelectorAll("tr"));
  const grid = trs.map((tr) =>
    Array.from(tr.children)
      .filter((c) => c.tagName === "TD" || c.tagName === "TH")
      .map((c) => (c.textContent || "").replace(/\s+/g, " ").trim())
  ).filter((r) => r.length > 0);
  if (grid.length === 0) throw new Error("Table has no rows.");
  const maxC = grid.reduce((m, r) => Math.max(m, r.length), 0);
  const norm = grid.map((r) => { const x = [...r]; while (x.length < maxC) x.push(""); return x; });
  return { headers: norm[0], rows: norm.slice(1) };
}

function flattenObj(obj, prefix = "", out = {}) {
  for (const [k, v] of Object.entries(obj || {})) {
    const key = prefix ? `${prefix}.${k}` : k;
    if (v && typeof v === "object" && !Array.isArray(v)) flattenObj(v, key, out);
    else if (Array.isArray(v)) out[key] = v.map((x) => (typeof x === "object" ? JSON.stringify(x) : String(x))).join("; ");
    else out[key] = v ?? "";
  }
  return out;
}

export function parseJsonToTable(text) {
  const parsed = JSON.parse(text);
  const arr = Array.isArray(parsed)
    ? parsed
    : (Object.values(parsed).find((v) => Array.isArray(v)) || [parsed]);
  const flat = arr.map((item) => (item && typeof item === "object" ? flattenObj(item) : { value: item }));
  const keySet = new Set();
  flat.forEach((o) => Object.keys(o).forEach((k) => keySet.add(k)));
  const headers = Array.from(keySet);
  const rows = flat.map((o) => headers.map((h) => String(o[h] ?? "")));
  return { headers, rows };
}

export function parseMarkdownTable(text) {
  const lines = text.trim().split(/\r?\n/).map((l) => l.trim()).filter((l) => l.includes("|"));
  if (lines.length < 2) throw new Error("Paste a Markdown table with at least a header row and separator row (|---|---|).");
  const splitRow = (line) => {
    const stripped = line.replace(/^\|/, "").replace(/\|$/, "");
    const cells = [];
    let cur = "";
    for (let i = 0; i < stripped.length; i++) {
      if (stripped[i] === "\\" && stripped[i + 1] === "|") { cur += "|"; i++; }
      else if (stripped[i] === "|") { cells.push(cur.trim()); cur = ""; }
      else cur += stripped[i];
    }
    cells.push(cur.trim());
    return cells;
  };
  const isSep = (cells) => cells.every((c) => /^:?-{2,}:?$/.test(c.replace(/\s+/g, "")));
  const parsed = lines.map(splitRow);
  const headers = parsed[0];
  const dataRows = parsed.slice(1).filter((r) => !isSep(r));
  const maxC = Math.max(headers.length, ...dataRows.map((r) => r.length));
  const pad = (r) => { const x = [...r]; while (x.length < maxC) x.push(""); return x; };
  return { headers: pad(headers), rows: dataRows.map(pad) };
}

export function parseSqlInsert(text) {
  const headers = [];
  const rows = [];
  const stmtRe = /INSERT\s+INTO\s+[`"\[]?[\w.\-]+[`"\]]?\s*(?:\(([^)]+)\))?\s*VALUES\s*([\s\S]*?)(?:;|$)/gi;
  let m;
  while ((m = stmtRe.exec(text)) !== null) {
    if (m[1] && headers.length === 0) {
      m[1].split(",").forEach((c) => headers.push(c.trim().replace(/^[`"\[]|[`"\]]$/g, "")));
    }
    const valBlock = m[2];
    let i = 0;
    while (i < valBlock.length) {
      if (valBlock[i] === "(") {
        i++;
        const row = [];
        let cur = "", inStr = false, quote = "";
        while (i < valBlock.length) {
          const ch = valBlock[i];
          if (inStr) {
            if (ch === quote && valBlock[i + 1] === quote) { cur += quote; i += 2; continue; }
            if (ch === "\\" && i + 1 < valBlock.length) { cur += valBlock[i + 1]; i += 2; continue; }
            if (ch === quote) { inStr = false; i++; continue; }
            cur += ch; i++;
          } else {
            if (ch === "'" || ch === '"') { inStr = true; quote = ch; i++; continue; }
            if (ch === ",") { row.push(cur.trim() === "NULL" ? "" : cur.trim()); cur = ""; i++; continue; }
            if (ch === ")") { row.push(cur.trim() === "NULL" ? "" : cur.trim()); i++; break; }
            cur += ch; i++;
          }
        }
        if (row.length) rows.push(row);
      } else {
        i++;
      }
    }
  }
  if (!rows.length) throw new Error("No SQL INSERT INTO ... VALUES (...) statements found.");
  const maxC = Math.max(headers.length, ...rows.map((r) => r.length));
  while (headers.length < maxC) headers.push(`col_${headers.length + 1}`);
  const normRows = rows.map((r) => { const x = [...r]; while (x.length < maxC) x.push(""); return x; });
  return { headers, rows: normRows };
}

export function parseXmlToTable(text) {
  const doc = new DOMParser().parseFromString(text.trim(), "application/xml");
  if (doc.querySelector("parsererror")) throw new Error("Invalid XML syntax. Check opening and closing tags.");
  const root = doc.documentElement;
  let records = Array.from(root.children);
  if (records.length === 1 && records[0].children.length > 0) {
    records = Array.from(records[0].children);
  }
  if (!records.length) throw new Error("No repeating child elements found in XML.");
  const flat = records.map((el) => {
    const obj = {};
    for (const attr of Array.from(el.attributes || [])) obj[`@${attr.name}`] = attr.value;
    const walk = (node, pfx = "") => {
      const kids = Array.from(node.children || []);
      if (!kids.length) {
        const k = pfx || node.tagName;
        obj[k] = (node.textContent || "").trim();
      } else {
        for (const kEl of kids) {
          const key = pfx ? `${pfx}.${kEl.tagName}` : kEl.tagName;
          for (const a of Array.from(kEl.attributes || [])) obj[`${key}@${a.name}`] = a.value;
          if (kEl.children.length) walk(kEl, key);
          else obj[key] = (kEl.textContent || "").trim();
        }
      }
    };
    walk(el, "");
    return obj;
  });
  const keySet = new Set();
  flat.forEach((o) => Object.keys(o).forEach((k) => keySet.add(k)));
  const headers = Array.from(keySet);
  const rows = flat.map((o) => headers.map((h) => String(o[h] ?? "")));
  return { headers, rows };
}

export function parseSimpleYaml(text) {
  const lines = text.split(/\r?\n/).filter((l) => l.trim() && !l.trim().startsWith("#"));
  const items = [];
  let current = null;
  const unquote = (v) => {
    const s = v.trim();
    if ((s.startsWith('"') && s.endsWith('"')) || (s.startsWith("'") && s.endsWith("'"))) return s.slice(1, -1);
    return s;
  };
  for (const rawLine of lines) {
    const line = rawLine.replace(/\t/g, "  ");
    const listMatch = line.match(/^\s*-\s+([^:]+):\s*(.*)$/);
    if (listMatch) {
      if (current) items.push(current);
      current = { [listMatch[1].trim()]: unquote(listMatch[2]) };
      continue;
    }
    const bareItem = line.match(/^\s*-\s+(.*)$/);
    if (bareItem) {
      if (current) items.push(current);
      current = { value: unquote(bareItem[1]) };
      continue;
    }
    const kv = line.match(/^\s*([^:]+):\s*(.*)$/);
    if (kv) {
      if (!current) current = {};
      if (kv[2].trim() === "" && !line.startsWith(" ")) continue;
      current[kv[1].trim()] = unquote(kv[2]);
    }
  }
  if (current) items.push(current);
  if (!items.length) throw new Error("Paste a YAML list of objects (e.g., '- name: Alice').");
  const keySet = new Set();
  items.forEach((o) => Object.keys(o).forEach((k) => keySet.add(k)));
  const headers = Array.from(keySet);
  const rows = items.map((o) => headers.map((h) => String(o[h] ?? "")));
  return { headers, rows };
}

export function cleanTable(headers, rows, opts = {}) {
  const { trim = true, dropEmpty = true, dedupe = false, cleanNumbers = false } = opts;
  const cleanCell = (v) => {
    let s = String(v ?? "");
    if (trim) s = s.replace(/\u00a0/g, " ").replace(/\s+/g, " ").trim();
    if (cleanNumbers) {
      const st = s.replace(/^[£€$¥₹₩]\s*/, "").replace(/,/g, "").replace(/\s*%$/, "").trim();
      if (/^-?\d+(\.\d+)?$/.test(st) && s.length <= 24) s = st;
    }
    return s;
  };
  const h = headers.map((x) => cleanCell(x));
  const seen = new Set();
  const out = [];
  for (const r of rows) {
    const nr = r.map(cleanCell);
    if (dropEmpty && nr.every((c) => c === "")) continue;
    if (dedupe) { const sig = JSON.stringify(nr); if (seen.has(sig)) continue; seen.add(sig); }
    out.push(nr);
  }
  return { headers: h, rows: out };
}

export function toCSV(headers, rows) {
  const esc = (v) => { const s = String(v ?? ""); return /[",\r\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s; };
  return "\uFEFF" + [headers.map(esc).join(","), ...rows.map((r) => r.map(esc).join(","))].join("\r\n");
}

export function toMarkdown(headers, rows) {
  const esc = (v) => String(v ?? "").replace(/\|/g, "\\|").replace(/\r?\n/g, " ");
  return [
    "| " + headers.map(esc).join(" | ") + " |",
    "| " + headers.map(() => "---").join(" | ") + " |",
    ...rows.map((r) => "| " + r.map(esc).join(" | ") + " |")
  ].join("\n");
}

export function toJsonString(headers, rows, autoType = true) {
  const objs = rows.map((r) => {
    const o = {};
    headers.forEach((h, i) => {
      const val = r[i] ?? "";
      if (autoType) {
        if (val === "true") o[h] = true;
        else if (val === "false") o[h] = false;
        else if (isNum(val)) o[h] = Number(val);
        else o[h] = val;
      } else {
        o[h] = val;
      }
    });
    return o;
  });
  return JSON.stringify(objs, null, 2);
}

export function toSqlInsert(headers, rows, tableName = "imported_data") {
  const safeTable = tableName.replace(/[^a-zA-Z0-9_]/g, "_") || "imported_data";
  const cols = headers.map((h) => `"${String(h).replace(/[^a-zA-Z0-9_]/g, "_")}"`).join(", ");
  const lines = rows.map((r) => {
    const vals = headers.map((_, i) => {
      const v = String(r[i] ?? "");
      if (v === "") return "NULL";
      if (isNum(v)) return v.trim();
      return `'${v.replace(/'/g, "''")}'`;
    }).join(", ");
    return `INSERT INTO ${safeTable} (${cols}) VALUES (${vals});`;
  });
  return lines.join("\n");
}

export function downloadFile(content, filename, mime) {
  const blob = content instanceof Uint8Array ? new Blob([content], { type: mime }) : new Blob([content], { type: mime });
  const u = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = u; a.download = filename; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(u), 1500);
}
