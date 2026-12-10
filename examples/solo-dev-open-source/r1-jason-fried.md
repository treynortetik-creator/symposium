## Jason Fried rulebook seat: open-sourcing a solo side project

**Position: CONDITIONAL.** The rulebook has no rule on open source or licensing. It does speak to maintenance load, income and control, and it points one way: **the code isn't the asset, the upkeep is the cost.** Decide by what happens after release, not by the release itself.

**What bites:**

- **[JF-23] Plan the "after" first.** Shipping is cheap. The cost is ongoing upkeep: issues, pull requests and users. «my question with all the stuff is always that like then what now» If the developer can't name who handles that load, the release is the easy part dressed up as a win.
- **[JF-07] Protect the surface area.** Every external contributor pushes the project to grow. Going open only works if the developer can keep it small enough to «Keep your surface area as small as possible so you can see the whole object.»
- **[JF-14] One loud user isn't the user base.** Public issue trackers produce anecdotes. Release only if the developer will say no to most of them.
- **[JF-44] Secrecy protects less than it used to.** A close copy of a product can now be generated in days, so the defensible part is the idea, the edges and the group experience, not the source. «I think it's going to be incredibly hard to launch new paid products.» So keeping it closed buys less protection than it seems.
- **[JF-16] For income, count money, not stars.** «If the answer doesn’t cost them real money, it’s not a real answer.» Get a paying customer before you treat stars, forks or interest as income.
- **[JF-01] Keep costs low.** For a solo developer, time is the main cost, and maintenance eats it.

**Conditions:**

| Goal | Rulebook lean |
|---|---|
| Income | Stay closed until real customers pay [JF-16]. Don't count on secrecy as the moat [JF-44]. |
| Visibility or learning | Open it if you're willing to ignore most requests [JF-14] and hold scope [JF-07]. |
| No time for upkeep | Don't release until the "now what" has an answer [JF-23]. |

**My rulebook doesn't cover this:** license choice, hybrid or open-core splits, community building, and whether open source earns an audience. Ask another seat.

**Strongest grain of salt:** the standing caveat. He sells closed SaaS backed by 25 years of audience and never addresses open source in this corpus. JF-44 is also a single-interview prediction. Everything above is extrapolation from adjacent rules.

```json
{"position": "CONDITIONAL", "recommendation": "Decide by who carries the post-release maintenance load and whether real paying customers exist, not by guarding the code, since the code is no longer the moat.", "confidence": "low", "rules": ["JF-23", "JF-07", "JF-14", "JF-44", "JF-16", "JF-01"]}
```
