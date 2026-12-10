#!/usr/bin/env python3
"""Deterministic citation check for persona-council seat outputs. Pure stdlib, no model calls.

For each r1-<slug>.md in a run dir:
  - every cited rule id ([XX-NN], [MP-P1, MP-P2], ...) and every id in the JSON footer's
    "rules" list must exist as a rule heading in that seat's own RULES.md;
  - every quote must be a verbatim substring of that seat's RULES.md, after normalising only
    curly quotes and whitespace. Quotes are «guillemet»-wrapped (the format seats are told to use);
    any straight or curly double-quoted span of 5+ words is checked too, so a seat that ignores the
    format can't slip a made-up quote past. A quote with an ellipsis is checked fragment by fragment.
Writes verify.json and checked/r1-<slug>.md (bad lines struck) for the devil and chair to read.

Usage: verify.py <run-dir> [--repo <root>] [--seats a,b]
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_REPO = HERE.parent

_QUOTE_MAP = str.maketrans({
    "“": '"', "”": '"', "„": '"', "‟": '"', "″": '"',
    "‘": "'", "’": "'", "‚": "'", "‛": "'", "′": "'",
    "«": '"', "»": '"',
})
_ID_TOKEN = re.compile(r"^[A-Za-z]{1,4}-?[A-Za-z]?\d{1,3}$|^\d{1,3}$")
_BRACKET = re.compile(r"\[([^\[\]\n]{1,80})\]")
_GUILLEMET = re.compile(r"«([^«»]{3,})»")
_DQ_CHARS = '"\u201c\u201d'
_ELLIPSIS = re.compile(r"\s*(?:\.\.\.|…|\[\.\.\.\])\s*")
MIN_LOOSE_WORDS = 5


def normalize(s: str) -> str:
    """Only curly-quote and whitespace normalisation, per the council design."""
    return re.sub(r"\s+", " ", s.translate(_QUOTE_MAP)).strip()


def load_seats(repo: Path) -> dict:
    data = json.loads((HERE / "seats.json").read_text())
    return {s["slug"]: s for s in data["seats"]}


def rule_ids(seat: dict, text: str) -> dict:
    """Map every accepted spelling (canonical cite form, raw heading id) -> canonical id."""
    rx = re.compile(seat["heading_regex"])
    ids = {}
    for line in text.splitlines():
        m = rx.match(line)
        if m:
            raw = m.group(1)
            canon = seat["cite_format"].format(id=raw)
            ids[canon.upper()] = canon
            ids[raw.upper()] = canon
            # tolerate zero-padding drift: AD-1 == AD-01, PG-07 == PG-7
            ids[re.sub(r"(\D)0+(\d)", r"\1\2", canon.upper())] = canon
    return ids


def _pad_norm(tok: str) -> str:
    return re.sub(r"(\D)0+(\d)", r"\1\2", tok.upper())


def cited_ids(line: str):
    """Yield id-shaped tokens inside [ ... ] brackets on a line. Markdown links [x](y) are skipped."""
    for m in _BRACKET.finditer(line):
        if line[m.end():m.end() + 1] == "(":
            continue
        for tok in re.split(r"[,;/\s]+", m.group(1).strip()):
            tok = tok.strip().strip("`*")
            if tok and _ID_TOKEN.match(tok) and re.search(r"\d", tok):
                yield tok


def quotes_in(line: str):
    """Yield (quote, kind). kind = 'marked' for «...», 'loose' for a 5+ word double-quoted span."""
    for m in _GUILLEMET.finditer(line):
        yield m.group(1), "marked"
    stripped = _GUILLEMET.sub(" ", line)
    # pair double-quote marks in order (1st-2nd, 3rd-4th, ...) so text BETWEEN two quotes is never read as one
    marks = [i for i, ch in enumerate(stripped) if ch in _DQ_CHARS]
    for a, b in zip(marks[0::2], marks[1::2]):
        q = stripped[a + 1:b]
        if len(q.split()) >= MIN_LOOSE_WORDS:
            yield q, "loose"


def quote_ok(quote: str, hay_norm: str) -> bool:
    frags = [f for f in _ELLIPSIS.split(normalize(quote)) if f.strip()]
    frags = [f.strip(" ,;:") for f in frags]
    frags = [f for f in frags if len(f) >= 3]
    if not frags:
        return True
    return all(f in hay_norm for f in frags)


def footer(text: str):
    """Last JSON object in the text that has a "position" key, or None."""
    cands = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, flags=re.S)
    cands += re.findall(r"(\{[^{}]*\"position\"[^{}]*\})", text, flags=re.S)
    for c in reversed(cands):
        try:
            obj = json.loads(c)
        except ValueError:
            continue
        if isinstance(obj, dict) and "position" in obj:
            return obj
    return None


def check_text(seat: dict, rules_text: str, out_text: str, question_text: str = "") -> dict:
    ids = rule_ids(seat, rules_text)
    hay = normalize(rules_text)
    q_hay = normalize(question_text)
    bad_ids, bad_quotes, good_ids, good_quotes, loose_ok = [], [], set(), 0, 0
    struck_lines = []
    checked = []
    in_fence = False
    for n, line in enumerate(out_text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            checked.append(line)
            continue
        if in_fence:  # JSON footer ids are checked separately below
            checked.append(line)
            continue
        problems = []
        for tok in cited_ids(line):
            canon = ids.get(tok.upper()) or ids.get(_pad_norm(tok))
            if canon:
                good_ids.add(canon)
            else:
                bad_ids.append({"line": n, "id": tok})
                problems.append(f"unknown rule id {tok}")
        for q, kind in quotes_in(line):
            if quote_ok(q, hay):
                good_quotes += 1
                loose_ok += kind == "loose"
            elif kind == "loose" and q_hay and quote_ok(q, q_hay):
                continue  # quoting the question back is not a rulebook quote
            else:
                bad_quotes.append({"line": n, "quote": q, "kind": kind})
                problems.append(f"quote not in rulebook ({kind})")
        if problems:
            struck_lines.append(n)
            checked.append(f"~~[STRUCK by verify: {'; '.join(problems)}]~~ ~~{line.strip()}~~")
        else:
            checked.append(line)
    foot = footer(out_text)
    footer_bad = []
    if foot:
        for tok in foot.get("rules") or []:
            tok = str(tok).strip().strip("[]")
            canon = ids.get(tok.upper()) or ids.get(_pad_norm(tok))
            if canon:
                good_ids.add(canon)
            else:
                footer_bad.append(tok)
    return {
        "rulebook_rules": len(set(ids.values())),
        "cited_ok": sorted(good_ids),
        "fabricated_ids": bad_ids,
        "footer_fabricated_ids": footer_bad,
        "quotes_ok": good_quotes,
        "loose_quotes_ok": loose_ok,
        "fabricated_quotes": bad_quotes,
        "struck_lines": struck_lines,
        "footer": foot,
        "flagged": bool(bad_ids or bad_quotes or footer_bad),
        "checked_text": "\n".join(checked) + "\n",
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--repo", default=str(DEFAULT_REPO))
    ap.add_argument("--seats", default="")
    a = ap.parse_args(argv)
    run = Path(a.run_dir)
    repo = Path(a.repo)
    seats = load_seats(repo)
    want = [s for s in a.seats.split(",") if s] or list(seats)
    qn = run / "question-neutral.md"
    qtext = (qn.read_text() if qn.exists() else "") + "\n" + ((run / "question.md").read_text() if (run / "question.md").exists() else "")
    (run / "checked").mkdir(exist_ok=True)
    report = {"seats": {}, "totals": {}}
    tot = {"seats_checked": 0, "seats_flagged": 0, "ids_ok": 0, "fabricated_ids": 0, "quotes_ok": 0, "fabricated_quotes": 0,
           "fabricated_marked_quotes": 0, "fabricated_loose_quotes": 0}
    for slug in want:
        f = run / f"r1-{slug}.md"
        if slug not in seats or not f.exists():
            continue
        seat = seats[slug]
        res = check_text(seat, (repo / seat["rulebook"]).read_text(), f.read_text(), qtext)
        (run / "checked" / f.name).write_text(res.pop("checked_text"))
        report["seats"][slug] = res
        tot["seats_checked"] += 1
        tot["seats_flagged"] += res["flagged"]
        tot["ids_ok"] += len(res["cited_ok"])
        tot["fabricated_ids"] += len(res["fabricated_ids"]) + len(res["footer_fabricated_ids"])
        tot["quotes_ok"] += res["quotes_ok"]
        tot["fabricated_quotes"] += len(res["fabricated_quotes"])
        tot["fabricated_marked_quotes"] += sum(q["kind"] == "marked" for q in res["fabricated_quotes"])
        tot["fabricated_loose_quotes"] += sum(q["kind"] == "loose" for q in res["fabricated_quotes"])
    report["totals"] = tot
    (run / "verify.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(tot))
    return 0


if __name__ == "__main__":
    sys.exit(main())
