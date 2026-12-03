# Cluster notes (CBE.next)

- Site documentation for access and usage: github.com/CLIP-HPC/skills (`plugins/cbe/skills`).
- Scripts run either in the user's own conda env or in the lab container (`gerlich` env inside `/groups/gerlich/labinfo/Methods/singularity_images/gerlich-jupyterlab-<date>.sif`). Ask which one if the project does not say. `templates/run.sbatch` has both variants; keep one.
- A conda env needs jupytext, nbconvert, nbclient and ipykernel, and a Jupyter kernel registered under the env's name (for `--set-kernel`).
- In the container (images from 2026-12-02 on), jupytext comes from the image's JupyterLab env and the script runs in the kernel `gerlich` (the `gerlich` env). Never use `python3`: it points to JupyterLab's own Python or to a user's `~/.local` kernel.
- Check the first notebook cell after every run: the printed env path must be the intended env.
- In the container variant, use the exact dated image path, never a "latest" link, and write it into the README.
- Lab container docs: github.com/gerlichlab/gerlich-jupyterlab (branch `cbe.next`).
- The sbatch shebang is `#!/usr/bin/bash -l`, so `conda activate` works through the user's `conda init`. SLURM creates `logs/` itself.
- Agent commands time out at 60 s. Do not use `sbatch --wait`. Poll `sacct -j <id> --format=JobID,State,Elapsed,ExitCode,MaxRSS -n -P` every 30 s.
- After COMPLETED: read `logs/<job>_<id>.err`; check that the notebook has the expected number of figures and no error outputs; then compare the tables.
- Create a new folder with `mkdir` and stop if it already exists. Never overwrite another folder.
- After the user's go, send the reviewed files to the cluster base64-encoded inside the command, and print their sha256 to confirm they equal the reviewed artifacts. Long command output is truncated near 64 KB, so return files compressed or in chunks.
- Notebooks are large (embedded images). Read only code and markdown cells, with `json` or nbformat.
- Group storage runs near full. Check `myquota` before writing large outputs.

## Smoke test in the sandbox
- Keep local copies of the inputs (the chat copies, confirmed equal by sha256).
- Copy the script, replace the `DATA_DIR = Path(...)` line with the local folder, and run `MPLBACKEND=Agg python <copy>.py`. The backend override belongs to the smoke test only.
- Compare the output tables with the approved tables before submitting to the cluster.
- When seaborn computes a summary, check the drawn values against the saved table: read the line data and band vertices from the axes of the last figure.
