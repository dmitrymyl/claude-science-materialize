# Coding and plotting conventions

## Principle
Choose the simplest, most readable solution. Before writing a helper, check whether the library already does it (seaborn `estimator`/`errorbar`, pandas `groupby().agg`, `melt`). When two solutions give the same result, take the one with fewer custom functions and fewer lines.

## Code
- Import order: `pandas as pd`, `numpy as np`, `matplotlib.pyplot as plt`, `seaborn as sns`; then domain libraries; then the standard library, `from pathlib import Path` and `from tqdm.auto import tqdm`.
- Paths with `pathlib.Path`, never `os.path`.
- Readable snake_case names, no one-letter variables. Suffixes: `_df` for tables, `_melt` for long tables made by `melt`, `_holder` for lists that collect pieces, `_palette` for color dicts.
- UPPER_CASE for constants and key parameters set in the script; lowercase for everything else.
- Single quotes and f-strings; no `%` formatting or `.format()`.
- Multi-line calls: one keyword argument per line, aligned under the opening bracket. Use `dict(a=..., b=...)` for keyword dicts.
- pandas: filter with `.query()` strings, then `groupby`, `assign`, `melt`. New columns as `df['x'] = ...`. No `inplace=True`, no `.pipe`. Prefer short steps over long chains.
- Loading many files: loop over `DIR.glob(...)`, append each table to a list, then `pd.concat(..., ignore_index=True)`.
- Keep plotted data in tidy (long) tables.
- Heavy loops get a `tqdm` progress bar so a person can follow a rerun. Parallel work uses `process_map` with `functools.partial`, or `concurrent.futures`.
- Add `%%time` only to processing cells expected to take more than 30 s, never to data loading.
- Comments only for sections and non-obvious steps.

## Plotting
- Data that fits a long table: seaborn figure-level plots (`relplot`, `catplot`, `displot`) with `row`, `col` and `hue`, an explicit `palette` dict and `hue_order`.
- Summaries seaborn can compute from the rows (mean, median, min-max, quantiles): let seaborn compute them, and always set `estimator` and `errorbar` explicitly. Use `estimator=None, errorbar=None` when each point is one row.
- Summaries seaborn cannot compute from the rows (e.g. box plots from precomputed quantiles): `sns.FacetGrid` plus `map_dataframe` with a small drawing function.
- Data that is not a long table (e.g. ChIP-seq average profiles, contact maps): `fig, axes = plt.subplots(...)`, then `plt.sca(axes[i, j])` and `plt.plot`, `plt.xlabel`, `plt.title`.
- `margin_titles=True` for readability.
- Axis sharing is decided case by case from what the panels show. State the reason in a one-line comment.
- Finish matplotlib figures with `fig.suptitle`, `plt.tight_layout()` and `sns.despine()`.
- Grid lines (`plt.grid(ls='--')`) only where they help reading, e.g. Hi-C scaling plots.
- Examples and pitfalls: `references/seaborn.md`.
