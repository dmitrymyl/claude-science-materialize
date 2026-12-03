# claude-science-materialize

A Claude Science skill to materialize results (code, data, plots) on the CLIP CBE HPC.

The `materialize` skill turns an analysis result approved in chat into a reproducible folder on CBE.next: a percent-format script, the executed notebook, an sbatch launcher, tables, figures and a plain-language README. It checks the cluster tables against the approved chat tables. It also holds the Gerlich lab's coding and plotting conventions.

## Layout

- `plugins/materialize/skills/materialize/` is the skill itself (`SKILL.md`, `references/`, `templates/`).
- `.claude-plugin/marketplace.json` and `plugins/materialize/.claude-plugin/plugin.json` make the repo a Claude Code plugin marketplace.
- `CHANGELOG.md` lists rule changes by version.

## Install

**Claude Science.** Copy the skill folder into the app's skill store, then start a new chat:

```bash
rsync -a plugins/materialize/skills/materialize/ ~/.claude-science/orgs/<org-id>/skills/materialize/
```

The skill then appears as a draft. Publishing it (Customize → Skills, or `host.skills.publish('materialize', overwrite=True)`) shares it with the organization.

**Claude Code.** In a Claude Code session:

```
/plugin marketplace add dmitrymyl/claude-science-materialize
/plugin install materialize@claude-science-materialize
```

## Workflow for changes

1. Edit the files in this repo, not in the app's skill store.
2. Copy the skill folder into the app's skill store (command above) and test it in a new chat.
3. Add an entry to `CHANGELOG.md`, bump `version` in both manifests, commit and push.
4. Publish from the app and tag the commit (`git tag v0.1.0`), because the organization registry keeps only the latest version.

If the skill was edited in the app during a chat, copy it back into the repo before the next edit here.
