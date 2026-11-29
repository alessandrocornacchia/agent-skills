---
name: adapting-papers-to-audiences
description: Develops audience-aware editorial judgment for research papers by comparing author revisions, reviewer objections, research discussions, and the actual manuscript. Use when choosing a paper's framing, emphasis, structure, explanatory depth, or storytelling; learning an author's writing taste; targeting CoNEXT or another research community; or repairing technically accurate prose that reads like an implementation inventory. Not a copyediting checklist or a substitute for missing research evidence.
---

# Adapting papers to audiences

Make the reader see why the work matters, what is difficult, and what has been learned. Treat taste as judgment about **what deserves attention, when, and why**, not as a preferred vocabulary or a fixed section template. Write for an intelligent researcher who does not share the authors' project history.

Use this skill to decide the argument and its presentation. Use [revising-systems-papers](https://github.com/alessandrocornacchia/agent-skills/tree/main/skills/revising-systems-papers) for the complementary revision and independent-review workflow. Do not require that companion skill to be installed.

## Learn the audience from decisions, not labels

Read the actual manuscript, relevant before/after revisions, author explanations, discussions, and earlier submission reviews when supplied. Check which version each comment concerns. Separate active prose from abandoned drafts, margin notes, and proposed outlines. Read meeting passages in context: a speaker may explore an attractive interpretation and reject it later. Treat poor transcription and lost comment anchors as uncertain evidence, not as precise quotations or manuscript locations.

Form a short, provisional reader model:

- What does this reader already understand, and what unfamiliar concept needs a bridge?
- What practical or scientific decision makes the problem worth their attention?
- What will they find unsurprising, implausible, underspecified, or insufficiently evidenced?
- What would they need to learn to regard the paper as a contribution rather than a useful implementation?

Distinguish explicit author preferences, observed reviewer objections, published venue requirements, and your own inferences. Look for convergence without erasing disagreement. A positive review can explain what to preserve; a negative review is not an instruction to adopt every suggested solution. Infer the concern behind a suggestion before deciding how to address it. Do not present a few historical reviews as the taste of an entire program committee.

For CoNEXT and networking-systems readers, consult [the networking audience lens and editorial contrasts](references/networking-systems.md). For another audience, derive a new lens from its sources rather than transplanting this one.

## Compare the change in the reader's understanding

Compare a weak passage with a better human revision at the level of reasoning. Explain the gain without relying on adjectives such as “punchier,” “clearer,” or “more human.” Identify the reader's likely interpretation before the change and the premise, consequence, contrast, or example that changes it afterward.

For example, replacing “the community lacks a platform” with a concrete account of who cannot make which decision establishes demand rather than merely asserting an empty niche. Replacing a tour of components with a design choice, its alternative, and its observed consequence makes the reader learn something rather than memorize the implementation.

Keep a compact private learning record when the task calls for extracting lessons:

> **Observed contrast → reader effect → editorial principle → when it applies → when not to apply it.** Attach source locations and confidence outside publishable prose.

Separate improvements in exposition from new experiments, changed research scope, or newly available evidence. Do not attribute the latter to better wording. Learn the useful editorial move without canonizing every sentence of the newer draft: human revisions may still contain placeholders, overclaims, or awkward prose.

Check what the revision lost as well as what it gained. Track qualifications, evidence, and examples that were removed or moved; restore their role when the argument still depends on them.

## Choose the paper's promise before polishing it

State the one change in understanding the reader should retain. Identify the principal contribution and the supporting roles of the artifact, methodology, and empirical findings. Preserve the actual research contribution; do not rebrand a benchmark as a new agent, or a useful integration as a novel algorithm, because that sounds easier to sell.

Start from a consequential operational problem or unresolved scientific question in the reader's world, not a market forecast, trend, feature list, or claim that nobody has built the exact artifact. Explain why the obvious approach is insufficient. Move from the motivating situation to the research problem once the reader can identify the blocked decision and its consequence. Introduce enough of the solution and evidence to make the promise credible, without turning the introduction into the design section.

Use related work to illuminate that reasoning. Compare the capability needed with the capability an alternative provides; do not march through categories merely to accumulate missing features. A cross-domain analogy earns its place by exposing a specific useful difference, not by claiming the other field is easy or the problem is unique to yours.

## Spend detail where it changes a judgment

Choose explanatory depth by asking: **What would the reader misunderstand or reasonably doubt without this detail?** Keep the mechanism, example, or limitation that answers that question. Defer implementation names, internal stages, storage formats, and component wiring that do not. Do not confuse brevity with deleting the rationale or the experimental setup needed to interpret a result.

Give each section a distinct job. Keep routine architecture short when the research value lies in construction choices and experience. When a long design tour separates choices from their evidence, consider presenting each methodological choice beside the comparison, finding, and limitation that makes it interesting. Use that arrangement only when it strengthens this paper's argument; do not impose a new section on every systems paper. Avoid describing the same mechanism in design, evaluation, and discussion.

Distinguish purposeful reinforcement from repetition. An early preview may invite the reader to care; a later passage must explain or substantiate it. Do not bury a load-bearing idea solely in a table or appendix. Make figures show the distinction the argument depends on—responsibility, lifecycle, state change, or comparative outcome—not every box in the codebase. Keep text, visual emphasis, and contribution emphasis aligned.

## Use skepticism to improve the explanation

Anticipate the strongest reasonable objection at the point where the reader encounters the claim. Explain why the choice is appropriate, what it covers, where it can fail, and what the evidence actually establishes. Prefer a bounded, supported account to both an absolute guarantee and a defensive list of every possible caveat.

Do not promote an internal mechanism merely because it has an impressive name. Ask what practical difference it made and what would be lost without it. A useful supporting check may deserve one sentence, not a contribution or a large diagram. Conversely, do not hide a consequential construction technique in a subordinate clause.

Keep requirements, implementation behavior, and empirical success separate. A check running is not evidence of complete coverage. Several imperfect checks do not collectively prove the absence of all defects. Preserve residual uncertainty and the human role. When a concern exposes a real evidence gap, narrow the claim or identify the missing study rather than writing around it.

## Test the editorial choice on a cold reader

Read the actual revised text from the intended reader's perspective. Ask what they now understand that they did not already know, what makes it credible, and why they should continue. Preserve a coherent human voice; do not replace natural exposition with a repeated problem–solution formula, slogan headings, forced rhetorical questions, or a catalogue of “lessons.” Use the companion revision skill when separate structural and final-manuscript reviews are needed.

For strategy or taste-extraction requests, deliver the inferred audience model, a few source-grounded contrasts, and the most consequential decisions about framing, order, and detail. Do not deliver an exhaustive defect inventory unless requested. For a rewrite, apply those decisions within the authorized scope and explain their effect, not every sentence edit.

Keep confidential discussions, review text, identities, manuscript extracts, and unpublished results out of reusable public skills. Use clearly labeled synthetic examples when teaching the pattern publicly. Respect the author's provider and reviewer choices. Do not modify a live document, resolve its comments, or publish changes without authorization. Consult current venue policies before submission; do not treat this editorial guidance as submission-policy authority.
