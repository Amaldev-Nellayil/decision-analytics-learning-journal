# Dataset Documentation

## Source

UCI Machine Learning Repository — Bike Sharing Dataset

- Dataset creator: Hadi Fanaee-T
- Associated research paper authors: Hadi Fanaee-T and João Gama
- Observation period: 2011–2012
- Original system: Capital Bikeshare, Washington, DC
- License: Creative Commons Attribution 4.0 International
- DOI: https://doi.org/10.24432/C5W894

Dataset:
https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset

## Required Files

| File | Observations | Granularity |
| --- | ---: | --- |
| day.csv | 731 | Daily |
| hour.csv | 17,379 | Hourly |

## Key Variables

| Variable | Description |
| --- | --- |
| dteday | Date |
| yr | Year (0 = 2011, 1 = 2012) |
| mnth | Month |
| hr | Hour of the day |
| season | Season |
| workingday | Working or non-working day |
| weathersit | Weather conditions |
| temp | Normalized temperature |
| casual | Casual rental count |
| registered | Registered rental count |
| cnt | Total rental count |

## Setup Instructions

1. Download the dataset from the UCI repository.
2. Extract the downloaded ZIP file.
3. Place day.csv and hour.csv inside this data folder.

The original CSV files are excluded from this GitHub
repository through .gitignore.

## Attribution

Fanaee-T, H. (2013). Bike Sharing [Dataset].
UCI Machine Learning Repository.
https://doi.org/10.24432/C5W894