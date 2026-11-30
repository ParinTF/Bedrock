# Performance Benchmarks

## Objective

Evaluate the performance and scalability of the e-commerce data processing pipeline across different dataset sizes.

## Environment

- CPU: TBD
- RAM: TBD
- Storage: TBD
- Operating System: Windows
- Processing Engine: Pandas
- Storage Format: Apache Parquet
- Compression: Snappy

## Benchmark Results

| Records | CSV Size | Parquet Size | Processing Time | Throughput | Size Reduction |
|---:|---|---|---|---|---|
| 10,000 | TBD | TBD | TBD | TBD | TBD |
| 100,000 | TBD | TBD | TBD | TBD | TBD |
| 1,000,000 | TBD | TBD | TBD | TBD | TBD |
| 10,000,000 | TBD | TBD | TBD | TBD | TBD |
| 100,000,000 | TBD | TBD | TBD | TBD | TBD |
| 1,000,000,000 | TBD | TBD | TBD | TBD | TBD |

## Benchmark 001 — Initial Bronze Ingestion

- Source: Development sample
- Target records: 10,000
- Processing engine: Pandas
- Source format: CSV
- Target format: Parquet
- Compression: Snappy
- Timed operations: Extract, schema validation, and load
- Data integrity verification: Performed separately

## Observations

To be completed after running the initial benchmark.

## Limitations

- Small-scale benchmarks do not represent full production workloads.
- Results depend on available hardware and data characteristics.
- The development sample is not statistically representative.
- Verification time is excluded from the initial processing time measurement.
- Future benchmarks should include repeated runs, memory usage, and query latency.