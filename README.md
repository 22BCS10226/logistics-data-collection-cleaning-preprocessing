# Data Collection, Cleaning, and Preprocessing for Logistics Analysis

## Project Description
This project demonstrates a complete data collection, cleaning, and preprocessing pipeline for logistics analysis using publicly available NYC Taxi and Limousine Commission (NYC TLC) trip-record data. The dataset is used as an urban-mobility proxy because it contains pickup and drop-off timestamps, geographic zone identifiers, trip distance and other operational attributes. The workflow shows how raw logistics-related data can be converted into reliable, analysis-ready information.

The project covers dataset selection and simulated collection, schema inspection, data-type conversion, duplicate detection, missing-value treatment, logical consistency checks, outlier detection, feature engineering and numerical scaling. Python tools including Pandas, NumPy and Scikit-learn are used to make the process reproducible. Logistics-specific rules are applied, such as rejecting impossible travel durations and non-positive distances, while preserving plausible unusual trips that may represent genuine congestion or operational conditions.

The preprocessing process is directly connected to downstream analytics. Clean timestamps support accurate travel-time calculation, reliable location fields support demand analysis, appropriate outlier handling prevents distorted averages and models, and feature scaling improves distance-based techniques such as K-Means clustering. The project also emphasizes reproducibility by separating raw and processed data, documenting transformations and saving the final cleaned dataset.

Although TLC trip records are a mobility proxy rather than direct parcel-delivery data, the same preprocessing architecture can be applied to real delivery, transportation, fleet or supply-chain datasets. The project provides a professional foundation for subsequent exploratory analysis, travel-time prediction, demand clustering and route optimization. Its overall goal is to demonstrate that high-quality data preparation is essential for trustworthy logistics analytics and better operational decision-making.

## Objectives
- Simulate collection of a public logistics-related dataset.
- Identify data-quality problems.
- Handle missing values and duplicates.
- Detect and treat outliers.
- Engineer useful logistics features.
- Normalize numerical variables.
- Validate and save an analysis-ready dataset.

## Dataset
NYC TLC Trip Record Data:
https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page

Yellow Taxi Data Dictionary:
https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf

## Structure
```text
.
├── data_collection_cleaning_preprocessing_report.docx
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/
│   └── processed/
└── src/
    └── logistics_preprocessing.py
```

## Run
Download a monthly TLC Yellow Taxi Parquet file and place it at:
`data/raw/yellow_tripdata_2025-01.parquet`

Then:
```bash
pip install -r requirements.txt
python src/logistics_preprocessing.py
```

The cleaned dataset will be saved under `data/processed/`.

## Limitation
TLC trip records are used as a mobility proxy and do not contain all parcel-delivery variables such as package weight, vehicle capacity, delivery windows or inventory status.
