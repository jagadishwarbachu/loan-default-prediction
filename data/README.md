# Data access and provenance

## Required file

Place the source data at `data/raw/Loan_Default.csv`.

Expected properties:

- Rows: 148,670
- Columns: 34
- MD5: `83219ca562954e0f74eb8c9a48a81559`
- Target: `Status`
- Positive class: `Status = 1` (default)
- Negative class: `Status = 0` (no default)

## Provenance

The original capstone proposal says the dataset was sourced from Kaggle but does not include the exact URL, creator, collection methodology, or license. A later Zenodo record contains an identical file checksum and states that it was originally published on Kaggle:

- Ismail El Sayad, *Loan Default Data*, Zenodo, DOI: https://doi.org/10.5281/zenodo.17833064

That record was published after the original academic work, so it is useful as a checksum-confirmed mirror rather than proof of the team's original download location.

## Why the CSV is ignored by Git

Neither the supplied project files nor the checksum-confirmed mirror clearly state redistribution terms. The local cleaned copy contains the CSV for reproducibility, but `.gitignore` prevents accidental publication. Confirm the upstream license before adding it to a public repository.

## Known data limitations

- All observations have `year = 2019`.
- The collection and sampling method are unknown.
- Several fields have target-linked missingness.
- Some categorical values appear abbreviated or misspelled.
- The maximum `LTV` value is unusually high and requires domain verification.
- The file should not be treated as current or production-grade lending data.
