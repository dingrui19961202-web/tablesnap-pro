/**
 * Cloudflare Worker Proxy for Creem.io License Key Activation/Validation.
 * Keeps CREEM_API_KEY strictly server-side (wrangler secret put CREEM_API_KEY).
 * Free tier handles 100,000 requests/day at $0 cost.
 */
const CREEM_BASE = "https://api.creem.io/v1/licenses";
const CREEM_CHECKOUTS = "https://api.creem.io/v1/checkouts";
const ALL_ACCESS_PRODUCT_ID = "prod_6e65iaefnTEux23nBBGNTg";
const LAUNCH_DISCOUNT_CODE = "DEV999";
const FALLBACK_PRODUCT_URL = "https://www.creem.io/product/prod_6e65iaefnTEux23nBBGNTg";

const CORS_HEADERS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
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
    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, "");

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: CORS_HEADERS });
    }
    if (request.method === "GET" && (path === "" || path === "/health")) {
      return jsonResp({
        ok: true,
        service: "tablesnap-license",
        configured: Boolean(env.CREEM_API_KEY)
      });
    }
    if (request.method === "GET" && (path === "/buy" || path === "/checkout")) {
      if (!env.CREEM_API_KEY) {
        return Response.redirect(FALLBACK_PRODUCT_URL, 302);
      }
      const src = (url.searchParams.get("src") || "direct").slice(0, 40);
      const code = (url.searchParams.get("code") || LAUNCH_DISCOUNT_CODE).slice(0, 32);
      try {
        const resp = await fetch(CREEM_CHECKOUTS, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "x-api-key": env.CREEM_API_KEY
          },
          body: JSON.stringify({
            product_id: ALL_ACCESS_PRODUCT_ID,
            discount_code: code,
            success_url: "https://tablesnappro.xyz/?purchased=1",
            metadata: { source: src, promo: code }
          })
        });
        const data = await resp.json().catch(() => ({}));
        if (resp.ok && data.checkout_url) {
          return Response.redirect(data.checkout_url, 302);
        }
      } catch {}
      return Response.redirect(FALLBACK_PRODUCT_URL, 302);
    }
    if (request.method !== "POST") {
      return jsonResp({ error: "Method not allowed" }, 405);
    }

    let body;
    try {
      body = await request.json();
    } catch {
      return jsonResp({ error: "Invalid JSON" }, 400);
    }

    if (!env.CREEM_API_KEY) {
      return jsonResp({ error: "License service not yet configured" }, 503);
    }

    if (path === "/activate" || (path === "/api/validate" && !body.instance_id)) {
      const resp = await fetch(`${CREEM_BASE}/activate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-api-key": env.CREEM_API_KEY
        },
        body: JSON.stringify({
          key: String(body.key || "").trim(),
          instance_name: String(body.instance_name || "IDE-Client").slice(0, 64)
        })
      });
      const data = await resp.json().catch(() => ({}));
      const active = resp.ok && (data.status === "active" || Boolean(data.instance?.id));
      const errMsg = Array.isArray(data.message)
        ? data.message.join("; ")
        : (data.message || "Invalid or already exhausted license key.");
      return jsonResp(
        active
          ? { valid: true, active: true, instance_id: data.instance?.id || "", status: data.status || "active", product_id: data.product_id || "" }
          : { valid: false, active: false, error: String(errMsg) },
        active ? 200 : 400
      );
    }

    if (path === "/validate" || path === "/api/validate") {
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
      const ok = resp.ok && data.status === "active";
      return jsonResp({
        valid: ok,
        active: ok,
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
