# Preferred packages

Default for all work: pandas, numpy, scipy, matplotlib, seaborn, tqdm, colormaps (`import colormaps as cmaps`).
- Statistics: scipy.stats, statsmodels, scikit-posthocs.
- Natural sort order of names like chr1, chr2, chr10: natsort.
- Excel files: openpyxl (through `pd.read_excel`).

## Genomics (downstream only)
Assume processed files already exist: bigWig, BED, narrowPeak/broadPeak and other BED-like tables, cool/mcool, pairs. Use Python libraries for reading, processing and plotting; upstream tools (alignment, peak calling) and deepTools are slower, so use them only when the task needs them. Run them as sbatch jobs, not on the login node.
- Intervals and BED-like tables: bioframe (`read_table`, `fetch_chromsizes`, `select`, `expand`, `subtract`, `cluster`, `binnify`).
- Read bigWig: bbi (`open`, `fetch`, `fetch_intervals`, `info`).
- Write bigWig: bioframe (`to_bigwig`, `engine='bigtools'`).
- Hi-C matrices: cooler (`cooler.Cooler`) and cooltools (insulation, pileup, expected).
- Pairs files and scaling curves: pairtools.
- BAM files, e.g. read counts in regions: pysam.

## Task-specific (only when the task needs it)
- Graphs: igraph.
- Embeddings: umap. Other machine learning: scikit-learn.
- Loops that numpy cannot vectorize: numba.
- Interactive views: panel with holoviews or bokeh, or ipywidgets.
- Venn diagrams: matplotlib-venn.
- Images: tifffile to read and write, scikit-image to process, read-roi for Fiji ROIs.
- Sequences (FASTA, GenBank, reverse complement, translation): biopython.

A user's environment may hold personal or project-specific packages. Use them when the approved analysis used them; `print_environment` records editable installs.
