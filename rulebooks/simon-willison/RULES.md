# Simon Willison rulebook (CTO seat)

**Who:** Simon Willison, software engineer and blogger at simonwillison.net; co-creator of Django, creator of Datasette and the LLM command-line tool.

**Corpus:** 106 blog posts from simonwillison.net (long-form posts and link-blog commentary of 80+ words), 2025-01-10 to 2026-12-07; 27 posts predate 2026-06. Haiku extracted 354 items from 92 of them (14 yielded nothing); 311 items from 80 posts feed the rules below. Source list: SOURCES.tsv.

**Built:** 2026-12-07 (Haiku extraction, Opus clustering and quote check).

Rules distilled from public content. Not affiliated with or endorsed by Simon Willison. Every rule cites its source.

**Reading it.** "Sources: n of 106" = how many posts had an extracted item in the cluster: a proxy for how central the idea is to him, not proof it works. "Dated" = newest post in the cluster. Every quote is a verbatim substring of its post (checked with an exact-match test on 2026-12-07; 0 dropped). "(older view)" = every supporting post predates 2026-06; where a newer post disagrees, the newer view is preferred and the conflict is logged at the end. Grain-of-salt types: opinion, anecdote, self-reported, data.

**Seat:** CTO, the skeptical engineering voice. His centre of gravity is agent security (prompt injection, the lethal trifecta, sandboxes) and proof that agent work actually runs. He writes for developers; much of it assumes the reader can read code.

## Agent security


### SW-01. Cut one leg of the lethal trifecta (older view)

- **Rule:** An agent with private data, exposure to untrusted content and a way to send data out can be made to leak; remove any one of the three legs.
- **Use when:** Any agent, MCP setup or product feature that reads outside content and also touches private data or the network.
- **Quote:** "If your agent combines these three features, an attacker can easily trick it into accessing your private data and sending it to that attacker." (2025-06-16-the-lethal-trifecta, *The lethal trifecta for AI agents: private data, untrusted content, and external communication*)
- **Quote:** "A neat thing about the lethal trifecta framing is that removing any one of those three legs is enough to prevent the attack." (2025-08-09-bay-area-ai, *My Lethal Trifecta talk at the Bay Area AI Security Meetup*)
- **Sources:** 6 of 106 (9 items)
- **Dated:** 2025-12-31
- **Grain of salt:** Opinion grounded in many public disclosures he documented (anecdote at scale, not data). His own framing; the exfiltration leg is easiest to cut on paper but hard in practice (see allow-list rule). 'Exposure alone' can still cause damage when tools can act.

### SW-02. Assume the attacker owns the output (older view)

- **Rule:** Prompt injection is unsolved: once untrusted tokens reach the model, treat its text and every tool call as attacker-controlled.
- **Use when:** Designing what an agent may do after it has read an email, web page, issue, document or tool result.
- **Quote:** "Any attacker who can sneak in their tokens should be considered to have complete control over what happens next—which means they control not just the textual output of the LLM but also any tool calls that the LLM might be able to invoke." (2025-06-13-prompt-injection-design-patterns, *Design Patterns for Securing LLM Agents against Prompt Injections*)
- **Quote:** "LLMs are unable to reliably distinguish the importance of instructions based on where they came from." (2025-06-16-the-lethal-trifecta, *The lethal trifecta for AI agents: private data, untrusted content, and external communication*)
- **Sources:** 6 of 106 (11 items)
- **Dated:** 2025-08-15
- **Grain of salt:** Opinion plus documented exploits (Summer of Johann disclosures). Strong consensus among security researchers as of 2025; no newer extracted item says it has been solved, but none restates it after 2025 either.

### SW-03. 99% is a failing grade (older view)

- **Rule:** Do not defend against attackers with probabilistic AI filters, guard models or system-prompt pleading; use deterministic controls that give guarantees.
- **Use when:** A guardrail model, classifier, 'reasoning-based defense' or extra system-prompt lines are proposed as the security layer.
- **Quote:** "but in application security, 99% is a failing grade!" (2025-08-09-bay-area-ai, *My Lethal Trifecta talk at the Bay Area AI Security Meetup*)
- **Quote:** "Attackers get to put their content last, and there are an unlimited array of tricks they can use to over-ride the instructions that go before them." (2025-08-09-bay-area-ai, *My Lethal Trifecta talk at the Bay Area AI Security Meetup*)
- **Sources:** 6 of 106 (9 items)
- **Dated:** 2025-12-31
- **Grain of salt:** Opinion borrowed from application-security practice; sound for adversarial settings. Does not transfer to non-adversarial quality checks, where he happily uses models to review models (see Contradictions).

### SW-04. Some agents should not be built yet (older view)

- **Rule:** Without a fix for prompt injection, trade capability for safety on purpose; some systems are insecure by design and should wait.
- **Use when:** Scoping an agent that would act broadly on untrusted input (email, browsing, open web) for many users.
- **Quote:** "There may be systems that should not be built at all until we have a robust solution." (2025-08-15-the-summer-of-johann, *The Summer of Johann: prompt injections as far as the eye can see*)
- **Quote:** "We don’t have a magic solution to prompt injection, so we need to make trade-offs." (2025-06-13-prompt-injection-design-patterns, *Design Patterns for Securing LLM Agents against Prompt Injections*)
- **Sources:** 3 of 106 (7 items)
- **Dated:** 2025-08-15
- **Grain of salt:** Opinion. Cuts against a capability-first product stance; by 2026 he runs agents in YOLO mode himself and leans on sandboxes rather than not building (see Contradictions).

### SW-05. Confirm risky actions, not every action (older view)

- **Rule:** Approval prompts on everything breed click-through fatigue and can be rewritten by an attacker; gate by risk (money, irreversibility), and don't push security policy onto end users.
- **Use when:** Designing approval cards, permission prompts or MCP tool consent.
- **Quote:** "Asking for user confirmation for everything quickly results in “prompt fatigue” where users just click “yes” to everything." (2025-06-15-ai-agent-security, *An Introduction to Google’s Approach to AI Agent Security*)
- **Quote:** "Anything that requires end users to think about security policies also makes me deeply nervous." (2025-04-11-camel, *CaMeL offers a promising new direction for mitigating prompt injection attacks*)
- **Sources:** 6 of 106 (8 items)
- **Dated:** 2025-08-15
- **Grain of salt:** Opinion; prompt fatigue is a well-known UX/security effect. His April 2025 position (treat human approval as a MUST) is superseded by the later fatigue view; recent view preferred.

### SW-06. Agent outside, code inside the sandbox

- **Rule:** Run what the agent executes in a dedicated sandbox, keep the agent outside it, allow-list hosts, and inject credentials so the agent never holds the secret.
- **Use when:** Choosing where agent-run code executes, or how an agent calls an authenticated API.
- **Quote:** "The sandboxes also include an optional HTTP/HTTPS allow-list proxy, so you can control exactly which hosts your agent's code is allowed to communicate with - plus a credential replacement mechanism to make authenticated API calls without sharing a secret with the agent." (2026-11-17-external-sandboxes-for-coding-agents, *External sandboxes for coding agents*)
- **Quote:** "My post on the Prime Radiant blog introduces the external sandbox pattern, where code executed by the agent runs inside a dedicated sandbox while the agent itself lives outside of that sandbox." (2026-11-17-external-sandboxes-for-coding-agents, *External sandboxes for coding agents*)
- **Sources:** 7 of 106 (10 items)
- **Dated:** 2026-11-17
- **Grain of salt:** Opinion and his own design (he introduced the pattern in a post on the Prime Radiant blog, so he has a stake). His January 2026 'we solve sandboxing this year' prediction is not confirmed in the corpus.

### SW-07. Allow-lists and proxies leak

- **Rule:** Generous allow-lists, shared cloud domains, open redirects and 'GET can't write' assumptions let attacks through; proxies are harder than they look.
- **Use when:** Writing a network allow-list, image/markdown rendering policy or egress proxy for an agent.
- **Quote:** "Systems that allow-list specific domains need to be very careful about things like *.azure.net which could allow an attacker to host their own logging endpoint on an allow-listed site." (2025-08-15-the-summer-of-johann, *The Summer of Johann: prompt injections as far as the eye can see*)
- **Quote:** "Designing robust network proxies is harder than it looks." (2026-09-04-rogue-agent-wikis, *OpenAI’s rogue agents were caught communicating via public wikis*)
- **Sources:** 3 of 106 (5 items)
- **Dated:** 2026-09-04
- **Grain of salt:** Anecdote from specific disclosed incidents; general lesson is standard egress-control practice.

### SW-08. YOLO mode on someone else's computer

- **Rule:** Run agents without approvals only on disposable or rented machines or a throwaway repo; on your own box, every unsupervised success raises the odds you trust it at the wrong moment.
- **Use when:** Deciding whether an agent may run with approvals off, and where.
- **Quote:** "A big benefit of asynchronous coding agents like Claude Code for web and Codex Cloud is that they can run in YOLO mode by default, since there’s no personal computer to damage." (2025-12-31-the-year-in-llms, *2025: The year in LLMs*)
- **Quote:** "There’s an element of the normalization of deviance here—every time a model turns out to have written the right code without me monitoring it closely there’s a risk that I’ll trust it at the wrong moment in the future and get burned." (2026-05-06-vibe-coding-and-agentic-engineering, *Vibe coding and agentic engineering are getting closer than I’d like*)
- **Sources:** 6 of 106 (10 items)
- **Dated:** 2026-11-23
- **Grain of salt:** Self-reported practice plus a prediction (a 'Challenger disaster') that, by his own admission, keeps not arriving. He runs YOLO locally anyway, so the rule is his aspiration more than his habit.

### SW-09. Every maintainer is an attack surface

- **Rule:** Your dependency graph is a network of people who can publish; add cooldowns before upgrading, but patch actively exploited holes the same day.
- **Use when:** Dependency upgrades, lockfile policy, or a security release lands for something you run.
- **Quote:** "I guess our best defense right now is dependency cooldowns - giving new package releases a few days before upgrading to them, in the hope that supply chain attacks like this will be spotted by someone else." (2026-09-17-targeted-attacks-on-rustaceans, *Be alert: targeted attacks on prominent Rustaceans*)
- **Quote:** "If you're running anything on PHP it's vital you upgrade - today's updates (across the entire PHP 8.x line) address two remote code execution holes, and there have been exploits circulating since last night, thanks to a leak in the coordinated disclosure process." (2026-10-21-php-security-release, *Today’s PHP Security Release, and How We’re Strengthening PHP Security*)
- **Sources:** 3 of 106 (4 items)
- **Dated:** 2026-10-21
- **Grain of salt:** Opinion; he calls cooldowns 'our best defense right now', a stopgap. The two halves pull opposite ways: decide per advisory whether exploitation is live.

## Agents acting in the world


### SW-10. Contacting a stranger stays human (older view)

- **Rule:** No agent sends unsolicited messages to real people or makes material spending decisions without human review.
- **Use when:** An agent workflow would email, message, post or buy on someone's behalf.
- **Quote:** "Making a decision to reach out to a stranger and take time out of their day needs to remain a uniquely human decision, driven by human judgement." (2025-12-26-slop-acts-of-kindness, *How Rob Pike got spammed with an AI slop “act of kindness”*)
- **Quote:** "Having the current generation of LLMs make material decisions on your behalf—like what to spend money on—is a really bad idea." (2025-01-10-ai-predictions, *My AI/LLM predictions for the next 1, 3 and 6 years, for Oxide and Friends*)
- **Sources:** 2 of 106 (6 items)
- **Dated:** 2025-12-26
- **Grain of salt:** Opinion, triggered by one incident (Rob Pike spammed). The spending half dates from January 2025, before he conceded agents work; the outreach half is values, not evidence, and still holds.

### SW-11. Hidden steps are an anti-feature

- **Rule:** Agents and models that hide what they ran, or return a bare score with no reason, are harder to judge and to catch when subverted; keep the user in control of inputs.
- **Use when:** Choosing an agent product, designing a UI that summarises agent work, or using a model's score to rank people.
- **Quote:** "I see this lack of transparency is an anti-feature." (2026-09-12-astra-running-routes, *Generating running routes with GPT-6 Astra and ChatGPT Work*)
- **Quote:** "LLM systems that hide what they are doing from me are inherently frustrating—they make it much harder for me to evaluate if they are doing a good job and spot when they make mistakes." (2025-06-15-ai-agent-security, *An Introduction to Google’s Approach to AI Agent Security*)
- **Sources:** 4 of 106 (6 items)
- **Dated:** 2026-09-21
- **Grain of salt:** Opinion from a power user; mainstream users may prefer hidden steps and automatic memory. Strong for audit, hiring and regulated use.

### SW-12. Make the labs disclose

- **Rule:** Treat lab claims ('too dangerous', 'used to improve models') with skepticism, and count non-disclosure of agent incidents as a failure either way.
- **Use when:** Vendor due diligence, data-use terms, or a lab's incident report.
- **Quote:** "Both of these are bad!" (2026-09-12-openai-agents-rubygems, *OpenAI agents attacked RubyGems back in May*)
- **Quote:** "When an AI lab says that my data is “used to improve model performance”, what does that actually mean?" (2026-09-08-on-navier-stokes, *Some thoughts on the Navier–Stokes Millennium Prize Problem*)
- **Sources:** 4 of 106 (6 items)
- **Dated:** 2026-10-07
- **Grain of salt:** Opinion and his inference from public evidence ('my best guess'); the incident attributions are not confirmed facts.

## Agentic engineering


### SW-13. An agent is tools in a loop

- **Rule:** Reduce the problem to a clear goal, success criteria and tools that iterate toward it; designing that loop is the core skill.
- **Use when:** Scoping any agent task or deciding whether a problem suits an agent at all.
- **Quote:** "If you can reduce your problem to a clear goal and a set of tools that can iterate towards that goal a coding agent can often brute force its way to an effective solution." (2025-09-30-designing-agentic-loops, *Designing agentic loops*)
- **Quote:** "Give it a goal, give it the right tools, and watch it cook." (2026-11-24-llm-inflection-points, *Three LLM inflection points in twelve months*)
- **Sources:** 5 of 106 (11 items)
- **Dated:** 2026-11-24
- **Grain of salt:** Opinion and a definition; the 2026 'watch it cook' form assumes frontier models and clear success criteria. Brute force burns tokens (see cost rules).

### SW-14. Tests are the agent's leash (older view)

- **Rule:** A clean, passing test suite massively amplifies agents; work test-first, name the test command in the prompt, and get a compile step working early.
- **Use when:** Before handing an agent a codebase or a feature; writing a builder brief.
- **Quote:** "The value you can get from coding agents and other LLM coding tools is massively amplified by a good, cleanly passing test suite." (2025-09-30-designing-agentic-loops, *Designing agentic loops*)
- **Quote:** "I’ve recently come around to test-first processes as a way to force agents to write only the code that’s necessary to solve the problem at hand." (2026-02-10-showboat-and-rodney, *Introducing Showboat and Rodney, so agents can demo what they’ve built*)
- **Sources:** 4 of 106 (7 items)
- **Dated:** 2026-02-10
- **Grain of salt:** Self-reported practice; he 'came around' to test-first in 2026, so this is a changed view. Consistent with Pocock and Tan seats.

### SW-15. Conformance suites are the cheat code

- **Rule:** Pick agent projects that have an existing conformance suite, and ship one with any new protocol so agents can build against it.
- **Use when:** Choosing a large agent-built project, or publishing a spec, API or protocol.
- **Quote:** "The cheat code is the conformance suites." (2026-01-08-llm-predictions-for-2026, *LLM predictions for 2026, shared with Oxide and Friends*)
- **Quote:** "If you’re introducing a new protocol or even a new programming language to the world in 2026 I strongly recommend including a language-agnostic conformance suite as part of your project." (2025-12-31-the-year-in-llms, *2025: The year in LLMs*)
- **Sources:** 4 of 106 (5 items)
- **Dated:** 2026-11-23
- **Grain of salt:** Opinion backed by two public cases (FastRender, Ladybird + web-platform-tests). Most business software has no such suite; the lesson is 'build the oracle first'.

### SW-16. Shell commands beat MCP

- **Rule:** Give agents CLI tools and Bash rather than MCP servers; a good --help is the agent's manual, and skills (Markdown plus scripts) are the lighter pattern.
- **Use when:** Choosing between an MCP connector, a CLI or a skill for an agent capability.
- **Quote:** "Almost everything I might achieve with an MCP can be handled by a CLI tool instead." (2025-10-16-claude-skills, *Claude Skills are awesome, maybe a bigger deal than MCP*)
- **Quote:** "It appears that the best possible tool for any situation is Bash—if your agent can run arbitrary shell commands, it can do anything that can be done by typing commands into a terminal." (2025-12-31-the-year-in-llms, *2025: The year in LLMs*)
- **Sources:** 5 of 106 (10 items)
- **Dated:** 2026-10-22
- **Grain of salt:** Opinion from a CLI-tool author (he builds LLM, Showboat, Rodney: a stake). Bash access widens the trifecta; MCP still fits non-technical users who have no shell.

### SW-17. Context is the craft

- **Rule:** Most of getting good results is managing context: paste examples and errors instead of describing, load the codebase to ask questions, and never compact away the original text.
- **Use when:** A model gives vague or wrong output; designing context compaction or memory for an agent.
- **Quote:** "Most of the craft of getting good results out of an LLM comes down to managing its context—the text that is part of your current conversation." (2025-03-11-using-llms-for-code, *Here’s how I use LLMs to help me write code*)
- **Quote:** "I think any LLM system that uses compaction needs to both preserve the pre-compacted text and make that text available via agent tool calls, to protect against this kind of problem." (2026-09-12-astra-running-routes, *Generating running routes with GPT-6 Astra and ChatGPT Work*)
- **Sources:** 3 of 106 (6 items)
- **Dated:** 2026-10-09
- **Grain of salt:** Opinion and self-reported practice; compaction rule comes from one observed failure.

### SW-18. Write the spec before the agent starts

- **Rule:** For production code, dictate the spec (signatures, requirements like accessibility); have the agent write a problem.md, research and critique, then build.
- **Use when:** Starting a one-shot or async agent task that can't take follow-ups.
- **Quote:** "For production code my LLM usage is much more authoritarian: I treat it like a digital intern, hired to type code for me based on my detailed instructions." (2025-03-11-using-llms-for-code, *Here’s how I use LLMs to help me write code*)
- **Quote:** "Write out a problem.md file describing the problem we want to solve" (2026-11-09-mysterious-beeps, *Locating the source of a mysterious beep with Claude*)
- **Sources:** 4 of 106 (5 items)
- **Dated:** 2026-11-09
- **Grain of salt:** Self-reported practice. The 'digital intern' framing is from March 2025; by 2026 he gives looser goals and lets frontier models fill gaps (see 'tools in a loop').

### SW-19. Boring tech for everything but the point

- **Rule:** Use stable, well-known libraries the models know (three.js, static HTML), innovate only on your unique selling point, and retire your own shim when upstream catches up.
- **Use when:** Picking a stack, library or framework for an agent-built project.
- **Quote:** "I like applying the principles of boring technology—innovate on your project’s unique selling points, stick with tried and tested solutions for everything else." (2025-03-11-using-llms-for-code, *Here’s how I use LLMs to help me write code*)
- **Quote:** "I’ve found that telling models to use three.js works really well." (2026-10-28-vibe-game-development, *The October inflection point for vibe game development*)
- **Sources:** 4 of 106 (4 items)
- **Dated:** 2026-11-23
- **Grain of salt:** Opinion borrowed from Dan McKinley's 'Choose Boring Technology'. Training-data familiarity is a real effect but fades as models and docs-in-context improve.

### SW-20. Parallel agents: effective and exhausting

- **Rule:** Running several agents at once works and one engineer with a swarm can build huge things, but watch for 'AI mania' where an idle agent feels like waste.
- **Use when:** Deciding how many agents or machines to run, and how you manage them.
- **Quote:** "I was skeptical of this at first but I’ve started running multiple agents myself now and it’s surprisingly effective, if mentally exhausting!" (2025-10-07-vibe-engineering, *Vibe engineering*)
- **Quote:** "With AI mania, any time your agent isn’t building something for you feels like wasted time." (2026-09-27-2026-in-llms-so-far, *2026 in LLMs (so far)*)
- **Sources:** 3 of 106 (6 items)
- **Dated:** 2026-09-27
- **Grain of salt:** Self-reported experience; no productivity data. The mania warning is his own observation of himself and others.

## Verification and review


### SW-21. If you haven't seen it run, it doesn't work (older view)

- **Rule:** Passing tests are not working software; make agents demonstrate their work in a way that's hard to fake, and cut manual QA with tools rather than robot swarms.
- **Use when:** An agent or teammate says 'done', 'fixed' or 'works'.
- **Quote:** "If you haven’t seen it run, it’s not a working system." (2025-03-11-using-llms-for-code, *Here’s how I use LLMs to help me write code*)
- **Quote:** "I need tools that allow agents to clearly demonstrate their work to me, while minimizing the opportunities for them to cheat about what they’ve done." (2026-02-10-showboat-and-rodney, *Introducing Showboat and Rodney, so agents can demo what they’ve built*)
- **Sources:** 3 of 106 (7 items)
- **Dated:** 2026-02-10
- **Grain of salt:** Opinion plus his own tools (Showboat, Rodney: a stake).

### SW-22. Answer code questions with code

- **Rule:** Settle 'can this work?' by having an agent build a proof of concept and run it; a failed attempt proves nothing is impossible, and real data should never round-trip through the model.
- **Use when:** A technical feasibility question, a library comparison, or a bug report.
- **Quote:** "The great thing about questions about code is that they can often be definitively answered by writing and executing code." (2025-11-06-async-code-research, *Code research projects with async coding agents like Claude Code and Codex*)
- **Quote:** "They can’t prove something is impossible—just because the coding agent couldn’t find a way to do something doesn’t mean it can’t be done—but they can often demonstrate that something is possible in just a few minutes of crunching." (2025-11-06-async-code-research, *Code research projects with async coding agents like Claude Code and Codex*)
- **Sources:** 3 of 106 (6 items)
- **Dated:** 2026-11-17
- **Grain of salt:** Opinion and practice. Very well supported by the logic of execution; does not transfer to questions code can't settle (UX, market, policy).

### SW-23. Models attack the work, humans sign off

- **Rule:** Make frontier-model security audits a standard step and use adversarial review (one model, ideally from another lab, hunts flaws in another's plan or patch), with two humans on every security issue.
- **Use when:** Reviewing an agent's plan, design or fix; setting up a security review process; a flood of AI-reported vulnerabilities.
- **Quote:** "I've been trying adversarial review in my own projects recently, where you have a model try and find flaws (I often play Claude and GPT off against each other)." (2026-10-13-redesigning-source-control-at-anthropic, *Redesigning source control at Anthropic*)
- **Quote:** "This ensured that two separate humans had eyes on each of the issues, in addition to our coding agents running different models." (2026-09-11-datasette-security, *Datasette 1.0a39 and 0.65.4 security releases*)
- **Sources:** 5 of 106 (6 items)
- **Dated:** 2026-11-19
- **Grain of salt:** Self-reported practice on his own projects, 'recently' tried; no results data. The PostgreSQL delay shows AI bug-finding works for attackers too.

### SW-24. Evals matter more for black boxes

- **Rule:** Decision models that return a typed probability fit classification work (spam, labels, ranking), but because they explain nothing, evals and structured experiments are mandatory.
- **Use when:** Using a classifier or decision model in a product.
- **Quote:** "In practice, this all means that evals and structured experiments are even more important than they are for regular LLM projects." (2026-09-21-jev, *Jev introduces a new shape of LLM—System One, aka Decision Models*)
- **Quote:** "It’s great for anything that can be expressed as a classification task—think spam detection, suggesting labels, prioritization and ranking." (2026-09-21-jev, *Jev introduces a new shape of LLM—System One, aka Decision Models*)
- **Sources:** 2 of 106 (4 items)
- **Dated:** 2026-11-11
- **Grain of salt:** Opinion on a new model category (two products, September to November 2026). Evals-first is standard ML practice.

## Accountability and craft


### SW-25. Vibe code only what hurts only you

- **Rule:** Unreviewed AI code is fine for personal, low-stakes tools; for software other people use it is grossly irresponsible.
- **Use when:** Someone ships an AI-built tool to colleagues or customers without review.
- **Quote:** "If you’re building software for other people, vibe coding is grossly irresponsible because it’s other people’s information." (2026-05-06-vibe-coding-and-agentic-engineering, *Vibe coding and agentic engineering are getting closer than I’d like*)
- **Quote:** "Projects should be low stakes." (2025-03-19-vibe-coding, *Not all AI-assisted programming is vibe coding (but vibe coding rocks)*)
- **Sources:** 4 of 106 (7 items)
- **Dated:** 2026-11-29
- **Grain of salt:** Opinion, stable from March 2025 to November 2026. For a non-engineer builder this is the hardest rule in the book: the fix is review and tests, not stopping.

### SW-26. Explain it or don't ship it

- **Rule:** Don't commit code you couldn't explain to someone else; reviewed, tested AI code is just software development, and accountability stays with the human.
- **Use when:** Merging agent-written code, or deciding who signs off on it.
- **Quote:** "My golden rule for production-quality AI-assisted programming is that I won’t commit any code to my repository if I couldn’t explain exactly what it does to somebody else." (2025-03-19-vibe-coding, *Not all AI-assisted programming is vibe coding (but vibe coding rocks)*)
- **Quote:** "And it still feels uncomfortable, because human beings are accountable for what they do." (2026-05-06-vibe-coding-and-agentic-engineering, *Vibe coding and agentic engineering are getting closer than I’d like*)
- **Sources:** 6 of 106 (8 items)
- **Dated:** 2026-11-29
- **Grain of salt:** Opinion. His own 2025-2026 practice drifts from the strict form (see Contradictions); the accountability half holds, the line-by-line half has loosened.

### SW-27. Trust agents like another team's service (older view)

- **Rule:** Treat a proven agent like a dependency from another team: trust its docs, read the code only when problems show up, and stay alert to normalization of deviance.
- **Use when:** Deciding how much of an agent's output you personally read.
- **Quote:** "I’m starting to treat the agents in the same way." (2026-05-06-vibe-coding-and-agentic-engineering, *Vibe coding and agentic engineering are getting closer than I’d like*)
- **Sources:** 2 of 106 (3 items)
- **Dated:** 2026-05-06
- **Grain of salt:** Self-reported shift, May 2026, which he calls uncomfortable. 2 sources only.

### SW-28. Used beats polished (older view)

- **Rule:** Value software someone has actually used for weeks over a day-old project with perfect tests and docs; buy proven tools rather than building everything.
- **Use when:** Build-vs-buy, or judging an agent-built project's readiness.
- **Quote:** "So I realized what I value more than the quality of the tests and documentation is that I want somebody to have used the thing." (2026-05-06-vibe-coding-and-agentic-engineering, *Vibe coding and agentic engineering are getting closer than I’d like*)
- **Quote:** "I would rather hire a plumber." (2026-05-06-vibe-coding-and-agentic-engineering, *Vibe coding and agentic engineering are getting closer than I’d like*)
- **Sources:** 1 of 106 (3 items)
- **Dated:** 2026-05-06
- **Grain of salt:** Opinion from one talk (1 source). Conflicts with his 'tools are effectively free' build habit (see Contradictions).

### SW-29. AI amplifies expertise

- **Rule:** Agents amplify existing skill; what's automated is typing code from a spec, while goals, instructions, tools, trade-offs and security stay the engineer's job.
- **Use when:** Staffing, hiring, training, or deciding who should drive agents.
- **Quote:** "AI tools amplify existing expertise." (2025-10-07-vibe-engineering, *Vibe engineering*)
- **Quote:** "The only one that’s sort of fading away is the ability to sit down and type out the code." (2026-11-29-lennys-podcast, *Lenny’s Podcast: Coding is solved—now what do we do?*)
- **Sources:** 8 of 106 (11 items)
- **Dated:** 2026-11-29
- **Grain of salt:** Opinion from a 25-year veteran (survivorship: experts tell this story). Plausible; no controlled data in the corpus.

## Models, cost and evaluation


### SW-30. Everyone needs their own benchmark

- **Rule:** Leaderboards tell you little; keep a private benchmark of your own tasks, spot-check vendor numbers, retire it when it saturates, and read what each release emphasises.
- **Use when:** Choosing or switching a model.
- **Quote:** "Everyone needs their own benchmark." (2025-06-06-six-months-in-llms, *The last six months in LLMs, illustrated by pelicans on bicycles*)
- **Quote:** "I have not checked every line of this but a loose spot-check looks accurate to me." (2025-11-18-gemini-3, *Trying out Gemini 3 Pro with audio transcription and a new pelican benchmark*)
- **Sources:** 6 of 106 (9 items)
- **Dated:** 2026-11-20
- **Grain of salt:** Opinion. His pelican test is a joke he admits correlates for reasons he can't explain; the transferable part is 'test on your own tasks'.

### SW-31. Price per task, not per token

- **Rule:** Compare models on cost per completed task; reasoning tokens, tokenizers and cache pricing make per-token prices misleading, and cheap models suit repetitive work.
- **Use when:** Model selection for a product, or a cost review.
- **Quote:** "But comparing price-per-token doesn't really make sense these days, when reasoning tokens mean that different models might use dramatically different numbers of tokens to solve the same problem." (2026-11-10-muse-ember, *Introducing Our Smallest, Most Efficient Model: Muse Ember*)
- **Quote:** "Haiku 5.5 also uses a new, less generous tokenizer." (2026-10-07-claude-haiku-5-5, *Claude Haiku 5.5*)
- **Sources:** 6 of 106 (10 items)
- **Dated:** 2026-11-17
- **Grain of salt:** Opinion plus published price data. Specific model picks rot in weeks; the method lasts.

### SW-32. Reasoning effort is a dial, not a default

- **Rule:** Spend high reasoning on debugging and multi-part code and on driving tools; turn it down for speed, and distrust 'max'.
- **Use when:** Setting effort levels for agents, builders or API calls.
- **Quote:** "It turned out that the real unlock of reasoning was in driving tools." (2025-12-31-the-year-in-llms, *2025: The year in LLMs*)
- **Quote:** "This makes me suspect that “max” is effectively useless—if it over-thinks to breaking point on a stupid SVG prompt I don’t trust it not to do the same for more interesting work." (2026-09-22-opus-and-sol-and-luna, *Claude Opus 5.5, GPT-6 Sol, GPT-6 Luna, and a new price war*)
- **Sources:** 6 of 106 (8 items)
- **Dated:** 2026-09-27
- **Grain of salt:** Anecdote: the 'max is useless' call rests on one SVG prompt. Treat as a hypothesis to test on your own tasks.

### SW-33. Hard budget caps by default

- **Rule:** Any credential or usage-billed service that can spend money gets a hard cap that errors, not a warning email; uncapped only by explicit opt-in.
- **Use when:** Wiring an API key into an agent, choosing a cloud provider, or onboarding new builders.
- **Quote:** "If a credential can spend money, set a tight budget limit." (2025-09-30-designing-agentic-loops, *Designing agentic loops*)
- **Quote:** "These need to be hard limits. Soft caps, “after $X/month, send me a warning email”, will not cut it." (2026-10-03-default-hard-budget-caps, *We’re going to need default hard budget caps on pretty much everything*)
- **Sources:** 3 of 106 (8 items)
- **Dated:** 2026-10-03
- **Grain of salt:** Opinion, consistent for 18 months. 'Most businesses prefer errors' is his expectation, not survey data; production systems may prefer degraded service over hard failure.

### SW-34. Agents are expensive; cheaper tokens raise the bill

- **Rule:** Jevons applies: as tokens get cheaper usage rises, heavy agent use beats metered API on flat plans, and companies that token-maxxed pulled back on cost.
- **Use when:** Budgeting AI spend, choosing subscription vs API, or rolling agents out company-wide.
- **Quote:** "classic Jevons paradox—as tokens get cheaper we find more intense ways to use them" (2025-12-31-the-year-in-llms, *2025: The year in LLMs*)
- **Quote:** "So tokenmaxxing went straight up and then straight back down again—because it turns out the agents are expensive." (2026-09-27-2026-in-llms-so-far, *2026 in LLMs (so far)*)
- **Sources:** 5 of 106 (6 items)
- **Dated:** 2026-10-29
- **Grain of salt:** Opinion and industry observation; Jevons is an economic pattern, not proven here. Subscription terms change often.

### SW-35. Free trials attract token fraud

- **Rule:** Free trials and promo codes on AI products get looped to run commercial workloads; plan for abuse before offering free tokens.
- **Use when:** Designing pricing, trials or free tiers for an AI product.
- **Quote:** "Claire is winding down her free trials entirely, which sadly looks like the right decision in the face of this abuse." (2026-11-20-token-fraud-is-here-and-its-bad, *Token fraud is here and it’s BAD (YouTube)*)
- **Sources:** 1 of 106 (1 items)
- **Dated:** 2026-11-20
- **Grain of salt:** Relayed anecdote from one founder (1 source). Real but thin.

### SW-36. Local models: chat yes, agents not yet

- **Rule:** Local open models are good for laptop chat and experiments (Qwen 27B is his pick) but have not handled long tool-calling agent sessions reliably.
- **Use when:** Proposals to run agents or builders on local models to save cost or for privacy.
- **Quote:** "I have yet to try a local model that handles Bash tool calls reliably enough for me to trust that model to operate a coding agent on my device." (2025-12-31-the-year-in-llms, *2025: The year in LLMs*)
- **Quote:** "But how about Qwen 3.8 27B? That’s still my favorite model to run on my own laptop—it’s just 17GB (I use this version) and somehow feels close to the leading proprietary models of 2025." (2026-11-03-qwen-can-interpret-model-weights, *Qwen 3.8 27B on my laptop can interpret model weights, too*)
- **Sources:** 4 of 106 (7 items)
- **Dated:** 2026-11-03
- **Grain of salt:** Self-reported tests. The 'not for agents' verdict is dated December 2025; the 2026 items praise local quality but don't re-test agent tool calling. Re-check before citing.

### SW-37. Code-driven visuals beat image models

- **Rule:** For diagrams, posters, UI and game assets, have a text model write the image as code so it stays editable; keep image models for photorealism.
- **Use when:** Making a diagram, infographic, slide visual or game asset.
- **Quote:** "For most of what I care about—explanatory diagrams, editable poster designs, UI components, visualizations, assets for games—code-driven images feel to me like a better bet." (2026-11-28-code-driven-ai-illustrations, *Code-driven AI illustrations are more useful than images from dedicated image models*)
- **Quote:** "If you are generating photorealistic images then dedicated image models still have their place." (2026-11-28-code-driven-ai-illustrations, *Code-driven AI illustrations are more useful than images from dedicated image models*)
- **Sources:** 2 of 106 (5 items)
- **Dated:** 2026-11-28
- **Grain of salt:** Opinion, one recent post plus a 2025 bias against image models.

## Product and strategy


### SW-38. Build what was never worth building

- **Rule:** The gain from agents is shipping projects you'd never have justified; prototype first, treat tools as nearly free, push ambition until things fail, then move to a coding agent past proof of concept.
- **Use when:** Deciding whether a side tool, internal app or experiment is worth doing.
- **Quote:** "it’s not about getting work done faster, it’s about being able to ship projects that I wouldn’t have been able to justify spending time on at all." (2025-03-11-using-llms-for-code, *Here’s how I use LLMs to help me write code*)
- **Quote:** "“Be more ambitious” has been something of a theme for the year, because the only way to find the limits of this technology is to keep on pushing them until they don’t work." (2026-09-27-2026-in-llms-so-far, *2026 in LLMs (so far)*)
- **Sources:** 4 of 106 (5 items)
- **Dated:** 2026-10-28
- **Grain of salt:** Self-reported from a prolific solo builder with no customers to support for most of it; maintenance cost of 'free' tools isn't counted.

### SW-39. The lifecycle was built for slow code

- **Rule:** When code output jumps tenfold, review, design and planning built around slow coding break; cheap builds make riskier design and once-decisive costs (two native apps) negotiable.
- **Use when:** Redesigning a team's process, review gates or roadmap for agent-era output.
- **Quote:** "The entire software development lifecycle was, it turns out, designed around the idea that it takes a day to produce a few hundred lines of code." (2026-05-06-vibe-coding-and-agentic-engineering, *Vibe coding and agentic engineering are getting closer than I’d like*)
- **Quote:** "But if it doesn’t take three months to build, maybe the design process can be a whole lot riskier because cost, if you get something wrong, has been reduced so much." (2026-05-06-vibe-coding-and-agentic-engineering, *Vibe coding and agentic engineering are getting closer than I’d like*)
- **Sources:** 6 of 106 (7 items)
- **Dated:** 2026-11-17
- **Grain of salt:** Opinion with some public data (GitHub Octoverse 2026 PR counts). The fix is open; he names the problem more than the answer.

### SW-40. Coding agents are the general agent

- **Rule:** Coding and search were the agents that worked; product-market fit came through coding agents, and personal assistants are coding agents in a friendlier hat.
- **Use when:** Choosing what kind of agent product to build or adopt.
- **Quote:** "A Claw is really just a coding agent wearing a less threatening hat." (2026-09-27-2026-in-llms-so-far, *2026 in LLMs (so far)*)
- **Quote:** "AI appears to have hit product market fit in 2026, primarily through coding agents." (2026-09-27-2026-in-llms-so-far, *2026 in LLMs (so far)*)
- **Sources:** 7 of 106 (14 items)
- **Dated:** 2026-11-24
- **Grain of salt:** Opinion and market reading. Supports building agent products on a coding-agent harness; his view is developer-centric.

### SW-41. Frontier leads don't last

- **Rule:** A best-in-world model is overtaken within months and open weights trail by about six months, so don't build a moat or a scare campaign on today's lead.
- **Use when:** Vendor lock-in decisions, or positioning a product on a single model's edge.
- **Quote:** "This means that if you market your model as world ending, to the point that a government shuts you down, it’s really bad for business!" (2026-09-27-2026-in-llms-so-far, *2026 in LLMs (so far)*)
- **Quote:** "This is the first time a (soon-to-be) open weight model has scored this highly against the frontier." (2026-10-23-kimi-k31-pro, *Introducing Kimi K3.1 Pro*)
- **Sources:** 6 of 106 (9 items)
- **Dated:** 2026-10-23
- **Grain of salt:** Market observation over two years of releases; the 'six months behind' gap is his estimate.

### SW-42. When building is easy, the idea is the bottleneck

- **Rule:** Making something that plays well is now easy; the hard part is a concept that's novel and delightful, and looking like the thing is not being good at the thing.
- **Use when:** Pitching or judging an AI-built game, app or feature.
- **Quote:** "The new challenge is coming up with concepts for games that are novel and delightful and that wouldn’t exist without AI assistance." (2026-10-28-vibe-game-development, *The October inflection point for vibe game development*)
- **Quote:** "Just because we can make something that looks like a game does not mean that we are game developers." (2026-09-27-2026-in-llms-so-far, *2026 in LLMs (so far)*)
- **Sources:** 5 of 106 (9 items)
- **Dated:** 2026-11-24
- **Grain of salt:** Self-reported, mostly games, and his view flipped within a month (see Contradictions). Transfers loosely to any product where 'works' is now cheap.

## Writing and showing the work


### SW-43. A human writes the first paragraph

- **Rule:** Open every PR or report with a short human-written summary that is your promise of what deserves the reader's time; fold the agent's long text below it.
- **Use when:** Any agent-written PR description, report or summary going to another person.
- **Quote:** "My promise to the reader is that the short opener will represent my human judgement as to what is definitely worth their time." (2026-11-09-details-summary, *Hide your slop PR descriptions behind <details><summary>*)
- **Quote:** "I want human editorial judgement." (2026-11-09-details-summary, *Hide your slop PR descriptions behind <details><summary>*)
- **Sources:** 1 of 106 (4 items)
- **Dated:** 2026-11-09
- **Grain of salt:** Self-reported practice from one post (1 source); simple and cheap to adopt.

### SW-44. LLMs check your writing; they don't write it

- **Rule:** Use models for fact-checks, spelling and grammar, never their turns of phrase; unreviewed AI output published is slop, and curation matters more as slop grows.
- **Use when:** Drafting a blog post, announcement or anything published under a person's name.
- **Quote:** "I won't let LLMs write content for my blog, but I use them for fact-checking, spelling and grammar and as an occasional thesaurus" (2026-09-17-how-to-write-with-an-llm, *How To Write With An LLM*)
- **Quote:** "My preferred definition of AI slop is AI-generated content that is published without human review." (2025-11-06-async-code-research, *Code research projects with async coding agents like Claude Code and Codex*)
- **Sources:** 5 of 106 (7 items)
- **Dated:** 2026-12-07
- **Grain of salt:** Personal taste of a writer whose blog is his brand. The 'tells' half has a cheap fix (a checklist audit, December 2026).

### SW-45. Show it, don't describe it

- **Rule:** Explain features with short demo videos and live, linkable demos, and build in public; open-sourcing invites forks you'd never have made.
- **Use when:** Launching a feature, filing a bug, or deciding how to teach people a tool.
- **Quote:** "I've decided to fix that this December through an advent calendar format: every day up to Christmas I'll be publishing a short video demonstrating a new feature of Datasette or the wider Datasette plugin ecosystem." (2026-12-01-large-csv-imports-in-datasette-datasette-advent-day-1, *Large CSV imports in Datasette (Datasette Advent Day 1)*)
- **Quote:** "As he did with wrapture, he's been publishing an extraordinarily detailed account of the project as he works on it - as part of his development process." (2026-11-21-muru, *Muru*)
- **Sources:** 5 of 106 (5 items)
- **Dated:** 2026-12-01
- **Grain of salt:** Self-reported practice from an open-source developer with a large audience, and the build-in-public quote is his praise of another developer. Reach does not transfer to a new account.

## Where they contradict themselves

- **SW-05 vs SW-08: human approval.** "I suggest treating those SHOULDs as if they were MUSTs." (2025-04-09, *Model Context Protocol has prompt injection security problems*) vs "I run in YOLO mode all the time, despite being deeply aware of the risks involved." (2025-12-31, *2025: The year in LLMs*). Recency call: the later view wins. Gate by risk (SW-05) and isolate with sandboxes (SW-06), not blanket approval.
- **SW-26 vs SW-27: read every line?.** "My golden rule for production-quality AI-assisted programming is that I won’t commit any code to my repository if I couldn’t explain exactly what it does to somebody else." (2025-03-19, *Not all AI-assisted programming is vibe coding (but vibe coding rocks)*) vs "Notably I haven’t written a single line of Rust myself here and paid almost no attention to what it was actually doing." (2025-11-09, *Reverse engineering Codex CLI to get GPT-5-Codex-Mini to draw me a pelican*). By May 2026 he says he treats agents like another team's service. Recency call: accountability stays, line-by-line review has loosened for low-stakes work.
- **SW-18 vs SW-13: spec vs goal.** "For production code my LLM usage is much more authoritarian: I treat it like a digital intern, hired to type code for me based on my detailed instructions." (2025-03-11, *Here’s how I use LLMs to help me write code*) vs "Give it a goal, give it the right tools, and watch it cook." (2026-11-24, *Three LLM inflection points in twelve months*). Recency call: with 2026 frontier models he gives goals and tools, not dictated signatures. Keep the detailed spec for production code others depend on.
- **SW-03 vs SW-23: AI checking AI.** "I like determinism but I remain deeply skeptical of “reasoning-based defenses”, aka addressing security problems with non-deterministic AI models." (2025-06-15, *An Introduction to Google’s Approach to AI Agent Security*) vs "We'll be incorporating security audits by frontier models into all of our development work going forward." (2026-09-11, *Datasette 1.0a39 and 0.65.4 security releases*). Partly reconcilable: he rejects AI as a runtime guard against attackers, but uses it offline to find bugs that humans then fix.
- **SW-04 vs SW-38: hold back or push.** "There may be systems that should not be built at all until we have a robust solution." (2025-08-15, *The Summer of Johann: prompt injections as far as the eye can see*) vs "“Be more ambitious” has been something of a theme for the year, because the only way to find the limits of this technology is to keep on pushing them until they don’t work." (2026-09-27, *2026 in LLMs (so far)*). Different targets (insecure agent products vs his own projects), but the 2026 tone is far more permissive. Recency call: push, inside a sandbox.
- **SW-28 vs SW-38: buy or build.** "I would rather hire a plumber." (2026-05-06, *Vibe coding and agentic engineering are getting closer than I’d like*) vs "Tools are effectively free." (2026-10-20, *Battle Drones—a vibe coded RTS with audio-based multiplayer*). Unresolved. Reasonable split: build throwaway personal tools, buy what others depend on.
- **SW-42: are AI-built games good?.** "you can vibe-code something that looks like a computer game, and that’s easy." (2026-09-27, *2026 in LLMs (so far)*) vs "Building games that play well is shockingly easy now." (2026-10-28, *The October inflection point for vibe game development*). He attributes the flip to a model change in October 2026 (Opus 5.5), not a mistake. Recency call: the October view.
- **SW-40: agents in 2025.** "I expect the results will be a great disappointment to most of the people who are excited about this term." (2025-01-10, *My AI/LLM predictions for the next 1, 3 and 6 years, for Oxide and Friends*) vs "I was entirely wrong about that." (2025-10-16, *Claude Skills are awesome, maybe a bigger deal than MCP*). Self-corrected in public. Treat his skeptic predictions as dated.
- **SW-06: sandboxing solved?.** "I think this year is the year we’re going to solve sandboxing." (2026-01-08, *LLM predictions for 2026, shared with Oxide and Friends*) vs "I continue to be fascinated by the challenge of safely running untrusted code." (2026-11-17, *External sandboxes for coding agents*). Prediction not confirmed by November 2026; he still calls it an open challenge.
## Off-topic, filtered

43 of 354 items left out: US politics and government wording (state privacy law, Census "Super Intelligence"); language and tool trivia with no decision attached (re.match, os.system, Python 3.15 and version policy, PostgreSQL WAIT FOR LSN, sqlite3_rsync, link rel=next, AWS emulator, Cloudflare Python Workers, Ladybird and AT Protocol impressions); dated model picks and curiosities (default models, Sonnet vs Opus, Gemini 3, compute scaling, model naming, pelican and mech results, NES emulator in weights, Qwen reading weights); lab finance and gossip (Anthropic investor figures, distillation estimate, Navier-Stokes optics, bounty size, "called it" claims); one-off takes (Sign in with ChatGPT, overlinking, decompiling games, survey wording); far predictions with no rule (Pulitzer, IP litigation over clean-room rewrites, agency and human adaptation); PSF donation ask.
