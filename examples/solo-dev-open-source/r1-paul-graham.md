## Paul Graham rulebook: CONDITIONAL

**Position:** Open-source it if that gets real users talking to you fastest. Keep it closed if the code itself is the income engine and the developer wants ramen profitability.

**What bites hardest**

- **Users are the test, not the license.** [PG-9] Every licensing option is beside the point if nobody wants the damn thing. The first question is whether anyone uses it, not how it's licensed.
- **Release as a way to start conversations.** [PG-10] «It's so important to launch fast that it may be better to think of your initial version not as a product, but as a trick for getting users to start talking to you.» Open-sourcing is one cheap way to launch. Don't polish the repo for months first.
- **Product before business model.** [PG-14] «It is irresponsible not to think about business models. It's just ten times more irresponsible not to think about the product.» Debating licenses before you have traction is mostly a distraction.
- **Value created vs. captured.** [PG-8] «As Tim O'Reilly said, you should create more value than you capture.» Open source fits this rule well. [PG-7], though, asks what makes the project more powerful, such as owning the customer relationship. A hybrid model (open core, hosted paid tier) is the closest fit to both rules.
- **Income goal changes the answer.** [PG-20] If the goal is enough money to make the day job optional, keep whatever part customers would pay for under the developer's control.
- **Focus.** [PG-36] A solo developer drowning in issues and pull requests loses speed. Only open the parts they can afford to maintain.

**What would change the answer:** the income goal ([PG-20]), whether users are developers who value source access ([PG-12]), and whether the side project could become the real product ([PG-7]).

**My rulebook doesn't cover this:** license mechanics (MIT vs. AGPL vs. source-available), the cost of maintaining an open-source community, or how forks and competitors copying the code would play out.

**Strongest caveat:** the seat's default salt. This frame is venture-funded exponential growth, and it transfers poorly to a solo side project that may want to stay small. None of the rules was written about open source specifically.

```json
{"position": "CONDITIONAL", "recommendation": "Choose whichever release mode gets real users talking to you fastest, and keep closed only the part that carries income if ramen profitability is the goal.", "confidence": "low", "rules": ["PG-9", "PG-10", "PG-14", "PG-8", "PG-7", "PG-20", "PG-36", "PG-12"]}
```
