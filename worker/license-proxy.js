/**
 * Cloudflare Worker Proxy for Creem.io License Key Activation/Validation.
 * Keeps CREEM_API_KEY strictly server-side (wrangler secret put CREEM_API_KEY).
 * Free tier handles 100,000 requests/day at $0 cost.
 */
const CREEM_BASE = "https://api.creem.io/v1/licenses";

const CORS_HEADERS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type"
};

function jsonResp(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json", ...CORS_HEADERS }
  });
}

export default {
  async fetch(request, env) {
    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: CORS_HEADERS });
    }
    if (request.method !== "POST") {
      return jsonResp({ error: "Method not allowed" }, 405);
    }

    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, "");
    let body;
    try {
      body = await request.json();
    } catch {
      return jsonResp({ error: "Invalid JSON" }, 400);
    }

    if (!env.CREEM_API_KEY) {
      return jsonResp({ error: "License service not yet configured" }, 503);
    }

    if (path === "/activate") {
      const resp = await fetch(`${CREEM_BASE}/activate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-api-key": env.CREEM_API_KEY
        },
        body: JSON.stringify({
          key: String(body.key || "").trim(),
          instance_name: String(body.instance_name || "Browser").slice(0, 64)
        })
      });
      const data = await resp.json().catch(() => ({}));
      const active = resp.ok && (data.status === "active" || Boolean(data.instance?.id));
      return jsonResp(
        active
          ? { active: true, instance_id: data.instance?.id || "", status: data.status || "active" }
          : { active: false, error: data.message || "Invalid or already exhausted license key." },
        active ? 200 : 400
      );
    }

    if (path === "/validate") {
      const resp = await fetch(`${CREEM_BASE}/validate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-api-key": env.CREEM_API_KEY
        },
        body: JSON.stringify({
          key: String(body.key || "").trim(),
          instance_id: String(body.instance_id || "").trim()
        })
      });
      const data = await resp.json().catch(() => ({}));
      return jsonResp({
        active: resp.ok && data.status === "active",
        status: data.status || (resp.ok ? "active" : "invalid")
      });
    }

    if (path === "/deactivate") {
      await fetch(`${CREEM_BASE}/deactivate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-api-key": env.CREEM_API_KEY
        },
        body: JSON.stringify({
          key: String(body.key || "").trim(),
          instance_id: String(body.instance_id || "").trim()
        })
      });
      return jsonResp({ ok: true });
    }

    return jsonResp({ error: "Not found" }, 404);
  }
};
