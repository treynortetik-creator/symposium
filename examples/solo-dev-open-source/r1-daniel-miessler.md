## Daniel Miessler rulebook: CONDITIONAL

The rulebook has no rule about open source, licensing or monetization. It does speak to two parts of the question: knowing your goal, and knowing what you'd be exposing.

**Condition:** open-source the code only if the developer understands what they built and has written down what the release is for. Otherwise keep it closed for now.

| Point | Rule |
|---|---|
| **Write down the goal first.** Visibility, income and control trade against each other, so the rulebook says the stated "why" decides the release mode. «It means articulating what you want, in written form, is the most important thing you can do for any AI project.» | [DM-23] |
| **Name the metric.** Stars, users, revenue or hiring signal? You can't judge whether the release worked without one. «If you can't instrument the work in a way that's tied to the ideal state you're trying to get to, you can't know, discuss, or improve the situation.» | [DM-33] |
| **Understand the code before you publish it.** If it was vibe-coded and nobody knows how security was done, publishing it hands attackers a map. «The difference is your level of understanding of what was built, and why those decisions were made, not the use of AI.» | [DM-40] |
| **List the live deployments first.** Public code points straight at any site, API or database still running behind it. | [DM-01] |
| **Default to distrust for anything internet-facing.** «Nobody should be trusting anything right now.» | [DM-02] |
| **The case for shipping it publicly.** This is the older rule, and on exposure the newer security view overrides it. «Build it. Do it. Talk about it. Do 3 things at once. Do 10 things at once. Fail at lots of them; nobody cares.» | [DM-41] |

**My rulebook doesn't cover this:**
- open-source vs. restrictive vs. hybrid licenses
- maintenance load and community management
- income models
- how much control you give up when others fork

**Information that would change the answer:**
- the stated goal [DM-23]
- whether the developer can explain the security of their own code [DM-40]
- whether live infrastructure sits behind the code [DM-01]

**Strongest caveat:** none of these rules was written about open-sourcing. They're adapted from security-floor and intent rules. The DM-01 and DM-02 source post is AIL 2, meaning Kai added lines to it. DM-41 is an older view that the rulebook itself says conflicts with the newer security tone.

```json
{"position": "CONDITIONAL", "recommendation": "Write down what the release is for and confirm you understand the code and what live infrastructure it exposes before open-sourcing; the rulebook is silent on licensing and income.", "confidence": "low", "rules": ["DM-23", "DM-33", "DM-40", "DM-01", "DM-02", "DM-41"]}
```
