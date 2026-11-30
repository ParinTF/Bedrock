from pathlib import Path
import duckdb

PROJECT_ROOT = Path(__file__).resolve().parents[0]

DATA_PATH = (
    PROJECT_ROOT
    / "data/processed/bronze/events_sample.parquet"
)

conn = duckdb.connect()

print("\n===== Unique Customers =====")

result = conn.execute(
    """
    SELECT (product_id) , count(event_type) as total_view
    FROM read_parquet(?)
    WHERE event_type = 'view'
    GROUP BY (product_id)
    ORDER BY total_view desc
    """,
    [str(DATA_PATH)]
).fetchdf()

print(result)

conn.close()