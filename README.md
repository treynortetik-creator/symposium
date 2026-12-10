# Symposium

*Named for Plato's* Symposium*, where a room of sharp people each give a speech on one question and then argue it out.*

A decision council of AI seats where each seat is a **rulebook**, not an impersonation. Each rulebook was mined from one expert's public essays, posts, talks and videos: 39-45 rules, each with a rule id, a verbatim quote, its public source and a grain-of-salt line. You ask one question; every seat answers only from its own rulebook and cites rule ids; a script checks every id and quote against the rulebook; a devil's advocate attacks the majority; a chair writes the synthesis.

Why rulebooks and not personas: role-play sounds convincing while saying things the person never said. A citation to a fixed rulebook can be checked, so the checker can strike anything made up.

> **Not affiliated with or endorsed by any of the people named here.** Each rulebook is a third-party summary of public content, written by the maintainers. Every rule cites the public source it came from (`rulebooks/<slug>/SOURCES.tsv` lists them). Seats are told to write "The <Name> rulebook says...", never "I, <Name>". If you are one of these people and want your seat changed or removed, open an issue titled "Takedown: <name>" and it comes out, no questions asked.

## 30-second quickstart

Needs Python 3.10+ and either the [Claude Code CLI](https://docs.claude.com/en/docs/claude-code) (`claude`, signed in) or an Anthropic API key. No other dependencies for the CLI path.

```bash
git clone https://github.com/treynortetik-creator/symposium && cd symposium
python3 council/run.py "Should a solo developer open-source their side project?" --out runs/first
cat runs/first/REPORT.md
```

A full 15-seat run takes about 2 minutes on the Claude Code CLI. Other options:

```bash
python3 council/run.py "<question or path/to/question.md>" --out <dir> --dry-run       # build prompts only, no model calls
python3 council/run.py "..." --out <dir> --seats paul-graham,dhh,simon-willison         # pick seats
python3 council/run.py "..." --out <dir> --via api                                    # Anthropic API instead of the CLI (pip install anthropic)
python3 council/run.py "..." --out <dir> --models cheap                               # Haiku framer, Sonnet seats and chair
python3 council/run.py "..." --out <dir> --models mix                                 # some seats on OpenAI's Codex CLI, for model diversity
python3 council/verify.py <run-dir>                                                   # re-run the citation check
python3 -m unittest discover -s tests                                                 # tests, no model calls
```

| Setting | Default | What it does |
|---|---|---|
| `--via` / `COUNCIL_VIA` | `cli` | `cli` = headless `claude -p` with no tools and no MCP servers; `api` = Anthropic Messages API via the `anthropic` SDK (credentials from `ant auth login` or `ANTHROPIC_API_KEY`) |
| `COUNCIL_MODEL_SONNET` / `_HAIKU` / `_OPUS` | `claude-sonnet-5-5`, `claude-haiku-5-5`, `claude-opus-5-5` | model ids for `--via api` |
| `COUNCIL_CODEX_MODEL` | `gpt-6.2-sol` | model for `--models mix` seats on the Codex CLI |
| `--concurrency`, `--timeout` | 4, 600 s | parallel seats; per-call timeout (the CLI path needs `timeout` or `gtimeout` from coreutils) |

A seat whose backend fails is retried once, then falls back to Sonnet; `status.txt` records it.

## How it works

1. **Framer** rewrites the question neutrally: no leading language, no preferred answer, options listed evenly.
2. **Round 1**, independent: each seat gets its full rulebook plus the neutral question, picks the 3-6 rules that bite hardest, takes a position (DO / DON'T / CONDITIONAL), cites `[ID]`s, quotes at most once per point in «guillemets», and ends with a JSON footer.
3. **Citation check** (`verify.py`, pure Python, no model): every cited id must be a rule heading in that seat's rulebook, and every quote (plus any 5+ word double-quoted phrase) must be a verbatim substring of it after normalising only curly quotes and whitespace. Failing lines are struck before anyone downstream reads them.
4. **Devil's advocate** attacks the majority with the strongest honest case against it.
5. **Chair** (Opus) writes the tally, agreements, real disagreements by rule id, the devil's best point, what the council can't answer, and a recommendation labelled as the chair's own.

Output per run: `REPORT.md`, `chair.md`, `devil.md`, `r1-<seat>.md`, `checked/` (struck copies), `verify.json`, `status.txt`.

## How a seat is built: mine, rulebook, cite

1. **Mine.** Collect the person's own-voice public content (essays, blog posts, talk and podcast transcripts, X posts) and list it in `SOURCES.tsv`.
2. **Extract.** A cheap model pulls candidate claims, each with a verbatim quote and its source id.
3. **Rulebook.** A stronger model clusters the claims into 39-45 rules and checks every quote as an exact substring of its source. Each rule carries how many sources say it, the newest date behind it, and a grain-of-salt line naming the kind of evidence (opinion, anecdote, self-reported number, sales incentive) and where it does not transfer. Each rulebook ends with where the person contradicts themselves and what was left out.
4. **Cite.** At run time the seat may only cite ids and quotes from that rulebook, and `verify.py` enforces it.

See [CONTRIBUTING.md](CONTRIBUTING.md) to add a seat.

## Seats

| Seat | Rulebook | Slug | Rules | Sources listed | Cite as |
|---|---|---|---|---|---|
| CEO / strategy | Paul Graham | [`paul-graham`](rulebooks/paul-graham/RULES.md) | 45 | 53 | `PG-1` |
| COO / company shape | Jason Fried | [`jason-fried`](rulebooks/jason-fried/RULES.md) | 45 | 54 | `JF-01` |
| CFO | Aswath Damodaran | [`aswath-damodaran`](rulebooks/aswath-damodaran/RULES.md) | 45 | 76 | `AD-01` |
| CPO / product judgment | Shreyas Doshi | [`shreyas-doshi`](rulebooks/shreyas-doshi/RULES.md) | 45 | 69 | `SD-01` |
| CTO bench / simplicity | DHH | [`dhh`](rulebooks/dhh/RULES.md) | 45 | 61 | `DHH-01` |
| CTO bench / agents at volume | Theo Browne | [`theo-browne`](rulebooks/theo-browne/RULES.md) | 45 | 81 | `TB-01` |
| CTO bench / AI-coding workflow | Matt Pocock | [`matt-pocock`](rulebooks/matt-pocock/RULES.md) | 45 | 109 | `MP-P1` |
| CTO bench / verification and fleet | Lauren Tan | [`lauren-tan`](rulebooks/lauren-tan/RULES.md) | 39 | 52 | `LT-V1` |
| CTO bench / skeptical engineering | Simon Willison | [`simon-willison`](rulebooks/simon-willison/RULES.md) | 45 | 106 | `SW-01` |
| CISO | Daniel Miessler | [`daniel-miessler`](rulebooks/daniel-miessler/RULES.md) | 44 | 102 | `DM-01` |
| Chief AI / evals | Hamel Husain | [`hamel-husain`](rulebooks/hamel-husain/RULES.md) | 44 | 126 | `HH-01` |
| Chief AI / adoption | Ethan Mollick | [`ethan-mollick`](rulebooks/ethan-mollick/RULES.md) | 45 | 45 | `EM-01` |
| CMO / distribution | Greg Isenberg | [`greg-isenberg`](rulebooks/greg-isenberg/RULES.md) | 45 | 80 | `GI-01` |
| CMO / offers and focus | Alex Hormozi | [`alex-hormozi`](rulebooks/alex-hormozi/RULES.md) | 45 | 150 | `AH-1` |
| CMO / selling AI services | Nick Saraev | [`nick-saraev`](rulebooks/nick-saraev/RULES.md) | 39 | 101 | `NS-D1` |

Rulebooks were built between 2026-11-27 and 2026-12-07 and reflect what each person said up to then. AI-tool opinions in them date fast; every rule shows its newest source date.

## Example run

A real run of all 15 seats (Claude Code CLI, Sonnet seats, Opus chair, 114 s) on *"Should a solo developer open-source their side project?"*. Full output: [`examples/solo-dev-open-source/`](examples/solo-dev-open-source/REPORT.md).

**Tally**

- **DO:** none
- **DON'T:** none
- **CONDITIONAL:** 15 (Paul Graham, Jason Fried, Aswath Damodaran, Shreyas Doshi, DHH, Theo Browne, Matt Pocock, Lauren Tan, Simon Willison, Daniel Miessler, Hamel Husain, Ethan Mollick, Greg Isenberg, Alex Hormozi, Nick Saraev)
- **Focus clusters:**
  - Name the goal first, then pick the mode (6): Doshi, Damodaran, Pocock, Miessler, Hormozi, Husain
  - Open the code as distribution, but sell or keep closed the income layer (4): Isenberg, Saraev, DHH, Graham
  - Maintenance capacity is the binding test (3): Fried, Mollick, Tan
  - Readiness gate of real use plus safe, understood code (2): Willison, Browne

**Chair's recommendation**

**Chair's recommendation (the chair's judgment, not a seat's):** Get the project into real users' hands now with the code still private, and open a deliberately scoped piece only once a written goal and a security check both justify it.

- **Why:** This keeps the reversible state [AH-3, MP-R5, LT-F4] while honoring the usage-first rules [PG-9, PG-10, SW-28]. It also answers the devil's advocate's liability point. Opening later stays available; closing later does not.
- **What to open, if anything:** follow the agreed rule that income lives above the code [GI-24, AH-25, DHH-28]. When opening is justified, publish the non-margin parts: a component, a conformance suite [SW-15], or the ideas [LT-A1]. Keep the paid layer or reusable core closed [NS-V1].
- **First step:** write two sentences stating the goal and the metric that would prove it [DM-23, DM-33, SD-19]. Then run a secret scan on the repo history and list every live service the code touches [TB-42, DM-01].
- **Day-30 signal this was wrong:** if after 30 days there are still no outside users and no paid interest, staying closed is buying nothing. In that case the "release as a conversation starter" view [PG-10, GI-10] was the better bet, and a scrubbed open release should follow.
- **Weight on flagged seats:** Damodaran and Saraev were counted at full weight on their verified rules. Their struck lines (AD-01's story-first framing, and Saraev's note on hybrid licenses) were not relied on, and neither changes the outcome.

**Citation check:** 15 seats, 91 rule ids cited, 0 fabricated; 60 quotes verified, 2 paraphrases in quote marks struck (Damodaran, Saraev).

## Limits

- **A rulebook is a summary, not the person.** It covers what was mined, from the dates listed, and nothing they said elsewhere or later. Clustering and the grain-of-salt lines are the maintainers' judgment.
- **The checker proves quotes exist, not that they're applied well.** A seat can cite a real rule for a bad argument. Read the struck lines and the disagreements, not just the chair.
- **Transcripts are machine-made.** Quotes from talks and videos keep the transcriber's spelling and mishearings.
- **Coverage gaps.** Some seats are text-only or video-only (each rulebook's header says which); none covers licensing, law or tax.
- **Advice, not decisions.** The chair's recommendation is a model's synthesis of opinions. Nothing here is legal, financial or security advice.
- **Cost.** A full run sends each seat its whole rulebook (about 12k tokens each), so roughly 200k input tokens per question.

## Licence

Code and rulebook structure: [MIT](LICENSE). Quotes belong to the people quoted and appear as short, attributed excerpts for commentary.

Author: Treynor Tetik.
