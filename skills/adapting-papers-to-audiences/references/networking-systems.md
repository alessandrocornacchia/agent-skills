# A networking-systems audience lens

## Contents

- [Calibrate the audience](#calibrate-the-audience)
- [Recognize what earns attention](#recognize-what-earns-attention)
- [Learn from editorial contrasts](#learn-from-editorial-contrasts)
- [Distinguish judgment from cosmetic compliance](#distinguish-judgment-from-cosmetic-compliance)

## Calibrate the audience

Use this lens as a starting hypothesis for CoNEXT and related networking-systems papers, then adjust it using the authors' sources and the actual contribution. Do not claim knowledge of particular reviewers or universal venue preferences.

Ground the networking emphasis in public scope rather than folklore. The [CoNEXT 2027 call for papers](https://conferences.sigcomm.org/co-next/2027/partials/cfp.html) welcomes novel experimentation, analysis, systems experience, reproducibility, and AI applications. For AI work, it explicitly asks for critical, in-depth analysis and a clear take-home message from a networking perspective. Do not infer that AI work is unwelcome or that every accepted paper needs a new protocol or algorithm. Recheck the relevant edition for submission requirements.

Assume familiarity with networking problems, not with this project's abstractions or every AI tool. Explain an unfamiliar evaluation concept through its operational role. Avoid re-teaching routine network monitoring or cataloguing agent architectures unless that knowledge is needed for the next inference.

Look for the reader's distinction between **an artifact they would use** and **knowledge they gain from the paper**. Both can contribute. A platform can be valuable research when the paper exposes a difficult construction problem, justifies consequential choices, and establishes reusable findings. Calling integration “principled” or presenting more modules does not establish those things.

Make the artifact's reuse assessable: explain what will be available, how its inputs are obtained, and what another team must do to reproduce or extend the study. Follow the venue's anonymity rules. A vague release promise does not establish reproducibility.

## Recognize what earns attention

### An operational need before a missing artifact

Make the intended user's blocked decision visible. Who needs to compare, deploy, validate, or understand what? Why do their present options fail? Explain the cost of that failure before announcing a framework. An operational workflow earns space when it makes this bottleneck concrete; move on once the reader understands the decision and why current practice cannot support it. For a measurement or theory paper, an unresolved phenomenon or scientific question may provide the right entry instead.

Distinguish motivation from background. Once the introduction establishes why the application matters, the next section should move toward what makes this research problem difficult. Repeating adoption examples or tool histories delays the first useful difference. Retain only the background that enables that difference to be understood.

### Network behavior, not networking nouns

Show how distributed state, asynchronous convergence, vendor semantics, traffic, or access constraints change the construction problem or the interpretation of a result. Do not simply append “in networking” to a generic AI-evaluation concern. Equally, do not claim exclusivity: a general problem can require a consequential, domain-specific response.

Use comparisons across fields narrowly. Existing artifacts may make one part of task construction easier in another domain; that does not make its entire evaluation problem trivial. State the particular resource or assumption available there and absent here.

### Causal fidelity before claims of realism

For an emulated experiment, distinguish realistic software, workload representativeness, the fault's causal mechanism, and what diagnostic tools can observe. A plausible symptom does not prove the injected root cause is represented faithfully. Running production router code alone does not establish production-equivalent workloads, hardware behavior, or operational access.

Give one main-text example that lets the reader connect cause → symptoms → available observations → assessed outcome. State selection criteria and scope before relying on catalog size as evidence of representativeness. Difficulty depends on the available evidence and tools, not just the number of nodes. Preserve real limitations instead of changing their wording to make them disappear.

### A choice, its alternative, and what was learned

Keep non-obvious consequences close to the design decision they justify. A borrowed synthesis or virtualization tool can be the right choice; explain why it fits, what adaptation the networking setting requires, and which limitation remains. Do not imply invention of the borrowed mechanism.

State what benefit a choice actually establishes. Distinguish making a mechanism work from making it faster, and compare against a relevant alternative on the claimed benefit. Do not call an engineering workaround a measured optimization or omit costs that change the comparison.

When the contribution is a platform, results from one application demonstrate its use but do not, by themselves, establish platform fidelity, extensibility, or efficiency. Give those claims appropriate evidence. Conversely, do not turn unit-test-like confirmations into grand empirical questions. Ask what alternatives miss, how much a choice costs, or where the method breaks.

Explain outcomes rather than merely counting actions. A distribution of tool calls can describe behavior without explaining why an investigation succeeds or fails. Use traces and network observations to support a specific explanation, and distinguish that evidence from speculation about internal reasoning.

### Calibrated confidence instead of perfection

Treat sophisticated skepticism as a request for a credible model, not as hostility to be evaded. For automated construction or labeling, explain where the intended behavior comes from and how it is independently assessed. Internal consistency alone does not establish relevance to the intended use.

For a validation method, explain the error classes it addresses, the evidence for its effectiveness, and the errors that remain outside its scope. More validation stages do not by themselves prove complete coverage. Explain lifecycle and responsibility boundaries when they affect interpretation, not merely because the implementation contains them.

Make the conditions of a result explicit. An evaluation using information unavailable at deployment answers a different question from an end-to-end deployment study. State the narrower conclusion rather than letting an appealing method name imply the stronger one.

## Learn from editorial contrasts

Treat these as **synthetic illustrations**, not excerpts, implementation claims, or results from a particular manuscript. Adapt the reasoning rather than copying the sentences.

### 1. Replace an asserted gap with a consequential decision

**Weak:** “Networks are increasingly complex. The community lacks a flexible platform for comparing routing policies.”

**Better direction:** “Before deploying a routing change, operators need to determine whether it preserves reachability during failures. Waiting for incidental production failures does not provide controlled comparisons of candidate policies. Replaying recorded outputs cannot reveal how an unseen policy changes convergence.”

**Why it helps:** Establish the decision, stakes, and missing experimental capability. The reader can now judge whether the proposed platform solves a consequential problem.

**Do not overapply:** Avoid inventing operator interviews or production practices to make this scene sound authentic. Ground the premise in supplied evidence. A measurement paper may instead begin with an unresolved scientific observation.

### 2. Replace a taxonomy with reasoning through alternatives

**Weak:** “Approaches fall into offline datasets, trace replay, simulators, and emulators. Each has limitations.”

**Better direction:** Start with the interaction that must be studied. Explain what recorded data can answer and what changes when an intervention affects subsequent observations. Introduce a live environment when the reader understands why fixed observations no longer suffice. Then explain what a live environment still leaves unresolved.

**Why it helps:** Make the next approach answer a limitation the reader has already encountered. Preserve the taxonomy in a comparison table if it is useful for lookup.

**Do not overapply:** Keep a taxonomy when classification is itself the contribution. Avoid presenting complementary methods as deficient versions of the new system.

### 3. Compress explanation by preserving the causal steps

**Weak:** Spend several paragraphs listing monitoring products, telemetry formats, and historical diagnosis systems before describing the operator's difficulty.

**Better direction:** Keep the essential sequence: an ambiguous symptom triggers many alerts; the operator selects evidence and probes; each observation changes the next action. Cite representative prior work without reproducing its inventory.

**Why it helps:** Preserve the reason interactive investigation matters while removing detail that does not advance that reason. Make the passage shorter by selection, not by packing more nouns into each sentence.

**Do not overapply:** Retain a specific tool or telemetry mechanism when its capabilities determine whether the proposed task is meaningful.

### 4. Turn an implementation tour into an empirical lesson

**Weak:** “Our traffic monitor parses flow records, aggregates time windows, stores them, and applies a correction.”

**Better direction:** Explain how aggregation can hide short bursts, which design choice addresses that error, and how a comparison measures its accuracy–overhead trade-off. Put the finding beside the choice rather than asking the reader to remember pages of processing stages.

**Why it helps:** Make familiar components support a non-obvious finding. Let the reader assess a choice rather than memorize a pipeline.

**Do not overapply:** Preserve the system overview needed to understand those choices. Do not replace empirical evidence with an anecdotal experience narrative.

### 5. Give a figure an argumentative purpose

**Weak:** Draw every deployment service, storage queue, worker, and intermediate file with equal visual weight.

**Better direction:** If the point is separation of responsibilities, show who supplies the policy, who controls execution, and who judges the outcome. If the point is a measurement trade-off, show where sampling changes the information retained. Use a separate detailed view only where the mechanism needs it.

**Why it helps:** Make visual hierarchy communicate contribution hierarchy. A beautiful implementation diagram can still explain the wrong thing.

**Do not overapply:** Keep low-level structure when it explains the new mechanism or a measured trade-off. Simplification must not hide the technical contribution.

### 6. Replace project chronology with an interpretable comparison

**Weak:** “Our earlier prototype performs worse than the new version.”

**Better direction:** Name what differs between the compared configurations and which variables are held fixed. State whether the evidence is a controlled ablation, a repair study, or a historical comparison. Explain what can be attributed to the change.

**Why it helps:** Let the reader assess a scientific contrast without knowing the project's development history.

**Do not overapply:** Do not relabel an uncontrolled before/after study as an ablation. Preserve prior-work attribution and follow anonymity rules; neutral labels must not conceal provenance or changes that affect interpretation.

## Distinguish judgment from cosmetic compliance

Resolve an objection at the level where it arises. An unclear setup may need a main-text example. An unexplained mechanism may need a rationale. Unmeasured generalization may require narrower claims or more research, not another polished paragraph. Fluent prose can still leave the central research claim unjustified.

Treat author preferences and audience requirements as related but different evidence. An author may prefer fewer architecture details while a reviewer needs a particular implementation detail to assess fidelity. Keep the detail that resolves that doubt, in the place where it is needed, rather than choosing either exhaustive disclosure or blanket simplification.

Before accepting a revision, explain the actual gain: “the reader can now distinguish the modeled cause from its symptom,” “the motivation establishes why the comparison matters,” or “the figure exposes the responsibility boundary.” If the explanation is only “more polished” or “sounds more academic,” reconsider whether the edit improves the paper.
