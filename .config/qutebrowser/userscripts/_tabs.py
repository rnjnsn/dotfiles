"""Shared helper: read the current window's tabs by letting qutebrowser save a throwaway session."""
import os, time, yaml

def fifo(*cmds):
    with open(os.environ["QUTE_FIFO"], "w") as f:
        for c in cmds:
            f.write(c + "\n")

def tabs():
    """Return [(index, url, title)] for the window the script was started from."""
    name = f"userscript-tmp-{os.getpid()}"
    path = os.path.join(os.environ["QUTE_DATA_DIR"], "sessions", name + ".yml")
    fifo(f"session-save --quiet --only-active-window {name}")
    for _ in range(100):                       # up to 2 s
        if os.path.exists(path):
            try:
                with open(path) as f:
                    data = yaml.safe_load(f)
                if data:
                    break
            except Exception:
                pass
        time.sleep(0.02)
    else:
        return []
    os.remove(path)
    out = []
    for i, tab in enumerate(data["windows"][0]["tabs"], 1):
        hist = tab.get("history") or [{}]
        cur = next((h for h in hist if h.get("active")), hist[-1])
        out.append((i, cur.get("url", ""), cur.get("title", "")))
    return out
