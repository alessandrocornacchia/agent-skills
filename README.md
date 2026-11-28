# Research writing skills

Reusable agent instructions for revising systems-research papers. The `revising-systems-papers` skill combines source-grounded argument construction with separate reviews of structure, prose and flow, and the final manuscript.

## Install

On the machine where you run Codex or Claude Code, with Node.js and `npx` available:

```bash
npx skills add alessandrocornacchia/agent-skills \
  --skill revising-systems-papers \
  -a codex -a claude-code -g -y
```

This installs the skill for both agents at user scope, so it can be used across projects. To install for only one agent, omit the other `-a` option. Omit `-g` to install in the current project instead.

## Use

Open a paper repository in your agent and ask:

```text
Use revising-systems-papers to revise the Introduction in main.tex.
Read the project writing guidelines and the reference paper I provide.
Preserve the intended contribution and definitions. Review structure first,
then prose and flow, and finally the actual integrated manuscript.
Verify central claims and citations. Do not invent missing results.
Do not commit, push, or update Overleaf.
```

Supply the reference paper, author feedback, relevant sources, editing scope, and any length constraint. The skill asks the agent to infer what it can from this material rather than repeatedly requesting information already supplied.

The package contains [the workflow](skills/revising-systems-papers/SKILL.md) and [three reviewer prompts](skills/revising-systems-papers/references/review-prompts.md). Independent review requires separate contexts: if the agent cannot launch reviewers, use the supplied prompts in separate chats and return their findings. Same-context self-review is not an independent review.

The skill contains instructions and prompts, not an autonomous review service. Compilation and citation resolution do not establish writing quality or replace missing experimental evidence.
