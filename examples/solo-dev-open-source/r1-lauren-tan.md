**Position: CONDITIONAL.** The rulebook barely touches this question. It points one way: publishing is a one-way, outward-facing act, so decide it deliberately. Open-source the parts you're willing to see forked and maintained in public, and hold back the rest.

**What the rulebook supports**

- **Publishing is an irreversible, outside-facing step.** [LT-F4] says to proceed freely on reversible work but to pause on actions like «for irreversible writes: force-push to shared branches, deploys, data deletion, customer messages.» Once code is public, forks and caches mean you can't unpublish it. Treat the decision as a deliberate gate, not a casual push.
- **Don't settle it with prototype-and-see.** [LT-R2] normally prefers a throwaway prototype to debating a plan. Its own grain of salt excludes one-way doors, though, and releasing source is one of them. Thinking it through up front is warranted here.
- **Full open source, her own model.** [LT-S6]: pstack ships under MIT with the invitation «fork it. improve it. make it yours.» That's the "release it fully" pattern, with attribution kept via the licence. It fits when the developer wants reuse and visibility more than control.
- **Hybrid, also her own practice.** [LT-A1]'s grain of salt notes her framework (Dune) is *not* open source, shared only as "a collection of ideas." That is a working hybrid: publish the ideas or toolkit, keep the core closed.
- **Maintenance load is real for a solo dev.** [LT-V4] says docs only pay if someone keeps them current: «Drift gets fixed in the same PR as the UI change, or by a maintain-verification pass.» [LT-T3]'s grain of salt flags that a solo builder may not have time to keep up. Public code multiplies that upkeep.

**What the rulebook doesn't cover**

The rulebook doesn't cover income, licence choice beyond MIT, community management, or visibility tradeoffs. Weigh those from other seats.

**What would change the answer:** whether the developer can afford ongoing public maintenance, and whether the value lies in the code or in the ideas.

**Strongest caveat:** this is extrapolation from her own practice (pstack open, Dune closed) at a well-staffed lab. None of her rules was written about open-sourcing decisions, and her time budget is nothing like a solo developer's.

```json
{"position": "CONDITIONAL", "recommendation": "Treat release as an irreversible outward-facing gate: open-source only what you're willing to maintain and see forked, and keep the rest closed or share it as ideas.", "confidence": "low", "rules": ["LT-F4", "LT-R2", "LT-S6", "LT-A1", "LT-V4", "LT-T3"]}
```
