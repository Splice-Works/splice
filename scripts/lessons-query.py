#!/usr/bin/env python3
"""INC1 / LTL1: task query over LESSONS_INDEX — tag-set + plan aliases + optional embed.

LTL1 W3: structural empty (score 0) when no plan match and no tag overlap (D9).
Default top_k=3. Excerpt substring alone does not create hits.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent
DEFAULT_INDEX = HUB / "audit" / "LESSONS_INDEX.md"
PROVENANCE_NOTE = (
    "INC1 context only — not CANON_AUTHORITY rank 1–4; candidates and open incidents excluded by index gate."
)
DEFAULT_EMBED_BASE = "http://127.0.0.1:8000/v1"
DEFAULT_TOP_K = 3
DEFAULT_MAX_CHARS = 3000
DEFAULT_ONE_LINE_CHARS = 220
DEFAULT_SOURCE_EXCERPT_CHARS = 400
PACK_HEADER = (
    "LTL1 lessons pack — rank 7 context only; not CANON 1–4; not L0 bulk. "
    "End with a D8 receipt line (cite or no-hit)."
)

# Query plan-id tokens that should also match these INDEX plan_slug tokens (LTL1 W3 aliases).
PLAN_ALIASES: dict[str, frozenset[str]] = {
    "LTL1": frozenset({"INC1", "LTL1", "REA1", "AMR1", "MP1"}),
    "INC1": frozenset({"INC1", "LTL1"}),
    "MP1": frozenset({"MP1", "INC1", "AMR1"}),
    "AMR1": frozenset({"AMR1", "MP1", "INC1"}),
    "FCP1": frozenset({"FCP1", "PCVH1", "KGEN1"}),
    "PCVH1": frozenset({"PCVH1", "FCP1"}),
    "KGEN1": frozenset({"KGEN1", "FCP1"}),
}


def _strip_md_cell(s: str) -> str:
    return re.sub(r"\*+", "", s).strip()


def load_lessons_index(path: Path) -> list[dict]:
    """Load **active** (approved) lessons only.

    Stops at Deprecated / superseded section headers so obsolete rows
    cannot re-enter LTL1 retrieval (INC1 deprecate ritual).
    """
    if not path.is_file():
        return []
    rows: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        # Provenance sections — do not retrieve (framework may have moved on)
        if re.match(
            r"^#{1,3}\s+(Deprecated|Superseded|Archive|Retired)\b",
            line.strip(),
            re.IGNORECASE,
        ):
            break
        line = line.strip()
        if not line.startswith("|") or line.startswith("|--") or "Lesson ID" in line:
            continue
        # Deprecate table has different columns (Reason, etc.) — skip if present mid-file
        if "Deprecated (UTC)" in line or line.lower().startswith("| lesson id | date") and "reason" in line.lower():
            continue
        parts = [_strip_md_cell(p) for p in line.split("|")[1:-1]]
        if len(parts) < 9:
            continue
        lesson_id = parts[0]
        if not lesson_id or lesson_id.lower() == "lesson id":
            continue
        # Defensive: explicit status cells if ever added
        if any(x in lesson_id.lower() for x in ("deprecated", "superseded")):
            continue
        rows.append(
            {
                "lesson_id": lesson_id,
                "date_utc": parts[1],
                "incident_id": parts[2] if parts[2] != "—" else "",
                "closure_gate": parts[3],
                "plan_slug": parts[4],
                "policy_anchor": parts[5],
                "pattern_tags": [t.strip() for t in parts[6].split(",") if t.strip()],
                "excerpt": parts[7],
                "source_file": parts[8],
            }
        )
    return rows


def _read_source_excerpt(rel: str, content_root: Path, max_chars: int = DEFAULT_SOURCE_EXCERPT_CHARS) -> str:
    """Capped ## Excerpt only — never full INC body (LTL1 W4)."""
    if not rel or max_chars <= 0:
        return ""
    p = content_root / rel if not Path(rel).is_absolute() else Path(rel)
    if not p.is_file():
        return ""
    text = p.read_text(encoding="utf-8")
    m = re.search(r"##\s*Excerpt\s*\n+([\s\S]*?)(?:\n##|\Z)", text)
    if m:
        body = m.group(1).strip()
    else:
        # No Excerpt section — first non-heading paragraph only, still capped
        body = ""
        for para in re.split(r"\n\s*\n", text):
            t = para.strip()
            if t and not t.startswith("#"):
                body = t
                break
        if not body:
            return ""
    body = re.sub(r"\s+", " ", body)
    if len(body) > max_chars:
        body = body[: max_chars - 1] + "…"
    return body


def format_pack(
    hits: list[dict],
    *,
    max_chars: int = DEFAULT_MAX_CHARS,
    one_line_chars: int = DEFAULT_ONE_LINE_CHARS,
) -> str:
    """LTL1 W4: top-K one-liners + optional short source note; pack ≤ max_chars."""
    lines = [PACK_HEADER, ""]
    if not hits:
        lines.append("(no hits — emit: lessons: no-hit (checked))")
        return "\n".join(lines)[:max_chars]

    cite_ids: list[str] = []
    for h in hits:
        lid = h.get("lesson_id") or "?"
        cite_ids.append(lid)
        sc = h.get("score", 0)
        plan = (h.get("plan_slug") or "—").replace("\n", " ")
        one = (h.get("excerpt") or "").replace("\n", " ").strip()
        # Prefer INDEX one-line only (before any source append)
        if " | src: " in one:
            one = one.split(" | src: ", 1)[0].strip()
        if len(one) > one_line_chars:
            one = one[: one_line_chars - 1] + "…"
        tags = h.get("pattern_tags") or []
        tc = [t for t in tags if str(t).startswith("task_class:")][:3]
        tag_s = f" · {','.join(tc)}" if tc else ""
        lines.append(f"- **`{lid}`** (score={sc} plan={plan}{tag_s}) {one}")
        src_note = h.get("source_excerpt_cap") or ""
        if src_note:
            sn = src_note.replace("\n", " ").strip()
            if len(sn) > one_line_chars:
                sn = sn[: one_line_chars - 1] + "…"
            lines.append(f"  - src: {sn}")

    lines.append("")
    lines.append(f"lessons: cite {', '.join(cite_ids)}")
    text = "\n".join(lines)
    if len(text) > max_chars:
        text = text[: max_chars - 1] + "…"
    return text


def _plan_tokens(plan_slug: str) -> set[str]:
    """Split multi-slug cells like 'PCVH1 · FCP1' into uppercase tokens."""
    if not plan_slug:
        return set()
    parts = re.split(r"[\s,·|/]+", plan_slug.strip())
    return {p.upper() for p in parts if p and p not in {"·", "|"}}


def _expand_plan_query(plan_id: str | None) -> set[str]:
    if not plan_id or not str(plan_id).strip():
        return set()
    pid = str(plan_id).strip().upper()
    out = {pid}
    out |= set(PLAN_ALIASES.get(pid, frozenset()))
    return out


def _norm_tag(t: str) -> str:
    return t.strip().lower()


def _row_tag_set(row: dict) -> set[str]:
    tags = {_norm_tag(t) for t in (row.get("pattern_tags") or []) if t and t.strip()}
    # plan tokens as tags for overlap
    for p in _plan_tokens(row.get("plan_slug") or ""):
        tags.add(p.lower())
    return tags


def _query_tag_set(keywords: list[str]) -> set[str]:
    """Keywords that are tag-like (task_class:*, kebab tokens, plan-ish ids)."""
    out: set[str] = set()
    for kw in keywords:
        k = _norm_tag(kw)
        if not k:
            continue
        out.add(k)
        # split "task_class:build,REA1" style already pre-split; also allow space phrases
        for part in re.split(r"[\s,]+", k):
            if part:
                out.add(part)
    return out


def _score(
    row: dict,
    *,
    plan_id: str | None,
    keywords: list[str],
) -> tuple[float, dict]:
    """Return (score, debug). Score 0 = structural no-hit (D9) when query non-empty."""
    debug: dict = {"plan_hit": False, "tag_overlap": [], "mode": "ltl1_w3"}
    q_plans = _expand_plan_query(plan_id)
    r_plans = _plan_tokens(row.get("plan_slug") or "")
    plan_hit = bool(q_plans & r_plans)
    debug["plan_hit"] = plan_hit

    row_tags = _row_tag_set(row)
    q_tags = _query_tag_set(keywords)
    # Also treat bare plan_id as tag
    if plan_id:
        q_tags.add(str(plan_id).strip().lower())

    overlap = sorted(row_tags & q_tags)
    debug["tag_overlap"] = overlap

    score = 0.0
    if plan_hit:
        score += 10.0
    for t in overlap:
        if t.startswith("task_class:"):
            score += 8.0
        elif re.fullmatch(r"[a-z0-9][a-z0-9_.-]*", t) and len(t) >= 2:
            score += 5.0

    # Weak boost only when already structural hit — not alone (D9 / noise)
    if score > 0:
        blob = " ".join(
            [
                row.get("excerpt") or "",
                row.get("policy_anchor") or "",
                row.get("lesson_id") or "",
            ]
        ).lower()
        for kw in keywords:
            k = kw.lower().strip()
            if len(k) >= 4 and k in blob and k not in overlap:
                score += 1.0

    return score, debug


def _cosine(a: list[float], b: list[float]) -> float:
    if not a or not b or len(a) != len(b):
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def _fetch_embeddings(texts: list[str], *, base_url: str, model: str, timeout: float = 8.0) -> list[list[float]] | None:
    if not texts:
        return None
    base = base_url.rstrip("/")
    body = json.dumps({"model": model, "input": texts}).encode("utf-8")
    req = urllib.request.Request(
        f"{base}/embeddings",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError, ValueError):
        return None
    items = data.get("data") or []
    if len(items) != len(texts):
        return None
    out: list[list[float]] = []
    for item in sorted(items, key=lambda x: x.get("index", 0)):
        emb = item.get("embedding")
        if not isinstance(emb, list):
            return None
        out.append([float(x) for x in emb])
    return out


def _apply_embed_rerank(
    hits: list[dict],
    *,
    query_text: str,
    base_url: str,
    model: str,
) -> tuple[list[dict], str]:
    if not hits or not query_text.strip():
        return hits, "keyword"
    excerpts = [(h.get("excerpt") or "")[:2000] for h in hits]
    embs = _fetch_embeddings([query_text[:2000], *excerpts], base_url=base_url, model=model)
    if not embs or len(embs) != len(hits) + 1:
        return hits, "keyword"
    qv = embs[0]
    for i, h in enumerate(hits):
        sim = _cosine(qv, embs[i + 1])
        h["embed_sim"] = round(sim, 4)
        h["score"] = round(float(h.get("score") or 0) + sim * 8.0, 2)
    hits.sort(key=lambda x: (-float(x.get("score") or 0), x.get("lesson_id") or ""))
    return hits, "keyword+embed"


def query(
    *,
    plan_id: str | None = None,
    keywords: list[str] | None = None,
    top_k: int = DEFAULT_TOP_K,
    index_path: Path | None = None,
    content_root: Path | None = None,
    include_tabletop: bool = False,
    use_embed: bool = False,
    embed_base: str | None = None,
    embed_model: str | None = None,
    include_source_excerpt: bool = False,
    source_excerpt_chars: int = DEFAULT_SOURCE_EXCERPT_CHARS,
) -> tuple[list[dict], str]:
    keywords = keywords or []
    path = index_path or DEFAULT_INDEX
    root = content_root or path.resolve().parent.parent
    raw = load_lessons_index(path)
    results: list[tuple[float, dict]] = []
    empty_query = not (plan_id or keywords)
    for row in raw:
        gate = (row.get("closure_gate") or "").lower()
        if gate == "tabletop_fixture" and not include_tabletop:
            continue
        s, dbg = _score(row, plan_id=plan_id, keywords=keywords)
        # D9: structural empty — drop zero scores when query present
        if s <= 0 and not empty_query:
            continue
        if s <= 0 and empty_query:
            # Unscoped list not a task-load path; keep tiny score only if caller wants all
            s = 0.1
        src = row.get("source_file") or ""
        # INDEX one-line only by default (W4 — no full INC body)
        excerpt = (row.get("excerpt") or "").strip()
        source_cap = ""
        if include_source_excerpt:
            source_cap = _read_source_excerpt(src, root, max_chars=source_excerpt_chars)
        hit = {
            "lesson_id": row["lesson_id"],
            "score": round(s, 2),
            "plan_slug": row.get("plan_slug"),
            "incident_id": row.get("incident_id") or None,
            "date_utc": row.get("date_utc"),
            "closure_gate": row.get("closure_gate"),
            "policy_anchor": row.get("policy_anchor"),
            "pattern_tags": row.get("pattern_tags"),
            "excerpt": excerpt,
            "source_excerpt_cap": source_cap,
            "source_file": src,
            "provenance": PROVENANCE_NOTE,
            "match": dbg,
        }
        results.append((s, hit))
    results.sort(key=lambda x: (-x[0], x[1]["lesson_id"]))
    hits = [h for _, h in results[: max(0, top_k)]]
    ranking = "ltl1_tag_plan"
    if use_embed and hits:
        qparts = []
        if plan_id:
            qparts.append(plan_id)
        qparts.extend(keywords)
        base = embed_base or os.environ.get("GROK_PROXY_BASE_URL") or DEFAULT_EMBED_BASE
        model = embed_model or os.environ.get("INC1_EMBED_MODEL") or "nomic-embed-text"
        hits, ranking = _apply_embed_rerank(hits, query_text=" ".join(qparts), base_url=base, model=model)
        ranking = f"ltl1_tag_plan+{ranking}"
    return hits, ranking


def _split_keywords(raw: str) -> list[str]:
    if not raw or not raw.strip():
        return []
    # comma-separated or whitespace; keep task_class:foo intact
    parts: list[str] = []
    for chunk in raw.replace(";", ",").split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        if " " in chunk and not chunk.startswith("task_class:"):
            parts.extend(p for p in chunk.split() if p.strip())
        else:
            parts.append(chunk)
    return parts


def main() -> int:
    ap = argparse.ArgumentParser(
        description="INC1/LTL1 lessons-query — LESSONS_INDEX; tag-set + plan aliases (W3)."
    )
    ap.add_argument("--plan-id", "--plan", dest="plan_id", default=None, help="Plan slug e.g. REA1, LTL1")
    ap.add_argument(
        "--keywords",
        "-k",
        default="",
        help="Comma/space-separated tags & keywords (prefer task_class:* from LESSON_LABEL_VOCAB)",
    )
    ap.add_argument(
        "--query",
        "-q",
        default="",
        help="Free-text query (merged into keywords; LTL1 envelope Goal+Tags)",
    )
    ap.add_argument("--top-k", type=int, default=DEFAULT_TOP_K, help=f"Default {DEFAULT_TOP_K} (LTL1 Q4)")
    ap.add_argument(
        "--max-chars",
        type=int,
        default=DEFAULT_MAX_CHARS,
        help=f"Pack budget (default {DEFAULT_MAX_CHARS}, LTL1 Q3)",
    )
    ap.add_argument(
        "--one-line-chars",
        type=int,
        default=DEFAULT_ONE_LINE_CHARS,
        help=f"Cap per INDEX one-liner in pack (default {DEFAULT_ONE_LINE_CHARS})",
    )
    ap.add_argument(
        "--with-source-excerpt",
        action="store_true",
        help="Attach capped ## Excerpt from source file (not full INC; default off)",
    )
    ap.add_argument(
        "--source-excerpt-chars",
        type=int,
        default=DEFAULT_SOURCE_EXCERPT_CHARS,
        help=f"Cap for --with-source-excerpt (default {DEFAULT_SOURCE_EXCERPT_CHARS})",
    )
    ap.add_argument("--format-pack", action="store_true", help="Print LTL1 pack (one-liners + cite line)")
    ap.add_argument("--index", type=Path, default=DEFAULT_INDEX, help="LESSONS_INDEX.md path")
    ap.add_argument("--include-tabletop", action="store_true", help="Include tabletop_fixture rows (smokes)")
    ap.add_argument(
        "--embed",
        action="store_true",
        help="Optional rerank via :8000 /v1/embeddings (LLA1 accelerator; fail-open)",
    )
    ap.add_argument("--embed-base", default=None, help=f"OpenAI-compatible base (default {DEFAULT_EMBED_BASE})")
    ap.add_argument("--embed-model", default=None, help="Embedding model (default INC1_EMBED_MODEL or nomic-embed-text)")
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args()
    kws = _split_keywords(args.keywords) + _split_keywords(args.query)
    hits, ranking = query(
        plan_id=args.plan_id,
        keywords=kws,
        top_k=args.top_k,
        index_path=args.index,
        include_tabletop=args.include_tabletop,
        use_embed=args.embed,
        embed_base=args.embed_base,
        embed_model=args.embed_model,
        include_source_excerpt=bool(args.with_source_excerpt),
        source_excerpt_chars=args.source_excerpt_chars,
    )
    pack = format_pack(hits, max_chars=args.max_chars, one_line_chars=args.one_line_chars)
    if args.format_pack:
        print(pack)
        return 0
    if args.as_json:
        print(
            json.dumps(
                {
                    "hits": hits,
                    "count": len(hits),
                    "ranking_method": ranking,
                    "embed_requested": bool(args.embed),
                    "top_k": args.top_k,
                    "pack_text": pack,
                    "pack_chars": len(pack),
                    "max_chars": args.max_chars,
                    "provenance_note": PROVENANCE_NOTE,
                },
                indent=2,
            )
        )
        return 0
    if not hits:
        print("No lesson hits (structural empty or gated index; candidates never queried).")
        print("LTL1: emit lessons: no-hit (checked) when task-load query was non-empty.")
        return 0
    for i, h in enumerate(hits, 1):
        print(f"--- hit {i} score={h['score']} lesson_id={h['lesson_id']}")
        print(f"plan={h['plan_slug']} incident={h['incident_id']} closed={h['closure_gate']}")
        print(f"anchor={h['policy_anchor']} tags={','.join(h['pattern_tags'] or [])}")
        m = h.get("match") or {}
        if m:
            print(f"match plan_hit={m.get('plan_hit')} tag_overlap={m.get('tag_overlap')}")
        print(h["excerpt"][:500])
        if h.get("source_excerpt_cap"):
            print(f"src_cap={h['source_excerpt_cap'][:200]}")
        print(f"source={h['source_file']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())