## Tally
- **DO:** none
- **DON'T:** none
- **CONDITIONAL:** 15 (Paul Graham, Jason Fried, Aswath Damodaran, Shreyas Doshi, DHH, Theo Browne, Matt Pocock, Lauren Tan, Simon Willison, Daniel Miessler, Hamel Husain, Ethan Mollick, Greg Isenberg, Alex Hormozi, Nick Saraev)
- **Focus clusters:**
  - Name the goal first, then pick the mode (6): Doshi, Damodaran, Pocock, Miessler, Hormozi, Husain
  - Open the code as distribution, but sell or keep closed the income layer (4): Isenberg, Saraev, DHH, Graham
  - Maintenance capacity is the binding test (3): Fried, Mollick, Tan
  - Readiness gate of real use plus safe, understood code (2): Willison, Browne

## Where the seats agree
- **The goal decides the mode.** Doshi [SD-01], Damodaran [AD-02, AD-03], Pocock [MP-P3], Miessler [DM-23, DM-33], Hormozi [AH-6] and Husain [HH-30] all hold this. Income, visibility, portfolio and learning each point to a different answer.
- **Maintenance is the main cost, and refusing work is part of the job.** Fried [JF-23, JF-07], Doshi [SD-03, SD-20], Hormozi [AH-1], DHH [DHH-39], Mollick [EM-26], Browne [TB-36] and Tan [LT-V4] agree.
- **Source code is a weak moat.** DHH [DHH-41], Fried [JF-44], Husain [HH-44], Mollick [EM-32] and Isenberg [GI-23] agree.
- **Publishing is a one-way door.** Hormozi [AH-3], Pocock [MP-R5, MP-C4] and Tan [LT-F4, LT-R2] agree.
- **If income matters, it comes from a layer above the code.** That layer could be hosting, support, implementation or the customer relationship. Isenberg [GI-24, GI-27], Hormozi [AH-25], DHH [DHH-28] and Graham [PG-7, PG-20] agree.
- **No rulebook covers license mechanics** (permissive, copyleft or source-available). Every seat says so.

## The real disagreements
- **Browne [TB-37] and DHH [DHH-41] vs Hormozi [AH-3], Pocock [MP-R5] and Tan [LT-F4]: which state is the default.** The first group says open is the default and closed needs a reason. The second says closed is the reversible state and opening should come last. For an undecided solo developer, the default is effectively the decision.
- **Graham [PG-10] and Mollick [EM-29] vs Willison [SW-28, SW-25] and Hormozi [AH-39]: release early or prove it first.** The first group treats release as a cheap way to start user conversations. The second wants real use and code the developer can explain before strangers depend on it. The sequencing differs by weeks or months.
- **DHH [DHH-41] and Fried [JF-44] vs Saraev [NS-V1] and Mollick [EM-11]: whether closing protects anything.** If the project is the reusable core of a paid offer, the second group says opening it gives away margin. Which side is right depends on where this project's value actually sits.
- **Isenberg [GI-01, GI-10, GI-24] vs Willison's [SW-45] and DHH's [DHH-40] own caveats, plus Saraev [NS-L1]: whether open source brings visibility.** Isenberg calls it a distribution channel. The others note that reach depends on an existing audience. For a developer with no following, the visibility upside may be close to zero.
- **DHH [DHH-39] and Doshi [SD-03] vs Willison [SW-09], Browne [TB-42] and Miessler [DM-40, DM-01]: whether maintenance is optional.** Feature requests can be declined. Security obligations to dependents, and exposure of live infrastructure, cannot.

## Devil's advocate: best point
**"You can't say no to a CVE."** The majority cuts maintenance cost down by saying no to contributors [DHH-39, SD-03]. That covers pull requests, not liability. Several costs remain whether or not the developer says no:
- dependents expect security releases [SW-09]
- AI turns public commit history into exploits [TB-42]
- vibe-coded code can map live infrastructure [DM-40, DM-01]
- public issues become untrusted input to the developer's agents [MP-F3]

This does not flip the answer to DON'T, but it adds a hard gate: no release until the code and its history are scrubbed and understood. It also weakens "lean open" as a default for anyone running live services behind the code.

## What this council can't answer
- **License choice:** which license (MIT, AGPL, source-available, dual) fits. No rulebook covers it, and Saraev's one note on it was struck.
- **Legal and IP exposure**, and how forks or competitor clones play out in practice.
- **Project facts the council lacked:**
  - what the project is (library or dev tool vs end-user app, the case PG-12 flags)
  - whether the developer has an audience
  - whether anyone pays or would pay
  - whether live infrastructure sits behind the code
  - weekly hours available
- **Quick tests that beat opinion:**
  - run a secret scan over the full git history
  - ask five target users whether they would pay, and for what
  - check whether comparable solo open-source projects in the same niche converted stars into users or income

## Chair's recommendation
**Chair's recommendation (the chair's judgment, not a seat's):** Get the project into real users' hands now with the code still private, and open a deliberately scoped piece only once a written goal and a security check both justify it.

- **Why:** This keeps the reversible state [AH-3, MP-R5, LT-F4] while honoring the usage-first rules [PG-9, PG-10, SW-28]. It also answers the devil's advocate's liability point. Opening later stays available; closing later does not.
- **What to open, if anything:** follow the agreed rule that income lives above the code [GI-24, AH-25, DHH-28]. When opening is justified, publish the non-margin parts: a component, a conformance suite [SW-15], or the ideas [LT-A1]. Keep the paid layer or reusable core closed [NS-V1].
- **First step:** write two sentences stating the goal and the metric that would prove it [DM-23, DM-33, SD-19]. Then run a secret scan on the repo history and list every live service the code touches [TB-42, DM-01].
- **Day-30 signal this was wrong:** if after 30 days there are still no outside users and no paid interest, staying closed is buying nothing. In that case the "release as a conversation starter" view [PG-10, GI-10] was the better bet, and a scrubbed open release should follow.
- **Weight on flagged seats:** Damodaran and Saraev were counted at full weight on their verified rules. Their struck lines (AD-01's story-first framing, and Saraev's note on hybrid licenses) were not relied on, and neither changes the outcome.
