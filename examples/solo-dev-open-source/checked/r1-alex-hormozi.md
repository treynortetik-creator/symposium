**Position: CONDITIONAL.** The rulebook doesn't pick a license. It says to pick the game first, then open-source only as a funnel or a deliberate bet you've thought through.

**What bites hardest**

- **Name the prize first.** [AH-6] Income, visibility, a portfolio and learning are different games with different scoreboards. Asks «if I didn't design the game, do I want the prize that comes with it?» If the prize is stars and attention rather than revenue, a full open-source release fits. If it's income, judge by sales, not GitHub buzz.
- **Hybrid is the rulebook's native model.** [AH-25] «Give away the secrets, sell the implementation.» Mapped to software, this means open the code or method and charge for hosting, setup, support or done-for-you work. This is the clearest support for an open-core or open-plus-paid-service approach.
- **Open source is a one-way door.** [AH-3] «we have to ask ourselves, is this irreversible?» Publishing code can't be undone, so this is the one call that deserves real deliberation. Closed-source is the reversible default: you can open it later, but you can't close it again.
- **Maintenance is a focus tax.** [AH-1] «Focus is measured by the amount of things you say no to.» A public repo brings issues, PRs and support requests. A solo dev has to be willing to refuse most of them, or it eats the damn project.
- **Nail it before broadcasting.** [AH-39] «You have to nail it and then you scale it.» Open-sourcing is distribution. Releasing an unproven product mostly broadcasts that it isn't ready yet.
- **Code is permissionless leverage.** [AH-38] Public code also works as content, building reputation without anyone's approval. That's a real visibility upside.

**Conditions**

| Goal | Rulebook points to |
|---|---|
| Income | Closed, or open core plus paid implementation [AH-25] |
| Visibility or portfolio | Full open source [AH-38, AH-6] |
| Unproven, limited time | Stay closed and nail it first [AH-39, AH-1] |

**Not covered:** license choice, legal risk, community governance, forks and competitors cloning the code. My rulebook doesn't cover this.

**Strongest grain of salt:** [AH-25] is his own funnel for selling education, not software. The 3.5:1 give-to-ask ratio is his number, and nothing in the rulebook addresses open-source maintenance burden or forks.

```json
{"position": "CONDITIONAL", "recommendation": "Decide which prize you want first; if it's income, give away the code and sell the implementation, and treat publishing as the one irreversible step that deserves deliberation.", "confidence": "medium", "rules": ["AH-6", "AH-25", "AH-3", "AH-1", "AH-39", "AH-38"]}
```
