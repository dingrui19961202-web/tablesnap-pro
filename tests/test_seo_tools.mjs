import assert from "node:assert/strict";
import {
  parseCSV,
  parseMarkdownTable,
  parseSqlInsert,
  parseSimpleYaml,
  toJsonString,
  toSqlInsert,
  toMarkdown,
  buildXlsx
} from "../docs/tools/tool-bundle.js";

const md = parseMarkdownTable("| A | B |\n|---|---|\n| x\\|y | 42 |");
assert.equal(md.headers[0], "A");
assert.equal(md.rows[0][0], "x|y");
assert.equal(md.rows[0][1], "42");

const sql = parseSqlInsert("INSERT INTO t (id, name, val) VALUES (1, 'O''Brien', 99.5), (2, 'Test', NULL);");
assert.equal(sql.headers.join(","), "id,name,val");
assert.equal(sql.rows.length, 2);
assert.equal(sql.rows[0][1], "O'Brien");
assert.equal(sql.rows[1][2], "");

const yml = parseSimpleYaml("- name: api\n  cost: 0\n- name: db\n  cost: 10");
assert.equal(yml.rows.length, 2);
assert.equal(yml.rows[1][0], "db");

const js = JSON.parse(toJsonString(["a", "b", "c"], [["10", "true", "hi"]]));
assert.equal(js[0].a, 10);
assert.equal(js[0].b, true);

const sqOut = toSqlInsert(["id", "name"], [["1", "O'Neil"]], "users");
assert.ok(sqOut.includes("O''Neil"));
assert.ok(sqOut.includes("INSERT INTO users"));

const csvSemi = parseCSV("a;b\n1;2");
assert.equal(csvSemi.rows[0][1], "2");

const xlsx = buildXlsx(sql.headers, sql.rows, "Test");
assert.ok(xlsx.length > 500);
assert.equal(xlsx[0], 0x50);
assert.equal(xlsx[1], 0x4b);

console.log("ALL 16-TOOL ENGINE PARSERS PASSED!");
