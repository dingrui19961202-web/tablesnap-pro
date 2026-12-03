/**
 * Creem.io License Key Manager (calls lightweight Cloudflare Worker proxy so secret API key never ships in client).
 */
import { CONFIG } from "./config.js";

const STORAGE_KEY = "tablesnap_pro_license_v1";

function getDeviceName() {
  const ua = typeof navigator !== "undefined" ? navigator.userAgent : "Browser";
  if (ua.includes("Edg/")) return "Microsoft Edge";
  if (ua.includes("Firefox/")) return "Mozilla Firefox";
  if (ua.includes("Chrome/")) return "Google Chrome";
  return "Web Browser";
}

export async function getLicenseState() {
  try {
    const res = await chrome.storage.local.get([STORAGE_KEY]);
    const data = res[STORAGE_KEY];
    if (!data || !data.active) {
      return { active: false, key: "", instanceId: "", verifiedAt: 0 };
    }
    return data;
  } catch {
    return { active: false, key: "", instanceId: "", verifiedAt: 0 };
  }
}

export async function activateLicenseKey(rawKey) {
  const key = String(rawKey || "").trim();
  if (!key || key.length < 8) {
    return { ok: false, error: "Please enter a valid license key." };
  }

  try {
    const resp = await fetch(`${CONFIG.LICENSE_API_BASE}/activate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ key, instance_name: getDeviceName() })
    });
    const json = await resp.json().catch(() => ({}));

    if (!resp.ok || !json.active) {
      return { ok: false, error: json.error || "License key could not be activated." };
    }

    const state = {
      active: true,
      key,
      instanceId: json.instance_id || "",
      verifiedAt: Date.now()
    };
    await chrome.storage.local.set({ [STORAGE_KEY]: state });
    return { ok: true, state };
  } catch (err) {
    return {
      ok: false,
      error: "Unable to reach license server. Check your network connection."
    };
  }
}

export async function revalidateIfNeeded() {
  const state = await getLicenseState();
  if (!state.active || !state.key) return state;
  if (Date.now() - (state.verifiedAt || 0) < CONFIG.REVALIDATE_INTERVAL_MS) {
    return state;
  }
  try {
    const resp = await fetch(`${CONFIG.LICENSE_API_BASE}/validate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ key: state.key, instance_id: state.instanceId })
    });
    if (resp.ok) {
      const json = await resp.json().catch(() => ({}));
      if (json.status === "disabled" || json.status === "expired") {
        const revoked = { active: false, key: "", instanceId: "", verifiedAt: Date.now() };
        await chrome.storage.local.set({ [STORAGE_KEY]: revoked });
        return revoked;
      }
      state.verifiedAt = Date.now();
      await chrome.storage.local.set({ [STORAGE_KEY]: state });
    }
  } catch {
    // Offline grace: keep active locally if user is temporarily offline
  }
  return state;
}

export async function deactivateLicense() {
  const state = await getLicenseState();
  if (state.key && state.instanceId) {
    try {
      await fetch(`${CONFIG.LICENSE_API_BASE}/deactivate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ key: state.key, instance_id: state.instanceId })
      });
    } catch {
      // Ignore network errors on local signout
    }
  }
  await chrome.storage.local.remove([STORAGE_KEY]);
  return { active: false, key: "", instanceId: "", verifiedAt: 0 };
}
