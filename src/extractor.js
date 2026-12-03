/**
 * TableSnap Pro — In-page DOM Table & Smart Repeating List Extractor + Visual Picker.
 * Designed for injection via chrome.scripting.executeScript (self-contained, idempotent).
 */
(() => {
  if (window.__TABLESNAP_EXTRACTOR__) return;

  function isVisible(el) {
    if (!el || el.nodeType !== 1) return false;
    const style = window.getComputedStyle(el);
    if (style.display === "none" || style.visibility === "hidden" || parseFloat(style.opacity) === 0) {
      return false;
    }
    const rect = el.getBoundingClientRect();
    return rect.width > 10 && rect.height > 10;
  }

  function normText(str) {
    return String(str || "").replace(/\u00a0/g, " ").replace(/\s+/g, " ").trim();
  }

  function extractCellContent(cell, includeLinks) {
    const text = normText(cell.innerText || cell.textContent || "");
    if (!includeLinks) return { text, link: "" };
    const a = cell.querySelector("a[href]");
    const link = a && a.href && !a.href.startsWith("javascript:") ? a.href : "";
    return { text, link };
  }

  function parseHtmlTable(table, includeLinks = false) {
    const rawTrs = Array.from(table.querySelectorAll("tr")).filter((tr) => {
      // Skip rows belonging to nested tables
      return tr.closest("table") === table && isVisible(tr);
    });
    if (rawTrs.length < 2) return null;

    // Expand colspan & rowspan onto a 2D grid
    const grid = [];
    const linkGrid = [];

    for (let r = 0; r < rawTrs.length; r++) {
      if (!grid[r]) grid[r] = [];
      if (!linkGrid[r]) linkGrid[r] = [];
      const cells = Array.from(rawTrs[r].children).filter(
        (c) => c.tagName === "TD" || c.tagName === "TH"
      );
      let cIdx = 0;
      for (const cell of cells) {
        while (grid[r][cIdx] !== undefined) cIdx++;
        const colspan = Math.max(1, Math.min(20, parseInt(cell.getAttribute("colspan") || "1", 10) || 1));
        const rowspan = Math.max(1, Math.min(50, parseInt(cell.getAttribute("rowspan") || "1", 10) || 1));
        const { text, link } = extractCellContent(cell, includeLinks);

        for (let dr = 0; dr < rowspan; dr++) {
          if (!grid[r + dr]) grid[r + dr] = [];
          if (!linkGrid[r + dr]) linkGrid[r + dr] = [];
          for (let dc = 0; dc < colspan; dc++) {
            grid[r + dr][cIdx + dc] = dr === 0 && dc === 0 ? text : (dc === 0 ? text : "");
            linkGrid[r + dr][cIdx + dc] = dr === 0 && dc === 0 ? link : "";
          }
        }
        cIdx += colspan;
      }
    }

    const colCount = grid.reduce((m, row) => Math.max(m, row.length), 0);
    if (colCount < 2) return null;

    // Normalize row lengths
    for (let r = 0; r < grid.length; r++) {
      while (grid[r].length < colCount) grid[r].push("");
      while (linkGrid[r].length < colCount) linkGrid[r].push("");
    }

    // Decide header row
    const firstTr = rawTrs[0];
    const hasTh = firstTr && firstTr.querySelectorAll("th").length >= Math.ceil(colCount / 2);
    const inThead = firstTr && firstTr.closest("thead") !== null;
    let headers;
    let bodyRows;
    let bodyLinks;

    if (hasTh || inThead || grid.length >= 2) {
      headers = grid[0].map((h, i) => h || `Column ${i + 1}`);
      bodyRows = grid.slice(1);
      bodyLinks = linkGrid.slice(1);
    } else {
      headers = Array.from({ length: colCount }, (_, i) => `Column ${i + 1}`);
      bodyRows = grid;
      bodyLinks = linkGrid;
    }

    if (includeLinks) {
      // Append link columns only for columns that actually contain links
      const extraColIndices = [];
      for (let c = 0; c < colCount; c++) {
        if (bodyLinks.some((row) => row[c])) {
          extraColIndices.push(c);
        }
      }
      if (extraColIndices.length > 0) {
        const newHeaders = [...headers];
        for (const c of extraColIndices) {
          newHeaders.push(`${headers[c]} (URL)`);
        }
        const newRows = bodyRows.map((row, rIdx) => {
          const out = [...row];
          for (const c of extraColIndices) {
            out.push((bodyLinks[rIdx] && bodyLinks[rIdx][c]) || "");
          }
          return out;
        });
        headers = newHeaders;
        bodyRows = newRows;
      }
    }

    if (bodyRows.length === 0) return null;

    const caption = normText(table.querySelector("caption")?.innerText || "");
    const label = caption || headers.slice(0, 3).join(" · ").slice(0, 48) || "HTML Table";

    return {
      kind: "table",
      label,
      headers,
      rows: bodyRows
    };
  }

  function childSignature(el) {
    const tag = el.tagName;
    const cls = Array.from(el.classList || [])
      .filter((c) => !/^(active|selected|hover|focus|is-|has-|open|odd|even|first|last)/.test(c))
      .slice(0, 3)
      .sort()
      .join(".");
    return `${tag}:${cls}`;
  }

  function extractCardFields(item, includeLinks) {
    // Walk leaf-like visible text blocks inside a card/list item
    const fields = [];
    const seenTexts = new Set();

    const walker = document.createTreeWalker(item, NodeFilter.SHOW_ELEMENT, {
      acceptNode(node) {
        if (["SCRIPT", "STYLE", "NOSCRIPT", "SVG", "PATH", "BUTTON"].includes(node.tagName)) {
          return NodeFilter.FILTER_REJECT;
        }
        return NodeFilter.FILTER_ACCEPT;
      }
    });

    let cur = walker.nextNode();
    while (cur && fields.length < 10) {
      // Only take elements that have direct non-empty text nodes (leaf text containers)
      const directText = Array.from(cur.childNodes)
        .filter((n) => n.nodeType === 3)
        .map((n) => normText(n.textContent))
        .filter(Boolean)
        .join(" ");

      if (directText && directText.length >= 1 && !seenTexts.has(directText)) {
        seenTexts.add(directText);
        fields.push(directText);
      }
      cur = walker.nextNode();
    }

    let primaryLink = "";
    if (includeLinks) {
      const a = item.querySelector("a[href]");
      if (a && a.href && !a.href.startsWith("javascript:")) {
        primaryLink = a.href;
      }
    }

    return { fields, primaryLink };
  }

  function parseRepeatingList(container, groupChildren, includeLinks = false) {
    if (groupChildren.length < 3) return null;

    const extracted = groupChildren.map((child) => extractCardFields(child, includeLinks));
    const maxFields = extracted.reduce((m, e) => Math.max(m, e.fields.length), 0);
    if (maxFields < 2) return null;

    const colCount = Math.min(maxFields, 8);
    const hasLinks = includeLinks && extracted.some((e) => e.primaryLink);

    const headers = Array.from({ length: colCount }, (_, i) => (i === 0 ? "Title / Field 1" : `Field ${i + 1}`));
    if (hasLinks) headers.push("Link URL");

    const rows = extracted.map((e) => {
      const row = Array.from({ length: colCount }, (_, i) => e.fields[i] || "");
      if (hasLinks) row.push(e.primaryLink || "");
      return row;
    });

    // Reject noisy nav bars where every item is just 1-word menu text
    const avgChars = rows.reduce((acc, r) => acc + r.join("").length, 0) / rows.length;
    if (avgChars < 12) return null;

    const firstTitle = (rows[0][0] || "Repeating List").slice(0, 42);
    return {
      kind: "list",
      label: `List: ${firstTitle}`,
      headers,
      rows
    };
  }

  function detectAllDatasets(includeLinks = false) {
    const datasets = [];
    const seenElements = new WeakSet();

    // 1. Detect all visible HTML <table> elements
    const tables = Array.from(document.querySelectorAll("table")).filter(isVisible);
    tables.forEach((table, idx) => {
      const parsed = parseHtmlTable(table, includeLinks);
      if (parsed) {
        const id = `table-${idx}`;
        table.dataset.tablesnapId = id;
        seenElements.add(table);
        datasets.push({
          id,
          kind: "table",
          label: parsed.label,
          rowCount: parsed.rows.length,
          colCount: parsed.headers.length,
          headers: parsed.headers,
          rows: parsed.rows
        });
      }
    });

    // 2. Smart repeating card/grid list detection (Pro capability)
    const containers = Array.from(document.querySelectorAll("main, section, ul, ol, div"))
      .filter((el) => {
        if (!isVisible(el) || el.closest("nav, header, footer, table")) return false;
        const kids = el.children.length;
        return kids >= 3 && kids <= 250;
      });

    let listIdx = 0;
    const pickedRoots = [];

    for (const container of containers) {
      if (listIdx >= 12) break;
      if (pickedRoots.some((r) => r.contains(container) || container.contains(r))) continue;

      const visibleKids = Array.from(container.children).filter(
        (c) => isVisible(c) && !["SCRIPT", "STYLE", "TEMPLATE"].includes(c.tagName)
      );
      if (visibleKids.length < 3) continue;

      // Group children by structural signature
      const groups = new Map();
      for (const kid of visibleKids) {
        const sig = childSignature(kid);
        if (!groups.has(sig)) groups.set(sig, []);
        groups.get(sig).push(kid);
      }

      let bestGroup = [];
      for (const g of groups.values()) {
        if (g.length > bestGroup.length) bestGroup = g;
      }

      if (bestGroup.length >= 3 && bestGroup.length >= visibleKids.length * 0.5) {
        const parsed = parseRepeatingList(container, bestGroup, includeLinks);
        if (parsed) {
          const id = `list-${listIdx++}`;
          container.dataset.tablesnapId = id;
          pickedRoots.push(container);
          datasets.push({
            id,
            kind: "list",
            label: parsed.label,
            rowCount: parsed.rows.length,
            colCount: parsed.headers.length,
            headers: parsed.headers,
            rows: parsed.rows
          });
        }
      }
    }

    return {
      pageTitle: document.title || location.hostname,
      pageUrl: location.href,
      datasets
    };
  }

  function highlightElementById(id) {
    removeHighlights();
    if (!id) return;
    const el = document.querySelector(`[data-tablesnap-id="${CSS.escape(id)}"]`);
    if (!el) return;
    el.scrollIntoView({ behavior: "smooth", block: "center" });
    const rect = el.getBoundingClientRect();
    const box = document.createElement("div");
    box.id = "__tablesnap_highlight__";
    Object.assign(box.style, {
      position: "fixed",
      left: `${Math.max(0, rect.left - 3)}px`,
      top: `${Math.max(0, rect.top - 3)}px`,
      width: `${Math.min(window.innerWidth, rect.width + 6)}px`,
      height: `${Math.min(window.innerHeight, rect.height + 6)}px`,
      border: "2.5px solid #10b981",
      background: "rgba(16, 185, 129, 0.08)",
      borderRadius: "6px",
      zIndex: "2147483646",
      pointerEvents: "none",
      transition: "all 0.15s ease"
    });
    document.body.appendChild(box);
    setTimeout(removeHighlights, 2200);
  }

  function removeHighlights() {
    const old = document.getElementById("__tablesnap_highlight__");
    if (old) old.remove();
  }

  function startVisualPicker(includeLinks = false) {
    removeHighlights();
    if (window.__TABLESNAP_PICKER_CLEANUP__) {
      window.__TABLESNAP_PICKER_CLEANUP__();
    }

    const overlay = document.createElement("div");
    overlay.id = "__tablesnap_picker_box__";
    Object.assign(overlay.style, {
      position: "fixed",
      border: "2.5px solid #0d9488",
      background: "rgba(13, 148, 136, 0.12)",
      borderRadius: "6px",
      zIndex: "2147483647",
      pointerEvents: "none",
      display: "none"
    });

    const badge = document.createElement("div");
    badge.id = "__tablesnap_picker_badge__";
    Object.assign(badge.style, {
      position: "fixed",
      top: "12px",
      right: "16px",
      background: "#0f172a",
      color: "#f8fafc",
      fontFamily: "system-ui, -apple-system, sans-serif",
      fontSize: "13px",
      fontWeight: "600",
      padding: "10px 14px",
      borderRadius: "10px",
      boxShadow: "0 10px 30px rgba(0,0,0,0.3)",
      border: "1px solid #14b8a6",
      zIndex: "2147483647",
      pointerEvents: "none"
    });
    badge.textContent = "TableSnap Picker: Hover a table or list & click to capture (ESC to cancel)";

    document.body.appendChild(overlay);
    document.body.appendChild(badge);

    let currentTarget = null;
    let currentParsed = null;

    function findBestSnappable(node) {
      let cur = node;
      while (cur && cur !== document.body && cur !== document.documentElement) {
        if (cur.tagName === "TABLE") {
          const p = parseHtmlTable(cur, includeLinks);
          if (p) return { el: cur, parsed: p };
        }
        if (cur.parentElement && cur.parentElement.children.length >= 3) {
          const kids = Array.from(cur.parentElement.children).filter(isVisible);
          const sig = childSignature(cur);
          const same = kids.filter((k) => childSignature(k) === sig);
          if (same.length >= 3) {
            const p = parseRepeatingList(cur.parentElement, same, includeLinks);
            if (p) return { el: cur.parentElement, parsed: p };
          }
        }
        cur = cur.parentElement;
      }
      return null;
    }

    function onMove(e) {
      const hit = findBestSnappable(e.target);
      if (hit) {
        currentTarget = hit.el;
        currentParsed = hit.parsed;
        const r = hit.el.getBoundingClientRect();
        Object.assign(overlay.style, {
          display: "block",
          left: `${Math.max(0, r.left - 2)}px`,
          top: `${Math.max(0, r.top - 2)}px`,
          width: `${Math.min(window.innerWidth, r.width + 4)}px`,
          height: `${Math.min(window.innerHeight, r.height + 4)}px`
        });
        badge.textContent = `Click to Snap ${hit.parsed.kind.toUpperCase()} • ${hit.parsed.rows.length} rows × ${hit.parsed.headers.length} cols (ESC to cancel)`;
      } else {
        currentTarget = null;
        currentParsed = null;
        overlay.style.display = "none";
        badge.textContent = "TableSnap Picker: Move over a table or repeating list (ESC to cancel)";
      }
    }

    function cleanup() {
      document.removeEventListener("mousemove", onMove, true);
      document.removeEventListener("click", onClick, true);
      document.removeEventListener("keydown", onKey, true);
      overlay.remove();
      badge.remove();
      window.__TABLESNAP_PICKER_CLEANUP__ = null;
    }

    function onClick(e) {
      e.preventDefault();
      e.stopPropagation();
      if (currentParsed) {
        const picked = {
          id: `picked-${Date.now()}`,
          kind: currentParsed.kind,
          label: currentParsed.label,
          rowCount: currentParsed.rows.length,
          colCount: currentParsed.headers.length,
          headers: currentParsed.headers,
          rows: currentParsed.rows,
          pageTitle: document.title || location.hostname,
          pageUrl: location.href
        };
        chrome.storage.local.set({ tablesnap_last_picked: picked });
        badge.textContent = `✓ Captured ${picked.rowCount} rows! Open TableSnap icon to export.`;
        setTimeout(cleanup, 1200);
      } else {
        cleanup();
      }
    }

    function onKey(e) {
      if (e.key === "Escape") cleanup();
    }

    window.__TABLESNAP_PICKER_CLEANUP__ = cleanup;
    document.addEventListener("mousemove", onMove, true);
    document.addEventListener("click", onClick, true);
    document.addEventListener("keydown", onKey, true);
  }

  window.__TABLESNAP_EXTRACTOR__ = {
    detectAllDatasets,
    highlightElementById,
    startVisualPicker
  };
})();
