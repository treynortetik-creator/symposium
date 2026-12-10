# Pocock rulebook

Built 2026-11-28 from 668 extracted items across 104 Matt Pocock sources: 61 transcripts (47 YouTube videos, 9 podcasts, 5 conference talks) and 43 saved articles and X posts (Haiku extraction, Opus spot-check and merge). Spot-check: 46/58 pass (56/58 on meaning; the misses are guest attribution). Source list: SOURCES.tsv. His skills repo: mattpocock/skills (commit bbadaa6, v1.3.2).

Rules distilled from public content. Not affiliated with or endorsed by Matt Pocock. Every rule cites its source.

**Reading it.** "Sources" = how many of the 104 sources carried a Pocock-voiced item mapped to the rule (guest and host lines are not counted). It is a lower bound and measures how often he says it, not whether it works. Every quote is an exact substring of its source: transcripts are Whisper/Parakeet audio, lowercase in places and with misheard words ("clawed code" and "claw.md" = Claude Code and CLAUDE.md, "spectrum development" = spec-driven development, "LM" = LLM), and the quotes keep them as written. Evidence across the corpus: 422 items opinion, 124 anecdote, 103 demo, 18 "data" (mostly papers or posts he quotes), 1 self-reported number.

**The incentive, plainly.** He is a TypeScript educator (Total TypeScript) who now sells AI Hero: paid cohorts and workshops ("Claude Code for Real Engineers", "AI Coding For Real Engineers"), with free skills and articles as the funnel. AI Hero is named in 31 of the 61 transcripts, and a course, cohort or workshop in 29. Several of the advice moments sit right next to a plug (a "40% off" cohort ad before the grill-me reading in EJyuu6zlQCg; a skills plug after the AFK claim in lNOQaakmyDU). The skills themselves are MIT-licensed and free, which cuts the other way: the method is inspectable.

**Who he is talking to.** Professional engineers on one repo with a ticket tracker, who read code, design module interfaces and can agree test seams. Rules that assume a human engineer in the loop say so; in an agent-heavy setup, read "you, the programmer" as "the lead or reviewer agent", and keep product decisions with a human.

**Guests are not Pocock.** Six sources are guest-led (Uncle Bob, Anders Hejlsberg, Dex Horthy, Lauren Tan, Armin Ronacher and Mario Zechner). Their lines are quoted here only when named.

---

## Planning and grilling

### P1. Grill to a shared understanding before any code
- **Rule:** Before building anything non-trivial, have the agent interview you relentlessly, branch by branch, until you both hold the same picture. The goal is a shared understanding, not a plan document. Nothing is built until you confirm it.
- **Use when:** A fuzzy idea, a brain dump, or any feature that will take more than one sitting.
- **Quote:** "Interview me relentlessly about every aspect of this plan until we reach a shared understanding." (EJyuu6zlQCg, *5 Claude Code skills I use every single day*)
- **Quote:** "i needed to reach a shared understanding i didn't need an asset i didn't need a plan i needed to be on the same wavelength as the AI, as my agent" (-QFHIoCo-Ko, *Full Walkthrough: Workflow for AI Coding (AI Engineer Europe 2026)*)
- **Sources:** 13 of 104 (13 items)
- **Grain of salt:** Opinion and demo, his signature idea (borrowed, by his own account, from a Claude Code team member's thread on interviewing; d_BuVJgadxs). Sound as a default. The cost is time and attention: a host reports 35 questions on "a pretty simple api endpoint" (4DhcSPkEbwI). Works best when the person being grilled can answer technical questions; for a non-engineer, the agent must fetch the facts (P2) or the grill turns into a quiz.

### P2. Facts are the agent's job; decisions are yours
- **Rule:** Anything the codebase or tools can answer, the agent looks up itself (sub-agents for wide searches). Only decisions go to the human, numbered, each with a recommended answer worded so "yes" accepts it.
- **Use when:** Any interview, setup or planning session where the human is being asked things.
- **Quote:** "Questions the codebase can answer get answered by reading the codebase, not asked of you." (aihero-dev-grill-with-docs, *grill-with-docs: Align Before You Build*)
- **Quote:** "And so I've decided to make a distinction between facts, so facts that are things you find yourself by exploring the code base, and decisions." (A8mokin_YOs, *New Skills! v1.1 brings /wayfinder, /research, /implement, /to-spec, /to-tickets*)
- **Sources:** 8 of 104 (10 items)
- **Grain of salt:** Opinion, fixed after user reports that the skill "would just grill itself" (A8mokin_YOs). Risk: a recommended answer anchors a tired human into "yes" (he warns about this himself, P5).

### P3. Give the agent the why, not only the what
- **Rule:** Open with the problem and the reason for it, not a prescribed solution, so the agent can propose alternatives.
- **Use when:** Writing a brief, starting a grill, handing a task to any agent.
- **Quote:** "If I give the agent the why, it feels a lot more empowered to produce a solution itself, or to have a discussion about the solution." (aihero-dev-watch-me-ship-a-21-000-line-feature-with-mattpocock-skills, *Watch me ship a 21,000-line feature with mattpocock/skills*)
- **Quote:** "It's always really important when you enter these sessions that you explain the why to the LLM, because sure, if the LLM has the what, then it understands what you want to build, but if it doesn't know the why, then it can't suggest alternatives." (hX7yG1KVYhI, *Building a REAL feature with Claude Code: every step explained*)
- **Sources:** 5 of 104 (5 items)
- **Grain of salt:** Opinion; standard delegation advice ("commander's intent"). Low risk. Pulls against S4 (no decision space): the why belongs in the grill, not in the implementer's brief.

### P4. Don't let the agent rush to an asset
- **Rule:** Plan mode and similar "make a plan" flows ask a couple of questions and hurry to a large plan nobody reads. Keep the conversation going until alignment; hide later steps so the agent does the legwork on the current one.
- **Use when:** An agent produces a long plan after two questions; choosing between plan mode and a grilling skill.
- **Quote:** "It doesn't ask enough clarifying questions, it jumps to conclusions, and it rushes to create an asset — a too-large plan that most folks don't read." (aihero-dev-plan-mode-introduction, *An Introduction To Plan Mode*)
- **Quote:** "it's rushing towards creating an asset it's like a premature completion" (d_BuVJgadxs, *Agent Skills - with Matt Pocock (Unhandled Exception)*)
- **Sources:** 5 of 104 (6 items)
- **Grain of salt:** His own reversal: in January 2026 he was the plan-mode evangelist ("I was an AI skeptic. Then I tried plan mode", WNx-s-RxVxk). See contradictions. The "hide the future steps" trick (UNzCG3lw6O0) is an anecdote with no measurement.

### P5. Size the planning to the change, and lead it
- **Rule:** Small enough to fix after the fact: just build it. Fits in one session: grill-me. Spans many sessions and the route is foggy: wayfinder. Scope the grill small enough to finish inside the smart zone, and steer it actively; passive answering lets it ask hundreds of low-value questions.
- **Use when:** Deciding whether a request needs a grill at all.
- **Quote:** "Is it a small enough thing that I can align afterwards? Then don't use grill me." (4DhcSPkEbwI, *AI Skills with Matt Pocock (The Pragmatic Engineer)*)
- **Quote:** "And so, if you're being too passive, then it's very easy for the agent to just do stupid things with the interview, like ask you 540 questions, explode the scope, ask questions about stuff that are way too low fidelity." (UzMNBN6xLLA, *9 Things People Get Wrong With My /grill-* skills*)
- **Sources:** 13 of 104 (14 items)
- **Grain of salt:** Opinion, consistent across a year. Mirrors the old "trivial: build it; team-scope: write a PRD" rule a host points out (4DhcSPkEbwI). He also warns against the opposite failure, "people over-review their plans" (K-mA3MZ_EzU).

### P6. Prototype what talking can't settle
- **Rule:** Some questions are high-fidelity: how it should look, feel or behave. Answer them with throwaway code (several UI variants, or a tiny state-machine demo), then come back to the grill with a one-line answer.
- **Use when:** A grill stalls on taste, UI, or a state machine that is hard to reason about on paper.
- **Quote:** "A prototype is throwaway code that answers a question." (n0VhIVtviC0, *Don't waste time on specs: /prototype instead*)
- **Quote:** "You probably just weren't having discussions at a high enough fidelity, and you probably should have been prototyping." (n0VhIVtviC0, *Don't waste time on specs: /prototype instead*)
- **Sources:** 13 of 104 (19 items)
- **Grain of salt:** Opinion and demo; one of his most repeated ideas. Cheap now that prototypes cost minutes. Needs a human with taste to look at it (V3); this one transfers well.

## Specs and tickets

### S1. The spec is the destination; tickets are the journey; then delete the spec
- **Rule:** Turn the grilled conversation into a spec (where you end up), then split it into tickets (how you get there), one agent session each. The spec is a scheduling artifact: once its change is in the code, close it and let it go, or it rots and misleads later agents.
- **Use when:** Any change bigger than one session.
- **Quote:** "The spec describes your destination. But what you really need is the journey to get there." (aihero-dev-5-agent-skills-i-use-every-day, *5 Agent Skills I Use Every Day*)
- **Quote:** "The way I think about specs is they are temporary artifacts that are supposed to be discarded, that are essentially just useful for scheduling work over multiple agent sessions." (d_BuVJgadxs, *Agent Skills - with Matt Pocock (Unhandled Exception)*)
- **Sources:** 11 of 104 (13 items)
- **Grain of salt:** Opinion. The host of d_BuVJgadxs argued the opposite: up-to-date specs save tokens because the agent need not re-infer a feature spread across the codebase. Unresolved; his answer is ADRs and a glossary (C4) for what must persist.

### S2. Tickets are tracer bullets: thin vertical slices
- **Rule:** Each ticket is a narrow path through every layer that can be demoed or tested, riskiest integration first; never a horizontal layer. Agents default to building whole layers at once, so say "tracer bullet" or "vertical slice" explicitly.
- **Use when:** Breaking down any spec; reviewing a builder's plan.
- **Quote:** "Each ticket is a thin vertical slice cutting through all integration layers, not a horizontal slice of one layer." (aihero-dev-5-agent-skills-i-use-every-day, *5 Agent Skills I Use Every Day*)
- **Quote:** "The AI is building too much in the dark, without feedback loops to validate assumptions early." (aihero-dev-tracer-bullets, *Tracer Bullets: Keeping AI Slop Under Control*)
- **Sources:** 7 of 104 (10 items)
- **Grain of salt:** Borrowed from *The Pragmatic Programmer* (Hunt and Thomas, 1999), as he says. Sound and old. Dex Horthy makes the same point in NKu3T9FUjmU.

### S3. Tickets form a graph with blocking edges
- **Rule:** Record which ticket blocks which. Then independent tickets run in parallel and the agent (or a script) works the unblocked frontier; a session claims a ticket before starting so two never take the same one.
- **Use when:** More than one agent or machine will work a spec.
- **Quote:** "So this says the tickets are not a list of steps, they're a task graph with blocking relationships between them." (BsJGo1wFTvQ, *New Skills! v1.3 brings /pr, /implement-spec, and /retro*)
- **Quote:** "a Kanban board is just a list of tickets that have blocking relationships between them." (Ah9p7v7nJWg, *The 7 phases of AI-driven development*)
- **Sources:** 5 of 104 (5 items)
- **Grain of salt:** Opinion; standard project scheduling. His examples are one developer with GitHub issues; parallel agents on several machines need the claim step to be atomic (races).

### S4. Leave the implementer no decision space
- **Rule:** Settle the design before implementation, so the implementing agent has nothing left to decide wrongly. Its brief names types, signatures, behaviour and testing decisions, not file paths or line numbers (those drift).
- **Use when:** Writing a builder brief or a ticket.
- **Quote:** "By implementation, I'm trying to give the agent no decision space." (aihero-dev-watch-me-ship-a-21-000-line-feature-with-mattpocock-skills, *Watch me ship a 21,000-line feature with mattpocock/skills*)
- **Quote:** "So a brief names types, signatures and behavioural contracts, and never file paths or line numbers." (aihero-dev-burn-through-your-backlog-with-my-triage-skill, *triage: Turn Backlog Mess Into Agent-Ready Work*)
- **Sources:** 8 of 104 (8 items)
- **Grain of salt:** Opinion, and in tension with his own anti-waterfall line (S1, A1: "specs to code is never gonna work"). Briefs that sit for weeks drift; briefs dispatched the same hour can name paths safely.

## Skills

### K1. Small skills; delete the no-ops
- **Rule:** Every word in a skill costs tokens on every use. Delete anything that would not change the agent's behaviour if removed (the deletion test). The default fix for agent-facing text is to delete, not explain.
- **Use when:** Writing or auditing any skill, brief, CLAUDE.md or AGENTS.md.
- **Quote:** "So things inside the skill that appear to do something, but don't actually influence the agent's behavior inside the context of the skill." (UNzCG3lw6O0, *Building Great Agent Skills: The Missing Manual (AI Engineer World's Fair 2026)*)
- **Quote:** "Its default fix is to delete, not to explain." (aihero-dev-skills-writing-for-agents, *The /writing-for-agents Skill*)
- **Sources:** 5 of 104 (9 items)
- **Grain of salt:** Opinion, with a real result on his own repo (v1 cut skill-description tokens 63%, aihero-dev-skills-skills-changelog-v1-announcement, self-reported). He adds that "Duplication is the most reliable sign a document was never tested."

### K2. User-invoked by default
- **Rule:** Decide per skill whether the user or the model invokes it. Each model-invoked skill adds a description to every request (context load). Prefer procedures the human calls, so the human stays in control.
- **Use when:** Adding any skill; a skill list that keeps growing.
- **Quote:** "But every time you add a model-invoked skill into your agent's environment, it increases what I'm going to call the context load on that agent." (UNzCG3lw6O0, *Building Great Agent Skills: The Missing Manual (AI Engineer World's Fair 2026)*)
- **Quote:** "I tend to prefer my skills as procedures." (nQwJVHCtDDY, *Matt Pocock's Agentic Engineering Workflow - David Ondrej*)
- **Sources:** 3 of 104 (5 items)
- **Grain of salt:** Opinion tuned for a human driving each session. In an AFK fleet nobody is there to type the command, so some skills must be model-invoked; the cost argument still holds.

### K3. Leading words steer the agent
- **Rule:** A compact, well-known term ("vertical slice", "tracer bullet", "error boundary", a Fowler smell name) gets repeated in the agent's own reasoning and pulls behaviour with it. If an instruction is ignored, sharpen the word instead of adding prose.
- **Use when:** An agent keeps missing an instruction; writing a skill.
- **Quote:** "If you use a word like error boundary in your prompt, in your code base, then the agent will use that inside its own thinking traces." (Jijr_peax0g, *Why Software Fundamentals Still Matter - Matt Pocock (GitNation Tech Leadership)*)
- **Quote:** "So, often, if the agent isn't doing what you want, you need to make your leading words more consistent, more powerful, and look for others because you know, English is a pretty wide API in terms of different functions you can call, different things you can experiment with." (UNzCG3lw6O0, *Building Great Agent Skills: The Missing Manual (AI Engineer World's Fair 2026)*)
- **Sources:** 5 of 104 (6 items)
- **Grain of salt:** Anecdote and demo, no eval. Plausible (the term is in the model's priors).

### K4. Progressive disclosure: point, don't load
- **Rule:** Load only what the task needs now, with pointers to the rest. Reference material used by one branch of a skill sits in its own file; rules that apply one session in ten live in a skill or file that loads when relevant. The wording of a pointer decides whether it gets followed.
- **Use when:** A skill or instructions file grows; a rule that applies only to one tool or language.
- **Quote:** "Anything that applies in one session out of ten costs context load in the other nine." (aihero-dev-skills-writing-for-agents, *The /writing-for-agents Skill*)
- **Quote:** "Hide branching reference material behind context pointers." (UNzCG3lw6O0, *Building Great Agent Skills: The Missing Manual (AI Engineer World's Fair 2026)*)
- **Sources:** 8 of 104 (9 items)
- **Grain of salt:** Opinion, now standard practice (Anthropic's own skill docs teach it). Risk: a pointer the agent never follows is a rule that does not exist; test it.

### K5. One habit per skill, chained, and called by the Skill tool
- **Rule:** A skill encodes one habit (grill, spec, review). Skills chain, each one's output the next one's input. When one skill needs another, it calls the Skill tool; naming it in prose does not reliably load it. Decide whether each skill keeps state on disk or none.
- **Use when:** Designing a skill set or a workflow out of skills.
- **Quote:** "A skill encodes one good habit (grilling a plan, writing a spec, reviewing a diff), so the agent runs it the same way every time." (aihero-dev-skills, *AI Skills for Real Engineers (docs hub)*)
- **Quote:** "A skill that names another skill in prose does not reliably load it." (aihero-dev-skills-changelog-v13-implement-spec-pr-retro-and-glossary-md, *v1.3: /implement-spec, /pr, /retro, and GLOSSARY.md*)
- **Sources:** 8 of 104 (10 items)
- **Grain of salt:** Opinion plus a bug report from his users (the Skill-tool line fixed the most-reported grill-with-docs problem). He tells users to fork and specialize his skills (x-com-mattpocockuk-status-2107376343537385946), so adopting them as-is is not what he recommends either.

## Context

### C1. Stay in the smart zone
- **Rule:** Quality drops as the context fills, long before the advertised limit, because attention spreads across more tokens. Treat roughly 100K-150K tokens as the edge whatever the window size, size tasks to finish inside it, and keep the context meter visible. Cut tools and MCP servers you don't use.
- **Use when:** Sizing tickets; a long session getting sloppy; choosing MCP servers.
- **Quote:** "The agent just produces worse work in the dumb zone, and I get better results in the smart zone." (aihero-dev-watch-me-ship-a-21-000-line-feature-with-mattpocock-skills, *Watch me ship a 21,000-line feature with mattpocock/skills*)
- **Quote:** "I would say around 100K is kind of my new marker for this" (-QFHIoCo-Ko, *Full Walkthrough: Workflow for AI Coding (AI Engineer Europe 2026)*)
- **Sources:** 17 of 104 (25 items), the most-repeated idea in the corpus
- **Grain of salt:** The framing is Dex Horthy's (HumanLayer), as Pocock credits (3jDj3rYv9zU). The direction is backed by research (Liu et al., "Lost in the Middle", 2023; Chroma's context-rot report). His number is a guess that moves between videos (see contradictions); measure your own.

### C2. Clear by default; compact only at a phase boundary; hand off by pointer
- **Rule:** Start each step from a clean context. Compact only right after the conversation has been turned into a document (then it is "almost free"); never clear a grilling session before writing its spec. For a side quest, write a disposable handoff that points to artifacts by path instead of copying them, and redacts secrets.
- **Use when:** Any session boundary: next ticket, review, side task, a full context.
- **Quote:** "So, compacting is useful when you want to preserve the vibes of a conversation, but clear should be your default when you just want to clear it, go back to a blank slate, and keep going from there." (-uW5-TaVXu4, *Most devs don’t understand how context windows work*)
- **Quote:** "Auto compact is still a little dodgy, but compacting right after we've turned the conversation into a document is so safe it's almost free, and we're back down to our starting context." (aihero-dev-watch-me-ship-a-21-000-line-feature-with-mattpocock-skills, *Watch me ship a 21,000-line feature with mattpocock/skills*)
- **Sources:** 11 of 104 (17 items)
- **Grain of salt:** Opinion, and he has said both "I hate" compacting and "compact" (contradictions). The reconciled rule above is his latest (skills v1.3).

### C3. Keep the always-loaded file tiny; never run /init
- **Rule:** CLAUDE.md / AGENTS.md loads on every request, so it holds only what the agent cannot discover: a project sentence, odd commands, pointers. Never auto-generate it. Anything a hook or lint rule enforces does not also belong in it. The model can follow only a few hundred instructions at once.
- **Use when:** Editing any always-loaded instructions file; an agent ignoring rules.
- **Quote:** "anything you put into this global scope here will affect everything you do and cost you tokens every time you do anything." (9tmsq-Gvx6g, *Never Run claude /init*)
- **Quote:** "Never run it. If you find one that was auto-generated, delete it." (aihero-dev-never-run-claude-init, *Never Run Claude /init*)
- **Sources:** 8 of 104 (18 items)
- **Grain of salt:** Opinion, backed by a paper he reads aloud ("unnecessary requirements from context files make tasks harder", 9tmsq-Gvx6g; not re-checked). His instruction-budget figure varies 150 to 500 and the 150-200 version is quoted from HumanLayer (aihero-dev-a-complete-guide-to-agents-md). Direction sound, numbers soft.

### C4. Write the shared language down: a glossary and a few ADRs
- **Rule:** Agree one word per domain concept with the agent and keep it in a GLOSSARY.md, written the moment a term resolves; the names become the data model. Record a decision as an ADR only when it is hard to reverse, surprising without context, and a real trade-off (Chesterton's fence). Prefer these observable, editable files over opaque long-term agent memory.
- **Use when:** Terms drift (one thing has three names, or one name means three things); a decision keeps getting reopened.
- **Quote:** "And if you use a shared language, it just feels like the agent is in your brain." (mU8WKII1gpk, *How to Actually Code with AI (ft. Matt Pocock) - NetworkChuck*)
- **Quote:** "You only want to create an ADR when the decision is hard to reverse, because if it's just like, oh, we use this library instead of this library and they're kind of interchangeable, then you can always just swap later." (6BB6exR8Zd8, *I stopped using /grill-me for coding. Here’s what I use instead:*)
- **Sources:** 13 of 104 (23 items)
- **Grain of salt:** Borrowed from Domain-Driven Design (Evans, 2003, "ubiquitous language") and ADRs (Nygard, 2011), as he says. He admits "Not everyone agrees that this improves agent performance" (aihero-dev-grill-with-docs); the clearest gain may be human alignment and fewer tokens, not better code. Cheap to try.

### C5. Send the information first
- **Rule:** Models are far more reliable when the source is in the context than when they recall it. Load the primary source (the real file, the decision ticket, the docs), not a summary of it; tell the agent to load existing implementations and copy their pattern.
- **Use when:** An agent invents an API or helper; research; any claim about a library.
- **Quote:** "My experience with LLMs is that they're much, much more reliable when you send them the information first." (9VNG0h4pLh0, *Never Trust An LLM*)
- **Quote:** "An account of a primary source, one step removed — summaries, docs, compaction summaries. Cheap to load, lossy by construction." (aihero-dev-ai-coding-dictionary, *AI Coding Dictionary*)
- **Sources:** 5 of 104 (7 items)
- **Grain of salt:** Anecdote, consistent with retrieval research generally. Low risk.

## Review

### R1. The implementer never reviews its own work
- **Rule:** Review in a fresh sub-agent. The implementer is overloaded (explore, build, debug, fix checks) and rates code it just wrote as fine; a clean context reviews in the smart zone.
- **Use when:** Every change that gets a review.
- **Quote:** "Which is, you should not trust your implementer with your coding standards." (Jijr_peax0g, *Why Software Fundamentals Still Matter - Matt Pocock (GitNation Tech Leadership)*)
- **Quote:** "Doing these in sub-agents is really important because if you do it in the main agent, it means that the main agent already has written the code, and agents are often really bad at editing code or improving code they've just written because they've wrote it, so they just think, okay, that's fantastic, that's fine." (M6mYodf0dJM, *mattpocock/skills: A complete AI Coding workflow, end-to-end*)
- **Sources:** 6 of 104 (7 items)
- **Grain of salt:** Opinion; matches self-preference bias findings in LLM-as-judge research (general knowledge, not re-checked today).

### R2. Review on two axes: standards and spec
- **Rule:** Run two reviewer sub-agents in parallel: one checks the repo's written coding standards, one checks the work against the spec or brief it came from (missing, wrong, scope creep). Keep the findings separate. Standards live in their own file (CODING_STANDARDS.md), pushed to the reviewer, not loaded into AGENTS.md where they drown the implementer.
- **Use when:** Designing or briefing a reviewer.
- **Quote:** "The theory of the code review skill is that it reviews code on two axes." (A8mokin_YOs, *New Skills! v1.1 brings /wayfinder, /research, /implement, /to-spec, /to-tickets*)
- **Quote:** "This means that when you have coding standards, you don't put them in global scope, you don't put them in agents.md, because then they sort of drown out your implementer." (LlgiOCmFG_w, *Fixing the PR Bottleneck (AI Engineer Code 2025)*)
- **Sources:** 5 of 104 (6 items)
- **Grain of salt:** Opinion and his own skill design; no comparison against a single reviewer. The spec axis only works if a spec or a "done looks like" line exists to check against.

### R3. Build your own reviewer, and let it commit fixes
- **Rule:** Generic review bots don't know your app; write review rules from the mistakes you have seen your agents make. The reviewer fixes what it finds and commits, leaving comments only for real questions, so the human reads a cleaner artifact.
- **Use when:** Choosing a review tool; a reviewer that produces long comment lists.
- **Quote:** "So I would say don't outsource automated review. Build your own." (LlgiOCmFG_w, *Fixing the PR Bottleneck (AI Engineer Code 2025)*)
- **Quote:** "So it should actually change the things that it finds." (LlgiOCmFG_w, *Fixing the PR Bottleneck (AI Engineer Code 2025)*)
- **Sources:** 3 of 104 (4 items)
- **Grain of salt:** Opinion from one talk (2025) and repeated later. "Reviewer commits" removes the independent check it was meant to provide; it then needs its own review or a gate.

### R4. Review the system, not only the code
- **Rule:** There are three brakes: automated checks, automated review, human review. Human review's job is also to fix the system that made the code: every repeated comment moves upstream into a check or a standard; after a bad result, ask why it got there; run a sampled, human-in-the-loop retro (never an automated one). One named human owns each change.
- **Use when:** The same review finding keeps coming back; a growing pile of parked follow-ups.
- **Quote:** "Human review is not only about reviewing the code, it's also about reviewing the system that produces the code." (Jijr_peax0g, *Why Software Fundamentals Still Matter - Matt Pocock (GitNation Tech Leadership)*)
- **Quote:** "They merge into main and then no one is responsible for it." (d_BuVJgadxs, *Agent Skills - with Matt Pocock (Unhandled Exception)*)
- **Sources:** 11 of 104 (15 items)
- **Grain of salt:** Opinion; the same idea as Lauren Tan's "sampling instead of blocking" (MN9dGgmLyso, guest) and Toyota's fix-the-process. He warns that an automated retro chases false positives (BsJGo1wFTvQ).

### R5. Grade every change by its door
- **Rule:** The PR or landing note says whether the change is a two-way door (merge and revert any time) or a one-way door, its blast radius, and before/after evidence. Split a huge change into stacked two-way doors and land the one-way door last.
- **Use when:** Landing anything; deciding how much review it needs.
- **Quote:** "A two-way door is a PR you can merge and revert anytime." (aihero-dev-watch-me-ship-a-21-000-line-feature-with-mattpocock-skills, *Watch me ship a 21,000-line feature with mattpocock/skills*)
- **Quote:** "then it's a door we can't walk back through, right?" (mU8WKII1gpk, *How to Actually Code with AI (ft. Matt Pocock) - NetworkChuck*)
- **Sources:** 5 of 104 (5 items)
- **Grain of salt:** Borrowed from Bezos (Type 1 / Type 2 decisions); his PR template credits Dex Horthy's show-me format. Sound.

## Testing and feedback loops

### T1. Feedback loops are the ceiling
- **Rule:** How good your tests, types and checks are caps how good the agent can code; how fast feedback arrives caps how fast you can safely go. Bad output usually means weak feedback loops, not a weak prompt.
- **Use when:** Agent output is poor; deciding what to invest in.
- **Quote:** "And often what you'll find is that the quality of your feedback loops influences how good your AI can code, essentially. That is the ceiling." (-QFHIoCo-Ko, *Full Walkthrough: Workflow for AI Coding (AI Engineer Europe 2026)*)
- **Quote:** "The rate at which you can get feedback is your speed limit." (aihero-dev-tips-for-ai-coding-with-ralph-wiggum, *11 Tips For AI Coding With Ralph Wiggum*)
- **Sources:** 6 of 104 (7 items)
- **Grain of salt:** Opinion, widely shared (Mario Zechner, guest: agents improved most on "anything that is verifiable through tests or some other oracle"). Guests also warn green checks can lie (V2 salt).

### T2. Red-green, one vertical slice at a time, at seams agreed first
- **CONTESTED (2026-12-06):** Böckeler, "TDD inside the agent loop" (martinfowler.com, 2026-08-10) found one-test-at-a-time costs 3-8.5x the tokens with no quality gain, and that "confirmed red" only proves the test ran. TDAD (arXiv 2603.17973): TDD instructions raised regressions 6.08% -> 9.94%. Treat one-test-at-a-time as optional; reproducing a bug in a failing test first still holds.
- **Rule:** One failing test, then just enough code to pass, then the next behaviour. Name the public seams to test at and get them agreed before any test exists. Test behaviour through public interfaces. Refactoring belongs to review, not to the loop.
- **Use when:** Any build with tests; writing a builder brief.
- **Quote:** "The rules are that it should only do one test at a time." (hYZdIwFIy-c, *Red Green Refactor is OP With Claude Code*)
- **Quote:** "It writes no test at a seam you have not agreed to first." (aihero-dev-skills-tdd, *The /tdd Skill*)
- **Sources:** 10 of 104 (16 items)
- **Grain of salt:** Anecdote ("the most consistent way to improve agent outputs", aihero-dev-5-agent-skills-i-use-every-day), no measurement. His own guest disagrees: Uncle Bob lets agents write the function then the test and says "it's probably a mistake to impose a human discipline on an agent" (zcLPGC-tvgk, guest). He dropped the refactor step in June 2026 because agents skipped it. "Agreed with the user" assumes an engineer.

### T3. Kill the bad tests
- **Rule:** Agents write tests that restate the implementation (tautological), that cannot fail (mocks that skip the real rules), or that come in one horizontal splurge before any code. Mock only at system boundaries: external APIs, time, randomness, sometimes the filesystem or database.
- **Use when:** Reviewing agent-written tests.
- **Quote:** "The first is tautological tests, a test that just reasserts the implementation." (LlgiOCmFG_w, *Fixing the PR Bottleneck (AI Engineer Code 2025)*)
- **Quote:** "Mocks are for system boundaries only: external APIs, time, randomness, sometimes the filesystem or the database." (aihero-dev-skills-tdd, *The /tdd Skill*)
- **Sources:** 4 of 104 (8 items)
- **Grain of salt:** Standard testing doctrine (Fowler, Beck).

### V1. Demand evidence; reproduce before you trust
- **Rule:** Ask for before/after evidence of every change (a test run, a screenshot, runtime output), or agents say "it probably works because I've read the code". Do not trust a bug report's diagnosis; reproduce it first.
- **Use when:** Any "done" claim; triaging incoming bugs.
- **Quote:** "Without asking for hard evidence, it's very easy for agents to say, yeah, that probably works because I've read the code." (BsJGo1wFTvQ, *New Skills! v1.3 brings /pr, /implement-spec, and /retro*)
- **Quote:** "It's being a little bit too credulous about the, you know, about the stuff that it's received from the person who's tried this." (MzWIIlx0Gpc, *Burn through the backlog from hell with /triage*)
- **Sources:** 5 of 104 (6 items)
- **Grain of salt:** Opinion; he credits Lauren Tan for the obsession.

### V2. Always choose determinism
- **Rule:** A mechanical rule becomes a deterministic check: a lint rule, a type, a hook, a pre-commit or CI job. Prose rules get followed most of the time; checks fail every time. Every commit passes types, tests and lint. Each time an agent repeats a mistake, ask how to make it impossible. Markdown standards are for judgement calls only.
- **Use when:** Any rule written in prose that could be a check; a repeated review finding.
- **Quote:** "A check can fail. A sentence in a Markdown file cannot." (aihero-dev-skills-changelog-v13-implement-spec-pr-retro-and-glossary-md, *v1.3: /implement-spec, /pr, /retro, and GLOSSARY.md*)
- **Quote:** "Always, always choose determinism when you have a choice." (mU8WKII1gpk, *How to Actually Code with AI (ft. Matt Pocock) - NetworkChuck*)
- **Sources:** 13 of 104 (24 items)
- **Grain of salt:** Opinion shared by every guest (Lauren Tan's lint rules, Uncle Bob's dependency checker). The counterweight is Mario Zechner's (guest, ZBTegd8DUZM): agents "will measure the wrong thing", so a wall of green checks can be theatre. Checks prove what they test, nothing more.

### V3. Give the agent eyes for UI
- **Rule:** Front-end work needs a visual feedback loop. Give the agent a browser to drive and screenshot; for taste, a human looks.
- **Use when:** Any UI change, especially run AFK.
- **Quote:** "Because without it, your LLM is essentially flying blind." (pSritFeoYFo, *Frontend is HARDER for AI than backend (here's how to fix it)*)
- **Quote:** "UI is so dependent on taste, so dependent on style in the application, and often the AI just simply can't see what it's building." (DNqsMXH6Eog, *New Skills! /handoff, /prototype, /review and /writing-* | Skills Changelog*)
- **Sources:** 4 of 104 (6 items)
- **Grain of salt:** Demo; he notes browser MCP servers are "context-hoggy" (pSritFeoYFo).

## Architecture for AI

### A1. Code is the agent's environment; bad code is the most expensive it has ever been
- **Rule:** The codebase is the agent's main prompt: it copies what it sees, so garbage in gives garbage out. "Code is cheap" is wrong. A spec you recompile into code drifts and rots the code; keep the code itself easy to change.
- **Use when:** Someone proposes regenerating code from specs, or tolerating mess because "the agent will fix it".
- **Quote:** "I think code is not cheap." (v4F1gFy-hqg, *Software Fundamentals Matter More Than Ever (AI Engineer Europe 2026)*)
- **Quote:** "But the spectrum development just did not work for me." (Z8lf5oWKfj0, *Matt Pocock: The Most Valuable Skill to Learn in the Age of AI - Nate Herk*)
- **Sources:** 12 of 104 (13 items)
- **Grain of salt:** His anecdote (months on his own video editor) plus a widely shared view. One repo, one developer. Uncle Bob (guest) says "the cost of change has plummeted to as close to zero as i think we're ever going to get", which argues for iterating, not against it.

### A2. Deep modules, small interfaces, a navigable layout
- **Rule:** Prefer a few big modules with simple interfaces over many shallow ones. Co-locate code that changes together; one folder per module; keep files under about 1,000 lines so the agent can load what it needs; the file tree is documentation that never goes stale.
- **Use when:** Any structural change; a review of where code should live.
- **Quote:** "Bad codebases have lots of shallow modules with big interfaces. Good codebases have a few big modules with simple interfaces." (aihero-dev-ways-ai-coding-has-rewired-my-brain, *9 Ways AI Coding Has Rewired My Brain*)
- **Quote:** "Do not let a PR push a file from under 1k lines to over 1k lines without a very strong reason." (mh5XZ-L5SFQ, *Can Cursor's HARDCORE Review Skill Stop The Slop?*)
- **Sources:** 11 of 104 (16 items)
- **Grain of salt:** Borrowed from Ousterhout (*A Philosophy of Software Design*, 2018) and Feathers (seams), as he says. The 1k-line line is from Cursor's review skill, which he endorses.

### A3. Design the interface, delegate the implementation
- **Rule:** The human designs a module's interface and the tests that lock its behaviour; the agent owns what is inside, which the human need not read (grey box).
- **Use when:** Splitting work between a human (or lead) and builders.
- **Quote:** "So that's tip number five: design the interface, delegate the implementation." (v4F1gFy-hqg, *Software Fundamentals Matter More Than Ever (AI Engineer Europe 2026)*)
- **Quote:** "I think of interface versus implementation is a really key barrier here, which is I think in a lot of cases you should design the interface and delegate the implementation that feels really natural to me" (d_BuVJgadxs, *Agent Skills - with Matt Pocock (Unhandled Exception)*)
- **Sources:** 5 of 104 (5 items)
- **Grain of salt:** Opinion for engineers who can design an interface. Without one, a lead agent can play this role while the human owns behaviour (what it should do), not interfaces.

### A4. Agents are tactical new starters; someone has to be strategic
- **Rule:** An agent is a strong tactical programmer with no memory, a new starter every session. It solves today's ticket and neglects long-term health, so a human stays the lead on strategy and the codebase must be navigable to a newcomer.
- **Use when:** Deciding how much to let agents run unsupervised; onboarding docs.
- **Quote:** "AI is not a super-powered developer. It's a new starter with no memory." (aihero-dev-how-to-make-codebases-ai-agents-love, *How To Make Codebases AI Agents Love*)
- **Quote:** "Now, AI is really good at tactical programming and terrible at strategic programming." (mU8WKII1gpk, *How to Actually Code with AI (ft. Matt Pocock) - NetworkChuck*)
- **Sources:** 9 of 104 (10 items)
- **Grain of salt:** Borrowed (Ousterhout's tactical vs strategic programming). Model-dated: he and his guests say newer models are better at sub-agent orchestration and anything verifiable. The "human" is an engineer in his world.

### A5. Run an architecture review on a cadence; a human makes the call
- **Rule:** On a fast-moving codebase, scan for shallow modules and hot spots every few days or after a burst, have sub-agents propose deeper designs, and let a human pick. It is not an AFK task.
- **Use when:** A week of heavy agent building; files and modules multiplying.
- **Quote:** "I recommend that you run this skill, you know, every couple of days, really." (3MP8D-mdheA, *How To De-Slop A Codebase Ruined By AI (with one skill)*)
- **Quote:** "This requires a judgment call from you, the programmer sitting above the LLM." (3MP8D-mdheA, *How To De-Slop A Codebase Ruined By AI (with one skill)*)
- **Sources:** 5 of 104 (6 items)
- **Grain of salt:** Opinion; the cadence moves ("every couple of days" here, "once a week" in aihero-dev-5-agent-skills-i-use-every-day).

## Parallel agents

### F1. Day shift plans, night shift builds
- **Rule:** Humans spend their time grilling and writing specs and tickets; agents implement the queue unattended. Run a loop with a human watching before going AFK. Two live human-in-the-loop sessions is about the limit for one person.
- **Use when:** Deciding what the human does versus the agents; how many sessions to juggle.
- **Quote:** "the optimal way to work with agents is to plan during the day shift and then get the agents to work during the night shift" (4DhcSPkEbwI, *AI Skills with Matt Pocock (The Pragmatic Engineer)*)
- **Quote:** "Usually I max out at two sessions here, unless one of them is doing a particularly long-running task like some research, in which case I will try three if I'm feeling spicy and feeling high energy, but mostly two is my limit." (UzMNBN6xLLA, *9 Things People Get Wrong With My /grill-* skills*)
- **Sources:** 9 of 104 (10 items)
- **Grain of salt:** Anecdote ("the most productive way of working with agents", lNOQaakmyDU, next to a plug). The "day shift / night shift" name is a friend's. Pulls against A4 and R4: AFK only works for grilled, well-sized tickets.

### F2. A fresh context for every ticket
- **Rule:** One ticket per agent session, cleared between tickets, so each starts in the smart zone; a whole spec in one agent goes into the dumb zone. Small tasks leave room for verification and keep a bad commit traceable.
- **Use when:** Dispatching work to builders; a builder that has run for hours.
- **Quote:** "The reason we say this and the reason we do this whole PRD dance at all is to prevent the LLM from biting off more than it can chew." (_IK18goX4X8, *Ship working code while you sleep with the Ralph Wiggum technique*)
- **Quote:** "But usually, I would say you clear in between every single ticket." (M6mYodf0dJM, *mattpocock/skills: A complete AI Coding workflow, end-to-end*)
- **Sources:** 7 of 104 (9 items)
- **Grain of salt:** Opinion, consistent. Pairs with C1.

### F3. Isolate every agent, cap every loop, block the dangerous commands
- **Rule:** Each agent works in its own worktree; unattended agents run in a sandbox. Cap iterations and steps. A sandbox limits where commands run, not what they do, so dangerous git and shell commands are blocked by a PreToolUse hook. Untrusted input (outside issues) never reaches an agent with skipped permissions.
- **Use when:** Any AFK or parallel run.
- **Quote:** "For AFK Ralph, always cap your iterations. Infinite loops are dangerous with stochastic systems." (aihero-dev-tips-for-ai-coding-with-ralph-wiggum, *11 Tips For AI Coding With Ralph Wiggum*)
- **Quote:** "Docker Sandbox doesn't restrict *what* commands Claude can run, it just isolates *where* they run." (aihero-dev-this-hook-stops-claude-code-running-dangerous-git-commands, *This Hook Stops Claude Code Running Dangerous Git Commands*)
- **Sources:** 11 of 104 (19 items)
- **Grain of salt:** Demo and opinion.

### F4. A deterministic loop beats an agent babysitter
- **Rule:** Orchestrate with code where you can: a script that works the same way every time beats an agent sitting over the tickets. His factory: implementers in parallel, each followed by a reviewer, a merger agent folding branches into one integration branch, then one review before main. Agent loops get a hard max-steps stop.
- **Use when:** Designing how work flows between machines; an orchestrator agent that drops messages.
- **Quote:** "This is, I would say, worse than doing a deterministic loop because the deterministic loop, again, it's deterministic, it works the same way every time." (BsJGo1wFTvQ, *New Skills! v1.3 brings /pr, /implement-spec, and /retro*)
- **Quote:** "This pattern has been incredibly powerful because the implementer can make mistakes, but the reviewer generally picks it up." (E5-QK3CDVQM, *I Open-Sourced My Own AFK Software Factory*)
- **Sources:** 7 of 104 (11 items)
- **Grain of salt:** Opinion; he still ships implement-spec (an agent babysitter) as the on-ramp. Sandcastle is his own library, so he has a stake. "Queues, not loops" (nQwJVHCtDDY) is his later framing of the same idea.

## Learning to code

### L1. Fundamentals over vibes
- **Rule:** Software fundamentals that work with human teams work with agents. Coding without ever looking at the code makes the agent's environment worse each day. Learn the old books.
- **Use when:** Choosing what to learn; deciding whether to read the code.
- **Quote:** "And I feel that when we talk about AI being a new paradigm, we forget that actually software engineering fundamentals, the stuff that's really crucial to working with humans, also works super well with AI." (3jDj3rYv9zU, *Matt Pocock: AI Engineering Is a New Way of Building Software (Concise)*)
- **Quote:** "if you're only vibe coding it means that your code will slowly get worse and worse and worse because again this tactical agent is just thinking about how to solve the current problem it's not thinking about the long term and it gets worse and worse and worse" (mU8WKII1gpk, *How to Actually Code with AI (ft. Matt Pocock) - NetworkChuck*)
- **Sources:** 8 of 104 (9 items)
- **Grain of salt:** His positioning: "real engineering" vs vibe coding is the AI Hero sales line (the course promo, x-com-mattpocockuk-status-2024876519814799851). Still probably right. The practical point for a vibe coder: you don't need to write the code, you need checks and a lead that keep it changeable.

### L2. Teach in the zone of proximal development, with a feedback loop
- **Rule:** Start from why the learner wants the skill, pitch each lesson just past their ability, and give every lesson a rich feedback loop (quizzes only when nothing richer exists). The learner reports back what confused them and the next lesson adapts.
- **Use when:** Learning to code with agents; any teach-me session.
- **Quote:** "And it's the idea that you should always teach someone in the area where they are perfectly challenged but not intimidated." (s5T5oQJcJ6U, *Learn anything with the /teach skill*)
- **Quote:** "One thing I find really important whenever you're teaching anything is to develop a feedback loop." (s5T5oQJcJ6U, *Learn anything with the /teach skill*)
- **Sources:** 2 of 104 (7 items)
- **Grain of salt:** Borrowed (Vygotsky). He also says "the more I lean into the kind of AI experimental stuff, the more it actually turns people off my materials" (rlM_fAKxB3Q): plain teaching still wins for most people. Knowledge and skills can be packaged; wisdom ("you need to know when to do it", nQwJVHCtDDY) needs real practice.

## Tools and setup

### X1. Invest in the harness, not the dial
- **Rule:** The harness (skills, hooks, codebase, feedback loops) matters as much as the model. Most people run effort too high; medium is usually enough and high effort burns context early. Spend your strongest model where parametric knowledge matters (grilling), a cheaper one where the context carries the answer (implementation).
- **Use when:** Model and effort choices; token budgets.
- **Quote:** "Everyone's obsessed with the model, and I think they should be more interested in the harness." (nQwJVHCtDDY, *Matt Pocock's Agentic Engineering Workflow - David Ondrej*)
- **Quote:** "Grilling depends on the model's own knowledge of how systems break, so use your best one." (aihero-dev-skills-grill-me, *The /grill-me Skill*)
- **Sources:** 9 of 104 (13 items)
- **Grain of salt:** Opinion; his own setup ("Opus 5.5 medium effort, basically", Z8lf5oWKfj0) is self-reported. The effort take is a "hot take" in his words.

### X2. Make the agent concise, in your words
- **Rule:** One global line asks for extreme concision in all output and commit messages, grammar sacrificed. When output is still unclear, the cure is your own vocabulary (the glossary), not "simpler language".
- **Use when:** Plans or reports too long to read; jargon in agent replies.
- **Quote:** "The crucial thing though is to say in all interactions and commit messages be extremely concise and sacrifice grammar for the sake of concision." (kZ-zzHVUrO4, *How I use Claude Code for real engineering*)
- **Quote:** "The real cure for verbosity is not to tell it to use simple language, although we are doing a bit of that, it's to tell it to use your language, the stuff that you have come up with in Grill with Docs." (gaDdrDdczO4, *New Skills! v1.2 brings /wait-what, /writing-for-agents, and fixes /grill-me*)
- **Sources:** 5 of 104 (5 items)
- **Grain of salt:** Anecdote: "This takes plans that are like 2,000 words long and puts them in 400 words." (WNx-s-RxVxk, self-reported). "Sacrifice grammar" fits terminal plans, not anything forwarded to a person.

### X3. One home repo for skills, steering and docs
- **Rule:** Keep shared skills, the AGENTS.md and shared docs in one repo you run every agent from, pointing at the other repos by path; copying them into each repo means keeping dozens of copies in sync.
- **Use when:** Skills or rules duplicated across repos or machines.
- **Quote:** "A Home Repo is one repository that holds your skills, your AGENTS.md and your shared docs." (aihero-dev-the-home-repo-pattern, *The Home Repo Pattern*)
- **Quote:** "you then need to keep all of those skills, all of that tooling in sync across different repos and across maybe 30, 40 repos." (hWe-j78vNpc, *The Home Repo: The effortless multi-repo agent setup*)
- **Sources:** 3 of 104 (6 items)
- **Grain of salt:** Demo, one person's setup.

---

## Where he contradicts himself

- **Plan mode: evangelist, then dropped.** "Every piece of code I write now goes through this loop, where I first plan it in plan mode with an AI." (WNx-s-RxVxk) vs "I no longer use plan mode" and "it rushes to create an asset" (aihero-dev-plan-mode-introduction, update to a January 2026 article). *Reconcile: dated; grilling replaced plan mode. Quote the later one.*
- **Specs never work vs. a whole spec pipeline.** "the specs to code approach is just never gonna work" (hX7yG1KVYhI) and "the spectrum development just did not work for me" (Z8lf5oWKfj0) vs shipping /to-spec and /implement-spec. *Reconcile: he rejects specs as a source of truth you compile from, and keeps them as temporary scheduling artifacts (S1).*
- **One question at a time vs. the whole frontier per round.** "When grilling, ask one question at a time." (aihero-dev-skills-grill-me) and "asking multiple questions at once is bewildering" (A8mokin_YOs) vs "And so now Grill Me is designed to follow this graph, to answer only the questions that are available now, but to ask them in rounds." (gaDdrDdczO4). *Reconcile: v1.2 made rounds the default; one-at-a-time is now an opt-in CLAUDE.md line.*
- **Hates compacting vs. compacts.** "devs love compacting for some reason, but I hate it" (-QFHIoCo-Ko) vs "compacting right after we've turned the conversation into a document is so safe it's almost free" (aihero-dev-watch-me-ship-a-21-000-line-feature-with-mattpocock-skills). *Reconcile: never mid-task; only at a phase boundary after the state is on disk.*
- **Where the dumb zone starts.** "around 100K" (-QFHIoCo-Ko, 3jDj3rYv9zU), "about 120k" (UzMNBN6xLLA), "around the 140k mark" (M6mYodf0dJM), "around 150k" (mU8WKII1gpk), "the first 150 000 of a one million token window" (4DhcSPkEbwI); his guest Dex Horthy says "like 40%" (NKu3T9FUjmU). *Unresolved; a heuristic that moves with models. Measure.*
- **The instruction budget.** "~ 150-200 instructions" (aihero-dev-a-complete-guide-to-agents-md, quoting HumanLayer) vs "around 300 to 400" (9tmsq-Gvx6g) vs "about 500" (3CSi8QAoN-s) and "like 500 instructions" (llwTBpPqo9A). *Unmeasured; the direction (fewer is better) is the rule.*
- **TDD is essential vs. his own guest and his own edits.** "TDD, I found, is absolutely essential for getting the most out of agents." (-QFHIoCo-Ko) vs Uncle Bob on his stream: "it's probably a mistake to impose a human discipline on an agent" (zcLPGC-tvgk, guest); and he removed the refactor step because "agents almost never performed it" (aihero-dev-skills-tdd). *Open; keep the red-first part, which both agree catches mock-proving tests.*
- **Reads the code vs. doesn't.** "what I'm doing here is I'm reviewing inputs and outputs" (hX7yG1KVYhI) and grey-box modules "I don't actually need to look inside" (uC44zFz7JSM) vs "QA here also involves a human actually going and reading the code" (Ah9p7v7nJWg). *Reconcile: read interfaces and tests always, internals on risk.*
- **AFK is best vs. you are the lead.** "I have found this is the most productive way of working with agents." (lNOQaakmyDU) vs "You need to be driving it. You're the lead. They're the junior." (251hsWgoTPM) and "the user stays in control, not the agent" (aihero-dev-skills-skills-changelog-v1-announcement). *Reconcile: human drives planning, AFK only implements.*
- **Long-term memory is bad vs. a personal wiki.** "long-term agent memory is a is sort of a bad idea" (K-mA3MZ_EzU) vs "I call my home repo my personal wiki" (hWe-j78vNpc) and the beta chief-of-staff skill's dated wiki. *Reconcile: observable, editable files fine; opaque memory not.*
- **Never name file paths vs. point at files.** "never file paths or line numbers" (aihero-dev-burn-through-your-backlog-with-my-triage-skill) vs "explicitly telling it load those files into context and essentially copy them is the way to go" (FRogt98OF80). *Reconcile: durable briefs avoid paths; same-hour prompts can point.*
- **Ralph loops vs. queues.** Years of "Ralph is a bash loop" (_IK18goX4X8) vs "Queues, not loops." (nQwJVHCtDDY). *Evolution, not a contradiction: same AFK idea, the backlog is the loop.*

## Not in the rulebook

- TypeScript language trivia, the TypeScript Go port (Anders Hejlsberg's stream, all guest), AI SDK and Mastra framework demos, tokenizer basics, MCP server tutorials (2025-era).
- About 300 single-source tactics (status-line format, logging proxy for the system prompt, stream-json with jq, Claude P credit changes). Not included here.
- Five indexed sources were not used: a duplicate YouTube copy of the Pragmatic Engineer episode, two Mandarin-language podcasts, a Spotify-only episode, and an unverified daily.dev workshop link.
