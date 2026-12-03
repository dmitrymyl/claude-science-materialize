#!/usr/bin/bash -l

#SBATCH --job-name=A_name
#SBATCH --nodes=1
#SBATCH --mincpus=1
#SBATCH --time=0-00:30:00
#SBATCH --mem=8gb
#SBATCH --output=logs/%x_%j.out
#SBATCH --error=logs/%x_%j.err

# Keep one of the two variants below and delete the other.

# Variant 1: the user's conda env
conda activate ENV
jupytext --to ipynb --set-kernel ENV --execute A_name.py

# Variant 2: the lab container (exact dated image, 2026-12-02 or newer)
apptainer exec /groups/gerlich/labinfo/Methods/singularity_images/gerlich-jupyterlab-YYYY-MM-DD.sif \
    jupytext --to ipynb --set-kernel gerlich --execute A_name.py
