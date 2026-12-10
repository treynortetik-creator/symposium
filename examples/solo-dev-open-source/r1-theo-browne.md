**Position: CONDITIONAL, leaning DO.** The Theo Browne rulebook favors shipping open, provided the developer can publish safely and keep the issue queue from eating their time. It's damn thin on income, licensing and hybrid models.

**What the rulebook says**

- **Default to open.** [TB-37] is the only rule that speaks directly to this choice. It says open-source new software, be transparent about what it collects, welcome forks, and reject misleading branding. Quote: «Releasing closed source software right now feels a tad insane to me»
- **Clean the repo before it goes public.** [TB-42] warns that AI quickly turns public commits into working exploits. Before release, strip secrets from the code and its history, and keep keys separated and revocable: «make sure your api keys are very well protected very well separated and easy to revoke»
- **Budget for maintenance by closing threads.** [TB-36] frames the work as building the tool for yourself, then closing every open item by merging, answering or dropping it: «Every time you open a thread, the goal should be to close it.» A solo maintainer who can't triage that ruthlessly will get buried.
- **Many feature requests aren't code work.** [TB-39] suggests a lot of incoming requests can be answered with a prompt or docs instead of new code: «I would say ~70% of feature requests in T3 Code are prompt skill issues at this point»
- **Be honest when you change course.** If the developer later restricts the license or adds telemetry, [TB-38] says state the loss plainly first and own any miss.

**Not covered**

My rulebook doesn't cover:
- licensing choices (permissive, copyleft, source-available)
- hybrid open-core splits
- monetizing a solo project
- visibility numbers

[TB-40] is about platform fees, is an older view, and doesn't transfer.

**What would change the answer**

- Whether the code holds secrets or customer data ([TB-42]).
- Whether the developer is building for themselves or for income. The rulebook only really addresses the first.

**Strongest grain of salt**

[TB-37] comes from 10 short X posts made during a telemetry controversy over his own open-source product. The framing is self-interested, and it rests on no data about solo-developer outcomes.

```json
{"position": "CONDITIONAL", "recommendation": "Default to open source if the repo is scrubbed of secrets and the developer can ruthlessly close issues; the rulebook is silent on licensing and income.", "confidence": "low", "rules": ["TB-37", "TB-42", "TB-36", "TB-39", "TB-38"]}
```
