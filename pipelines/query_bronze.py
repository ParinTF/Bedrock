from pathlib import Path
import duckdb

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data/processed/bronze/events_sample.parquet"
)

conn = duckdb.connect()

print("===== TOTAL RECORDS =====")

result = conn.execute(
    """
    SELECT COUNT(*) AS total_records
    FROM read_parquet(?)
    """,
    [str(DATA_PATH)]
).fetchdf()

print(result)

print("\n===== EVENT DISTRIBUTION =====")

result = conn.execute(
    """
    SELECT
        event_type,
        COUNT(*) AS total_events
    FROM read_parquet(?)
    GROUP BY event_type
    ORDER BY total_events DESC
    """,
    [str(DATA_PATH)]
).fetchdf()

print(result)

conn.close()