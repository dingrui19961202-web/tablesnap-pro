/**
 * Data cleaning & export formatters for TableSnap Pro.
 */
import { buildXlsxBytes } from "./xlsx-builder.js";

export function cleanCell(val, opts = {}) {
  let s = String(val ?? "");
  if (opts.trimWhitespace !== false) {
    s = s.replace(/\u00a0/g, " ").replace(/\s+/g, " ").trim();
  }
  if (opts.cleanNumbers) {
    // Convert currency/comma numbers like "$1,299.50" or "¥2,400" or "42.5%" cleanly when cell is purely numeric-like
    const stripped = s.replace(/^[£€$¥₹₩]\s*/, "").replace(/,/g, "").replace(/\s*%$/, "").trim();
    if (/^-?\d+(\.\d+)?$/.test(stripped) && s.length <= 24) {
      s = stripped;
    }
  }
  return s;
}

export function applyCleaningPipeline(dataset, opts = {}) {
  const {
    selectedCols = null,
    trimWhitespace = true,
    dropEmptyRows = true,
    deduplicate = false,
    cleanNumbers = false,
    rowLimit = Infinity
  } = opts;

  const rawHeaders = dataset.headers || [];
  const rawRows = dataset.rows || [];

  const colIndices = selectedCols && selectedCols.length
    ? selectedCols.filter((i) => i >= 0 && i < rawHeaders.length)
    : rawHeaders.map((_, i) => i);

  const headers = colIndices.map((i) => cleanCell(rawHeaders[i], { trimWhitespace }));

  const seen = new Set();
  const rows = [];

  for (const r of rawRows) {
    const projected = colIndices.map((i) =>
      cleanCell((r && r[i]) ?? "", { trimWhitespace, cleanNumbers })
    );

    if (dropEmptyRows && projected.every((c) => c === "")) {
      continue;
    }

    if (deduplicate) {
      const sig = JSON.stringify(projected);
      if (seen.has(sig)) continue;
      seen.add(sig);
    }

    rows.push(projected);
  }

  const totalCleanRows = rows.length;
  const truncated = totalCleanRows > rowLimit;
  const finalRows = truncated ? rows.slice(0, rowLimit) : rows;

  return {
    headers,
    rows: finalRows,
    totalCleanRows,
    truncated
  };
}

export function toCSV(headers, rows) {
  const esc = (v) => {
    const s = String(v ?? "");
    if (/[",\r\n]/.test(s)) {
      return `"${s.replace(/"/g, '""')}"`;
    }
    return s;
  };
  const lines = [headers.map(esc).join(",")];
  for (const r of rows) {
    lines.push(r.map(esc).join(","));
  }
  // UTF-8 BOM ensures Microsoft Excel opens Chinese/Unicode without mojibake
  return "\uFEFF" + lines.join("\r\n");
}

export function toTSV(headers, rows) {
  const esc = (v) => String(v ?? "").replace(/\t/g, " ").replace(/\r?\n/g, " ");
  const lines = [headers.map(esc).join("\t")];
  for (const r of rows) {
    lines.push(r.map(esc).join("\t"));
  }
  return lines.join("\n");
}

export function toMarkdown(headers, rows) {
  const esc = (v) => String(v ?? "").replace(/\|/g, "\\|").replace(/\r?\n/g, " ");
  const hLine = "| " + headers.map(esc).join(" | ") + " |";
  const sep = "| " + headers.map(() => "---").join(" | ") + " |";
  const body = rows.map((r) => "| " + r.map(esc).join(" | ") + " |");
  return [hLine, sep, ...body].join("\n");
}

export function toJSON(headers, rows) {
  const uniqueKeys = [];
  const counts = {};
  for (let i = 0; i < headers.length; i++) {
    const base = headers[i] || `col_${i + 1}`;
    counts[base] = (counts[base] || 0) + 1;
    uniqueKeys.push(counts[base] === 1 ? base : `${base}_${counts[base]}`);
  }
  const objects = rows.map((r) => {
    const obj = {};
    for (let i = 0; i < uniqueKeys.length; i++) {
      obj[uniqueKeys[i]] = r[i] ?? "";
    }
    return obj;
  });
  return JSON.stringify(objects, null, 2);
}

export function toXLSX(headers, rows, sheetName = "TableSnap") {
  return buildXlsxBytes(headers, rows, sheetName);
}
