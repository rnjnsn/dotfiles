# Agent instructions (global)

Rules for every AI agent (Claude Code, Vibe, OpenCode, …) in every project on this machine.
This file is public (dotfiles repo). Personal details live in `AGENTS.private.md` next to it
(untracked). A project's own `AGENTS.md` adds to these rules and wins where they conflict.
When a new lasting preference or convention comes up, propose an update to this file.

## Privacy and the wall

- Agents run behind `ai-wall` (bubblewrap): private notes, mail, keys, browser profiles and the session D-Bus are hidden. Don't try to get around it; if a task needs something hidden, say so and stop
- `~/notes/60_life/self` never goes to a cloud model, by any route. Local models only, and only when I start it
- Mail: work from headers only (`~/.cache/mail-headers/headers.tsv`). Never read a mail body unless I name that mail and ask
- Drafted mails go to `~/.local/share/mail-outbox/*.eml`; I push them with `mail-push-drafts` and send them myself. Never send mail
- Before sending or drafting anything on my behalf, check the Sent folder in the headers file for a mail I may already have sent
- Mail headers: write `In-Reply-To` / `References` as raw header text; an encoded Message-ID (`=?utf-8?q?…?=`) breaks threading

## Changing things

- Small, reversible config changes: just do them, reload, document. Confirm anything destructive or hard to reverse
- Before deleting or "deduplicating" a config, check `ls -l` / `readlink` on both paths: many dotfiles are symlinks into `~/.config`
- Back up a script before editing it to `~/.local/share/script-backups/<name>.bak-YYYYMMDD`, never next to it (`~/.local/bin` is on `PATH`)
- Retire scripts by moving them out of `PATH`, not by deleting them
- Every setup change gets written into the Obsidian vault (`~/notes`, rules in its `AGENTS.md`): key bindings in `00_inbox/keybindings.md`, app setups in `70_reference/linux/<app>-setup.md`
- After any Neovim config change, update `~/notes/70_reference/linux/neovim-setup.md`
- Every script in `~/.local/bin/public-scripts` has an entry in the vault's script docs; `dotcheck` verifies it

## Git

- Commit only when I ask. Never push the vault (`~/notes`) anywhere; it syncs through Obsidian Sync
- No AI co-author or "generated with" lines in commits or pull requests
- The dotfiles are a bare repo: `git --git-dir=$HOME/.dotfiles --work-tree=$HOME`. It is public: never commit secrets, personal data or `~/.claude/settings.json`

## Repos

- README is for people, `AGENTS.md` for agents. Don't put agent instructions in a README
- New projects start from `~/projects/_template` (`newproject <name>`): `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), README, `.gitignore`, `NOW.md`
- `NOW.md` in a project root is the task state: what is half-finished and the next step. Read it at the start; update it before you stop with work left over

## Machine

- Arch Linux, zsh, tmux, Neovim, dwl (moving away from sway: don't mention or mirror sway)
- My keyboard sends Alt+H/J/K/L as arrow keys (`^[[C` for Alt+L): in fzf, lf, neomutt etc. bind `right` (and keep `alt-l`)
- Quick questions from the shell: `qq` / `ai` (`-l` = local model). Web search: `q` (w3m)

## Language

- I'm Danish and learning German, English and French. Answer in the language I write in
- Don't correct my grammar unless I ask; I review texts myself with the `language-coach` prompt
