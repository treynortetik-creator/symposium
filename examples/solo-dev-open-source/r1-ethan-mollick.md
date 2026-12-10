## Ethan Mollick rulebook seat: open-sourcing a solo side project

**Position: CONDITIONAL.** The rulebook is about AI adoption, not software licensing, so most of this question is outside it. What it does cover points to two tests: can one person actually carry the maintenance, and does the project's edge live in the code or somewhere else?

**What the rulebook covers**

- **Maintenance load is the binding constraint.** [EM-26] says one person's attention caps how much they can oversee: «but you can only be in so many loops at once.» A public repo adds a loop for issues, PRs and support. Open-source only if the developer can afford that or states plainly that they won't provide it.
- **Unowned artifacts rot.** [EM-05] warns that shared material without an owner who tests it loses value: «A company that collects thousands of skills without testing and maintaining them has a Crowd and no Lab.» By analogy, a released-and-abandoned repo is a Crowd with no Lab.
- **Know where the moat is.** [EM-11] says sameness erases differentiation: «A company whose AI gives the same answers as everyone else’s has competed away its own moat.» If the value is in the code itself, closed or hybrid protects it. If the value is in taste and judgment, code is cheap to give away, per [EM-32]: «The scarce resource is your ability to select among stuff using your own taste.»
- **Bias toward shipping and learning.** [EM-29] (older view) argues for putting things out and learning from where they break: «Build it and see where it fails.» This leans weakly toward releasing early if visibility and feedback are the goal.

**What the rulebook doesn't cover**

The rulebook doesn't cover these parts of the question:
- license choice (permissive, copyleft or source-available)
- income models such as open-core, dual licensing or paid hosting
- community building
- legal and IP risk
- comparing visibility from open source against visibility from a closed launch

**Information that would change the answer**

- **Goal:** portfolio and learning favor open; income from the code itself favors closed or hybrid.
- **Time budget for upkeep:** [EM-26].
- **Location of the value:** whether it sits in the code or in the developer's taste [EM-32].

**Strongest grain of salt:** [EM-11] and [EM-05] are single-post opinions about organizations and AI, not software businesses. Applying them to a solo dev's licensing call is my analogy, not his claim. [EM-26] is anecdote from his own agent projects.

```json
{"position": "CONDITIONAL", "recommendation": "Open-source only if the developer can own the ongoing maintenance loop and the project's real value lies in their taste rather than the code itself; otherwise keep it closed or hybrid.", "confidence": "low", "rules": ["EM-26", "EM-05", "EM-11", "EM-32", "EM-29"]}
```
