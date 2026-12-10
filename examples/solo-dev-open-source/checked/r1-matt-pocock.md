## Matt Pocock rulebook seat: open-sourcing a side project

**Position: CONDITIONAL.** The rulebook has no rule on open vs. closed source, licensing, income, or visibility. **My rulebook doesn't cover this** for the core question: which approach to pick, the licensing options, or the money and visibility trade-offs. It does cover *how to make* a hard-to-reverse decision and *what maintaining public code costs* an agent-assisted solo dev.

**What it does say:**

- **Treat full release as a one-way door [MP-R5].** You can't un-publish code once it's cloned. The rule is to split big moves into reversible steps and land the one-way door last: «A two-way door is a PR you can merge and revert anytime.» So the hybrid path (open one component, or a restrictive license first) is the reversible step. A full permissive release comes last.
- **Write the decision down, because it qualifies [MP-C4].** It's hard to reverse and a real trade-off, which is the bar for an ADR: «You only want to create an ADR when the decision is hard to reverse, because if it's just like, oh, we use this library instead of this library and they're kind of interchangeable, then you can always just swap later.»
- **The goal decides it, so state it first [MP-P3].** Income, reputation, or community changes the answer. That "why" is the single input that would most change this seat's view.
- **Outside issues are untrusted input [MP-F3].** If the dev runs agents unattended, public issues must never reach an agent with skipped permissions. That's a real maintenance and security cost of going open.
- **Outside bug reports cost triage time [MP-V1].** The rule is to reproduce before trusting a diagnosis: «It's being a little bit too credulous about the, you know, about the stuff that it's received from the person who's tried this.» Every stranger's report is work, and that's a damn real load for one person.

**Strongest grain of salt:** none of these rules were written about open-source strategy. The R5, C4 and F3 points are general decision-making and agent-safety rules stretched to fit. The rulebook does note his own skills are MIT-licensed and free as a sales funnel, but that's context, not a rule, and it's tied to his course business. Don't read it as a recommendation.

```json
{"position": "CONDITIONAL", "recommendation": "State the goal first, treat a full public release as a one-way door reached through reversible partial steps, and budget for triaging untrusted outside issues.", "confidence": "low", "rules": ["MP-R5", "MP-C4", "MP-P3", "MP-F3", "MP-V1"]}
```
