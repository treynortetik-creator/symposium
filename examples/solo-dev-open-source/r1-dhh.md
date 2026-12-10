## The DHH rulebook's position: CONDITIONAL, leaning open

**Open the source if the income, if any, comes from something other than the code itself.**

**1. Code protects nothing, so closing it buys little.** [DHH-41] is the hardest-biting rule: agents have collapsed the cost of writing software, so secrecy is a weak defense. «So anyone who still thinks that there is moat in source code, even millions of lines of it, or that that is going to protect their ecosystem, are delusional.» For a solo dev, closed-source "control" mostly protects nothing worth a damn.

**2. Openness is a visibility play.** [DHH-40] says to out-teach rather than outspend bigger rivals: «We could have better insights and we could share them.» [DHH-44] adds that pure coding skill is losing value, while distribution and communication matter more. Public source works as marketing.

**3. Maintenance load is a choice, not an obligation.** [DHH-39] says an open project owes no contributor a merge: «You can simply say no, or even better, you can say no, thank you.» That shrinks the biggest feared cost of open source, the flood of PRs, especially agent-written ones.

**4. Protect income through the customer relationship, not the code.** [DHH-28] says to own billing and avoid platform permission gates. If money matters, the moat is a direct customer relationship, not a closed repo.

**5. Small is the endgame.** [DHH-33] says a team of one is legitimate, so open-sourcing need not mean growing into a community-management job.

## Gaps
- **Restrictive or hybrid licenses:** the rulebook doesn't cover this.
- **Hard time and maintenance estimates per option:** the rulebook doesn't cover this.

## What would change the answer
- **Revenue model.** If the code itself is the product being sold, nothing here endorses closing it, but nothing endorses opening it either. Then the rulebook is silent.
- **Audience.** Whether the developer already has one matters (see the caveat below).

## Strongest caveat
[DHH-40]'s grain of salt: out-teaching works for DHH «because he already has the audience». Wait, that phrase isn't a Quote line, so drop the guillemets. The point stands: the caveat says out-teaching works for him because he already has an audience. A solo dev with no following may get zero visibility from opening the code. [DHH-41] is also a forecast, not data.

```json
{"position": "CONDITIONAL", "recommendation": "Open the source unless the code itself is the paid product, since code is no moat, and keep income tied to a direct customer relationship while freely saying no to contributors.", "confidence": "medium", "rules": ["DHH-41", "DHH-40", "DHH-39", "DHH-28", "DHH-44", "DHH-33"]}
```
