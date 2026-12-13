# Speaker notes

One entry per slide, in presentation order. These are the `<aside>` notes
embedded in each slide file — what to emphasise, what to concede, and which
figure to lead with. They are not shown on the slide itself.


## Section — The argument these three systems make together.

**1. Predict. Price. Audit.** (`cover`)

Opening line: these are three separate, finished systems, not one project split into parts. Each runs on its own, on public data, on ordinary hardware. The reason there are three is that industrial maintenance asks three genuinely different questions, and answering only one of them leaves a decision you cannot defend.

**2. One chain, three links** (`thesis`)

The key framing point: this is deliberately three projects, not one. Real organisations buy and run these capabilities separately, and a system that only predicts failure leaves the two hardest questions — what to spend, and whether to believe the inputs — unanswered.


## Section — The problem: three different questions that each need their own answer.

**3. Every plant runs on the same uncomfortable arithmetic** (`problem-world`)

Set the scene in business terms before any technical content. The third card is the one most predictive-maintenance work ignores entirely, and it is the reason the third project exists.

**4. Three different problems, same coat** (`problem-three`)

This is the slide that justifies the whole portfolio structure. Each question needs a different discipline: signal processing, operations research, and measurement validation. Combining them into one model would hide exactly the trade-offs a decision-maker needs to see.

**5. Three measurements that prove the gap** (`problem-gap`)

This slide does the persuasive work. Each card is a real measured result from one of the three projects, chosen because it shows why that project needed to exist. The third card also previews the engineering culture point: a suspiciously perfect metric was treated as a bug until proven otherwise.


## Section — Executive summary of what was built and the principle behind it.

**6. What was built** (`exec-what`)

Read across one row at a time rather than down the columns. The important structural point is in the last column: each system ends in something a person acts on — a work order, a funded list, a verdict — not in a model score.

**7. The scale of it** (`exec-scale`)

The final figure on the second row is the one to pause on. Plenty of portfolio projects quietly report numbers from synthetic data. Here every number carries a label saying whether it came from real public data or from a synthetic test, and the synthetic ones are never presented as evidence of accuracy. Two of the 46 measured figures are marked superseded and kept rather than deleted — the earlier value stays visible beside the one that replaced it. If asked why the count is not smaller, that is the answer.

**8. Built to be checked** (`exec-principle`)

This is the slide that separates the work from a typical portfolio project. Rule 03 tends to generate the most discussion: being able to say "the honest answer was inconclusive, here is exactly why, and here is what would resolve it" is a stronger signal than another tuned accuracy score.


## Section — Project 1, step by step: predicting which machine fails and when.

**9. Asset Intelligence Platform** (`p1-intro`)

Project one is the largest of the three: eight stages from raw sensor readings through to a scheduled, approved work order. It is also the one that most resembles what people mean by "predictive maintenance" — which is exactly why projects two and three exist, to show what that phrase leaves out.

**10. The dashboard warning light, done properly** (`p1-analogy`)

Spend time on the right-hand panel. The chain from "estimate" through "explain" to "schedule" is the part that distinguishes a usable system from a model, and each link in that chain is a separate stage of the project.

**11. Machines genuinely run until they broke** (`p1-data`)

The second column is the whole reason this dataset was chosen. Without a known true answer there is no honest way to score a remaining-life prediction, which is why run-to-failure data is the precondition for this entire method.

**12. The four sets, and why difficulty matters** (`p1-data2`)

Predicting late is the expensive direction of error: it means the machine fails before the maintenance window. That the penalty grows specifically on the varied-condition sets is an honest statement of where this method gets weaker.

**13. From raw readings to a first prediction** (`p1-process-a`)

Stage 1 is the step most often skipped. Dropping the sensors that never move is not housekeeping — it removes columns that a model would otherwise fit noise to. Stage 2 is where the real thinking happens: the choice of what to measure about each sensor is the choice of what the model can possibly learn.

**14. Why the naive comparisons matter** (`p1-process-a2`)

This is the slide to use if someone asks "is 17.6 good?". The answer is only meaningful as a ratio against the baselines, and the fact that the straight-line baseline is the worst of the three is a genuine physical insight, not a quirk.

**15. From a prediction to a recommendation** (`p1-process-b`)

Stage 6 is the governance point: the human approval step is structural, not a policy note. Stage 4 is the honesty point — a more fashionable model was tried, lost, and the loss was published rather than buried.

**16. A correction worth showing** (`p1-process-b2`)

This is the single best slide for the question "how do I know your numbers are real?". The answer is that a favourable number was retracted, in writing, because it could not be reproduced — which is the opposite of what a portfolio project is tempted to do.

**17. From a recommendation to real work** (`p1-process-c`)

The panel illustrates the design principle behind both stages: the system is allowed to decline. Most failures of automated decision systems in practice come from producing a confident answer in a situation they should have escalated.

**18. The promotion gate refuses too** (`p1-process-c2`)

The second refusal is the more interesting one: the model may well have been fine, but it was blocked for arriving without a rationale. That is a deliberate choice to treat an unexplained change as a defect.

**19. Measured results** (`p1-results`)

If asked which number matters most, the answer is the 17.6 against 42 — the comparison, not the absolute. The 98.3% should be presented with its caveat: an 18-document library is small, so this measures that the search mechanism works, not that it would hold at enterprise scale.

**20. The limits, stated plainly** (`p1-honest`)

The right-hand column is the hand-off to project three. The decision records this system produces carry a field marked "unaudited", which is deliberately never filled in here — the platform is honest about what it does not know rather than assuming trustworthy inputs.


## Section — Project 2, step by step: pricing the maintenance decision under a fixed budget.

**21. Asset Economics Engine** (`p2-intro`)

Project two is where a risk score becomes a decision. The central idea is that "which machine is riskiest" and "where does the next pound do the most good" are different questions with different answers, and only the second one is actionable when money is finite.

**22. The budget meeting** (`p2-analogy`)

The "what most teams do" panel is deliberately sympathetic — risk ranking is reasonable, just incomplete. The failure is that it cannot express a trade-off between a cheap likely failure and an expensive unlikely one.

**23. The cost of being wrong** (`p2-analogy2`)

Point out that over-acting costs more on average here than under-acting. That is counter-intuitive and it is a direct consequence of pricing the full planned repair of the matched component — a good illustration of why one number alone always flatters.

**24. A real wind fleet, faults labelled** (`p2-data`)

The 45 is the most important fact in this project. Almost every honest limitation downstream traces back to it. Naming the constraint up front is more credible than discovering it in the results section.

**25. From sensor history to money** (`p2-process-a`)

Stage 2 is the unglamorous half of the project and the half that makes it real: 45 fault records read individually and matched by hand to a component and a cost band. There is no shortcut to that step.

**26. A trap caught before it reached the results** (`p2-process-a2`)

This is a textbook confound, and catching it is what separates a result you can defend from one that collapses under the first question. A good answer to "tell me about a time you caught your own mistake".

**27. From a single estimate to a budget** (`p2-process-b`)

Stage 3 is the difference between a plan and a plan with error bars. Stage 4 matters because a ranked list cannot express "two cheap repairs beat one expensive one" — only a solver that sees the whole budget at once can.

**28. The finding that forced a design change** (`p2-process-b2`)

This is the strongest economic insight in the portfolio: preventive maintenance is not justified by materials cost. It is justified almost entirely by the premium attached to doing the same work unplanned.

**29. Explain every decision in plain words** (`p2-process-c`)

Both of these bugs were invisible until a real model replaced the stand-in, and both would have silently degraded output rather than crashing — a concrete argument for testing against the real dependency.

**30. Two more the stand-in never caught** (`p2-process-c2`)

This is the strongest practical-engineering story in the deck. The point is not that four bugs existed — it is that a stand-in dependency hid all four, and only real output revealed them.

**31. Measured results** (`p2-results`)

Row four is the counter-intuitive one worth pausing on: over-investment costs more on average than under-investment here, because the budget anchor is the full planned repair cost of the matched component. It is a good illustration of why both directions must be reported.

**32. The finding is "we cannot tell yet"** (`p2-honest`)

This slide is the centrepiece of the integrity argument. The temptation in a portfolio is to present only projects that "worked". Presenting a null result accurately, explaining what would be needed to resolve it, and showing that the surrounding system is still valuable demonstrates judgement that a positive result cannot.


## Section — Project 3, step by step: auditing whether the sensors can be trusted at all.

**33. Sensor Integrity Engine** (`p3-intro`)

Project three is the narrowest and arguably the most original of the three. Predictive maintenance work overwhelmingly assumes the sensor is telling the truth; this system treats that assumption as a measurable claim and tests it.

**34. Broken thermometer, or sick patient?** (`p3-analogy`)

The right-hand panel contains the core method in one sentence. It is simple enough to explain to anyone and it works, which is the ideal combination for this kind of system.

**35. A chemical plant simulation** (`p3-data`)

Checking the second dataset rather than assuming is the kind of verification that prevents a false claim later. Both checks were done by reading the source documentation, not by inferring from the data.

**36. What that forced** (`p3-data2`)

The methodological honesty here is the point: rather than claim detection performance on "real sensor faults", the project states clearly that it injects its own faults and therefore measures against its own fault model.

**37. Check each sensor, then ask who is at fault** (`p3-process-a`)

Stage 2 is the core method and it is countable rather than statistical, which is why it is easy to explain and hard to argue with. The next slide covers the two detectors that did not survive real data.

**38. Two failures found by running it for real** (`p3-process-a2`)

The second box is the better story: the first version of the central method was simply wrong, it was detected before anything was built on top of it, and the replacement carries an explicit, named cost rather than a silent one.

**39. Measure how far a bad reading travels** (`p3-process-b`)

Stage 3 is the conceptual heart of the project: rather than arguing that sensor faults matter, it builds a decision-maker, corrupts its inputs, and measures the damage.

**40. Two measurement mistakes** (`p3-process-b2`)

The first mistake is the classic imbalanced-data trap. The second is subtler and more interesting: the test was too strict, so it was under-reporting a real effect — an error in the honest direction, corrected anyway.

**41. Measured results** (`p3-results`)

Rows four and five are the original contribution. The asymmetry is not obvious in advance and has a clean physical explanation, which makes it both a real finding and an easy one to defend under questioning.

**42. The dangerous sensor fault is the quiet one** (`p3-finding`)

This is the single most transferable finding in the portfolio. It applies anywhere a decision is automated on sensor input, and it inverts the intuition that noisy data is the problem. Quiet, plausible, unchanging data is the problem.


## Section — How the three systems connect without depending on each other.

**43. One decision, passed down a chain** (`together-chain`)

Read left to right. Each panel names what it hands the next one; the two handover files are the only connection between the three systems. The ordering question — why audit last — gets its own slide next.

**44. Why the audit is last, not first** (`together-chain2`)

This question comes up often, so it has its own slide. The answer is worth stating crisply: sensor trustworthiness is not a property of a sensor, it is a property of what the sensor changes.

**45. Connected by two files, not by code** (`together-contract`)

The zero-coupling rule is not an aesthetic preference. It is what makes each repository independently reviewable, and it is enforced mechanically rather than by discipline.

**46. What actually crosses the boundary** (`together-contract2`)

The "unaudited" field is the single most elegant detail in the architecture. Rather than silently assuming good inputs, the first system records in every decision it emits that the trustworthiness of its inputs is unknown to it.


## Section — The findings that transfer, and where to apply each one.

**47. Six findings that transfer** (`findings-top`)

If only one row can be discussed, choose the first or the second. Finding 1 changes how a maintenance business case is built; finding 2 changes what a monitoring system should alarm on.

**48. Matching the method to the situation** (`findings-apply`)

This is the practical "how would I use this at your company" slide. The right-hand column is as important as the middle one: naming the precondition for each method is what makes the recommendation trustworthy rather than a sales pitch.


## Section — Two worked examples using real measured results.

**49. One gearbox, through all three systems** (`example-turbine`)

Step 4 is the moment the whole portfolio earns its keep: the same machine is correctly not funded under one defensible view of risk and funded under another, and the system makes that disagreement explicit rather than hiding it behind a single recommendation.

**50. The failure nobody sees** (`example-sensor`)

Note that the fault was not loud, not out of range, and not implausible — it was simply unchanging, which no conventional threshold alarm is designed to notice. That is the whole argument for the third project.

**51. A different question, and a countable answer** (`example-sensor2`)

The counts are the measurement; the narrative is the illustration. Be explicit about that distinction if asked — the separation between 1 and 3–4 is what was actually tested, on real plant channels, twenty-five times.


## Section — The same pattern applied outside industry, worked through in healthcare.

**52. None of this is really about machines** (`alt-pattern`)

This slide is the bridge to the transferability argument. The three ingredients are a quick test any listener can apply to their own work — if all three are present, the whole approach carries over.

**53. Three questions, five other fields** (`alt-table`)

Point out that the last column repeats the portfolio's central finding in five different industries: the dangerous failure is never the loud one. In each case a value that looks normal is more harmful than a value that looks wrong.

**54. Which patient needs attention tonight** (`alt-worked-1`)

Be explicit that this is a structural mapping, not a claim of clinical performance. The footer caveat matters — overclaiming in a healthcare example would undermine the integrity argument the rest of the deck is built on.

**55. Pricing it, auditing the monitor** (`alt-worked-2`)

Close this example on the last sentence of the right-hand panel. It is the clearest possible statement of why the third project exists, in a setting everyone in the room understands immediately.

**56. What these three projects demonstrate** (`close`)

Close on the right-hand panel. In interviews, the willingness to retract a favourable result is usually the most memorable thing in the whole deck — it is rare, it is checkable, and it is exactly what people want in someone making decisions from data.

