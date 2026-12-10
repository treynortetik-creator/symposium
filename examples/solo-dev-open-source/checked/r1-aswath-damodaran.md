**Position: CONDITIONAL.** The Damodaran rulebook can't tell you which license to pick, but it does name the test: open-source it only if doing so fits the story of how this project pays off. If there's no money story, the decision is cheap either way.

~~[STRUCK by verify: quote not in rulebook (loose)]~~ ~~- **Start with the story, then the numbers [AD-01].** Can the developer say in two sentences how the project creates value? Examples: "portfolio piece that lands a job," "paid SaaS," "tool others build on." Then map the license choice onto growth, margins, reinvestment (their own hours) and risk. Without that story, the license debate is just noise.~~
- **Run the 3P test on the payoff [AD-02].** «Is it possible? Is it plausible? Is it probable?» Picture open source bringing contributors, visibility and income. That is *possible*. For most solo side projects it is rarely *probable*. Label which one you're claiming.
- **Work back to the revenue needed [AD-03].** Suppose closed-source is meant to protect income. Compute the revenue it has to earn to repay the hours put in. If that number is implausible, closing the code protects nothing, and openness for visibility costs little.
- **Unit economics [AD-26].** Software's near-zero marginal cost is what makes a paid version viable. If the paid value lives in hosting or service rather than the code itself, a hybrid model keeps that intact. If the product leans on AI compute, users carry real costs [AD-28], and the paid tier has to be priced to cover them.
- **Restraint on maintenance [AD-31].** «I believe that investors lose more money from companies trying to do too much rather than from them doing too little, and from overreaching than from underachieving.» A public repo with issues, PRs and support requests is extra scope. Release only what the developer can actually maintain.
- **Key-person risk and control [AD-33], [AD-32].** A solo project dies with its builder. Open source is one way to make the project outlast them. The cost is giving up sole control over its direction.

**What would change the answer most:** whether the developer's goal is income, reputation or learning; whether the value sits in the code or in a hosted service; and how many hours a week they can give it.

**Not covered:** My rulebook doesn't cover license mechanics (MIT vs. AGPL vs. source-available), community dynamics, or how open source drives marketing and visibility.

**Strongest grain of salt:** most of this corpus is written from a public-market investor's chair, and AD-33 rests on one post. Carrying it over to a solo hobby project is an analogy, not evidence.

```json
{"position": "CONDITIONAL", "recommendation": "Decide the license by first stating how the project is meant to pay off (income, reputation, longevity) and computing whether closed-source protection is actually worth the revenue it would need, while capping maintenance scope.", "confidence": "medium", "rules": ["AD-01", "AD-02", "AD-03", "AD-26", "AD-31", "AD-33", "AD-32"]}
```
