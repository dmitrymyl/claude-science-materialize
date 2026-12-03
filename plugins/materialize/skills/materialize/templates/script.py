# %% [markdown]
# # A Title
#
# One to three plain sentences: the question, the data, and what I do here.

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

import json
import os
import platform
import subprocess
import sys
from importlib.metadata import distributions, version
from pathlib import Path


def print_environment(packages):
    """Print Python, the env, the container image, key package versions and the git commit of editable installs."""
    print('python', platform.python_version(), sys.prefix)
    print('container', os.environ.get('APPTAINER_CONTAINER', 'none'))
    for package in packages:
        print(package, version(package))
    for dist in distributions():
        direct_url = dist.read_text('direct_url.json')
        if not direct_url or not json.loads(direct_url).get('dir_info', {}).get('editable'):
            continue
        source = json.loads(direct_url)['url'].removeprefix('file://')
        commit = subprocess.run(['git', '-C', source, 'rev-parse', '--short', 'HEAD'],
                                capture_output=True, text=True).stdout.strip()
        changes = subprocess.run(['git', '-C', source, 'status', '--porcelain'],
                                 capture_output=True, text=True).stdout.strip()
        warning = 'WARNING: uncommitted changes' if changes else ''
        print(dist.metadata['Name'], version(dist.metadata['Name']), 'editable', commit, warning)


print_environment(['numpy', 'pandas', 'pyarrow', 'matplotlib', 'seaborn'])

# %%
sns.set_context('talk')

# %% [markdown]
# ## Settings
#
# Input files, output folder, parameters and the names used in plots.

# %%
# input and output
DATA_DIR = Path('/groups/gerlich/experiments/Experiments_RANGE/ID/data/output/STEP')
OUTPUT_DIR = Path('output')
SCRIPT_ADDRESS = 'ID/NN_name/A_name.py'

# parameters
CONDITIONS = ['WT']

# plot labels and colors
CONDITION_PALETTE = {'WT': '#1b6ca8'}

# %% [markdown]
# ## Load data
#
# Where the data comes from, in one or two sentences.

# %%
def load_tables(data_dir):
    """Read all tables in the folder and keep the chosen conditions."""
    tables_holder = []
    for table_path in sorted(data_dir.glob('*.parquet')):
        table_df = pd.read_parquet(table_path).query('condition in @CONDITIONS')
        tables_holder.append(table_df.assign(file=table_path.name))
    return pd.concat(tables_holder, ignore_index=True)

# %%
data_df = load_tables(DATA_DIR)
data_df.groupby('condition').size()

# %% [markdown]
# ## Processing step
#
# What the next cells do and why, in one to three sentences.

# %%
def summarize(data_df):
    """Return the median value per condition."""
    return data_df.groupby('condition', as_index=False)['value'].median()

# %%
summary_df = summarize(data_df)

# %% [markdown]
# ## Save tables
#
# `A_summary.tsv` is the table behind `A_summary.png`.

# %%
OUTPUT_DIR.mkdir(exist_ok=True)
summary_df.to_csv(OUTPUT_DIR / 'A_summary.tsv', sep='\t', index=False)

# %% [markdown]
# ## Figures
#
# What each figure shows and which table it is drawn from.

# %%
def save_figure(g, file_name):
    """Save the figure with the script address in its metadata, then show it in the notebook."""
    g.savefig(OUTPUT_DIR / file_name, dpi=300, metadata={'Source': SCRIPT_ADDRESS})
    plt.show()

# %%
# one row per condition, so a strip plot draws each value as it is
g = sns.catplot(data=summary_df,
                x='condition',
                y='value',
                hue='condition',
                palette=CONDITION_PALETTE,
                kind='strip',
                s=100)
save_figure(g, 'A_summary.png')
