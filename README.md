# Death Valley Climate Analysis

A data analysis project that downloads and analyzes climate data from Death Valley, focusing on temperature patterns and creating visualizations.

## Overview

This project demonstrates:
- Downloading climate data from NOAA's GHCN (Global Historical Climatology Network) database
- Data extraction and filtering for specific weather stations
- Temperature analysis and visualization
- Bash scripting for data processing

## Features

- Automated download of yearly climate data (2020-2025) from NOAA
- Extraction of Death Valley station temperature data
- Analysis of maximum temperature (TMAX) patterns, particularly in March
- Boxplot visualizations of temperature distributions

## Requirements

- Python 3.x
- R (with reticulate for Python integration)
- Required packages listed in `requirements.txt`

## Data Source

Climate data is downloaded from:
- NOAA GHCN Daily: https://www1.ncdc.noaa.gov/pub/data/ghcn/daily/

## Usage

The analysis is documented in `ps2.qmd` (Quarto document). To reproduce:

1. Run the bash scripts in the document to download data
2. Execute the R/Python code chunks for analysis
3. View generated visualizations (e.g., `death_valley_boxplot.png`)

## Files

- `ps2.qmd` - Complete analysis document
- `github_analytics_improved.py` - GitHub analytics module (from previous project)
- `Death_Valley_TMAX_03.csv` - Extracted March maximum temperature data
- `death_valley_boxplot.png` - Visualization output

## Author

AtuOlivia

## License

This project was created for STAT243 Statistical Computing course.

