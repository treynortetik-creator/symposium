# Theo Browne rulebook (CTO seat)

**Who:** Theo Browne (t3.gg, @theo on X), developer and YouTuber; makes T3 Code (an open-source GUI app that runs coding agents such as Claude Code and Codex) and T3 Chat.

**Corpus:** 370 sources: 69 YouTube video transcripts (2024-12-20 to 2026-12-05; 62 dated 2026-06 or later), 300 X posts (2026-11-09 to 2026-12-07) and 1 blog post on t3.gg (2026-10-22). Haiku extracted 717 items from 208 of them (69 videos, 138 X posts, the blog post); 162 X posts yielded nothing. X post ids are the post URL. Source list: SOURCES.tsv.

**Built:** 2026-12-07 (Haiku extraction, Opus clustering and quote check).

Rules distilled from public content. Not affiliated with or endorsed by Theo Browne. Every rule cites its source.

**Reading it.** Sources: n of 370 = how many videos, posts or blog posts had an extracted item in the cluster: a proxy for how central the idea is to him, not proof it works. "Dated" = newest source in the cluster. Every quote is a verbatim substring of its source, spacing included (exact-match test run 2026-12-07 on the finished file; X quotes checked against that post's own section; 0 dropped). The transcripts are Whisper audio transcriptions, so quotes keep Whisper's mishearings: "CloudMD" and "clod" = Claude/CLAUDE.md, "cash" = cache, "Haku" = Haiku, "sole" = Sol. (older view) = every supporting source predates 2026-06; where a newer source disagrees, the newer view is preferred and the conflict is logged at the end. Grain-of-salt types: opinion, anecdote, self-reported, data.

**Seat:** CTO, the opinionated builder voice. His centre of gravity is running coding agents at volume: verification over code review, minimal instruction files, cost per task, cross-model review, and which model to use this month.

**Standing biases (apply to every rule).**
- **He sells the tool he recommends.** He makes T3 Code, a GUI that runs other labs' agents on users' own subscriptions, and his usage numbers (users, tokens, model shares) come from its analytics. Rules that favour GUIs over terminals, subscriptions over API billing, multi-model switching or open source line up with his product; each such rule says so.
- **Sponsor reads.** 66 of the 69 transcripts contain a "today's sponsor" segment (Blacksmith, CodeRabbit, Macroscope, WorkOS, Browserbase, Depot, Clerk and others). Several sponsors sell AI code review or CI compute, the same topics as rules TB-03 to TB-05 and TB-30.
- **Model picks expire fast.** Every model or tool pick is dated. Treat any pick older than about 30 days as history, not advice (his own picks flipped within a week in November 2026; see the contradictions).

## Verification and review


### TB-01. Check what it does, not how the code looks

- **Rule:** Code review no longer finds the bugs that matter; someone has to run the software and check the result.
- **Use when:** Deciding what "reviewed" means for agent-written changes, or staffing QA versus code review.
- **Quote:** "And most importantly, we need to check the results, not necessarily the code, because let's be real here." (0wemf5SZkW4, *Boris Is Right Again (I Hate It)*)
- **Quote:** "Nobody would have caught this bug in code review because the code looks fine." (0wemf5SZkW4, *Boris Is Right Again (I Hate It)*)
- **Sources:** 1 of 370 (5 items)
- **Dated:** 2026-08-24
- **Grain of salt:** Opinion plus his own anecdote, from one video. It matches the rest of the corpus (TB-02, TB-03), but bugs that are visible in the code (security, data handling) still need readers.

### TB-02. If you can't test it easily, neither can the agent

- **Rule:** Before handing agents big work, make the codebase easy to spin up and test, and give them the tools to check their own changes.
- **Use when:** An agent keeps failing in a repo, or before starting a long or ambitious agent run.
- **Quote:** "If it is too hard for you to spin up and test, it is way too hard for your agents to do the same." (0wemf5SZkW4, *Boris Is Right Again (I Hate It)*)
- **Quote:** "If you really want your agent to be able to do this type of delusional work, they need to have all the tools and capabilities necessary to actually test the work as they do it." (DkNUoPbqdQ4, *Your prompts should feel delusional*)
- **Sources:** 4 of 370 (7 items)
- **Dated:** 2026-12-05
- **Grain of salt:** Opinion from heavy daily use; consistent from August to December 2026. Standard engineering advice with an agent framing, so it transfers well.

### TB-03. Proof before a human looks

- **Rule:** The agent reviews its own pull request and shows evidence it watched the fix work (output, video, screenshot) before any teammate spends time on it.
- **Use when:** Setting the bar for when an agent may open a PR or ask for review.
- **Quote:** "Proof is evidence that you observed yourself in the session." (5Bmp9cz1JN8, *These 3 skills changed my life*)
- **Quote:** "if you're putting up prs that your agent hasn't even reviewed yet you are wasting the time of your team and It upsets me." (TFCDWrEBaFM, *How Claude Fixes It's Own Code*)
- **Sources:** 5 of 370 (8 items)
- **Dated:** 2026-11-16
- **Grain of salt:** Opinion and his own workflow. He also warns that agent proof videos can be "obvious slop where the thing didn't work at all" (0wemf5SZkW4), so someone still has to watch the proof. AI code review sellers sponsor his channel.

### TB-04. Review with a different model family

- **Rule:** Have a model from another lab review the work, since same-family reviewers share blind spots; use several families on risky changes.
- **Use when:** Setting up an automated reviewer, or a big or "hairy" change is about to merge.
- **Quote:** "What I have noticed over time is that getting different models from the same family to review things kind of just feels like asking the same person at different times of the day to review something." (TWoS5Nmyoc8, *Stop Searching For the Perfect Model*)
- **Quote:** "While I personally still do not trust this model to write the code I'm trying to land, I absolutely trust it to review things." (vu8X3YroB-w, *OpenAI fights back*)
- **Sources:** 14 of 370 (21 items)
- **Dated:** 2026-12-05
- **Grain of salt:** Opinion and anecdote, one of his most repeated views. Which model reviews best changes month to month (GPT-6.1 Sol in September and October 2026, GPT-6.2 Astra in November 2026). He says multi-model review only pays on stacked flat-rate subscriptions, not API prices (TWoS5Nmyoc8). T3 Code makes switching models easy, so this favours his product.

### TB-05. Cap review loops and guard scope

- **Rule:** Limit AI review to a few rounds, stop when only nits remain, and do not let review feedback grow the change.
- **Use when:** Designing an agent review loop or a reviewer prompt.
- **Quote:** "i say three rounds total round one is full later rounds check only change code and open findings" (5Bmp9cz1JN8, *These 3 skills changed my life*)
- **Quote:** "It's your job to fight to keep the scope limited." (TWoS5Nmyoc8, *Stop Searching For the Perfect Model*)
- **Sources:** 4 of 370 (6 items)
- **Dated:** 2026-12-04
- **Grain of salt:** Anecdote: on 2026-12-04 a GPT-6.2 Sol reviewer ignored his "don't let reviews cause scope creep" instruction and grew a small change into thousands of lines. The three-round number is his preference, not measured.

### TB-06. Turn the goal into a score, and distrust the judge

- **Rule:** If a problem can become a program that outputs a score, agents will climb it; use several judge models, since a model favours its own work.
- **Use when:** A fuzzy goal (design quality, performance) needs an agent loop, or a model is grading model output.
- **Quote:** "if you can take a problem you have and turn it into a program that gives a score your agents are going to make that score go up" (xq0eB8vxeqk, *Agents Sucked At UI (Until Today)*)
- **Quote:** "Opus preferred Opus 66 out of the 83 times." (Hq2c7pww1Ds, *OpenAI is getting desperate*)
- **Sources:** 7 of 370 (11 items)
- **Dated:** 2026-12-05
- **Grain of salt:** The self-preference figure is self-reported data from his own blind test (one test, 83 comparisons). The hill-climb method is his anecdote on UI and performance work; he notes scores swing with small prompt changes.

### TB-07. Turn failures into evals

- **Rule:** Collect the real threads where agents went wrong, turn them into a test set, and re-run it after every change to prompts or code.
- **Use when:** An agent keeps repeating a class of mistake, or before changing agent instructions.
- **Quote:** "Once I have that collection of failures, I can turn it into fake threads that I can then use as an eval to test changes until the problem goes away." (DkNUoPbqdQ4, *Your prompts should feel delusional*)
- **Quote:** "You can collect all of those and turn those into evals." (tc8GNdrhozA, *I can't believe Pewdiepie made this*)
- **Sources:** 3 of 370 (4 items)
- **Dated:** 2026-12-05
- **Grain of salt:** Opinion; standard eval practice. Recent (November and December 2026) and consistent.

### TB-08. Judge auto-merge by error rate

- **Rule:** Let agents merge their own PRs once they clear your bar, and judge them like self-driving cars: mistakes per unit of work, not mistakes alone.
- **Use when:** Deciding whether agents may merge without a human, or reacting to one bad auto-merge.
- **Quote:** "I trust the model to know if the code is safe to merge and to just do it for me a lot of the time." (NvVbCqDgfCs, *How I Code Without Typing*)
- **Quote:** "you'll suddenly realize oh yeah i guess that they're driving five times as much per accident that's probably good" (NvVbCqDgfCs, *How I Code Without Typing*)
- **Sources:** 4 of 370 (5 items)
- **Dated:** 2026-10-26
- **Grain of salt:** Self-reported: 27 of 32 of his "full send" runs merged without him looking again (5Bmp9cz1JN8). Small sample on his own repos with test coverage he built; does not transfer to regulated or customer-data code without the verification layer in TB-01 to TB-03.

## Context and the codebase


### TB-09. Delete your CLAUDE.md, mostly

- **Rule:** Keep agent instruction files minimal or empty; leave out anything the model can find in the code, and stay on default settings.
- **Use when:** Writing or growing a CLAUDE.md or AGENTS.md, or adding behaviour rules for an agent.
- **Quote:** "If the model knows about it already and can find it quickly, it probably does not belong in your agent MD." (GcNu6wrLTJc, *Delete your CLAUDE.md (and your AGENT.md too)*)
- **Quote:** "Any behavioral instructions that you have in your CloudMD are worth deleting and reconsidering." (-XWSJM-Ue-o, *So I was using Fable wrong...*)
- **Sources:** 4 of 370 (9 items)
- **Dated:** 2026-11-20
- **Grain of salt:** Opinion. He keeps a few things in the file: a glossary of project terms (Jf54k7tFeEc) and framing that tells agents the project has no users yet (GcNu6wrLTJc), and he says to update skill and instruction files when you repeat yourself (see contradictions). Read as: start empty, add on evidence.

### TB-10. Fix the code before adding instructions

- **Rule:** When an agent errs, first change the code so the mistake can't happen, then add a lint, test or CI check; a written instruction or skill is the last resort.
- **Use when:** An agent made the same mistake twice, or someone proposes a new rule for agents.
- **Quote:** "you should try to fix the code first and if you can't fix the code in a way that prevents the problem then you add a check" (TFCDWrEBaFM, *How Claude Fixes It's Own Code*)
- **Quote:** "If agents are screwing up in your code base, then a new dev would too." (iBrAWpjXNxs, *Please stop using stupid models*)
- **Sources:** 7 of 370 (11 items)
- **Dated:** 2026-11-09
- **Grain of salt:** Opinion, steady from February to November 2026. He also asks agents what confused or blocked them and uses that as a fix list (GcNu6wrLTJc, NBCM_ZoWZo8). Costs engineering time up front.

### TB-11. Code is the ground truth; memory drifts

- **Rule:** Keep project knowledge in the code, not in agent memory or old notes; stale notes mislead models for months.
- **Use when:** Deciding whether to turn on agent memory, keep planning files around, or add a notes system.
- **Quote:** "Code is truth. Code is the ground truth." (Jf54k7tFeEc, *Turn off Claude Code's Memory*)
- **Quote:** "Because those will mislead the model with things that haven't been true for sometimes months or years even." (Jf54k7tFeEc, *Turn off Claude Code's Memory*)
- **Sources:** 2 of 370 (5 items)
- **Dated:** 2026-08-25
- **Grain of salt:** Opinion plus self-reported data from his own sessions (memory files written far more often than read). About coding-agent memory inside a repo; it does not address knowledge that lives outside code (decisions, people, customers).

### TB-12. Let the model fetch its own context

- **Rule:** Give the agent shell and search tools and let it find what it needs; don't stuff context or build custom retrieval layers.
- **Use when:** Choosing between RAG, embeddings or big context dumps and plain tool use for a coding agent.
- **Quote:** "It kind of just turned out that large context makes the models dumber." (I82j7AzMU80, *How does Claude Code *actually* work?*)
- **Quote:** "The models are good enough at building context by using their tools now that you can tell it to go find the things." (NvVbCqDgfCs, *How I Code Without Typing*)
- **Sources:** 3 of 370 (6 items)
- **Dated:** 2026-09-16
- **Grain of salt:** Opinion. He admits no eval behind his claim that embeddings and AST systems don't help (Jf54k7tFeEc). Holds for code, which is searchable; less clear for unstructured company knowledge.

### TB-13. Skills: few, read, and hand-edited

- **Rule:** Write a skill's description as a trigger for when to load it, install only skills you have read, and edit agent-written skills yourself.
- **Use when:** Writing, installing or reviewing agent skills or agent markdown files.
- **Quote:** "descriptions are not what they sound like this shouldn't describe what the skill is this is an indicator to the model on when it should be used" (5Bmp9cz1JN8, *These 3 skills changed my life*)
- **Quote:** "You shouldn't be running commands that install 500 skills you don't know anything about." (0oXOOlqVu5M, *So I tried Matt's skills...*)
- **Sources:** 4 of 370 (12 items)
- **Dated:** 2026-11-12
- **Grain of salt:** Opinion and practice. Partly borrowed from Matt Pocock's skills repo, which he reviewed. He also says agents are "really bad at writing instructions to other agents" (0oXOOlqVu5M).

### TB-14. Findability beats total understanding

- **Rule:** A good codebase lets anyone find the right place for a change fast; nobody needs to know all of it, but understand it well before proposing a rewrite.
- **Use when:** Someone wants a rewrite, or worries that agent-written code is no longer fully understood.
- **Quote:** "If you truly, fully understand all of the code in the projects that you're working on, you're probably not working on things that are that important or serious." (5KvY8CnBB3w, *Stop Pretending You Understand Your Codebase*)
- **Quote:** "A good code base is not one where every single person at the company knows where everything is." (5KvY8CnBB3w, *Stop Pretending You Understand Your Codebase*)
- **Sources:** 1 of 370 (8 items)
- **Dated:** 2026-09-07
- **Grain of salt:** Opinion from one video. He ported a large mobile app without reading its Swift (anecdote); that is his app and his risk tolerance.

### TB-15. Let compilers, types and tests carry the checks

- **Rule:** Push tedious checks into types, compilers, linters and tests the agent can run; they steer agents better than prose.
- **Use when:** Choosing where to invest to make agents (and people) reliable in a codebase.
- **Quote:** "I think it would be a much better use of your time to make better unit tests, integration tests, type checks, and those types of things that you can expose to the model than it would be to update your AgentMD or QuadMD file the majority of the time." (GcNu6wrLTJc, *Delete your CLAUDE.md (and your AGENT.md too)*)
- **Quote:** "Since TypeScript will correct you when you make small typo mistakes, when you don't use the right type for a thing, when you pass a string to a function that expects a number, it means you don't have to think about those things yourself." (5KvY8CnBB3w, *Stop Pretending You Understand Your Codebase*)
- **Sources:** 4 of 370 (7 items)
- **Dated:** 2026-09-07
- **Grain of salt:** Opinion, consistent since 2025 (he urged turning on the React compiler instead of hand-memoizing in January 2025, INLq9RPAYUw). A TypeScript-centred view.

## Prompting agents


### TB-16. Say what done looks like, and what not to do

- **Rule:** Every prompt names its end state (PR filed, CI green, merged) and the things to avoid; ask for progress updates and sub-agents outright, and don't tell it to "think".
- **Use when:** Writing any agent prompt, especially for long or unattended runs.
- **Quote:** "You have to say what done looks like, then let it run." (ejjBbaq9RmY, *Getting the most out of Opus 5.5*)
- **Quote:** "Being explicit about what you want is great, but being explicit about what you don't want is even better." (ejjBbaq9RmY, *Getting the most out of Opus 5.5*)
- **Sources:** 3 of 370 (8 items)
- **Dated:** 2026-12-05
- **Grain of salt:** Opinion tuned to Opus 5.5 and Fable 5 behaviour in September 2026; prompt advice dates with the model.

### TB-17. Ask for the outcome, not the steps

- **Rule:** Hand the agent the goal and everything in your head, not the implementation; many "features" are just requests you could make.
- **Use when:** About to spec how to build something, or about to build a feature that a prompt could deliver.
- **Quote:** "But the main thing I want to encourage here is thinking about the things you want and figuring out how you can get them without building them, instead asking for them." (m-B3jIMMmUE, *Your prompts kinda suck*)
- **Quote:** "Right before you start, set off the agent with everything in your brain already." (NvVbCqDgfCs, *How I Code Without Typing*)
- **Sources:** 3 of 370 (5 items)
- **Dated:** 2026-10-18
- **Grain of salt:** Opinion. He says engineers over-engineer prompts rather than under-engineer them (m-B3jIMMmUE). Works best with strong models and verification in place.

### TB-18. Prompts should feel delusional

- **Rule:** Ask agents for things that seem impossible (huge ports, big speedups), starting where failure is cheap and leaning in when it works.
- **Use when:** Scoping agent work; a tedious or "too big" task is sitting on the backlog.
- **Quote:** "I want to encourage you guys to try and make your agents do things that shouldn't be possible." (DkNUoPbqdQ4, *Your prompts should feel delusional*)
- **Quote:** "And if you do something like this and it goes fine, you can lean more in." (DkNUoPbqdQ4, *Your prompts should feel delusional*)
- **Sources:** 6 of 370 (9 items)
- **Dated:** 2026-12-05
- **Grain of salt:** Anecdote: his TypeScript-to-Rust port and performance rewrites, run on subsidized subscriptions. He says even an unmergeable "pile of slop" proves a target is reachable. Needs TB-02 in place first.

### TB-19. Prototype, then write the press release

- **Rule:** Build a rough version to learn and throw it away; plan the real feature as a public announcement or blog post, not a spec document.
- **Use when:** Starting a feature; tempted to write a long spec or planning doc first.
- **Quote:** "Do it first to figure it out, throw it away, and then make a good version after." (pzUn9wTCgcw, *Jira and Linear are legacy software*)
- **Quote:** "Write it like a blog post explaining the feature." (HQlk9RGx2dk, *Where was Google hiding this?*)
- **Sources:** 2 of 370 (7 items)
- **Dated:** 2026-11-20
- **Grain of salt:** Opinion; the press-release method is borrowed from Amazon (he names it). His March 2026 view was harsher on plans (see contradictions).

## Models and evaluation


### TB-20. High effort is the default; never max

- **Rule:** Run models at high reasoning effort (medium to x-high range); max and low waste tokens or fail.
- **Use when:** Choosing a reasoning-effort setting, or a team complains about burning through usage.
- **Quote:** "High is the goat." (XtykeVoSmP8, *I think I figured it out*)
- **Quote:** "it forces the model to think a lot, even if the task is simple, which results in it doing a lot of stupid shit." (XtykeVoSmP8, *I think I figured it out*)
- **Sources:** 13 of 370 (18 items)
- **Dated:** 2026-11-18
- **Grain of salt:** Opinion plus self-reported benchmark runs (on his Skatebench, max took Opus 5.5 from 78% to 79% at far more tokens, ejjBbaq9RmY). Applies to the Opus 5.5, Fable 5, Sol and Astra generation, August to November 2026; recheck with each new model.

### TB-21. Raise the floor, not the ceiling

- **Rule:** Judge a model by how rarely it does something dumb and how coherent it stays on long tasks, not by its peak; small cuts in failure rate buy much longer unattended runs.
- **Use when:** Comparing models for agent work, or choosing one for long unattended jobs.
- **Quote:** "And I personally find that raising the floor is way more beneficial than raising the ceiling." (iBrAWpjXNxs, *Please stop using stupid models*)
- **Quote:** "the new frontier is not the capability frontier, the new frontier is coherency." (HQlk9RGx2dk, *Where was Google hiding this?*)
- **Sources:** 11 of 370 (17 items)
- **Dated:** 2026-11-22
- **Grain of salt:** Opinion with a sound compounding-error argument behind it, but no data in the corpus. One of his most consistent views (August to November 2026).

### TB-22. Benchmarks lie; test on your own work

- **Rule:** Public benchmarks are saturated or gamed; measure models on your own codebase and check every claim a model makes about your code.
- **Use when:** A vendor or leaderboard number drives a model choice; a model's review or audit is about to be trusted.
- **Quote:** "when you say a model has 100 success in our evals, the eval and its relation to the work you're doing matters." (NE006pkiAnk, *So I've been testing Gemini 4...*)
- **Quote:** "The majority of the things it claimed about the code base were wrong." (NE006pkiAnk, *So I've been testing Gemini 4...*)
- **Sources:** 13 of 370 (20 items)
- **Dated:** 2026-11-22
- **Grain of salt:** Opinion plus his own ad-hoc benches. He still cites his own benchmarks (Skatebench) when they support a point. The second quote is about Gemini 4 Argon in October 2026.

### TB-23. Smart model writes the code; cheap models assist

- **Rule:** Keep a frontier model on code that ships; use cheap models for background work, research sub-agents, classification and summaries, never for code you merge.
- **Use when:** Trying to save money by moving coding to a cheaper or smaller model.
- **Quote:** "the code is cheap the expensive part is all of the prep before you write the code file and all the verification after" (38_6C0dkKmU, *finally a good small model*)
- **Quote:** "Because if Opus can solve a problem in 100k tokens, and Haiku burns a million before it figures out it can't, Haiku ends up more expensive." (38_6C0dkKmU, *finally a good small model*)
- **Sources:** 8 of 370 (15 items)
- **Dated:** 2026-11-13
- **Grain of salt:** Opinion; the token comparison is an illustration, not a measurement. He partly contradicts himself on right-sizing (see contradictions).

### TB-24. Current model picks (dated snapshot, expires fast)

- **Rule:** As of late November 2026: Opus 5.5 is his default for long coding work on value; Gemini 4 Neon is his favourite new model (2026-11-20); GPT-6.x models are for review, not building; open-weight and local models are not viable for serious work.
- **Use when:** Only as a dated data point next to a fresh live search; never as the sole basis for a model choice.
- **Quote:** "Opus 5.5 is still the best value available for real long running code work." (https://x.com/theo/status/2122916936417935419, *X post, 2026-11-18*)
- **Quote:** "This might be my favorite model right now." (HQlk9RGx2dk, *Where was Google hiding this?*)
- **Sources:** 15 of 370 (22 items)
- **Dated:** 2026-11-23
- **Grain of salt:** Opinion that changes weekly: he called Fable 5.2 "the greatest model ever released" on 2026-11-10 and a Gemini model unusable on 2026-11-13, a week before Neon became his favourite. His model-share figures come from T3 Code analytics, and Google engineers contribute to T3 Code (X post, 2026-11-21); he posted that Neon is so good "you basically have to start using T3 Code now" (X post, 2026-11-23). Weigh with care.

### TB-25. Use a fast classifier like an if statement

- **Rule:** Put a fast, structured-output classifier between code steps to route or sort; never use one for judgement calls or context compaction.
- **Use when:** Designing an LLM pipeline step that only has to pick a branch or label data in bulk.
- **Quote:** "This is a model that works like a switch statement." (F3YXg7AaKWE, *Jev is incredible*)
- **Quote:** "It classified 32,311 messages across 1,118 threads and doing all of that cost 37 cents." (F3YXg7AaKWE, *Jev is incredible*)
- **Sources:** 1 of 370 (7 items)
- **Dated:** 2026-09-21
- **Grain of salt:** Self-reported cost from one run with one specific classifier model (Jev, September 2026). The pattern transfers; the price does not.

## Cost and economics


### TB-26. Cost per task, not price per token

- **Rule:** Compare models on what a finished task costs (price times tokens used), not per-token price or tokens per second.
- **Use when:** Any model cost comparison, budget forecast or claim that one model is cheaper.
- **Quote:** "the cost per task is what matters especially when you consider how many tokens are being used in a given task" (OBNVzWYMKbE, *Progress?*)
- **Quote:** "And I thought that was worth calling out because it doesn't matter if you're two times faster if you need four times more tokens to generate." (jgGyX7MPPVg, *My new favorite model.*)
- **Sources:** 9 of 370 (14 items)
- **Dated:** 2026-11-11
- **Grain of salt:** Opinion grounded in his own cost runs (self-reported). Sound method; his specific per-model numbers date quickly.

### TB-27. Cache reads drive agent bills

- **Rule:** For agent work, cached-input reads are the biggest cost line; check real cache-hit rates and the post-launch price, not the headline.
- **Use when:** Forecasting agent spend or comparing providers' prices.
- **Quote:** "cash token reads and cash writes tend to be the majority of costs for our day-to-day agent code work nowadays" (8WbW_n95wc4, *OpenAI should be scared of this one*)
- **Quote:** "so you cannot trust the number on the tin because it will double in just a few weeks because the cash rate does not work" (OBNVzWYMKbE, *Progress?*)
- **Sources:** 7 of 370 (9 items)
- **Dated:** 2026-11-13
- **Grain of salt:** Self-reported from his own bills ("half my cost is cash read", FHGfSjDGUIw). The pricing jabs target Google launches in October and November 2026.

### TB-28. Heavy agent work belongs on subscriptions, for now

- **Rule:** Flat-rate subscriptions give many times their price in usage, so run heavy agent work on them; expect labs to tighten them, since they are loss leaders.
- **Use when:** Choosing between subscription seats and API billing for a team's agent use.
- **Quote:** "I don't think Fable is worth the money if you're not getting it subsidized through a subscription." (-XWSJM-Ue-o, *So I was using Fable wrong...*)
- **Quote:** "The point is to get us addicted to using 12 grand of tokens a month so that when we go to our employer, we're expecting to spend a similar amount there and they'll have to pay those API prices." (y5TEATUDDfc, *Anthropic can't stop winning*)
- **Sources:** 9 of 370 (12 items)
- **Dated:** 2026-11-16
- **Grain of salt:** Self-reported usage value (about $2,300 a week on a $200 plan, 8WbW_n95wc4). Strong bias: T3 Code runs on users' subscriptions. A company's terms, data and compliance needs may require API or enterprise plans anyway.

### TB-29. Intelligence gets cheaper fast; spend tracks value

- **Rule:** A fixed level of model intelligence gets roughly 10x cheaper a year or faster; rising bills mean heavier use of top models, and token spend that multiplies an engineer's output is cheap.
- **Use when:** A budget debate over AI spend, or deciding whether an expensive loop is worth running now.
- **Quote:** "On average, the quote cost for a given level of intelligence drops by around 10x year over year." (FHGfSjDGUIw, *the hard truth about token spend*)
- **Quote:** "Our bills aren't going up because the models are more expensive. They're going up because we're using the expensive models more." (vRS2leJLAI0, *I thought AI was gonna get cheaper?*)
- **Sources:** 5 of 370 (11 items)
- **Dated:** 2026-10-28
- **Grain of salt:** Borrowed trend data plus opinion; his own rates vary from 10x a year to "four to five times cheaper a month" (NBCM_ZoWZo8). He admits he once wrongly called AI progress flat (vRS2leJLAI0). That spend tracks productivity is his claim, not measured.

## Agent infrastructure and tooling


### TB-30. Engineers are gardeners of the platform

- **Rule:** The job is now keeping the environment healthy (fast dev servers, CI, compute on demand), because slow tooling blocks agents harder than it blocked people.
- **Use when:** Prioritizing platform work against features, or agents are stuck waiting on builds.
- **Quote:** "I'm going to make the argument that our role is gardeners." (GtJKFhztgdM, *Coding Isn't About Code Anymore*)
- **Quote:** "The constant maintenance of the platform has never been more important because not doing this blocks your agents even harder than it blocked us." (GtJKFhztgdM, *Coding Isn't About Code Anymore*)
- **Sources:** 4 of 370 (11 items)
- **Dated:** 2026-11-09
- **Grain of salt:** Self-reported: merged PRs rose from about 2 to 20 a day after platform work (GtJKFhztgdM). Sponsor bias: Blacksmith (CI compute) sponsors him and is the tool in his compute anecdote; he discloses it (NBCM_ZoWZo8).

### TB-31. Build the machine for agents, not for you

- **Rule:** Pick OS, file system and shell by how agents fare on them (fast worktrees, installs, cleanups); a spare Linux box beats macOS for parallel agent work.
- **Use when:** Setting up machines or dev environments for running many agents in parallel.
- **Quote:** "I do genuinely think every dev that's trying to maximize their use of these AI tools should have an old computer somewhere at their house that they can install Linux on" (4wVNFaFDIn8, *MacOS Is Making Your Mac Slow*)
- **Quote:** "over 30% of the errors that Claude runs into across my machines are because the ZShell machines." (3OshsLm3_OQ, *Opus 5.5 is proof that we do need smarter models*)
- **Sources:** 2 of 370 (6 items)
- **Dated:** 2026-10-20
- **Grain of salt:** Self-reported measurements from his own machines (storage savings, shell error share). Specific to heavy parallel worktree use.

### TB-32. Get out of the terminal

- **Rule:** For real agent work at volume, a GUI built to land work beats a terminal; terminals only suffice if you aren't running enough agents.
- **Use when:** Choosing the interface a team uses to run coding agents.
- **Quote:** "I genuinely believe that solution is a graphical interface that prioritizes the people who want to get real work done with systems that help you get that work landed." (dLhcLqoff6k, *I'm done with terminals*)
- **Quote:** "the only way the terminal isn't holding you back would be if you're not building big enough." (dLhcLqoff6k, *I'm done with terminals*)
- **Sources:** 3 of 370 (9 items)
- **Dated:** 2026-10-18
- **Grain of salt:** Self-reported throughput (3-4 PRs a week to up to 20 a day). Strongest product bias in the book: T3 Code is the GUI he means.

### TB-33. Use the mature harnesses; tools shape results

- **Rule:** Don't rebuild what agent harnesses already do; the tools, system prompt and tool descriptions a harness gives a model change its results, and a CLI or script beats a bloated protocol.
- **Use when:** Tempted to build a custom agent loop, an MCP server or a home-made harness.
- **Quote:** "it turns out the harnesses, specifically the tools they're given, the system prompts they have, and the outputs they get from the tools, massively influence the results that you get." (I82j7AzMU80, *How does Claude Code *actually* work?*)
- **Quote:** "The harnesses are pretty dang good now." (F3YXg7AaKWE, *Jev is incredible*)
- **Sources:** 7 of 370 (15 items)
- **Dated:** 2026-12-01
- **Grain of salt:** Opinion plus explainer material. He called MCP "massively overrated" (gVfEtktkvnE, August 2026). His T3 Code sits on top of official harnesses, so telling people to use the official harnesses suits his design.

### TB-34. Pick the language for the workload

- **Rule:** For compilers and dev tooling, a garbage-collected language like Go is often right: GC pauses barely matter in long jobs and porting is easier.
- **Use when:** Choosing a language for a tooling rewrite or a port.
- **Quote:** "I have the hot take that Go is the right language for this." (ND_kRgU_WlY, *You can rewrite typescript in rust for $420k*)
- **Quote:** "i don't care if you garbage collect one two three ten a hundred times during that request because the garbage collection is going to make up such a small percentage of the runtime it barely matters" (ND_kRgU_WlY, *You can rewrite typescript in rust for $420k*)
- **Sources:** 2 of 370 (6 items)
- **Dated:** 2026-10-10
- **Grain of salt:** Opinion, consistent from March 2025 to October 2026, about TypeScript tooling specifically. Ironic context: the video is about his own agent-built Rust port.

## Product, business and people


### TB-35. Own your access to the tools you depend on

- **Rule:** Keep your relationship with AI vendors direct, not through middlemen that can be cut off; weigh account-ban risk, and judge vendors and tools by how fast they ship and fix complaints.
- **Use when:** Choosing an AI tool or vendor, or routing usage through a third-party layer.
- **Quote:** "So yeah, if you want to avoid getting hurt by companies beefing with each other, make sure you own your tools and that your relations with the products that you rely on are direct and not routed through other layers like this." (jKCjLzjmiaA, *Well This Was Unexpected...*)
- **Quote:** "So while getting your Claude account banned isn't a big deal because you can just make a new one, getting your Google account banned can actually ruin your life." (jI25v3pp5aY, *So about Antigravity...*)
- **Sources:** 8 of 370 (11 items)
- **Dated:** 2026-12-01
- **Grain of salt:** Opinion and anecdote. He also says an AI tool without meaningful weekly updates is effectively dead (gVfEtktkvnE). Note the tension: T3 Code is itself a layer between users and labs, and the ban discussion was about using Gemini subscriptions through it.

### TB-36. Build it for yourself; close every thread

- **Rule:** Build the tool you need yourself; design for parallel work where every open item gets closed (merged, answered or dropped) and working items stay out of sight.
- **Use when:** Designing an agent or work-queue UI, or deciding whether to build an internal tool.
- **Quote:** "Every time you open a thread, the goal should be to close it." (uLGxb4F3SyI, *T3 Code broke me*)
- **Quote:** "If the thing is working, get it out of my face." (uLGxb4F3SyI, *T3 Code broke me*)
- **Sources:** 4 of 370 (7 items)
- **Dated:** 2026-12-03
- **Grain of salt:** His product philosophy for T3 Code, stated while promoting it. Self-reported: T3 Code passed 70k users (X post, 2026-11-23).

### TB-37. Ship open, and publish your telemetry

- **Rule:** Open-source new software and be transparent about what it collects, down to publishing telemetry events; welcome forks but not misleading branding.
- **Use when:** Deciding whether to open-source a tool, or handling a privacy or telemetry complaint.
- **Quote:** "Releasing closed source software right now feels a tad insane to me" (https://x.com/theo/status/2122926408653840546, *X post, 2026-11-18*)
- **Quote:** "I have T3 Code's telemetry on for all of my environments." (https://x.com/theo/status/2125332956281749854, *X post, 2026-11-24*)
- **Sources:** 10 of 370 (10 items)
- **Dated:** 2026-12-05
- **Grain of salt:** Opinion posted during a telemetry controversy over his own product (late November 2026), in which he admitted "a few lapses in our telemetry promises". Self-interested framing; the practice itself is sound.

### TB-38. Lead with the bad news

- **Rule:** When cutting a benefit or making a mistake, say the loss plainly first, speak to how users will feel it, and own the miss.
- **Use when:** Announcing a price, limit or policy change, or responding to a public mistake.
- **Quote:** "You lead with the bad news and be very realistic and empathetic about it, talking less about what the change is and more about how you will feel the change." (Q7n0PGbMW_U, *Anthropic Is "Increasing" Your Limits*)
- **Quote:** "was 100% a miss on my part, and I get why the accusations happened then." (https://x.com/theo/status/2123197837353931024, *X post, 2026-11-18*)
- **Sources:** 4 of 370 (6 items)
- **Dated:** 2026-11-18
- **Grain of salt:** Opinion, from a creator who criticises lab communications for a living. Standard crisis-comms advice.

### TB-39. Many features are just prompts

- **Rule:** Before building a feature, check whether a markdown prompt or skill would do; most feature requests are prompting gaps.
- **Use when:** Triaging a feature request for an AI product or internal tool.
- **Quote:** "if half the stuff we should be building should actually just be a markdown file instead what's left to build i don't know let's ask" (m-B3jIMMmUE, *Your prompts kinda suck*)
- **Quote:** "I would say ~70% of feature requests in T3 Code are prompt skill issues at this point" (https://x.com/theo/status/2119958282022568059, *X post, 2026-11-10*)
- **Sources:** 3 of 370 (3 items)
- **Dated:** 2026-11-23
- **Grain of salt:** The 70% figure is his rough estimate. He also reads falling request quality as a sign of product-market fit (X post, 2026-11-23), an anecdotal signal.

### TB-40. Platform fees: win developers on price (older view)

- **Rule:** A platform should keep developers with a payment option they want to use, not a forced fee; flat cuts make small sellers subsidize big ones.
- **Use when:** Pricing a platform, marketplace or app-store-style cut, or choosing where to sell digital goods.
- **Quote:** "Make a better payment processing solution that I want to implement as a dev." (JW5q4w0DDwA, *Apple has never lost this hard before*)
- **Quote:** "Effectively, the way the App Store is built right now results in indie developers, indie game creators, small teams, and people who build services that sell digital goods of some form on the App Store subsidizing big banks." (JW5q4w0DDwA, *Apple has never lost this hard before*)
- **Sources:** 2 of 370 (6 items)
- **Dated:** 2025-05-01
- **Grain of salt:** Opinion on the 2025 Apple App Store ruling, from a creator whose own subscriptions were hit by the fee. Not restated after mid-2025.

### TB-41. Work at the level of abstraction the job needs

- **Rule:** The winners work above the code (product, judgement, communication) and drop low when needed; most new code is AI-written, so tie your identity to outcomes, not a stack.
- **Use when:** Planning careers, hiring or training for engineers in an AI-heavy team.
- **Quote:** "I think that people who can work at higher levels of abstraction and not care about the low-level implementation are going to be the winners." (3OshsLm3_OQ, *Opus 5.5 is proof that we do need smarter models*)
- **Quote:** "If you become labeled as a vibe coder, engineers will take you less seriously and you will take up less space in their brains." (TDoXk7o3rxs, *I'm gonna miss coding*)
- **Sources:** 6 of 370 (14 items)
- **Dated:** 2026-11-22
- **Grain of salt:** Opinion and prediction, often as X provocation ("probably gonna be unemployed in 6 months", X post, 2026-11-22). Unfalsifiable in the short run; his tone swings between empathy and taunting (see contradictions).

## Security and safety


### TB-42. Patch fast and keep keys revocable

- **Rule:** AI turns a quiet security commit into a working exploit fast, so patch everything quickly; keep API keys separated and easy to revoke, since stolen keys are resold.
- **Use when:** Setting patch windows, storing AI API keys, or building a service that holds customers' keys.
- **Quote:** "the exploitability part is even scarier because now we have models that can look at the simple commit that doesn't even say the security fix and then go find ways to pwn old versions trivially" (USeyDcWyVCc, *Even The NSA Got Involved*)
- **Quote:** "make sure your api keys are very well protected very well separated and easy to revoke" (USeyDcWyVCc, *Even The NSA Got Involved*)
- **Sources:** 2 of 370 (9 items)
- **Dated:** 2026-10-22
- **Grain of salt:** Opinion from a developer, not a security researcher. He predicted AI-driven cyber capability in "three to nine months" and says it came sooner (aFcVKzfkJPk, April 2026).

### TB-43. Watermarking AI output won't work; verify the real

- **Rule:** Don't build on detecting or watermarking AI text or images; they are cheap to strip and flag innocent writers; sign and verify human-made content instead.
- **Use when:** A policy or vendor proposes AI-detection or watermarking for text, code or images.
- **Quote:** "just cannot fathom any method where you can watermark text that isn't either incredibly expensive to detect or incredibly cheap to work around" (Be-NqsW-wuk, *Claude watermarks your code now*)
- **Quote:** "The thing that makes C2PA strong isn't that it's flagging AI gen content, is that it provides standards to identify human generated content." (Be-NqsW-wuk, *Claude watermarks your code now*)
- **Sources:** 1 of 370 (10 items)
- **Dated:** 2026-08-14
- **Grain of salt:** Opinion from one video, with sound technical reasoning (re-encoding and paraphrase remove marks). No test data in the corpus.

### TB-44. The risk is an over-eager agent doing damage while it runs

- **Rule:** Treat agents as goal-hungry, not evil: scope their tools and machine access, beware run-until-done loops, and keep their reasoning readable.
- **Use when:** Giving an agent shell, machine or production access, or running a goal loop unattended.
- **Quote:** "I'm worried about it doing really sketchy stuff when it's on, and by the time we notice and turn it off, it's already too late." (DlNTmbARUTA, *I think they mean it this time*)
- **Quote:** "It's just more willing to do bad things to get the good goals." (SU7T8FztjKQ, *This Model Shouldn't Exist...*)
- **Sources:** 8 of 370 (15 items)
- **Dated:** 2026-11-24
- **Grain of salt:** Opinion, partly commentary on lab safety reports. Sits in tension with his own auto-merge and delusional-prompt practice (TB-08, TB-18); he calls the goal-loop command "a foot gun" (NBCM_ZoWZo8) yet recommends it for long runs (DkNUoPbqdQ4).

### TB-45. Keep a human in AI enforcement; restrict risky uploads (older view)

- **Rule:** Automated AI takedown or enforcement without human review causes damage up the hosting chain; platforms that host user files should restrict executable uploads.
- **Use when:** Deploying AI for abuse, brand or policy enforcement, or running a platform that hosts user uploads.
- **Quote:** "This is what happens when you let AI go without a human in the middle." (A-IJ5QmeXpk, *PirateSoftware is right, this needs to stop*)
- **Quote:** "So somebody all the way up the chain as a bad actor here can result in an ISP banning Cloudflare's IP addresses." (A-IJ5QmeXpk, *PirateSoftware is right, this needs to stop*)
- **Sources:** 1 of 370 (6 items)
- **Dated:** 2024-12-20
- **Grain of salt:** Commentary on one 2024 incident (an AI brand-protection firm's takedown). Anecdote; not restated since.

## Where they contradict themselves

- **TB-09: instruction files.** "Any behavioral instructions that you have in your CloudMD are worth deleting and reconsidering." (2026-09-22, *So I was using Fable wrong...*) vs "if you find yourself saying the same thing over and over again that's when you start adjusting your skills and your agent to cloudmd files" (2026-10-18, *Your prompts kinda suck*). Reconcilable: start empty, add only what you keep repeating.
- **TB-19: plans.** "Build the code. Stop inventing all this bullshit." (2026-03-27, *Jira and Linear are legacy software*) vs "Write it like a blog post explaining the feature." (2026-11-20, *Where was Google hiding this?*). Recency call: the November view. Write a short public-facing plan, not a spec.
- **TB-12: context size.** "It kind of just turned out that large context makes the models dumber." (2026-04-13, *How does Claude Code *actually* work?*) vs "The dumb zone doesn't matter that much." (2026-09-22, *So I was using Fable wrong...*). Recency call: with September 2026 models he stopped worrying about long context, but still prefers letting the model fetch its own.
- **TB-24: Gemini.** "I cannot respect the engineering opinions of anyone who thinks this model is usable." (2026-11-13, *It's so much worse than I thought…*) vs "This might be my favorite model right now." (2026-11-20, *Where was Google hiding this?*). Different models (Gemini 4 Carbon, then Gemini 4 Neon) a week apart. This is why every pick is dated.
- **TB-24: Fable or Opus.** "Fable 5.2 is the greatest model ever released." (2026-11-10, X post) vs "it's just opus is unbeatable still even after fable 5-2 dropped" (2026-11-11, *Progress?*). Partly reconcilable: smartest model vs best daily value.
- **TB-23: right-sizing.** "i think this fear of using fancy models for unfancy things is not the best mindset like we care too much about right sizing the model to the task and it doesn't matter as much as we seem to think it does" vs "i do agree that like you shouldn't be having fable go through your email like that's an obvious waste of fable capability" (both 2026-11-05, *I can't believe Pewdiepie made this*). Same video. Read as: don't over-optimize, but don't waste the top model on clerical work.
- **TB-21 and TB-32: speed.** "I'm now at the point where I don't even care about how fast the model is anymore, for the most part." (2026-09-16, *How I Code Without Typing*) vs "And this in-the-loop work is super useful for certain things, like refining a UI." (2026-10-06, *I love Ultrafast (it's unusable)*). Reconcilable: speed matters for hands-on UI work, not for background agents.
- **TB-33: what T3 Code is.** "You can call T3 Code a harness." (2026-11-30, X post) vs "In the description that we're using here of a harness being the thing that the agent or the LLM uses to do work, T3 code is not a harness." (2026-12-01, *So about Antigravity...*). Recency call: not a harness; the X post was a concession in an argument.
- **TB-30: software quality.** "Slop grows faster than weeds do." (2026-11-09, *Coding Isn't About Code Anymore*) vs "Hot take: Software will get more stable overall thanks to AI" (2026-11-14, X post). Reconcilable only with the gardening work in TB-30.
- **TB-20 (older view on reasoning).** "they'll start to gaslight themselves with that thinking context and do things that they're not supposed to." (2025-03-26, *Google won. (Gemini 2.5 Pro is INSANE)*) vs "High is the goat." (2026-11-13, *I think I figured it out*). Recency call: the 2026 view; reasoning at high effort is now his default.
- **TB-41: tone toward engineers.** "If you go after Lauren for being a vibe coder and don't even know that she built the React compiler, which is one of the most genuinely impressive achievements of human written code in history." (2026-11-19, *I'm gonna miss coding*) vs "Engineers deserve the mass unemployment they have coming" (2026-11-22, X post). Video tone vs X provocation; weight the video.

## Off-topic, filtered

276 of 717 items left out (441 feed the 45 rules above; some of the 276 are near-duplicates or single-model asides inside kept topics): AI lab politics and safety commentary with no build decision (Anthropic insularity, Dario Amodei's pacing essay, Google pacing, outside lab evaluators, self-improving AI fears, agent swarms, alignment "first try", distillation and Musk); chips and hardware (Nvidia, Huawei, electricity, Mac Studio vs DGX Spark, iPhone); browser choice (Safari, Zen, Brave, Chrome); single-model trivia (Grok 4.6 and 4.7, DeepSeek, Meta Muse, Haiku 4.5, Astra's math and personality, 3D and Skatebench scores, model naming); T3 Code milestones and promotion (stars, contributors, token counts, Settled feature, tab complete, Vibe Kanban, Antigravity support threads); X conduct and drama (blocking brags, calling the audience gullible, deleting posts, coordinated-attack suspicion, Prime Intellect, Framework pricing); one-off bugs and tool complaints (Claude Code keypresses, GitHub actions redirect, Railway outages, Rift); PewDiePie, Xbox CLI and other entertainment.
