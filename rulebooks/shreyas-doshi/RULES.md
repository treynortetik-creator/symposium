# Shreyas Doshi rulebook (CPO seat)

**Who:** Shreyas Doshi, product leader and PM coach; product leader at Stripe in its early PM years (his own account in the corpus); runs paid product-sense and career cohorts.

**Corpus:** 85 sources: 63 YouTube transcripts (Whisper audio, 2024-12-09 to 2026-10-06; 44 predate 2026-06) and 22 X posts (of 80 collected from @shreyas, 2026-09-22 to 2026-12-02). Haiku extracted 276 items; 197 items from 61 sources feed the rules below. Source list: SOURCES.tsv.

**Gap:** his website is dead, so his long-form writing (essays, frameworks posts) is missing from this corpus. Everything here is spoken (video) or short-form (X). Six more indexed videos were not transcribed.

**Built:** 2026-12-07 (Haiku extraction, Opus clustering and quote check).

Rules distilled from public content. Not affiliated with or endorsed by Shreyas Doshi. Every rule cites its source.

**Reading it.** "Sources: n of 85" = how many sources had an extracted item in the cluster: a proxy for how central the idea is to him, not proof it works. "Dated" = newest source in the cluster. Every quote is a verbatim substring of its source (checked with an exact-match test on 2026-12-07; X quotes checked inside that post's own section; 0 dropped). Video quotes are Whisper transcription, so wording is his and punctuation is the transcriber's. "(older view)" = every supporting source predates 2026-06; where a newer source disagrees, the newer view is preferred and the conflict is logged at the end. Grain-of-salt types: opinion, anecdote, self-reported, data. Nearly everything here is opinion from one experienced operator; there is no data in the corpus.

**Seat:** CPO, the product-judgment voice. His centre of gravity is that product outcomes come from the quality of thinking (diagnosis, judgment, clarity), not from process, tools or execution volume, and that AI raises the stakes on that rather than lowering them. A large share of his channel is PM career coaching; most of that is filtered below.

**Source caveat:** the source index flags three videos (QmfpFvJPdaI, kETmsuG_TR4, whU8A_skSt4) as guest-led by title heuristic. Their transcripts read as his own voice in the first person; treated as his.

## Product judgment


### SD-01. The job is product success, not execution

- **Rule:** Judge product work by adoption, satisfaction and revenue; PRDs, sprints, SQL and shipping are means, never the job.
- **Use when:** Defining a PM or product-owner role, a team's scorecard, or when "we shipped it" is being reported as success.
- **Quote:** "Execution, while essential (by definition), was never the main job of a PM." (2108319029211627714, *Execution was never the main job of a PM*)
- **Quote:** "A product manager's job is not to write PRDs, even though they often write PRDs." (-zHfEsolKIs, *What is the role of Product Management and how do you define product success*)
- **Sources:** 3 of 85 (7 items)
- **Dated:** 2026-10-08
- **Grain of salt:** Opinion. His claim that execute-first PMs are "finding it way harder to get hired at top companies" is self-reported observation from his coaching, not hiring data.

### SD-02. Diagnose the problem before you build (older view)

- **Rule:** Most product failure, especially B2B, is a misread customer problem; pause to diagnose, scaled to the decision (2 minutes to 2 days).
- **Use when:** A team wants to jump to a solution, or argues there is no time to understand the problem.
- **Quote:** "You did not understand the customer problem." (i91FA9oVIMk, *Stop Solving the Wrong Problem*)
- **Quote:** "And in order to save the two weeks, you are now wasting two years, right?" (i91FA9oVIMk, *Stop Solving the Wrong Problem*)
- **Sources:** 1 of 85 (4 items)
- **Dated:** 2025-11-21
- **Grain of salt:** Opinion. "Most failure" is asserted, not measured; the two-weeks-to-two-years ratio is rhetorical. Sound as a default; he also says calling speed "an excuse" can be unfair where markets really are racing.

### SD-03. Leave some nails alone

- **Rule:** Every problem you solve creates downstream problems, and every feature competes for finite user attention; choose which problems not to solve.
- **Use when:** Backlog grooming, "while we're at it" additions, or a roadmap that tries to fix every complaint.
- **Quote:** "you should leave some nails alone, right?" (5WXcGS3OpVM, *The Mindset of Successful Product Managers*)
- **Quote:** "What is the limiting agent? It's the user's attention." (FNos6U6y-3c, *AI Won't Save You From Building the Wrong Thing*)
- **Sources:** 2 of 85 (5 items)
- **Dated:** 2026-08-17
- **Grain of salt:** Opinion from experience. Applies to human-facing products; internal tooling and agent back-ends have different limits (his attention argument does not cover them).

### SD-04. Product sense is a skill, not a process

- **Rule:** Talking to customers, MVPs and fast iteration are hygiene; the differentiator is product sense (empathy, creativity, strategy, second-order thinking).
- **Use when:** Someone proposes a process fix (more interviews, a new ritual) for what is really a judgment gap.
- **Quote:** "And it's not about process, it's about skill." (ACJPGOUuKLY, *An Important Product Skill No One Teaches and Only Few Learn to Master*)
- **Quote:** "Talking even more isn’t going to do much" (2110393175525454315, *Judgment matters most for top product builders*)
- **Sources:** 3 of 85 (6 items)
- **Dated:** 2026-10-14
- **Grain of salt:** Opinion, and he sells a product-sense course (commercial interest). The X post scopes it to builders already in the top 20%; for weaker teams more customer contact still helps.

### SD-05. Read the raw words yourself (older view)

- **Rule:** For critical decisions, read every verbatim customer comment yourself; hours in sales meetings do not prove understanding.
- **Use when:** A decision rests on a summary of feedback, a survey roll-up, or "I've talked to lots of customers".
- **Quote:** "you must read each and every one of those 160 verbatim comments by users." (mDqMP-tRqwQ, *Don't Outsource Your Judgment to AI*)
- **Quote:** "Just because you're spending five hours in sales meetings doesn't tell me anything about your degree of understanding of your users." (s6tn68QKsoI, *Marketing Masterclass: 3 Things You Must Know to Successfully Position, Market, Sell Your Product*)
- **Sources:** 3 of 85 (3 items)
- **Dated:** 2025-08-19
- **Grain of salt:** Opinion. Scales to hundreds of comments, not tens of thousands. See contradictions: his 2026 line is that more customer talk does little for strong builders.

### SD-06. Your love of building is a bias

- **Rule:** The more you love building, and the more you want to feel smart, the likelier your product calls are bent; check ego before the decision.
- **Use when:** A builder-led team is excited about a feature; reviewing your own pet idea.
- **Quote:** "Periodic reminder: the more you love building products, the greater the odds that you have this bias." (2107176927274614835, *Love of building products is a bias*)
- **Quote:** "root cause of those mistakes was very straightforward and it was basically my ego." (a8FOdhlsOA0, *What Blocks Your Growth & Success? It's Your Desire to Sound Clever & Feel Smart*)
- **Sources:** 2 of 85 (3 items)
- **Dated:** 2026-10-05
- **Grain of salt:** Opinion plus his own anecdote. The X post does not name the bias in the captured text (likely truncated at "Show more").

### SD-07. Product-led is not the goal (older view)

- **Rule:** Product and business success are the goal; product-led is sometimes the route, and product-led is not the same as PM-led.
- **Use when:** Org-design debates about who "owns" product, or a push to make the company product-led as an end in itself.
- **Quote:** "the main point that doesn't get shared is product-led is not the goal." (z8JC2xwabp4, *Should every company be Product Led?*)
- **Quote:** "But product-led is not the same as PM-led." (z8JC2xwabp4, *Should every company be Product Led?*)
- **Sources:** 1 of 85 (4 items)
- **Dated:** 2025-07-08
- **Grain of salt:** Opinion; the Google engineering-led example is an anecdote. He adds that only senior leaders can change this culture, individual PMs cannot.

## AI-era product work


### SD-08. Deciding what is good stays human (older view)

- **Rule:** When build capacity is near infinite and every competitor has the same models, the edge is judgment on what to build: insight plus creativity.
- **Use when:** Planning roles in an AI-heavy team; a strategy that assumes the model is the moat.
- **Quote:** "The person who's kind of deciding what is good and why." (8965MWB380g, *PM Leadership in the AI Age*)
- **Quote:** "That is the ultimate answer to the question of which company executes better is the quality of the thinking." (aUwW-f-ZDYQ, *The One Future-Proof Product Skill in the AI Age*)
- **Sources:** 4 of 85 (5 items)
- **Dated:** 2025-09-22
- **Grain of salt:** Opinion and prediction. He hedges it himself: these skills last only as long as human skills stay relevant. Unfalsifiable in the short run.

### SD-09. AI speed does not fix building the wrong thing

- **Rule:** Faster shipping does not make it wise to solve every problem; most people are not even shipping 10x, and picking what to ship remains the job.
- **Use when:** A plan justifies more features because "AI makes it cheap"; hype claims of 10x output.
- **Quote:** "But 90% of you are not shipping 10x the features." (FNos6U6y-3c, *AI Won't Save You From Building the Wrong Thing*)
- **Quote:** "it would be foolish to solve every single problem" (FNos6U6y-3c, *AI Won't Save You From Building the Wrong Thing*)
- **Sources:** 1 of 85 (2 items)
- **Dated:** 2026-08-17
- **Grain of salt:** Opinion; the 90% figure is rhetorical, not survey data.

### SD-10. Don't bolt AI onto the old product (older view)

- **Rule:** Incumbents adding AI on top of existing UI and UX are not working well; rethink the product instead.
- **Use when:** An "add a chat panel" or "add an AI button" proposal.
- **Quote:** "they're just bolting AI on top of an existing product." (8965MWB380g, *PM Leadership in the AI Age*)
- **Sources:** 1 of 85 (1 item)
- **Dated:** 2025-09-22
- **Grain of salt:** Opinion, single mention, no examples named. Bolt-ons can be the cheap first test; he gives no criteria for when to go bolder.

### SD-11. Think first, then use AI

- **Rule:** Do not let AI produce your insight or first draft; editing an AI draft lowers quality, and skipping the thinking path atrophies product skill.
- **Use when:** Strategy docs, specs, positioning or anything meant to differentiate; teams racing to "more prototypes".
- **Quote:** "Product teams are using AI to get to higher volumes of answers and prototypes but many of them are also bypassing the thought process (the path), atrophying essential product skills, inviting their own obsolescence." (2098601630610677953, *AI can atrophy product skills*)
- **Quote:** "And the moment you do that, it is not going to be as good." (mDqMP-tRqwQ, *Don't Outsource Your Judgment to AI*)
- **Sources:** 4 of 85 (5 items)
- **Dated:** 2026-09-29
- **Grain of salt:** Opinion. The atrophy claim echoes early research on AI and critical thinking but he cites none. His 2025 "no AI for insights" softened by 2026 (see SD-12 and contradictions).

### SD-12. Use AI heavily, but read every output

- **Rule:** Use the tools, then decompose each output into the good insight and the weak insight; close attention is the differentiator.
- **Use when:** Rolling out AI tools to a team; reviewing AI-generated research, analysis or specs.
- **Quote:** "learn how to read carefully, learn how to evaluate the AI outputs carefully." (yGe-SowXBvM, *How Can Junior PMs Build Product Sense in the AI Era*)
- **Quote:** "Did you figure out where it gave a great insight and where it gave a crappy insight?" (yGe-SowXBvM, *How Can Junior PMs Build Product Sense in the AI Era*)
- **Sources:** 2 of 85 (4 items)
- **Dated:** 2026-10-06
- **Grain of salt:** Opinion aimed at junior PMs. His newest AI-use position; prefer it over SD-11's 2025 framing where they conflict.

### SD-13. Spend AI on leverage, not convenience (older view)

- **Rule:** For non-critical decisions, let AI summarize; for critical ones, the slow day of reading raw input can be the best day.
- **Use when:** Deciding where AI summarization is safe in a workflow.
- **Quote:** "The question is, what are the highest leverage tasks?" (33hzMOjlY1k, *When to Use AI and When Not to*)
- **Quote:** "By all means, use AI to summarize." (33hzMOjlY1k, *When to Use AI and When Not to*)
- **Sources:** 1 of 85 (2 items)
- **Dated:** 2025-08-11
- **Grain of salt:** Opinion. The critical/non-critical line is a judgment call he does not operationalise.

### SD-14. AI fluency is necessary, not sufficient (older view)

- **Rule:** Learning AI tools is table stakes and will not protect a role; ignoring AI is worse; learning to code is a poor hedge for product people.
- **Use when:** Building an AI-enablement curriculum or a team's upskilling plan.
- **Quote:** "All I'm saying is that it is necessary, not sufficient." (NI66ShCGa20, *AI and the Future of Product Teams*)
- **Quote:** "I think it's a really poor idea to learn coding now, to counter the AI threat." (_m08VRsmxOg, *Staying ahead in the AI age*)
- **Sources:** 3 of 85 (5 items)
- **Dated:** 2025-07-11
- **Grain of salt:** Opinion. The anti-coding line is about coding as a job hedge, not about reading code; it sits awkwardly beside his own "product-minded engineer may beat a PM" (see contradictions).

### SD-15. Plan for teams about ten times smaller (older view)

- **Rule:** Expect a 3-person team to do what 30 do today within 2-5 years; coordination work (up to 80-90% of some PMs' time) shrinks and roles blur.
- **Use when:** Headcount plans, org design for AI-native teams, or defining the PM role on a small team.
- **Quote:** "I can totally see a team in two, three, four, five years from now that has three people where right now that same team for the same output is 30 people or even more." (8965MWB380g, *PM Leadership in the AI Age*)
- **Quote:** "teams of the future for the same amount of product scope are going to be much smaller, significantly smaller." (_m08VRsmxOg, *Staying ahead in the AI age*)
- **Sources:** 3 of 85 (4 items)
- **Dated:** 2025-09-22
- **Grain of salt:** Prediction (opinion). The 10x figure is his estimate; no study behind it. Re-check against what AI-native teams actually report.

### SD-16. You are underestimating the models (older view)

- **Rule:** Assume current models are better than you think, including at reading people.
- **Use when:** Someone rules out an AI use case on a gut sense of model weakness.
- **Quote:** "People are just underestimating how good this thing is." (8965MWB380g, *PM Leadership in the AI Age*)
- **Quote:** "every model that I've tried shows greater human empathy than" (8965MWB380g, *PM Leadership in the AI Age*)
- **Sources:** 1 of 85 (2 items)
- **Dated:** 2025-09-22
- **Grain of salt:** Self-reported anecdote from his own tests against "the median director or VP"; no method given. Directionally useful, not evidence.

### SD-17. Keep a human on the hook (older view)

- **Rule:** Where AI makes consequential calls, a small number of humans still make the final call for accountability, liability and safety.
- **Use when:** Designing approval points in an agent workflow or AI product.
- **Quote:** "We need some humans to make the final calls for accountability, liability, or safety reasons." (aUwW-f-ZDYQ, *The One Future-Proof Product Skill in the AI Age*)
- **Sources:** 1 of 85 (2 items)
- **Dated:** 2025-07-30
- **Grain of salt:** Opinion; a product person's view, not a security or legal one. Says "a handful", not where the gate goes.

## Thinking and decisions


### SD-18. Every execution problem is a thinking problem

- **Rule:** Tech debt, go-to-market gaps and competitors get blamed, but the root is the quality of thinking; improve that and outcomes follow.
- **Use when:** A post-mortem lists only external causes; a team wants more process instead of better reasoning.
- **Quote:** "Everything you do with your product originates in your thinking, so the best (and really the only) path to consistently build successful products is to greatly improve the quality of your thinking." (2107254835364135176, *Improve the quality of your thinking*)
- **Quote:** "all of these are problems with our thinking ability." (a8FOdhlsOA0, *What Blocks Your Growth & Success? It's Your Desire to Sound Clever & Feel Smart*)
- **Sources:** 3 of 85 (4 items)
- **Dated:** 2026-10-05
- **Grain of salt:** Opinion and close to unfalsifiable (any failure can be called a thinking failure). Use as a prompt to look inward, not as a diagnosis.

### SD-19. Set decision criteria before the experiment (older view)

- **Rule:** Before an A/B test, write down which result leads to A and which to B; otherwise the experiment is a way to avoid thinking.
- **Use when:** Any experiment, pilot or bake-off proposal.
- **Quote:** "Tell me under what circumstances you're going to choose A versus B." (tlNze7hbr-g, *Corporate Algorithms vs. Clear Thinking*)
- **Quote:** "One, it's a way not to think hard enough." (tlNze7hbr-g, *Corporate Algorithms vs. Clear Thinking*)
- **Sources:** 1 of 85 (3 items)
- **Dated:** 2025-06-06
- **Grain of salt:** Opinion, consistent with standard experiment design (pre-registration). Low risk to adopt.

### SD-20. Minimise opportunity cost, not ROI (older view)

- **Rule:** At senior scope almost everything has positive ROI; ask whether a task is the best use of time, not a good one.
- **Use when:** Prioritising a leader's or a small team's time; any "it's worth doing" argument.
- **Quote:** "the question is this a good use of my time is not a very good question the right question is is this the absolute best use of my time" (56aJ06-_McU, *The PM Time Trap*)
- **Quote:** "What you've got to understand is minimizing opportunity cost." (56aJ06-_McU, *The PM Time Trap*)
- **Sources:** 1 of 85 (2 items)
- **Dated:** 2025-08-18
- **Grain of salt:** Opinion; standard economics framing. Can justify never doing maintenance work if applied literally.

### SD-21. A good framework is packaged intuition (older view)

- **Rule:** Build frameworks by reverse-engineering how a world-class person actually thinks; frameworks built to look impressive do not work; adapt industry advice to your context.
- **Use when:** Writing a playbook, rubric, skill or decision template; adopting someone else's framework wholesale.
- **Quote:** "So good frameworks are basically packaged intuition." (VS0ugYzeL8Y, *Frameworks that Actually Work*)
- **Quote:** "Let me create a framework that look impressive." (VS0ugYzeL8Y, *Frameworks that Actually Work*, describing the trap)
- **Sources:** 2 of 85 (4 items)
- **Dated:** 2025-11-26
- **Grain of salt:** Opinion and his own practice. Directly relevant to this council: these rulebooks are packaged intuition only if the extraction is faithful.

## Product leadership


### SD-22. Create clarity, including what matters less (older view)

- **Rule:** A product leader's main job is clarity on priorities and strategy, including what matters less and why; status tracking is table stakes, and priority whiplash is the executives' to fix.
- **Use when:** A team is overloaded, thrashing between asks, or reporting status instead of direction.
- **Quote:** "Your main job as a product leader is to create clarity for your team." (Nmzj6ydQGgg, *The Main Job of a Product Leader: Creating Clarity*)
- **Quote:** "the product leader and leaders at every level need to be clear about what matters, why it matters, and what matters less and why it matters less." (qXynFtimpbw, *Being Overcommitted and Overallocated: the Good and the Bad*)
- **Sources:** 5 of 85 (9 items)
- **Dated:** 2025-09-07
- **Grain of salt:** Opinion, one of his most repeated themes. No newer restatement in the corpus, but nothing contradicts it.

### SD-23. Be an editor, not a writer

- **Rule:** Product leaders cut and clarify the team's work rather than author it; strategy, communication and editing are what hold director-level leaders back.
- **Use when:** A new manager is still producing the work; reviewing specs or plans from a team.
- **Quote:** "So as a product leader, you need to be more of an editor and less of a writer." (szldFUqpReo, *How to Get Unstuck in Your PM Career*)
- **Quote:** "But you need to be a great editor, right?" (UOp2L6-7DOk, *Defining Product Leadership*)
- **Sources:** 2 of 85 (4 items)
- **Dated:** 2026-08-15
- **Grain of salt:** Opinion. Maps cleanly onto supervising AI agents (the agent writes, the human edits), though he does not draw that link himself.

### SD-24. Run hot so people must drop things (older view)

- **Rule:** Allocate people at 110-120% so they are forced to choose; real sacrifice means dropping something specific; delegation is a learnable communication skill.
- **Use when:** Capacity planning; an overbooked manager who will not cut anything.
- **Quote:** "my goal is for you to be 110, 120% allocated, because that will just force you to figure out what to work on and what to drop." (qXynFtimpbw, *Being Overcommitted and Overallocated: the Good and the Bad*)
- **Quote:** "And what that sacrifice means is you will have to drop something." (rmEcOFInkNo, *The Uncomfortable Truth for Busy Managers — It's an Issue of Skill, Sacrifice, and Courage*)
- **Sources:** 2 of 85 (6 items)
- **Dated:** 2025-10-17
- **Grain of salt:** Opinion plus anecdote. Only works if SD-22 clarity exists; without it, 120% is burnout. His "80 to 90 percent" of busy managers secretly wanting the load is his guess.

### SD-25. Match the leader to the product stage

- **Rule:** Leaders prefer one hat (operator, craftsperson, visionary); explore stages need visionaries or craftspeople, extract stages need operators; recognise the stage first.
- **Use when:** Hiring or assigning a product lead; a leader who thrived in one phase is struggling in the next.
- **Quote:** "In the expand stage, a visionary is going to struggle." (QmfpFvJPdaI, *How Senior PM Leadership Interviews Actually Work: Part 1*)
- **Quote:** "Everything, your entire leadership, product leadership ability relies on your recognition of what stage we are in." (QmfpFvJPdaI, *How Senior PM Leadership Interviews Actually Work: Part 1*)
- **Sources:** 3 of 85 (8 items)
- **Dated:** 2026-09-24
- **Grain of salt:** Opinion; his own taxonomy (operators use "stakeholder validation as a proxy for the correctness of the proposal"). Archetypes are a lens, not a measured classification.

### SD-26. New leader: go slower and listen (older view)

- **Rule:** In the first weeks, move slower than instinct, listen fully, and avoid showing expertise as "I know better"; advise capable leaders on what not to do.
- **Use when:** Someone takes over a team, product or function; onboarding a senior hire.
- **Quote:** "It always helps to take things a little slower than your instinct is" (Ta_Makc3F2k, *Building Trust as a Leader*)
- **Quote:** "my execution of that ended up basically sounding like I know better than you." (Ta_Makc3F2k, *Building Trust as a Leader*)
- **Sources:** 3 of 85 (6 items)
- **Dated:** 2025-09-24
- **Grain of salt:** His anecdote. Conflicts with "convey your competence as quickly as you can" (see contradictions).

### SD-27. Whoever owns the outcome must own the team (older view)

- **Rule:** The person accountable for a product's success must be free to build the team around it; accountability without that autonomy is near-certain failure.
- **Use when:** Assigning ownership of a product or initiative; someone is accountable but cannot pick their people.
- **Quote:** "In other words, in order to reach success, it is your responsibility to build the right team around you, whatever the right team is." (S7WNDyhnAW0, *You Cannot Expect Perfection in Parenting & in Your Family, Like You Might Expect in Your Work*)
- **Quote:** "then we can basically guarantee you're going to fail." (S7WNDyhnAW0, same)
- **Sources:** 1 of 85 (2 items)
- **Dated:** 2025-08-14
- **Grain of salt:** Opinion, stated as a work contrast inside a parenting talk. "Guarantee" is rhetoric.

### SD-28. Ownership needs no permission (older view)

- **Rule:** You may not be allowed to sign up for an outcome, but feeling responsible for it is your choice; agency in a service culture is earned through visible competence.
- **Use when:** Someone says they cannot act because it is not formally theirs.
- **Quote:** "feeling responsible for outcomes requires no permission from anyone else." (qUW0yJziKGU, *True Ownership Mindset is Permissionless*)
- **Sources:** 2 of 85 (3 items)
- **Dated:** 2025-09-05
- **Grain of salt:** Opinion. Can turn into unpaid scope creep; pair with his advice to document extra responsibilities as they grow.

### SD-29. Let influence track competence (older view)

- **Rule:** Aim for a PM-guided culture where competent people gain influence and incompetent ones do not, not one where the title grants power or PMs merely take orders.
- **Use when:** Designing how product, engineering and design share decisions; a new hire trying to gain standing.
- **Quote:** "it's a culture where an incompetent PM does not have very much influence." (hc189mxKZpM, *The 3 Types of PM Cultures: PM Serviced, PM Guided, PM Dominated. Shreyas at Haas School of Business*)
- **Quote:** "So your job when you join a new team is to convey your competence as quickly as you can." (Onj5qWN69Cg, *How to Build Influence in High Quality Companies - Shreyas at Haas School of Business, UC Berkeley*)
- **Sources:** 2 of 85 (5 items)
- **Dated:** 2025-09-03
- **Grain of salt:** Opinion, delivered to students. Assumes a high-quality company where competence is visible; he scopes it that way himself.

## Influence and communication


### SD-30. Split intent from solution; lead with principles (older view)

- **Rule:** When you disagree with an executive, first find whether it is their intent or their solution; test why they could be right; propose principles before options.
- **Use when:** Pushing back on a CEO or exec decision; preparing a contentious proposal.
- **Quote:** "Do we disagree with their intent or do we disagree with their solution?" (NsluCUgPq1Q, *The Diagnosis is the Cure – An Example of How to Influence Executives on Tough, Contentious Issues*)
- **Quote:** "The way to propose solutions to a competent CEO is first present the principles, which is we believe these are the core principles that should be driving what we decide." (NsluCUgPq1Q, same)
- **Sources:** 1 of 85 (5 items)
- **Dated:** 2025-08-21
- **Grain of salt:** Opinion with one worked example. Assumes a "competent CEO"; less useful with leaders who decide on politics.

### SD-31. Speak at the executive's level, and never bluff

- **Rule:** Frame updates in the impact the executive cares about, think at CEO level on business outcomes, and say "I don't know" rather than BS.
- **Use when:** Exec reviews, board or leadership updates, any question you cannot answer.
- **Quote:** "They are communicating at the level of the people they're trying to influence." (WgFAKCEpEsE, *How to Communicate to Get Recognized*)
- **Quote:** "So don't BS. Like, executives can spot BS from a mile away." (WgFAKCEpEsE, *How to Communicate to Get Recognized*)
- **Sources:** 3 of 85 (6 items)
- **Dated:** 2026-09-19
- **Grain of salt:** Opinion. He admits most managers punish an honest "I don't know"; saying it takes "both judgment and courage" (KSGNe-XK0aM).

### SD-32. Competence does not become reputation by itself

- **Rule:** Good work becomes recognition only through your own communication, your manager's advocacy and peers' perception; match the company's main influence channel (writing or speaking) and over-prepare for the big moments.
- **Use when:** Planning how a project or a team's results get seen; before a major review.
- **Quote:** "Most people assume that competence automatically translates to a good reputation, but it does not happen automatically." (WgFAKCEpEsE, *How to Communicate to Get Recognized*)
- **Quote:** "For the very big communication moments, over-prepare and over-allocate yourself." (WgFAKCEpEsE, *How to Communicate to Get Recognized*)
- **Sources:** 5 of 85 (9 items)
- **Dated:** 2026-11-28
- **Grain of salt:** Opinion. Career-flavoured, kept because it governs how enablement work gets credited. He says these problems start once a startup passes about 100 people.

### SD-33. Influence fails on clarity or relationships

- **Rule:** When you cannot move a team, the cause is usually missing clarity or an interpersonal problem; build cognitive empathy and find the right words.
- **Use when:** A proposal stalls with engineering or another function; a leader is afraid to speak up.
- **Quote:** "It is usually a problem with creating clarity or it is a problem with interpersonal challenges." (Onj5qWN69Cg, *How to Build Influence in High Quality Companies - Shreyas at Haas School of Business, UC Berkeley*)
- **Quote:** "All your problems are messaging problems." (2dkbuOSQoAM, *How to Get Promoted*)
- **Sources:** 3 of 85 (4 items)
- **Dated:** 2026-09-29
- **Grain of salt:** Opinion. "All your problems are messaging problems" is said in a promotion context and overstated by design.

## Hiring and team design


### SD-34. Founders must say what product they keep

- **Rule:** Before hiring a head of product, the founder states which product decisions they will keep owning; founders cannot simply delegate product judgment.
- **Use when:** A founder or exec hires a product leader, or hands a product to someone else.
- **Quote:** "You need to be clear what aspects of the product you're going to continue to own." (rQwLEdj6MoI, *Hiring Masterclass: How to Hire a Product Leader and Clearly Communicate What You Want to See*)
- **Quote:** "People who aren’t themselves excellent at product do not have the capacity to understand the significance of what" (2124676216603164823, *Founders who are not product-excellent misread founder delegation*)
- **Sources:** 3 of 85 (3 items)
- **Dated:** 2026-11-23
- **Grain of salt:** Opinion. The X post was captured truncated at "Show more", so its full argument is missing.

### SD-35. Assume the product-leader hire fails (older view)

- **Rule:** Roughly half of heads of product are gone in 12-18 months; treat failure as the default and design the hire against it.
- **Use when:** Any senior product hire.
- **Quote:** "you should assume that the default outcome of this process is failure" (TTtxsFy24Fk, *Hiring Masterclass: on hiring the right Head of Product, VP Product, SVP, CPO for your company*)
- **Quote:** "in 12 to 18 months, roughly about half of them are no longer in the job." (TTtxsFy24Fk, same)
- **Sources:** 1 of 85 (2 items)
- **Dated:** 2025-09-14
- **Grain of salt:** Self-reported figure, no source given. Pre-mortem logic holds either way.

### SD-36. Hire against a short, testable list

- **Rule:** Replace long job descriptions with three must-have, three should-have and three nice-to-have criteria (no table stakes), name the one 11-out-of-10 outcome, and give each interviewer specific criteria.
- **Use when:** Writing a role spec or setting up an interview loop.
- **Quote:** "what is the one thing that you want to be able to score them an 11 out of 10 on?" (rQwLEdj6MoI, *Hiring Masterclass: How to Hire a Product Leader and Clearly Communicate What You Want to See*)
- **Quote:** "So I like to assign specific bullet points to specific interviewers" (rQwLEdj6MoI, same)
- **Sources:** 2 of 85 (5 items)
- **Dated:** 2026-09-24
- **Grain of salt:** Opinion and his practice. Structured interviewing with assigned criteria is backed by general hiring research (not re-checked today).

### SD-37. Don't hire a known flaw on the hope of growth

- **Rule:** If a candidate has a significant job-relevant flaw, trust that instinct; people grow on their own timeline, and coaching they never opted into fails.
- **Use when:** A "they'll grow into it" hire; deciding whether to coach or move someone.
- **Quote:** "they do not grow on your timeline. They grow on their own timeline." (yjWagfR69k8, *The Hiring Mistake That Cost Me the Most*)
- **Quote:** "What I realized is that I got to listen to that intuition when I'm hiring people." (yjWagfR69k8, same)
- **Sources:** 2 of 85 (5 items)
- **Dated:** 2026-10-02
- **Grain of salt:** His anecdote (he names ego as the cause of his own mistake). Also says hiring managers prefer the already-qualified, which is an observation, not a recommendation.

### SD-38. Read people by their questions, not their answers

- **Rule:** Experienced candidates script the expected answers; the questions they ask, and how their understanding grows over the process, show their passion and type.
- **Use when:** Interviewing senior people; evaluating a vendor's or partner's team.
- **Quote:** "What shows their passion in the product is actually the question they ask you." (kETmsuG_TR4, *How to Spot Real Passion in Interviews*)
- **Quote:** "That will reveal more than anything else what hat this individual prefers." (xvse82GDSBc, *On Product Leader Hiring: How to Identify Operators, Craftspersons, and Visionaries*)
- **Sources:** 3 of 85 (6 items)
- **Dated:** 2026-10-05
- **Grain of salt:** Opinion. Unscripted behaviour is a sound signal; his read of it is intuition, not a validated rubric.

### SD-39. Talent shows up in the product and the market

- **Rule:** Judge a company's talent by the insight, pace and quality of what it ships and whether it wins; an easy hiring bar means weak colleagues.
- **Use when:** Evaluating a vendor, acquisition target, partner team or employer.
- **Quote:** "That is the ultimate and the best indicator of the quality of talent at a company." (whU8A_skSt4, *How to Do Reverse Interviews*)
- **Quote:** "Because the same easy process they use for you, they're going to use for everyone else." (whU8A_skSt4, same)
- **Sources:** 1 of 85 (3 items)
- **Dated:** 2026-10-05
- **Grain of salt:** Opinion aimed at job seekers. Market wins also reflect timing and luck, not only talent.

## Execution and craft


### SD-40. Execution has levels; process flavour is immaterial (older view)

- **Rule:** Basic execution is project management, process and communication; very good adds problem solving, contextual expertise (how decisions really get made) and goal setting; great adds creativity, foresight and persuasion.
- **Use when:** Leveling or coaching an operator; a debate about which agile variant to run.
- **Quote:** "To get to the great level with regards to execution, the core things are creativity, foresight, and persuasion." (fMyATLE4bnU, *A Masterclass on Execution: What Skills Make Product Managers OK, Very Good, and Great at Execution*)
- **Quote:** "The process, like do you follow agile this or agile that, it is immaterial." (fMyATLE4bnU, same)
- **Sources:** 1 of 85 (5 items)
- **Dated:** 2025-01-14
- **Grain of salt:** Opinion; his own ladder. Oldest rule in the book.

### SD-41. Decompose a skill, then fix liabilities

- **Rule:** Break a fuzzy skill into parts; eliminate liabilities, lift below-median skills to median, turn strengths into superpowers (LMS); a 10-30-50 profile across product senses is enough.
- **Use when:** Building a development plan for a PM, a team, or an AI-enablement skill track.
- **Quote:** "To improve a skill, you must first decompose it into smaller skills." (szldFUqpReo, *How to Get Unstuck in Your PM Career*)
- **Quote:** "To be a really top PM, we must also eliminate our liabilities." (fuQcYT2cIuA, *The LMS Framework*)
- **Sources:** 2 of 85 (7 items)
- **Dated:** 2026-09-06
- **Grain of salt:** Opinion and his coaching framework (commercial interest). Decomposition is well supported in skill-learning research generally (not re-checked today).

### SD-42. Mastery needs outside pointers (older view)

- **Rule:** Real skill is learned, not taught: a good coach or source gives pointers you pursue yourself, not the destination; outside prompts are a necessary condition.
- **Use when:** Designing training, enablement programmes or onboarding.
- **Quote:** "external prompts are a necessary condition." (EaVs1T8BfTQ, *The Role of Coaching in Reaching Mastery of Your Craft*)
- **Quote:** "It can be learned, but it cannot be taught." (hc189mxKZpM, *The 3 Types of PM Cultures: PM Serviced, PM Guided, PM Dominated. Shreyas at Haas School of Business*)
- **Sources:** 4 of 85 (6 items)
- **Dated:** 2025-09-01
- **Grain of salt:** Opinion; he is a paid coach arguing coaching is necessary (interest).

### SD-43. Skill is coachable; mindset is not

- **Rule:** Skills can be taught, but mindset (not shying from hard, ambiguous problems; not assuming you are near your ceiling) changes only when the person is ready; "playing product" is a mindset problem.
- **Use when:** Diagnosing why a capable person is not delivering; deciding whether training will help.
- **Quote:** "A skill is typically coachable, is typically teachable." (5WXcGS3OpVM, *The Mindset of Successful Product Managers*)
- **Quote:** "It is mainly about their underlying mindset." (2126489377648070951, *Playing Product vs. Doing Product*)
- **Sources:** 3 of 85 (5 items)
- **Dated:** 2026-11-28
- **Grain of salt:** Opinion. His "correlation" with PM success is an impression, not a measured correlation.

## Go-to-market


### SD-44. Marketing changes the minds of the right people

- **Rule:** All marketing is changing how a chosen audience thinks: pick the right people, understand how they think before trying to change it, and bring courage to hard problems; don't look down on distribution.
- **Use when:** Positioning, launch planning, internal adoption campaigns, or a builder team that avoids marketing.
- **Quote:** "The only correct answer to that question is you are trying to change people's minds one way or another." (s6tn68QKsoI, *Marketing Masterclass: 3 Things You Must Know to Successfully Position, Market, Sell Your Product*)
- **Quote:** "Moral aversion against marketing & distribution" (2107251952749080583, *Why smart product people avoid marketing*)
- **Sources:** 2 of 85 (5 items)
- **Dated:** 2026-10-05
- **Grain of salt:** Opinion. Most of the substance is from 2025-07; the 2026 X post only names why builders avoid marketing.

### SD-45. Pricing is never finished

- **Rule:** Treat pricing as permanent work in progress; even admired $100B+ companies have not got it right.
- **Use when:** A pricing decision is being treated as final, or a team delays launch to perfect pricing.
- **Quote:** "Pricing is always a work in progress." (2126733688599970303, *Pricing is always a work in progress*)
- **Sources:** 1 of 85 (1 item)
- **Dated:** 2026-11-28
- **Grain of salt:** Opinion, one short post. No method for how to iterate.

## Where they contradict themselves

- **SD-11 vs SD-12: AI for insight.** "I think people should not be using AI to get insights." (mDqMP-tRqwQ, 2025-08-19, *Don't Outsource Your Judgment to AI*) vs "learn how to read carefully, learn how to evaluate the AI outputs carefully." (yGe-SowXBvM, 2026-10-06, *How Can Junior PMs Build Product Sense in the AI Era*). Recency call: the later view wins. Use AI heavily, but do the thinking and read every output; keep original drafting human (his 2026-09-29 X post still says writing it yourself is clearer).
- **SD-05 vs SD-04: more customer contact.** "you must read each and every one of those 160 verbatim comments by users." (mDqMP-tRqwQ, 2025-08-19) vs "Talking even more isn’t going to do much" (2110393175525454315, 2026-10-14). Partly scoped away (the 2026 post is about the top 20% of builders), but the emphasis has moved from contact to judgment. Recency call: for strong teams, judgment first; for weak ones, read the raw words.
- **SD-26 vs SD-29: speed of a new leader.** "It always helps to take things a little slower than your instinct is" (Ta_Makc3F2k, 2025-09-24, *Building Trust as a Leader*) vs "So your job when you join a new team is to convey your competence as quickly as you can." (Onj5qWN69Cg, 2025-09-03, *How to Build Influence in High Quality Companies*). Both 2025; reconcile as "show competence fast, change things slowly".
- **SD-14 vs SD-15: coding and the PM role.** "I think it's a really poor idea to learn coding now, to counter the AI threat." (_m08VRsmxOg, 2025-07-11) vs "So, hey, a product-minded engineer might actually be a more effective individual on the team than a dedicated product manager." (NI66ShCGa20, 2025-06-18). Not a direct conflict (one is about PMs coding as a hedge, the other about engineers absorbing PM work), but together they imply the safer path is engineers learning product, not PMs learning code.
- **SD-37 vs SD-42: does coaching work?** "they do not grow on your timeline. They grow on their own timeline." (yjWagfR69k8, 2026-08-13, *The Hiring Mistake That Cost Me the Most*) vs "external prompts are a necessary condition." (EaVs1T8BfTQ, 2025-08-08, *The Role of Coaching in Reaching Mastery of Your Craft*). Recency call: coaching is necessary but only works on people who opted in; do not hire on the hope of it.

## Off-topic, filtered

79 of 276 items left out: personal job search and offers (1%-energy rule, choosing between offers, practice interviews, reverse interviews, asking the hiring manager's doubts, fractional PM economics); salary negotiation and money vs title; promotion tactics and choosing managers (great-manager lie, internal moves, delegating to your manager); career-motive essays (LinkedIn Envy, the Impact Lie, the Mission Lie, employment as a transaction, world-class and luck, "career is your most important product"); self-help and inner life (watching thoughts, habit-science skepticism, joy and suffering at work, creative flow timing, sense of lack, outlier-success downside); learning-diet advice (content as pointers, discard or own it, preferred learning style); one-off takes (a Robinhood product, current affairs, the human-skills poll, cohort company lists).
