**Position: CONDITIONAL.** Open source it if the code is the distribution play and there's a paid hosted or agent layer on top. Keep it closed if the moat is proprietary data or context.

## What the rulebook says

- **Visibility is the real prize. [GI-01]** The rulebook says attention, not building, is the scarce part now. «So it's distribution first, product second, always.» For a solo dev with no audience, public source is a damn good attention channel.
- **Open source plus a hosted upsell. [GI-24]** This is the rulebook's direct answer: release free and open, build goodwill, then sell power users hosting, team features and support. «I’ve noticed open sourcing your saas is the new saas playbook»
- **The free tool is the marketing. [GI-10]** If people can use the thing immediately, the repo works as the lead magnet. «And I really do believe the tool is the marketing.»
- **Charge for the work, not the code. [GI-23]** Software prices trend toward zero, so income comes from the agent or service that does the job. «and charge for the agent that does the work»
- **Closed makes sense when the value isn't the code. [GI-28]** If the edge is niche data, a company brain or the surrounding system, open-sourcing the code gives away little. Keeping that layer closed is the hybrid this rule supports. «the best context/faster loop wins»
- **Paid buyers want accountability. [GI-27]** Bigger customers pay someone to secure and maintain the software, which is the income path even when the code is free. «They're going to want to pay for the security.»

## Conditions that flip the answer

| Situation | Leaning |
|---|---|
| No audience yet, wants income later | Open core plus paid hosted tier [GI-24, GI-01] |
| Edge is proprietary data or workflow | Open the shell, keep the data and context closed [GI-28] |
| Business buyers who need support | Open source plus paid support or security [GI-27] |

## Gaps

My rulebook doesn't cover maintenance load, contributor management, the time cost of issues and PRs, or license choice (restrictive vs permissive). Those are big for a solo dev, so get them from another seat.

## Strongest caveat

GI-24 is X-only, three sources, and survivorship-prone. The «$500K+» open-source founder figures are self-reported and unverified. Nobody posts about the repos that got starred and never earned a cent.

```json
{"position": "CONDITIONAL", "recommendation": "Open source the code as distribution only if there is a paid hosted, agent or support layer to sell on top, and keep any proprietary data or context closed.", "confidence": "medium", "rules": ["GI-24", "GI-01", "GI-10", "GI-23", "GI-28", "GI-27"]}
```
