// ==UserScript==
// @name         SponsorBlock (minimal)
// @description  Skips sponsor reads, self-promotion and "like & subscribe" segments on YouTube, using the crowd-sourced SponsorBlock database.
// @match        *://*.youtube.com/*
// @run-at       document-idle
// ==/UserScript==
// Privacy: only the first 4 hex chars of sha256(videoID) are sent (k-anonymity API), never the ID.
// Toggle for this page: run `:jseval window.__sbOff = !window.__sbOff` (key ,S).
(() => {
  // Categories to skip. Others: "intro", "outro", "preview", "filler", "exclusive_access".
  const SKIP = ["sponsor", "selfpromo", "interaction", "music_offtopic"];
  const API = "https://sponsor.ajay.app/api/skipSegments/";
  const LABEL = { sponsor: "sponsor", selfpromo: "self-promotion", interaction: "subscribe reminder",
                  music_offtopic: "non-music part" };
  let vid = null, segs = [], hooked = null;

  const videoId = () => {
    const u = new URL(location.href);
    return u.searchParams.get("v") || (u.pathname.match(/^\/(?:shorts|live|embed)\/([\w-]{11})/) || [])[1] || null;
  };

  const toast = (text) => {
    const el = document.createElement("div");
    el.textContent = text;
    el.style.cssText = "position:fixed;z-index:99999;bottom:80px;left:50%;transform:translateX(-50%);" +
      "background:#1d2021;color:#fabd2f;font:14px monospace;padding:6px 12px;border-radius:3px;opacity:.95";
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 2500);
  };

  async function load(id) {
    segs = [];
    const hash = Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(id))))
      .map((b) => b.toString(16).padStart(2, "0")).join("");
    try {
      const r = await fetch(API + hash.slice(0, 4) + "?categories=" + encodeURIComponent(JSON.stringify(SKIP)));
      if (!r.ok) return;                                   // 404 = no segments in this bucket
      const hit = (await r.json()).find((v) => v.videoID === id);
      if (id !== vid || !hit) return;
      segs = hit.segments.filter((s) => s.actionType === "skip" && SKIP.includes(s.category))
        .map((s) => ({ start: s.segment[0], end: s.segment[1], cat: s.category }));
      if (segs.length) console.info(`SponsorBlock: ${segs.length} segment(s) for ${id}`);
    } catch (e) { console.warn("SponsorBlock:", e); }
  }

  function onTime(ev) {
    const v = ev.target;
    if (window.__sbOff || !segs.length || document.querySelector(".ad-showing")) return;
    const t = v.currentTime;
    const s = segs.find((s) => t >= s.start && t < s.end - 0.3);
    if (s) {
      v.currentTime = Math.min(s.end, v.duration || s.end);
      toast(`⏭ skipped ${LABEL[s.cat] || s.cat} (${Math.round(s.end - s.start)} s)`);
    }
  }

  setInterval(() => {                                    // YouTube is a single-page app: poll for changes
    const id = videoId();
    if (id && id !== vid) { vid = id; load(id); }
    const v = document.querySelector("video");
    if (v && v !== hooked) { v.addEventListener("timeupdate", onTime); hooked = v; }
  }, 500);
})();
