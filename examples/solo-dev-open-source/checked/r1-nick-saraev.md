## Saraev rulebook seat: CONDITIONAL, and mostly off-map

**Bottom line:** The rulebook barely touches open-source licensing. Where it bites, the logic is commercial. Release code only when it feeds a paid offer through credibility or leads. Keep closed whatever the developer actually charges for.

**Where the rules apply**

- **Templates are the margin, and free libraries erode it.** The rulebook treats a tested template library as the asset that makes delivery cheap: «Instead of you doing all of the work from 0% to 100%, you do the work from 90% to 100%.» Its own grain-of-salt note says free public template libraries lower what clients will pay for a "template." If the side project is the reusable core of a paid service, open-sourcing it gives that leverage away. [NS-V1]
- **Free code works as borrowed credibility.** Before case studies exist, the rulebook endorses "rebuilt free systems as demos" and "Google me." A public repo fits that bucket for someone with no track record. [NS-S4]
- **Visibility from releasing comes later, not first.** «So, yeah, as I mentioned before, best lead gen, always unsexy.» Content-style visibility, which a public repo resembles, ranks after a credible result. Don't expect a release alone to bring income. [NS-L1]
- **Sell before polishing the release.** Builders over-build and under-sell. Prepping a repo for the public (docs, issues, PRs) is technical work that competes with revenue work. Pick one approach and hold it: «After that, I'd recommend setting a no change rule for 90 days.» [NS-S3]
- **Buyers don't care about the license.** «Business owners care about outcomes, not technology.» Open versus closed matters to developers, not to most paying customers. [NS-O1]
- **Find the bottleneck first.** If the developer's constraint is attention or intake, a public release might widen it. If the constraint is delivery time, the maintenance load narrows it. [NS-B1]

~~[STRUCK by verify: quote not in rulebook (loose)]~~ ~~**Not covered by the rulebook:** license choice, community maintenance load, contributor management, forks, and hobby or learning motives for releasing. Its tools table does label n8n "source-available (fair-code), not OSI open source" as a factual note, but no rule recommends a hybrid license.~~

**What would change the answer:** whether the project earns money or feeds a service, and whether the developer has any track record yet.

**Biggest caveat:** Every rule here was built for agency owners selling B2B services. None was written for software products or open-source communities, so I'm stretching them by analogy.

```json
{"position": "CONDITIONAL", "recommendation": "Open-source only what builds credibility or leads for a paid offer, and keep closed the reusable core that is the actual source of margin.", "confidence": "low", "rules": ["NS-V1", "NS-S4", "NS-L1", "NS-S3", "NS-O1", "NS-B1"]}
```
