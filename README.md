# World Energy Data Analysis, 1990–2020

Independent academic project, Drexel University, May–June 2023.

## Objective

Explore differences and trends in energy production and consumption, emissions, renewable energy and energy intensity across selected countries and regions. The original coursework used descriptive summaries, longitudinal graphics and comparisons alongside supplementary population and GDP indicators.

## Scope of this repository

This is a code-only historical research notebook and not a completed, validated reproduction of the original study. Exploratory cells are retained; the final merged analysis and reporting section in the recovered coursework was incomplete. The data, derived results, graphics, original assignment prompt and report are deliberately excluded.

Python, pandas, NumPy, Matplotlib and Seaborn. The main notebook was adapted to relative local paths. Two pre-existing cells were reordered so the population subset is defined before the subsequent reshape; the underlying expressions remain unchanged. A synthetic population subset/reshape check passes. No original data or full notebook run was performed in this preparation.

## Data rights and access

The historical energy data originated with Enerdata via the Kaggle listing [World Energy Statistics 2020](https://www.kaggle.com/datasets/shub218/energy-data-1990-2020); supplementary GDP and population sources were derived from World Bank data. Enerdata data redistribution and derived-output rights are restricted. Obtain any required data directly through duly authorised channels; do not upload the energy dataset, derivatives, graphics or other restricted information. A third-party listing does not establish upstream redistribution permission.

The original local input filenames were:

- `data/Energy data 1990 - 2020-1.csv`
- `data/World-population-by-countries-dataset.csv`
- `data/countries_gdp_hist.csv` (semicolon-delimited)

No data is bundled. See SETUP.md for environment guidance. This is descriptive analysis, not a causal study. No numerical finding or model-performance benchmark is claimed here.
