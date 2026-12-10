# Hamel Husain rulebook (CPO seat)

**Who:** Hamel Husain, machine learning engineer and AI consultant (by his own account formerly at GitHub, where he led research leading up to Copilot, and Airbnb); co-teaches a paid AI evals course for engineers and PMs with Shreya Shankar and writes at hamel.dev.

**Corpus:** 244 sources. 52 blog posts and evals-FAQ answers from hamel.dev, 2025-03-24 to 2026-11-28; 59 video transcripts (Whisper, from audio), 2025-03-22 to 2026-11-10; 133 X posts, 2026-09-11 to 2026-12-07. **15 of his 74 indexed videos are not transcribed yet**, so this round covers 59. Haiku extracted 457 items from 169 sources (52 posts, 45 videos, 72 X posts); 358 items from 136 sources feed the rules below. X ids are the post URL. Source list: SOURCES.tsv.

**Built:** 2026-12-07 (Haiku extraction, Opus clustering and quote check).

Rules distilled from public content. Not affiliated with or endorsed by Hamel Husain. Every rule cites its source.

**Reading it.** "Sources: n of 244" = how many source files had an extracted item in the cluster: a proxy for how central the idea is to him, not proof it works. "Dated" = newest source in the cluster. Every quote is a verbatim substring of its source (exact-match test on 2026-12-07; 0 dropped). Transcripts are Whisper output, so wording is his speech as transcribed, punctuation is the transcriber's. Many videos are his course's guest lectures; Whisper does not label speakers, so only lines that are clearly his (intros, his own Q&A remarks, solo videos) are used, and guest material is filtered. "(older view)" = every supporting source predates 2026-06; where a newer source disagrees, the newer view wins and the conflict is logged at the end. Grain-of-salt types: opinion, anecdote, self-reported, data.

**Bias to keep in mind:** he sells an evals course and evals consulting. Nearly every rule ("look at your data", "no generic metrics", "don't trust benchmarks", "measurement is the durable skill") also markets that product. The advice is mostly mainstream ML practice, but weigh how loudly he says it.

**Seat:** CPO, the measurement lens: how to tell whether an AI product is actually good, who judges quality, and how to trust an automated judge. His centre of gravity is error analysis (read traces, count failures) and binary, human-validated evaluators.

## Look at the data


### HH-01. Look at the data first; error analysis is the highest-ROI step

- **Rule:** Before you pick metrics, write evals, buy a tool or plan, read real traces; never skip error analysis, it is where the biggest improvements come from.
- **Use when:** Any "how do we evaluate this?" or "which eval tool should we buy?" question; the start of any AI feature review.
- **Quote:** "Always look at the data." (2026-03-26-revenge, *The Revenge of the Data Scientist*)
- **Quote:** "error analysis, which is my favorite technique by far when building AI products because it has such a high impact." (e2i6JbU2R-s, *Error Analysis: The Highest ROI Technique In AI Engineering*)
- **Sources:** 13 of 244 (14 items)
- **Dated:** 2026-11-27
- **Grain of salt:** Opinion from consulting and teaching (anecdote at scale; "highest ROI" is never measured against alternatives). He and Shreya Shankar sell an evals course built on this exact message, so expect it in every answer. Cheap to test: one afternoon of trace reading.

### HH-02. Write open notes, then group and count

- **Rule:** Write free-form notes on anything that makes the product less useful (model fault or not), cluster them into a failure taxonomy, count, and decide what to fix before chasing root causes.
- **Use when:** Turning a pile of reviewed traces into a priority list.
- **Quote:** "Axial coding is the most important step." (2025-06-27-why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performe, *Q: Why is “error analysis” so important in AI evals, and how is it performed?*)
- **Quote:** "Yes. Write down anything that makes the product less useful." (https://x.com/HamelHusain/status/2103922583791874164, *X post, 2026-09-26*)
- **Sources:** 7 of 244 (9 items)
- **Dated:** 2026-10-21
- **Grain of salt:** Borrowed qualitative-research method (open and axial coding from grounded theory) plus his team's practice (self-reported). Counts are only as good as the sample.

### HH-03. A human reads first; agents scale it

- **Rule:** Hand-annotate at least ~30 traces yourself before an agent suggests failures; AI scales what you learned, it does not replace looking.
- **Use when:** Someone proposes "just ask Claude to find all the errors" in a dataset or trace dump.
- **Quote:** "Use LLMs to scale what you’ve learned, not to avoid looking at data." (2025-07-24-what-parts-of-evals-can-be-automated-with-llms-html, *Q: What parts of evals can be automated with LLMs?*)
- **Quote:** "We recommend annotating at least 30 traces with a process called error discovery yourself before asking the agent to suggest failures." (2026-09-01-how-many-examples-do-i-need-for-an-eval-html, *Q: How many examples do I need for an eval?*)
- **Quote:** "Now, a coding agent can find some errors, but it's not going to find all the errors." (Ime2rOZTVAw, *7 Most Common AI Eval Mistakes (From Teaching 5K+ Engineers & PMs)*)
- **Sources:** 10 of 244 (12 items)
- **Dated:** 2026-11-10
- **Grain of salt:** Opinion plus a demo where coding agents missed error categories. Models improve fast; the "agents miss errors" observation is from October 2026 tools and should be re-checked as they change.

### HH-04. Explore broadly, keep random traces, stop at saturation

- **Rule:** Sample for exploration early, keep random traces in every batch, then use signals to hunt rare failures; stop when new traces show no new failure modes.
- **Use when:** Deciding how many traces to review and which ones.
- **Quote:** "Keep some random traces in every batch so you can discover new problems." (https://x.com/HamelHusain/status/2105311756260090191, *X post, 2026-09-30*)
- **Quote:** "Continue until new traces stop revealing failure modes or changing existing ones." (2026-09-01-how-many-examples-do-i-need-for-an-eval-html, *Q: How many examples do I need for an eval?*)
- **Sources:** 11 of 244 (15 items)
- **Dated:** 2026-11-10
- **Grain of salt:** Practitioner heuristic. His numbers drift (30, 50-100, 100); the saturation rule is the stable part. See contradictions.

### HH-05. Annotate the first upstream failure

- **Rule:** In a long or multi-step trace, mark only the first thing that went wrong; later errors usually cascade from it.
- **Use when:** Reviewing agent, multi-turn or very long traces.
- **Quote:** "Focus on the first upstream failure." (https://x.com/HamelHusain/status/2100993257555529902, *X post, 2026-09-18*)
- **Quote:** "Annotate only the first failure in the trace at first." (2025-05-29-how-do-i-debug-multi-turn-conversation-traces-html, *Q: How do I debug multi-turn conversation traces?*)
- **Sources:** 4 of 244 (7 items)
- **Dated:** 2026-09-18
- **Grain of salt:** Heuristic from debugging practice; sound for cascading pipelines, weaker when failures are independent.

### HH-06. Real traces beat synthetic data

- **Rule:** Use real (or redacted) interactions; synthetic data is a last resort, generated as user inputs from defined dimensions, and can never tell you how common a failure is.
- **Use when:** Someone wants to generate a test set before the product has users, or the traces are sensitive.
- **Quote:** "If none of the above options are possible, synthetic data should be your last resort." (2026-09-14-how-can-i-do-error-analysis-when-production-traces-contain-sensitive-d, *Q: How can I do evals when traces contain sensitive data?*)
- **Quote:** "Synthetic data cannot tell you how common a failure is in production." (2025-06-01-what-is-the-best-approach-for-generating-synthetic-data-html, *Q: What is the best approach for generating synthetic data?*)
- **Sources:** 6 of 244 (11 items)
- **Dated:** 2026-11-10
- **Grain of salt:** Opinion; the frequency point is simple logic. He softens it for simulations (see contradictions).

### HH-07. Build your own data viewer

- **Rule:** Build a custom annotation interface that shows traces the way users see them, with hotkeys and progress counts; it is the most impactful eval investment.
- **Use when:** Choosing between spreadsheets, a vendor UI and a small internal review app.
- **Quote:** "Build a custom annotation tool. This is the single most impactful investment you can make for your AI evaluation workflow." (2026-09-18-evals-faq, *AI Evals: Everything You Need to Know*)
- **Quote:** "And I think this is really important because it removes all friction from looking at data." (e2i6JbU2R-s, *Error Analysis: The Highest ROI Technique In AI Engineering*)
- **Sources:** 7 of 244 (11 items)
- **Dated:** 2026-10-16
- **Grain of salt:** The "10x faster" claim is his estimate, not a measured result (self-reported). With AI coding, a custom viewer now costs hours, which makes the advice cheaper to follow than when he first gave it.

## Who owns quality


### HH-08. One domain expert is the benevolent dictator

- **Rule:** Appoint one trusted domain expert to set the quality bar and make the final call; developers should not annotate unless the product is a coding tool.
- **Use when:** Deciding who labels, who writes the rubric, and who breaks ties on "is this good?".
- **Quote:** "For most small to medium-sized companies, appointing a single domain expert as a “benevolent dictator” is the most effective approach." (2025-05-31-how-many-people-should-annotate-my-llm-outputs-html, *Q: How many people should annotate my LLM outputs?*)
- **Quote:** "So unless you're building a coding agent, your developers should not be the ones annotating data." (Bc15F1xlbTA, *I Ranked Every AI Eval Concept From Worst to Best*)
- **Sources:** 4 of 244 (7 items)
- **Dated:** 2026-10-16
- **Grain of salt:** Opinion from consulting. Fits small and mid-size companies (his own caveat); in regulated or multi-specialty products one person may not cover the domain.

### HH-09. Evals are not a separate team

- **Rule:** Do not make evals its own role or outsource error analysis; it breaks the loop from failure to fix and becomes a silo.
- **Use when:** Org design for AI quality: an "evals team", an outsourced labeling vendor, or a new hire just for evals.
- **Quote:** "I don't think eval should be its own discipline." (V07jAHSsQOU, *How To Decide Who Owns AI Evals*)
- **Quote:** "Outsourcing error analysis is usually a big mistake (with some exceptions)." (2025-07-24-should-i-outsource-annotation-and-labeling-to-a-third-party-html, *Q: Should I outsource annotation & labeling to a third party?*)
- **Sources:** 3 of 244 (7 items)
- **Dated:** 2026-10-16
- **Grain of salt:** Opinion. Hiring outside subject-matter experts is fine by his own definition. Large orgs with compliance-driven review may need dedicated roles anyway.

### HH-10. Consultants teach; domain knowledge stays in-house

- **Rule:** Hire an AI consultant to educate your team or on pay-for-results terms, never to implement and walk away.
- **Use when:** Considering an outside firm to "do AI" for a team or company.
- **Quote:** "If you're going to use a consultant, use it for education." (HhUHKpSTswg, *When Hiring an AI Consultant Makes Sense*)
- **Quote:** "you can inject your domain knowledge directly into the tool or product you're trying to build" (HhUHKpSTswg, *When Hiring an AI Consultant Makes Sense*)
- **Sources:** 1 of 244 (4 items)
- **Dated:** 2026-07-02
- **Grain of salt:** Opinion from a working AI consultant who also sells education; his recommendation matches his own business model. Still a common view in AI enablement.

### HH-11. Outsiders can start; experts make the hard calls

- **Rule:** People new to a domain can find real, low-hanging problems in traces, but judgments needing specialized or cultural knowledge go to the expert or a native-speaking reviewer.
- **Use when:** Non-experts (engineers, PMs, enablement staff) want to help with evals; multilingual products.
- **Quote:** "However, don’t assume you need domain expertise to start being useful!" (2026-09-17-can-i-help-with-evals-if-im-not-a-domain-expert-html, *Q: Can I help with evals if I’m not a domain expert?*)
- **Quote:** "Because of these limitations, we recommend involving a reviewer who understands both the language and the cultural context of your users." (2026-09-25-how-do-i-evaluate-outputs-in-a-language-i-dont-speak-html, *Q: How do I evaluate outputs in a language I don’t speak?*)
- **Sources:** 3 of 244 (6 items)
- **Dated:** 2026-09-28
- **Grain of salt:** Opinion; reasonable. Watch for outsiders mislabeling subtle domain errors as fine.

### HH-12. Let the rubric emerge; label independently

- **Rule:** Do not write the rubric before reviewing examples; expect criteria drift, and have annotators label alone before reconciling.
- **Use when:** Setting up a labeling round or noticing reviewers rubber-stamp outputs.
- **Quote:** "Don’t underestimate the degree of criteria drift that will happen as you review examples!" (2026-09-14-do-i-need-a-reference-answer-before-annotating-data-html, *Q: Do I need a reference answer or rubric before annotating data?*)
- **Quote:** "Have annotators label the same examples independently before they discuss them." (2025-05-31-how-many-people-should-annotate-my-llm-outputs-html, *Q: How many people should annotate my LLM outputs?*)
- **Sources:** 3 of 244 (4 items)
- **Dated:** 2026-09-17
- **Grain of salt:** Borrowed from annotation research (criteria drift is a published finding by Shreya Shankar's group; not re-checked today). Sound practice.

## Building evaluators


### HH-13. No generic metrics

- **Rule:** Never use off-the-shelf scores (helpfulness, coherence, conciseness, hallucination) or similarity to a reference answer as quality measures; measure your product's specific failures.
- **Use when:** A vendor dashboard, platform team or exec asks for an out-of-the-box "quality score", or someone proposes ROUGE/embedding similarity as the eval.
- **Quote:** "We strongly advise against offering generic metrics, such as helpfulness or coherence, as a shortcut." (2026-09-19-what-should-an-internal-eval-platform-standardize-across-teams-html, *Q: What should an internal eval platform standardize across teams?*)
- **Quote:** "Similar wording does not tell you whether an answer works for your application." (https://x.com/HamelHusain/status/2107486073987219784, *X post, 2026-10-06*)
- **Sources:** 14 of 244 (15 items)
- **Dated:** 2026-11-10
- **Grain of salt:** His most repeated opinion (12+ sources). Note the bias: his course and consulting sell the custom alternative. Generic scores can still be a cheap smoke alarm; the claim is that they mislead as a quality measure.

### HH-14. Binary pass/fail, not 1-5 scales

- **Rule:** Evals return pass or fail on one scoped failure; track gradual progress with several binary sub-checks, not Likert scores.
- **Use when:** Designing a judge rubric or a human labeling form.
- **Quote:** "Start with binary labels to understand what ‘bad’ looks like. Numeric labels are advanced and usually not necessary." (2025-05-29-why-do-you-recommend-binary-passfail-evaluations-instead-of-1-5-rating, *Q: Why do you recommend binary (pass/fail) evaluations instead of 1-5 ratings (Likert scales)?*)
- **Quote:** "It'll check to make sure that your evals are binary, pass-fail, and not things like Likert scales or letter grades." (c5Ur73GosR4, *8 Claude Code skills I use for building better AI evals*)
- **Sources:** 6 of 244 (8 items)
- **Dated:** 2026-10-15
- **Grain of salt:** Opinion backed by reasoning about annotator consistency and sample size; not his own data. Some domains (ranking, graded relevance) genuinely need scales.

### HH-15. One evaluator per failure mode

- **Rule:** Build a separate judge for each failure type and give it only the part of the trace it needs; never one judge for "overall quality".
- **Use when:** A proposed judge prompt lists five or more things to check.
- **Quote:** "The most common mistake people make is directing their LLM judge to catch too many different kinds of errors at once." (2026-09-18-evals-faq, *AI Evals: Everything You Need to Know*)
- **Quote:** "Instead, we recommend building a separate judge for each type of failure." (2026-09-19-what-should-i-do-when-i-cant-get-my-llm-judge-to-agree-with-human-revi, *Q: What should I do when I can’t get my LLM judge to agree with human reviewers?*)
- **Sources:** 5 of 244 (6 items)
- **Dated:** 2026-10-15
- **Grain of salt:** Opinion; cost goes up with judge count, which he answers with "cheapest eval that works" (next rule).

### HH-16. Use the cheapest check that works

- **Rule:** If code can test it, use an assertion; reach for an LLM judge only for subjective failures, and weigh its cost first.
- **Use when:** Choosing how to automate a failure check, or building CI checks.
- **Quote:** "Use a code-based eval when an objective rule can identify the failure." (2026-09-01-how-many-examples-do-i-need-for-an-eval-html, *Q: How many examples do I need for an eval?*)
- **Quote:** "You should always try to have cheap evals wherever possible." (Bc15F1xlbTA, *I Ranked Every AI Eval Concept From Worst to Best*)
- **Sources:** 8 of 244 (9 items)
- **Dated:** 2026-10-10
- **Grain of salt:** Standard engineering economics; uncontroversial.

### HH-17. Don't eval everything; let failures pick the evals

- **Rule:** Fix trivial problems directly; skip the up-front eval matrix and eval-driven development; build evaluators only for important failures that persist after a prompt fix and that you can actually trigger.
- **Use when:** A long brainstormed eval list, a plan that starts with "define all eval categories", or a team labeling things that were never problems.
- **Quote:** "If it's trivial and you know how to fix it, just go fix it." (mF4CaijvJos, *How To Build AI Evals*)
- **Quote:** "Generally no. Eval-driven development (writing evaluators before implementing features) sounds appealing but creates more problems than it solves." (2026-09-18-evals-faq, *AI Evals: Everything You Need to Know*)
- **Sources:** 10 of 244 (14 items)
- **Dated:** 2026-11-10
- **Grain of salt:** Opinion, contrarian to the "write tests first" instinct; the student story in the source is anecdote. Regulated products may still need evals for rare-but-severe failures.

### HH-18. Agents: score the outcome, then the steps (older view)

- **Rule:** Judge an agent end to end on task success first, then test each tool call (name, arguments, result, state, authorization) and map where workflows break.
- **Use when:** Evaluating a multi-step agent or tool-using workflow.
- **Quote:** "Treat the agent as a black box and decide whether it met the user’s goal." (2025-06-29-how-do-i-evaluate-agentic-workflows-html, *Q: How do I evaluate agentic workflows?*)
- **Quote:** "Also test authorization and preconditions." (2025-06-29-how-do-i-evaluate-agentic-workflows-html, *Q: How do I evaluate agentic workflows?*)
- **Sources:** 2 of 244 (5 items)
- **Dated:** 2025-06-29
- **Grain of salt:** Opinion and method from 2025 FAQ posts; no newer extracted restatement, though nothing contradicts it.

### HH-19. Guardrails are not judges (older view)

- **Rule:** Inline guardrails must be fast with very few false positives; keep slow LLM judges out of the request path, and read any off-the-shelf guardrail's prompt.
- **Use when:** Someone proposes using an eval judge to block live responses.
- **Quote:** "For this reason, you would almost never use a slow or non-deterministic LLM-as-Judge as a synchronous guardrail." (2025-07-16-can-my-evaluators-also-be-used-to-automatically-fix-or-correct-outputs, *Q: Can my evaluators also be used to automatically fix or correct outputs in production?*)
- **Quote:** "Word of caution: Do not use llm guardrails off the shelf blindly. Always look at the prompt." (2025-06-29-whats-the-difference-between-guardrails-evaluators-html, *Q: What’s the difference between guardrails & evaluators?*)
- **Sources:** 2 of 244 (5 items)
- **Dated:** 2025-07-16
- **Grain of salt:** Engineering reasoning, 2025. Faster, cheaper judge models since then may move the latency line.

### HH-20. Debug retrieval first; measure, don't follow "RAG is dead"

- **Rule:** Evaluate retrieval with search metrics before generation, tune chunking as a hyperparameter, and ignore blanket claims that RAG or evals are dead.
- **Use when:** Any RAG, search or context-retrieval design, or a hype take about retrieval.
- **Quote:** "In summary, debug retrieval first using IR metrics, then tackle generation quality using properly validated LLM judges." (2025-06-10-how-should-i-approach-evaluating-my-rag-system-html, *Q: How should I approach evaluating my RAG system?*)
- **Quote:** "They claim “RAG is dead” or “evals are dead,” yet build systems that depend on those concepts." (2026-03-26-revenge, *The Revenge of the Data Scientist*)
- **Sources:** 6 of 244 (11 items)
- **Dated:** 2026-09-25
- **Grain of salt:** Opinion; the "late interaction helped every time" line is his anecdote from introducing a guest talk.

## Trusting the judge


### HH-21. A judge is a classifier: check it against human labels

- **Rule:** Never trust an LLM judge until you have measured its agreement with human labels, as you would any classifier.
- **Use when:** Any automated eval result that is about to be reported or acted on.
- **Quote:** "The only way to trust a judge is to check it with human labels." (Bc15F1xlbTA, *I Ranked Every AI Eval Concept From Worst to Best*)
- **Quote:** "An LLM judge that returns Pass or Fail is also a classifier." (2026-09-19-can-i-use-jev-for-evals-html, *Q: Can I use Jev for evals?*)
- **Sources:** 14 of 244 (15 items)
- **Dated:** 2026-10-21
- **Grain of salt:** Standard ML practice; strong. His observation that "most people" skip it is anecdote.

### HH-22. Enough labels, a held-out split, both error rates

- **Rule:** Collect ~100-200 labels per failure mode (at least 50 pass and 50 fail), tune on a dev split, check on a test split, and track true-positive and true-negative rates.
- **Use when:** Building or reviewing a judge; deciding when a judge is good enough to ship.
- **Quote:** "Label 100 to 200 examples for each failure mode." (2026-09-01-how-many-examples-do-i-need-for-an-eval-html, *Q: How many examples do I need for an eval?*)
- **Quote:** "If test scores are much worse than dev scores, investigate whether you’ve overfit." (2026-09-19-how-do-i-know-if-i-can-trust-my-automated-eval-html, *Q: How do I know if I can trust my automated eval?*)
- **Sources:** 4 of 244 (7 items)
- **Dated:** 2026-09-30
- **Grain of salt:** Numbers are his team's working targets, not derived from power analysis. The overfit and rare-failure warnings are standard statistics.

### HH-23. Pick precision and recall on purpose

- **Rule:** Set minimum precision and recall for your use case, tune the decision threshold instead of using 0.5, choose the trade-off from business costs rather than F1, and correct reported failure rates for judge error.
- **Use when:** Turning judge scores into a pass/fail decision or a reported failure rate.
- **Quote:** "Be intentional, don’t just use F1 score because this post did!" (2026-10-20-decision-model-evals, *How To Use Decision Models for Evals*)
- **Quote:** "It's really important to think about this threshold and not just use the default" (qfnugIcmTsM, *How to Use Decision Models for Evals (Jev & More)*)
- **Sources:** 5 of 244 (11 items)
- **Dated:** 2026-11-04
- **Grain of salt:** Standard classification practice, well grounded. Applies to probability-scoring judges; many teams use plain pass/fail LLM outputs without thresholds.

### HH-24. Strongest judge first, then shrink

- **Rule:** Start the judge on the most capable model, then try cheaper ones and measure the loss; using the same model as the app is usually fine if it agrees with human labels.
- **Use when:** Choosing or cost-cutting the judge model.
- **Quote:** "I like to start with a larger model that has acceptable performance on a task and then try smaller models to see if they can match the larger model’s performance for less cost." (2026-10-20-decision-model-evals, *How To Use Decision Models for Evals*)
- **Quote:** "And for LLM as a judge selection, using the same model is usually fine." (kkoCM-yn2kA, *Can One Model Run Your App And Evals?*)
- **Sources:** 6 of 244 (10 items)
- **Dated:** 2026-11-04
- **Grain of salt:** Opinion plus his own small comparisons; he warns his model rankings will not transfer to other tasks.

### HH-25. A human stays in the prompt-optimization loop

- **Rule:** Do not let an agent or optimizer tune prompts alone; give it one named failure with a measure of progress, inspect disagreements by hand first, and review what it proposes.
- **Use when:** Setting up automated prompt tuning or an agent that "keeps improving" a prompt.
- **Quote:** "I recommend not just letting an agent go at it by themselves." (3rlYBCDK0K4, *AI Eval Concepts Explained in 15 Minutes*)
- **Quote:** "“Find all errors and keep improving” is too vague." (2026-09-19-what-model-or-llm-should-i-use-to-build-automated-evals-html, *Q: What model or LLM should I use to build automated evals?*)
- **Sources:** 4 of 244 (6 items)
- **Dated:** 2026-11-10
- **Grain of salt:** Opinion; his view softened from "be skeptical of optimizers" (2025) to "fine once human labels exist" (2026). See contradictions.

## Running and reporting evals


### HH-26. Show findings, not the pitch

- **Rule:** Don't sell the team on evals; review real interactions, keep a running log of errors caught and fixes made, and let the results lead.
- **Use when:** Getting buy-in for eval or AI-quality work from a team or manager.
- **Quote:** "Don’t try to sell your team on “evals”. Instead, show them what you find when you look at the data." (2025-08-16-how-do-i-make-the-case-for-investing-in-evaluations-to-my-team-html, *Q: How do I make the case for investing in evaluations to my team?*)
- **Quote:** "So essentially, you want to let the results lead the conversation on evals." (5TNzt6wuD-s, *How To Get Your Team To Invest In Evals*)
- **Sources:** 3 of 244 (9 items)
- **Dated:** 2026-10-17
- **Grain of salt:** Anecdote from consulting; matches general change-management advice. He admits you usually cannot quantify eval ROI up front.

### HH-27. Evals are development time

- **Rule:** Budget evaluation as part of building, like debugging (his projects spent 60-80% of dev time on it), and measure AI roadmaps by experiments run, not features shipped.
- **Use when:** Estimating an AI feature, defending eval time, or setting AI roadmap deadlines.
- **Quote:** "In the projects we’ve worked on, we’ve spent 60-80% of our development time on error analysis and evaluation." (2025-06-23-how-much-of-my-development-budget-should-i-allocate-to-evals-html, *Q: How much of my development budget should I allocate to evals?*)
- **Quote:** "The key metric for AI roadmaps isn’t features shipped – it’s experiments run." (2025-03-24-field-guide, *A Field Guide to Rapidly Improving AI Products*)
- **Sources:** 5 of 244 (9 items)
- **Dated:** 2026-10-17
- **Grain of salt:** Self-reported figure from his consulting projects; selection bias (clients who hire an evals consultant). Execs still need dates; pair with time-boxed experiments.

### HH-28. Passing everything means the eval is too easy

- **Rule:** Evals are not unit tests: a 100% pass rate means you are not challenging the system; harden a saturated eval, then run it less or retire it, expensive judges first, and use fresh error analysis to find new problems.
- **Use when:** An eval suite that is all green; deciding how often evals run.
- **Quote:** "If you’re passing 100% of your evals, you’re likely not challenging your system enough." (2025-06-23-how-much-of-my-development-budget-should-i-allocate-to-evals-html, *Q: How much of my development budget should I allocate to evals?*)
- **Quote:** "If everything keeps passing, this is a sign that the eval is less useful and should be run less often or retired." (2026-09-15-what-should-i-do-when-my-gold-eval-dataset-becomes-stale-html, *Q: What should I do when my “gold” eval dataset becomes stale?*)
- **Sources:** 5 of 244 (8 items)
- **Dated:** 2026-10-07
- **Grain of salt:** Opinion; reasonable. Regression suites that should always pass are a separate thing and still worth keeping.

### HH-29. One headline number, then a narrative

- **Rule:** Report a pass-all rate and drill down; avoid weighted composite scores and generic dashboards, and tell stakeholders what changed, why, and what is next.
- **Use when:** Building an eval dashboard or a weekly quality report for leadership.
- **Quote:** "In our experience, dashboards like this are usually performative and waste everyone’s time." (2026-09-19-how-do-i-combine-my-evals-into-a-single-metric-html, *Q: How do I combine my evals into a single metric?*)
- **Quote:** "Instead of a cookie-cutter dashboard, craft a narrative about what is important supported by custom data visualizations." (2026-10-25-what-does-a-good-eval-dashboard-look-like-html, *Q: What does a good eval dashboard look like for sharing with stakeholders?*)
- **Sources:** 4 of 244 (7 items)
- **Dated:** 2026-10-25
- **Grain of salt:** Opinion; "performative" dashboards is his experience, not data.

### HH-30. Evals must agree with users

- **Rule:** If evals say good while users have a bad experience, nobody trusts the evals; track long trends with product metrics and judge AI by business outcomes, not activity.
- **Use when:** Eval scores and user complaints disagree; reporting AI impact upward.
- **Quote:** "Like if your evals say it's good and the user experience is really bad, no one's going to trust your evals." (DZxaPNYi_k0, *How To Approach Your AI Evals*)
- **Quote:** "For tracking progress with metrics over longer time horizons, it’s often better to use product metrics in addition to evals." (2026-09-15-what-should-i-do-when-my-gold-eval-dataset-becomes-stale-html, *Q: What should I do when my “gold” eval dataset becomes stale?*)
- **Sources:** 4 of 244 (5 items)
- **Dated:** 2026-11-24
- **Grain of salt:** Opinion; the "money, not merged PRs" line is a provocative X post.

### HH-31. Platform teams standardize process, not metrics

- **Rule:** An internal eval platform should standardize error analysis and label validation, let each team own its metrics, and start with one team and one use case.
- **Use when:** Building a shared AI evaluation service or enablement program across teams.
- **Quote:** "Standardize these processes while letting each team develop its own metrics and, when needed, tools." (2026-09-19-what-should-an-internal-eval-platform-standardize-across-teams-html, *Q: What should an internal eval platform standardize across teams?*)
- **Quote:** "Start by serving one team and one use case well, then expand as you learn which needs are shared." (2026-09-19-what-should-an-internal-eval-platform-standardize-across-teams-html, *Q: What should an internal eval platform standardize across teams?*)
- **Sources:** 1 of 244 (3 items)
- **Dated:** 2026-09-19
- **Grain of salt:** Single 2026 FAQ answer (opinion). Directly relevant to enablement roles; untested at large-company scale in the corpus.

### HH-32. Collect traces even when it is hard

- **Rule:** Log everything you control, give users an opt-in way to report a problem with context, and for sensitive data negotiate scoped access, use authorized experts or check redaction output.
- **Use when:** Products where telemetry is off, data is sensitive, or the harness belongs to someone else.
- **Quote:** "Instead, give users a way to report a problem and choose when to share context." (2026-11-28-how-can-i-collect-traces-when-my-plugin-runs-inside-someone-elses-agen, *Q: How can I collect traces when my plugin runs inside someone else’s harness?*)
- **Quote:** "There is no replacement for looking at real interactions." (2026-09-14-how-can-i-do-error-analysis-when-production-traces-contain-sensitive-d, *Q: How can I do evals when traces contain sensitive data?*)
- **Sources:** 3 of 244 (6 items)
- **Dated:** 2026-11-28
- **Grain of salt:** Opinion and practical options; legal and compliance teams decide what is allowed, not this rule.

## Benchmarks and model choice


### HH-33. Don't decide on public benchmarks

- **Rule:** Pick models and judge products with your own private evals on your task and data; public benchmarks answer a different question.
- **Use when:** Choosing a model or vendor; someone cites a leaderboard rank.
- **Quote:** "Don't make decisions based on benchmarks." (https://x.com/HamelHusain/status/2126371481609474147, *X post, 2026-11-27*)
- **Quote:** "Product evals measure whether your pipeline works on your task with your data." (2026-03-02-evals-skills, *Evals Skills for Coding Agents*)
- **Sources:** 9 of 244 (12 items)
- **Dated:** 2026-11-27
- **Grain of salt:** Opinion, increasingly loud in late 2026. Bias: private evals are what he teaches. Leaderboards remain a fair first filter (he uses them for broad coding agents).

### HH-34. Read one failing benchmark trace before believing the score

- **Rule:** Before trusting a benchmark number, look at a few failed tasks; they often reveal broken harnesses, wrong graders or flawed tasks.
- **Use when:** Any decision or claim resting on a benchmark score.
- **Quote:** "It's important to look at least one trace before relying on an AI benchmark, because it always reveals important information." (https://x.com/HamelHusain/status/2128680354659831904, *X post, 2026-12-04*)
- **Quote:** "Look at a handful of traces from failing tests in almost any public benchmark you will be shocked." (https://x.com/HamelHusain/status/2112770876206915903, *X post, 2026-10-21*)
- **Sources:** 8 of 244 (8 items)
- **Dated:** 2026-12-04
- **Grain of salt:** Anecdote across many benchmark audits he and others posted; X posts, so short and unqualified.

### HH-35. Demand error bars and disclosed conflicts

- **Rule:** Benchmarks should report error bars and conflicts of interest; scores lose meaning once people optimize for them, and buyers rarely look behind the top number.
- **Use when:** Reading vendor marketing, analyst rankings or a composite "intelligence index".
- **Quote:** "AI benchmarks should report error bars." (https://x.com/HamelHusain/status/2128306336966602982, *X post, 2026-12-03*)
- **Quote:** "If people do infact benchmaxx on them they statistically become worthless" (https://x.com/HamelHusain/status/2120255044180435166, *X post, 2026-11-10*)
- **Sources:** 12 of 244 (13 items)
- **Dated:** 2026-12-07
- **Grain of salt:** Opinion from an ongoing X campaign (Nov-Dec 2026). Error bars are standard statistics; the rating-agency comparison is rhetoric. He competes for the same attention as benchmark makers.

### HH-36. Coding agents: public benchmarks plus a private hard set

- **Rule:** Evaluate broad coding agents more like foundation models (public benchmarks), and add a private benchmark of your organization's hard tasks with code-based tests.
- **Use when:** Picking or measuring a coding agent for a team.
- **Quote:** "In addition to public benchmarks, you can also build a private benchmark of difficult tasks from your organization." (2026-09-19-how-should-i-evaluate-a-coding-agent-html, *Q: How should I evaluate a coding agent?*)
- **Quote:** "Coding agents tend to be more closer to foundation model benchmarks in the way you might want to think about evaluating them." (1yAQxMACq0k, *How to Evaluate Coding Agents*)
- **Sources:** 2 of 244 (4 items)
- **Dated:** 2026-10-19
- **Grain of salt:** Opinion; consistent with how labs evaluate. Building tasks with working environments is expensive.

## Designing for verification


### HH-37. "Hard to eval" is a product smell

- **Rule:** If output is hard for you to verify it is hard for users too; design for easy verification before building evals.
- **Use when:** A team says their AI feature "can't really be evaluated".
- **Quote:** "More importantly, designing your product for ease of verification should come before building evals." (2026-06-29-eval-smell, *“It’s Hard to Eval” Is a Product Smell*)
- **Quote:** "It's a strong smell that your product isn't good." (0fUaogiGU7c, *How to Design a Data Agent People Can Verify*)
- **Sources:** 4 of 244 (10 items)
- **Dated:** 2026-09-22
- **Grain of salt:** Opinion, his main product-design argument of 2026. Some outputs (creative, strategic) resist verification by nature.

### HH-38. Show provenance; flag what you cannot verify

- **Rule:** Make outputs checkable with sources, intermediate calculations and links, disclose detail progressively, and mark anything without a trusted reference as unverified.
- **Use when:** Designing a report, data agent or research output that people will act on.
- **Quote:** "The fastest way to make an output checkable is to show where each part came from, with links to see more detail." (2026-06-29-eval-smell, *“It’s Hard to Eval” Is a Product Smell*)
- **Quote:** "If a step has no trusted reference to check it against, I flag it instead of presenting it as settled." (2026-06-29-eval-smell, *“It’s Hard to Eval” Is a Product Smell*)
- **Sources:** 3 of 244 (5 items)
- **Dated:** 2026-09-25
- **Grain of salt:** Opinion with demos; aligns with established human-AI interaction guidance.

### HH-39. Measurement is the durable skill

- **Rule:** As agents get more capable, verification and evals are what is left; data science and measuring noisy output matter more than ever.
- **Use when:** Career, hiring or team-skill decisions in AI work.
- **Quote:** "Verification and evals are going to be what's left as agents become more capable." (https://x.com/HamelHusain/status/2127273596116771080, *X post, 2026-11-30*)
- **Quote:** "It's like AI has made data science way more valuable than ever before because now you just have like way more data and way more noisy signals that you need to reason about and debug and think about if they're working." (yepxg8twsp4, *How to Apply Data Science Skills to AI Engineering*)
- **Sources:** 6 of 244 (10 items)
- **Dated:** 2026-11-30
- **Grain of salt:** Prediction and opinion from someone whose income is teaching measurement: the most self-serving rule here. Plausible, unproven.

## Tools and building with AI


### HH-40. Process over tools

- **Rule:** Don't start by picking an eval vendor; choose tools that fit your stack and cut friction, read the prompt of any built-in evaluator, distrust fully automated rubric-and-score features, and only use tools that put looking at data at the centre.
- **Use when:** Evaluating LangSmith, Braintrust, Arize, Raindrop or a new eval product.
- **Quote:** "A good process >>>> Tools  when it comes to evals!!!" (https://x.com/HamelHusain/status/2123825850332422230, *X post, 2026-11-20*)
- **Quote:** "Remember, if an eval tool doesn’t put looking at data at the center of your workflow, it’s not worth using." (2026-09-30-claude-auto-evals, *Claude’s new auto eval tool*)
- **Sources:** 16 of 244 (23 items)
- **Dated:** 2026-11-20
- **Grain of salt:** Opinion. He has reviewed most vendors and says he has no favourite, but his course competes with vendor "auto-eval" stories.

### HH-41. Prompts in Git, editable by experts (older view)

- **Rule:** Version prompts in Git with the code and test them against the real system, while giving domain experts a direct way to edit and iterate on them.
- **Use when:** Choosing where prompts are stored and who changes them.
- **Quote:** "My preferred approach is storing prompts in Git." (2025-08-16-how-should-i-version-and-manage-prompts-html, *Q: How should I version and manage prompts?*)
- **Quote:** "The most successful teams flip this model by giving domain experts tools to write and iterate on prompts directly." (2025-03-24-field-guide, *A Field Guide to Rapidly Improving AI Products*)
- **Sources:** 2 of 244 (5 items)
- **Dated:** 2025-08-16
- **Grain of salt:** Opinion from two 2025 posts that pull in different directions (engineers own the repo, experts own the words). No newer restatement.

### HH-42. Boring stacks win with AI (older view)

- **Rule:** AI coding works best on widely used languages and conventional layouts; tools that let people change habits slowly win adoption.
- **Use when:** Choosing a stack for AI-assisted work, or rolling an AI tool out to a team.
- **Quote:** "AI performs best on code with abundant training data for specific domains." (2026-01-18-ai-stack, *Why I Stopped Using nbdev*)
- **Quote:** "Cursor won because it felt familiar and let developers change their habits slowly, rather than demanding a new workflow on day one." (2026-01-18-ai-stack, *Why I Stopped Using nbdev*)
- **Sources:** 1 of 244 (5 items)
- **Dated:** 2026-01-18
- **Grain of salt:** Opinion from his own move away from his niche tool (nbdev), January 2026.

### HH-43. Supervise coding agents: plan, tests, skills

- **Rule:** Have the agent plan first, write tests constantly and use skills, babysit it, and start only unblocked work in parallel threads.
- **Use when:** Running vibe-coding or multi-thread agent builds.
- **Quote:** "I will say that I babysit it heavily the entire time I did it." (97hYbaVCJ74, *Does vibe coding actually work?*)
- **Quote:** "One thing I can say that really made a big difference is skills." (97hYbaVCJ74, *Does vibe coding actually work?*)
- **Sources:** 3 of 244 (14 items)
- **Dated:** 2026-09-13
- **Grain of salt:** His anecdote from a few builds; tool-specific (Codex) and dated by fast tool change.

### HH-44. Taste over slop

- **Rule:** Do the thinking yourself: taste is the moat now that building is easy; flooding people with generated slides or UI loses them, and marketing works through real relationships, not hacks.
- **Use when:** Making slides, interview work, marketing or any deliverable with AI help.
- **Quote:** "Easiest way to turn someone off in an interview is becoming a slop cannon." (6RTgIr08LMs, *How to Ace AI Eval Interview Questions (for Engineers & PMs)*)
- **Quote:** "Taste is the moat, and its easier than ever to build the wrong thing." (https://x.com/HamelHusain/status/2109371836056350802, *X post, 2026-10-11*)
- **Sources:** 6 of 244 (8 items)
- **Dated:** 2026-12-06
- **Grain of salt:** Opinion from a consulting interview video and short X posts; unqualified.

## Where they contradict themselves

- **HH-04: how many traces.** "For me, I just like to do 30." (2025-03-22, *Intro To Error Analysis: Creating Custom Data Annotation Apps (4k version)*) vs "So look at 50 to 100 traces and take notes about what issues you find." (2026-10-17, *How To Get Your Team To Invest In Evals*). Recency call: stop at saturation (2026-09-01 FAQ); 30 and 50-100 are starting points, and his team targets ~100 traces per failure mode.
- **HH-03: may an LLM review first?** "Do not use LLM." (2025-03-22, *Intro To Error Analysis: Creating Custom Data Annotation Apps (4k version)*) vs "You can and should use agents to help you, but you also need to look at some data" (2026-09-18, *X post*). Recency call: agents help once you have read ~30 traces yourself.
- **HH-06: synthetic data.** "If none of the above options are possible, synthetic data should be your last resort." (2026-09-14, *Q: How can I do evals when traces contain sensitive data?*) vs "Simulations are incredibly useful for evals when you do them well." (2026-10-10, *X post*). Partly reconcilable: well-built simulations of real request types are fine; synthetic data as a stand-in for real traces is not. He also praised Raindrop for simulated data (X post, 2026-09-17).
- **HH-25: automated prompt tuning.** "Automating prompt engineering can be tempting, but you should be skeptical of tools that promise to optimize prompts for you, especially in early stages of development." (2025-07-12, *Q: Should I stop writing prompts manually in favor of automated tools?*) vs "The advantage of a fast inexpensive classifier (like Jev) is that it can make automated prompt tuning significantly cheaper and faster." (2026-09-19, *Q: Can I use Jev for evals?*). Recency call: automated tuning is fine once human labels and a validated judge exist.
- **HH-33 vs HH-36: benchmarks or not.** "Don't make decisions based on benchmarks." (2026-11-27, *X post*) vs "If your coding agent handles a wide variety of tasks, start by using public benchmarks much as you would a foundation model." (2026-09-19, *Q: How should I evaluate a coding agent?*). Different targets (broad coding agents vs product decisions). Recency call: never decide on benchmarks alone, and read failing traces first.
- **HH-40 vs HH-07: vendors vs build your own.** "Don't go straight for the tools." (2026-10-07, *I Ranked Every AI Eval Concept From Worst to Best*) vs "I've been impressed with raindrop so far." (2026-09-17, *X post*). He praises vendors whose workflow centres on data while telling people not to start with one. Reconcile: process first, then a tool that fits it.

## Off-topic, filtered

99 of 457 items left out. Left out: X chatter with no decision attached (bot replies, praise for Simon Willison's and Lenny's newsletters, a PMF joke, a career joke, "Having code to begin with is so yesterday" read as sarcasm, Codex task renaming, a plugin-quiz UX note); Codex remote-client setup tips; OCR accessibility and OCR-model intros; host introductions to guest talks (graph databases, context rot, embeddings, Inspect, eval-tool tours) except where he states a view; and every item spoken by a guest rather than Hamel, which Whisper transcripts cannot label by speaker: voice agents (a Daily engineer), Modal sandboxes, Isaac's writing tool and OCR apps, Alexis's desk robot, Doug Turnbull on RAG (incl. the "seesaw" eval chart), fine-tuning guests, the open-models guest and a guest's data-agent study; also a one-off agent credit-card demo (anecdote, no rule). No politics or personal life in the corpus.
