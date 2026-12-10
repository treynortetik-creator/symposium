#!/usr/bin/env python3
"""Persona council runner: rulebook seats, neutral framing, independent round 1, citation check,
devil's advocate, chair. See README.md.

Usage:
  run.py <question-file-or-string> --out <dir> [--seats a,b,c] [--models claude|cheap|mix]
         [--via cli|api] [--dry-run] [--concurrency 4] [--timeout 600]

Models:
  claude (default)  every seat on Sonnet, Sonnet framer and devil, Opus chair
  cheap             every seat on Sonnet, Haiku framer, Sonnet chair
  mix               each seat's default_model from seats.json (sonnet or codex), Opus chair

Claude calls go one of two ways (--via, or COUNCIL_VIA):
  cli  headless `claude -p` (Claude Code CLI): no tools, no MCP servers, channel plugins disabled
  api  Anthropic Messages API via the `anthropic` Python SDK (pip install anthropic;
       credentials from `ant auth login` or ANTHROPIC_API_KEY)
codex  `codex exec -s read-only -m $COUNCIL_CODEX_MODEL` (OpenAI Codex CLI), used only by --models mix.
All model calls run from a scratch cwd outside the repo, so no agent can write into it.
A seat backend that fails is retried once, then falls back to Sonnet (noted in status.txt).
"""
import argparse
import concurrent.futures as cf
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
PROMPTS = HERE / "prompts"
sys.path.insert(0, str(HERE))
import verify  # noqa: E402

CODEX_MODEL = os.environ.get("COUNCIL_CODEX_MODEL", "gpt-6.2-sol")
# API model ids for --via api; the CLI takes the short aliases.
API_MODELS = {
    "sonnet": os.environ.get("COUNCIL_MODEL_SONNET", "claude-sonnet-5-5"),
    "haiku": os.environ.get("COUNCIL_MODEL_HAIKU", "claude-haiku-5-5"),
    "opus": os.environ.get("COUNCIL_MODEL_OPUS", "claude-opus-5-5"),
}
# Channel plugins (Telegram, iMessage) start message pollers inside a headless `claude -p`; keep them off.
CLAUDE_SETTINGS = os.environ.get(
    "COUNCIL_CLAUDE_SETTINGS",
    '{"enabledPlugins":{"telegram@claude-plugins-official":false,"imessage@claude-plugins-official":false}}')
VIA = os.environ.get("COUNCIL_VIA", "cli")
TIMEOUT_BIN = shutil.which("gtimeout") or shutil.which("timeout")


def load_seats():
    return json.loads((HERE / "seats.json").read_text())["seats"]


def seat_ids(seat):
    ids = verify.rule_ids(seat, (REPO / seat["rulebook"]).read_text())
    seen, out = set(), []
    for canon in ids.values():
        if canon not in seen:
            seen.add(canon)
            out.append(canon)
    return out


# ---------- model calls ----------

def call_api(backend, prompt, timeout_s):
    """One Messages API call. Returns (ok, text, err)."""
    try:
        import anthropic
    except ImportError:
        return False, "", "the anthropic package is not installed: pip install anthropic"
    try:
        client = anthropic.Anthropic(timeout=timeout_s, max_retries=2)
        msg = client.messages.create(model=API_MODELS[backend], max_tokens=16000,
                                     messages=[{"role": "user", "content": prompt}])
    except anthropic.APIError as e:
        return False, "", f"{type(e).__name__}: {e}"
    if msg.stop_reason == "refusal":
        return False, "", "refusal"
    text = "".join(b.text for b in msg.content if b.type == "text")
    return bool(text.strip()), text.strip() + "\n", ""


def call_model(backend, prompt, scratch, timeout_s, out_file):
    """Run one model call. Returns (ok, text, err)."""
    if backend in ("sonnet", "haiku", "opus") and VIA == "api":
        return call_api(backend, prompt, timeout_s)
    to = [TIMEOUT_BIN, str(timeout_s)] if TIMEOUT_BIN else []
    if backend in ("sonnet", "haiku", "opus"):
        cmd = to + ["claude", "-p", "--model", backend, "--tools", "",
                    "--permission-mode", "dontAsk", "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
                    "--disable-slash-commands", "--no-session-persistence", "--settings", CLAUDE_SETTINGS]
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=scratch)
        text = p.stdout
    elif backend == "codex":
        if not shutil.which("codex"):
            return False, "", "codex CLI not installed"
        last = Path(scratch) / (Path(out_file).name + ".last")
        last.unlink(missing_ok=True)
        cmd = to + ["codex", "exec", "--skip-git-repo-check", "-s", "read-only", "-m", CODEX_MODEL,
                    "-o", str(last), prompt]
        p = subprocess.run(cmd, capture_output=True, text=True, cwd=scratch, stdin=subprocess.DEVNULL)
        text = last.read_text() if last.exists() and last.stat().st_size else p.stdout
    else:
        raise ValueError(f"unknown backend {backend}")
    ok = p.returncode == 0 and bool(text.strip())
    return ok, text.strip() + "\n", (p.stderr or "")[-2000:]


def call_with_fallback(backend, prompt, scratch, timeout_s, out_file):
    """Primary backend, one retry, then Sonnet (one retry). Returns dict for status."""
    attempts = []
    chain = [backend, backend] + (["sonnet", "sonnet"] if backend != "sonnet" else [])
    for b in chain:
        t0 = time.time()
        ok, text, err = call_model(b, prompt, scratch, timeout_s, out_file)
        attempts.append({"backend": b, "ok": ok, "secs": round(time.time() - t0), "err": "" if ok else err.strip()[-300:]})
        if ok:
            return {"ok": True, "text": text, "backend": b, "fallback": b != backend, "attempts": attempts}
    return {"ok": False, "text": "", "backend": None, "fallback": False, "attempts": attempts}


# ---------- prompt builders ----------

def build_seat_prompt(seat, question):
    ids = seat_ids(seat)
    tpl = (PROMPTS / "seat.md").read_text()
    return tpl.format(name=seat["name"], seat=seat["seat"], example_id=ids[0] if ids else "ID",
                      id_list=", ".join(ids), question=question.strip(),
                      rulebook_path=seat["rulebook"], rulebook=(REPO / seat["rulebook"]).read_text())


def takes_block(run, seats, done):
    parts = []
    for s in seats:
        f = run / "checked" / f"r1-{s['slug']}.md"
        if s["slug"] in done and f.exists():
            parts.append(f"\n### {s['name']} rulebook seat ({s['seat']}) [{s['slug']}]\n\n{f.read_text()}")
    return "\n".join(parts)


def tally(vj, seats, done):
    rows, counts = [], {}
    for s in seats:
        if s["slug"] not in done:
            continue
        v = vj["seats"].get(s["slug"], {})
        foot = v.get("footer") or {}
        pos = str(foot.get("position", "?")).upper().replace("DONT", "DON'T")
        counts.setdefault(pos, []).append(s["name"])
        rows.append((s, pos, foot.get("confidence", "?"), foot.get("recommendation", "(no JSON footer)"), v))
    return rows, counts


def tally_text(rows, counts):
    lines = [f"- {pos}: {len(names)} ({', '.join(names)})" for pos, names in sorted(counts.items())]
    lines.append("")
    lines += [f"- {s['name']} ({s['seat']}): {pos}, confidence {conf}. Focus: {rec}" for s, pos, conf, rec, _ in rows]
    return "\n".join(lines)


def verify_text(vj):
    t = vj["totals"]
    lines = [f"{t['seats_checked']} seats checked, {t['seats_flagged']} flagged. Rule ids OK: {t['ids_ok']}, "
             f"fabricated ids: {t['fabricated_ids']}. Quotes OK: {t['quotes_ok']}, fabricated quotes: {t['fabricated_quotes']} "
             f"({t.get('fabricated_marked_quotes', 0)} «marked» quotes, {t.get('fabricated_loose_quotes', 0)} double-quoted phrases "
             f"that are not verbatim, often paraphrases in quote marks)."]
    for slug, v in vj["seats"].items():
        if v["flagged"]:
            bad = [b["id"] for b in v["fabricated_ids"]] + v["footer_fabricated_ids"]
            lines.append(f"- {slug}: fake ids {bad or 'none'}; fake quotes {len(v['fabricated_quotes'])}; struck lines {v['struck_lines']}")
    return "\n".join(lines)


# ---------- main ----------

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("question")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seats", default="")
    ap.add_argument("--models", choices=["claude", "cheap", "mix"], default="claude")
    ap.add_argument("--via", choices=["cli", "api"], default=None, help="how to call Claude (default: COUNCIL_VIA or cli)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--concurrency", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=int(os.environ.get("COUNCIL_TIMEOUT", "600")))
    a = ap.parse_args(argv)
    global VIA
    if a.via:
        VIA = a.via

    all_seats = load_seats()
    if a.seats:
        want = [x.strip() for x in a.seats.split(",") if x.strip()]
        unknown = set(want) - {s["slug"] for s in all_seats}
        if unknown:
            ap.error(f"unknown seats: {sorted(unknown)}")
        seats = [s for s in all_seats if s["slug"] in want]
    else:
        seats = all_seats
    for s in seats:
        if not (REPO / s["rulebook"]).exists():
            ap.error(f"rulebook missing for {s['slug']}: {s['rulebook']}")
        if not seat_ids(s):
            ap.error(f"no rule ids parsed for {s['slug']}: check heading_regex")

    question = a.question
    if len(a.question) < 1024 and "\n" not in a.question:
        try:
            qp = Path(a.question)
            if qp.is_file():
                question = qp.read_text()
        except OSError:  # a long question string is not a path
            pass
    run = Path(a.out)
    run.mkdir(parents=True, exist_ok=True)
    run = run.resolve()
    (run / "question.md").write_text(question.strip() + "\n")
    cheap = a.models == "cheap"
    backend_of = {s["slug"]: (s["default_model"] if a.models == "mix" else "sonnet") for s in seats}
    framer_model, devil_model, chair_model = ("haiku", "sonnet", "sonnet") if cheap else ("sonnet", "sonnet", "opus")
    pdir = run / "prompts"
    pdir.mkdir(exist_ok=True)
    framer_prompt = (PROMPTS / "framer.md").read_text() + question.strip() + "\n"
    (pdir / "framer.txt").write_text(framer_prompt)

    if a.dry_run:
        for s in seats:
            (pdir / f"r1-{s['slug']}.txt").write_text(build_seat_prompt(s, "[DRY RUN: framer output goes here]\n" + question))
        (pdir / "devil.txt").write_text((PROMPTS / "devil.md").read_text())
        (pdir / "chair.txt").write_text((PROMPTS / "chair.md").read_text())
        plan = {s["slug"]: {"backend": backend_of[s["slug"]], "rules": len(seat_ids(s)),
                            "prompt_chars": (pdir / f"r1-{s['slug']}.txt").stat().st_size} for s in seats}
        (run / "dry-run.json").write_text(json.dumps({"framer": framer_model, "devil": devil_model, "chair": chair_model,
                                                      "seats": plan}, indent=2) + "\n")
        print(f"dry run: {len(seats)} seat prompts in {pdir}")
        for slug, p in plan.items():
            print(f"  {slug:18} {p['backend']:7} rules={p['rules']:3} prompt={p['prompt_chars']} chars")
        return 0

    if not TIMEOUT_BIN and (VIA == "cli" or "codex" in backend_of.values()):
        print("no timeout binary: install coreutils (gtimeout) or use --via api", file=sys.stderr)
        return 2
    if VIA == "cli" and not shutil.which("claude"):
        print("Claude Code CLI not found: install it, or use --via api", file=sys.stderr)
        return 2
    scratch = tempfile.mkdtemp(prefix="symposium.")
    status = [f"# symposium status, started {time.strftime('%Y-%m-%d %H:%M:%S %Z')}",
              f"models={a.models} via={VIA} seats={len(seats)} concurrency={a.concurrency} timeout={a.timeout}s"]
    T0 = time.time()
    try:
        # Step 0: framer
        t0 = time.time()
        fr = call_with_fallback(framer_model, framer_prompt, scratch, a.timeout, "framer")
        if fr["ok"]:
            neutral = fr["text"]
            status.append(f"framer {fr['backend']} OK {round(time.time() - t0)}s")
        else:
            neutral = question
            status.append("framer FAILED: seats got the original question")
        (run / "question-neutral.md").write_text(neutral.strip() + "\n")

        # Round 1: independent seats
        def job(s):
            prompt = build_seat_prompt(s, neutral)
            (pdir / f"r1-{s['slug']}.txt").write_text(prompt)
            t = time.time()
            r = call_with_fallback(backend_of[s["slug"]], prompt, scratch, a.timeout, f"r1-{s['slug']}.md")
            r["secs"] = round(time.time() - t)
            if r["ok"]:
                (run / f"r1-{s['slug']}.md").write_text(r["text"])
            return s, r

        done, results = set(), {}
        with cf.ThreadPoolExecutor(max_workers=max(1, a.concurrency)) as ex:
            for s, r in ex.map(job, seats):
                results[s["slug"]] = r
                if r["ok"]:
                    done.add(s["slug"])
        for s in seats:
            r = results[s["slug"]]
            want_b = backend_of[s["slug"]]
            tries = len(r["attempts"])
            if r["ok"]:
                note = f" FALLBACK from {want_b}" if r["fallback"] else ""
                words = len(r["text"].split())
                status.append(f"r1 {s['slug']:18} {r['backend']:7} OK {tries}try {r['secs']}s {words}w{note}")
            else:
                status.append(f"r1 {s['slug']:18} {want_b:7} FAILED after {tries} tries {r['secs']}s")
            for at in r["attempts"]:
                if not at["ok"]:
                    status.append(f"    attempt {at['backend']} failed {at['secs']}s: {at['err'][-200:]!r}")
        if len(done) < 2:
            status.append(f"only {len(done)} seat(s) answered; aborting before devil/chair")
            return 1

        # Verify (deterministic)
        verify.main([str(run), "--repo", str(REPO), "--seats", ",".join(sorted(done))])
        vj = json.loads((run / "verify.json").read_text())
        rows, counts = tally(vj, seats, done)
        ttext, vtext = tally_text(rows, counts), verify_text(vj)
        takes = takes_block(run, seats, done)

        # Devil's advocate
        dp = (PROMPTS / "devil.md").read_text().format(n=len(done), question=neutral.strip(), tally=ttext, takes=takes)
        (pdir / "devil.txt").write_text(dp)
        t0 = time.time()
        dv = call_with_fallback(devil_model, dp, scratch, a.timeout, "devil.md")
        devil = dv["text"] if dv["ok"] else "(devil's advocate failed)\n"
        (run / "devil.md").write_text(devil)
        status.append(f"devil {dv['backend'] or devil_model} {'OK' if dv['ok'] else 'FAILED'} {round(time.time() - t0)}s")

        # Chair
        cp = (PROMPTS / "chair.md").read_text().format(n=len(done), question=neutral.strip(), tally=ttext,
                                                         verify=vtext, takes=takes, devil=devil)
        (pdir / "chair.txt").write_text(cp)
        t0 = time.time()
        ch = call_with_fallback(chair_model, cp, scratch, a.timeout, "chair.md")
        chair = ch["text"] if ch["ok"] else "(chair failed)\n"
        (run / "chair.md").write_text(chair)
        note = " FALLBACK" if ch.get("fallback") else ""
        status.append(f"chair {ch['backend'] or chair_model} {'OK' if ch['ok'] else 'FAILED'} {round(time.time() - t0)}s{note}")

        # Report
        tbl = ["| Seat | Rulebook | Backend | Position | Confidence | Focus | Verify |", "|---|---|---|---|---|---|---|"]
        for s, pos, conf, rec, v in rows:
            r = results[s["slug"]]
            b = r["backend"] + (" (fallback)" if r["fallback"] else "")
            ver = "OK" if not v.get("flagged") else (f"FLAGGED: {len(v['fabricated_ids']) + len(v['footer_fabricated_ids'])} id, "
                                                    f"{len(v['fabricated_quotes'])} quote")
            rec = str(rec).replace("|", "/")
            tbl.append(f"| {s['seat']} | [{s['name']}](r1-{s['slug']}.md) | {b} | {pos} | {conf} | {rec} | {ver} |")
        for s in seats:
            if s["slug"] not in done:
                tbl.append(f"| {s['seat']} | {s['name']} | {backend_of[s['slug']]} | FAILED | | | |")
        report = [f"# Symposium report", "",
                  f"Question: [question.md](question.md) · neutral framing: [question-neutral.md](question-neutral.md)",
                  f"Seats answered: {len(done)}/{len(seats)} · wall time {round(time.time() - T0)}s · "
                  f"[devil's advocate](devil.md) · [verify.json](verify.json) · [status](status.txt)", "",
                  "Seats are rulebooks distilled from each person's public content. Not affiliated with or endorsed by any of them.", "",
                  "## Chair's synthesis", "", chair.strip(), "", "## Seat tally", "", *tbl, "",
                  "## Citation check", "", vtext, ""]
        (run / "REPORT.md").write_text("\n".join(report))
        return 0
    finally:
        status.append(f"wall time {round(time.time() - T0)}s")
        (run / "status.txt").write_text("\n".join(status) + "\n")
        shutil.rmtree(scratch, ignore_errors=True)
        if (run / "REPORT.md").exists():
            shutil.rmtree(pdir, ignore_errors=True)
            (run / "dry-run.json").unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
