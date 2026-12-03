import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { applyCleaningPipeline, toCSV, toJSON, toMarkdown, toTSV, toXLSX } from "../src/cleaner.js";

const sample = {
  headers: [" Product ", "Price", "SKU", "Notes"],
  rows: [
    ["  MacBook Air  ", "$1,299.00", "00123", "In stock, fast"],
    ["  MacBook Air  ", "$1,299.00", "00123", "In stock, fast"],
    ["", "   ", "", ""],
    ["ThinkPad X1", "¥9,999", "00456", "Line 1\nLine 2 | Pro"]
  ]
};

// 1. Cleaning + dedupe + cleanNumbers
const cleaned = applyCleaningPipeline(sample, {
  trimWhitespace: true,
  dropEmptyRows: true,
  deduplicate: true,
  cleanNumbers: true
});
assert.equal(cleaned.headers[0], "Product");
assert.equal(cleaned.rows.length, 2, "Should drop empty row and deduplicate");
assert.equal(cleaned.rows[0][1], "1299.00", "Should strip $ and comma");
assert.equal(cleaned.rows[1][1], "9999", "Should strip ¥ and comma");
assert.equal(cleaned.rows[0][2], "00123", "Should preserve leading-zero SKU");

// 2. Row limit truncation
const limited = applyCleaningPipeline(
  { headers: ["A"], rows: Array.from({ length: 80 }, (_, i) => [String(i)]) },
  { rowLimit: 50 }
);
assert.equal(limited.rows.length, 50);
assert.equal(limited.truncated, true);
assert.equal(limited.totalCleanRows, 80);

// 3. CSV with UTF-8 BOM + proper comma quoting
const csv = toCSV(cleaned.headers, cleaned.rows);
assert.ok(csv.startsWith("\uFEFF"), "CSV should start with UTF-8 BOM");
assert.ok(csv.includes('"In stock, fast"'), "CSV should quote cells containing commas");

// 4. TSV & Markdown & JSON
const tsv = toTSV(cleaned.headers, cleaned.rows);
assert.ok(tsv.includes("MacBook Air\t1299.00"));

const md = toMarkdown(cleaned.headers, cleaned.rows);
assert.ok(md.includes("Line 1 Line 2 \\| Pro"), "Markdown should escape pipes and collapse newlines");

const jsonParsed = JSON.parse(toJSON(cleaned.headers, cleaned.rows));
assert.equal(jsonParsed.length, 2);
assert.equal(jsonParsed[0].Product, "MacBook Air");

// 5. Native OOXML .xlsx binary generation
const xlsxBytes = toXLSX(cleaned.headers, cleaned.rows, "Products");
assert.ok(xlsxBytes instanceof Uint8Array && xlsxBytes.length > 500);
// ZIP signature PK\x03\x04
assert.equal(xlsxBytes[0], 0x50);
assert.equal(xlsxBytes[1], 0x4b);
assert.equal(xlsxBytes[2], 0x03);
assert.equal(xlsxBytes[3], 0x04);

const outXlsx = path.resolve("C:/Users/Administrator/.gemini/antigravity/scratch/tablesnap-pro/tests/sample_out.xlsx");
fs.writeFileSync(outXlsx, xlsxBytes);
console.log(`ALL CORE TESTS PASSED! Generated valid .xlsx (${xlsxBytes.length} bytes) at ${outXlsx}`);
