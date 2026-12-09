# Research writing skills

Reusable agent instructions for writing and revising research papers:

- [adapting-papers-to-audiences](skills/adapting-papers-to-audiences/SKILL.md) develops editorial judgment about framing, emphasis, structure, and explanatory depth from author revisions and reviewer objections. It includes a CoNEXT and networking-systems audience lens.
- [revising-systems-papers](skills/revising-systems-papers/SKILL.md) combines source-grounded argument construction with separate reviews of structure, prose and flow, and the final manuscript.
- [arxiv-submission](skills/arxiv-submission/SKILL.md) packages LaTeX source for arXiv and guides the submission. Its script keeps exactly the files TeX reads, strips comments and inline-note macros, freezes `minted` with a vendored `minted.sty` so arXiv needs no shell escape, and test-builds the bundle as arXiv would. Adapted from [Kalaris Labs](https://github.com/KalarisLabs/research-agent-skills) (MIT).

## Install

On the machine where you run Codex or Claude Code, with Node.js and `npx` available:

```bash
npx skills add alessandrocornacchia/agent-skills \
  --skill revising-systems-papers \
  -a codex -a claude-code -g -y
```

This installs the skill for both agents at user scope, so it can be used across projects. To install for only one agent, omit the other `-a` option. Omit `-g` to install in the current project instead.

The audience-judgment skill is currently on a separate feature branch. Install that draft with:

```bash
npx skills add 'alessandrocornacchia/agent-skills#feat/conext-writing-lessons' \
  --skill adapting-papers-to-audiences \
  -a codex -a claude-code -g -y
```

Keep the source argument quoted so the complete branch name is passed to the installer. The two skills can be used separately or together.

## Use

For framing and editorial judgment, supply the current draft, before/after author revisions, research discussions, and prior reviews when available. Ask:

```text
Use adapting-papers-to-audiences to assess this paper for CoNEXT readers.
Infer what the author revisions and reviewer objections teach about emphasis
and explanation. Show the most consequential contrasts and recommend what to
foreground, explain, shorten, or defer. Distinguish evidence gaps from writing
problems. Do not change the manuscript or publish private source material.
```

For manuscript revision, open a paper repository in your agent and ask:

```text
Use revising-systems-papers to revise the Introduction in main.tex.
Read the project writing guidelines and the reference paper I provide.
Preserve the intended contribution and definitions. Review structure first,
then prose and flow, and finally the actual integrated manuscript.
Verify central claims and citations. Do not invent missing results.
Do not commit, push, or update Overleaf.
```

Supply the reference paper, author feedback, relevant sources, editing scope, and any length constraint. The skill asks the agent to infer what it can from this material rather than repeatedly requesting information already supplied.

The revision skill contains [the workflow](skills/revising-systems-papers/SKILL.md) and [three reviewer prompts](skills/revising-systems-papers/references/review-prompts.md). Independent review requires separate contexts: if the agent cannot launch reviewers, use the supplied prompts in separate chats and return their findings. Same-context self-review is not an independent review.

The skill contains instructions and prompts, not an autonomous review service. Compilation and citation resolution do not establish writing quality or replace missing experimental evidence.
