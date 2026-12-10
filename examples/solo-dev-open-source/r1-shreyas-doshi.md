## Position: CONDITIONAL on the goal

The Shreyas Doshi rulebook has nothing on licenses or open-source mechanics. It does cover how to make the call: pick the goal first, then pick the release model that serves it.

**1. Name the outcome before choosing a model** [SD-01]
The rulebook judges product work by adoption, satisfaction and revenue, not by output. Publishing code is execution, not the goal. «Execution, while essential (by definition), was never the main job of a PM.» So the developer has to decide whether they want users, income, reputation or learning. Each one points to a different answer.

**2. Price maintenance as opportunity cost** [SD-20]
Every hour spent on issues and pull requests (code contributions from others) is an hour not spent on the product. The test is not whether open-sourcing is worthwhile. «the question is this a good use of my time is not a very good question the right question is is this the absolute best use of my time»

**3. If you open it, leave some nails alone** [SD-03]
A public repo invites a flood of requests that compete for a solo developer's limited attention. Open source only works for one person if they are willing to ignore most of it. «you should leave some nails alone, right?»

**4. Visibility is distribution, and distribution is legitimate** [SD-44]
If the goal is reach or reputation, open source is a marketing channel aimed at a chosen audience. Builders often dodge that framing. «Moral aversion against marketing & distribution»

**5. Check the builder's bias** [SD-06]
Wanting to show off clever code can bend the decision. «Periodic reminder: the more you love building products, the greater the odds that you have this bias.»

**6. Set the criteria before releasing** [SD-19]
Write down which signals would lead to staying open, closing, or going hybrid. «Tell me under what circumstances you're going to choose A versus B.»

**My rulebook doesn't cover this:**
- license choice (permissive vs restrictive)
- hybrid or open-core structures
- legal exposure
- community management
- concrete income models

The info that would most change the answer is the developer's primary goal and how many hours a week they can spend on maintenance.

**Strongest caveat:** the rulebook is opinion aimed at PMs inside companies, not solo developers. SD-20's own grain of salt warns it can justify never doing maintenance at all.

```json
{"position": "CONDITIONAL", "recommendation": "Decide the primary goal (adoption, income, reputation or learning) first, and open-source only if it serves that goal better than any other use of the developer's limited hours.", "confidence": "medium", "rules": ["SD-01", "SD-20", "SD-03", "SD-44", "SD-06", "SD-19"]}
```
