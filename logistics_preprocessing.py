from pathlib import Path
import pandas as pd
import numpy as np

RAW = Path("data/raw/yellow_tripdata_2025-01.parquet")
OUT = Path("data/processed/cleaned_logistics_data.parquet")

df = pd.read_parquet(RAW)
df["pickup_datetime"] = pd.to_datetime(df["tpep_pickup_datetime"], errors="coerce")
df["dropoff_datetime"] = pd.to_datetime(df["tpep_dropoff_datetime"], errors="coerce")
df = df.drop_duplicates()
df = df.dropna(subset=["pickup_datetime", "dropoff_datetime"]).copy()

df["trip_duration_min"] = (
    df["dropoff_datetime"] - df["pickup_datetime"]
).dt.total_seconds() / 60

df = df[
    (df["trip_duration_min"] > 1) &
    (df["trip_duration_min"] < 180) &
    (df["trip_distance"] > 0) &
    (df["trip_distance"] < 100)
].copy()

df["pickup_hour"] = df["pickup_datetime"].dt.hour
df["day_of_week"] = df["pickup_datetime"].dt.dayofweek
df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)
df["peak_period"] = df["pickup_hour"].isin([7,8,9,16,17,18,19]).astype(int)
df["average_speed_mph"] = df["trip_distance"] / (df["trip_duration_min"] / 60)
df = df.replace([np.inf, -np.inf], np.nan)
df = df.dropna(subset=["average_speed_mph"])

OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_parquet(OUT, index=False)

print("Rows after cleaning:", len(df))
print("Duplicates:", df.duplicated().sum())
print("Saved:", OUT)
