# Separate editorial review prompts

Use these in an independent agent or a separate chat in Codex, Claude Code, Copilot, or another compatible client. Replace the placeholders with accessible paths or the actual text. A path to a file in another machine or an unavailable checkout is not evidence supplied to a reviewer.

Give each reviewer the manuscript version, target section and audience, author requirements, project writing guidelines, and relevant source/reference excerpts. Do not lead with “the author has fixed everything” or ask the reviewer to confirm readiness. Request at most five consequential findings; keep optional preferences separate. Do not ask the reviewer to edit files concurrently with the author.

## Structural review

```text
Review [section/version] as a systems researcher encountering this paper for
the first time. Read the actual text and supplied requirements/reference prose.
Do not rewrite it or change files.

Identify the central message and reconstruct the paragraph-level argument.
Where is a premise missing, a transition unjustified, a requirement merely
listed, or a contribution introduced without explaining the need it serves?
Does the key idea resolve the stated tension? Are methods, evidence, and
implemented scope consistent? Is secondary material displacing the main story?
Check that definitions and units retain the author's intended meaning.

Return a readiness judgment and up to five consequential findings. For each,
give a paragraph/line reference, the problem, its effect on the reader, and
the required change. Separate genuine blockers from optional preferences.
If the structure holds, say so; do not manufacture a structural rewrite.
```

## Prose, narrative, and flow review

```text
Review the actual revised [section/version] for prose and reading flow, not
just factual coverage. Read it in order without relying on the author's
explanation of what it was intended to say. Do not edit files.

Check claim-bearing topic sentences, concrete subjects, references such as
“this,” consistent terminology, definition order, parallel constructions,
redundancy, and the connections between sentences and paragraphs. Identify
abstract wording, rhetorical questions, slogans, ambiguous contrasts, or
claims of rigor that substitute for an explanation. Check whether the text
states the result's implication rather than announcing that results matter.
Preserve the necessary technical precision and the reference paper's useful
expository patterns, not its historical claims or grammatical weaknesses.

Return a verdict and up to five actionable findings with paragraph/line
references, reader impact, and a specific requested change. Distinguish
must-fix problems from stylistic preferences. Do not propose another broad
rewrite if focused revisions suffice.
```

## Final manuscript review

```text
Read the ACTUAL integrated [manuscript/version], focusing on [scope]. Do not
rely on an earlier fragment, checklist, or the author's claimed fixes. Use a
fresh context if possible. Do not edit files.

Assess the complete reader-facing argument and prose together. Check that
contribution, mechanism, evidence, numerical scope, and limitations agree.
Look for an important omitted reality boundary, a citation attributed to the
wrong subclaim, or a companion document that now describes a different draft.
Distinguish verified claims from assumptions and future uses. Treat build
results as technical evidence, not proof of editorial quality.

State whether consequential writing problems remain. Give actionable
references and necessary corrections, or say that no further substantive
revision is needed. Do not churn acceptable prose merely to produce findings.
Do not certify missing experimental evidence as resolved by better writing.
```

## Writing references

Consult project writing guidelines first. When deriving or refreshing them, read the provided reference paper and these guides if accessible; do not claim to have read inaccessible sources:

- Roy Levin and David D. Redell, [How (and How Not) to Write a Good Systems Paper](https://www.usenix.org/conferences/author-resources/how-and-how-not-write-good-systems-paper): a specific problem and contribution, justified choices, evidence, and lessons.
- Gernot Heiser, [How to Write a Good Systems Paper](https://www.sslab.ics.keio.ac.jp/apsys2015/assets/howto-systems.pdf): one message, top-down exposition, maintained reader context, clear prose, and honest evaluation.
- Lin Zhong, [Tips about writing systems papers](https://www.linzhong.org/opinions/writing.html): the point first, respect for the reader's time, substantiated claims, and consistent terminology.
