# Seaborn patterns and pitfalls

## Mean with a min-max band, computed by seaborn from a long table
```python
def lowest_and_highest(values):
    """Return the lowest and highest value, used as the band."""
    return values.min(), values.max()


g = sns.relplot(data=ratio_melt,
                x='k',
                y='ratio',
                hue='branch',
                style='branch',
                row='statistic',
                col='family',
                kind='line',
                markers=['o', 's'],
                dashes=['', (4, 2)],
                estimator='mean',
                errorbar=lowest_and_highest,
                facet_kws=dict(sharey='row', margin_titles=True))
```

## Precomputed summaries: FacetGrid plus map_dataframe
```python
def draw_band(data, color, **kwargs):
    """Fill between precomputed lower and upper values."""
    plt.fill_between(data['x'], data['lower'], data['upper'], color=color, alpha=.2, lw=0)


g = sns.FacetGrid(summary_df,
                  row='statistic',
                  col='family',
                  hue='branch',
                  hue_order=BRANCH_ORDER,
                  hue_kws=dict(marker=['o', 's']))
g.map_dataframe(draw_band)
g.add_legend()
```
- Drawing functions take `(data, color, **kwargs)`. Values from `hue_kws` arrive as keyword arguments.

## Pitfalls
- `g.refline()` runs through `g.map`, so it picks up `hue_kws` markers and its labels replace the legend entries. Draw reference lines with `for ax in g.axes.flat: ax.axhline(1, color='.6', lw=1, zorder=0)`.
- With `hue_kws` or `style`, set `hue_order` explicitly; otherwise levels are sorted alphabetically and markers can swap.
- Long facet titles overlap under `set_context('talk')`. Put `\n` into the labels and use `g.set_titles(col_template='{col_name}', row_template='{row_name}')`.
- Lattices with more than about 30 panels: test the layout on dummy data first (192 panels take about 75 s to draw); put row names as horizontal labels on the left column, because rotated row titles taller than a panel make `tight_layout` fail.
- A line plot with an estimator silently averages duplicate rows. When each point should be one row, `estimator=None` makes duplicates visible.
- Save with `g.savefig(path, dpi=300, metadata={'Source': SCRIPT_ADDRESS})`, then call `plt.show()` so the figure appears in the notebook.
