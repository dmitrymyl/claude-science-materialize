# claude-science-materialize

A Claude Science skill to materialize results (code, data, plots) on the CLIP CBE HPC.

The `materialize` skill turns an analysis result approved in chat into a reproducible folder on CBE.next: a percent-format script, the executed notebook, an sbatch launcher, tables, figures and a plain-language README. It checks the cluster tables against the approved chat tables. It also holds the Gerlich lab's coding and plotting conventions.

The skill is the `materialize/` folder (`SKILL.md`, `references/`, `templates/`). `CHANGELOG.md` lists rule changes by version.

## Install

- **Claude Science and claude.ai:** nothing to install once the skill is shared with the organization; it appears under Customize → Skills.
- **Claude Science, until then:** clone this repo and run `cp -r materialize ~/.claude-science/orgs/*/skills/`, then start a new chat. The skill appears as a local draft. Remove it (Customize → Skills) once the organization version is available.
- **Claude Code:** `cp -r materialize ~/.claude/skills/` (or into a project's `.claude/skills/`).

## Updating the skill

1. Edit the files in `materialize/`.
2. In a Claude Science chat, ask: "update the materialize skill from ~/software/claude-science-materialize". Test it in a new chat.
3. Ask the chat to publish it, add a `CHANGELOG.md` entry, commit, tag (`git tag v0.1.1`) and push. The registry keeps only the latest version, so the tags are the history.

If the skill was changed in a Claude Science chat, ask that chat to write the changed files back into the repo, then review them with `git diff`.
