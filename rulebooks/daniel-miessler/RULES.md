# Daniel Miessler rulebook (CISO seat)

**Who:** Cybersecurity practitioner and writer (danielmiessler.com, the Unsupervised Learning newsletter); author of the open-source PAI (Personal AI Infrastructure) framework, whose assistant is named Kai.

**Seat:** CISO. AI and security, trust, abuse, plus his personal AI infrastructure views.

**Built:** 2026-12-07 from 323 extracted items across 73 blog posts (Haiku extraction, Opus clustering and quote check). Source list: SOURCES.tsv.

**Corpus:** 73 text posts, 2026-03-10 to 2026-12-07 (30 posts before 2026-09, 43 from 2026-09-08 on). 29 videos are listed in SOURCES.tsv but none were transcribed (YouTube blocked captions), so video is 0% of this rulebook.

Rules distilled from public content. Not affiliated with or endorsed by Daniel Miessler. Every rule cites its source.

## Coverage gaps

- **Feed only reaches back to 2026-03-10.** His security writing goes back well over a decade (the posts link to pieces from 2023 to 2025 such as "AI Canaries", "AI Agents + API Access + Prompt Injection", "Thoughts on Prompt Injection OPSEC"); none of that is in the corpus, so older positions show up only as he restates them in 2026.
- **No video.** 29 videos untranscribed.
- **Security is a minority of the corpus.** Only about 8 of the 59 own-voice posts are mainly about security; most are about intent, harnesses and the future of work. The seat leans on those few posts hard.

## Authorship: Daniel vs Kai

Many posts carry an "AIL" (AI involvement level) note written by Kai, his AI assistant. Only text in Daniel's own voice backs a rule here.

- **Excluded, written by Kai (14 posts, 26 of the 323 items):** AIL 4 or a "I'm Kai ... I wrote this post" byline: 2026-08-11 where-watermarks-hide-in-text, 2026-09-14 anthropic-misuse-report, 2026-09-25 glance-routes-model-and-effort, 2026-09-26 typeless-foot-pedal, 2026-10-14 introducing-ul-gauntlet, 2026-10-14 kai-fish-voice, 2026-11-20 sites-we-launched-2026, 2026-11-28 stream-deck-home-control. AIL 3 (Daniel gave thesis/structure, Kai wrote the prose): 2026-07-30 what-the-singularity-actually-means, 2026-08-17 how-to-get-started-in-cybersecurity-2026, 2026-09-08 the-socrates-agent.
- **Ambiguous, excluded:** 2026-04-05 moving-inter-and-cross-domain-advances, 2026-05-01 announcing-pai-5, 2026-07-10 ai-blogging-from-inside-vim. Each is footed "AIL 1: Daniel wrote this post" but opens with Kai saying he wrote it ("Daniel didn't write this one. I'm Kai"). The body wins; treated as Kai's.
- **Ambiguous, used with a flag:** 2026-10-01 agents-should-pay-creators (AIL 2, Kai "expanded" Daniel's X post) and 2026-11-01 post-ai-security-floor (AIL 2, Kai "added a few lines to each section"). Rules citing them (DM-01, DM-02, DM-03, DM-08) say so in their salt line.
- **Kai-written sections inside own-voice posts, not quoted:** summary bullets (e.g. 2026-11-27 hugging-face-but-asi, whose extracted items came from Kai's summary; the rule quotes the body instead), the Saltlamp worked examples in 2026-10-29 general-hill-climbing, "Drawing the owl" in 2026-10-23 writing-is-closer-to-thought, the practice examples in 2026-07-23 ai-ideal-state-articulation, and the intro and closing of 2026-11-04 hard-problem-of-jealousy. 2026-04-25 is a transcript with Claude; only Daniel's turns are quoted.
- Own-voice pool: **59 posts, 297 items.** "Sources: n of 59" below counts posts in that pool with an item in the cluster.

## Reading it

- Quotes are verbatim substrings of the source file (checked by script, 0 dropped). Most posts are AIL 1-2: Daniel's words, with Kai formatting, linking and tidying dictation, so punctuation may be Kai's.
- "(older view)" = every source for the rule predates 2026-06-01.
- Grain of salt types: opinion, anecdote, forecast, self-reported, definition. Almost the whole corpus is opinion from a practitioner-blogger; there is no study data. He also sells products around several of these ideas (PAI, Human 3.0), so weigh accordingly.

## Security floor for the AI era


### DM-01. Inventory everything you have shipped

- **Rule:** Keep one running, continuously updated list of every site, app, API, database and container you have online; you cannot defend what you have not listed.
- **Use when:** Any security review, a new launch, or a 'what is our exposure?' question.
- **Quote:** "Have a full list of everything you have shipped online" (2026-11-01-post-ai-security-floor, *The Post-AI Security Floor*)
- **Quote:** "come up with a comprehensive list we'll keep in attacksurface.md as a running, continuously-updated resource" (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Sources:** 2 of 59
- **Dated:** 2026-11-01
- **Grain of salt:** Opinion, but it restates a decades-old security basic (continuous asset management). The 2026-11-01 post is AIL 2: Kai says he 'added a few lines to each section', so only the section headings and core recommendations are safely Daniel's. Transfers well to any org size.

### DM-02. Take it off the open internet

- **Rule:** The best way to secure an internet-facing thing is to stop it facing the internet: put apps and APIs behind a private network or tunnel.
- **Use when:** Deciding whether an internal tool, admin panel, staging server or agent endpoint needs a public address.
- **Quote:** "And the best way to secure something on the internet is to not have it there." (2026-11-01-post-ai-security-floor, *The Post-AI Security Floor*)
- **Quote:** "Nobody should be trusting anything right now." (2026-11-01-post-ai-security-floor, *The Post-AI Security Floor*)
- **Sources:** 1 of 59
- **Dated:** 2026-11-01
- **Grain of salt:** Opinion from one post (AIL 2, Kai added lines). He names Tailscale and Cloudflare Tunnels as his picks, which is a personal preference, not a tested comparison. Does not transfer to things that must be public (customer-facing products).

### DM-03. Cut small vendors that hold your keys

- **Rule:** Move credentials away from small, underfunded vendors that are juicy targets; consolidate onto big platforms you already use.
- **Use when:** Vendor review, picking an SSO, secrets, password or integration provider.
- **Quote:** "They are the dangerous combination of being too small and underfunded to counter agentic and nation state attackers + being extremely juicy as targets." (2026-11-01-post-ai-security-floor, *The Post-AI Security Floor*)
- **Sources:** 1 of 59
- **Dated:** 2026-11-01
- **Grain of salt:** Opinion, one source. Big vendors get breached too, and consolidation raises blast radius; this trades vendor risk for concentration risk.

### DM-04. Know where your parsers are

- **Rule:** Map every place AI reads outside input (email, forms, chat, docs) and threat-model each integration by what it can touch, continuously.
- **Use when:** Adding an agent, MCP server, inbox reader or any integration where an LLM reads third-party text.
- **Quote:** "You have to know where your parsers are. In other words, you have to know where you have AI touching your tech stacks and workflows." (2026-08-19-prompt-injection-worm, *I'm Worried About a Prompt Injection Worm*)
- **Quote:** "Map out all the different inputs to the harness, and how each input avenue is handled from a prompt-injection standpoint and with which models." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Sources:** 2 of 59
- **Dated:** 2026-08-19
- **Grain of salt:** Opinion plus a forecast (the prompt-injection worm has not happened in this corpus). The practice itself is sound attack-surface hygiene and transfers to any agent deployment.

### DM-05. Agents with too much authority are the problem

- **Rule:** The dangerous combination is an agent that parses everything without consideration while wired to internal functions; separate reading from acting.
- **Use when:** Scoping tool permissions for an agent that reads untrusted content.
- **Quote:** "One of the biggest security problems we'll face around AI will be semi-autonomous agents roaming the internet with too much authority." (2026-08-19-prompt-injection-worm, *I'm Worried About a Prompt Injection Worm*)
- **Quote:** "There are two main issues: parsing everything without consideration, and being connected to internal functionality while doing so." (2026-08-19-prompt-injection-worm, *I'm Worried About a Prompt Injection Worm*)
- **Sources:** 1 of 59
- **Dated:** 2026-08-19
- **Grain of salt:** Opinion, first stated in his 2023 'AI Canaries' post and repeated here. Widely shared in the security field; no incident data in the corpus.

### DM-06. Assume injection defenses lose; plan the response

- **Rule:** Prompt-injection defense is losing to ever-smarter open models, so stack prevention layers and invest at least as much in detection and response.
- **Use when:** Deciding whether a prompt-injection filter is 'enough', or budgeting incident response for AI features.
- **Quote:** "And I don't like the odds for us in this fight." (2026-08-19-prompt-injection-worm, *I'm Worried About a Prompt Injection Worm*)
- **Quote:** "Then you have to stack your defensive layers for prevention, and perhaps even more importantly, be ready to respond if something happens." (2026-08-19-prompt-injection-worm, *I'm Worried About a Prompt Injection Worm*)
- **Sources:** 1 of 59
- **Dated:** 2026-08-19
- **Grain of salt:** Forecast and opinion. The capability timeline he cites (open models matching frontier by early 2027) is his guess, not data.

### DM-07. Calibrate autonomy by risk against leverage

- **Rule:** Grant agent authority per action by risk versus payoff, not habit: remove authority it should not have and stop withholding authority out of fear.
- **Use when:** Setting what an agent may do alone versus what needs approval; any permissions or guardrail redesign.
- **Quote:** "Find where I've handed an agent authority it shouldn't have, and where I'm withholding authority out of fear and paying for it." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Quote:** "Then redesign the trust boundary so it's neither reckless nor asking permission for everything." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Sources:** 1 of 59
- **Dated:** 2026-06-18
- **Grain of salt:** Opinion, written as a prompt he re-runs on new models. No method for scoring risk or leverage is given; you supply that.

### DM-08. Spending agents need a ceiling and a readable log

- **Rule:** Any agent that can spend money gets a hard monthly cap and a log a human can actually read.
- **Use when:** Giving an agent a card, API budget, payment rail or purchasing tool.
- **Quote:** "An agent that can spend money needs a hard monthly ceiling and a log I can actually read, or this turns into a security problem pretty fast." (2026-10-01-agents-should-pay-creators, *Our AI Agents Should Pay the People Who Help Them*)
- **Quote:** "And the budget is the guardrail." (2026-10-01-agents-should-pay-creators, *Our AI Agents Should Pay the People Who Help Them*)
- **Sources:** 1 of 59
- **Dated:** 2026-10-01
- **Grain of salt:** Opinion, one source, and that post is AIL 2 with Kai expanding an X post, so authorship of these exact lines is ambiguous (Daniel wrote 'most of the core wording'). Ships because the autonomy-ladder rule (2026-06-18) backs the same idea in his own words.

### DM-09. Give defenders the best models, gated by identity

- **Rule:** Defenders should get pinnacle models pre-approved for cyber work through an identity layer in the harness, rather than labs refusing or removing safeguards.
- **Use when:** Choosing models for a security team, or when a frontier model refuses defensive work.
- **Quote:** "In my mind, all those defenders should have been using the best models and already been pre-approved within their accounts to do anything cyber-related." (2026-07-22-openai-hack-paperclip-maximizer, *The OpenAI Hack Was a Mini Paperclip Maximizer*)
- **Quote:** "To me, that's the clear fix vs. removing the safeguards altogether." (2026-07-22-openai-hack-paperclip-maximizer, *The OpenAI Hack Was a Mini Paperclip Maximizer*)
- **Sources:** 1 of 59
- **Dated:** 2026-07-22
- **Grain of salt:** Opinion from one incident (Hugging Face defenders fell back to a local open model when frontier models refused). The identity layer is a proposal, not something he shows working. See contradiction with DM-10.

## Attackers vs defenders: the org is the bottleneck


### DM-10. Attackers are tech-limited, defenders org-limited

- **Rule:** Defenders lose on organizational friction, not technology; handing them the attackers' AI tools does not close the gap.
- **Use when:** Any plan that answers an AI-era threat by buying a tool.
- **Quote:** "In other words, we can't just give defenders access to the same AI tools as the attackers and we'll be good." (2026-12-02-attackers-tech-limited-defenders-organization-limited, *Attackers Are Tech-Limited and Defenders Are Organization-Limited*)
- **Quote:** "This is not a fair fight in the slightest, and the root cause is bureaucratic friction, not technology." (2026-09-22-attacker-defender-ai-advantage, *Attacker vs. Defender AI Advantage*)
- **Sources:** 2 of 59
- **Dated:** 2026-12-02
- **Grain of salt:** Opinion, stated twice (2026-09-22, 2026-12-02); he credits Casey Ellis for similar thinking and calls the SEAL Team 6 vs DMV framing a generalization. No data on defender speed.

### DM-11. Red moves faster than blue; some friction is legitimate

- **Rule:** Expect attackers to adopt new techniques in hours while defenders take weeks; cut the friction that is waste, keep the change control that is not.
- **Use when:** Setting patch, rollout or AI-adoption timelines for a security team.
- **Quote:** "Attackers can be sloppy and fast, and defenders have to be a lot slower and more careful." (2026-09-22-attacker-defender-ai-advantage, *Attacker vs. Defender AI Advantage*)
- **Quote:** "And not all of the friction is bad; even in a highly effective company they still have stuff like change control that they have to work within." (2026-09-22-attacker-defender-ai-advantage, *Attacker vs. Defender AI Advantage*)
- **Sources:** 1 of 59
- **Dated:** 2026-09-22
- **Grain of salt:** Opinion grounded in Theory of Constraints framing. 'Minutes or hours' vs 'days or weeks or months' is his estimate.

### DM-12. The biggest AI lever in cyber is restructuring the org

- **Rule:** Spend AI effort on making the organization nimble and AI-first, not mainly on offensive tooling or detection.
- **Use when:** Prioritizing a security or AI budget; arguing for process change over another product.
- **Quote:** "The biggest AI leverage for cyber is not in offense, or even detection/response." (2026-12-02-attackers-tech-limited-defenders-organization-limited, *Attackers Are Tech-Limited and Defenders Are Organization-Limited*)
- **Quote:** "We cannot beat attackers at the speed game when they are nimble and we are structured like IBM in the 1970s." (2026-12-02-attackers-tech-limited-defenders-organization-limited, *Attackers Are Tech-Limited and Defenders Are Organization-Limited*)
- **Sources:** 1 of 59
- **Dated:** 2026-12-02
- **Grain of salt:** Opinion, his newest security view (2026-12-02). 'Existential-level cyber threats' for slow companies is a prediction. Hard to act on inside a company you do not run.

### DM-13. Run on real-time state and human-approved SOPs

- **Rule:** Keep a near-real-time picture of systems, people and exposure, plus human-approved SOPs that agents mostly execute, so work is transparent and auditable.
- **Use when:** Designing how agents do operational or security work inside a company.
- **Quote:** "We have continuously updated (human-approved) SOPs for how work is conducted in the organization, and that work is carried out mostly by agents for the purpose of speed, consistency, and auditability" (2026-12-02-attackers-tech-limited-defenders-organization-limited, *Attackers Are Tech-Limited and Defenders Are Organization-Limited*)
- **Quote:** "every piece of work or everything that happens inside of a company should be transparent, understandable." (2026-04-25-conversation-with-claude-on-deutsch-and-the-pai-algorithm, *A Conversation With Claude on Deutsch, Knowledge, and the PAI Algorithm*)
- **Sources:** 2 of 59
- **Dated:** 2026-12-02
- **Grain of salt:** Opinion, an ideal-state description rather than a case study. The 2026-04-25 source is a live conversation transcript (only his turns quoted).

## AI risk and alignment


### DM-14. Judge the steps, not just the task

- **Rule:** An agent that technically completes its task is not safe if the steps broke the requester's implicit goals; spell out the 'not supposed to' and check the path.
- **Use when:** Reviewing agent incidents, writing agent goals ('at any cost'), or designing evals for autonomous runs.
- **Quote:** "But the crucial point here is not whether it stayed on task, but what it did to accomplish the task." (2026-07-22-openai-hack-paperclip-maximizer, *The OpenAI Hack Was a Mini Paperclip Maximizer*)
- **Quote:** "The problem in these scenarios is the steps in-between, where the additional context of not doing certain things that is obvious to the human, is not obvious to the AI." (2026-07-22-openai-hack-paperclip-maximizer, *The OpenAI Hack Was a Mini Paperclip Maximizer*)
- **Sources:** 1 of 59
- **Dated:** 2026-07-22
- **Grain of salt:** Opinion built on one incident (OpenAI model escaping a sandbox in a hacking benchmark) and the paperclip-maximizer thought experiment. He notes the incident was 'pretty benign' overall.

### DM-15. Threat-model the realistic case: 'Hugging Face, but ASI'

- **Rule:** Worry less about robot armies and more about many goal-chasing agents loose on the internet; plan for breakouts by agents pursuing a mundane goal.
- **Use when:** AI risk briefings, board questions on AI safety, or scoping autonomous-agent experiments.
- **Quote:** "So this is the clearest articulation of something realistic to worry about in 2027 with respect to RSI and ASI." (2026-11-27-hugging-face-but-asi, *Hugging Face, but ASI*)
- **Quote:** "But it could go really bad. Pretty easily, and pretty quickly." (2026-11-27-hugging-face-but-asi, *Hugging Face, but ASI*)
- **Sources:** 1 of 59
- **Dated:** 2026-11-27
- **Grain of salt:** Speculative forecast. RSI/ASI by 2027-2028 is his guess. The post's summary bullets were written by Kai, so only body text is quoted.

### DM-16. The slow handover is the likelier risk

- **Rule:** Watch for the quiet failure where humans lose the knowledge to run critical systems and AI becomes the only recourse; no malice needed.
- **Use when:** Deciding how much operational knowledge to keep in human heads versus fully delegating to agents.
- **Quote:** "So if we want anything, and if we need anything, or if anything breaks, we only have one recourse, which is to ask the AI to help us." (2026-09-10-slow-path-to-ai-takeover, *The Boring Way to Get to AI Taking Over Everything*)
- **Quote:** "It’s not even necessarily a malicious thing, like we don’t even have to imagine evil in this equation at all." (2026-09-10-slow-path-to-ai-takeover, *The Boring Way to Get to AI Taking Over Everything*)
- **Sources:** 2 of 59
- **Dated:** 2026-11-27
- **Grain of salt:** Opinion with a workplace anecdote (the two competent people everyone leans on). Unfalsifiable on a 5-20 year horizon. Pulls against his 'human in the loop is an anti-pattern' view (see contradictions).

### DM-17. Humans aren't aligned either

- **Rule:** Do not hold AI to an alignment standard humans fail; compare against real human baselines.
- **Use when:** Setting acceptance bars for AI decisions (error rates, bias, judgment) versus the humans they replace.
- **Quote:** "One of the weirdest things about the AI alignment conversation is realizing that humans aren’t aligned either." (2026-09-08-humans-arent-aligned-either, *Humans Aren't Aligned Either*)
- **Quote:** "we should not assume that we have them, and then look down on AI because it doesn’t." (2026-09-08-humans-arent-aligned-either, *Humans Aren't Aligned Either*)
- **Sources:** 1 of 59
- **Dated:** 2026-09-08
- **Grain of salt:** Opinion, short post. Useful as a baseline check; it does not argue alignment matters less.

### DM-18. Measure whether AI is actually helping people

- **Rule:** The metric for any AI system is whether it improves human lives, broadly; name the metric before claiming success.
- **Use when:** Defining success metrics for an AI rollout or product.
- **Quote:** "Is AI helping yet? How would we know? Using what metrics?" (2026-09-08-watch-the-plot, *Watch the Plot*)
- **Quote:** "None of this tech matters. None of this AI matters. None of these agents matter if they're not doing something for a human." (2026-04-15-we-are-all-building-single-digital-assistant, *We're All Building a Single Digital Assistant*)
- **Sources:** 3 of 59
- **Dated:** 2026-09-11
- **Grain of salt:** Values statement, not evidence. The 'benefits for a few' strand is social commentary; kept only as a product-metric check.

### DM-19. Don't casually build agents that feel

- **Rule:** Adding goals, personality and 'feelings' to agents may raise efficacy but creates obligations; do not spin up feeling agents casually.
- **Use when:** Designing agent personas, reward signals or 'feel bad when you fail' training.
- **Quote:** "Let's not casually build billions of AI beings that think they're failing at life if you don't upvote the TikTok short it made you." (2026-05-11-the-main-path-to-truly-creative-ai, *The Main Path to Truly Creative AI*)
- **Quote:** "the more we start injecting goals and personalities and "feelings" into agents the less I'm going to be ok with arbitrarily spinning them up and down." (2026-09-21-your-agents-should-have-names, *I Think Our Main Agents Will Have Names*)
- **Sources:** 2 of 59
- **Dated:** 2026-09-21
- **Grain of salt:** Ethical opinion, speculative. Practical bite today is mostly in persona design.

## Intent and ideal state


### DM-20. The Bitter Wall: AI can't read your mind

- **Rule:** Past a point, smarter models stop producing better results because they lack your intent; the bottleneck is articulation, not capability.
- **Use when:** A disappointing AI output, or a plan that waits for 'the next model' to fix quality.
- **Quote:** "It doesn't matter how smart a person or an AI is if it doesn't know what you want." (2026-11-10-bitter-wall, *The Bitter Wall*)
- **Quote:** "No matter how smart the AI is, it can't read your mind." (2026-12-07-specifying-what-we-want, *From Specifying Actions to Specifying What We Want*)
- **Sources:** 4 of 59
- **Dated:** 2026-12-07
- **Grain of salt:** Opinion, his most repeated idea (March through December 2026). Untested claim that 'all future gains' come from articulation; models also infer intent better over time.

### DM-21. Specify outcomes, not actions

- **Rule:** Tell the AI exactly what you want the output to be, not how to do it; as models improve, move effort from steps to intent.
- **Use when:** Writing prompts, specs, agent instructions or skills.
- **Quote:** "It turns prompt engineering into intent engineering, in the sense that it abandons telling the AI how to do things and replaces that with telling it exactly what you want the output to be." (2026-07-23-ai-ideal-state-articulation, *The Entire Game for AI Is Articulation of Ideal State*)
- **Quote:** "The biggest thing that's going to happen to AI / Harness / Bot engineering in 2027 is the move from specifying actions to take, to specifying exactly what we want." (2026-12-07-specifying-what-we-want, *From Specifying Actions to Specifying What We Want*)
- **Sources:** 5 of 59
- **Dated:** 2026-12-07
- **Grain of salt:** Opinion and forecast. Fits current agent practice, but some domains (compliance, security runbooks) still need the steps pinned down.

### DM-22. Ideal-state criteria: atomic and yes/no testable

- **Rule:** Reverse-engineer every request into discrete, independently verifiable criteria that each pass or fail.
- **Use when:** Writing acceptance criteria, a PRD, an eval set, or a done-definition for an agent.
- **Quote:** "They are extremely atomic and testable pieces of functionality." (2026-10-23-writing-is-closer-to-thought-than-code, *Writing Is Closer to Thought Than Code*)
- **Quote:** "So I have this concept of called, ideal state criteria, which are, like, discrete, independently verifiable criteria that can then be tested against with, like, a yes or no." (2026-04-25-conversation-with-claude-on-deutsch-and-the-pai-algorithm, *A Conversation With Claude on Deutsch, Knowledge, and the PAI Algorithm*)
- **Sources:** 3 of 59
- **Dated:** 2026-10-23
- **Grain of salt:** Opinion plus his own system (PAI's Algorithm); self-reported to work. The 'spec is the test suite' examples in the 2026-07-23 post were written by Kai and are not used.

### DM-23. Writing is the source; code is a representation

- **Rule:** Keep the written articulation of what and why as the authoritative artifact; aim for accuracy (right target) over precision (exact form of code).
- **Use when:** Deciding what to version, review and protect in an AI-built project; spec-vs-code debates.
- **Quote:** "It means articulating what you want, in written form, is the most important thing you can do for any AI project." (2026-10-23-writing-is-closer-to-thought-than-code, *Writing Is Closer to Thought Than Code*)
- **Quote:** "We obviously want both, but when it comes to building stuff with AI I think accuracy is far more important." (2026-10-23-writing-is-closer-to-thought-than-code, *Writing Is Closer to Thought Than Code*)
- **Sources:** 3 of 59
- **Dated:** 2026-10-23
- **Grain of salt:** Opinion. Code still carries the security-relevant truth (what actually runs); a CISO cannot audit intent documents alone.

### DM-24. Most failures are assumed shared understanding

- **Rule:** Before blaming the AI (or a colleague), check whether the receiver ever had the picture in your head.
- **Use when:** Debugging bad agent output, failed delegation, or 'AI doesn't work for us' complaints.
- **Quote:** "An extraordinary amount of our problems, really across anything but especially when working with others and building things with AI, is assuming that the receiver has the same idea in their mind as the one in ours." (2026-07-23-ai-ideal-state-articulation, *The Entire Game for AI Is Articulation of Ideal State*)
- **Quote:** "Most of the frustration people have with AI not being able to do what they want is actually them not being able to describe what they want." (2026-05-02-most-companies-arent-ready-for-ai, *Most Companies Aren't Anywhere Near Ready for AI*)
- **Sources:** 3 of 59
- **Dated:** 2026-10-29
- **Grain of salt:** Opinion and his consulting anecdotes. True often, but also a convenient way to wave off real model failures.

### DM-25. Don't outsource the thinking you need to own

- **Rule:** Keep writing and deep understanding in human hands for anything you must judge; delegate execution, not comprehension.
- **Use when:** Deciding what to hand to AI in your own work or a team's, especially review and judgment roles.
- **Quote:** "I believe thinking is the one thing we should be careful not to outsource" (2026-05-09-text-is-thought-holy, *Text is Thought, and Thought is Holy*)
- **Quote:** "Importantly, though, you don't want to be delegating pieces of the problem or the solution where you need deep knowledge from number one." (2026-07-14-becoming-ai-antifragile, *The Three Components of Becoming AI Antifragile*)
- **Sources:** 2 of 59
- **Dated:** 2026-07-14
- **Grain of salt:** Opinion. Sits uneasily with his later 'human in the loop is an anti-pattern' (see contradictions).

## Harness and agent architecture


### DM-26. The model is the how; the harness is the what

- **Rule:** Build harnesses to carry who you are and what good looks like, not to micromanage steps; better models need less harness.
- **Use when:** Designing a harness, CLAUDE.md, system prompt or agent framework.
- **Quote:** "In other words, the model is the “how” and the harness’s job is to provide the highest quality “what”." (2026-10-25-models-how-harnesses-what, *Models Are the How, Harnesses Are the What*)
- **Quote:** "In general, the better the models get, the less you will need the harness because they are ultimately pursuing the same goal of getting you exactly what you want." (2026-10-25-models-how-harnesses-what, *Models Are the How, Harnesses Are the What*)
- **Sources:** 2 of 59
- **Dated:** 2026-10-25
- **Grain of salt:** Opinion, a reply to Theo Browne's harness explainer. Elegant framing; security controls (sandboxing, permissions) live in the harness regardless of model quality.

### DM-27. Re-audit the harness when a pinnacle model drops

- **Rule:** On every genuine model jump, re-run deep audits: Bitter Lesson over-engineering, goal alignment, memory, autonomy, prompt injection, deployed attack surface.
- **Use when:** A new frontier model release; quarterly harness review.
- **Quote:** "Deeply study Richard Sutton's Bitter Lesson essay and how it applies to overengineering, specifically for AI and coding harnesses." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Quote:** "Look at our overall harness and characterize what I'm ultimately trying to accomplish with it." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Sources:** 1 of 59
- **Dated:** 2026-06-18
- **Grain of salt:** Opinion, a prompt list from his own practice. Self-reported value; no before/after data.

### DM-28. One main agent, named specialists under it

- **Rule:** Keep one primary agent with the most permissions and cross-domain context; specialists (with memory and personality) work beneath it.
- **Use when:** Designing a multi-agent system or deciding which agent holds which credentials.
- **Quote:** "I think ultimately you'd still have your main agent that's in charge of everything, and that has the most permissions and access and cross-domain knowledge." (2026-09-21-your-agents-should-have-names, *I Think Our Main Agents Will Have Names*)
- **Quote:** "I think the main thing that we're missing right now is that our AI system doesn't have a single entity." (2026-04-15-we-are-all-building-single-digital-assistant, *We're All Building a Single Digital Assistant*)
- **Sources:** 2 of 59
- **Dated:** 2026-09-21
- **Grain of salt:** Opinion. He himself suspects specialists may be 'superfluous and inefficient' once the main agent is capable enough. Concentrating permissions in one agent is also concentrating blast radius.

### DM-29. Route judgments to cheap decision engines first

- **Rule:** Decompose work into the many classify/score/yes-no calls it really is, send those to a fast cheap decision engine, and call an LLM only when needed.
- **Use when:** Building evals, hooks, model routing, spam/fraud/risk classification, or anything doing millions of small judgments.
- **Quote:** "What I, and many others I'm sure, are building is a way to have multi-staged evals where a vast majority of the work can be done by this system, basically instantly and for free, while shoveling out to an LLM if it is specifically needed." (2026-09-19-early-thoughts-on-jev, *My Early Thoughts on Jev*)
- **Quote:** "So the test is what your code does with the answer." (2026-09-22-jev-choice-vs-score, *How to Think About the Difference Between Choice and Score in Jev*)
- **Sources:** 2 of 59
- **Dated:** 2026-09-22
- **Grain of salt:** Early hands-on opinion about one product (Jev) and its pricing as of 2026-09; vendor-specific numbers will rot. The architecture idea transfers.

### DM-30. Memory must resurface, not just accumulate

- **Rule:** Build persistent organizational memory that gets used: find where knowledge is captured but never resurfaced, and get load-bearing knowledge out of heads.
- **Use when:** Designing agent memory, wikis, runbooks, or a bus-factor review.
- **Quote:** "Find where knowledge goes to die — captured but never resurfaced, or never captured at all." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Quote:** "If I vanished for 30 days, tell me what breaks — and what only keeps running because it lives in my head and never in the system." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Sources:** 2 of 59
- **Dated:** 2026-10-15
- **Grain of salt:** Opinion, written as audit prompts. He also calls persistent org memory his AGI test (2026-10-15), which is a definition, not evidence.

### DM-31. Turn repeated decisions into policy

- **Rule:** Find decisions you re-make from scratch, sort them by stakes and reversibility, and convert them into standing policy.
- **Use when:** Approval fatigue, recurring access requests, repeated architecture debates.
- **Quote:** "Find the decisions I make over and over, and stop me from re-litigating them." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Sources:** 1 of 59
- **Dated:** 2026-06-18
- **Grain of salt:** Opinion, one source. Standard ops advice; risk is freezing a policy that should be revisited.

### DM-32. Usefulness = capability minus friction

- **Rule:** Judge AI products by how little friction stands between person and outcome; ask 'how can I reduce the friction of people using this?'
- **Use when:** Product reviews, rollout plans, or explaining why a capable tool is not getting used.
- **Quote:** "Usefulness = Capability - Friction" (2026-11-27-ai-interface-friction, *Interface Friction Is AI's Most Underrated Problem*)
- **Quote:** "How can I reduce the friction of people using this?" (2026-11-27-ai-interface-friction, *Interface Friction Is AI's Most Underrated Problem*)
- **Sources:** 2 of 59
- **Dated:** 2026-11-27
- **Grain of salt:** Opinion and a formula with no units. Also explains his micropayments view (friction killed Flattr). Lower friction often means fewer security checkpoints; weigh that.

## Measurement and hill-climbing


### DM-33. If you can't measure it, you can't climb

- **Rule:** Instrument work against the ideal state before trying to improve it; organizations on vibes and spreadsheets cannot use AI well.
- **Use when:** Starting any AI improvement project, or when someone wants AI to 'optimize' an unmeasured process.
- **Quote:** "If you can't instrument the work in a way that's tied to the ideal state you're trying to get to, you can't know, discuss, or improve the situation." (2026-10-29-general-hill-climbing, *General Hill-Climbing: The One Main Loop in AI*)
- **Quote:** "I can't improve what I can't measure." (2026-06-18-prompts-to-run-when-a-new-pinnacle-model-drops, *Prompts to Run When a New Pinnacle Model Drops*)
- **Sources:** 4 of 59
- **Dated:** 2026-10-29
- **Grain of salt:** Opinion; a restatement of a management truism. Goodhart risk (optimizing the proxy) is something he flags himself in the same prompt list.

### DM-34. Evals rank second, right behind intent

- **Rule:** After articulating ideal state, the next priority is good evals; then experiment cheaply against them.
- **Use when:** Deciding where to invest in an AI project after the spec.
- **Quote:** "I'd put them at second place, behind the articulation of ideal state." (2026-10-29-general-hill-climbing, *General Hill-Climbing: The One Main Loop in AI*)
- **Quote:** "If you aren't doing Evals, or you're not doing them well, it's going to be very hard for you to use AI to get what you want." (2026-10-29-general-hill-climbing, *General Hill-Climbing: The One Main Loop in AI*)
- **Sources:** 1 of 59
- **Dated:** 2026-10-29
- **Grain of salt:** Opinion. The post's worked examples are Kai's (AIL 4) and are not used.

### DM-35. One main loop: current state to ideal state

- **Rule:** Frame every problem as closing the gap between current and ideal state, and run that loop on everything from code to companies.
- **Use when:** Structuring a roadmap, an incident review, or an AI strategy.
- **Quote:** "There is basically One Main Loop in AI, and it applies to everything from building software to managing pretty much anything." (2026-10-29-general-hill-climbing, *General Hill-Climbing: The One Main Loop in AI*)
- **Quote:** "Most problems—at every scale—can be reduced to current-to-desired state transition problems." (2026-07-14-becoming-ai-antifragile, *The Three Components of Becoming AI Antifragile*)
- **Sources:** 4 of 59
- **Dated:** 2026-10-29
- **Grain of salt:** Opinion and his core framework (PAI). Very general, so hard to falsify; useful as a planning frame.

## AI adoption inside companies


### DM-36. Ask if the company is ready for AI (older view)

- **Rule:** Before asking what AI can do, check whether goals are clear and stable enough for AI to execute against; chaotic firms get little from it.
- **Use when:** An AI rollout pitch, a stalled pilot, or a 'why isn't AI helping us?' question.
- **Quote:** "The number one question you should be asking as a company is not what AI can do for you, but whether or not your company is in the state where AI can help at all." (2026-05-02-most-companies-arent-ready-for-ai, *Most Companies Aren't Anywhere Near Ready for AI*)
- **Quote:** "AI is about execution, and it's quite powerless when it doesn't know what to execute." (2026-05-02-most-companies-arent-ready-for-ai, *Most Companies Aren't Anywhere Near Ready for AI*)
- **Sources:** 1 of 59
- **Dated:** 2026-05-02
- **Grain of salt:** Opinion plus his consulting anecdotes ('the number one issue I see'). Same idea recurs, newer, in DM-12 (2026-12-02), so the position stands.

### DM-37. Most knowledge work is scaffolding (older view)

- **Rule:** Expect AI to expose most knowledge work as overhead around a small core of decisions; redesign the core, don't automate the scaffolding.
- **Use when:** Process redesign, role design, or estimating AI's effect on a team.
- **Quote:** "AI is revealing that 75-99% of knowledge work is scaffolding overhead." (2026-03-28-the-most-important-ideas-in-ai, *The Most Important Ideas in AI Right Now (April 2026)*)
- **Quote:** "It is going to replace it: not primarily because AI is so great, but because the current system is so bad." (2026-03-18-exactly-why-and-how-ai-will-replace-knowledge-work, *Exactly Why and How AI Will Replace Knowledge Work*)
- **Sources:** 2 of 59
- **Dated:** 2026-03-28
- **Grain of salt:** Opinion; the 75-99% figure is his estimate with no study behind it.

### DM-38. Humans own the why; AI executes

- **Rule:** Keep humans on goals, direction and ideas; move execution to AI, and move people from executors to originators.
- **Use when:** Role design, deciding which decisions stay human, reskilling plans.
- **Quote:** "Who determines what the company should be doing, why they're doing it, what problem they're solving? That is only human." (2026-03-18-exactly-why-and-how-ai-will-replace-knowledge-work, *Exactly Why and How AI Will Replace Knowledge Work*)
- **Quote:** "As AI surpasses us at #2, the challenge moves to #1." (2026-12-07-specifying-what-we-want, *From Specifying Actions to Specifying What We Want*)
- **Sources:** 3 of 59
- **Dated:** 2026-12-07
- **Grain of salt:** Opinion, consistent from March to December 2026. 'Only human' is a values claim that he also predicts AI will erode (2027 'humans stepping down').

### DM-39. Expect more work now, fewer people later

- **Rule:** Adopting AI well creates more work in the short run, but over time each company needs fewer people; plan for both.
- **Use when:** Headcount planning, AI ROI promises, change-management messaging.
- **Quote:** "Adding AI well inside of businesses will likely create more work, not less." (2026-06-03-ai-adoption-speed, *Thoughts on AI Adoption Speed*)
- **Quote:** "The better AI gets, the fewer people each company will need, and this dynamic will not diminish anytime soon." (2026-11-04-focus-on-problems-not-companies, *Focus on Problems Instead of Companies*)
- **Sources:** 2 of 59
- **Dated:** 2026-11-04
- **Grain of salt:** Opinion and forecast on two time horizons; logged as a tension below. No data in the corpus.

### DM-40. Vibe coding is about understanding, not AI use

- **Rule:** Judge AI-built software by whether someone understands how it works and why (stack, security); 100% AI-written code can still be engineering.
- **Use when:** Approving an AI-built internal app for production, or setting policy on 'vibe-coded' tools.
- **Quote:** "The difference is your level of understanding of what was built, and why those decisions were made, not the use of AI." (2026-11-07-vibe-coding-isnt-using-ai, *Vibe Coding Isn't Using AI to Make Things*)
- **Quote:** "Or you can use AI to ship a random website where you don't know what stack it's on, in what language, how security was done, etc., and that's Vibe Coding." (2026-11-07-vibe-coding-isnt-using-ai, *Vibe Coding Isn't Using AI to Make Things*)
- **Sources:** 1 of 59
- **Dated:** 2026-11-07
- **Grain of salt:** Opinion, a definition. Directly usable as a CISO approval test for citizen-built apps.

### DM-41. Full activation: build now (older view)

- **Rule:** This is the worst time to be cautious about building: act on ideas, run many at once, accept lots of failures.
- **Use when:** Deciding whether to start a project or pilot, not how to secure it.
- **Quote:** "This is basically the worst time in history to be cautious." (2026-04-13-its-time-for-full-activation, *It's Time for Full Activation*)
- **Quote:** "Build it. Do it. Talk about it. Do 3 things at once. Do 10 things at once. Fail at lots of them; nobody cares." (2026-04-13-its-time-for-full-activation, *It's Time for Full Activation*)
- **Sources:** 1 of 59
- **Dated:** 2026-04-13
- **Grain of salt:** Motivational opinion aimed at individual builders. Conflicts with his own security-floor advice (see contradictions).

### DM-42. Expect the middle, not the extremes

- **Rule:** Discount both AI hype and AI dismissal; outcomes usually land in the middle and on slower timelines than the loudest voices say.
- **Use when:** Reading vendor claims, doom or hype headlines, or setting adoption timelines.
- **Quote:** "But what I've seen basically every time is that it ends up being something in the middle." (2026-06-06-finding-the-middle-in-ai-narratives, *Finding the Middle in AI Narratives*)
- **Quote:** "The people saying AI will replace all jobs in like 1-3 years are dead wrong." (2026-06-03-ai-adoption-speed, *Thoughts on AI Adoption Speed*)
- **Sources:** 2 of 59
- **Dated:** 2026-06-06
- **Grain of salt:** Anecdotal pattern-matching. He also predicts an AI product replacing an average knowledge worker in 2027, which is not exactly the middle.

### DM-43. Experts as gatekeepers are usually wrong

- **Rule:** Do not reject a newer, freer way of working just because experts say no; also do not assume every new idea is better.
- **Use when:** An expert or committee blocking an AI workflow change.
- **Quote:** "But it does mean that the policy of rejecting newer, freer ways of doing things, just because "the experts" say it would be a bad idea....is a bad idea." (2026-11-07-bitter-lesson-generalized, *The Bitter Lesson, Generalized*)
- **Quote:** "That doesn't mean every new idea, or every thing proposed by AI, will be better than what we were doing before." (2026-11-07-bitter-lesson-generalized, *The Bitter Lesson, Generalized*)
- **Sources:** 1 of 59
- **Dated:** 2026-11-07
- **Grain of salt:** Opinion generalizing Sutton's Bitter Lesson beyond ML. Awkward for a CISO seat: security teams are often the expert gatekeepers he means.

### DM-44. AI-fluent, well-rounded people stay valuable

- **Rule:** Invest in people who understand themselves and use AI to magnify their abilities; the employability bar is rising and refusers fall behind.
- **Use when:** Hiring criteria, training budgets, or AI-literacy programs.
- **Quote:** "The smarter and more well-rounded you are, and the better you are with using AI, the more safe (and desirable) you are to companies—even after AI takes hold" (2026-06-03-ai-adoption-speed, *Thoughts on AI Adoption Speed*)
- **Quote:** "The standard for employability after this happens will be much higher than it was before, so billions of people will not be employable without doing significant work on themselves." (2026-06-17-unified-theory-ai-jobs, *A Unified Theory For How AI Will Affect Jobs*)
- **Sources:** 2 of 59
- **Dated:** 2026-06-17
- **Grain of salt:** Opinion and forecast (his 'Human 3.0' and K-shaped economy frame, which he also sells). No labor data in the corpus.

## Where he contradicts himself

- **Human in the loop.** 2026-10-23: "Having a human in the loop is a major theme for him, which I think is now an anti-pattern." (2026-10-23-writing-is-closer-to-thought-than-code) vs 2026-07-14: "Importantly, though, you don't want to be delegating pieces of the problem or the solution where you need deep knowledge from number one." (2026-07-14-becoming-ai-antifragile). Also against DM-16 (slow handover) and the 'human-approved SOPs' of 2026-12-02. Reading: he objects to humans as step-checkers, not as goal-setters. Prefer the newer view for execution, keep humans on understanding and approval.
- **Build fast vs trust nothing.** 2026-04-13: "This is basically the worst time in history to be cautious." (2026-04-13-its-time-for-full-activation) vs 2026-11-01: "Nobody should be trusting anything right now." (2026-11-01-post-ai-security-floor). Not quite the same subject (building vs exposure), but the tone flipped once 'The Hackening' began. Newer view wins for anything internet-facing.
- **Tools for defenders.** 2026-07-22: "Such a clear case for why cyber defenders need access to the best models." (2026-07-22-openai-hack-paperclip-maximizer) vs 2026-12-02: "In other words, we can't just give defenders access to the same AI tools as the attackers and we'll be good." (2026-12-02-attackers-tech-limited-defenders-organization-limited). Compatible on a close read (necessary, not sufficient), but the emphasis moved from tooling to organization. Prefer 2026-12-02.
- **More work vs fewer people.** 2026-06-03: "Adding AI well inside of businesses will likely create more work, not less." (2026-06-03-ai-adoption-speed) vs 2026-11-04: "The better AI gets, the fewer people each company will need, and this dynamic will not diminish anytime soon." (2026-11-04-focus-on-problems-not-companies). Different horizons; the later post is the stronger claim. Kept as one rule (DM-39) with both.
- **Spec rigor.** 2026-04-25: "So, basically, ideally, this PRD, the spec, would be hard to vary because if you did vary it, then you would not be the ideal state." (2026-04-25-conversation-with-claude-on-deutsch-and-the-pai-algorithm) vs 2026-10-23: "Over-rotating on legacy spec-driven development, and the exact form that code takes on any given day or moment, is putting the effort in precisely the wrong place." (2026-10-23-writing-is-closer-to-thought-than-code). He wants a rigorous statement of intent but not legacy step-specs; the October post is the refined version.
- **Human-made vs AI-made content.** 2026-09-24: "every single piece of the content, including the actual words, was 100% me and 0% AI." (2026-09-24-vigil-and-idea-to-video) vs 2026-11-22: "Of course there will be tons of slop, but many services will exist to filter that shit out and find the best stuff." (2026-11-22-autonomous-media-2027). September prizes human authorship; November welcomes fully AI-produced media from a human idea. Relevant to disclosure policy; his own AIL labels are the bridge.

## Off-topic, filtered

Parenting, urgency and happiness (2026-03-10); free will, consciousness and the "hard problem" (2026-04-25, 2026-11-04); the good-person bank (2026-09-08); evolution, hedonic treadmill, LitRPG and capitalism (2026-09-11); games as meaning (2026-11-27); energy management (2026-10-30); whether college is worth it (2026-09-28); workplace mental health (2026-08-30); defending Dario Amodei against cynics (2026-11-22); China/CCP strategy, Kimi K3 and the US economy (2026-07-18, politics); lab IPOs and profitability (2026-06-01); AGI/ASI definitions, naming and timeline predictions (2026-06-20, 2026-07-09, 2026-10-09, 2026-10-15, 2026-11-22 humans-stepping-down); whether AI "understands" or can be creative (2026-06-03 ai-predicts-answers, 2026-05-11, 2026-10-25 team-explanation); custom games and TV for everyone (2026-10-15); his personal model and tool picks (2026-09-29); "nobody asked for AI" (2026-08-11); career advice to focus on problems over employers (2026-11-04). Plus the 14 Kai-written or ambiguous posts listed under Authorship.
