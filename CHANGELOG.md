# Changelog

## Unreleased

- Repository: the skill moved to `materialize/` at the root; the Claude Code marketplace files were removed. Claude Code users copy the folder into `~/.claude/skills/`. Skill files unchanged.

## 0.1.0 (2026-12-03)

First version in git: the draft as tested in Claude Science on 2026-12-02 and 2026-12-03.

Rule changes made on 2026-12-02, after materializing `006759/03_dropout_distribution`:

- `SKILL.md`: a figure may be drawn from a saved table directly or after a few lines of code in the script (a ratio, a binning). Tables derived this way are not saved. The README names the source table and what the script computes from it.
- `SKILL.md`: use the `paper` context instead of `talk` for small-multiple figures with more than about 30 panels.
- `references/seaborn.md`: for lattices with more than about 30 panels, test the layout on dummy data first, and put row names as horizontal labels on the left column.
