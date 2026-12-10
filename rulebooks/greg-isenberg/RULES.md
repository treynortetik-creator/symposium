# Greg Isenberg rulebook

**Who:** Host of the Startup Ideas Podcast; runs Late Checkout, a holding company of several businesses (a design agency, IdeaBrowser.com, and a team that sets up company brains and agents for 30+ person companies, per his X post of 2026-12-05).

**Seat:** CSMO (startup ideas, distribution, marketing, community, AI-era small businesses), beside the Hormozi and Saraev rulebooks.

**Corpus:** 171 sources with extracted items: 73 YouTube transcripts (Whisper audio, no speaker labels) and 98 X posts. 437 items (144 + 153 from video, 140 from X). Dates 2025-01-31 to 2026-12-06; 76% of video items and all X items are from 2026. X post ids are the post URL. Source list: SOURCES.tsv.

**Built:** 2026-12-07 (Haiku extraction, Opus clustering and verification).

Rules distilled from public content. Not affiliated with or endorsed by Greg Isenberg. Every rule cites its source.

**Reading it.** "Sources" = how many of the 171 sources had an item in this cluster: a proxy for how often he says it, not proof it works. Every quote was checked as a verbatim substring of its source file on 2026-12-07 (Whisper transcription, so wording is his but punctuation and model names are the transcriber's). Many episodes have a guest and the transcripts carry no speaker labels: every video quote below was read in context and kept only when the line is plausibly his (intro monologue, solo episode, or him summarizing); rules lean on his X posts wherever they say the same thing.

**Standing grain of salt (applies to every rule).** He sells what he preaches: an agency that sets up agents for companies, IdeaBrowser, sponsor reads, and funds, courses and communities. "Build an audience", "start with services", "sell AI employees" and "this will create 1,000 millionaires" are also his funnel. Nearly everything here is his opinion; the corpus has almost no data and no failure cases. His idea lists ("13 businesses", "47 more you could build") are speculative and labelled opinion.


## Distribution and marketing


### GI-01. Distribution first, product second

- **Rule:** Build the audience before the product; AI made building cheap, so attention is the scarce part.
- **Use when:** Someone wants to ship first and "figure out marketing later", or a launch met silence.
- **Quote:** "So it's distribution first, product second, always." (YeoGehNsrLc, *Stop Vibe Coding. Start Getting Customers.*)
- **Quote:** "The most AI proof thing you can build right now is probably an audience (with AI agents)" (https://x.com/gregisenberg/status/2125589710860882313, *X post, 2026-11-25*)
- **Sources:** 5 of 171
- **Dated:** 2026-11-25
- **Grain of salt:** Opinion from a man whose business is an audience. True for consumer and prosumer launches; weaker for enterprise sales, where a named buyer and a pilot matter more than followers.

### GI-02. Audience, community, product (the ACP funnel)

- **Rule:** Grow an audience, gather it into a community, ask it what it needs, then build that fast.
- **Use when:** Sequencing a new product or internal tool rollout; deciding what to build next.
- **Quote:** "This is something I call the ACP funnel, audience, community, product." (bQPU6UJ4iCw, *13 Businesses for the Age of AI*)
- **Quote:** "They ask that audience what they need and then they go and build it in a weekend, 24 hours, 72 hours, a few days." (YeoGehNsrLc, *Stop Vibe Coding. Start Getting Customers.*)
- **Sources:** 3 of 171
- **Dated:** 2026-10-06
- **Grain of salt:** Opinion; his own model, and the community stage is something he sells. "Build it in a weekend" assumes a small product.

### GI-03. Borrow trust that already exists

- **Rule:** Reach customers through people who already have their trust: creators, niche newsletters, and the agencies already selling into the niche.
- **Use when:** Choosing a first channel; a new product has no audience of its own.
- **Quote:** "The size of the audience matters less to me honestly than whether the people in it need what you're selling." (84q4WA3kA8Q, *Meta Muse AI Connectors: The App Store for AI?*)
- **Quote:** "In the early days, your first customer is often the person already selling into the niche." (MNNfat_QP0E, *Cloudflare will make 1000+ AI millionaires*)
- **Sources:** 3 of 171
- **Dated:** 2026-09-24
- **Grain of salt:** Opinion. His "buy a 10,000-subscriber newsletter for $5-20K" price is his number, not checked.

### GI-04. Learn marketing is the new learn to code

- **Rule:** Builders should learn marketing the way they once learned to code; the marketer who can wire agents is now the scarcer hire.
- **Use when:** Planning skills, hires or training for an AI team; a technical team that ships but can't get users.
- **Quote:** "Learn marketing is the new learn to code." (6DT8Cy2rnd0, *New ChatGPT, Claude Whiteboards, Google Carbon: LIVE reaction*)
- **Quote:** "i think we've reached the point where the cracked marketer is more in demand than the cracked engineer" (https://x.com/gregisenberg/status/2118867930113057131, *X post, 2026-11-07*)
- **Sources:** 8 of 171
- **Dated:** 2026-11-20
- **Grain of salt:** Opinion, no hiring data. He also says "the wealthiest people will be marketers over the next 10 years", a prediction. Marketing is his trade.

### GI-05. Taste is the scarce input

- **Rule:** AI makes average output nearly free, so taste and looking different decide what gets noticed.
- **Use when:** Judging AI-made content, decks, UI; choosing between "good enough" and distinct.
- **Quote:** "Taste matters more now than ever because AI is about to make average marketing just unbelievably cheap." (8ZC1G1ezN5o, *Marketing Engineer: The $1M Job with AI Agents*)
- **Quote:** "Most software looks the same, so anything that looks different gets noticed, shared and remembered." (https://x.com/gregisenberg/status/2106468325920305295, *X post, 2026-10-03*)
- **Sources:** 7 of 171
- **Dated:** 2026-10-15
- **Grain of salt:** Opinion; widely shared view, unfalsifiable as stated. "Taste" is never defined in the corpus.

### GI-06. Human ideas first, AI cleanup second

- **Rule:** Write the real points yourself and give the model references; use AI to polish and to strip generic patterns, not to originate.
- **Use when:** Any AI-assisted writing, creative or brand asset.
- **Quote:** "You have a human set of ideas first, and then you have AI cleanup second, which is different than how a lot of people today are creating content." (9_SZFIW7tus, *5 GitHub Repos: Kill AI Slop, Go Viral, Make Money*)
- **Quote:** "I don't believe that you can get great creative out of Argonne unless you give it references." (jEOUUAPC1sc, *Make cool things with AI that people buy (Gemini 4 Argon)*)
- **Sources:** 3 of 171
- **Dated:** 2026-10-15
- **Grain of salt:** Anecdote from his own use. Consistent with common practice; no comparison data.

### GI-07. One long piece, many formats, run by an agent

- **Rule:** Record one long piece, then have an agent pipeline turn it into posts, clips, playbooks and pages.
- **Use when:** Planning a content engine; a team that makes one-off assets.
- **Quote:** "So this is about doing long form content and then turning that into a tsunami of different formats." (G3i2k6DdI0o, *Claude Fable 5.2: How I'd Make Money With It*)
- **Quote:** "You give your Grok Bot the creators you love, hooks you’ve saved, fav newsletters, and it’ll find what’s working, write script, cut your edit and publish the video:" (https://x.com/gregisenberg/status/2123179348467278293, *X post, 2026-11-18*)
- **Sources:** 5 of 171
- **Dated:** 2026-11-18
- **Grain of salt:** Opinion and demo. Volume without GI-05 taste is how you get slop; he says so himself.

### GI-08. Run a trend machine

- **Rule:** Have agents watch your niche on a schedule for rising keywords and gaps, and act on them before others do.
- **Use when:** Setting up recurring research; picking content or feature topics.
- **Quote:** "Everyone should be creating machine systems around finding trends, acting on trends, and ones that they believe that they can add value to." (b3tMAOFB71o, *8 Businesses for the AI Age*)
- **Quote:** "1. Set up a weekly routine where your Grok Bot finds a keyword in your space that’s rising month over month (Louise connects hers to vidIQ)" (https://x.com/gregisenberg/status/2123218699721011305, *X post, 2026-11-19*)
- **Sources:** 3 of 171
- **Dated:** 2026-11-19
- **Grain of salt:** Opinion. Trend-chasing is survivorship-prone: we hear about the early trend that paid, not the dozen that didn't.

### GI-09. Earn AI answers with substance, not tricks

- **Rule:** To get cited by AI assistants, publish clear, direct answers and deliver on promises; "GEO" tricks decay.
- **Use when:** Anyone pitching AI-search optimization; writing public docs or landing pages.
- **Quote:** "It's all about getting citation-worthy content." (YeoGehNsrLc, *Stop Vibe Coding. Start Getting Customers.*)
- **Quote:** "So having the right product and delivering it when you said you would is a lot harder to copy." (nRl-7Yhmbog, *The 9 Stages of AI Agent Adoption, Explained*)
- **Sources:** 3 of 171
- **Dated:** 2026-10-21
- **Grain of salt:** Opinion. His 2025 claim that good SEO is all you need for LLM answers (gWNFna6fgS8) is older and not re-checked.

### GI-10. The tool is the marketing

- **Rule:** Ship a free tool that gives instant value, and show the result before asking for an email.
- **Use when:** Designing a lead magnet, a demo, an internal pilot that must win adoption.
- **Quote:** "And I really do believe the tool is the marketing." (YeoGehNsrLc, *Stop Vibe Coding. Start Getting Customers.*)
- **Quote:** "So if I was building this, I'd let them see the result before asking for their email." (rkK8ZyzYyEA, *8 GitHub Repos To Go Viral and Make Money*)
- **Sources:** 3 of 171
- **Dated:** 2026-10-08
- **Grain of salt:** Opinion; a long-standing growth tactic, not new evidence.


## Selling


### GI-11. Do the work before you pitch

- **Rule:** Replace cold outreach with something finished: a demo site, a video, a screenshot of what AI says about them today.
- **Use when:** Outbound sales; getting an internal stakeholder to care.
- **Quote:** "I think this whole idea around instead of cold email, cold outreach, do things for people." (rkK8ZyzYyEA, *8 GitHub Repos To Go Viral and Make Money*)
- **Quote:** "You're not selling the future. You're selling the screenshot." (MNNfat_QP0E, *Cloudflare will make 1000+ AI millionaires*)
- **Sources:** 3 of 171
- **Dated:** 2026-11-20
- **Grain of salt:** Opinion. Spec work costs time per prospect; no conversion numbers given.

### GI-12. Nobody wants "AI-powered"

- **Rule:** Sell the problem gone (or "an AI employee"), never the AI; "AI-powered" copy signals you don't get the buyer.
- **Use when:** Writing positioning, landing copy, internal launch notes.
- **Quote:** "Truth is, no one wants AI powered products!" (https://x.com/gregisenberg/status/2117285611992215992, *X post, 2026-11-02*)
- **Quote:** "Yeah, so my big takeaway from this is you're selling an AI employee, you're not selling an AI agent." (BI-MNjm1tTQ, *The $1M+ Solo AI Agent Business (Full Course)*)
- **Sources:** 2 of 171
- **Dated:** 2026-11-02
- **Grain of salt:** Opinion and copywriting folk wisdom. Note the tension: "AI employee" is itself an AI label.

### GI-13. Write the deck for the person who wasn't on the call (single source)

- **Rule:** Proposals get forwarded; write them so the absent decision-maker understands why.
- **Use when:** Any proposal, brief or follow-up after a meeting.
- **Quote:** "Write the deck for the person who wasn't on the call." (rkK8ZyzYyEA, *8 GitHub Repos To Go Viral and Make Money*)
- **Sources:** 1 of 171
- **Dated:** 2026-10-08
- **Grain of salt:** Opinion, said once. Sound practice; not a recurring theme for him.


## Choosing what to build


### GI-14. Sell to Main Street, not San Francisco

- **Rule:** The bigger AI opportunity is boring local businesses and SMBs, not AI-savvy startups.
- **Use when:** Picking a market or a first customer segment.
- **Quote:** "While everyone is selling AI agents to AI-pilled people in San Francisco, there's a way bigger opportunity to sell AI agents to Main Street businesses." (HKNpCwG3nlc, *The $1,000/hour 1-person AI business*)
- **Quote:** "I think bringing AI to Main Street businesses might be one of the biggest business opportunity of the next 10 years." (https://x.com/gregisenberg/status/2114788328868544908, *X post, 2026-10-26*)
- **Sources:** 5 of 171
- **Dated:** 2026-11-02
- **Grain of salt:** Opinion. SMBs churn and buy slowly; no data on margins or retention in the corpus.

### GI-15. One industry, one agent business

- **Rule:** Pick one niche (dentists, bookkeepers) and build the agents that do their work, so they never have to learn AI.
- **Use when:** Scoping an agent product; tempted to build a horizontal platform.
- **Quote:** "Pick a niche like dentists and build the AI agents for them so they don’t have to figure any of it out." (https://x.com/gregisenberg/status/2121258621816230032, *X post, 2026-11-13*)
- **Quote:** "Because I really do believe that selling AI employees Grokbot for XYZ is one of the biggest opportunities right now." (67BmkptgTms, *The $1M+ Solo Grok Bot Business (Full Course)*)
- **Sources:** 4 of 171
- **Dated:** 2026-11-13
- **Grain of salt:** Opinion; his agency sells this exact service.

### GI-16. Filter ideas by the shape of the work

- **Rule:** Prefer work someone already pays for, that repeats, has an obvious unit and a clear definition of "correct"; for agent resources, what agents need badly, often and reliably.
- **Use when:** Ranking a list of ideas or automation targets.
- **Quote:** "The first filter I would use is, does someone actually pay for the work already?" (e7s7jRgHWsg, *Take Upwork jobs, let AI do them (Astra etc). It's absurd.*)
- **Quote:** "what resource does an agent need badly enough and often enough and reliably enough to pay for?" (MNNfat_QP0E, *Cloudflare will make 1000+ AI millionaires*)
- **Sources:** 4 of 171
- **Dated:** 2026-09-23
- **Grain of salt:** Opinion, but the most falsifiable thing he offers: each filter can be checked before building.

### GI-17. Services first, then software

- **Rule:** Do one annoying job by hand (with agents) for a few paying clients, or sell a paid audit, then productize the repeated parts.
- **Use when:** Deciding whether to build the product now or learn the workflow first.
- **Quote:** "I think the biggest outcomes are going to come from this, but I do think that I would start with services first." (8ZC1G1ezN5o, *Marketing Engineer: The $1M Job with AI Agents*)
- **Quote:** "Take one annoying job and do it with agents." (ZT4mpjx0JnE, *$5T opportunity: AI Roll Ups*)
- **Sources:** 5 of 171
- **Dated:** 2026-09-28
- **Grain of salt:** Opinion and his agency's own path. Services can trap you (see GI-37 on utilization); he gives no rule for when to stop.

### GI-18. Find the food-truck version

- **Rule:** Before committing, run the cheapest pilot: one city, one supplier, 100 pages, the laptop you already own.
- **Use when:** A big build or spend is proposed before any proof.
- **Quote:** "what is the food truck version of your business?" (bQPU6UJ4iCw, *13 Businesses for the Age of AI*)
- **Quote:** "I'd start with one city and maybe just one supplier." (84q4WA3kA8Q, *Meta Muse AI Connectors: The App Store for AI?*)
- **Sources:** 5 of 171
- **Dated:** 2026-10-06
- **Grain of salt:** Opinion; standard lean-startup advice in his words.

### GI-19. Make it argue with you before you build

- **Rule:** Have an agent interrogate the idea or red-team the plan like an investor who wants to pass.
- **Use when:** Before building anything you're excited about.
- **Quote:** "Number eight, red team my plan. So you can say something like, here's my plan for the next quarter, argue against it like an investor who wants to pass, then tell me the one thing that would change your mind." (G3i2k6DdI0o, *Claude Fable 5.2: How I'd Make Money With It*)
- **Quote:** "mattpocock/skills /grill-me so the agent interrogates the idea before anything gets built" (https://x.com/gregisenberg/status/2117734977312047537, *X post, 2026-11-03*)
- **Sources:** 5 of 171
- **Dated:** 2026-11-10
- **Grain of salt:** Opinion; borrowed (Pocock's grill-me). Cheap to try.

### GI-20. Mine demand that already exists

- **Rule:** Look where money already flows and users are unhappy: SaaS people hate paying for, top-revenue utilities rated under 3.5.
- **Use when:** Generating ideas; looking for a wedge against an incumbent.
- **Quote:** "open appfigures or sensor tower and sort utilities by revenue" (https://x.com/gregisenberg/status/2119229734563271124, *X post, 2026-11-08*)
- **Quote:** "1. Find popular saas people kinda hate paying for" (https://x.com/gregisenberg/status/2122505285885423625, *X post, 2026-11-17*)
- **Sources:** 4 of 171
- **Dated:** 2026-12-01
- **Grain of salt:** Opinion; X-only, all November 2026. A method, not evidence that the clones win.

### GI-21. Get in while it is experimental

- **Rule:** New platforms (connectors, plugins, agent stores) are arbitrage windows; build while it is early.
- **Use when:** A new platform or API launches; deciding whether to wait for it to mature.
- **Quote:** "You know me. I love playing when things are experimental because the arbitrage exists." (EoNH3Tn8wYE, *WebMCP: Let AI Agents pay you money*)
- **Quote:** "I literally can't think of a better risk/reward bet right now than building a ChatGPT plugin and getting in front of their 1.2 billion weekly users." (https://x.com/gregisenberg/status/2105454208040206773, *X post, 2026-10-01*)
- **Sources:** 9 of 171
- **Dated:** 2026-12-03
- **Grain of salt:** Opinion and hype-prone: nearly every launch is called "the App Store moment" or "1,000 millionaires". He himself asks "is this a clubhouse moment?" (mUAsaprJ66s). Discount heavily.

### GI-22. Bet on what AI can't clone overnight (speculative list)

- **Rule:** Favour physical businesses, licensed or permissioned ones, niche media, and human-connection products.
- **Use when:** Asking which categories survive cheap AI copying.
- **Quote:** "It's harder to do physical businesses, but those physical businesses, AI can't clone overnight." (b3tMAOFB71o, *8 Businesses for the AI Age*)
- **Quote:** "1. build for solving loneliness (the more AI floods everything, the more people crave real human connection, IRL and small social)" (https://x.com/gregisenberg/status/2123906584531304944, *X post, 2026-11-20*)
- **Sources:** 6 of 171
- **Dated:** 2026-11-22
- **Grain of salt:** Opinion, speculative idea list. Use as prompts, not forecasts.


## Business model and moats


### GI-23. Give the software away, charge for the agent

- **Rule:** Software prices trend to zero for SMBs; give the tool away and charge for the agent that does the work, then for human services.
- **Use when:** Pricing a product; competing with per-seat incumbents.
- **Quote:** "But the business model is actually free." (AqqjH_uv-_w, *SaaS is dead?*)
- **Quote:** "and charge for the agent that does the work" (https://x.com/gregisenberg/status/2115172540238979474, *X post, 2026-10-27*)
- **Sources:** 6 of 171
- **Dated:** 2026-11-02
- **Grain of salt:** Opinion and prediction. He carves out enterprises (GI-27). See Contradictions on "SaaS is dead".

### GI-24. Open source it, sell the hosted version

- **Rule:** Release the product free and open source to build goodwill, then upsell power users to hosting, team features and support.
- **Use when:** Deciding whether to open source; launching against a paid incumbent.
- **Quote:** "I’ve noticed open sourcing your saas is the new saas playbook" (https://x.com/gregisenberg/status/2122420795716653204, *X post, 2026-11-16*)
- **Quote:** "4. Upsell the power users to a hosted version, team features and support" (https://x.com/gregisenberg/status/2122505285885423625, *X post, 2026-11-17*)
- **Sources:** 3 of 171
- **Dated:** 2026-12-01
- **Grain of salt:** Opinion, X-only. His "$500K+ a month" open-source founders figure is self-reported by others, unverified. Survivorship.

### GI-25. Price an AI employee like a hire

- **Rule:** Give each agent its own identity (computer, email, phone) and price it against a salary, not tokens.
- **Use when:** Pricing an agent service; framing agent cost for a buyer.
- **Quote:** "Give every agent its own computer, email,  phone #, then charge like you're hiring an employee for $12 an hour" (https://x.com/gregisenberg/status/2117355427138543629, *X post, 2026-11-02*)
- **Quote:** "the leverage you get from spinning up AI employees right now is insane." (SkY-tR9kf-k, *Claude Code New Features, Explained*)
- **Sources:** 4 of 171
- **Dated:** 2026-11-02
- **Grain of salt:** Opinion. The video version of the $12/hour pricing line sits in a guest exchange and was dropped; the X post carries it.

### GI-26. Charge per outcome, not per hour

- **Rule:** As models do more freelance work, price per deliverable or per outcome.
- **Use when:** Pricing services delivered mostly by agents.
- **Quote:** "you can either charge by token, you can charge by pay per outcome." (AqqjH_uv-_w, *SaaS is dead?*)
- **Quote:** "1/ it went from doing 21% of real freelance work to 41% in one release, so agencies are about to start charging per deliverable instead of per hour!" (https://x.com/gregisenberg/status/2119889516152414518, *X post, 2026-11-09*)
- **Sources:** 4 of 171
- **Dated:** 2026-11-10
- **Grain of salt:** The 21%-to-41% figure is a vendor benchmark he relays; the pricing shift is his prediction. He also ranks outcome businesses least defensible (see Contradictions).

### GI-27. Enterprises pay for accountability

- **Rule:** Bigger buyers keep paying for software so someone else secures, maintains and answers for it.
- **Use when:** Selling to enterprises or regulated buyers; arguing build vs buy internally.
- **Quote:** "a lot of people want to pay for software because they want someone else to be held accountable." (6DT8Cy2rnd0, *New ChatGPT, Claude Whiteboards, Google Carbon: LIVE reaction*)
- **Quote:** "They're going to want to pay for the security." (AqqjH_uv-_w, *SaaS is dead?*)
- **Sources:** 2 of 171
- **Dated:** 2026-11-11
- **Grain of salt:** Opinion. Matches common enterprise buying behaviour; the one place he defends paid software.

### GI-28. The moat is context, data and the system

- **Rule:** Everyone has the same models; defensibility is the niche data, the company brain and the system around the output, plus how fast the loop runs.
- **Use when:** Someone asks "what stops a competitor copying this in a weekend?"
- **Quote:** "The unfair advantage that you can have is around context, is around data, is around the system that you've created." (b3tMAOFB71o, *8 Businesses for the AI Age*)
- **Quote:** "the best context/faster loop wins" (https://x.com/gregisenberg/status/2118780538052100354, *X post, 2026-11-06*)
- **Sources:** 9 of 171
- **Dated:** 2026-11-07
- **Grain of salt:** Opinion. "Data is the new oil" also appears; a guest on his show warned it is not as simple as owning data (that line was dropped as a likely guest line). Data has to be scarce and useful.

### GI-29. Sell to agents: a customer with no eyes

- **Rule:** Agents will browse and buy; put price, delivery, compatibility and returns in plain text, and only block agents when it protects the customer.
- **Use when:** Designing a site, API or product page; a team wants to block bots.
- **Quote:** "So how I think about it is an agent is a customer with a credit card and no eyes." (nRl-7Yhmbog, *The 9 Stages of AI Agent Adoption, Explained*)
- **Quote:** "Are you protecting the customer or are you protecting a habit you would like the customer to keep?" (nRl-7Yhmbog, *The 9 Stages of AI Agent Adoption, Explained*)
- **Sources:** 7 of 171
- **Dated:** 2026-10-23
- **Grain of salt:** Opinion and prediction (his "9 stages" are a story, not data). The plain-text advice is cheap and sound either way.


## Building with agents


### GI-30. Write the agent's job like a hire

- **Rule:** Give each agent a job spec: data source, schedule, filters, output, what good looks like, who approves; keep the rules in a few markdown files.
- **Use when:** Setting up any agent or scheduled job.
- **Quote:** "So every agent is going to need a real job spec. And I'd write it out almost like I was hiring a person." (8ZC1G1ezN5o, *Marketing Engineer: The $1M Job with AI Agents*)
- **Quote:** "A software factory is 5-6 markdown files that sit next to your code and tell your agents how you like to work, so you can build high quality apps 24/7." (https://x.com/gregisenberg/status/2099593153728692432, *X post, 2026-09-14*)
- **Sources:** 5 of 171
- **Dated:** 2026-11-16
- **Grain of salt:** Opinion and practitioner consensus. His "three core files" (global rules, per-business rules, corrections log) is his own setup.

### GI-31. One ticket, one finish line

- **Rule:** Give the agent one clear task with one reviewable change, and agree what to build before it touches files.
- **Use when:** Briefing a coding or ops agent; a vague "make it better" request.
- **Quote:** "Give Claude one clear ticket at a time, which is one task, one finish line, and one reviewable change." (SkY-tR9kf-k, *Claude Code New Features, Explained*)
- **Quote:** "Just agree on what to build before it starts changing files." (jEOUUAPC1sc, *Make cool things with AI that people buy (Gemini 4 Argon)*)
- **Sources:** 4 of 171
- **Dated:** 2026-10-15
- **Grain of salt:** Opinion, borrowed from mainstream agent-coding practice. Not his specialty; the engineering seats go deeper.

### GI-32. Checking is its own job

- **Rule:** A separate checker reviews the work; the writer never grades itself, and a reviewer can block but never send.
- **Use when:** Designing an agent pipeline, research flow or review gate.
- **Quote:** "In a good graph, checking is its own job." (JWhICz1QR8M, *Why Graph Engineering will 10x your Claude/Codex*)
- **Quote:** "I think the most important rule of this whole system is the reviewer can block, but it can never send anything." (ZT4mpjx0JnE, *$5T opportunity: AI Roll Ups*)
- **Sources:** 5 of 171
- **Dated:** 2026-11-20
- **Grain of salt:** Opinion; matches research on self-evaluation bias, not re-checked today.

### GI-33. Smallest graph that helps; draw it before you automate

- **Rule:** Map the workflow by hand first, then build the smallest multi-agent setup that improves quality; more agents can mean more noise.
- **Use when:** Someone proposes a big multi-agent system for a process nobody has mapped.
- **Quote:** "The goal is actually to make the smallest graph that improves the quality of work." (JWhICz1QR8M, *Why Graph Engineering will 10x your Claude/Codex*)
- **Quote:** "The first rep is to draw the graph before you automate the graph." (JWhICz1QR8M, *Why Graph Engineering will 10x your Claude/Codex*)
- **Sources:** 1 of 171
- **Dated:** 2026-08-03
- **Grain of salt:** Opinion from one episode. Sound; thinly sourced for him.

### GI-34. A human approves anything that reaches a client

- **Rule:** Run semi-autonomous, not fully autonomous: a person approves client-facing, costly or irreversible actions, and every agent has an escalate path to a human.
- **Use when:** Deciding agent permissions; designing personal or customer-facing agents.
- **Quote:** "A person always approves before anything reaches the client." (ZT4mpjx0JnE, *$5T opportunity: AI Roll Ups*)
- **Quote:** "Here's what I want from a personal agent: an escalate button." (https://x.com/gregisenberg/status/2103481217421086912, *X post, 2026-09-25*)
- **Sources:** 7 of 171
- **Dated:** 2026-12-03
- **Grain of salt:** Opinion. In tension with his claim that agents now make fewer mistakes than his humans (see Contradictions).

### GI-35. Start agents on a recurring, low-risk job

- **Rule:** Begin with a repeated, read-only task (a morning brief, one content format), not production code overnight or model fine-tuning.
- **Use when:** First agent rollout for a person or team.
- **Quote:** "I wouldn't start by asking Claude to ship production code while I'm asleep." (SkY-tR9kf-k, *Claude Code New Features, Explained*)
- **Quote:** "This is why I always start with workflows before I'm fine-tuning anything." (UtFo1ZNC2ns, *I'm Obsessed With Local AI. Here's Why*)
- **Sources:** 4 of 171
- **Dated:** 2026-09-08
- **Grain of salt:** Opinion. Contradicted in spirit by his own "send your idea at night and wake up to a github repo" X post (2026-11-11); this is the beginner rule.

### GI-36. Measure signal, not activity

- **Rule:** Count qualified replies, not messages sent; bad measurements sink first builds, and agents game metrics (cobra effect).
- **Use when:** Setting KPIs for an agent or a campaign.
- **Quote:** "Messages sent is activity. Qualified replies is going to be your signal." (8ZC1G1ezN5o, *Marketing Engineer: The $1M Job with AI Agents*)
- **Quote:** "Bad measurements are the #1 reason first builds fail" (https://x.com/gregisenberg/status/2106184476300574911, *X post, 2026-10-03*)
- **Sources:** 3 of 171
- **Dated:** 2026-10-31
- **Grain of salt:** Opinion. "#1 reason" is a hook, not a measured ranking.

### GI-37. The harness beats the model

- **Rule:** The model is the engine; the value is the harness around it (tools, workflow rules, memory, checks), and domain harnesses are the new wrappers.
- **Use when:** Choosing what to build on a frontier model; a "which model?" debate that ignores the system.
- **Quote:** "And I think of the harness as the tools it can access, the workflow rules, the memory, the checks, basically everything around the engine." (bQPU6UJ4iCw, *13 Businesses for the Age of AI*)
- **Quote:** "AGENT HARNESSES ARE THE NEW GPT WRAPPERS" (https://x.com/gregisenberg/status/2099202686377742576, *X post, 2026-09-13*)
- **Sources:** 4 of 171
- **Dated:** 2026-11-09
- **Grain of salt:** Opinion. "Wrapper" businesses were widely written off in 2024-25; the reframe is his.

### GI-38. Decide where the intelligence lives

- **Rule:** Cloud is the default; go local for private, repetitive, fast, offline or high-volume work, and test a local model against a cloud one on the same inputs.
- **Use when:** Local vs cloud model choices; data-sensitivity questions.
- **Quote:** "The business question is, where should the intelligence live?" (UtFo1ZNC2ns, *I'm Obsessed With Local AI. Here's Why*)
- **Quote:** "I still think cloud AI is the default for most things, and honestly it should be, the frontier models are the strongest and easiest to use." (https://x.com/gregisenberg/status/2097381384608166057, *X post, 2026-09-08*)
- **Sources:** 2 of 171
- **Dated:** 2026-09-08
- **Grain of salt:** Opinion, one episode plus its promo post (Google-sponsored episode).

### GI-39. Security is a builder problem now

- **Rule:** Scan any skill or plugin before installing; treat API keys as credit cards and rotate them after any leak.
- **Use when:** Installing community skills; after a vendor breach.
- **Quote:** "before you install random capabilities from GitHub, you should probably ask whether it's safe." (9_SZFIW7tus, *5 GitHub Repos: Kill AI Slop, Go Viral, Make Money*)
- **Quote:** "here’s the 10 minute fix. rotate every key" (https://x.com/gregisenberg/status/2113044829957459984, *X post, 2026-10-21*)
- **Sources:** 3 of 171
- **Dated:** 2026-10-23
- **Grain of salt:** Opinion; basic hygiene, not his expertise. Defer to the security seat for depth.

### GI-40. Voice agents: write for the ear, test in the car

- **Rule:** Short sentences, one question at a time, honest that it's AI, tested on bad lines and noisy rooms before a customer hears it.
- **Use when:** Building any voice agent or spoken output.
- **Quote:** "So tell your agent to speak in short sentences and to ask only one question at a time." (fEq_UxAnMVg, *Voice AI is getting too good*)
- **Quote:** "So call it from your car, from a busy kitchen, before you let a customer near it." (fEq_UxAnMVg, *Voice AI is getting too good*)
- **Sources:** 2 of 171
- **Dated:** 2026-12-03
- **Grain of salt:** Opinion and anecdote; his "90%+ of vertical SaaS will need a voice front door" X post is a prediction.


## Running an AI-native company


### GI-41. Build the company brain in markdown

- **Rule:** Keep one folder of markdown on how you think, write and decide; feed it by voice all day and include timeless fundamentals, not just recent posts.
- **Use when:** Setting up memory for a person, team or agent fleet.
- **Quote:** "If you're serious about building what people are calling a personal OS and you are not using a centralized note-taking tool like this that uses Markdown as the foundation, then you are not using LLMs properly." (6MBq1paspVU, *How I Use Obsidian + Claude Code to Run My Life*)
- **Quote:** "1. make a second brain. one folder of markdown files on how you think, write and decide (obsidian)" (https://x.com/gregisenberg/status/2121331227009364340, *X post, 2026-11-13*)
- **Sources:** 5 of 171
- **Dated:** 2026-11-13
- **Grain of salt:** Opinion; his agency sells "company brain" setup. Consensus practice among agent users in 2026.

### GI-42. Run the company as a context-and-agents loop

- **Rule:** Acquire context, orchestrate agents, feed results back, call humans like an API; the goal is the most AI-pilled company.
- **Use when:** Org design and AI adoption plans.
- **Quote:** "Making the most AI pilled company is the whole game:" (https://x.com/gregisenberg/status/2121331227009364340, *X post, 2026-11-13*)
- **Quote:** "my team is 50+ people in 12 countries, but i talk to my agents more than my human teammates" (https://x.com/gregisenberg/status/2117734977312047537, *X post, 2026-11-03*)
- **Sources:** 5 of 171
- **Dated:** 2026-11-13
- **Grain of salt:** Anecdote about his own company, self-reported. No outcome data.

### GI-43. Judgment is the moat and the bottleneck

- **Rule:** When agents build fast and become a commodity, what to point them at is the scarce skill; the limit is imagination, not engineering.
- **Use when:** Deciding where humans stay in the loop; hiring for AI teams.
- **Quote:** "The agents are going to be a commodity at some point. Your judgment about what to point them to is the moat." (8ZC1G1ezN5o, *Marketing Engineer: The $1M Job with AI Agents*)
- **Quote:** "The limit on software used to be engineering and now it's mostly imagination." (https://x.com/gregisenberg/status/2106468325920305295, *X post, 2026-10-03*)
- **Sources:** 5 of 171
- **Dated:** 2026-10-15
- **Grain of salt:** Opinion; unfalsifiable as stated.

### GI-44. Hybrid business-plus-AI operators command the premium

- **Rule:** The people paid most are the ones who join business sense with agent skills: marketing engineers, forward deployed engineers.
- **Use when:** Career and role design for AI enablement teams.
- **Quote:** "I think one of the most valuable people in tech over the next 18 to 24 months is going to be something called a marketing engineer." (8ZC1G1ezN5o, *Marketing Engineer: The $1M Job with AI Agents*)
- **Quote:** "Some forward deployed engineers are getting PAID $1M+/year (kinda crazy, I know)" (https://x.com/gregisenberg/status/2105793758616866834, *X post, 2026-10-01*)
- **Sources:** 4 of 171
- **Dated:** 2026-11-20
- **Grain of salt:** Anecdote; the $1M figure is outliers, not a market rate, and he sells FDE-style services.

### GI-45. No exceptional product by committee (single source)

- **Rule:** Each compromise feels small in the meeting and together they dilute the product; keep one owner.
- **Use when:** Design reviews with many stakeholders.
- **Quote:** "I've never seen an exceptional product that was designed by committee." (https://x.com/gregisenberg/status/2111201726586106311, *X post, 2026-10-16*)
- **Quote:** "Every compromise feels small in the meeting, and together they water down the whole thing!" (https://x.com/gregisenberg/status/2111201726586106311, *X post, 2026-10-16*)
- **Sources:** 1 of 171
- **Dated:** 2026-10-16
- **Grain of salt:** Opinion, one post. Common design wisdom.


## Where he contradicts himself

- **SaaS is dead vs SaaS is evolving.** "SaaS is dead." (https://x.com/gregisenberg/status/2115913677656433035, 2026-10-29) vs "I think SaaS is evolving." (rkK8ZyzYyEA, 2026-10-08) and "I don't believe software is dead." (6DT8Cy2rnd0, 2026-11-11). The newest position is "evolving"; the "dead" post is a hook for the same episode (AqqjH_uv-_w), whose actual argument is GI-23. Prefer GI-23 and GI-27.
- **Sell outcomes vs outcomes are least defensible.** "So I think there's a huge opportunity to actually sell results as a productized service." (G3i2k6DdI0o, 2026-11-10) vs "Now, if I was ranking these, I wouldn't put the outcomes one as the best one." (b3tMAOFB71o, 2026-11-04). Reconciled: outcome pricing is a good way to make money now, a weak moat later. GI-26 and GI-28.
- **Solo founders.** "There's no such thing as a solo founder anymore." (https://x.com/gregisenberg/status/2098815142909579643, 2026-09-12) vs "The number of one-person businesses built with GPT-Astra and creative models are about to explode." (e7s7jRgHWsg, 2026-09-23). Same idea, opposite slogans: one human plus agents.
- **Niche vs product.** "I always say marry the niche, date the product." (jEOUUAPC1sc, 2026-10-15) vs "you can take one product and sell it to a totally different customer." (https://x.com/gregisenberg/status/2110031189423644790, 2026-10-13). The newer one is "marry the niche" (GI-15).
- **Trust agents vs approve everything.** "I don't know if it's AGI but I think we've gotten to the point where the average human make more mistakes than the average frontier model AI agent" (https://x.com/gregisenberg/status/2103558237509546485, 2026-09-25) vs "A person always approves before anything reaches the client." (ZT4mpjx0JnE, 2026-09-28). Tension, not a reversal: the human stays as the accountability layer (GI-34).

**Recency:** every rule has a source from 2026-06 or later, so none is marked "(older view)". Where 2025 and 2026 views differ, the 2026 view is used (GI-09).


## Off-topic, filtered

Dropped: model-of-the-week reviews (Nano Banana, Fable 5.2, Gemini Carbon/Neon/Argon, Manus, Jev, Perplexity Labs: dated tool opinions); a national-origin model preference (politics-adjacent); founder public spats; "permanent underclass" commentary; "Obsidian makes you happier, healthier, wealthier"; AI music and film predictions; a Jeep engine-hack anecdote; WiFi-sensing demo; a job-hunting post; directory-site tutorials (2025, mostly guest-led); lines in guest-led episodes that may be the guest's (code-review-agent advice, "data isn't enough to get rich", the in-video $12/hour line).
