// Reader view (key gr): Mozilla Readability (same engine as Firefox reader view) + Gruvbox.
// Runs after Readability.js in the same jseval. Press gr again (or r) to get the page back.
(() => {
  const root = document.documentElement;
  if (root.dataset.quteReader) { location.reload(); return; }
  const art = new Readability(document.cloneNode(true)).parse();
  if (!art || !art.content) return "reader: no article found";
  const esc = s => String(s || "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const mins = Math.max(1, Math.round((art.length || 0) / 1100));   // ~1100 chars per minute
  root.innerHTML = `<head><meta charset="utf-8"><title>${esc(art.title)}</title><style>
:root{color-scheme:dark}
body{background:#32302f;color:#ebdbb2;font:20px/1.65 "Noto Serif",Georgia,serif;max-width:40em;margin:3em auto 6em;padding:0 1.5em}
h1,h2,h3,h4{font-family:"UbuntuMono Nerd Font",monospace;color:#fabd2f;line-height:1.25}
h1{font-size:1.9em;margin-bottom:.2em}
a{color:#83a598} img,video,figure,svg{max-width:100%;height:auto} figure{margin:1.5em 0}
figcaption,.meta{color:#a89984;font-size:.8em}
blockquote{border-left:3px solid #665c54;margin-left:0;padding-left:1em;color:#d5c4a1}
pre,code{background:#282828;font-family:"UbuntuMono Nerd Font",monospace;font-size:.85em}
pre{padding:1em;overflow:auto} table{border-collapse:collapse} td,th{border:1px solid #504945;padding:.3em .6em}
</style></head><body><h1>${esc(art.title)}</h1>
<p class="meta">${esc(art.byline || art.siteName || location.hostname)} · ${mins} min · <a href="${esc(location.href)}">original</a></p>
${art.content}</body>`;
  root.dataset.quteReader = "1";
  window.scrollTo(0, 0);
})();
