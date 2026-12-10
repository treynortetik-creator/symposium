# Saraev rulebook

Built 2026-11-27 from 962 extracted items across 101 Nick Saraev videos (Haiku extraction, Opus spot-check and merge). Spot-check: 63/66 rules passed. Source list: SOURCES.tsv.

Rules distilled from public content. Not affiliated with or endorsed by Nick Saraev. Every rule cites its source.

**Reading it.** "Videos" = how many of the 101 videos carried an extracted item in the cluster (a lower bound, since Haiku took 3-12 items per video). It measures how often he says it, not whether it works. Every quote is an exact substring of its transcript (auto-transcribed audio, so "cloud code" = Claude Code, "NADAN" = n8n). Grain-of-salt types: his anecdote, self-reported numbers, course-seller incentive, survivorship, scripted example, dated tool advice, borrowed.

**The incentive, plainly.** He sells Maker School, a paid Skool community (third-party figure: $184/month, 90-day first-client-or-refund, terms not published). Maker School is named in **64 of the 101 transcripts**. "This is easy, anyone can do it, here is your first $1,500 system" is the sales pitch for that community. His income figures move between videos ($72K/mo, $92K/mo, $160K/mo combined, $170K+/mo, $400K/mo, $4M/yr profit, "close to ten million" total) and none is verified. Third-party figures suggest the community, not the agency, is the bigger earner.

**Who he is talking to.** Online agency builders scaling to $10K-$100K/month, selling B2B to digital businesses, mostly by cold email and Upwork. Rules that only fit that audience say so.

---

## Discovery and audits

### D1. Problem first, AI last: run the call on their business
- **Rule:** Spend about 70% of the call on their problems and goals, 20% on the solution, 10% on next steps. Open with "why are you here?", then background and numbers, what success means, what they already tried, and "why now?". Walk every customer contact point from first touch to retention.
- **Use when:** Every discovery or sales conversation.
- **Quote:** "I spend the first 70% of the call asking the customer about their business problems and their goals." (Fw8NGGnEchs, *STOP Selling AI Wrong: What Business Owners ACTUALLY Want*)
- **Quote:** "I always ask, why now?" (280vrwBDxzQ, *My High-Ticket Automation Sales Script*)
- **Videos:** 12 (18 items)
- **Grain of salt:** Opinion, consistent across years. Standard consultative selling (he credits Chris Voss's *Never Split the Difference*, hPIYRPXj_Vo). Low risk.

### D2. Put a dollar figure on the pain, and get them to say yes to it
- **Rule:** After the problem is named, quantify it (lost leads x value, staff hours x wage) using their own numbers, then ask "is that a fair picture?" before any solution.
- **Use when:** Before you mention a price or a tool.
- **Quote:** "Step two is to quantify the cost of the problem that you've just spent the last 20 or 30 minutes pressing on." (Fw8NGGnEchs, *STOP Selling AI Wrong*)
- **Quote:** "How much money is the customer currently making on their time?" (52yOx4nAGM8, *I Sold AI Automations for 749 Days: What I Wish I Knew Day 1*)
- **Videos:** 6 (10 items)
- **Grain of salt:** Opinion. Small owners often do not know their numbers; he admits "some social acuity is required" (QTWBgFLuNvY). Estimates must be conservative or the ROI pitch collapses.

### D3. Stated need is not the real need: use a driver tree
- **Rule:** Write the goal with a metric, an amount and a date; break it into 2-4 drivers; drill one layer deeper. The client's named problem ("our ads don't work") is usually a symptom.
- **Use when:** A client arrives with a solution already in mind.
- **Quote:** "there is a difference between a stated need and then an implicit need, a thing that somebody is not telling you." (Ozp3k4qzmHo, *The Four Key AI Consulting Basics (Full Framework)*)
- **Videos:** 2 (6 items)
- **Grain of salt:** Borrowed from management consulting (MECE trees, Minto pyramid); he says so. Only 2 videos, but the method is standard.

### D4. Audit the work by logging it, then sort into three buckets
- **Rule:** Log what you (or the owner) did every 30 minutes for at least three days; sort each task into unnecessary (cut), necessary and automatable (automate), necessary and not automatable (systematize).
- **Use when:** Finding what to automate in a small business, or in your own week.
- **Quote:** "Now, what we're going to do is we're going to take these tasks, which might be this massive, massive list, and we're going to turn them into three categories." (z1KP_Urfz5Q, *How to Systematize Your Business in Four Weeks (My Process)*)
- **Videos:** 3 (7 items)
- **Grain of salt:** Sound (cut before automating, same as Musk's "delete" step). Asking a busy owner for three days of time logs is a big ask; do it as a guided interview instead.

## Finding bottlenecks

### B1. The narrowest step caps the whole business
- **Rule:** Draw the business as a pipeline (marketing, sales, onboarding, delivery, retention). Find the narrowest stage, widen it, then find the next one. Do not automate everything at once.
- **Use when:** Deciding what to automate first.
- **Quote:** "in a closed pipeline, the fastest that the fluid in the pipeline will ever go is entirely determined by the width of the narrowest part of that pipeline." (wamAXd1V5C8, *The Theory of Constraints (& How It Earned Me $2.4M)*)
- **Quote:** "you'll make way more money for yourself or for the companies that you work with, if you spend a little bit of time trying to figure out what the bottleneck is and then building systems that alleviate that bottleneck versus just trying to do everything everywhere all at once." (yulWjh3rq28, *Claude Code for Marketing FULL COURSE 2027*)
- **Videos:** 7 (12 items)
- **Grain of salt:** Borrowed from Goldratt; he skips the "exploit before you elevate" step. The strongest idea in the corpus.

### B2. For small firms the bottleneck is usually intake
- **Rule:** Most small businesses have spare capacity everywhere except new leads; fix lead flow first. Once leads flow, fulfillment becomes the constraint.
- **Use when:** A small-business owner says "we need to be more efficient".
- **Quote:** "Most businesses have way too much capacity everywhere except for intake." (wamAXd1V5C8, *The Theory of Constraints*)
- **Videos:** 7 (9 items)
- **Grain of salt:** Opinion. True of new agencies (his audience); for an established local trade with a waitlist the constraint is often scheduling or labor. Check, don't assume.

### B3. Closer to money, higher price
- **Rule:** Systems that touch lead gen, sales and follow-up sell for far more than back-office automation. Promise money ("40 qualified leads a month"), not "efficiency".
- **Use when:** Choosing which bottleneck to pitch first.
- **Quote:** "average 350% higher project values than systems that solely touch the back end" (T5-RXi-Zk_g, *I Tested 900 AI Offers: Here's What Actually Worked*)
- **Videos:** 5 (11 items)
- **Grain of salt:** Self-reported data: 900 deals posted in his own community, no method shown. Direction plausible; the 350% is not a measurement.

### B4. Improve a money pipeline that already works, with a simple linear automation
- **Rule:** Make an existing revenue process a little better; avoid new pipelines and "all-in-one AI agents". Stop improving once it is good; only optimize again for a roughly 10x gain.
- **Use when:** A client asks for an AI agent that "does everything".
- **Quote:** "Focus on taking an established process that's already generating some sort of revenue for them and then just making that a little bit better." (cZuvJxmjdxU, *The Most Overrated AI Agents (+ What To Sell Instead)*)
- **Quote:** "So I would not sell AI agents as of the current time of this video." (whXs1RaQIDA, *Ranking Every AI Service You Can SELL in 2025*)
- **Videos:** 8 (11 items)
- **Grain of salt:** Dated (2025). His 2026-2027 videos sell agentic workflows. The underlying point (reliability, 0.9^5 = 59%) still holds.

### B5. Speed to lead and follow-up are the cheapest leak to plug
- **Rule:** About 40% of booked meetings no-show; every funnel needs a no-show follow-up loop, reminders, and a reply to new leads within minutes.
- **Use when:** Auditing any service business's front desk, phone and inbox.
- **Quote:** "but on average, you know, 40% of the time they'll flake." (3_p8yZsa3Uc, *Automation Agency Sales Process 101*)
- **Quote:** "I'll say time to lead is pretty big, and it's a pretty big low-hanging fruit that a lot of people just don't really seem to get." (Wq5zQPtNH1I, *AI Agency Owner Rates Every AI Automation He's Ever Made*)
- **Videos:** 9 (13 items)
- **Grain of salt:** 40% is his estimate. Speed-to-lead research is real but often misquoted. Still the easiest win to demo to a local owner.

## Offer packaging

### O1. Sell the outcome, not the technology
- **Rule:** Owners buy revenue, savings and time back. Keep the system a black box; lead case studies with the result.
- **Use when:** Writing any offer, pitch, case study or workshop title.
- **Quote:** "Business owners care about outcomes, not technology." (Fw8NGGnEchs, *STOP Selling AI Wrong*)
- **Videos:** 8 (16 items)
- **Grain of salt:** Opinion, universal sales advice. Caveat for a teaching offer: in a workshop, the tool *is* part of the product; frame the outcome, still show the tool.

### O2. Productize: a price, a time box, and a deliverable they can see
- **Rule:** Turn "I'll help with AI" into a named deliverable with a fixed price and a fixed timeline. Start from what the client sees (a report, a dashboard, a booked call) and work backward to tasks, roles and cost.
- **Use when:** Before the first sales conversation.
- **Quote:** "The way you do this, to make a long story short, is you add three things." (z1KP_Urfz5Q, *How to Systematize Your Business in Four Weeks*)
- **Quote:** "The deliverable isn't the lead. The deliverable is the form that the lead is coming in." (DvwR8Y8F5W0, *6-Step System To Productize Your Agency And Make $90K/mo*)
- **Videos:** 13 (18 items)
- **Grain of salt:** Standard productized-service advice, consistent across years. Low risk.

### O3. Land small, then expand into a retainer
- **Rule:** Sell a fast templated first win, then pitch a monthly retainer right at delivery. Retainers bundle extras (strategy call, maintenance, chat access) rather than hours; offer 2-3 tiers.
- **Use when:** Designing the ladder from first sale to recurring revenue.
- **Quote:** "And then that would allow me to upsell them to a monthly retainer that might be $3,000, $4,000 or $5,000 a month." (T7qAiuWDwLw, *How I Hit $25,000/mo Selling Automation Services*)
- **Quote:** "That client over their lifetime paid me over 16 grand." (ite9u07MhsM, *How I Went From Charging $500 to $21K for AI Infrastructure*)
- **Videos:** 15 (30 items), his most repeated business idea
- **Grain of salt:** His anecdotes, survivorship (the $500 client who became $16K is the one he remembers). Retainer prices are for funded digital businesses.

### O4. Reverse the risk with a guarantee on an outcome
- **Rule:** Conversion = cheapness x ease x desire / risk. Guarantee a measurable outcome ("20 booked meetings in two months or your money back"), never a feature.
- **Use when:** Prospects hesitate on price or trust.
- **Quote:** "It's cost times ease times desire, all divided by risk." (ArNmQRpctIc, *How to Create No-Brainer Offers for Your Automation Agency*)
- **Quote:** "What I mean by this is you will increase your top of funnel by 300% for maybe a reduction in your bottom line of 10% or so." (Td8ymV1Cc_8, *Stop Selling Workflows, This Will Make You More Money*)
- **Videos:** 8 (15 items)
- **Grain of salt:** The formula is Hormozi's value equation rearranged. "300% for 10%" is illustrative math, not data. He sells his own course on the same guarantee.

### O5. The market is shifting from building to teaching (his 2027 view)
- **Rule:** As agents commoditize builds, expect more of the work to be workshops, team training and embedded upskilling: teach Claude generally, then Cowork tactically, and have the client's admin roll out skills you built.
- **Use when:** Deciding between a training offer and a build offer.
- **Quote:** "It's going to shift to workshops. It's going to shift to team training." (638GQZ9UZ4w, *What I'd Learn Instead of AI Automation in 2027*)
- **Quote:** "One big thing that I've been doing recently is going into teams and then teaching them how to use Claude in a general sense, then teaching them specific tactical ways to use Claude cowork." (638GQZ9UZ4w)
- **Videos:** 1 (5 items)
- **Grain of salt:** One video, a forecast, and he just added a workshop section to Maker School ("insert sales pitch here", same video). Independent research points the same way for small business (education sells in SMB).

### O6. He picks digital, mid-ticket, lightly regulated niches and avoids local
- **Rule:** A good niche is digital, earns $1,000+ per customer, and has few regulations. Local brick-and-mortar has a small lead pool, low tech literacy (calls become education) and thin margins.
- **Use when:** Choosing a buyer type; read the salt line before applying.
- **Quote:** "basically local businesses are generally not a good client profile to go for because of three major issues" (TxMAUMUn-is, *Why I Don't Sell AI to Local Businesses (Despite What Gurus Claim)*)
- **Quote:** "A lot of your sales calls just end up being education as opposed to selling." (TxMAUMUn-is)
- **Videos:** 5 (14 items)
- **Grain of salt:** His reasons are specific to a cold-scraping model (200 local leads is too few to A/B test copy). If the channel is warm local intros and the product is education, two of his three objections flip. His margin story (a $2M business keeping 6-10%) is one anecdote. He contradicts it (see below).

### O7. What he would automate for a local service business
- **Rule:** One source of truth (a project manager), booking link sent during the call, reminders a week, a day and two hours out, quotes by text while on the line, invoice on "job done", review request on completion, timed follow-up offers to past customers, after-hours answering.
- **Use when:** Building the menu for a trades or services client.
- **Quote:** "But if I were to do this perfectly optimally, I'd probably have a service reminder for a week out if you booked it over a week out, a day before, and then I'd have it like a couple of hours before, before your plumber or whatever actually takes off." (4ryBQ9P_p64, *How I'd Automate a Plumbing Company in 15 Steps (AI & More)*)
- **Quote:** "That's hyper-leverage, and it allows you to use your time on things that are more important." (4ryBQ9P_p64, on lead aggregators, ads and SEO over door-knocking)
- **Videos:** 5 (12 items)
- **Grain of salt:** One thought-experiment video, not client work. His review tactic (discount for a review) breaks Google's policy and risks the FTC rule; see the skeptic check. He also says AI voice callers "do not make sense" for most local services yet.

## Pricing

### P1. Price a fraction of the value you quantified
- **Rule:** Charge a share of the dollar value from D2, not hours. The share he quotes ranges from 10% to 50% (savings can carry a higher share than revenue). Outcome pricing (per booked meeting, revenue share) only when you control the outcome and have vetted the partner.
- **Use when:** Any fixed-price quote.
- **Quote:** "And so, generally, you always want to charge a small fraction of the value that you are providing, and the fraction is anywhere from 10 to 30% on average." (jyFqnQqkS64, *Copy & Paste THIS Proposal Template to Make $10K/mo*)
- **Quote:** "Generally speaking, the portion that you can pitch is somewhere between 30 to 50%." (ite9u07MhsM, *How I Went From Charging $500 to $21K*)
- **Videos:** 10 (21 items)
- **Grain of salt:** Opinion; the percentage moves in every video (contradiction #2). Value pricing is mainstream; his numbers are not. Use the low end until you have a case study.

### P2. Floor the price at cost / (1 - margin)
- **Rule:** Add up internal cost (your hours at a freelancer rate x 1.25, tools), divide by one minus the target gross margin. Use specific numbers ($4,965, not $5,000). If asked to discount, cut scope, not price. Add a premium for a client who looks difficult.
- **Use when:** Setting a productized price or checking a value-based quote is not underwater.
- **Quote:** "It's internal cost divided by, and then in brackets, one minus the desired profit margin." (z1KP_Urfz5Q, *How to Systematize Your Business in Four Weeks*)
- **Videos:** 8 (15 items)
- **Grain of salt:** Plain arithmetic; sound. The "non-round prices convert better" claim is unsupported opinion.

### P3. The beginner ladder: pilot, hourly, fixed, retainer
- **Rule:** New sellers move from free or cheap pilots to hourly ($35-60/hr), then fixed projects ($1,500+), then retainers ($2,000+/month); raise about 30% after each win.
- **Use when:** Setting first prices with no track record.
- **Quote:** "What I'd recommend you price at is between 40 to 60 bucks an hour." (NsQWWnu7vzI, *Complete Guide to Pricing Automation Services*)
- **Quote:** "generally speaking, if you're a beginner, charge like $1,500 or more for your project." (NsQWWnu7vzI)
- **Videos:** 10 (15 items)
- **Grain of salt:** Opinion for online freelancers competing on Upwork. Independent data (2026-08-27 research) shows independents publicly selling AI work at $85-110/hr, above his beginner band. His $35/hr example (bao3ogOcpiw) is below his own floor.

### P4. Cash before work
- **Rule:** 50% up front on fixed projects; never start before money lands; a deal is closed when paid, not when agreed; attach the invoice to the proposal so they sign and pay in one step; ask for payment in the delivery email.
- **Use when:** Every engagement.
- **Quote:** "So, you know, just never start the project until you actually have some type of payment coming through." (3_p8yZsa3Uc, *Automation Agency Sales Process 101*)
- **Quote:** "If your project sizes are on average less than $25,000, agreements don't matter, especially in a digital world." (eex1XkQwoMc, *My Worst Mistakes Running An AI Automation Agency*)
- **Videos:** 10 (12 items)
- **Grain of salt:** His anecdote ("probably 30%" of assumed closes never paid). Sound practice. The "agreements don't matter" line is about enforcement cost, not a reason to skip a short written scope.

## Sales

### S1. Run the call; show, don't demo
- **Rule:** Set the agenda yourself, screen-share a similar build you already have, check the temperature before pricing, give the price last as an investment, then stop talking. Frame it as one owner showing another something useful.
- **Use when:** Any sales call.
- **Quote:** "But you can leverage that during the sales call by actually like screen sharing and going onto your make.com, Zappi, or N8N account, and just showing them some of the automations that you built that are similar." (280vrwBDxzQ, *My High-Ticket Automation Sales Script*)
- **Quote:** "Two important parts here for beginners: the first is, again, always frame it as an investment." (bMmlCPLDk1c, *How I Would Start AI Consulting in 2026*)
- **Videos:** 7 (12 items)
- **Grain of salt:** Opinion, conventional. He contradicts himself on closing on the call (#4 below).

### S2. Problem-first proposal, sent fast
- **Rule:** At least half the proposal restates their problem in their words; then solution, investment, a 3-4 clause agreement. Send within 24 hours (he often generates it during the call from a short form or the call transcript).
- **Use when:** After every discovery call.
- **Quote:** "So, at LeftClick, we follow a problem-first framework, which just means at minimum, at least 50% of the entire proposal is just about diagnosing the problem and paraphrasing that problem to illustrate that we know what they're talking about." (jyFqnQqkS64, *Copy & Paste THIS Proposal Template*)
- **Quote:** "Do everything for them within the 24 hours." (280vrwBDxzQ, *My High-Ticket Automation Sales Script*)
- **Videos:** 12 (19 items)
- **Grain of salt:** Opinion plus demos. Sound. The proposal generator is also one of the systems he sells, so he has a reason to push it.

### S3. Revenue work first, every day, for 90 days before judging
- **Rule:** Block the first two hours daily for outreach and follow-up, no technical work; count inputs, not results; sell before you build (70% sure is enough); don't pivot for 90 days.
- **Use when:** Weekly planning; whenever building feels more comfortable than selling.
- **Quote:** "My actual personal recommendation for technical people is to legitimately set aside two hours every morning, set a timer for two hours, and know that you cannot do anything technical in that two-hour time period." (TogW_Ivkp1Y, *Why Technical Skills Won't Get You AI Automation Clients*)
- **Quote:** "After that, I'd recommend setting a no change rule for 90 days." (mE4gqfLBAYs, *The REAL Reason You're not Signing AI Automation Clients*)
- **Videos:** 12 (23 items)
- **Grain of salt:** Opinion and survivorship. 90 days matches his course's refund window. The point (builders over-build, under-sell) is well observed.

### S4. Borrow credibility before you have case studies
- **Rule:** Free vendor certifications, partner and creator directories, journalist expert-quote services, cheap trade-show booths, alumni logos, rebuilt free systems as demos, and "Google me".
- **Use when:** No track record yet.
- **Quote:** "A lot of these certification programs are also completely free." (breoPPRHFfo, *If you're struggling to land your first AI client, watch this*)
- **Quote:** "What you do is you sign up to a partnership or creator program with the brands that are big in your target industry." (breoPPRHFfo)
- **Videos:** 6 (11 items)
- **Grain of salt:** His anecdotes. Buyer research ranks certifications low (23.2%, Hinge 2014, aged) and referrals first (56.5%). Borrowed logos can read as padding.

## Onboarding

### N1. Onboard in a sequence that kills buyer's remorse
- **Rule:** Receipt at once, a personal thank-you within about five minutes, a kickoff call within 24-48 hours where you set up their accounts and 2FA live on screen-share, a written win condition, a fixed communication cadence (short updates every 1-2 days, a daily response window).
- **Use when:** The moment money lands.
- **Quote:** "Okay, so first things first, the three big problems that onboarding solves." (hRBL6ISvB3s, *How to Onboard Clients for Your Automation Agency In 41 Minutes (No BS)*)
- **Quote:** "The win condition sounds super fancy, but it's basically just like, hey, how are we going to know when our project is done?" (hRBL6ISvB3s)
- **Videos:** 9 (25 items)
- **Grain of salt:** Opinion; his "5-10x retention" claim for onboarding is self-reported. The steps are cheap and sensible.

### N2. Client owns the accounts; scope and timelines in writing
- **Rule:** The client signs up with their own email (not Google/Facebook login); you keep their logins in a password manager, one vault per client; keys in .env, never card numbers. Quote a reasonably generous timeline and beat it; state scope in writing and re-quote anything outside it.
- **Use when:** Kickoff and any change request.
- **Quote:** "And instead of having maybe one or two big accounts where you have 10 or 15 clients under you, I recommend that you just have a password manager and then just have 10 or 15 different client usernames and passwords in that password manager." (dVKYcbqlteo, *How to Manage an Automation Project (Account Set Up, Delivery, Etc)*)
- **Quote:** "So, one of the simplest ways to retain your automation clients and to basically multiply your revenue is to set a reasonably generous schedule, not super generous, but reasonably generous, and then just exceed the expectations by delivering ahead of it." (hRBL6ISvB3s)
- **Videos:** 11 (15 items)
- **Grain of salt:** Sound practice, low risk. A password manager with shared vaults beats holding raw credentials.

## Delivery

### V1. Start every client from a template
- **Rule:** Keep a library of tested templates and blueprints; each client is the last 10-20% of customization. Archive every client build so it becomes the next template.
- **Use when:** Every build.
- **Quote:** "Instead of you doing all of the work from 0% to 100%, you do the work from 90% to 100%." (XlYQa0GgfaU, *5 More Automations You Can Sell Today for $1,500 (Or $10,000)*)
- **Videos:** 10 (11 items)
- **Grain of salt:** Sound. Free template libraries now exist (n8n's 14,414 public templates (n8n.io/workflows, 2026-11-27), Anthropic's small-business plugin), which also lowers what clients will pay for a "template".

### V2. Map it, then prove the hardest step first
- **Rule:** Mind-map the flow with the client, mark every uncertain step as an API call and check it can be done, build the hardest step before the easy ones, then an MVP.
- **Use when:** Scoping any automation.
- **Quote:** "Verify that the hardest thing A is possible and B, like you know what you need in order to do it." (bHmmJu7PBZY, *Watch Me Build A Client Onboarding System Using Hidden APIs*)
- **Videos:** 7 (11 items)
- **Grain of salt:** Sound engineering practice. His "hidden API" trick (replaying a platform's internal requests) breaks without notice and may breach terms; avoid it for clients.

### V3. The handoff is the product: SOP, video, then ask
- **Rule:** Deliver a written SOP plus a short recorded walkthrough; present it well (clients judge the tip of the iceberg). In the delivery email ask for payment, do not invite revisions, batch revisions after a 24-hour wait, and pitch the next project while goodwill is high.
- **Use when:** Every delivery.
- **Quote:** "I will record a video at the end of every one of my projects and then I'll deliver it alongside the systems." (hPIYRPXj_Vo, *5 Things I Wish I Knew About Automation Agencies Before I Started One*)
- **Quote:** "I will never explicitly ask for revision requests." (A7rmXS-3Wc0, *My Step-by-Step Automation Agency Delivery Process (Copy)*)
- **Videos:** 7 (15 items)
- **Grain of salt:** The SOP and video are sound. "Never ask for revisions" optimizes his margin, not adoption; independent research found about half of delivered automations go unused (2026-08-27 web research), so a follow-up check is worth more than a clean close.

### V4. Use the model for judgment, code for everything else
- **Rule:** Keep steps few and deterministic; let the LLM classify or route, then let fixed logic act. Five steps at 90% each succeed 59% of the time. Prefer a form over free-text parsing.
- **Use when:** Designing any AI workflow.
- **Quote:** "A good way to think about this is if each step has a 90% success rate, a five-step task mathematically is 0.9 raised to the 5 equals 0.59." (bA-WmidVSGo, *the n8n killer? AGENTIC WORKFLOWS: Full Beginner's Guide*)
- **Videos:** 7 (10 items)
- **Grain of salt:** Simple probability, assumes independent steps. Sound.

### V5. Test end to end, run it ten times, keep a human before anything ships
- **Rule:** Run the whole flow on real data before handoff; run each AI task about ten times and score it (yes/no checks are less noisy); a person reviews outreach, content and anything customer-facing before it sends.
- **Use when:** Before any delivery or any automated send.
- **Quote:** "So in my case, for every task that I gave it, everything that I've just mentioned, I had it do it 10 times." (rvkjS3YoVio, *Can Claude Run a $1M/Yr Business? I Tested It on Mine..*)
- **Quote:** "I would always, given the volume of the task, the fact that I'm sending this stuff out to tens of thousands of people, I would almost always at least have a person looking it over before it runs." (MxyRjL7NG18, *AGENTIC WORKFLOWS: Build & Sell AI Automations (2026)*)
- **Videos:** 13 (19 items)
- **Grain of salt:** Sound; consistent from his 2024 Make.com videos to his 2026 Claude Code ones. Ten runs is a rule of thumb, not a statistic.

## Tools and stack

### T1. One boring platform, cloud-hosted, mastered for 90 days
- **Rule:** Pick one platform and stay three months; prefer cloud-hosted tools over self-hosting; run the business on cheap defaults (Google Sheets as CRM, one project manager as the source of truth, Stripe, a booking tool with webhooks, a proposal tool, Loom).
- **Use when:** Choosing a stack for yourself or a client.
- **Quote:** "Spend three whole months in it." (52yOx4nAGM8, *I Sold AI Automations for 749 Days*)
- **Quote:** "Anyway, focus on cloud solutions wherever possible." (CF7MvZYWu-k, *I Studied 200 Automation Agencies: Here's What Works In 2025*)
- **Videos:** 14 (18 items)
- **Grain of salt:** Dated tool advice: his featured platform moved from Make.com (2024 titles) to n8n (2025) to Claude Code (2026, inferred from video titles), and he now says drag-and-drop is declining. The "stay put" rule survives; his picks do not.

### T2. The agentic ladder: prompt, skill, loop, routine
- **Rule:** Do it by hand first and confirm the output; save anything you repeat as a skill; schedule it locally as a loop; move it to a cloud routine when it must run with the laptop off. Keep directives (plain-language SOPs) apart from execution scripts. Plan before building, keep CLAUDE.md short, start fresh sessions, give the agent a way to check its work.
- **Use when:** Building with Claude Code or Cowork.
- **Quote:** "Loops run while your laptop is on. And routines work regardless of whether or not your laptop is on." (yulWjh3rq28, *Claude Code for Marketing FULL COURSE 2027*)
- **Videos:** 15 (24 items)
- **Grain of salt:** Dated and fast-moving (product names and limits change monthly).

## Client management

### C1. Keep what you have; keep the human moments human
- **Rule:** Retention beats acquisition: under-promise, over-deliver, earn referrals. Automate behind the scenes but not what the client (or their customer) personally experiences; replacing a setter or a first call with AI can lose more than it saves.
- **Use when:** Deciding what not to automate.
- **Quote:** "And retention is always better than new acquisition." (xa3DIsTMMM0, *Fix 90% of Your AI Automation Agency Problems in 30 Days*)
- **Quote:** "we still automate the hell out of stuff behind the scenes, but we don't automate anything that the client personally experiences." (Td8ymV1Cc_8, *Stop Selling Workflows*)
- **Videos:** 8 (10 items)
- **Grain of salt:** Opinion; his setter math ($3K saved, $7K lost) is a hypothetical. The principle is a good filter for a local business where relationships are the brand.

### C2. Hire last
- **Rule:** Productize and automate before hiring; when you must hire, pay for a real test task before any interview.
- **Use when:** Capacity runs out.
- **Quote:** "you should hire last. You shouldn't hire first." (zAMoAWA_BOE, *How to Hire Devs For Your Automation Agency*)
- **Videos:** 6 (13 items)
- **Grain of salt:** Opinion from someone who later ran a 15-20 person team. Contradicted by his own "productize, then hire to deliver" (contradiction #7).

## Lead generation

### L1. The best lead gen is unsexy
- **Rule:** For beginners: cold email, Upwork, niche communities, warm network. Content and YouTube come later, after a credible result.
- **Use when:** Picking a first channel.
- **Quote:** "So, yeah, as I mentioned before, best lead gen, always unsexy." (52yOx4nAGM8, *I Sold AI Automations for 749 Days*)
- **Videos:** 9 (14 items)
- **Grain of salt:** His channel ranking is built for online B2B; cold email is his favorite (and his community teaches it). Independent data: referral and local networks beat cold for consultants (2026-08-27 research), and he earns from YouTube himself.

### L2. Warm network and communities before strangers
- **Rule:** Message past clients and contacts first; ask "do you know anyone who could use X?" rather than "will you buy?". Join the communities your buyers are in, show up and post solutions daily; trust builds in two to three months.
- **Use when:** Week one of any new offer.
- **Quote:** "What you do is you say, Hey, do you know anybody that might be interested in X, Y, and Z product?" (_zPkPW4ALDo, *I Asked 1,000+ AI Agency Owners How They're Signing Clients*)
- **Quote:** "The big thing is really you need patience." (_zPkPW4ALDo, on niche communities)
- **Videos:** 8 (11 items)
- **Grain of salt:** Opinion; matches independent buyer data (referral 56.5% of what convinces buyers, Hinge 2014, aged). The most transferable lead-gen rule here.

### L3. Give something real before you ask
- **Rule:** Lead with a custom asset (a short personalized video, a free fix, a mock-up on their data) that looks like hours of research, then ask for a few minutes.
- **Use when:** Any first contact with a prospect who does not know you.
- **Quote:** "The point is that it needs to be so hyper-customized that the person on the other end of the line gets the impression that you sat down, literally physically sat down for two hours, research everything about them, then created it and handed it to them before you even asked for a second of their time." (CF7MvZYWu-k, *I Studied 200 Automation Agencies*)
- **Videos:** 7 (10 items)
- **Grain of salt:** His "5-15% reply" figure for asset outreach is self-reported. Reciprocity is well established; the cost is your time per prospect.

### L4. Personalize at scale, check the list, review before sending
- **Rule:** Keep a human-written template and let AI fill short, specific fields from each prospect's data; test-scrape a sample and require about 75-80% in your target profile before the full pull; dedupe; a person reviews before a mass send.
- **Use when:** Any outbound list.
- **Quote:** "As long as more than 15 out of 20 are in my ICP, we're good." (yulWjh3rq28, *Claude Code for Marketing FULL COURSE 2027*)
- **Videos:** 13 (19 items)
- **Grain of salt:** His reply-rate claims range from 2-5% (realistic, matches 2026 vendor benchmarks) to "about 20%" (his best case). Volume cold email to a small town burns the town.

---

## Price points he names (for reference, not for copying)

All are his words; most are "you can sell this for" claims or scripted examples, not invoices. Context: online B2B buyers.

| What | His figure | Video | Kind |
|---|---|---|---|
| Simple single automation (proposal generator, coach systems, follow-up) | $1,500+ each | jBF48jNWPJE, jUMPw_MgkVg, T9diMzLIpqQ | "can sell for" |
| High-ROI system range | $1,500-10,000 | cZuvJxmjdxU, __MC1lnyz8Q | intro claim |
| AI proposal system | $1,500-5,000 "agencies typically charge" | JFRmgIGVuMY | unsourced |
| Website chat / lead agent | $1,000-2,000 | JFRmgIGVuMY | unsourced |
| CRM system | $5,000-10,000 "routinely" | QJ7Kinz7wgk | self-reported |
| Content generation system | $5,000-15,000 | uuOdz4I9h6E | self-reported |
| Templated cold-email system | $1,300 (cost him <$50, <45 min) | ArNmQRpctIc | his anecdote |
| One-off straightforward build | $3,000-6,000 | dVKYcbqlteo | his practice |
| Beginner hourly | $40-60/hr (also $35 in bao3ogOcpiw) | NsQWWnu7vzI | advice |
| Beginner project floor / pro floor | $1,500 / $5,000 | NsQWWnu7vzI | advice |
| Beginner subscription floor / pro | $2,000/mo / $4,000/mo | NsQWWnu7vzI | advice |
| Retainer after a quick win | $3,000-5,000/mo (up to $15,000) | T7qAiuWDwLw, OLwEtOEF36A | advice |
| Example retainers | $3,500, $3,550, $3,770, $5,225/mo | RmYTguzXrVM, bao3ogOcpiw, itA4M364nd8, Fw8NGGnEchs | scripted examples |
| Per booked meeting | $100-200 | __MC1lnyz8Q | option |
| Productized vs bespoke | 20-30% of bespoke price | NsQWWnu7vzI | his estimate |
| After-hours AI answering (guest's price) | $300-500/mo, "five times that" possible | afsAse1Xpl0 | speculation |

## Where he contradicts himself

Text in quote marks is verbatim; the rest is paraphrase.

1. **Local businesses.** "I really don't think that they are" a goldmine (TxMAUMUn-is), and pick digital over local niches (8HL0IwuuqMQ, OLwEtOEF36A). Yet a full video on automating a plumbing company (4ryBQ9P_p64), "I've sold to, I mean, over 100 local businesses" (TxMAUMUn-is), and booking-to-CRM flows are "crazy effective for small to medium-sized businesses" because many "lack organization" (2GZ2SNXWK-c).
2. **What share of value to charge.** 10-30% (jyFqnQqkS64); 10-20% of annual value, or 30-50% monthly (QTWBgFLuNvY); 30% of revenue created, about 50% of savings (QTWBgFLuNvY); 30-50%, with revenue-based at 20-30% (ite9u07MhsM); 25% of savings, and he has never charged more than about half the savings (owdN96DwdT4).
3. **Hourly.** Hourly billing is "the worst way to price" (NsQWWnu7vzI), yet start hourly to learn client management (owdN96DwdT4). Charge $40-60/hr and not much lower or buyers doubt you (NsQWWnu7vzI), yet "let's say $35 an hour" (bao3ogOcpiw), and underbid to win first reviews (afsAse1Xpl0, m4yA2A-gPwk).
4. **Closing on the call.** Don't ask for money on the call; send the proposal within 24 hours (280vrwBDxzQ, PRxtWdI3xvA). Yet a one-call close with the proposal bundled (3_p8yZsa3Uc) and a proposal generated before the prospect hangs up (UVLeX600irk, JFRmgIGVuMY).
5. **Custom work.** Do custom projects for the first 0-3 months to pay down "knowledge debt" (52yOx4nAGM8), yet doing custom projects too long was a top mistake (eex1XkQwoMc). Reconcilable: a little custom, then template.
6. **Drag-and-drop tools.** Their share of projects is falling relative to code (638GQZ9UZ4w), yet visual builders still win because a client can see the boxes and arrows (Ob5Vu-gD3mo, 5rNu19PfgFg).
7. **Hiring.** "you should hire last" (zAMoAWA_BOE; also T11bzHVsdMQ), yet the strongest path is a productized service plus "the skill necessary to hire people to implement those services" (afsAse1Xpl0), and a three-person team could reach $100K/month (miYIg4F9aE4).
8. **Timelines.** "timelines are almost entirely bullshit anyway" (UVLeX600irk), yet a generous timeline you beat is one of "the simplest ways to retain" clients (hRBL6ISvB3s).
9. **Guarantees.** Always guarantee outcomes (kChb6HrYOeE), yet only tie pay to outcomes you control, and vet partners before a revenue share (owdN96DwdT4, __MC1lnyz8Q).
10. **AI agents.** "I would not sell AI agents as of the current time of this video" (whXs1RaQIDA, 2025), yet agentic workflows are the thing to sell and managed agents "Kills n8n" (title of Ob5Vu-gD3mo; bA-WmidVSGo). A dated view, not a lie: check the year.
11. **His own income.** $72K/month (at least 15 videos); "over $160K a month in combined revenue" (breoPPRHFfo); "$100,000 last month" (T11bzHVsdMQ); "over 170 grand a month" (52yOx4nAGM8); "over $400,000 this month" (8rVQuZlRaqo); "over $4 million a year in profit" (QoQBzR1NIqI); "close to $10 million through AI automation" (638GQZ9UZ4w). Different businesses and years; none verified.

## Tools he names

Counts are transcripts (of 101) that mention the tool, by case-insensitive search including common mis-transcriptions. Licences checked 2026-11-27 where marked.

| Tool | What he uses it for | Videos | Open-source / prebuilt? |
|---|---|---|---|
| Make.com | No-code workflows; his beginner pick (2024-25) | 67 | Proprietary SaaS; public template gallery |
| Upwork | First clients, hiring, lead source | 45 | Marketplace |
| ChatGPT / OpenAI API | Icebreakers, proposals, parsing | 43 | Proprietary |
| n8n | Complex workflows; free if self-hosted | 40 | Source-available ("fair-code" Sustainable Use License, not OSI open source); 14,414 community templates (2026-11-27) |
| ClickUp | Project manager as source of truth, hiring pipeline | 38 | Proprietary |
| Slack | Client comms, alerts, positive-reply dumps | 36 | Proprietary |
| Google Sheets | Lightweight CRM, lead database | 33 | Proprietary, free |
| Zapier | Mentioned as the alternative | 28 | Proprietary |
| Loom | Delivery walkthroughs, video outreach | 24 | Proprietary, free tier |
| Apify | Scraping (Apollo, Google Maps, comments) ~1 cent/result | 23 | Platform proprietary; many actors open-source |
| Claude Code | Agentic builds, skills, routines (2026+) | 22 | Proprietary (Anthropic); skills and plugins are open repos |
| PandaDoc | Proposals with invoice attached | 22 | Proprietary |
| Apollo | Lead database | 21 | Proprietary |
| Notion | Docs, light PM | 21 | Proprietary |
| Stripe | Invoices, payment triggers | 19 | Proprietary |
| Typeform | Intake and discovery forms | 18 | Proprietary |
| Instantly | Cold email sending, warm mailboxes | 17 | Proprietary |
| Linear | Shared human/agent task queue | 14 | Proprietary |
| SmartLead | Cold email alternative | 13 | Proprietary |
| Gemini | Alternate model / IDE | 12 | Proprietary |
| Any Mail Finder | Email enrichment | 10 | Proprietary |
| Airtable / Monday.com | Databases, PM | 9 / 9 | Proprietary |
| Claude Cowork | Team AI rollout in workshops | 8 | Proprietary (Anthropic); takes plugins |
| Chrome DevTools MCP | Browser control for agents | 8 | Open source (Google) |
| Modal | Hosting agent scripts as webhooks | 7 | Proprietary, pay per use |
| Cal.com / Calendly | Booking with webhooks (he prefers Cal.com) | 7 / 6 | Cal.com open source (now `calcom/cal.diy`, MIT); Calendly proprietary |
| Netlify | Free static hosting | 6 | Proprietary, free tier |
| HubSpot | Free certification, CRM | 6 | Proprietary |
| Fireflies | Call transcripts | 4 | Proprietary |
| Supabase | App auth and database | 4 | Open source (Apache-2.0) |
| LeadMagic | Enrichment | 4 | Proprietary |
| Ollama / OpenRouter | Local or cheap models behind Claude Code | 3 / 1 | Ollama open source; OpenRouter proprietary |

## Skeptic check (web, 2026-11-27)

| His claim | What holds up | Sources |
|---|---|---|
| Builds sell for $1,500-10,000; retainers $2,000-15,000/month; charge 10-50% of value | **Partly.** No independent survey exists; every "consensus" page found is a vendor blog. Verified independents publicly sell AI work at $85-110/hr; small-agency builds $500-5,000 per workflow; solo retainers around $7,500/mo; UK group-workshop day rates £600-1,200. His numbers are the top of an online-B2B market, not a floor. | [lilachbullock.com](https://www.lilachbullock.com/how-to-price-ai-services-small-business-clients/) (search result, UK, 2026) |
| Anyone can land a first client in 90 days (Maker School's guarantee) | **Unverified, and self-interested.** Price $184/mo and the 90-day refund are reported only by third-party, affiliate-linked reviews; refund terms not public. An insider in the same niche says most revenue there comes from the community, "not from AI agency". | [aifunnelinsider.com](https://aifunnelinsider.com/maker-school-review/) (2026-10-17, third party); 2026-08-27 research (Trabzada quote, verified then) |
| Local businesses are poor buyers (low tech literacy, calls become education) | **The fact holds; the conclusion depends on the offer.** Census BTOS: national AI use 19.8% (2026-05-03); use "didn't change significantly among firms with fewer than 20 employees" from 2025-12-14 to 2026-05-03; under 20% of firms with four or fewer staff use AI. Low adoption means education is needed, which is a cost for a builder and the product for a trainer. | [census.gov](https://census.gov/library/stories/2026/05/ai-use-businesses.html) (fetched 2026-11-27, published 2026-05-26) |
| Cold email gets 2-5% replies (up to "about 20%") | **2-5% holds; 20% is an outlier.** Instantly 2026 benchmark (calendar 2025): average 3.43%, top quartile 5.5%+, top 10% at 10.7%+. Hunter reports 4.5%; Smartlead 0.74% across 850M emails. Vendor data, self-selected. | [instantly.ai](https://instantly.ai/cold-email-benchmark-report-2026) (fetched 2026-11-27); [hunter.io](https://hunter.io/the-state-of-cold-email), [smartlead.ai](https://www.smartlead.ai/benchmarks) (search results) |
| Offer a discount for an "honest review" (plumbing video) | **Does not hold for Google.** Google Maps policy lists "Offer incentives – such as payment, discounts, free goods and/or services" as fake engagement, and "Incentivized or Biased Reviews... will be removed". The FTC rule (16 CFR 465, published 2024-08-22) bans incentives conditioned on sentiment. Ask every customer, offer nothing. | [Google contribution policy](https://support.google.com/contributionpolicy/answer/7400114) (fetched 2026-11-27); [FTC press release](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials) (2024-08) |
| n8n is free if you self-host | **True for your own use, murky for clients.** n8n's Sustainable Use License allows internal business use; n8n support says hosting clients' workflows and credentials on your own instance needs an Enterprise licence. Building on the client's own instance or n8n Cloud account is the clean route. | [n8n license FAQ](https://docs.n8n.io/n8n-community-license/community-license/license-faq), [n8n support](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case) (search results, 2026-11-27) |
