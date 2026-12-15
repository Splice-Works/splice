#!/usr/bin/env python3
"""MP1: unified read API — lessons + REC1 + MICRO1 cheap-miss (find-only, rank 7)."""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

HUB = Path(__file__).resolve().parents[1]
_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

AUTHORITY_RANK = 7
PROVENANCE_HEADER = (
    "MP1 context only — not CANON_AUTHORITY rank 1–4; find + cite, no extrapolate."
)
DEFAULT_MAX_CHARS = 3000
DEFAULT_TOP_K = 8
VALID_KINDS = frozenset({"lesson", "rec1", "micro"})
# Q15: auto-include micro on these events even when --kinds is the default pair
MICRO_AUTO_EVENTS = frozenset({"execution", "discuss_plan"})
MICRO_TOP_K = 3
MICRO_PROVENANCE = (
    "MICRO1 private log — not canon; rank 7 find+cite only."
)
MICRO_SOURCE = "audit/micro-hits.jsonl"
# MEMLOOP1 W1 event taxonomy (see runbooks/MEMLOOP1_RETRIEVE.md)
VALID_EVENTS = frozenset(
    {
        "session_start",
        "execution",
        "policy_meta",
        "discuss_plan",
        "failure",
        "recall",
        "",  # unset
    }
)


def _load_lessons_query():
    path = _SCRIPTS / "lessons-query.py"
    spec = importlib.util.spec_from_file_location("lessons_query_mod", path)
    if not spec or not spec.loader:
        raise RuntimeError("lessons-query.py not found")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _import_recall_index():
    import recall_index as ri

    return ri


def _keywords_from_query(query: str, extra: list[str]) -> list[str]:
    """Use REC1 trail_keywords (stopword-aware under wb_field mode)."""
    ri = _import_recall_index()
    if hasattr(ri, "trail_keywords"):
        kws = list(ri.trail_keywords(query or ""))
    else:
        kws = []
        for token in re.split(r"[\s,]+", query or ""):
            t = token.strip()
            if len(t) >= 2:
                kws.append(t)
    for t in extra or []:
        if t and t.lower() not in {x.lower() for x in kws}:
            kws.append(t)
    return kws


def _lesson_hit(raw: dict) -> dict:
    return {
        "kind": "lesson",
        "id": raw.get("lesson_id") or "",
        "score": float(raw.get("score") or 0),
        "excerpt": (raw.get("excerpt") or "").strip(),
        "source_path": raw.get("source_file") or "",
        "authority_rank": AUTHORITY_RANK,
        "provenance": raw.get("provenance") or PROVENANCE_HEADER,
        "plan_id": raw.get("plan_slug"),
        "policy_anchor": raw.get("policy_anchor"),
        "recall_hooks": None,
        "embed_sim": raw.get("embed_sim"),
    }


def _rec1_hit(row: dict, score: float) -> dict:
    hooks = row.get("recall_hooks")
    return {
        "kind": "rec1_ops",
        "id": row.get("capture_id") or "",
        "score": round(score, 2),
        "excerpt": (row.get("excerpt") or "").strip(),
        "source_path": row.get("raw_pointer") or "",
        "authority_rank": AUTHORITY_RANK,
        "provenance": "REC1 ops index — context only; subordinate to L0/T0.",
        "plan_id": row.get("plan_id"),
        "policy_anchor": None,
        "recall_hooks": hooks,
        "entry_point": row.get("entry_point"),
        "topics": row.get("topics"),
        "embed_sim": None,
    }


def _micro_sig_parts(rec: dict) -> tuple[str, str, str, str, str]:
    tool = str(rec.get("tool") or "").strip()
    err = str(rec.get("error_class") or "").strip()
    fix = str(rec.get("fix_class") or "").strip()
    key = f"{tool}|{err}|{fix}".lower()
    cid = f"{tool}/{err}/{fix}"
    return key, cid, tool, err, fix


def _load_micro_deduped(path: Path) -> list[dict]:
    """Dedup tool|error_class|fix_class; keep newest; attach count."""
    if not path.is_file():
        return []
    by_key: dict[str, dict] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        try:
            rec = json.loads(raw)
        except json.JSONDecodeError:
            continue
        if not isinstance(rec, dict):
            continue
        key, cid, tool, err, fix = _micro_sig_parts(rec)
        if not tool and not err and not fix:
            continue
        ts = str(rec.get("at_utc") or "")
        prev = by_key.get(key)
        if prev is None:
            rec["_count"] = 1
            rec["_id"] = cid
            rec["_sig_key"] = key
            by_key[key] = rec
            continue
        prev["_count"] = int(prev.get("_count") or 0) + 1
        if ts >= str(prev.get("at_utc") or ""):
            rec["_count"] = prev["_count"]
            rec["_id"] = cid
            rec["_sig_key"] = key
            by_key[key] = rec
    return list(by_key.values())


def _score_micro(rec: dict, *, kws: list[str], plan_id: str | None) -> tuple[float, bool]:
    hay = " ".join(
        [
            str(rec.get("tool") or ""),
            str(rec.get("error_class") or ""),
            str(rec.get("fix_class") or ""),
            str(rec.get("note") or ""),
            str(rec.get("plan_id") or ""),
        ]
    ).lower()
    kw_score = 0.0
    for kw in kws:
        k = (kw or "").strip().lower()
        if k and k in hay:
            kw_score += 1.0
    rid = (plan_id or "").strip()
    rplan = str(rec.get("plan_id") or "").strip()
    plan_match = bool(rid and rplan and rid.upper() == rplan.upper())
    return kw_score, plan_match


def _micro_excerpt(rec: dict, tool: str, err: str, fix: str) -> str:
    note = str(rec.get("note") or "").replace("\n", " ").strip()
    base = f"{tool} / {err} → {fix}"
    return f"{base} — {note}" if note else base


def _micro_hit(rec: dict, score: float) -> dict:
    cid = rec.get("_id") or ""
    tool = str(rec.get("tool") or "").strip()
    err = str(rec.get("error_class") or "").strip()
    fix = str(rec.get("fix_class") or "").strip()
    return {
        "kind": "micro",
        "id": cid,
        "score": round(score, 2),
        "excerpt": _micro_excerpt(rec, tool, err, fix),
        "source_path": MICRO_SOURCE,
        "authority_rank": AUTHORITY_RANK,
        "provenance": MICRO_PROVENANCE,
        "plan_id": rec.get("plan_id") or None,
        "policy_anchor": None,
        "recall_hooks": None,
        "embed_sim": None,
        "count": int(rec.get("_count") or 1),
    }


def query_micro(
    *,
    hub: Path,
    keywords: list[str],
    plan_id: str | None = None,
    top_k: int = MICRO_TOP_K,
) -> list[dict]:
    """Keyword/plan match over private MICRO1 jsonl. No dump when empty query."""
    kws = [k for k in (keywords or []) if (k or "").strip()]
    pid = (plan_id or "").strip() or None
    if not kws and not pid:
        return []
    recs = _load_micro_deduped(hub / "audit" / "micro-hits.jsonl")
    scored: list[tuple[float, dict]] = []
    for rec in recs:
        kw_score, plan_match = _score_micro(rec, kws=kws, plan_id=pid)
        if not kws:
            if not plan_match:
                continue
            s = 2.0
        elif kw_score <= 0:
            continue
        else:
            s = kw_score + (2.0 if plan_match else 0.0)
        scored.append((s, rec))
    scored.sort(key=lambda x: (-x[0], x[1].get("_id") or ""))
    out: list[dict] = []
    for s, rec in scored[: max(1, min(int(top_k or MICRO_TOP_K), MICRO_TOP_K))]:
        out.append(_micro_hit(rec, s))
    return out


def _cosine(a: list[float], b: list[float]) -> float:
    if not a or not b or len(a) != len(b):
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def _embed_rerank(
    hits: list[dict],
    *,
    query_text: str,
    fetch_embeddings,
) -> tuple[list[dict], str]:
    if not hits or not query_text.strip():
        return hits, "keyword"
    import os

    base = os.environ.get("GROK_PROXY_BASE_URL") or "http://127.0.0.1:8000/v1"
    model = os.environ.get("INC1_EMBED_MODEL") or "nomic-embed-text"
    excerpts = [(h.get("excerpt") or "")[:2000] for h in hits]
    embs = fetch_embeddings([query_text[:2000], *excerpts], base_url=base, model=model)
    if not embs or len(embs) != len(hits) + 1:
        return hits, "keyword"
    qv = embs[0]
    for i, h in enumerate(hits):
        sim = _cosine(qv, embs[i + 1])
        h["embed_sim"] = round(sim, 4)
        h["score"] = round(float(h.get("score") or 0) + sim * 8.0, 2)
    hits.sort(key=lambda x: (-float(x.get("score") or 0), x.get("id") or ""))
    return hits, "keyword+embed"


def plane_query(
    *,
    query: str = "",
    plan_id: str | None = None,
    keywords: list[str] | None = None,
    kinds: list[str] | None = None,
    metagoal: bool = False,
    top_k: int = DEFAULT_TOP_K,
    max_chars: int = DEFAULT_MAX_CHARS,
    use_embed: bool = False,
    event: str | None = None,
    hub: Path | None = None,
) -> dict:
    hub = hub or HUB
    kinds_set = {k.strip().lower() for k in (kinds or ["lesson", "rec1"]) if k.strip()}
    invalid = kinds_set - VALID_KINDS
    if invalid:
        raise ValueError(f"invalid kinds: {invalid}; allowed: {sorted(VALID_KINDS)}")
    event_s = (event or "").strip().lower()
    if event_s not in VALID_EVENTS:
        raise ValueError(
            f"invalid event: {event_s!r}; allowed: "
            f"{sorted(e for e in VALID_EVENTS if e)}"
        )
    # Q15: discuss + execution always run the cheap-miss leg (agents need not pass --kinds)
    if event_s in MICRO_AUTO_EVENTS:
        kinds_set.add("micro")
    micro_leg = "micro" in kinds_set
    # policy/meta events default REC1 to metagoal profile when operator did not set flag
    if event_s == "policy_meta" and not metagoal:
        metagoal = True
    kws = _keywords_from_query(query, keywords or [])

    lq = _load_lessons_query()
    ri = _import_recall_index()
    index_path = hub / "recall" / "ops" / "index" / "ops_rows.jsonl"

    hits: list[dict] = []

    if "lesson" in kinds_set:
        # LTL1 W4: INDEX one-liners only (no full INC body); top_k capped at 3 for lesson leg
        lesson_k = min(top_k, getattr(lq, "DEFAULT_TOP_K", 3))
        lesson_hits, _ = lq.query(
            plan_id=plan_id,
            keywords=kws,
            top_k=lesson_k,
            index_path=hub / "audit" / "LESSONS_INDEX.md",
            content_root=hub,
            use_embed=False,
            include_source_excerpt=False,
        )
        for raw in lesson_hits:
            hits.append(_lesson_hit(raw))

    if "rec1" in kinds_set:
        profile = "metagoal_discuss" if metagoal else "default"
        topics = []
        if plan_id:
            topics.append(plan_id)
        rows = ri.query(
            plan_id=plan_id,
            topics=topics,
            keywords=kws,
            top_k=top_k,
            index_path=index_path,
            profile=profile,
        )
        for row in rows:
            s = ri._score_row(row, plan_id=plan_id, topics=topics, keywords=kws)
            hits.append(_rec1_hit(row, s))

    hits.sort(key=lambda x: (-float(x.get("score") or 0), x.get("id") or ""))
    hits = hits[:top_k]

    ranking = "keyword"
    if use_embed and hits:
        qtext = " ".join([plan_id or "", query, *kws]).strip()
        hits, ranking = _embed_rerank(hits, query_text=qtext, fetch_embeddings=lq._fetch_embeddings)

    if micro_leg:
        hits.extend(
            query_micro(
                hub=hub,
                keywords=kws,
                plan_id=plan_id,
                top_k=MICRO_TOP_K,
            )
        )

    receipt = "cite" if hits else "no-hit"
    pack = format_pack(
        hits,
        max_chars=max_chars,
        event=event_s or None,
        ranking=ranking,
        receipt=receipt,
        micro_leg=micro_leg,
    )
    return {
        "plan_id": "MP1",
        "event": event_s or None,
        "hits": hits,
        "count": len(hits),
        "ranking_method": ranking,
        "receipt": receipt,
        "embed_requested": use_embed,
        "kinds": sorted(kinds_set),
        "metagoal_profile": metagoal,
        "micro_leg": micro_leg,
        "provenance_note": PROVENANCE_HEADER,
        "pack_text": pack,
        "pack_chars": len(pack),
        "max_chars": max_chars,
        # Meta/Critical one-liners: future kind — not in W1 legs (document only)
        "legs_note": (
            "W1 kinds=lesson,rec1; W8 micro auto on execution|discuss_plan "
            "(MICRO1 private log); meta/Critical one-liners join later under same budget"
        ),
    }


def format_pack(
    hits: list[dict],
    *,
    max_chars: int,
    event: str | None = None,
    ranking: str = "keyword",
    receipt: str = "no-hit",
    micro_leg: bool = False,
) -> str:
    """MP1 pack: lesson one-liners (LTL1 W4) + REC1 + optional micro; ≤ max_chars.

    MEMLOOP1 W1: optional memloop receipt header when event is set.
    W8: micro: cite|no-hit only when the cheap-miss leg ran.
    """
    lines = [PROVENANCE_HEADER]
    if event:
        lines.append(
            f"memloop: event={event} ranking={ranking} receipt={receipt}"
        )
    if micro_leg:
        micro_ids = [str(h.get("id") or "") for h in hits if h.get("kind") == "micro" and h.get("id")]
        if micro_ids:
            lines.append(f"micro: cite {', '.join(micro_ids)}")
        else:
            lines.append("micro: no-hit (checked)")
    lines.append("")
    lesson_ids: list[str] = []
    cited_ids: list[str] = []
    for h in hits:
        kind = h.get("kind", "?")
        cid = h.get("id", "?")
        sc = h.get("score", 0)
        ex = (h.get("excerpt") or "").replace("\n", " ").strip()
        # LTL1: keep lesson one-liners short (INDEX excerpt only)
        lim = 220 if kind in ("lesson", "micro") else 400
        if len(ex) > lim:
            ex = ex[: lim - 1] + "…"
        if kind == "lesson":
            lesson_ids.append(cid)
            cited_ids.append(cid)
            plan = h.get("plan_id") or "—"
            line = f"- **[lesson]** `{cid}` (score={sc} plan={plan}) {ex}"
        elif kind == "micro":
            if cid:
                cited_ids.append(cid)
            line = f"- **[micro]** `{cid}` (score={sc}) {ex}"
        else:
            if cid:
                cited_ids.append(cid)
            line = f"- **[{kind}]** `{cid}` (score={sc}) {ex}"
            ep = h.get("entry_point")
            if ep:
                ep_s = str(ep).replace("\n", " ")[:100]
                line += f" · entry: {ep_s}"
            hooks = h.get("recall_hooks")
            if hooks:
                line += f" · hooks: {','.join(hooks[:5])}"
        lines.append(line)
    if lesson_ids:
        lines.append("")
        lines.append(f"lessons: cite {', '.join(lesson_ids)}")
    elif any(h.get("kind") == "lesson" for h in hits) is False and hits:
        pass  # rec1/micro-only pack — no lessons receipt required from plane alone
    elif not hits and event:
        lines.append("lessons: no-hit (checked)" if event == "execution" else f"(no-hit after query)")
    text = "\n".join(lines)
    if len(text) > max_chars:
        text = text[: max_chars - 1] + "…"
    return text


def main() -> int:
    ap = argparse.ArgumentParser(description="MP1 memory plane — unified read")
    ap.add_argument("--query", "-q", default="", help="NL or keywords")
    ap.add_argument("--plan-id", "--plan", dest="plan_id", default=None)
    ap.add_argument("--keywords", "-k", default="", help="Comma-separated extra keywords")
    ap.add_argument(
        "--kinds",
        default="lesson,rec1",
        help=(
            "Comma-separated: lesson, rec1, micro (default lesson,rec1; "
            "micro auto-added on --event execution|discuss_plan)"
        ),
    )
    ap.add_argument(
        "--event",
        default="",
        help=(
            "MEMLOOP1 event class: session_start|execution|policy_meta|"
            "discuss_plan|failure|recall (tags pack receipt; policy_meta enables metagoal)"
        ),
    )
    ap.add_argument(
        "--metagoal",
        action="store_true",
        help="REC1 leg uses metagoal_discuss profile (Q4)",
    )
    ap.add_argument("--top-k", type=int, default=DEFAULT_TOP_K)
    ap.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS)
    ap.add_argument("--embed", action="store_true", help="LLA1 embed rerank; fail-open")
    ap.add_argument("--hub", type=Path, default=HUB)
    ap.add_argument("--json", action="store_true", dest="as_json")
    ap.add_argument("--format-pack", action="store_true", help="Print pack_text only")
    args = ap.parse_args()

    kinds = [x.strip() for x in args.kinds.split(",") if x.strip()]
    kws = [x.strip() for x in args.keywords.split(",") if x.strip()]
    try:
        out = plane_query(
            query=args.query,
            plan_id=args.plan_id,
            keywords=kws,
            kinds=kinds,
            metagoal=args.metagoal,
            top_k=args.top_k,
            max_chars=args.max_chars,
            use_embed=args.embed,
            event=args.event or None,
            hub=args.hub,
        )
    except ValueError as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        return 2

    if args.format_pack:
        print(out.get("pack_text") or "")
        return 0
    if args.as_json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    print(out.get("pack_text") or "No hits.")
    return 0


if __name__ == "__main__":
    sys.exit(main())