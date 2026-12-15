#!/usr/bin/env python3
"""REC1 W3: query ops recall index + build INJ1 injection_pack.td slice."""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

HUB = Path(__file__).resolve().parents[1]
OPS_INDEX = HUB / "recall" / "ops" / "index" / "ops_rows.jsonl"

TD_MAX_CHARS = 600
TD_MAX_LINES = 12
DEFAULT_TOP_K = 3

PROFILES: dict[str, dict] = {
    "default": {
        "top_k": DEFAULT_TOP_K,
        "excerpt_max": 180,
        "pack_max_chars": TD_MAX_CHARS,
        "raw_expand": 0,
        "topic_seeds": [],
    },
    "metagoal_discuss": {
        "top_k": 8,
        "excerpt_max": 600,
        "pack_max_chars": 5000,
        "raw_expand": 2,
        "topic_seeds": ["metagoal", "story-attach", "distinction", "overlay"],
    },
}


def _parse_utc(s: str) -> datetime | None:
    try:
        return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def superseded_capture_ids(rows: list[dict]) -> set[str]:
    out: set[str] = set()
    for row in rows:
        for sid in row.get("supersedes") or []:
            if sid:
                out.add(str(sid))
    return out


def load_ops_rows(index_path: Path | None = None) -> list[dict]:
    path = index_path or OPS_INDEX
    if not path.is_file():
        return []
    rows: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


# AMR1 W2.7 live trial (2026-08-04): default match-quality scoring.
# Rollback: REC1_SCORE_MODE=legacy
# Modes: wb_field (default) | legacy | match_quality | amr1 | substring
# Unknown modes fail closed (Phase D G1) — no silent fall-through to wb_field.
import os as _os

_VALID_SCORE_MODES = frozenset(
    {"wb_field", "match_quality", "amr1", "legacy", "substring"}
)
_LEGACY_MODES = frozenset({"legacy", "substring"})


def resolve_score_mode(raw: str | None = None) -> str:
    """Resolve REC1_SCORE_MODE; raise ValueError on unknown (fail closed)."""
    if raw is None:
        env = _os.environ.get("REC1_SCORE_MODE")
        m = (env if env is not None else "wb_field").strip().lower()
    else:
        m = raw.strip().lower()
    if not m:
        m = "wb_field"
    if m not in _VALID_SCORE_MODES:
        raise ValueError(
            f"REC1_SCORE_MODE={m!r} unknown; "
            f"use one of: {', '.join(sorted(_VALID_SCORE_MODES))}"
        )
    return m


try:
    SCORE_MODE = resolve_score_mode()
except ValueError as _score_mode_err:
    print(str(_score_mode_err), file=sys.stderr)
    raise SystemExit(2) from _score_mode_err

_STOPWORDS = frozenset(
    {
        "a",
        "an",
        "the",
        "is",
        "are",
        "was",
        "were",
        "be",
        "to",
        "of",
        "in",
        "on",
        "for",
        "and",
        "or",
        "how",
        "do",
        "i",
        "what",
        "who",
        "which",
        "with",
        "then",
        "this",
        "that",
        "it",
        "as",
        "at",
        "by",
        "from",
        "not",
        "no",
    }
)


def trail_keywords(trail: str, *, mode: str | None = None) -> list[str]:
    """Split trail into keywords; drop stopwords for match-quality modes."""
    m = mode if mode is not None else SCORE_MODE
    raw = [k for k in re.split(r"[\s—,\-]+", (trail or "").strip()) if k]
    if m in _LEGACY_MODES:
        return raw
    return [k for k in raw if k.lower() not in _STOPWORDS and len(k) > 1]


def _match_substring(hay: str, kw: str) -> bool:
    return kw.lower() in (hay or "").lower()


def _match_word_boundary(hay: str, kw: str) -> bool:
    if not hay or not kw:
        return False
    try:
        return re.search(r"\b" + re.escape(kw) + r"\b", hay, flags=re.I) is not None
    except re.error:
        return _match_substring(hay, kw)


def _type_and_plan_bonus(
    row: dict, *, plan_id: str | None, topics: list[str]
) -> float:
    score = 0.0
    if row.get("type") == "outcome_event":
        if row.get("verdict") == "hit":
            score += 0.5
        elif row.get("verdict") == "miss" and row.get("epistemic") == "closes_path":
            score += 0.35
    rid = (plan_id or "").strip().upper()
    rplan = (row.get("plan_id") or "").strip().upper()
    if rid and rplan and rid == rplan:
        score += 4.0
    row_topics = {t.lower() for t in (row.get("topics") or [])}
    for t in topics:
        if t.lower() in row_topics:
            score += 2.0
    return score


def _recency_bonus(row: dict) -> float:
    created = _parse_utc(row.get("created_utc") or "")
    if not created:
        return 0.0
    age_days = (datetime.now(timezone.utc) - created).total_seconds() / 86400
    return max(0.0, 1.5 - age_days * 0.05)


def _score_row_legacy(
    row: dict,
    *,
    plan_id: str | None,
    topics: list[str],
    keywords: list[str],
) -> float:
    """Pre-AMR1 substring sum bonuses (rollback)."""
    if not row.get("ops_visible"):
        return -1.0
    score = _type_and_plan_bonus(row, plan_id=plan_id, topics=topics)
    entry = (row.get("entry_point") or "").lower()
    blob = " ".join(
        [
            row.get("excerpt") or "",
            row.get("goal") or "",
            entry,
            " ".join(row.get("recall_hooks") or []),
            " ".join(row.get("topics") or []),
        ]
    ).lower()
    for kw in keywords:
        kl = kw.lower()
        if kl in blob:
            score += 1.0
        if kl in entry:
            score += 2.5
        for h in row.get("recall_hooks") or []:
            if kl in (h or "").lower():
                score += 2.0
    for t in topics:
        if t.lower() in entry:
            score += 1.0
    score += _recency_bonus(row)
    return score


def _score_row_wb_field(
    row: dict,
    *,
    plan_id: str | None,
    topics: list[str],
    keywords: list[str],
) -> float:
    """AMR1 live trial: word-boundary + field-weighted max-per-keyword (not sum)."""
    if not row.get("ops_visible"):
        return -1.0
    score = _type_and_plan_bonus(row, plan_id=plan_id, topics=topics)
    entry = row.get("entry_point") or ""
    hooks_list = list(row.get("recall_hooks") or [])
    topics_s = " ".join(row.get("topics") or [])
    goal = row.get("goal") or ""
    excerpt = row.get("excerpt") or ""
    match = _match_word_boundary
    for kw in keywords:
        best = 0.0
        if match(entry, kw):
            best = max(best, 4.0)
        if any(match(h or "", kw) for h in hooks_list):
            best = max(best, 2.5)
        if match(topics_s, kw):
            best = max(best, 2.0)
        if match(goal, kw):
            best = max(best, 1.5)
        if match(excerpt, kw):
            best = max(best, 0.75)
        score += best
    for t in topics:
        if match(entry, t):
            score += 1.0
    score += _recency_bonus(row)
    return score


def _score_row(
    row: dict,
    *,
    plan_id: str | None,
    topics: list[str],
    keywords: list[str],
    mode: str | None = None,
) -> float:
    """Dispatch by REC1_SCORE_MODE (default wb_field after AMR1 W2.7)."""
    m = mode if mode is not None else SCORE_MODE
    if m in _LEGACY_MODES:
        return _score_row_legacy(
            row, plan_id=plan_id, topics=topics, keywords=keywords
        )
    # wb_field | match_quality | amr1
    return _score_row_wb_field(
        row, plan_id=plan_id, topics=topics, keywords=keywords
    )


def query(
    *,
    plan_id: str | None = None,
    topics: list[str] | None = None,
    keywords: list[str] | None = None,
    top_k: int = DEFAULT_TOP_K,
    index_path: Path | None = None,
    profile: str = "default",
    include_superseded: bool = False,
    types: list[str] | None = None,
) -> list[dict]:
    prof = PROFILES.get(profile) or PROFILES["default"]
    if profile != "default" and not topics:
        topics = list(prof.get("topic_seeds") or [])
    else:
        topics = list(topics or [])
    for seed in prof.get("topic_seeds") or []:
        if seed not in topics:
            topics.append(seed)
    keywords = keywords or []
    if profile == "metagoal_discuss" and top_k == DEFAULT_TOP_K:
        top_k = int(prof.get("top_k", DEFAULT_TOP_K))
    rows = load_ops_rows(index_path)
    superseded = superseded_capture_ids(rows)
    scored: list[tuple[float, dict]] = []
    for row in rows:
        cid = row.get("capture_id")
        if not include_superseded and cid and cid in superseded:
            continue
        if types and row.get("type") not in types:
            if profile != "metagoal_discuss":
                continue
        if profile == "metagoal_discuss":
            row_topics = {t.lower() for t in (row.get("topics") or [])}
            meta_type = row.get("type") in (
                "metagoal_nuance",
                "metagoal_consolidated",
                "discuss_capture",
            )
            meta_topic = bool(row_topics & {"metagoal", "story-attach", "draft-meta", "mrn1"})
            if not meta_type and not meta_topic and row.get("source") != "meta_discuss_close":
                if row.get("plan_id", "").upper() not in ("META", "MRN1"):
                    continue
        s = _score_row(row, plan_id=plan_id, topics=topics, keywords=keywords)
        if s >= 0:
            scored.append((s, row))
    scored.sort(key=lambda x: (-x[0], x[1].get("created_utc") or ""))
    return [r for _, r in scored[:top_k]]


def format_profile_pack(hits: list[dict], *, profile: str = "default") -> str:
    prof = PROFILES.get(profile) or PROFILES["default"]
    excerpt_max = int(prof.get("excerpt_max", 180))
    pack_max = int(prof.get("pack_max_chars", TD_MAX_CHARS))
    if not hits:
        return ""
    title = "**REC1 metagoal discuss pack:**" if profile == "metagoal_discuss" else "**REC1 Td (ops index):**"
    lines = [title]
    for h in hits:
        cid = h.get("capture_id", "?")
        topics = ",".join(h.get("topics") or [])
        ep = (h.get("entry_point") or "").replace("\n", " ").strip()
        if ep and len(ep) > 120:
            ep = ep[:117] + "…"
        hooks = ",".join(h.get("recall_hooks") or [])
        excerpt = (h.get("excerpt") or "").replace("\n", " ").strip()
        if len(excerpt) > excerpt_max:
            excerpt = excerpt[: excerpt_max - 1] + "…"
        line = f"- `{cid}` [{topics}] {excerpt}"
        if ep:
            line += f" · entry: {ep}"
        if hooks:
            line += f" · hooks: {hooks}"
        lines.append(line)
    text = "\n".join(lines)
    if len(text) > pack_max:
        text = text[: pack_max - 1] + "…"
    return text


def format_td_text(hits: list[dict]) -> str:
    if not hits:
        return ""
    lines = ["**REC1 Td (ops index):**"]
    for h in hits:
        cid = h.get("capture_id", "?")
        topics = ",".join(h.get("topics") or [])
        excerpt = (h.get("excerpt") or "").replace("\n", " ").strip()
        if len(excerpt) > 180:
            excerpt = excerpt[:177] + "…"
        lines.append(f"- `{cid}` [{topics}] {excerpt}")
    text = "\n".join(lines)
    if len(text) > TD_MAX_CHARS:
        text = text[: TD_MAX_CHARS - 1] + "…"
    return text


def build_td_block(
    *,
    plan_id: str | None = None,
    topics: list[str] | None = None,
    hub: Path | None = None,
) -> dict | None:
    index_path = (hub or HUB) / "recall" / "ops" / "index" / "ops_rows.jsonl"
    topics = list(topics or [])
    if plan_id and plan_id.upper() not in {t.upper() for t in topics}:
        topics.append(plan_id)
    hits = query(plan_id=plan_id, topics=topics, top_k=DEFAULT_TOP_K, index_path=index_path)
    if not hits:
        return None
    td_text = format_td_text(hits)
    if not td_text:
        return None
    return {
        "plan_id": "REC1",
        "subordinate_to": "injection_pack.t0_text",
        "query_plan_id": plan_id,
        "query_topics": topics,
        "hit_count": len(hits),
        "capture_ids": [h.get("capture_id") for h in hits],
        "td_text": td_text,
        "td_line_count": len([ln for ln in td_text.splitlines() if ln.strip()]),
        "td_max_lines": TD_MAX_LINES,
        "td_max_chars": TD_MAX_CHARS,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="REC1 ops recall index")
    parser.add_argument("--plan-id", default=None)
    parser.add_argument("--topics", default="", help="Comma-separated")
    parser.add_argument("--trail", default="", help="Keyword trail (space-separated)")
    parser.add_argument("--top-k", type=int, default=DEFAULT_TOP_K)
    parser.add_argument("--profile", default="default", choices=sorted(PROFILES.keys()))
    parser.add_argument(
        "--include-superseded",
        action="store_true",
        help="MRN1: include rows superseded by consolidate",
    )
    parser.add_argument("--format-pack", action="store_true", help="Print profile pack text")
    parser.add_argument("--hub", type=Path, default=HUB)
    parser.add_argument("--build-td", action="store_true", help="JSON td block for INJ1")
    parser.add_argument("--graph-for", default="", help="REC1 W5 — 1-hop linked rows for capture_id")
    parser.add_argument("--effective-verdict-for", default="", help="REC1 W5 — tip outcome for discuss capture_id")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if args.graph_for:
        from rec1_outcome import graph_neighbors

        hits = graph_neighbors(args.graph_for.strip())
        print(json.dumps(hits, indent=2, ensure_ascii=False))
        return 0

    if args.effective_verdict_for:
        from rec1_outcome import effective_outcome_for_about

        row = effective_outcome_for_about(args.effective_verdict_for.strip())
        print(json.dumps(row, indent=2, ensure_ascii=False) if row else "null")
        return 0

    topics = [t.strip() for t in args.topics.split(",") if t.strip()]
    keywords = trail_keywords(args.trail)
    # Phase D G1: always show resolved mode (stderr) so rollback typos are visible
    print(f"rec1 score_mode={SCORE_MODE}", file=sys.stderr)

    if args.build_td:
        block = build_td_block(plan_id=args.plan_id, topics=topics, hub=args.hub)
        print(json.dumps(block, indent=2, ensure_ascii=False) if block else "null")
        return 0

    hits = query(
        plan_id=args.plan_id,
        topics=topics,
        keywords=keywords,
        top_k=args.top_k,
        index_path=args.hub / "recall" / "ops" / "index" / "ops_rows.jsonl",
        profile=args.profile,
        include_superseded=args.include_superseded,
    )
    if args.format_pack:
        print(format_profile_pack(hits, profile=args.profile))
        return 0
    if args.json:
        print(json.dumps(hits, indent=2, ensure_ascii=False))
    else:
        for h in hits:
            print(h.get("capture_id"), h.get("topics"), (h.get("excerpt") or "")[:80])
    return 0


if __name__ == "__main__":
    sys.exit(main())