# Lauren Tan rulebook

Built 2026-11-28 from round 1 (2026-11-23: AIE talk, YC Light Cone, Pocock livestream, Palmer Q&A, 503 X posts, three X articles) and round 2 (235 items from 32 sources, Haiku extraction, Opus spot-check, 39/47 pass). **39 rules** (attribution pass 2026-11-28: every quote's speaker checked in context, 0 replaced, 0 dropped, 0 rules removed). Source list: SOURCES.tsv.

Rules distilled from public content. Not affiliated with or endorsed by Lauren Tan. Every rule cites its source.

**Reading it.** "Sources" = how many *distinct* sources carry the idea (kGXnNfmvhv4 counts as the Zc07/MN9 originals it copies; ct4U-GJM5bI as A63/lvhPq5chokM). It measures how often she says it, not whether it works. Every quote is a verbatim substring of the source its key points to (checked by script 2026-11-28; whisper transcripts are lowercase in places and keep their mishearings: "Grabot", "Pisac" = Grok Bot, pstack). Grain-of-salt types: self-reported numbers, her anecdote, vendor incentive, scale mismatch, speaker unconfirmed, pre-AI root, contradicted.

**Her context, plainly.** Principal engineer at SpaceXAI on Grok Bot (before that Cursor, React core, Meta, Netflix). A frontier-lab org: ~227 contributors in October, cloud agents on company infra, Fable/Opus/Gemini panels with no token ceiling she mentions, human reviewers sampling. Most readers run far smaller setups with tighter token budgets. **Her numbers are self-reported and drift** (2,000 → 2,500 → 3,000 → 4,000+ PRs a month across talks); no defect, rework or fix-of-a-fix rate has ever been published. About a fifth of her X feed is Grok Bot marketing, and cloud-agent advice sells her employer's product. **Her practices are the strong part**: consistent since 2026-08 and checkable in pstack (MIT).

**Pre-AI roots.** 49% of round-2 items are 2016-2024 talks (Ember, Elixir, TypeScript, React Compiler). They are used below only as a "root" line showing where a habit came from, never as the main evidence.

## Source keys

| Key | What | Date |
|---|---|---|
| O_zcc6Xl12g | AIE talk "All Code Is Slop (Except Mine)" (r1) | 2026-11-14 |
| JpJUHOe8bDo | YC Light Cone (r1) | 2026-11-14 |
| MN9dGgmLyso | Matt Pocock livestream (r1) | 2026-10-03 |
| doLKqG8TefU | Grok Bot Q&A with Matt Palmer (r1) | 2026-11-13 |
| x:&lt;id&gt; | X post (r1) | 2026-10-19 to 11-23 |
| last30days | round-1 web sweep (PR quotes) | 2026-11-23 |
| r1-report | round-1 mine report (slide text read from frames) | 2026-11-23 |
| pstack-pt1 / pstack-pt2 | X articles, Complete Guide to pstack Pt. 1 / Pt. 2 | 2026-08-31 / 09-09 |
| automate-anything | X article "Automate Anything with Grok Bot" | 2026-11-18 |
| Zc07HI9Ppxk | Cursor-era 1-hour workshop (r2) | 2026-08-26 |
| kGXnNfmvhv4 | 3.7 h "Masterclass" re-upload: 87% Zc07 + 81% MN9 (r2) | 2026-10-22 |
| A63sedG-p5Q | MTS interview, with Roshan Sadanani and a host (r2) | 2026-08-13 |
| xZ5TEaleUdg | Peter Yang interview, with Peng Zheng (r2) | 2026-09-27 |
| pstack-guide / pstack-readme / pstack-harness | pstack docs (r2) | 2026-11-24 |
| repo:&lt;path&gt; | pstack 0.15.48 source | 2026-11-26 |
| brainmaxxing / verification-skill-example / how / noodle | her GitHub READMEs | 2026-02 to 07 |
| pre-AI ids | cj07Fwzamy0, ZWhrlOWjbqU, CPECnlUwk-c, p5Hwb1YbNMY, lP9ap-AKBAM, ZpM4cV7rfj0, zlZdOwAWcbo, ln_DvmQsvis, software-sessions, fehh | 2016-2020 |

---

## Verification and proof

### V1. Verification is infrastructure: the agent runs the real app
- **Rule:** The first thing to build is a way for the agent to launch, drive and inspect the real app the way a user would. Everything else rests on it.
- **Use when:** Any plan that adds agents, autonomy or speed before the agent can check its own work.
- **Quote:** "I think the most important skill that you should have in your toolbox when you work with agents is verification." (Zc07HI9Ppxk, *Cursor workshop: verification, 1,000 PRs a month*)
- **Quote:** "I think of it more like critical infrastructure rather than "just" a skill." (pstack-pt1, *The Complete Guide to pstack Pt. 1*)
- **Sources:** 7 (Zc07, MN9, O_zcc, pstack-pt1, pstack-guide, pstack-readme, verification-skill-example)
- **Grain of salt:** Her most consistent practice and checkable in pstack. The same paragraph promises you will "100-1000x your whole team's output": self-reported, no measure given.

### V2. Prove it on the real artifact, not a proxy
- **Rule:** Done means you ran the feature, read the actual value or inspected the diff. "It compiles", a green mock and the agent's own summary don't count, and neither does an unexplained number.
- **Use when:** Any "done", "fixed", "faster" or "verified" claim, from a builder or a reviewer.
- **Quote:** "Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'" (pstack-readme, *pstack README*)
- **Quote:** "A warm cache, a debug build on one side, or work that never ran inside the timed region can each produce a convincing speedup." (pstack-guide, *pstack guide*)
- **Sources:** 5 (pstack-readme, pstack-guide, Zc07, O_zcc, repo:skills/benchmark-checklist)
- **Grain of salt:** Standard engineering hygiene, well stated. Her own story backs it: in Zc07 her agent "would like confidently state like it's this thing and then i try to fix that and turns out that's not the actual thing".

### V3. Put a pass/fail "done" in the first prompt
- **Rule:** Every task, plan step and loop gets a predicate that can pass or fail. A time budget or "keep improving" is not one.
- **Use when:** Writing a builder brief, a scheduled job, a Workflow or an overnight run.
- **Quote:** "Put what done means in the first prompt, in whatever words fit:" (pstack-guide, *pstack guide*)
- **Quote:** "a duration is not a finish condition." (pstack-guide, *pstack guide*)
- **Sources:** 4 (pstack-guide, pstack-pt2, automate-anything, repo:skills/poteto-mode playbooks autonomous-run)
- **Grain of salt:** Opinion, no data, but cheap and hard to argue with.

### V4. Keep a feature map: what exists, how a user reaches it, what proves it
- **Rule:** One short file per user-facing feature, written at behavior level, so an agent can reach and drive any feature without reading source. Fix drift in the same change.
- **Use when:** Release checks, bug reports that name a screen vaguely, onboarding a new builder.
- **Quote:** "Each file answers the same four questions: what exists, how a user reaches it, how to drive it with the harness, what usually lies." (verification-skill-example, *verification-skill-example README*)
- **Quote:** "Drift gets fixed in the same PR as the UI change, or by a maintain-verification pass." (verification-skill-example, *verification-skill-example README*)
- **Sources:** 5 (verification-skill-example, Zc07, pstack-pt1, O_zcc slide 10:04, repo:skills/maintain-verification-skill)
- **Grain of salt:** Her example is ~30 feature files for one desktop app; it only pays if someone keeps it current (she ships a separate maintenance skill for that).

### V5. Give agents tools, not markdown: script the mechanical part
- **Rule:** When agents keep improvising the same steps, turn them into a small CLI or script the skill calls (JSON output, clear errors, `--dry-run` on anything destructive). Leave only judgment to the model.
- **Use when:** A skill or brief that describes clicks, commands or checks in prose.
- **Quote:** "we prefer to give agents tools rather than just markdown." (pstack-pt1, *The Complete Guide to pstack Pt. 1*)
- **Quote:** "i try to extract out the deterministic parts and turn that into code and just leave only the parts that actually require judgment to the agent" (kGXnNfmvhv4, *SpaceX Engineer, Lauren Tan (Masterclass)*; the passage is from the Pocock stream)
- **Sources:** 4 (pstack-pt1, MN9, pstack-guide, pstack-readme)
- **Grain of salt:** Sound and cheap. Token savings are asserted, not measured.

### V6. Formal methods for the state machines where a bug costs most, and know they only prove the spec
- **Rule:** Model the flows that cross devices, processes or approvals (TLA+, a statechart) and look for the shortest bug path. A pass means the code matches the spec, not that the spec is right.
- **Use when:** Approval, delivery, retry or multi-device flows where review findings keep clustering.
- **Quote:** "it cannot guarantee your code is bug free, only that it matches the spec under certain assumptions, and the specs come from what people want, not math." (x:2118416074601545968, *Tempering expectations on formal methods*)
- **Quote:** "it's certainly not a silver bullet and we're treating it as another tool, another layer in our agents' environment." (O_zcc6Xl12g, *All Code Is Slop (Except Mine)*)
- **Sources:** 3 (O_zcc, X posts 2026-10-21 to 11-09, repo:skills/statechart and the formal pair)
- **Grain of salt:** She says "i am not an expert in it". `statechart` is her best-engineered skill (377 test files); her bug claims from it are anecdotes.

## Agent trust ladder

### T1. Trust is engineered into the environment, and climbed one rung at a time
- **Rule:** Low trust = agent writes, human verifies. High trust = agent writes and verifies. Only then automate the trigger. You can't skip rungs.
- **Use when:** Deciding how much autonomy a new agent, routine or machine gets.
- **Quote:** "Not blind trust but investing in your agents environment so you can trust that your agents are going to do the right thing." (O_zcc6Xl12g, *All Code Is Slop (Except Mine)*)
- **Quote:** "this is really about your personal level of trust in agents" (kGXnNfmvhv4, *SpaceX Engineer, Lauren Tan (Masterclass)*)
- **Sources:** 5 (O_zcc, Zc07, MN9, pstack-readme, xZ5TEaleUdg)
- **Grain of salt:** Her framework, no data. "It took me six months" is her estimate with a lab's budget behind it.

### T2. Go deep on one agent before you go wide
- **Rule:** Get one agent to produce verified work reliably; parallelism and automation only multiply what that loop already does.
- **Use when:** Any plan to add machines, agents, schedules or a "factory".
- **Quote:** "if you want to go fast, go deep first." (pstack-readme, *pstack README*)
- **Quote:** "A loop that can't verify its own work only makes unchecked work faster." (pstack-guide, *pstack guide*)
- **Sources:** 5 (pstack-readme, pstack-guide, Zc07/kGXn, O_zcc "don't automate a bad loop" slide, x:2118918782924308716)
- **Grain of salt:** Consistent and sensible. Her line on skipping ahead ("you're just gonna waste a lot of tokens", kGXnNfmvhv4) is the one that matters on tight tokens.

### T3. Sample the output and fix the environment, not the one agent
- **Rule:** At scale you can't read everything: sample daily, look for the same shortcut or workaround in several agents' work, and change the codebase, check or skill that let it through. A one-off may need nothing.
- **Use when:** Deciding what to do with a bad PR, a review finding, or a pile of parked follow-ups.
- **Quote:** "And then you think about how to course correct the environment, not that single agent." (MN9dGgmLyso, *Pocock livestream with poteto*)
- **Quote:** "Maybe there's nothing to fix there." (MN9dGgmLyso, *Pocock livestream with poteto*)
- **Sources:** 3 (MN9/kGXn, O_zcc, pstack-pt2)
- **Grain of salt:** Her anecdote. Assumes someone has time to sample; she has a team, a solo builder may not.

### T4. Let agents merge their own low-risk work only after the codebase has earned it
- **Rule:** When checks catch what review used to, review shrinks and agents can merge most of their own PRs; you read some after they land.
- **Use when:** Any proposal to drop or narrow a review gate.
- **Quote:** "And you can just let agents merge their most of their own pull requests." (O_zcc6Xl12g, *All Code Is Slop (Except Mine)*)
- **Quote:** "sometimes I actually don't even look at the PR until after it's landed" (xZ5TEaleUdg, *We Built Grok Bot. Here Are Our 14 Best Bots*)
- **Sources:** 4 (O_zcc, xZ5TEaleUdg, MN9 "dark factory" exchange, x:2118840604566442136)
- **Grain of salt:** **Weakest evidence for the boldest claim.** Revert rate (0.47% of commits) is her only quality number; her one release-fuzz run found 47 pre-existing bugs in a stable build; David Cramer's "where'd the bugs come from" went unanswered (round 1). Don't drop a gate on her word.

## Lint and deterministic checks

### L1. Every correction, and every repeated review comment, becomes a deterministic check
- **Rule:** When you correct an agent or write the same review comment twice, the fix is a lint rule, type, CI failure or structural change, not another line of instructions.
- **Use when:** Any repeated correction, review finding class, or "please remember to".
- **Quote:** "whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md" (O_zcc6Xl12g, *All Code Is Slop (Except Mine)*)
- **Quote:** "Every time you have to do that, you should consider that as a code smell, like an anti-pattern." (Zc07HI9Ppxk, *Cursor workshop*)
- **Sources:** 8 (O_zcc, Zc07, MN9, A63sedG-p5Q, pstack-guide, x:2117043478140276847, x:2123208699309347294, repo:skills/correct)
- **Grain of salt:** **Her strongest, most-repeated practice.** The visible evidence is her own lint chart (7 → 167 rules, Jul-Nov, y-axis unlabeled). The claim that it lowered bugs is hers.

### L2. Prose is the soft layer; never let it be the only enforcement
- **Rule:** Rules files, skills, style guides and review bots are layered on top of hard checks, never instead of them. Agents also use comments and docs to justify the wrong thing.
- **Use when:** A fix that is "add it to CLAUDE.md / the checklist / the brief".
- **Quote:** "I like to layer them, but I don't like to rely on them as the only source of enforcement because it's very, very soft, right?" (Zc07HI9Ppxk, *Cursor workshop*)
- **Quote:** "And again it gives an agent the an escape hatch to justify not doing the right thing because it's hard." (O_zcc6Xl12g, *All Code Is Slop (Except Mine)*)
- **Sources:** 4 (Zc07/kGXn, O_zcc, repo:skills/principle-encode-lessons-in-structure, pstack PR #1249 via last30days)
- **Grain of salt:** pstack itself has **zero hooks**: every pstack rule is prose an agent chooses to follow. She practices this in her codebase, not in her skill pack.

### L3. Fix each mistake class at the highest level, prove the check fails, and track what enforces each rule
- **Rule:** Architecture first, then types, then a lint whose error names the fix, then a test, docs last. Show each new check failing on a real past mistake. Keep a table pairing each rule with its enforcer; a repeat on a prose-only rule must be escalated in the same change.
- **Use when:** Turning a correction into a check (L1), or auditing a rules file.
- **Quote:** "Try architecture first, then types, then a lint whose error names the fix, then a test, and write docs last." (repo:skills/correct/SKILL.md, */correct*)
- **Quote:** "If the fix is structural, only use the structural fix. The instruction is the symptom." (repo:skills/principle-encode-lessons-in-structure/SKILL.md, *encode-lessons-in-structure*)
- **Sources:** 4 (repo correct, repo principle, O_zcc inverse pyramid, x:2123208699309347294)
- **Grain of salt:** A procedure, not a result. The rule table is the cheapest piece to copy.

### L4. A check costs tokens once; a review costs them every time
- **Rule:** Moving enforcement into code is also the token-saving move.
- **Use when:** Token budget arguments ("we can't afford more checks").
- **Quote:** "i think these deterministic checks actually help you save on tokens in the long run, as the checks are done through code rather than through the agent." (x:2119607350453776677, *reply on usage limits*)
- **Quote:** "the more deterministic the better (and token efficient)" (x:2118613050462728659, *You don't need a software factory*)
- **Sources:** 3 (two X posts, JpJUHOe8bDo)
- **Grain of salt:** Logic, not measurement. Holds for checks that run often; a check for a mistake that never recurs is pure cost.

### L5. Constraints cut bugs, and escape hatches are evidence the design is wrong
- **Rule:** Precise types and hard constraints shrink what can go wrong. When the same workaround or `any`/cast shows up across unrelated call sites, redesign instead of patching.
- **Use when:** Reviewing escape-hatch comments, `as` casts, ignore pragmas, or a fix that repeats.
- **Quote:** "If the same workaround appears across unrelated call sites, or if the types require escape hatches like 𝚊𝚗𝚢 or forced casts, that is empirical proof that the architecture is wrong." (pstack-pt2, *The Complete Guide to pstack Pt. 2*)
- **Quote:** "So my bold claim for today is that types and constraints will reduce the bugs in your programs." (cj07Fwzamy0, *dotJS 2018: Learning to Love Type Systems*)
- **Sources:** 3 distinct (pstack-pt2, x:2114626630429913383, repo typescript-best-practices) plus one pre-AI talk given four times (cj07, ZWhr, CPEC, p5Hw)
- **Grain of salt:** Pre-AI root: she has argued this since 2018. Ten years consistent, which also means it's a belief she brought to agents, not something agents taught her.

## Review

### R1. Review that never runs code is mostly waste; keep only findings a rerun proves
- **Rule:** A reviewer finding counts when it comes with a command and output that shows the failure. Drop the rest, and report how many you dropped.
- **Use when:** Designing or tuning any reviewer agent or council.
- **Quote:** "maybe a hot take but i now consider adversarial reviews mostly a waste of tokens." (x:2117437607940681849, *Adversarial reviews mostly a waste of tokens*)
- **Quote:** "Leave out anything you did not run." (repo:skills/interrogate/SKILL.md, */interrogate*)
- **Sources:** 5 (x:2117437607940681849, x:2117440753551204735, JpJUHOe8bDo, pstack-guide, repo interrogate)
- **Grain of salt:** **Contradicted by her own later posts** (see below). What survives the hedging: she means review "without running it empirically or using a deterministic checker" (x:2117440753551204735). The evidence bar is the keeper; "drop review" is not.

### R2. Don't adversarially review abstract plans; prototype instead
- **Rule:** Reviewing a plan with nothing built invites imagined risks and edge cases. Settle open questions with a throwaway prototype.
- **Use when:** A spec or plan headed for council or reviewer debate before any code exists.
- **Quote:** "The agents start hallucinating theoretical risks, and inventing complex edge cases to protect against problems that will never happen." (pstack-pt2, *The Complete Guide to pstack Pt. 2*)
- **Quote:** "but I think you run the risk of overfitting" (JpJUHOe8bDo, *YC Light Cone*)
- **Sources:** 3 (pstack-pt2, JpJUHOe8bDo, pstack-guide)
- **Grain of salt:** Her opinion, consistent since 09-09. Doesn't apply to one-way doors (security, data loss) where a prototype can't show the failure.

### R3. When you do review, use different model families
- **Rule:** Cross-family critics catch different failures than one model reviewing itself.
- **Use when:** Choosing reviewers for risky changes or architecture.
- **Quote:** "the default panel is fable 5.2 / opus 5.5 / gemini 4 neon." (pstack-readme, *pstack README*)
- **Quote:** "explain first, then spawn multiple independent critics across different models to surface architectural problems." (how, *poteto/how README*)
- **Sources:** 4 (pstack-readme, how, pstack-guide, x:2120732891571458379)
- **Grain of salt:** She ships this as the default while saying review is "mostly a waste". Read it as: panels, yes; unproven findings, no.

### R4. Review shrinks to reading artifacts
- **Rule:** The human looks at videos, screenshots, statecharts and run output, not diffs.
- **Use when:** Deciding what a landing note or hand-off to a human must carry.
- **Quote:** "And our code review process has now really shrunk into looking at verification artifacts instead." (O_zcc6Xl12g, *All Code Is Slop (Except Mine)*)
- **Quote:** "you can both understand your code better and how the user flow should work, and fix issues users would otherwise see" (x:2112736749281759566, *statechart post*)
- **Sources:** 3 (O_zcc, X statechart posts, repo ketchup / ketchup-video)
- **Grain of salt:** Fits a non-engineer reviewer well. Her artifacts are produced by agents, so they can be staged; a video proves the path shown, not the paths skipped.

## Autonomy and scale

### F1. A few good bots beat many; more agents is not a fix
- **Rule:** Consolidate to a small set of bots you trust. Throwing more agents at a hard problem is theatre.
- **Use when:** Adding a machine, a thread agent, a seat or a new bot.
- **Quote:** "I think you can get a lot done with just a single main bot." (doLKqG8TefU, *Grok Bot Q&A with Lauren Tan*)
- **Quote:** "if the solution to high stakes projects is throwing more agents at the problem, that’s larping" (x:2118918782924308716, *reply on factories*)
- **Sources:** 4 (doLKqG8TefU, x:2118918782924308716, x:2116576229319233596, kGXnNfmvhv4)
- **Grain of salt:** Her anecdote ("12-ish bots", down from a planned 50). She still runs thousands of cloud-agent PRs; "few bots" means few *named* bots, not few runs.

### F2. Parallel agents each get their own isolated copy
- **Rule:** Agents sharing one checkout overwrite each other and hide who changed what. Isolate each run (her pick: cloud agents).
- **Use when:** Planning parallel builders.
- **Quote:** "They overwrite each other, and nobody can tell which agent changed what." (pstack-guide, *pstack guide*)
- **Quote:** "For one, it uses a lot of storage space and resources on your machine." (pstack-pt1, *The Complete Guide to pstack Pt. 1*, on worktrees)
- **Sources:** 4 (pstack-guide, pstack-pt1, xZ5TEaleUdg, pstack-harness)
- **Grain of salt:** **Vendor incentive**: "use cloud agents instead of worktrees" sells Cursor infra. Her own Claude Code harness maps cloud agents to `isolation: "worktree"`.

### F3. Routines cost money; wake on events, prune schedules
- **Rule:** Polling every few minutes burns usage when nothing changed. Prefer webhooks or events, and audit routines regularly.
- **Use when:** Adding a scheduled job, heartbeat or watcher.
- **Quote:** "Like if you do like, I don't know, every 10 minutes, that's like a lot of wake ups." (xZ5TEaleUdg, *We Built Grok Bot*)
- **Quote:** "So supporting something like events, you know, means that the bot only wakes up when an actual thing happens." (doLKqG8TefU, *Grok Bot Q&A*)
- **Sources:** 3 (xZ5TEaleUdg, doLKqG8TefU, automate-anything)
- **Grain of salt:** The doLKqG8TefU line is hers by turn order (Palmer pitches webhooks, she follows with "Yeah, webhooks are really good" and the events spec, he answers "That would be big"); no speaker labels, so inference. Product-stream advice, but the arithmetic is real.

### F4. Never block on the human for reversible work; always pause for irreversible or outside-facing
- **Rule:** On reversible work, proceed, show the result and let the human correct. Pause for force-push, deploys, deleted data, and messages to people outside.
- **Use when:** Writing autonomy rules or ask-before-acting lists.
- **Quote:** "Proceed, present the result, let the human course-correct." (repo:skills/poteto-mode/SKILL.md, *poteto-mode*)
- **Quote:** "for irreversible writes: force-push to shared branches, deploys, data deletion, customer messages." (repo:skills/poteto-mode/SKILL.md, *poteto-mode*)
- **Sources:** 3 (repo poteto-mode, repo worker.md, VM8HjHvsaqU approvals demo, speaker unconfirmed)
- **Grain of salt:** A common shape for ask-before-acting lists.

### F5. Cheap model by default, escalate on failure, per task
- **Rule:** Route each role to the cheapest model that does it; use the expensive one only when named or after the cheap one fails twice.
- **Use when:** Setting builder, reviewer and router models under a token cap.
- **Quote:** "fable 5.2 runs only when you name it or after two opus 5.5 runs of the same brief fail." (pstack-readme, *pstack README*)
- **Quote:** "this allows me to essentially make use of different models, depending on the type of task." (xZ5TEaleUdg, *We Built Grok Bot*)
- **Sources:** 4 (pstack-readme, xZ5TEaleUdg, noodle, repo setup-pstack)
- **Grain of salt:** No benchmark in the PR that set it (#1249). Her baseline (Opus xhigh everywhere) is richer than most budgets allow.

## Skills and pstack

### S1. Grow skills from failures you watched, not from a framework designed up front
- **Rule:** Watch the agent do the work, correct it, and save each recurring failure or good run as a skill.
- **Use when:** Writing a new skill or agent definition.
- **Quote:** "and every time i saw that i just okay i'm just gonna make that a skill right" (kGXnNfmvhv4, *SpaceX Engineer, Lauren Tan (Masterclass)*)
- **Quote:** "But I will say, maintaining skills is actually pretty hard. It requires, I think, a lot of taste and observation." (Zc07HI9Ppxk, *Cursor workshop*)
- **Sources:** 5 (Zc07/kGXn, xZ5TEaleUdg, doLKqG8TefU, brainmaxxing, repo reflect)
- **Grain of salt:** Her anecdote.

### S2. Test a skill change like code before landing it
- **Rule:** An eval is a unit test for an agent: a rubric, blinded sub-agents on more than one model, grading from transcripts, land only if the intent was met.
- **Use when:** Editing a widely used skill, agent definition or reviewer brief.
- **Quote:** "the mental model I have is, like, it's like a unit test for an agent." (Zc07HI9Ppxk, *Cursor workshop*)
- **Quote:** "And then only if it does achieve it, it will actually land that pull request." (xZ5TEaleUdg, *We Built Grok Bot*)
- **Sources:** 3 (Zc07/kGXn, xZ5TEaleUdg, repo eval playbook)
- **Grain of salt:** **Contradicted by her own record**: she closed her n=12 verifier-brief A/B with "The evidence is thin." (last30days, PR #1308). Small-n evals are directional at best.

### S3. Fewer, shorter rules: delete prose that doesn't change a decision
- **Rule:** Keep only text that changes what an agent does; cut the reasons, point at structure. Most of the value is in one small habit.
- **Use when:** A rules file, skill or brief past a page.
- **Quote:** "When in doubt, delete. Keep only prose that changes a decision." (repo:skills/poteto-mode/playbooks/authoring-a-skill.md, *authoring-a-skill*)
- **Quote:** "`/reflect` alone gets you most of the value." (brainmaxxing, *brainmaxxing README*)
- **Sources:** 4 (repo authoring-a-skill, brainmaxxing, pstack-readme, PR #1249 via last30days)
- **Grain of salt:** Direction since 2026-11-16, unmeasured. Her models are strong enough to need less prose; check that yours are.

### S4. Have the agent restate the goal before it builds
- **Rule:** Ask for the goal and process in the agent's own plain words first; a misreading shows before any code exists.
- **Use when:** Every non-trivial brief, especially vague ones from chat.
- **Quote:** "A misreading shows up in the restatement, before any code exists." (pstack-guide, *pstack guide*)
- **Quote:** "Before you begin, restate what you think my goal and process is in simple English so I can give you feedback and confirm it." (automate-anything, *Automate Anything with Grok Bot*)
- **Sources:** 4 (pstack-guide, automate-anything, pstack-pt2, repo in-your-own-words)
- **Grain of salt:** Cheap and low-risk. Costs a round trip with the human; skip it when the brief is already a predicate.

### S5. The codebase is the best memory; mine transcripts for the rest
- **Rule:** Code is the record of decisions; a feature map is a compact form of it. Past transcripts are the next-richest context.
- **Use when:** Designing memory or catch-up for agents.
- **Quote:** "Personally, I think your codebase is the ultimate form of memory." (pstack-pt1, *The Complete Guide to pstack Pt. 1*)
- **Quote:** "What I realized is that your past transcripts are often a gold mine for rich context." (pstack-pt2, *The Complete Guide to pstack Pt. 2*)
- **Sources:** 4 (pstack-pt1, pstack-pt2, brainmaxxing, noodle)
- **Grain of salt:** **Contradicts her own projects**: brainmaxxing is a markdown memory vault and noodle ships "persistent memory across sessions". True for a code team; less so for memory that is not about code.

### S6. Borrow skills, then map them to your harness and check what "read-only" agents changed
- **Rule:** Fork and adapt; translate tool names and fields; never send a field the schema rejects; after a "read-only" sub-agent, check `git status`.
- **Use when:** Adopting pstack pieces into Claude Code.
- **Quote:** "fork it. improve it. make it yours." (pstack-readme, *pstack README*)
- **Quote:** "and you check `git status` afterward." (pstack-harness, *Running pstack in Claude Code*)
- **Sources:** 2 (pstack-readme, pstack-harness)
- **Grain of salt:** Direct and practical. MIT licence: keep "Copyright (c) 2026 Lauren Tan" on anything copied.

## Architecture

### A1. Make the shortest path the right path, for the dumbest agent
- **Rule:** Agents take the quickest route, so shape the codebase so the quickest route is correct: co-located feature folders, boundaries enforced by import checks in CI.
- **Use when:** Laying out a new app or package, or after agents keep crossing a boundary.
- **Quote:** "One of the key principles I have for this framework is the shortest path is the best path." (kGXnNfmvhv4, *SpaceX Engineer, Lauren Tan (Masterclass)*)
- **Quote:** "imports between them are forbidden or banned by our dependency graph analyzer and some lint rules." (O_zcc6Xl12g, *All Code Is Slop (Except Mine)*)
- **Sources:** 4 (Zc07/kGXn, O_zcc, A63sedG-p5Q, x:2115133011352240581)
- **Grain of salt:** Her framework (Dune) is not open source ("more of a collection of ideas"). Greenfield is where it matters most: in Zc07 she calls new apps "the biggest risk".

### A2. Ban APIs that need nuance, and fix root causes instead of bandaids
- **Rule:** Anything that needs judgment to use well breeds slop at agent scale. A "smallest possible fix" gets copied by the next agent.
- **Use when:** A pattern agents keep misusing; a reviewer accepting a quick patch.
- **Quote:** "anything that requires nuance to use well often leads to slop." (O_zcc6Xl12g, *All Code Is Slop (Except Mine)*)
- **Quote:** "what seems like a harmless bandaid may lead to that pattern being copied by the next agent." (x:2121646643124809848, *Quick fixes considered harmful*)
- **Sources:** 5 (O_zcc, x:2121646643124809848, Zc07 useEffect ban, repo principle-fix-root-causes, lP9ap-AKBAM pre-AI root on observers)
- **Grain of salt:** Banning ~99% of comments is her codebase's call; some teams use comments as cross-session memory. Take the root-cause half.

### A3. One owner per piece of state
- **Rule:** Each piece of state has one owner and one way to change it; pick the design where callers need to know least.
- **Use when:** Any design touching approvals, delivery, sessions or shared files.
- **Quote:** "pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least." (repo:skills/architect/SKILL.md, */architect*)
- **Quote:** "With data down acted up, a guiding principle is to ask who owns the data." (lP9ap-AKBAM, *EmberConf 2016: Idiomatic Ember*)
- **Sources:** 3 (repo architect, lP9ap-AKBAM, ZpM4cV7rfj0)
- **Grain of salt:** Pre-AI root carried into her current `/architect`. Classic, uncontroversial.

### A4. Plan through code: prototypes beat plan documents, and never take the first design
- **Rule:** Ask for a few throwaway prototypes and choose from what you can see; the written plan comes last.
- **Use when:** A big spec, an architecture debate, a UI choice.
- **Quote:** "Never take the first design. Ask for a few, and pick from evidence you can see:" (pstack-guide, *pstack guide*)
- **Quote:** "the best spec is code." (pstack-readme, *pstack README*)
- **Sources:** 3 (pstack-guide, pstack-readme, pstack-pt2)
- **Grain of salt:** Contradicted by her own `/plan` (brainmaxxing) and multi-phase-plan playbook. Prototypes cost tokens a small budget may not have; a quick mock is the cheap version.

### A5. Delay abstraction; aim to delete more code than you add
- **Rule:** Write the simplest code, note where it could be better, abstract only when the case repeats.
- **Use when:** A builder proposes a framework, base class or generic layer for one case.
- **Quote:** "I find myself these days trying to write the simplest possible code and delaying the point of abstraction as much as possible" (software-sessions, *Senior engineers and baby managers*)
- **Quote:** "pstack helps you write less, but higher quality code." (pstack-readme, *pstack README*)
- **Sources:** 4 (software-sessions, fehh, pstack-readme, hanselminutes)
- **Grain of salt:** Mostly pre-AI (2018-2020). Agents make rewriting cheap, which she also says (see contradictions).

## Team practice

### H1. The engineer is the head chef: owns quality, not every line, and "factory" is marketing
- **Rule:** You hire and train agents through skills and refactoring, and you own quality control. Call it a kitchen, not a factory.
- **Use when:** Framing an agent-builder role, or pitching an agent platform.
- **Quote:** "I own the quality control." (A63sedG-p5Q, *Are Agents About to Replace Software Engineering?*)
- **Quote:** "hot take: you don't need a software factory, and i don't love the term. it's just marketing" (x:2118613050462728659, *You don't need a software factory*)
- **Sources:** 4 (A63sedG-p5Q, xZ5TEaleUdg Michelin kitchen, MN9, x factory posts)
- **Grain of salt:** "Factory is marketing" from someone whose talk ends "is a great way to build that outer loop." (O_zcc6Xl12g) about her own product.

### H2. Keep the codebase clean enough that non-engineers can ship in it
- **Rule:** The engineer's job includes a codebase where PMs, designers (and agents) produce good code by default.
- **Use when:** Rolling an agent tool out across an organization; any app non-engineers will touch.
- **Quote:** "But I think a big part of our responsibility now as engineers is also to keep the code base in a condition where product managers, designers can contribute high-quality code." (A63sedG-p5Q, *Are Agents About to Replace Software Engineering?*)
- **Quote:** "A good one will amplify the output of your whole team, including non-engineers." (pstack-pt1, *The Complete Guide to pstack Pt. 1*)
- **Sources:** 3 (A63sedG-p5Q, pstack-pt1, x:2115133011352240581)
- **Grain of salt:** Read from the non-engineer's side, this is the same rule pointed the other way.

### H3. Small, atomic PRs; git history is context
- **Rule:** Each PR describes one small thing, so history explains itself and reverts are easy.
- **Use when:** Builder output, landing notes, "why did this change" questions.
- **Quote:** "I like each PR to sort of atomically describe what that small piece of thing is doing" (Zc07HI9Ppxk, *Cursor workshop*)
- **Quote:** "But I don't have a hard cap on PR size." (Zc07HI9Ppxk, *Cursor workshop*)
- **Sources:** 2 (Zc07, repo opening-a-pr)
- **Grain of salt:** Standard practice; cheap to adopt.

### H4. Write your own words, and make the agent teach you until you can explain it
- **Rule:** Writing is thinking, so the human writes; to trust agent work, have it restate and teach until you can explain it simply.
- **Use when:** Learning to code, reviewing work you don't yet understand, anything in your own voice.
- **Quote:** "writing is like a form of thinking" (doLKqG8TefU, *Grok Bot Q&A*)
- **Quote:** "I use /teach whenever I want the agent to restate something so I can better understand and trust its work." (pstack-pt2, *The Complete Guide to pstack Pt. 2*)
- **Sources:** 3 (doLKqG8TefU, pstack-pt2, fehh)
- **Grain of salt:** Low stakes.

---

## Where she contradicts herself

| Topic | One side | Other side | How to read it |
|---|---|---|---|
| Review | "maybe a hot take but i now consider adversarial reviews mostly a waste of tokens." (x:2117437607940681849, 2026-11-03) | "i mainly use it for reviews lol, it’s pretty good at reviewing code" (x:2120732891571458379, 2026-11-12); README default panel Fable + Opus + Gemini; `/interrogate` still shipped | She killed review that never runs code, not model review. Keep the gate, add the rerun-or-drop bar |
| Rewrites | "committing to a full rewrite is a really difficult, expensive, and disruptive task, obviously, and probably not the best use of your time." (zlZdOwAWcbo, 2017) | "we will need to rebuild and rewrite much of software to adapt to a new, faster pace." (x:2116191971714953262, 2026-10-30); slide footnote "i am however toying with the idea of a rust rewrite." (r1-report) | Agents changed her cost of rewriting. Don't cite the 2017 line against an agent-built rewrite |
| Planning | "the best spec is code." (pstack-readme) | brainmaxxing ships `/plan` ("Planning only — it won't implement anything."); pstack has a multi-phase-plan playbook; Pt. 2 has a section "Okay but I really want a planning doc" | Plans are fine as a checklist after the prototypes, not instead of them |
| Memory | "Personally, I think your codebase is the ultimate form of memory." (pstack-pt1) | brainmaxxing: "A markdown vault that your agent reads at session start and writes to when it learns something."; noodle: "Optional persistent memory across sessions." | Code-first memory for code; a vault for everything else |
| Worktrees | "I would recommend against doing this." (pstack-pt1, on worktrees) | Guide: "Run them as cloud agents, or say "own worktree per attempt"."; harness maps cloud agents to `isolation: "worktree"` | Isolation matters, the mechanism doesn't; the anti-worktree line sells cloud agents |
| Evals | "And then only if it does achieve it, it will actually land that pull request." (xZ5TEaleUdg) | Closed her own A/B PR with "The evidence is thin." (last30days, PR #1308) | Evals gate direction; n=12 proves little |
| "Factory" | "it's just marketing" (x:2118613050462728659) | Asked if it's a dark factory: "It kind of is, yeah, actually." (MN9dGgmLyso); talk ends "is a great way to build that outer loop." (O_zcc6Xl12g) | Name aside, she runs triggered automations that merge their own PRs |
| PR counts | "It's allowed me to ship 2,000 PRs a month to production with high confidence." (pstack-pt1, 2026-08-31) | 2,500 (09-21), 3,000 (AIE), "now you're like over 4,000" (JpJUHOe8bDo, host) | A rising curve, not a contradiction, but every figure is hers and unaudited |

Licence for anything copied from pstack: MIT, credit "Lauren Tan, cursor/plugins pstack".
