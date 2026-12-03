---
name: materialize
description: "Turn analysis results approved in chat into a reproducible folder on the CBE.next cluster (Gerlich lab): percent-format script, executed notebook, sbatch, tables, figures and a plain-language README, checked against the approved tables. Use when the user asks to materialize, freeze or write up a settled result as code on the cluster. Also holds the lab's coding and plotting conventions."
---

# Materialize

Exploration in chat is fast and provisional. Materialize only results the user approved: a figure, a table or a decision that will be reused. One folder per settled question.

## Before you start
- The user names the experiment folder: `/groups/gerlich/experiments/Experiments_<range>/<ID>/`. Only humans create experiment IDs; never create one.
- Write only inside that experiment folder. Treat every other experiment folder as read-only.
- Within one experiment, follow the layout already there. Folder layouts differ between users.
- If SSH to cbe.next fails (`Connection closed by UNKNOWN port 65535`), ask the user to run `step ssh login vbc-cbe`. Do not retry: repeated failures trigger a jump-host block.

## Folder layout
```
<ID>/NN_name[_vX]/
    A_name.py        script, the source of truth
    A_name.ipynb     executed notebook, built from the script
    A_name.sbatch
    README.md
    output/A_*       tables and figures
    logs/
```
- NN is the next free number in the experiment. A revision takes the next free number plus `_vX`: `01_name` becomes `02_name_v2`.
- Scripts inside a folder are named with one capital letter: `A_name.py`, then `B_name.py`, up to `Z`. Every output file starts with its script's letter. A folder that needs more than 26 scripts becomes a new `_vX` folder.
- A new view of the same results is a new lettered script in the same folder. A larger extension is a new `_vX` folder.
- Outputs are never overwritten. No chmod or read-only freezing.

## Procedure
1. The user approves tables and figures in chat. Keep the approved tables as the reference.
2. Point the script to canonical input paths on the cluster. Confirm the cluster files equal the chat copies (sha256) before writing code.
3. Write the script from `templates/script.py`, following `references/style.md`. Keep table values identical to the approved version; rename only in plot labels.
4. Smoke-test in the sandbox on a temporary copy with the input path swapped (`references/cluster.md`). Never put a path override into the real script.
5. Stop for review: save the script and sbatch as artifacts and send the user the links with a three-line summary: what the script reads, what it writes, and anything it deletes, overwrites or downloads. Wait for the user's go before running. The user checks for obvious mistakes, security and data integrity.
6. Write the folder on the cluster, run `cd <folder> && sbatch A_name.sbatch`, and poll `sacct` (`references/cluster.md`). Size the sbatch resources to the script, and use the user's conda env or the lab container (`templates/run.sbatch`).
7. Compare every table with `pandas.testing.assert_frame_equal(new, approved, rtol=1e-12)`. Do not compare figures visually; the user glances at the notebook. Report any mismatch; never change code quietly to make a check pass.
8. Write the README from `templates/README.md`.
9. Report to the user: folder path, job id, check results, and any deviation from the approved analysis.

## Script rules
- Percent-format `.py` (`# %%` cells), executed with jupytext. Fixes go into the `.py` only.
- Cell order: title markdown, imports with `print_environment`, `sns.set_context('talk')`, settings, then one section per step. Use `'paper'` instead of `'talk'` for small-multiple figures with more than about 30 panels.
- A section is a markdown cell, then a cell with the step's functions, then the processing cell. Functions sit in their own cell just before first use.
- Every function has at least a one-sentence docstring.
- Constants and key parameters are UPPER_CASE, set once in the settings cell.
- No input hashes, no separate environment files: `print_environment` records Python, the container image, key packages and the git commit of editable installs.
- Small tables are `.tsv` (tab-separated); big tables are parquet.
- Every figure is drawn from a table saved in `output/`, either directly or after a few lines of code in the script (a ratio, a binning). Do not save tables that the script derives this way. The README says which table each figure is drawn from and what the script computes from it.
- Figures are PNG at 300 dpi, saved with `metadata={'Source': '<ID>/<NN_name>/<A_name>.py'}`. Draw no IDs on the figure.
- Do not set `matplotlib.use('Agg')` or `MPLBACKEND` in the script: the notebook then has no figures.
- Import functions from installed packages instead of copying them into the script.
- Coding and plotting conventions: `references/style.md`. Read it before writing any script.

## Writing (README and markdown cells)
- Write in the first person, short and informal, as in the user's notebooks ("I compare ...").
- One idea per sentence; aim for under 20 words.
- Plain word first, then the term in brackets the first time: "overall size (radius of gyration, Rg)".
- Define each project word once. No symbols, LaTeX or shorthand in prose.
- The Question reads like a question a labmate would ask, not a methods sentence.
- Use the names that appear in the data: genes, conditions, replicates.
- A markdown cell is a heading plus 1 to 3 sentences on what the next cells do and why.
- Results go into a Summary section. A short optional observation under a plot is fine.
- Each list item is one line. Never hard-wrap a list item.

## Files in this skill
- `templates/script.py`, `templates/run.sbatch`, `templates/README.md`: starting points for every folder.
- `references/style.md`: coding and plotting conventions.
- `references/seaborn.md`: seaborn patterns and pitfalls. Read when plotting.
- `references/packages.md`: preferred packages for genomics, machine learning, imaging and interactive views.
- `references/cluster.md`: sbatch, sacct polling, smoke test and cbe.next notes.
