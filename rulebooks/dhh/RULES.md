# DHH rulebook

**Who:** David Heinemeier Hansson, Danish programmer; created Ruby on Rails; co-owner and CTO of 37signals (Basecamp, HEY); creator of the Omarchy Linux distribution.

**Seat:** Contrarian CTO/CEO voice: simplicity, owning your infrastructure over renting the cloud, small teams, Rails, AI-assisted programming, and taste.

**Corpus:** 151 sources with extracted items: 40 blog posts (world.hey.com/dhh), 18 talk and podcast transcripts (of 20 collected, including the Rails World 2026 keynote), and 93 X posts (of 302 collected). 367 items (123 blog, 146 video, 98 X). Dates 2025-01-07 to 2026-12-07; all X items and 15 of 18 transcripts are from 2026. Transcripts have no speaker labels; X post ids are the post URL. Source list: SOURCES.tsv.

**Built:** 2026-12-07 (Haiku extraction, Opus clustering and verification).

Rules distilled from public content. Not affiliated with or endorsed by David Heinemeier Hansson. Every rule cites its source.

**Reading it.** "Sources" = how many of the 151 sources had an item in this cluster: a proxy for how often he says it, not proof it works. Every quote was checked as a verbatim substring of its source file on 2026-12-07 (X quotes against that post's own section). Transcripts are auto-transcribed, so wording is his but punctuation and model names are the transcriber's (for example "Opus of Fable", "Cloud Code" for Claude Code). Interview transcripts carry no speaker labels: every interview quote below was read in context and kept only where the line is his answer, not the host's question.

**Standing grain of salt (applies to every rule).** He co-owns 37signals, which sells Basecamp and HEY against the SaaS and cloud vendors he criticises, and he ships Omarchy, the Linux distro he argues every agent user should run. His cloud-exit savings, team sizes, PR counts and install times are self-reported and unaudited. He is a strong-opinion writer by trade and says so; almost nothing here is data. His AI views changed sharply between mid-2025 and late 2026 (see contradictions), so prefer the newest dated quote.


## Working with agents


### DHH-01. Agents write the code now

- **Rule:** Default to agents writing the code; hand-typing production code is no longer the economical way to build software.
- **Use when:** Planning any build, staffing a project, or deciding whether a person should hand-write something.
- **Quote:** "Coding agents have gotten so good that it's simply not an economically viable enterprise going forward to have humans typing out lines of Ruby, Rust, or C++." (2026-10-06-over-my-dead-pencil, *Over my dead pencil*)
- **Quote:** "at 37signals, a couple of weeks ago, we made the decision that it clearly means we're done writing code by hand." (vDjW_dRyKXY, *Rails World 2026 Opening Keynote - DHH*)
- **Sources:** 8 of 151
- **Dated:** 2026-12-04
- **Grain of salt:** Self-reported practice at a 60-ish person company with mature codebases and a founder who reviews obsessively. A 180 from his 2025 view (see contradictions). Does not transfer cleanly to regulated or safety-critical code (he says so himself, DHH-07).

### DHH-02. Update your priors at every model jump

- **Rule:** Re-test your AI opinions whenever a new frontier model or harness lands; a nine-month-old view of what AI can do is wrong.
- **Use when:** Someone cites an old failure ("we tried it last year"), or a policy rests on last year's capability.
- **Quote:** "If you have not updated your priors to the progress that has happened over the nine months, you're flying blind." (H2W3DvVAXaw, *#341 Confronting The Creator Of Omarchy | DHH*)
- **Quote:** "Change, momentum, and adoption first comes gradually then all at once." (https://x.com/dhh/status/2129465813862162494, *X post, 2026-12-06*)
- **Sources:** 4 of 151
- **Dated:** 2026-12-06
- **Grain of salt:** Opinion. Sound advice in a fast-moving field; he also uses it to dismiss critics in advance.

### DHH-03. Try it yourself, but skip the FOMO

- **Rule:** You cannot be argued into understanding agents; sit down with a frontier model and a good harness. You do not need to track every release to catch up.
- **Use when:** A skeptic or leader wants a debate or a deck instead of hands-on time; or someone feels hopelessly behind.
- **Quote:** "This is another one of those cases where words just are not effective." (JiWgKRgdgpI, *DHH's new way of writing code*)
- **Quote:** "That's just worth having in mind that this FOMO, that unless you're up on all of it as it happens, play by play, you're left behind is complete and utter nonsense." (JiWgKRgdgpI, *DHH's new way of writing code*)
- **Sources:** 6 of 151
- **Dated:** 2026-08-26
- **Grain of salt:** Opinion plus his own conversion story. Directly useful for AI enablement: hands-on time beats persuasion.

### DHH-04. One model builds, a different one reviews

- **Rule:** Have a second, differently sourced model (or a review bot) check the first one's work before merge.
- **Use when:** Setting up an agent workflow or a merge gate.
- **Quote:** "This is my standard operating procedure now. I'll have Opus of Fable do the work, and then I always end it, review with Codex X High." (NYFGCESmikA, *DHH: Future of Programming, AI, Agentic Engineering, Vibe Coding & Linux | Lex Fridman Podcast #501*)
- **Quote:** "\"Merge when green and free of greptiles\" has become a common prompt in this house." (https://x.com/dhh/status/2125584945636905061, *X post, 2026-11-25*)
- **Sources:** 4 of 151
- **Dated:** 2026-11-25
- **Grain of salt:** His anecdote. Cross-model review is a cheap, widely used practice; no numbers on what it catches.

### DHH-05. Tests are the agent's feedback loop

- **Rule:** Make agents write and run tests in a loop so every change is checked; that is what keeps hallucinations out of the pull request.
- **Use when:** Agents are thrashing ("whack-a-mole") or producing plausible but broken code.
- **Quote:** "Then you ask them to write tests and put them in a loop where every single time they change something, they have feedback of whether that broke something else." (OSjmLh0cyVo, *DHH - Omarchy the Agent OS*)
- **Quote:** "So even when they do hallucinate, the hallucination never makes it into the pull request because they've just run all the code and it does." (1JYTtAODjN8, *DHH: Basecamp 5, Vibe Coding, and the Future of Rails*)
- **Sources:** 2 of 151
- **Dated:** 2026-09-18
- **Grain of salt:** Anecdote; matches common agent practice. "Hallucination stopped being a thing" overstates it: tests only catch what they test.

### DHH-06. Humans own the architecture

- **Rule:** Do not let agents take the architecture wherever they want on a large system; they bolt on and cut holes to reach the goal.
- **Use when:** Agents are working on a core, long-lived codebase rather than a throwaway app.
- **Quote:** "I would not at this point just say, hey, agents, you take the architecture wherever you want." (OSjmLh0cyVo, *DHH - Omarchy the Agent OS*)
- **Quote:** "And I do feel at the moment agents are eager to please as quickly as possible in as few tokens as possible." (1JYTtAODjN8, *DHH: Basecamp 5, Vibe Coding, and the Future of Rails*)
- **Sources:** 2 of 151
- **Dated:** 2026-09-18
- **Grain of salt:** Anecdote from Basecamp 5, where designers vibing features left "holes". He adds he is "not convinced" a re-run with newer models would repeat it, so this may age fast.

### DHH-07. Match review depth to criticality

- **Rule:** Low-stakes apps can be vibe coded and agent-reviewed; billing, data integrity and core products keep human review. Reading every line of everything does not scale.
- **Use when:** Deciding how much human review a change or app needs.
- **Quote:** "If you know how to steer it, if you can sort of review it, if the criticality is low enough, it's okay to vibe code." (F7fe9pa8OeE, *Omarchy Quattro*)
- **Quote:** "Anything that's to do with billing or data integrity, I don't have the confidence yet." (ayVzHr75gls, *Keynote: Where the tracks go next / David Heinemeier Hansson - Kaigi on Rails 2026*)
- **Quote:** "We cannot get the most out of this agent acceleration if we're still reading the majority of the code." (ayVzHr75gls, *Keynote: Where the tracks go next / David Heinemeier Hansson - Kaigi on Rails 2026*)
- **Sources:** 6 of 151
- **Dated:** 2026-10-30
- **Grain of salt:** Opinion. A sensible risk-tiering frame; his X post of 2026-10-30 is harsher (see contradictions), so use the talk version.

### DHH-08. Taste is the merge gate: "could this be simpler?"

- **Rule:** Do not merge sloppy agent code; the one redirect that always pays is asking whether it could be simpler.
- **Use when:** Reviewing agent output that works but is bloated or ugly.
- **Quote:** "The only repeated redirecting prompt I typically type or dictate from here is \"could this be simpler?\"." (https://x.com/dhh/status/2118712924218773709, *X post, 2026-11-06*)
- **Quote:** "I'm not going to merge their stuff if it's sloppy." (JiWgKRgdgpI, *DHH's new way of writing code*)
- **Sources:** 2 of 151
- **Dated:** 2026-11-06
- **Grain of salt:** Anecdote; "beautiful code is likely correct" (same interview) is an aesthetic belief, not evidence.

### DHH-09. Code is disposable; throw it away

- **Rule:** When agent output has the wrong shape, reset and regenerate, or have an agent clean-room a correct fix, instead of patching it.
- **Use when:** Sunk-cost attachment to a large agent-written diff; a contributor found the right problem with the wrong code.
- **Quote:** "i don't feel bad at all about flushing a thousand lines of code down the toilet because I know these agents will happily charge me for the tokens to build another implementation on it." (1JYTtAODjN8, *DHH: Basecamp 5, Vibe Coding, and the Future of Rails*)
- **Quote:** "And then I just asked Claude, can you just clean room this?" (JiWgKRgdgpI, *DHH's new way of writing code*)
- **Sources:** 2 of 151
- **Dated:** 2026-06-12
- **Grain of salt:** Anecdote. True when tokens are cheap relative to your time; less so on metered budgets.

### DHH-10. Start vague, then iterate; prune stale agent instructions

- **Rule:** Give agents a loose brief, use what comes back, then refine; an AGENTS.md written several model generations ago actively hurts.
- **Use when:** Writing specs or standing instructions for agents.
- **Quote:** "In the agentic age, you should resist the temptation to be overly specific up front." (NYFGCESmikA, *DHH: Future of Programming, AI, Agentic Engineering, Vibe Coding & Linux | Lex Fridman Podcast #501*)
- **Quote:** "And any agents.md file that was written three model jumps ago is not only going to be outdated, but it's literally going to be harmful to your agent's ability to do work at the best of its ability." (1JYTtAODjN8, *DHH: Basecamp 5, Vibe Coding, and the Future of Rails*)
- **Sources:** 2 of 151
- **Dated:** 2026-08-26
- **Grain of salt:** Opinion. Conflicts with spec-first agent practice (Pocock, Tan); works best when the builder can judge results fast.

### DHH-11. Delegate asynchronously, batch the decisions

- **Rule:** Work with agents asynchronously, not as a chat; let them do the toil while you are away and bundle the decisions that need you.
- **Use when:** Designing an agent workflow or an agent product's interaction model.
- **Quote:** "It's clear that when you work with agents, the best way to work with them is actually asynchronously." (vDjW_dRyKXY, *Rails World 2026 Opening Keynote - DHH*)
- **Quote:** "They should be working when you're not working." (_CuibYl_Fh0, *Is Linux the perfect operating system? - Omarchy interview with DHH*)
- **Sources:** 2 of 151
- **Dated:** 2026-09-24
- **Grain of salt:** Opinion; he admits "this is not where we are in this moment" and describes 16-hour days of hands-on prompting (DHH-25).

### DHH-12. Judge AI against the median human, not the ideal

- **Rule:** Compare agent output to the average human programmer's real output, which was never pristine.
- **Use when:** Someone rejects AI code for flaws human code also has.
- **Quote:** "We should also compare it to like, what's the median quality software?" (H2W3DvVAXaw, *#341 Confronting The Creator Of Omarchy | DHH*)
- **Quote:** "At this point, agents clearly make fewer mistakes, write more maintainable code, and better document their work than the average human programmer." (https://x.com/dhh/status/2127321090460381201, *X post, 2026-11-30*)
- **Sources:** 5 of 151
- **Dated:** 2026-11-30
- **Grain of salt:** Opinion; "clearly" and "99% of programmers" (OSjmLh0cyVo) are claims without data. The median-comparison framing itself is fair.

### DHH-13. Put agents on QA, bug reports and release

- **Rule:** Use agents for exploratory testing, bug reports and the path to release; aim to automate fix, PR, QA and release end to end.
- **Use when:** Manual QA or triage is the bottleneck.
- **Quote:** "Plan is to be able to fully automate the flow from agentic bug fixes -> agentic PRs -> agentic QA -> agentic release." (https://x.com/dhh/status/2117655933287555283, *X post, 2026-11-03*)
- **Quote:** "Bug reports by humans are terrible on average. Bug reports by agents are excellent on average." (https://x.com/dhh/status/2113847430168908018, *X post, 2026-10-24*)
- **Sources:** 3 of 151
- **Dated:** 2026-11-03
- **Grain of salt:** Plan and opinion, stated on a hobby-scale open-source OS; not yet shown on a paid product with an SLA.

### DHH-14. Pick models per job, on your own evals; the harness counts too

- **Rule:** Run your own shoot-outs, assign each model the work it is best at, and weigh the harness as much as the model.
- **Use when:** Choosing a default model, or a model seems to have "got worse".
- **Quote:** "This has held up all week, so now Neon is my default driver for anything to do with systems work and optimization." (https://x.com/dhh/status/2126235569873399828, *X post, 2026-11-27*)
- **Quote:** "The fact that Cloud Code and soon OpenCode and all the others got so good at letting the models thrive." (OSjmLh0cyVo, *DHH - Omarchy the Agent OS*)
- **Sources:** 9 of 151
- **Dated:** 2026-12-07
- **Grain of salt:** Anecdotes; his model rankings shift weekly and his "nerfing" takes contradict each other (see contradictions). Use the method, not his picks.


## Engineering in the agent era


### DHH-15. Every product gets a CLI

- **Rule:** Give every app a command-line interface, plain config and machine-readable text; agents want CLIs, raw SQL and Markdown, not GUIs or heavy protocols.
- **Use when:** Making a product or internal tool usable by agents; choosing between MCP and a CLI.
- **Quote:** "Hey, if your app doesn't have a CLI, I want to see it by next Friday." (vDjW_dRyKXY, *Rails World 2026 Opening Keynote - DHH*)
- **Quote:** "They want a command line interface for everything." (TtOoLanFzGw, *Why AI Has DHH Working 16-Hour Days*)
- **Sources:** 6 of 151
- **Dated:** 2026-12-02
- **Grain of salt:** Opinion with a product stake (Omarchy is pitched as the CLI-first agent OS). "go straight to CLIs and skills" (JiWgKRgdgpI) is his call, not settled practice.

### DHH-16. Repetition is cheap now: fewer abstractions, isolated lanes

- **Rule:** With agents, prefer self-contained, repetitive code and isolated components over shared abstractions, so many agents can work in parallel; cheap change also means improving what already exists.
- **Use when:** Designing a codebase or framework for agent-heavy development.
- **Quote:** "Well, now the price of repetition has gone to near zero." (vDjW_dRyKXY, *Rails World 2026 Opening Keynote - DHH*)
- **Quote:** "DRY is a human pattern." (https://x.com/dhh/status/2128158222552809729, *X post, 2026-12-02*)
- **Quote:** "The cost of fundamental change has fundamentally changed." (ayVzHr75gls, *Keynote: Where the tracks go next / David Heinemeier Hansson - Kaigi on Rails 2026*)
- **Sources:** 6 of 151
- **Dated:** 2026-12-02
- **Grain of salt:** Opinion; a reversal of the DRY principle Rails is built on. Untested at scale; duplicated code still costs humans when something breaks.

### DHH-17. Shorter bets, time-boxed

- **Rule:** Give development bets less time than you want; old six-week cycles are now too long for most features.
- **Use when:** Planning cycle length or deciding whether to keep pushing a struggling bet.
- **Quote:** "There's obviously no universal answer, but I'd argue that whatever the answer, it's \"less than you think, less than you want\"." (2025-02-20-when-to-give-up, *When to give up*)
- **Quote:** "I have a hard time imagining that almost anything we can come up with, almost any feature we can come up with in Basecamp would require six weeks to implement." (1JYTtAODjN8, *DHH: Basecamp 5, Vibe Coding, and the Future of Rails*)
- **Sources:** 2 of 151
- **Dated:** 2026-06-12
- **Grain of salt:** Opinion plus anecdote. Notably undercuts 37signals' own Shape Up book.

### DHH-18. Drop tests that never catch bugs (older view)

- **Rule:** Kill slow test suites (for him, browser system tests) that have not caught real production bugs.
- **Use when:** CI is slow and a test category has no record of catching anything.
- **Quote:** "This year, we finished our decision to fold, and to give up on using these types of system tests on the scale we had previously thought made sense." (2025-02-20-when-to-give-up, *When to give up*)
- **Quote:** "I've never heard of a single bug we pushed to production in Hay that this shit would have caught." (gcwzWzC7gUA, *Rails World 2025 Opening Keynote - David Heinemeier Hansson*)
- **Sources:** 2 of 151
- **Dated:** 2025-09-04
- **Grain of salt:** Anecdote, pre-agent era. His 2026 view leans the other way: tests as the agent's loop (DHH-05) and agentic testing (DHH-13). Apply only to tests with a proven zero hit rate.

### DHH-19. Speed is a feature; refuse the current standard

- **Rule:** Treat speed as a product feature and keep pushing past "good enough" numbers, including on cheap, low-end hardware.
- **Use when:** A team settles for slow installs, boots, builds or load times; or optimizes only for high-end users.
- **Quote:** "Incredible what's possible if you refuse to be satisfied with whatever happens to be the current standard." (https://x.com/dhh/status/2117222836620202375, *X post, 2026-11-02*)
- **Quote:** "I'm as ambitious for the low end as I am for the high end." (https://x.com/dhh/status/2129804479088206331, *X post, 2026-12-07*)
- **Sources:** 10 of 151
- **Dated:** 2026-12-07
- **Grain of salt:** Opinion; his install-time records ("SIX SECONDS") are self-reported. Excellent default for consumer UX; weigh against cost elsewhere.

### DHH-20. Benchmark on your real workload

- **Rule:** Synthetic scores mislead; measure on your own test suite or task, which may show local hardware beating cloud machines.
- **Use when:** Buying hardware, choosing instance types, or comparing local vs cloud.
- **Quote:** "But as with the example of video games, it's often deceiving just to compare the Geekbench numbers, because it all depends on what you're doing." (2025-05-18-cheap-mini-pcs-have-gotten-really-good, *Cheap mini PCs have gotten really good*)
- **Quote:** "And it was about twice as fast running it on the 16 physical cores I have in that AMD locally compared to 20 enterprise grade, data center grade cores in the cloud." (1JYTtAODjN8, *DHH: Basecamp 5, Vibe Coding, and the Future of Rails*)
- **Sources:** 3 of 151
- **Dated:** 2026-06-12
- **Grain of salt:** Self-reported single benchmark. The method (test your own workload) is sound regardless.


## Product and taste


### DHH-21. Distill: kill darlings, accept finished, keep old versions

- **Rule:** Cheap building breeds bloat, so cut features on purpose, accept that a product can be finished, and do not force customers off a version they like.
- **Use when:** Agents make it easy to add features; planning a redesign or forced migration.
- **Quote:** "And therefore, our task as software builders becomes so much more about distilling it, so much more about killing our darlings, killing features that we think are good, but are just too much." (76rR68ktQvo, *DHH: How to Build a Profitable Company Without Losing Control*)
- **Quote:** "If you have unlimited time, unlimited money, and unlimited people, you're going to build a blob." (76rR68ktQvo, *DHH: How to Build a Profitable Company Without Losing Control*)
- **Quote:** "So for Basecamp, we kept those old versions." (76rR68ktQvo, *DHH: How to Build a Profitable Company Without Losing Control*)
- **Sources:** 2 of 151
- **Dated:** 2026-07-26
- **Grain of salt:** Opinion plus his Basecamp anecdote (an old version he says still makes "millions" in profit: self-reported). Keeping old versions costs ops and security work most small teams cannot carry. An older form of the anti-complexity argument: "It takes someone to purchase from a merchant of complexity for the merchant of complexity to make any money at all" (gcwzWzC7gUA, 2025-09-04).

### DHH-22. Lower the barrier to the first win

- **Rule:** Make setup trivial and fast; most people quit before they get going.
- **Use when:** Designing onboarding, install, or first-run experience.
- **Quote:** "That you're basically alienating 95% of people who might have gone on the journey had you just made it a little easier to get going." (zikJTpJgzzo, *DHH discusses Linux and Omarchy*)
- **Quote:** "And my target for that is always open your computer, bam, ready to go." (MFQLvwKbRGo, *DHH Full Talk + Slides | Building a Beautiful, Fun, and Agentic Linux with Omarchy*)
- **Sources:** 4 of 151
- **Dated:** 2026-11-15
- **Grain of salt:** Opinion; the 95% is a figure of speech, not data.

### DHH-23. Level users up; a short learning curve is fine

- **Rule:** Teach users a better way instead of only matching what they already know, if the learning pays back; keep a gentle on-ramp.
- **Use when:** Deciding between familiar defaults and a better but unfamiliar workflow.
- **Quote:** "It's okay that it takes five minutes to learn a new computer." (H2W3DvVAXaw, *#341 Confronting The Creator Of Omarchy | DHH*)
- **Quote:** "Our default remains tiling, you should learn the hotkeys, but the onramp is now much less steep." (https://x.com/dhh/status/2127350549762941277, *X post, 2026-11-30*)
- **Sources:** 3 of 151
- **Dated:** 2026-11-30
- **Grain of salt:** Opinion (credits Kathy Sierra). Works for pros and enthusiasts; tension with DHH-22 for a general audience.

### DHH-24. Fix it in the product, ship the manual, productize the proof

- **Rule:** If users need a wiki workaround, fix the software; ship a real manual; a proof of concept only matters once productized.
- **Use when:** Docs or FAQs are papering over bugs; a demo is being mistaken for a product.
- **Quote:** "If you have to write down a workaround, in my opinion, you should put in the work to just fix the bug." (sNJYFuUOXOQ, *DHH: Linux Can Finally Beat the Mac, and Apple Can't Stop It*)
- **Quote:** "Proofs of concept must be followed by productization to have any impact on the world at large." (https://x.com/dhh/status/2122078463985123641, *X post, 2026-11-15*)
- **Sources:** 3 of 151
- **Dated:** 2026-11-15
- **Grain of salt:** Opinion. Agents make "just fix it" cheaper than it used to be.

### DHH-25. The last 2% is the job

- **Rule:** Craft lives in the final polish; do not ship until it really works, and treat every imperfection as something to prompt away.
- **Use when:** A feature is "basically done" but rough.
- **Quote:** "I am not going to ship anything unless it is goddamn delicious and awesome and works." (MWvH7BRgwL8, *DHH Omarchy Quattro Announcement | TheStandup*)
- **Quote:** "I now see any problem, any problem at all, any piece of software that is not perfect as an opportunity to go prompt until it's perfect." (TtOoLanFzGw, *Why AI Has DHH Working 16-Hour Days*)
- **Sources:** 3 of 151
- **Dated:** 2026-11-20
- **Grain of salt:** His temperament, by his own account ("16-hour days"); contradicts his own *It Doesn't Have to Be Crazy at Work* calm-company stance. Perfectionism has a cost he does not count.

### DHH-26. AI features must be wanted, not bolted on

- **Rule:** Ship AI people want to use; a forced, useless AI button (the Copilot key) breeds backlash.
- **Use when:** Adding an AI feature to an existing product.
- **Quote:** "Something you can install on your computer that uses agents in an exciting way that you actually want to use, not like co-pilot, something you want to disable." (erRVsllMnxY, *DHH: Building Omarchy, an Agentic Linux Desktop | GOSIM Shenzhen 2026*)
- **Quote:** "Windows Copilot was so terrible it might very well have seeded the AI opposition we now see among normies." (https://x.com/dhh/status/2115221759662137458, *X post, 2026-10-27*)
- **Sources:** 3 of 151
- **Dated:** 2026-10-28
- **Grain of salt:** Opinion about a competitor's product; causal claim about backlash is speculation.


## Infrastructure, platforms and ownership


### DHH-27. Own steady-state infrastructure; rent only for spikes

- **Rule:** For load you will need for years, owning servers beats renting cloud; the cloud's real edge is instant burst capacity.
- **Use when:** A cloud bill is large and stable; deciding build vs rent for compute.
- **Quote:** "Of course it's cheaper to own things if you need those things for years rather than it is to rent it." (vagyIcmIGOQ, *DHH: Future of Programming, AI, Ruby on Rails, Productivity & Parenting | Lex Fridman Podcast #474*)
- **Quote:** "It's not easier to use AWS than it is to run your own machines, which we learned when we pulled out of the cloud and didn't hire a single extra person." (vagyIcmIGOQ, *DHH: Future of Programming, AI, Ruby on Rails, Productivity & Parenting | Lex Fridman Podcast #474*)
- **Quote:** "If you need a thousand computers online in the next 15 minutes, nothing beats the cloud." (vagyIcmIGOQ, *DHH: Future of Programming, AI, Ruby on Rails, Productivity & Parenting | Lex Fridman Podcast #474*)
- **Sources:** 3 of 151
- **Dated:** 2026-07-26
- **Grain of salt:** Self-reported: the "half to two thirds" spend cut, the $3.2-3.4M peak AWS bill and "no extra hires" are his numbers, unaudited, from a company with veteran ops staff, steady load and a managed data-center partner. Does not transfer to a team without ops skills, spiky load, or compliance needs met by a cloud's certifications (for a HIPAA shop, the BAA-covered cloud may be the cheaper path). Main source is 2025-07; the 2026-07 support is one line ("I do get to choose how much money we spend on servers.", 76rR68ktQvo).

### DHH-28. Keep the customer relationship; avoid permission gates

- **Rule:** Do not let a platform own your billing or decide whether customers may install your software.
- **Use when:** Choosing distribution through an app store or marketplace; a platform raises its cut or blocks AI competitors.
- **Quote:** "The 30% toll gets all the attention, and it is ludicrously egregious, but to us, it's just as much about retaining that direct customer relationship, so we can help folks with refunds, so they don't tie their billing for a multi-platform email system to a single manufacturer." (2025-05-20-hey-is-finally-for-sale-on-the-iphone, *HEY is finally for sale on the iPhone!*)
- **Quote:** "Anything-to-guard-the-30%-cut tactics now extends to defending against AI competition." (https://x.com/dhh/status/2124036959223808320, *X post, 2026-11-21*)
- **Sources:** 3 of 151
- **Dated:** 2026-11-21
- **Grain of salt:** Opinion shaped by his public fight with Apple over HEY. Real risk for consumer apps; less relevant to enterprise software sold direct.

### DHH-29. Keep a local, open-weight hedge

- **Rule:** Keep open-weight models and hardware to run them, so a vendor cannot cut off your inference; local models are now useful for real work.
- **Use when:** Planning AI vendor dependency, continuity, or a sovereignty requirement.
- **Quote:** "If I have my own GPUs, then no one can tell me what to do." (OSjmLh0cyVo, *DHH - Omarchy the Agent OS*)
- **Quote:** "You might want to make sure you have a few open-weight models backed up and some basic gear to run them." (https://x.com/dhh/status/2120951131497193504, *X post, 2026-11-12*)
- **Sources:** 9 of 151
- **Dated:** 2026-12-06
- **Grain of salt:** Opinion, partly fueled by a dispute with a vendor's refusals. Reverses his 2025-08 "best models means SaaS" view (see contradictions). His daily work still runs on frontier cloud models.

### DHH-30. Know what you run; warnings don't protect users

- **Rule:** Curate your software supply chain (lag upstream, drop unvetted package sources) and fix root causes, because users click through warning screens.
- **Use when:** Designing plugin or package policy, or a consent or warning dialog.
- **Quote:** "Know what you're running on your machine." (F7fe9pa8OeE, *Omarchy Quattro*)
- **Quote:** "i don't think knack screens or warning screens are terribly effective because i think we've trained users over the past several decades to ignore all of them" (sNJYFuUOXOQ, *DHH: Linux Can Finally Beat the Mac, and Apple Can't Stop It*)
- **Sources:** 3 of 151
- **Dated:** 2026-09-23
- **Grain of salt:** Opinion; warning fatigue is well documented in usability research (not re-checked today). Applies to consumer software more than to regulated consent flows, which you must show anyway.

### DHH-31. Agents are defenders too

- **Rule:** If attackers use agents to find exploits, arm your side with the best agents for vetting and hardening.
- **Use when:** Security review capacity is the bottleneck.
- **Quote:** "You know what? That also means these agents are incredible defenders." (MWvH7BRgwL8, *DHH Omarchy Quattro Announcement | TheStandup*)
- **Quote:** "All Linux problems are shallow before the eye of the agent." (https://x.com/dhh/status/2127651767244726332, *X post, 2026-12-01*)
- **Sources:** 3 of 151
- **Dated:** 2026-12-01
- **Grain of salt:** Opinion and slogan (a riff on Linus's Law). No numbers on what his agent vetting catches.

### DHH-32. Build for an agent-friendly platform

- **Rule:** Agents thrive where everything is a CLI, a config file or a script; closed, GUI-only platforms will lose agent users.
- **Use when:** Choosing a dev or agent host OS, or judging a platform vendor's agent policy.
- **Quote:** "Linux is the perfect fit for AI." (sNJYFuUOXOQ, *DHH: Linux Can Finally Beat the Mac, and Apple Can't Stop It*)
- **Quote:** "Apple is positioned to become the AOL of agents." (https://x.com/dhh/status/2122616441534914927, *X post, 2026-11-17*)
- **Sources:** 5 of 151
- **Dated:** 2026-11-21
- **Grain of salt:** Strongest conflict of interest in the book: he ships Omarchy. He himself gives Linux passing macOS within 12 months less than even odds (TtOoLanFzGw).


## Teams and organization


### DHH-33. Small teams; now often a team of one

- **Rule:** Stay small on purpose; with agents, slice work so one person owns each component.
- **Use when:** Staffing a project or planning headcount growth.
- **Quote:** "Small is not a stepping stone." (vagyIcmIGOQ, *DHH: Future of Programming, AI, Ruby on Rails, Productivity & Parenting | Lex Fridman Podcast #474*)
- **Quote:** "Now the correct team size for most things, I believe, is one." (OSjmLh0cyVo, *DHH - Omarchy the Agent OS*)
- **Sources:** 2 of 151
- **Dated:** 2026-09-18
- **Grain of salt:** Opinion and 37signals anecdote (teams of three before agents). Survivorship: a profitable niche company, not a test of small teams in general.

### DHH-34. Communication, not code, is the bottleneck

- **Rule:** In human teams the constraint is bandwidth and coordination, not implementation; managers are a necessary evil when autonomy breaks down.
- **Use when:** Agents sped up coding but shipping did not speed up; adding process or managers.
- **Quote:** "As soon as you're having human teams work together on something, the bottleneck is rarely implementation." (NYFGCESmikA, *DHH: Future of Programming, AI, Agentic Engineering, Vibe Coding & Linux | Lex Fridman Podcast #501*)
- **Quote:** "Engineering management is a necessary evil when that breaks down." (vagyIcmIGOQ, *DHH: Future of Programming, AI, Ruby on Rails, Productivity & Parenting | Lex Fridman Podcast #474*)
- **Sources:** 2 of 151
- **Dated:** 2026-08-26
- **Grain of salt:** Opinion; consistent with Brooks's law. His anti-manager stance comes from a company that tried and dropped managers.

### DHH-35. Judging output is the scarce skill

- **Rule:** Hire by evaluating real work; the people who gain most from agents are seniors who can tell whether output is fit to ship.
- **Use when:** Hiring, or deciding who should lead agent adoption.
- **Quote:** "The capacity to evaluate a work product is a superpower when it comes to hiring." (vagyIcmIGOQ, *DHH: Future of Programming, AI, Ruby on Rails, Productivity & Parenting | Lex Fridman Podcast #474*)
- **Quote:** "The people who are able to validate whether what the agent produces is suitable to be deployed to millions of people." (JiWgKRgdgpI, *DHH's new way of writing code*)
- **Sources:** 2 of 151
- **Dated:** 2026-04-08
- **Grain of salt:** Anecdote from 37signals. Fits the wider pattern that experts get more from AI on complex work; not re-checked today.

### DHH-36. AI adoption is strategy, not a preference

- **Rule:** Treat AI adoption as company strategy; refusing it is grounds for dismissal, and a stuck org may need shock therapy.
- **Use when:** Writing an AI policy or handling resistance to it.
- **Quote:** "Of course you should get fired if you refuse to comply with company strategy." (https://x.com/dhh/status/2116441522870636979, *X post, 2026-10-31*)
- **Quote:** "If you're stuck with an org that's refusing to adapt to reality, I have complete sympathy for some shock therapy." (https://x.com/dhh/status/2116126370946568293, *X post, 2026-10-30*)
- **Sources:** 3 of 151
- **Dated:** 2026-10-31
- **Grain of salt:** Opinion from an owner, not an employee. Hard-line; in an employee role, his softer "it is a professional obligation of every programmer to take this revolution seriously" (1JYTtAODjN8) is the usable version.

### DHH-37. Keep people who can say no at the top

- **Rule:** Products decay when no one senior can say no; leaders who understand the craft make better products than MBAs, and bad leaders reshape the org.
- **Use when:** Judging a product's leadership or a quality slide.
- **Quote:** "This is why companies led by founders tend to have much better products." (2025-09-14-apple-has-no-one-left-who-can-say-no, *Apple has no one left who can say no*)
- **Quote:** "If you leave the bozos in charge for too long, the entire organization will be shaped in their image." (2025-09-14-apple-has-no-one-left-who-can-say-no, *Apple has no one left who can say no*)
- **Quote:** "And nearly all the major companies I visited were led by engineers, not MBAs." (2026-10-24-seven-years-from-china, *Seven years from China*)
- **Sources:** 3 of 151
- **Dated:** 2026-10-24
- **Grain of salt:** Opinion and travel anecdote; he is a founder praising founders.

### DHH-38. Critical bugs are a code red; reverse mistakes fast

- **Rule:** Bugs that strand users get all hands; when you ship a mistake, reverse it quickly instead of defending it.
- **Use when:** Prioritizing a severe bug, or after a bad product change.
- **Quote:** "But when we talk the type that has the criticality of making someone miss a flight or lose the gauge cluster on the road at night, you need to treat that like a CODE RED, and get all hands on deck to deal with it." (2025-09-14-apple-has-no-one-left-who-can-say-no, *Apple has no one left who can say no*)
- **Quote:** "You could argue that they should have learned from Apple's mistakes to avoid their own, but the next best thing is surely a quick reversal." (2026-07-14-dell-is-on-a-roll-with-the-xps, *Dell is on a roll with the XPS*)
- **Sources:** 2 of 151
- **Dated:** 2026-07-14
- **Grain of salt:** Opinion about other companies' products. Uncontroversial.

### DHH-39. Maintainers may say "no, thank you"

- **Rule:** An open-source project owes no contributor a merge, least of all agent-written ones; follow your own roadmap.
- **Use when:** Running an open-source project flooded with AI PRs.
- **Quote:** "You can simply say no, or even better, you can say no, thank you." (NYFGCESmikA, *DHH: Future of Programming, AI, Agentic Engineering, Vibe Coding & Linux | Lex Fridman Podcast #501*)
- **Sources:** 1 of 151
- **Dated:** 2026-08-26
- **Grain of salt:** Opinion, single source. Useful for anyone open-sourcing a project.


## Business and money


### DHH-40. Profit over valuation; out-teach instead of outspend

- **Rule:** Fund growth from profit rather than VC, and compete with bigger rivals by sharing better insights rather than outspending them.
- **Use when:** Considering outside money, or marketing against a larger competitor.
- **Quote:** "This was one of the reasons why I was always so skeptical about venture capital when it came to software." (76rR68ktQvo, *DHH: How to Build a Profitable Company Without Losing Control*)
- **Quote:** "We could have better insights and we could share them." (76rR68ktQvo, *DHH: How to Build a Profitable Company Without Losing Control*)
- **Sources:** 2 of 151
- **Dated:** 2026-11-08
- **Grain of salt:** Survivorship: 37signals is one of few bootstrapped successes, founded 1999 with early Rails fame as free marketing. Out-teaching works for him because he already has the audience.

### DHH-41. Source code is no moat; expect a software bloom

- **Rule:** Agents collapse the cost of writing software, so code itself protects nothing and far more software will be built.
- **Use when:** Assessing defensibility, build vs buy, or SaaS pricing power.
- **Quote:** "So anyone who still thinks that there is moat in source code, even millions of lines of it, or that that is going to protect their ecosystem, are delusional." (TtOoLanFzGw, *Why AI Has DHH Working 16-Hour Days*)
- **Quote:** "We're about to see an absolute bloom in software development as the price of development plummets and everyone realizes how much automation we still have left to do in this world." (2026-10-06-over-my-dead-pencil, *Over my dead pencil*)
- **Sources:** 3 of 151
- **Dated:** 2026-11-20
- **Grain of salt:** Opinion and forecast; note this also undercuts 37signals' own SaaS moat, which makes it a costly statement for him and a bit more credible.

### DHH-42. Price agent labor against salaries

- **Rule:** Compare a flat-rate AI subscription with the programmer-months it replaces before calling it expensive.
- **Use when:** Justifying AI seat or subscription spend.
- **Quote:** "Until recently, $1m would have paid for 4–5 programmers for a year. Neon is now unquestionably getting more done in a month." (https://x.com/dhh/status/2129494369015153107, *X post, 2026-12-06*)
- **Quote:** "Never before has $200 gone so far." (https://x.com/dhh/status/2129507404060746122, *X post, 2026-12-06*)
- **Sources:** 3 of 151
- **Dated:** 2026-12-06
- **Grain of salt:** Self-reported, one week of use, "casually estimate[d]". He notes the generous limits may not last. Hyperbole; do not quote the $1M figure as evidence.

### DHH-43. Idea people and designers can now build

- **Rule:** AI puts the person with the idea at the center; let designers and PMs test their ideas in working code.
- **Use when:** Deciding who may ship code, or rethinking product roles.
- **Quote:** "The Idea Guy suddenly has an avenue to push their dreams that doesn't rely on raising big money or being a master programmer." (https://x.com/dhh/status/2124042166506787113, *X post, 2026-11-21*)
- **Quote:** "Incredible that we're giving someone who is tasked with finding out how something should work the power to test those hypotheses, to validate their intuition all on their own." (1JYTtAODjN8, *DHH: Basecamp 5, Vibe Coding, and the Future of Rails*)
- **Sources:** 2 of 151
- **Dated:** 2026-11-21
- **Grain of salt:** Opinion plus anecdote; the same Basecamp 5 designer code is where agents would "cut holes in the architecture" (OSjmLh0cyVo, DHH-06). Pair with review.


## Career and mindset


### DHH-44. Peak programmer: be a complete person with people skills

- **Rule:** Pure coding skill is losing value; combine your craft with communication, distribution and basic people skills.
- **Use when:** Career planning, or coaching an engineer who leans on rare skills.
- **Quote:** "I do actually think, if I was going to bet, we've seen peak programmer." (JiWgKRgdgpI, *DHH's new way of writing code*)
- **Quote:** "Best learn some basic people skills." (https://x.com/dhh/status/2117241303704432901, *X post, 2026-11-02*)
- **Sources:** 3 of 151
- **Dated:** 2026-11-02
- **Grain of salt:** Forecast and opinion. Conflicts with his 2025 "you learn with your fingers" (see contradictions).

### DHH-45. Optimism is a strategy; ignore the critics

- **Rule:** Doom wastes the opportunity; turn the negative energy good ideas attract into momentum, and invent the future rather than wait for it.
- **Use when:** A team is stalled by criticism or AI anxiety.
- **Quote:** "You must learn to reverse the polarity of the negative energy your best ideas will inevitably generate and turn it into positive, forward momentum." (https://x.com/dhh/status/2113534951597408735, *X post, 2026-10-23*)
- **Quote:** "You have to invent the future. It doesn't just happen." (https://x.com/dhh/status/2112171767431360887, *X post, 2026-10-19*)
- **Sources:** 4 of 151
- **Dated:** 2026-11-10
- **Grain of salt:** Motivational opinion, unfalsifiable. "It's amazing how much progress you can make when you stop caring about what weenies think of your actions." (https://x.com/dhh/status/2120257909955158382, 2026-11-10) can also excuse ignoring valid criticism.


## Where he contradicts himself

- **Hand-coding.** "I don't let it drive my code." and "But I have to do the typing myself because you learn with your fingers." (vagyIcmIGOQ, 2025-07-12) vs "we're done writing code by hand." (vDjW_dRyKXY, 2026-09-24) and "I've not written a single line of code." (TtOoLanFzGw, 2026-11-20). He names the turn as Opus 4.5, November 2025. Use the 2026 view (DHH-01); the learning-by-typing worry is unanswered, not refuted.
- **Vibe coding.** "Yet pure vibe coding remains an aspirational dream for professional work for me, for now." and "I'm nowhere close to the claims of having agents write 90%+ of the code, as I see some boast about online." (2026-01-07-promoting-ai-agents, 2026-01-07) vs "I have not written a line of serious production code for about four months." (sNJYFuUOXOQ, 2026-09-23). Use the newer view.
- **Local vs SaaS models.** "I want the best models running at full speed, and right now that means SaaS." (2025-08-07-the-framework-desktop-is-a-beast, 2025-08-07) vs "These are legitimately useful, powerful models." (https://x.com/dhh/status/2129483276490281021, 2026-12-06). Use the newer view (DHH-29), noting frontier work still runs in the cloud.
- **"Nerfing".** "I'm starting to think \"nerfing\" is the evil spirits of the AI world." (https://x.com/dhh/status/2120527054684999793, 2026-11-11) vs "DID THEY ACTUALLY NERF OPUS 5.5??" (https://x.com/dhh/status/2127133986421981644, 2026-11-29). Eighteen days apart; treat his model impressions as anecdote (DHH-14).
- **Reviewing agent code.** "I'm not going to merge their stuff if it's sloppy." (JiWgKRgdgpI, 2026-04-08) vs "The real AI psychosis is thinking \"this is just another tool\" or \"it's just a stochastic parrot\" and \"humans still need to review every line\"." (https://x.com/dhh/status/2116109588554498081, 2026-10-30). Same month as the X post, his talk keeps human review for billing and data (ayVzHr75gls, 2026-10-30). Reconciled in DHH-07: review by criticality.
- **Tests.** "I've never heard of a single bug we pushed to production in Hay that this shit would have caught." (gcwzWzC7gUA, 2025-09-04) vs "Agentic, exploratory testing is so obviously the future." (https://x.com/dhh/status/2117655933287555283, 2026-11-03). Different test types, but the 2026 stance is pro-testing (DHH-05, DHH-13); DHH-18 is marked older view.
- **DRY.** Rails was built on Don't Repeat Yourself; now "DRY is a human pattern." (https://x.com/dhh/status/2128158222552809729, 2026-12-02). Use DHH-16 for agent-written code only.
- **Calm vs grind.** "They should be working when you're not working." (_CuibYl_Fh0, 2026-08-25) vs "This is why I'm working 16-hour days right now." (TtOoLanFzGw, 2026-11-20). Aspiration vs current practice.
- **Easy vs learnable.** "That you're basically alienating 95% of people who might have gone on the journey had you just made it a little easier to get going." (zikJTpJgzzo, 2025-07-01) vs "And it's okay if it takes a couple of days to learn your computer." (_CuibYl_Fh0, 2026-08-25). Reconciled by his 2026-11-30 floating-mode on-ramp (DHH-22, DHH-23).

**Recency:** DHH-18 is the only rule backed solely by sources before 2026-06, marked "(older view)". DHH-27 and DHH-35 rest mainly on the 2025-07 Lex Fridman episode but each has one 2026 source. Where 2025 and 2026 views conflict, the 2026 view is used.


## Off-topic, filtered

Off-topic, filtered: politics, immigration and national commentary (about 15 blog posts and a few X posts), plus parenting, health and personal life (about 5 posts: cars, gaming, kids, a house fire).
