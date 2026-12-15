# Agent tool API canon (**TOOL1** product)

**Authority:** `runbooks/CANON_AUTHORITY.md` (**CANON1**).

Hosts that expose a Grok-like or compatible tool surface should align prompts and skills with the **live tool list** from the vendor — not legacy aliases from old docs.

| Prefer | Avoid in prompts |
|--------|------------------|
| **`write`** + **`filePath`** + **`content`** | `Write`, `file_path`, `contents` |
| **`search_replace`** + **`file_path`** | shell `sed` for routine edits |
| **`run_terminal_command`** + **`command`** | `run_terminal_cmd`, `Bash` as tool name |
| **`grep`**, **`list_dir`**, **`read_file`** | `glob_file_search`, `find` as tools |

**Edits:** Prefer **`search_replace`** on existing files; **`write`** for create or full replace.

**Verify (optional on host):** run vendor smokes or `python3 scripts/fcp1-smokes.py` from `{HUB_ROOT}`.