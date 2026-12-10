"""Tests for the persona council: verify.py checks and run.py --dry-run. Run: python3 -m unittest discover -s tests"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "council"))
import run  # noqa: E402
import verify  # noqa: E402

RULES = """# Test rulebook

### TT-01. Ship small things
- **Rule:** Ship small.
- **Quote:** "Focus is measured by the amount of things you say no to." (abc, *Video*)

### TT-02. Talk to users
- **Quote:** “The user’s attention is   the limiting agent.” (def, *Post*)
"""
SEAT = {"slug": "test", "name": "Test Person", "seat": "Tester", "rulebook": "x",
        "heading_regex": r"^###\s+(TT-\d+)\.", "cite_format": "{id}"}
NUM_SEAT = {"slug": "num", "name": "Num", "seat": "N", "rulebook": "x",
            "heading_regex": r"^###\s+(\d+)\.", "cite_format": "PG-{id}"}


def check(text, seat=SEAT, rules=RULES, q=""):
    return verify.check_text(seat, rules, text, q)


class VerifyIds(unittest.TestCase):
    def test_good_id(self):
        r = check("The rulebook says ship small [TT-01].")
        self.assertEqual(r["cited_ok"], ["TT-01"])
        self.assertFalse(r["flagged"])

    def test_fake_id(self):
        r = check("The rulebook says hire fast [TT-99].")
        self.assertTrue(r["flagged"])
        self.assertEqual([b["id"] for b in r["fabricated_ids"]], ["TT-99"])
        self.assertEqual(r["struck_lines"], [1])

    def test_multi_id_bracket_and_padding(self):
        r = check("Both apply [TT-01, TT-2].")
        self.assertEqual(r["cited_ok"], ["TT-01", "TT-02"])
        self.assertFalse(r["flagged"])

    def test_prefixed_numeric_ids(self):
        rules = "### 1. One\n### 2. Two\n"
        self.assertFalse(check("Per [PG-1] and [PG-02].", NUM_SEAT, rules)["flagged"])
        self.assertTrue(check("Per [PG-3].", NUM_SEAT, rules)["flagged"])

    def test_footer_fake_id(self):
        txt = 'Ok [TT-01].\n```json\n{"position": "DO", "confidence": "high", "rules": ["TT-01", "TT-42"]}\n```\n'
        r = check(txt)
        self.assertEqual(r["footer_fabricated_ids"], ["TT-42"])
        self.assertEqual(r["footer"]["position"], "DO")
        self.assertTrue(r["flagged"])

    def test_markdown_link_not_an_id(self):
        self.assertFalse(check("See [r1](r1-x.md) and [TT-01].")["flagged"])


class VerifyQuotes(unittest.TestCase):
    def test_good_quote(self):
        r = check("[TT-01] «Focus is measured by the amount of things you say no to.»")
        self.assertEqual(r["quotes_ok"], 1)
        self.assertFalse(r["flagged"])

    def test_fabricated_quote(self):
        r = check("[TT-01] «Focus is everything and nothing else matters.»")
        self.assertTrue(r["flagged"])
        self.assertEqual(len(r["fabricated_quotes"]), 1)
        self.assertIn("STRUCK", r["checked_text"])

    def test_curly_quote_and_whitespace_normalization(self):
        # rulebook has curly apostrophe + triple space; seat output uses straight apostrophe + single space
        r = check("[TT-02] «The user's attention is the limiting agent.»")
        self.assertFalse(r["flagged"], r["fabricated_quotes"])

    def test_loose_double_quoted_fabrication_caught(self):
        r = check('[TT-01] The rulebook says "always hire ten engineers before launch day".')
        self.assertTrue(r["flagged"])
        self.assertEqual(r["fabricated_quotes"][0]["kind"], "loose")

    def test_loose_curly_quote_ok(self):
        r = check("[TT-01] “Focus is measured by the amount of things you say no to.”")
        self.assertFalse(r["flagged"])

    def test_text_between_two_short_quotes_not_a_quote(self):
        r = check('[TT-01] Words like "ship" and other things said here and then "small" again.')
        self.assertFalse(r["flagged"])

    def test_quoting_the_question_is_allowed(self):
        r = check('The question asks about "the single focus for the next 30 days".',
                  q="What should be the single focus for the next 30 days?")
        self.assertFalse(r["flagged"])

    def test_ellipsis_fragments(self):
        self.assertFalse(check("[TT-01] «Focus is measured ... you say no to.»")["flagged"])
        self.assertTrue(check("[TT-01] «Focus is measured ... by vibes.»")["flagged"])


class RealRulebooks(unittest.TestCase):
    def test_every_seat_parses_ids(self):
        for s in run.load_seats():
            ids = run.seat_ids(s)
            self.assertGreaterEqual(len(ids), 30, s["slug"])
            self.assertEqual(len(ids), len(set(ids)), s["slug"])

    def test_15_seats_and_model_mix(self):
        seats = run.load_seats()
        self.assertEqual(len(seats), 15)
        mix = {}
        for s in seats:
            mix[s["default_model"]] = mix.get(s["default_model"], 0) + 1
        self.assertEqual(set(mix), {"sonnet", "codex"})


class DryRun(unittest.TestCase):
    def test_dry_run_builds_all_prompts_without_models(self):
        orig = run.call_model
        run.call_model = lambda *a, **k: (_ for _ in ()).throw(AssertionError("model called in dry run"))
        try:
            with tempfile.TemporaryDirectory() as d:
                rc = run.main(["Should we ship the thing?", "--out", d, "--dry-run"])
                self.assertEqual(rc, 0)
                p = Path(d) / "prompts"
                seats = run.load_seats()
                for s in seats:
                    txt = (p / f"r1-{s['slug']}.txt").read_text()
                    self.assertIn("Should we ship the thing?", txt)
                    self.assertIn(run.seat_ids(s)[0], txt)
                    self.assertNotIn("{name}", txt)
                    self.assertIn(f"The {s['name']} rulebook says", txt)
                self.assertTrue((p / "framer.txt").exists())
                plan = json.loads((Path(d) / "dry-run.json").read_text())
                self.assertEqual(len(plan["seats"]), 15)
                self.assertEqual(plan["chair"], "opus")
                self.assertTrue((Path(d) / "question.md").exists())
        finally:
            run.call_model = orig

    def test_long_question_string_is_not_a_path(self):
        with tempfile.TemporaryDirectory() as d:
            q = "word " * 80 + "what now?"
            self.assertEqual(run.main([q, "--out", d, "--dry-run", "--seats", "dhh"]), 0)
            self.assertIn("what now?", (Path(d) / "question.md").read_text())

    def test_question_from_file(self):
        with tempfile.TemporaryDirectory() as d:
            qf = Path(d) / "q.md"
            qf.write_text("Question from a file?")
            run.main([str(qf), "--out", d, "--dry-run", "--seats", "dhh"])
            self.assertEqual((Path(d) / "question.md").read_text().strip(), "Question from a file?")

    def test_dry_run_default_is_claude_only(self):
        with tempfile.TemporaryDirectory() as d:
            run.main(["Q?", "--out", d, "--dry-run"])
            plan = json.loads((Path(d) / "dry-run.json").read_text())
            self.assertEqual({v["backend"] for v in plan["seats"].values()}, {"sonnet"})

    def test_dry_run_mix_uses_seat_defaults(self):
        with tempfile.TemporaryDirectory() as d:
            run.main(["Q?", "--out", d, "--dry-run", "--models", "mix"])
            plan = json.loads((Path(d) / "dry-run.json").read_text())
            self.assertEqual({v["backend"] for v in plan["seats"].values()}, {"sonnet", "codex"})

    def test_api_backend_without_sdk_fails_cleanly(self):
        import builtins
        real = builtins.__import__
        def fake(name, *a, **k):
            if name == "anthropic":
                raise ImportError
            return real(name, *a, **k)
        builtins.__import__ = fake
        try:
            ok, text, err = run.call_api("sonnet", "hi", 5)
        finally:
            builtins.__import__ = real
        self.assertFalse(ok)
        self.assertIn("pip install anthropic", err)

    def test_dry_run_cheap_and_subset(self):
        with tempfile.TemporaryDirectory() as d:
            run.main(["Q?", "--out", d, "--dry-run", "--models", "cheap", "--seats", "dhh,alex-hormozi"])
            plan = json.loads((Path(d) / "dry-run.json").read_text())
            self.assertEqual(sorted(plan["seats"]), ["alex-hormozi", "dhh"])
            self.assertEqual({v["backend"] for v in plan["seats"].values()}, {"sonnet"})


if __name__ == "__main__":
    unittest.main()
