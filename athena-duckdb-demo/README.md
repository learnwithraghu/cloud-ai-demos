# YouTube Demo: Amazon Athena Powered by DuckDB

**YouTube title (main):** AWS Put DuckDB Inside Athena — 2x Faster, 50% Cheaper SQL (Live Demo)

**Alternate titles:**
- Amazon Athena + DuckDB: Querying 3 Million Rows for Pennies
- Why DuckDB Inside AWS Athena Is a Big Deal (5-Min Console Demo)

A 5–7 minute, console-only demo of the re:Invent 2026 launch where Amazon Athena runs the DuckDB engine in preview — same SQL you already know, up to twice as fast, and up to 50% cheaper on large datasets, with zero infrastructure to manage.

## The story

One month of New York City taxi trips (~3 million rows) sits in S3 as Parquet. We point Athena at it, switch to the DuckDB (preview) engine, and run three queries:

```text
Create external table → DuckDB SQL → watch the "Data scanned" panel
```

The important moment is the cost panel: because Parquet is columnar and DuckDB reads only what a query needs, the "Data scanned" column stays tiny, and each query bills at a fraction of a cent.

**Opening hook:**

> “At re:Invent, AWS put DuckDB inside Athena. Same open-source SQL, up to two times faster, up to fifty percent cheaper. Let’s prove it in the console.”

## Files

- `queries.sql` — paste-ready DuckDB queries for the Athena editor.
- `README.md` — setup, recording guide, and cleanup.
- `transcript.md` — studio opening and closing lines.

No IAM role changes, Glue crawlers, or CLI commands are required. The external table is created with one DDL statement, and the dataset is a public Parquet file.

## 1. Prepare the data (before recording)

1. Download one month of TLC yellow-trip data as Parquet:
   `https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet` (~45 MB).
2. In the **S3 console**, create a bucket, for example `duckdb-athena-demo-<digits>`, in a region where Athena is available.
3. Upload the Parquet file into the bucket. Keep the default storage class.
4. In the same bucket, create a folder `athena-results/` for query output.

## 2. Set up the Athena workgroup

1. Open the **Athena console**.
2. Choose **Workgroups → Create workgroup**, name it `duckdb-preview`.
3. In settings, set the query result location to the `athena-results/` folder above.
4. Select the **DuckDB (preview)** engine option for this workgroup. Availability varies by region during preview — if the engine option is missing in your region, pick another preview region and re-create the bucket there.
5. Save the workgroup and select it in the query editor.

## 3. Create the database and external table

In the query editor, run:

```sql
CREATE DATABASE IF NOT EXISTS nyc;

CREATE EXTERNAL TABLE nyc.yellow_taxi (
  vendorid                       bigint,
  tpep_pickup_datetime           timestamp,
  tpep_dropoff_datetime          timestamp,
  passenger_count                double,
  trip_distance                  double,
  ratecodeid                     double,
  store_and_fwd_flag             string,
  pulocationid                   bigint,
  dolocationid                   bigint,
  payment_type                   bigint,
  fare_amount                    double,
  extra                          double,
  mta_tax                        double,
  tip_amount                     double,
  tolls_amount                   double,
  improvement_surcharge          double,
  total_amount                   double,
  congestion_surcharge           double,
  airport_fee                    double
)
STORED AS PARQUET
LOCATION 's3://<your-bucket>/yellow_tripdata_2025-01.parquet';
```

Adjust the LOCATION line to your bucket. If the create fails on a column mismatch, run `DESCRIBE` against a Spark-based table once or check the TLC data dictionary — column types occasionally shift between data years.

## 4. Run the demo queries

All three are in [`queries.sql`](./queries.sql). Show them in this order:

1. **Revenue by hour** — a classic aggregation. Point out it reads one column of one Parquet file.
2. **DuckDB flavour** — `GROUP BY ALL` and `QUALIFY`, which the classic engine does not accept. This is the "same tool your agents pick" moment.
3. **FROM-first syntax** — `FROM nyc.yellow_taxi SELECT ...`, pure DuckDB. Optional bonus: `SUMMARIZE nyc.yellow_taxi;` for per-column statistics in one line.

After each run, highlight the **Data scanned** value in the results panel — typically tens of MB, i.e. well under one cent at ~$5/TB.

### What "engine swap" means

Use this short explanation while queries run:

> “Athena has always charged per terabyte scanned. The DuckDB engine is built to squeeze a single powerful server, so everyday queries finish faster and scan less. DuckDB Scales — also in preview — fans a single query across multiple servers only when the job is big, so the same SQL goes from a laptop-style question to tens of terabytes without you changing anything.”

Avoid claiming the demo *proves* the 2x/50% figures — those are AWS's published numbers for larger datasets. In a 45 MB file, show the tiny bill instead; it lands better anyway.

## 5. Recording runbook

| Time | Screen | What to say |
| --- | --- | --- |
| 0:00–0:30 | Completed results from rehearsal | “Same SQL, new engine, and the bill is a rounding error.” |
| 0:30–1:15 | S3 console | “One public Parquet file, one bucket. That’s the entire setup.” |
| 1:15–2:00 | Athena workgroup settings | “The only switch: this workgroup runs DuckDB.” |
| 2:00–2:45 | Create table DDL | “One statement points Athena at the file. No crawler, no cluster.” |
| 2:45–4:30 | Query 1 and 2 | “Classic aggregation, then DuckDB-only syntax — GROUP BY ALL and QUALIFY.” |
| 4:30–5:30 | FROM-first query and SUMMARIZE | “DuckDB even lets you write FROM first. Agents love this engine.” |
| 5:30–6:30 | Data scanned panel + cost math | “Tens of megabytes scanned. About five dollars per terabyte — do the math.” |
| Final 30 sec | Results panel | Recap: open formats, open-source engine, pay-per-scan. |

## 6. Before recording

- Rehearse the full flow once, including the workgroup engine selection.
- Pre-download the Parquet file; do not download on camera.
- Zoom the Athena results panel so "Data scanned" and "Run time" are readable.
- Hide bucket account identifiers you don't want on screen.
- Prepare the three queries in `queries.sql` as tabs or a local editor for quick pasting.
- Don't drop the table before the final cost-panel shot.

## Production notes

Keep these as closing notes rather than adding them to the demo:

- Athena billing is per TB scanned ($5/TB); partitioning and columnar formats are the real cost levers at scale.
- DuckDB Scales stays single-server for everyday queries and only spreads large jobs across servers automatically.
- DuckDB is coming to EMR and Redshift through 2027, so DuckDB SQL becomes portable across AWS analytics — write once, run where it fits.

## Cleanup

After recording:

1. In Athena, run `DROP TABLE nyc.yellow_taxi;` and `DROP DATABASE nyc;`.
2. Empty and delete the S3 bucket (data + `athena-results/` output).
3. Delete the `duckdb-preview` workgroup if you don't want to keep it.

Total cost of the demo: well under one cent of Athena scan charges.

## References

- [AWS blog: AWS helps agents do more with your data (Athena powered by DuckDB)](https://aws.amazon.com/blogs/aws/aws-helps-agents-do-more-with-your-data/)
- [Amazon Athena](https://aws.amazon.com/athena/)
- [NYC TLC trip record data](https://www.nyc.gov/site/tlc/about/trip-record-data.page)
