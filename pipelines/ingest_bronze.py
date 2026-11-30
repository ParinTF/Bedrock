from pathlib import Path
from time import perf_counter

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SOURCE_PATH = (
    PROJECT_ROOT / "data/samples/events_sample.csv"
)

TARGET_PATH = (
    PROJECT_ROOT
    / "data/processed/bronze/events_sample.parquet"
)

EXPECTED_COLUMNS = [
    "event_time",
    "event_type",
    "product_id",
    "category_id",
    "category_code",
    "brand",
    "price",
    "user_id",
    "user_session"
]

def extract_data(path):
    if not path.exists():
        raise FileNotFoundError(path)

    df = pd.read_csv(
        path,
        dtype="string",
        keep_default_na=False
    )

    return df

def validate_schema(df):
    actual_columns = df.columns.tolist()

    if actual_columns != EXPECTED_COLUMNS:
        raise ValueError(
            f"Invalid schema: {actual_columns}"
        )

    if df.empty:
        raise ValueError("Dataset is empty")

    print("Schema validation passed")
    
def load_to_bronze(df, path):
    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_parquet(
        path,
        engine="pyarrow",
        compression="snappy",
        index=False
    )

def verify_data(original_df, path):
    saved_df = pd.read_parquet(path)

    pd.testing.assert_frame_equal(
        original_df,
        saved_df,
        check_dtype=False
    )

    print("Data verification passed")
    
def main():
    start_time = perf_counter()

    # Extract
    df = extract_data(SOURCE_PATH)

    # Validate
    validate_schema(df)

    # Load
    load_to_bronze(df, TARGET_PATH)

    processing_time = perf_counter() - start_time

    # Verify
    verify_data(df, TARGET_PATH)

    # Calculate file sizes
    csv_size = SOURCE_PATH.stat().st_size
    parquet_size = TARGET_PATH.stat().st_size

    reduction = (
        1 - parquet_size / csv_size
    ) * 100

    throughput = len(df) / processing_time

    # Display results
    print("\n===== INGESTION REPORT =====")
    print(f"Records: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"CSV size: {csv_size / 1024:.2f} KB")
    print(f"Parquet size: {parquet_size / 1024:.2f} KB")
    print(f"Size reduction: {reduction:.2f}%")
    print(f"Processing time: {processing_time:.4f}s")
    print(f"Throughput: {throughput:,.0f} records/s")
    print(f"Output: {TARGET_PATH}")


if __name__ == "__main__":
    main()