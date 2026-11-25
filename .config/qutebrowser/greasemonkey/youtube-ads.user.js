// ==UserScript==
// @name         YouTube: skip ads
// @match        *://*.youtube.com/*
// @run-at       document-start
// ==/UserScript==
// Clicks "Skip" and fast-forwards unskippable video ads that slip past the blocklists.
(() => {
  const tick = () => {
    const player = document.querySelector(".html5-video-player");
    if (!player || !player.classList.contains("ad-showing")) return;
    const v = player.querySelector("video");
    if (v && isFinite(v.duration)) { v.muted = true; v.currentTime = v.duration; }
    document.querySelectorAll(".ytp-ad-skip-button, .ytp-ad-skip-button-modern, .ytp-skip-ad-button")
      .forEach(b => b.click());
  };
  setInterval(tick, 300);
})();
