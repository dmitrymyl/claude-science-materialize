# NN_name

**Question.** The question in plain words, as a labmate would ask it.

**Data.** Which traces, samples or files, from which experiment and processing step.

**Output.** Tables (`output/A_*.tsv`) and figures (`output/A_*.png`), made by `A_name.py`.

**Rerun.** Go to this folder and run `sbatch A_name.sbatch`.

## Approach
Three to five plain sentences on what the script does.

## Inputs
`/groups/gerlich/experiments/Experiments_RANGE/ID/data/output/STEP/`
- `input_file.parquet`

## Environment
Conda env `ENV` (`/path/to/env`), or the lab container `gerlich-jupyterlab-YYYY-MM-DD.sif` (exact path). The first cell of the notebook prints the package versions, and the git commit of any package installed in editable mode. SLURM logs go to `logs/`.

## Files
- `A_name.py`: the script. Change this file, not the notebook.
- `A_name.ipynb`: the notebook made by running the script, with all outputs.
- `A_name.sbatch`: runs the script on the cluster.
- `output/A_summary.tsv`: one row per condition, with the median value.
- `output/A_summary.png`: median value per condition. Drawn from `A_summary.tsv`.

Outputs are never overwritten. A new view of these results gets a new script in this folder; a larger extension gets a new folder with the next free number and `_vX`.

## Changelog
- YYYY-MM-DD: first version; tables match the approved analysis exactly.
