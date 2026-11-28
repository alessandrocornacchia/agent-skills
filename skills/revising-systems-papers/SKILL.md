---
name: revising-systems-papers
description: Revises systems-research papers through source-grounded argument construction, separate structural and prose reviews, claim verification, and final-manuscript checks. Use for introductions, paper rewrites, reviewer-driven revisions, or drafts whose facts are present but narrative and flow fail. Do not use for copyediting alone or to invent missing experimental evidence.
---

# Revising systems papers

Produce a coherent research argument, not an academic-sounding inventory. Keep factual verification, editorial judgment, and compilation as separate checks.

## Establish the task

1. Read repository instructions, the requested section, enough of the surrounding paper to understand its contribution and evidence, and existing writing guidelines. Respect the authorized editing scope and publication boundary.
2. Identify the audience, intended contribution, author corrections, reference paper, source material, and length constraint. Infer these from supplied material; ask only when a missing answer would materially change the argument.
3. Read the active prose of the reference paper, not just its abstract, comments, or reviews. Extract useful patterns of exposition without copying historical counts, priority claims, or stylistic defects. Create or update project writing guidelines only if needed; do not duplicate an adequate existing guide.
4. Use the user's chosen agent and model for drafting and review. Respect any explicit delegation restrictions; do not silently switch providers. Technical helpers may retrieve evidence or compile the exact authored text without changing it.

## 1. Recover the argument and evidence

Write a short working note outside submission text:

- State the central message in one sentence.
- Map the reader's reasoning: concrete problem → why existing resources or approaches are insufficient → requirements and their tension → key idea → mechanism → evidence and contribution. Adapt this sequence to the paper; do not invent an artifact-scarcity story where none exists.
- Give each proposed paragraph a purpose and identify the premise it supplies to the next. Repair missing inferences before polishing sentences.
- Record important claims, their primary sources or manuscript locations, and their limits. Distinguish demonstrated results, design rationale, and potential future uses. Mark unknowns rather than filling them in.

Preserve the author's definitions. For example, a count of distinct task instances is not execution speed, trial repetitions, or a fault-type count. Establish what scale means in the paper rather than assuming that these metrics are interchangeable.

## 2. Draft, then review structure

Draft the complete requested section. State paragraph points early; use concrete actors, conventional terms, and explicit causal connections. Explain the key idea before component names. Derive requirements and trade-offs rather than merely listing them. Keep related work and defect examples only where they advance this argument.

Obtain a separate-context structural review using [the review prompts](references/review-prompts.md). Give the reviewer the actual text, author requirements, relevant reference prose, and evidence—not the author's self-assessment or a desired verdict. Revise substantive problems and record their disposition briefly outside submission text.

## 3. Review prose and reading flow separately

After structural revision, request the prose review from the same reference file. Check topic sentences, subject continuity, antecedents, ordering of definitions, repeated premises, ambiguous contrasts, and whether each paragraph advances the argument.

Replace rhetorical questions, slogans, decorative adjectives, and meta-statements about what results “show” with the actual need, mechanism, or supported conclusion. Preserve necessary technical detail; do not simplify it into vague prose. Do not restart structural work for a reviewer's optional stylistic preference.

## 4. Verify the claims in the revised text

Read primary sources for central citations, terminology, and numerical assertions. Check each cited subclaim, not merely whether a citation resolves. A fine-tuning result does not establish an RL result; offline rewards do not establish environment interaction. Give different claims separate citations when necessary.

Check denominators, populations, experiment boundaries, scope of implementation, and definitions of metrics. Do not multiply incompatible catalog dimensions into a task count, infer causation from an observed failure, or turn a proposed use into an evaluated capability. Keep important limits explicit, such as emulation versus physical hardware.

Remove or narrow unsupported claims. If doing so breaks the central contribution, report the evidence gap instead of disguising it with confident prose.

## 5. Review and validate the actual final manuscript

Integrate the authored section without rewriting unrelated text. Obtain a fresh-context final review of the actual integrated manuscript, not an outline or a superseded fragment. Use the final-review prompt in the reference file.

Compile when the environment permits, check citations and cross-references, and inspect the rendered affected pages. Do not equate compilation with good writing. Tie reviews and build results to the exact file version. After a correction, rerun the affected checks; do not describe a build of an older draft as validation of the final text.

## Review discipline and delivery

- Use independent contexts when available. If the agent client cannot launch reviewers, supply the prompts for separate chats and incorporate their returned findings. Label same-context review as self-review; do not simulate an independent reviewer or claim a review occurred without its result.
- Allow up to two revision/review cycles per phase. Stop earlier when consequential issues are resolved; do not manufacture objections or churn accepted prose. Report unresolved blockers after the limit rather than silently approving them.
- Keep reviewer findings, source extracts, and working notes outside anonymous submission artifacts. Do not copy private transcripts into a distributable skill.
- Deliver the revised text, a short account of meaningful changes, checks actually completed, and remaining evidence gaps. State whether changes are local or published. Commit, push, or update live Overleaf only within explicit task authorization.
