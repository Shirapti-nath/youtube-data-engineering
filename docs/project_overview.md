# YouTube Data Engineering Project

This repository is a starter data engineering project for exploring YouTube trending-video data from India.

## Current components

- `scripts/prep_data.py`: loads the raw CSV and reports its structure, statistics, duplicates, and missing values.
- `glue/youtube_etl.py`: reserved for the AWS Glue ETL job.
- `lambda/lambda_fun.py`: reserved for the AWS Lambda entry point.
- `sql/analysis.sql`: reserved for analytical SQL queries.
- `data/raw/`: source CSV data used for local exploration.

## Getting started

Install the Python dependency and run the profiling script from the repository root:

```bash
pip install pandas
python scripts/prep_data.py
```