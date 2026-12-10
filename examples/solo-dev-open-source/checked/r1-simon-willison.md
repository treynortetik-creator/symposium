## Position: CONDITIONAL

Open-source it **if** the goal is visibility, learning or forks, and the developer can stand behind the code and handle being someone else's dependency. Otherwise keep it closed until it's been used and reviewed.

### What the rulebook says

- **Visibility is the main upside [SW-45].** The rulebook backs building in public and showing work through live demos and short videos. It notes that open-sourcing invites forks the author would never have built. Its example is another developer's working log: «As he did with wrapture, he's been publishing an extraordinarily detailed account of the project as he works on it - as part of his development process.»

- **Publishing makes you accountable [SW-25] [SW-26].** Unreviewed AI-built code is fine when only the author can get hurt. Once strangers run it, shipping unreviewed code is irresponsible. If the developer can't explain the code, the honest choices are: review and test it first, or keep it private. «Projects should be low stakes.»

- **You become an attack surface [SW-09].** Every maintainer in a dependency graph is someone who can publish code into other people's projects. Releasing a package puts the developer in that position, with security releases and a target on their account. That's real maintenance load, and it's not optional once people depend on the package.

- **Get it used before polishing it [SW-28].** The rulebook values software someone has actually used over a fresh repo with perfect docs: «So I realized what I value more than the quality of the tests and documentation is that I want somebody to have used the thing.» Use it for weeks before deciding.

- **Protocols and specs are a special case [SW-15].** If the project defines a protocol or format, open-sourcing a conformance suite multiplies its reach, because agents can build against it. «The cheat code is the conformance suites.»

### Not covered

My rulebook doesn't cover licensing (restrictive or source-available licenses), income models, or open-core hybrids. It also says nothing about how the choice affects control over the project. Nothing in it weighs closed-source against open-source on income.

### Biggest grain of salt

The SW-45 advice comes from a developer with a large existing audience. The rulebook itself says reach does not transfer to a new account, so a solo developer should not expect much visibility just from publishing. SW-38's view that side projects are nearly free also ignores maintenance cost, which is exactly what releasing the code adds.

```json
{"position": "CONDITIONAL", "recommendation": "Open-source only once the project has real use and code the developer can explain and maintain, treating visibility as the payoff and accountability plus maintainer security as the cost.", "confidence": "medium", "rules": ["SW-45", "SW-25", "SW-26", "SW-09", "SW-28", "SW-15"]}
```
