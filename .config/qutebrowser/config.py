# qutebrowser config (2026-11-24). Docs: ~/notes/00_inbox/qutebrowser-setup.md
# Reload while running: `cs` (config-source). Settings marked RESTART need a restart (`:restart`).
# Everything here is declarative: changes made with :set are NOT saved (autoconfig off).
# Public dotfiles: never put secrets in this file.

config.load_autoconfig(False)

import os
HOME = os.path.expanduser("~")
US = HOME + "/.config/qutebrowser/userscripts"

# ─── Gruvbox dark (soft background, same as foot/alacritty) ─────────────────
g = dict(
    bg_h="#1d2021", bg="#282828", bg_s="#32302f", bg1="#3c3836", bg2="#504945",
    bg3="#665c54", bg4="#7c6f64", fg="#ebdbb2", fg4="#a89984", gray="#928374",
    red="#fb4934", green="#b8bb26", yellow="#fabd2f", blue="#83a598",
    purple="#d3869b", aqua="#8ec07c", orange="#fe8019",
    dred="#cc241d", dgreen="#98971a", dyellow="#d79921", dblue="#458588",
)
c.colors.webpage.bg = g["bg_s"]            # no white flash while pages load
c.colors.webpage.preferred_color_scheme = "dark"   # sites with a dark theme use it
# Forced dark mode for every site (RESTART). Off by default: it mangles images/charts.
c.colors.webpage.darkmode.enabled = False
c.colors.webpage.darkmode.policy.images = "never"

c.colors.completion.fg = g["fg"]
c.colors.completion.odd.bg = g["bg_s"]
c.colors.completion.even.bg = g["bg_s"]
c.colors.completion.category.fg = g["yellow"]
c.colors.completion.category.bg = g["bg_h"]
c.colors.completion.category.border.top = g["bg_h"]
c.colors.completion.category.border.bottom = g["bg_h"]
c.colors.completion.item.selected.fg = g["bg_h"]
c.colors.completion.item.selected.bg = g["yellow"]
c.colors.completion.item.selected.border.top = g["yellow"]
c.colors.completion.item.selected.border.bottom = g["yellow"]
c.colors.completion.item.selected.match.fg = g["dred"]
c.colors.completion.match.fg = g["orange"]
c.colors.completion.scrollbar.fg = g["bg4"]
c.colors.completion.scrollbar.bg = g["bg_s"]
c.colors.contextmenu.menu.bg = g["bg_s"]
c.colors.contextmenu.menu.fg = g["fg"]
c.colors.contextmenu.selected.bg = g["yellow"]
c.colors.contextmenu.selected.fg = g["bg_h"]
c.colors.contextmenu.disabled.fg = g["gray"]
c.colors.downloads.bar.bg = g["bg_h"]
c.colors.downloads.start.bg = g["dblue"]
c.colors.downloads.stop.bg = g["dgreen"]
c.colors.downloads.error.bg = g["dred"]
c.colors.downloads.start.fg = c.colors.downloads.stop.fg = g["bg_h"]
c.colors.hints.fg = g["bg_h"]
c.colors.hints.bg = g["yellow"]
c.colors.hints.match.fg = g["dred"]
c.colors.keyhint.fg = g["fg"]
c.colors.keyhint.suffix.fg = g["yellow"]
c.colors.keyhint.bg = g["bg_h"]
c.colors.messages.error.bg = g["dred"]
c.colors.messages.error.border = g["dred"]
c.colors.messages.error.fg = g["fg"]
c.colors.messages.warning.bg = g["orange"]
c.colors.messages.warning.border = g["orange"]
c.colors.messages.warning.fg = g["bg_h"]
c.colors.messages.info.bg = g["bg1"]
c.colors.messages.info.border = g["bg1"]
c.colors.messages.info.fg = g["fg"]
c.colors.prompts.bg = g["bg1"]
c.colors.prompts.fg = g["fg"]
c.colors.prompts.border = "1px solid " + g["bg3"]
c.colors.prompts.selected.bg = g["bg3"]
c.colors.statusbar.normal.bg = g["bg_h"]
c.colors.statusbar.normal.fg = g["fg"]
c.colors.statusbar.insert.bg = g["dgreen"]
c.colors.statusbar.insert.fg = g["bg_h"]
c.colors.statusbar.passthrough.bg = g["dblue"]
c.colors.statusbar.passthrough.fg = g["bg_h"]
c.colors.statusbar.command.bg = g["bg_h"]
c.colors.statusbar.command.fg = g["fg"]
c.colors.statusbar.caret.bg = g["purple"]
c.colors.statusbar.caret.fg = g["bg_h"]
c.colors.statusbar.caret.selection.bg = g["orange"]
c.colors.statusbar.caret.selection.fg = g["bg_h"]
c.colors.statusbar.private.bg = g["bg2"]
c.colors.statusbar.private.fg = g["fg"]
c.colors.statusbar.progress.bg = g["yellow"]
c.colors.statusbar.url.fg = g["fg"]
c.colors.statusbar.url.hover.fg = g["aqua"]
c.colors.statusbar.url.success.http.fg = g["orange"]   # plain http stands out
c.colors.statusbar.url.success.https.fg = g["fg4"]
c.colors.statusbar.url.error.fg = g["red"]
c.colors.statusbar.url.warn.fg = g["yellow"]
c.colors.tabs.bar.bg = g["bg_h"]
c.colors.tabs.odd.bg = c.colors.tabs.even.bg = g["bg_h"]
c.colors.tabs.odd.fg = c.colors.tabs.even.fg = g["fg4"]
c.colors.tabs.selected.odd.bg = c.colors.tabs.selected.even.bg = g["bg2"]
c.colors.tabs.selected.odd.fg = c.colors.tabs.selected.even.fg = g["yellow"]
c.colors.tabs.pinned.odd.bg = c.colors.tabs.pinned.even.bg = g["bg_h"]
c.colors.tabs.pinned.odd.fg = c.colors.tabs.pinned.even.fg = g["aqua"]
c.colors.tabs.pinned.selected.odd.bg = c.colors.tabs.pinned.selected.even.bg = g["bg2"]
c.colors.tabs.pinned.selected.odd.fg = c.colors.tabs.pinned.selected.even.fg = g["yellow"]
c.colors.tabs.indicator.start = g["dblue"]
c.colors.tabs.indicator.stop = g["bg_h"]
c.colors.tabs.indicator.error = g["red"]

# ─── Fonts ──────────────────────────────────────────────────────────────────
c.fonts.default_family = "UbuntuMono Nerd Font"
c.fonts.default_size = "12pt"
c.fonts.hints = "bold 11pt default_family"
c.fonts.web.size.default = 17
c.fonts.web.size.minimum = 11          # no microscopic text anywhere

# ─── Tabs: vertical on the left, numbered (like the Firefox sidebar) ────────
c.tabs.position = "left"
c.tabs.width = 34                     # icons only; ,w toggles full titles
c.tabs.title.format = ""
c.tabs.title.format_pinned = ""
c.tabs.padding = {"top": 5, "bottom": 5, "left": 9, "right": 9}
c.tabs.indicator.width = 0
c.tabs.favicons.scale = 1.0
c.tabs.show = "always"
c.tabs.background = True               # links opened in new tabs load behind
c.tabs.new_position.related = "next"
c.tabs.new_position.unrelated = "last"
c.tabs.select_on_remove = "last-used"
c.tabs.last_close = "default-page"
c.tabs.mousewheel_switching = False
c.tabs.close_mouse_button = "middle"
c.tabs.undo_stack_size = 50
c.tabs.focus_stack_size = 30           # <Ctrl-Tab> walks back through recent tabs

# ─── Status bar, completion, hints ─────────────────────────────────────────
c.statusbar.widgets = ["keypress", "search_match", "url", "scroll", "history", "tabs", "progress"]
c.statusbar.padding = {"top": 3, "bottom": 3, "left": 4, "right": 4}
c.completion.height = "40%"
c.completion.shrink = True
c.completion.quick = True
c.completion.web_history.max_items = 10000
c.completion.open_categories = ["quickmarks", "bookmarks", "history", "searchengines", "filesystem"]
c.completion.use_best_match = False
c.completion.scrollbar.width = 8
c.hints.chars = "asdfghjkl"            # home row
c.hints.border = "1px solid " + g["bg_h"]
c.hints.radius = 2
c.hints.leave_on_load = True
c.hints.auto_follow = "unique-match"
c.keyhint.delay = 300                  # which-key style popup after a prefix (, g y z …)
c.messages.timeout = 3000
c.scrolling.smooth = True              # animated scrolling like Firefox (Chromium flag: needs :restart)
c.scrolling.bar = "when-searching"
c.search.incremental = True
c.search.ignore_case = "smart"
c.search.wrap_messages = True
c.zoom.default = "100%"
c.zoom.levels = ["50%", "67%", "80%", "90%", "100%", "110%", "125%", "150%", "175%", "200%", "250%", "300%"]
c.window.title_format = "{perc}{current_title}{title_sep}qutebrowser"
c.window.transparent = False

# ─── Start, sessions, URLs ─────────────────────────────────────────────────
c.url.start_pages = ["about:blank"]
c.url.default_page = "about:blank"
c.auto_save.session = False            # start fresh, like Firefox; crash recovery still restores
c.session.lazy_restore = True
c.confirm_quit = ["downloads"]
c.url.open_base_url = True             # typing just "gh" opens github.com
c.url.auto_search = "naive"
c.url.yank_ignored_parameters = ["ref", "utm_source", "utm_medium", "utm_campaign", "utm_term",
                                 "utm_content", "utm_name", "fbclid", "gclid", "mc_eid", "si", "igshid"]

# Search keywords: same as Vimium C. Type `o`, then keyword + space + query.
ddg = "https://duckduckgo.com/?q={}"
c.url.searchengines = {
    "DEFAULT": ddg, "d": ddg, "ddg": ddg,              # ddg also does !bangs
    "g":   "https://www.google.com/search?q={}",
    "y":   "https://www.youtube.com/results?search_query={}",
    "yt":  "https://www.youtube.com/results?search_query={}",
    "gh":  "https://github.com/search?q={}&type=repositories",
    "aw":  "https://wiki.archlinux.org/index.php?search={}",
    "ap":  "https://archlinux.org/packages/?q={}",
    "aur": "https://aur.archlinux.org/packages?K={}",
    "w":   "https://en.wikipedia.org/w/index.php?search={}",
    "wda": "https://da.wikipedia.org/w/index.php?search={}",
    "wde": "https://de.wikipedia.org/w/index.php?search={}",
    "wfr": "https://fr.wikipedia.org/w/index.php?search={}",
    "ddo": "https://ordnet.dk/ddo/ordbog?query={}",
    "dw":  "https://www.dwds.de/wb/{}",
    "lr":  "https://www.larousse.fr/dictionnaires/francais/{}",
    "c":   "https://claude.ai/new?q={}",
    "gpt": "https://chatgpt.com/?q={}",
    "mdn": "https://developer.mozilla.org/en-US/search?q={}",
    "py":  "https://docs.python.org/3/search.html?q={}",
    "ms":  "https://learn.microsoft.com/en-us/search/?terms={}",
    "a":   "https://www.amazon.de/s?k={}",
    "amz": "https://www.amazon.de/s?k={}",
    "m":   "https://www.openstreetmap.org/search?query={}",
    "osm": "https://www.openstreetmap.org/search?query={}",
    "ss":  "https://scholar.google.com/scholar?q={}",
    "pp":  "https://plato.stanford.edu/search/searcher.py?query={}",
}

# ─── Privacy & blocking ────────────────────────────────────────────────────
# "both" = Brave's adblock engine (uBlock-style lists, needs `sudo pacman -S python-adblock`)
# plus hosts lists. Update the lists with `:adblock-update` (also done weekly by the `ab` key).
c.content.blocking.enabled = True
try:                                       # full uBlock-style blocking once python-adblock is installed
    import adblock  # noqa: F401
    c.content.blocking.method = "both"
except ImportError:
    c.content.blocking.method = "hosts"
c.content.blocking.adblock.lists = [
    "https://easylist.to/easylist/easylist.txt",
    "https://easylist.to/easylist/easyprivacy.txt",
    "https://secure.fanboy.co.nz/fanboy-annoyance.txt",           # cookie banners, popups, social widgets
    "https://easylist-downloads.adblockplus.org/easylistgermany.txt",
    "https://raw.githubusercontent.com/easylist/easylist/master/easylist/easylist_allowlist_general_hide.txt",
    "https://github.com/uBlockOrigin/uAssets/raw/master/filters/filters.txt",
    "https://github.com/uBlockOrigin/uAssets/raw/master/filters/privacy.txt",
    "https://github.com/uBlockOrigin/uAssets/raw/master/filters/unbreak.txt",
    "https://github.com/uBlockOrigin/uAssets/raw/master/filters/quick-fixes.txt",
    "https://github.com/uBlockOrigin/uAssets/raw/master/filters/annoyances-cookies.txt",
    "https://github.com/uBlockOrigin/uAssets/raw/master/filters/badware.txt",
    "https://github.com/uBlockOrigin/uAssets/raw/master/filters/resource-abuse.txt",
    "https://raw.githubusercontent.com/DandelionSprout/adfilt/master/LegitimateURLShortener.txt",
]
c.content.blocking.hosts.lists = [
    "https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts",
]
c.content.cookies.accept = "no-3rdparty"
c.content.webrtc_ip_handling_policy = "default-public-interface-only"   # no local IP leak
c.content.canvas_reading = True        # False breaks too many sites (maps, editors)
c.content.geolocation = "ask"
c.content.notifications.enabled = "ask"
c.content.notifications.presenter = "libnotify"     # through dunst
c.content.autoplay = False
c.content.headers.referer = "same-domain"
c.content.dns_prefetch = True          # faster; DNS only, no extra content loaded
c.content.prefers_reduced_motion = False
c.content.javascript.clipboard = "access-paste"     # "copy" buttons and Ctrl+V in web apps work
c.content.javascript.can_open_tabs_automatically = False
c.content.pdfjs = False                # PDFs: Chromium's own viewer; `gd` saves, zathura via download
c.content.fullscreen.window = True     # video fullscreen fills the tile (like Firefox); Super+f for real
c.content.tls.certificate_errors = "ask-block-thirdparty"
c.content.unknown_url_scheme_policy = "allow-from-user-interaction"

# Spell checking (dictionaries installed with dictcli.py, see the vault note).
c.spellcheck.languages = ["en-US", "da-DK", "de-DE", "fr-FR"]

# ─── Downloads ─────────────────────────────────────────────────────────────
c.downloads.location.directory = HOME + "/downloads"   # move-lit picks up PDFs/EPUBs here
c.downloads.location.prompt = False
c.downloads.location.remember = True
c.downloads.location.suggestion = "both"
c.downloads.position = "bottom"
c.downloads.remove_finished = 8000
c.downloads.prevent_mixed_content = True

# ─── Editor and file picker ────────────────────────────────────────────────
# Ctrl+e in a text field edits it in nvim; save and quit to put the text back.
c.editor.command = ["foot", "--app-id=qute-editor", "nvim", "+call cursor({line}, {column})", "--", "{file}"]
c.editor.remove_file = True
# Upload dialogs use lf (select with Space, open with l/Enter, quit with q).
c.fileselect.handler = "external"
c.fileselect.single_file.command = ["foot", "--app-id=qute-picker", "lf", "-selection-path={}"]
c.fileselect.multiple_files.command = ["foot", "--app-id=qute-picker", "lf", "-selection-path={}"]
c.fileselect.folder.command = ["foot", "--app-id=qute-picker", "lf", "-selection-path={}"]

# ─── Input behaviour ───────────────────────────────────────────────────────
c.input.insert_mode.auto_load = True   # page that loads with a focused field → insert mode
c.input.insert_mode.auto_leave = True
c.input.insert_mode.leave_on_load = True
c.input.insert_mode.plugins = False
c.input.partial_timeout = 2000
c.input.match_counts = True

# ─── Performance (RESTART). Intel Arc: GPU raster + VA-API video decode. ────
c.qt.args = [
    "enable-gpu-rasterization",
    "ignore-gpu-blocklist",
    "enable-zero-copy",
    "enable-features=VaapiVideoDecodeLinuxGL,VaapiVideoEncoder,AcceleratedVideoDecodeLinuxZeroCopyGL",
    "disable-features=UseChromeOSDirectVideoDecoder",
]
c.qt.chromium.process_model = "process-per-site-instance"
c.qt.chromium.low_end_device_mode = "never"
c.qt.highdpi = True
c.content.cache.size = 512 * 1024 * 1024      # 512 MB disk cache

# ─── Per-site settings ─────────────────────────────────────────────────────
for site in ("*://docs.google.com/*", "*://*.overleaf.com/*", "*://www.figma.com/*"):
    config.set("input.mode_override", "passthrough", site)   # app keys reach the page; Shift+Esc leaves
for site in ("*://meet.google.com/*", "*://*.zoom.us/*", "*://teams.microsoft.com/*"):
    config.set("content.media.audio_video_capture", True, site)
    config.set("content.desktop_capture", True, site)
    config.set("content.notifications.enabled", True, site)
for site in ("*://claude.ai/*", "*://github.com/*", "*://chatgpt.com/*", "*://mail.google.com/*"):
    config.set("content.notifications.enabled", True, site)
    config.set("content.javascript.clipboard", "access-paste", site)
config.set("content.cookies.accept", "all", "*://*.google.com/*")       # Google login needs 3rd-party
config.set("content.cookies.accept", "all", "*://accounts.google.com/*")
config.set("content.register_protocol_handler", False)

# ─── Aliases (commands you can type after :) ───────────────────────────────
c.aliases.update({
    "q": "close", "qa": "quit", "w": "session-save", "wq": "quit --save",
    "mpv": "spawn --detach " + HOME + "/.local/bin/public-scripts/mpv-url {url}",
    "reader": "jseval --quiet --file " + HOME + "/.config/qutebrowser/js/reader.js",
    "clip": "spawn --detach foot --app-id=qute-clip claude-clip {url}",
    "pass": "spawn --userscript pass-fill",
    "adblock": "adblock-update",
    "tabsmd": "spawn --userscript tabs-md",
})

# ─── Keys ──────────────────────────────────────────────────────────────────
# Vimium C muscle memory first, then extras. `?` / :bind shows everything.
nmap = lambda k, cmd: config.bind(k, cmd, mode="normal")

# Tabs (J/K next/prev and H/L back/forward are qutebrowser defaults too)
for k in ("xo", "xO", "ss", "sf", "sk", "sl"):   # free x and s (Vimium meanings)
    config.unbind(k)
nmap("x", "tab-close")
nmap("X", "undo")
nmap("<Alt-j>", "tab-move +")          # keyd turns Alt+j into ↓ on this laptop; gJ/gK always work
nmap("<Alt-k>", "tab-move -")
nmap("gJ", "tab-move +")
nmap("gK", "tab-move -")
nmap("gp", "tab-pin")
nmap("gm", "tab-mute")
nmap("gr", "jseval --quiet --file " + HOME + "/.config/qutebrowser/js/reader.js")   # again = page back
nmap("T", "cmd-set-text -s :tab-select")   # search open tabs by title/url
nmap("s", "tab-focus")                     # 12s = tab 12 (like Vimium's 12s); s alone = next
nmap("^", "tab-focus last")
nmap("<Ctrl-Tab>", "tab-focus stack-prev")
nmap("<Ctrl-Shift-Tab>", "tab-focus stack-next")
# Ctrl + digits = tab N, like the Firefox autoconfig: hold Ctrl, type 1 1 → tab 11.
# Jumps at once when no longer number can exist (Ctrl+3 with 15 tabs), else after
# TAB_WAIT_MS without another digit. Ctrl+0 alone resets zoom (Ctrl+1, Ctrl+0 → tab 10).
# Uses qutebrowser internals (objreg); if an update breaks it, `12s` still works.
TAB_WAIT_MS = 700
from qutebrowser.api import cmdutils
from qutebrowser.misc import objects
from qutebrowser.utils import objreg
from qutebrowser.qt.core import QTimer

_tabnum = {"buf": "", "timer": None}

def _tabnum_browser():
    win = objreg.last_focused_window()
    return objreg.get("tabbed-browser", scope="window", window=win.win_id)

def _tabnum_go():
    buf, _tabnum["buf"] = _tabnum["buf"], ""
    if _tabnum["timer"]:
        _tabnum["timer"].stop()
    if not buf:
        return
    tabs = _tabnum_browser().widget
    tabs.setCurrentIndex(max(1, min(int(buf), tabs.count())) - 1)

if "tab-digit" not in objects.commands:
    @cmdutils.register(name="tab-digit")
    def _tab_digit(digit: int) -> None:
        """Collect Ctrl+digit presses into a tab number (Firefox style).

        Args:
            digit: The digit that was pressed (0-9).
        """
        if _tabnum["timer"] is None:
            _tabnum["timer"] = QTimer()
            _tabnum["timer"].setSingleShot(True)
            _tabnum["timer"].timeout.connect(_tabnum_go)
        if not _tabnum["buf"] and digit == 0:          # plain Ctrl+0 = reset zoom
            _tabnum_browser().widget.currentWidget().zoom.apply_default()
            return
        _tabnum["buf"] += str(digit)
        if int(_tabnum["buf"]) * 10 > _tabnum_browser().widget.count():
            _tabnum_go()                               # nothing longer possible: go now
        else:
            _tabnum["timer"].start(TAB_WAIT_MS)

for i in range(10):
    for mode in ("normal", "insert", "passthrough"):
        config.bind(f"<Ctrl-{i}>", f"tab-digit {i}", mode=mode)
nmap("zz", "zoom")                         # reset zoom (Ctrl+0 also does)

# Open / search
nmap("o", "cmd-set-text -s :open")
nmap("O", "cmd-set-text -s :open -t")
nmap("b", "cmd-set-text -s :bookmark-load")
nmap("B", "cmd-set-text -s :bookmark-load -t")
nmap("gi", "hint inputs --first")
# j/k: Vimium-style eased scrolling from js/smooth-jk.js (tap = 120 px glide, held = continuous
# ~1250 px/s). The file is inlined into the binding (no greasemonkey: its globals didn't reach the jseval world).
# one line, comments stripped: a binding can't hold newlines or ";;" (the file has no "//" inside strings)
_SMOOTH = " ".join(l.split("//")[0].strip() for l in (config.configdir / "js" / "smooth-jk.js").read_text().splitlines()).strip()
nmap("j", f"jseval -q {_SMOOTH} window.__qbs(1)")
nmap("k", f"jseval -q {_SMOOTH} window.__qbs(-1)")
# h/l: ~120 px per press (one `scroll` = one arrow key = 40 px)
nmap("h", "cmd-run-with-count 3 scroll left")
nmap("l", "cmd-run-with-count 3 scroll right")

# Copy for Obsidian: ym = [title](url) is built in; yM = all tabs as a markdown list
nmap("ym", "yank inline [{title}]({url:yank})")
nmap("yM", "spawn --userscript tabs-md")
nmap("yf", "hint links yank")

# Media and helpers on the "," leader
nmap(",v", "hint links spawn --detach " + HOME + "/.local/bin/public-scripts/mpv-url {hint-url}")
nmap(",V", "spawn --detach " + HOME + "/.local/bin/public-scripts/mpv-url {url}")
nmap(",p", "spawn --userscript pass-fill")
nmap(",P", "spawn --userscript pass-fill --password-only")
nmap(",o", "spawn --detach foot --app-id=qute-clip claude-clip {url}")   # clip page into 00_inbox
nmap(",i", "devtools window")
nmap(",x", "config-cycle tabs.show always never")
nmap(",b", "config-cycle statusbar.show always in-mode")
nmap(",w", "config-cycle tabs.width 34 220 ;; config-cycle tabs.title.format '' '{index}  {audio}{current_title}'")   # icons ↔ titles
nmap(",j", "config-cycle -p -t -u {url:host} content.javascript.enabled ;; reload")  # JS on/off for this site (temporary)
nmap(",B", "config-cycle -p -t -u {url:host} content.blocking.enabled ;; reload")    # adblock off for this site (temporary)
nmap(",u", "adblock-update")
nmap(",S", "jseval --world main (window.__sbOff = !window.__sbOff) ? 'SponsorBlock off for this page' : 'SponsorBlock on'")  # no ;; after jseval: it would become JS
nmap(",z", "hint links userscript " + US + "/zathura-link")        # open a PDF link in zathura
config.bind("<Ctrl-p>", "spawn --userscript pass-fill", mode="insert")

# Run-or-raise sites: jump to the tab if it is open, else open it (same keys as Vimium C)
sites = {
    "c": "https://claude.ai/", "m": "https://mail.google.com/", "d": "https://docs.google.com/",
    "g": "https://github.com/", "y": "https://www.youtube.com/", "l": "https://www.linkedin.com/",
    "s": "https://www.chess.com/", "a": "https://portal.azure.com/",
}
for key, url in sites.items():
    nmap("," + key, f"spawn --userscript focus-or-open {url}")

# Config
nmap("cs", "config-source ;; message-info 'config reloaded'")
nmap("ce", "config-edit")

# Insert mode: Esc leaves; Ctrl+e opens the field in nvim (default), emacs-y line keys
config.bind("<Ctrl-h>", "fake-key <Backspace>", mode="insert")
config.bind("<Ctrl-w>", "fake-key <Ctrl-Backspace>", mode="insert")
config.bind("<Ctrl-u>", "fake-key <Shift-Home> ;; fake-key <Delete>", mode="insert")

# Command line / prompts: Ctrl+j/k move in completion (on top of Tab / Shift+Tab)
config.bind("<Ctrl-j>", "completion-item-focus next", mode="command")
config.bind("<Ctrl-k>", "completion-item-focus prev", mode="command")
config.bind("<Ctrl-w>", "rl-backward-kill-word", mode="command")
config.bind("<Ctrl-j>", "prompt-item-focus next", mode="prompt")
config.bind("<Ctrl-k>", "prompt-item-focus prev", mode="prompt")
