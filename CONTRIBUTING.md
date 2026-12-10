# Contributing

Issues and pull requests are welcome. The most useful contribution is a new seat, or a better rulebook for an existing one.

## Ground rules for any seat

- **Public content only.** Essays, blog posts, talks, podcasts, videos, public posts. Nothing private, paywalled-and-copied, or leaked.
- **Own voice.** Pick people with a large body of their own opinionated work. Lines spoken by a host or guest are not theirs: check the speaker before you quote.
- **Every rule cites a public source**, and every quote is copied character for character. The citation checker enforces this at run time; a rulebook with paraphrases in quote marks will get its seat's lines struck.
- **No impersonation.** A seat speaks *about* the rulebook ("The X rulebook says..."), never as the person.
- **Short quotes.** One or two sentences per quote. Do not commit transcripts or full articles.
- **Takedown requests win.** If a person asks to be removed, the seat comes out, no debate.

## Add a seat

1. **Mine.** Collect the person's public sources and list them in `rulebooks/<slug>/SOURCES.tsv` (columns: `id`, `type`, `date`, `title`, `url`). The `id` is what rules cite: a YouTube video id, a post slug, or a post URL.
2. **Extract.** Pull candidate claims from each source with a verbatim quote and its source id. Any model works for extraction; keep the raw extraction out of the repo.
3. **Cluster into a rulebook.** Merge repeated ideas into 30-45 rules in `rulebooks/<slug>/RULES.md`, using the house format:

   ```markdown
   # <Name> rulebook

   **Who:** one line. **Corpus:** what was read, date range, counts.

   Rules distilled from public content. Not affiliated with or endorsed by <Name>. Every rule cites its source.

   ## <Topic>

   ### XX-01. <Short title>

   - **Rule:** one sentence.
   - **Use when:** the situations it applies to.
   - **Quote:** "verbatim text" (<source id>, *<source title>*)
   - **Sources:** n of N
   - **Dated:** YYYY-MM-DD (newest source behind the rule)
   - **Grain of salt:** what kind of evidence this is (opinion, anecdote, self-reported number, sales incentive) and where it does not transfer.
   ```

   End with a "Where they contradict themselves" section and an "Off-topic, filtered" note. Mark rules that rest only on old sources "(older view)".
4. **Check the quotes.** Every `**Quote:**` must be an exact substring of its source text (after normalising curly quotes and whitespace). Script this against your local copies of the sources before opening a PR.
5. **Register the seat** in `council/seats.json`:

   ```json
   {"slug": "jane-doe", "name": "Jane Doe", "seat": "CFO", "rulebook": "rulebooks/jane-doe/RULES.md",
    "heading_regex": "^###\\s+(JD-\\d+)\\.", "cite_format": "{id}", "default_model": "sonnet"}
   ```

   - `heading_regex` captures the raw id from each `###` heading.
   - `cite_format` is `"{id}"` when ids are already unique (`JD-07`), or a prefix like `"JD-{id}"` when headings use bare numbers or letters.
   - `default_model` is `sonnet` or `codex`; it only matters with `--models mix`.
6. **Test.** Update the seat count in `tests/test_council.py`, then:

   ```bash
   python3 -m unittest discover -s tests
   python3 council/run.py "Any question?" --out /tmp/dry --seats jane-doe --dry-run
   ```

   The `RealRulebooks` test requires 30+ unique rule ids per seat.

## Code changes

Standard library only for the core (`run.py`, `verify.py`); the `anthropic` package is an optional import for `--via api`. Keep `verify.py` deterministic: no model calls in the checker. Add a test for any change to the checker.
