# The Power of DuckDB: Query 100 Million Rows Without Downloading Them

**Alternate titles:**
- I Queried a 14 GB File on a Tiny Machine With DuckDB
- Query a Huge File on the Internet Without Downloading It

Any small Linux machine with internet access. No GPU, no DuckDB installed beforehand. You type SQL; there is no code to write. The spoken opening and closing are in [`transcript.md`](transcript.md).

> Not run yet. Do one full run before recording.

## The data

`hits.parquet`, a public [ClickBench](https://github.com/ClickHouse/ClickBench) file of anonymized web analytics: **14.8 GB**, about 100 million rows, 105 columns. The ClickBench repo is licensed CC BY-NC-SA 4.0 (non-commercial), so check that this suits your channel and credit the source.

## Before you record

Do one full run and note how long each query takes; it depends on your network. If a query runs out of memory, raise the limit to `1GB`.

Then delete the `duckdb` files and record from an empty folder, so that setup happens on camera.

## Demo (on camera, about 6 minutes)

### 1. Show how small the machine is

```bash
free -h
df -h .
uname -m
```

Explain: note the RAM and free disk. The file we are about to query is 14.8 GB.

### 2. Get DuckDB

For `x86_64`:

```bash
curl -L -o duckdb.tar.gz https://github.com/duckdb/duckdb/releases/download/v2.0.1/duckdb-cli-linux-amd64.tar.gz
tar -xzf duckdb.tar.gz
ls -lh duckdb
./duckdb
```

If `uname -m` says `aarch64`, use `arm64` instead of `amd64` in the link.

Explain: DuckDB is one program. No server, no cluster, no configuration.

### 3. Limit the memory

Inside DuckDB:

```sql
SET memory_limit = '500MB';
.timer on
```

Explain: we hold DuckDB to 500 MB, to make the point.

### 4. Point at the file

```sql
CREATE VIEW hits AS FROM 'https://datasets.clickhouse.com/hits_compatible/hits.parquet';

SELECT count(*) FROM hits;

DESCRIBE hits;
```

Explain: a view is only a saved query, so nothing is copied. A Parquet file keeps a summary at the end, including row counts.

### 5. Ask real questions

```sql
SELECT RegionID, count(*) AS visits
FROM hits
GROUP BY ALL
ORDER BY visits DESC
LIMIT 5;

SELECT AdvEngineID, count(*) AS visits
FROM hits
WHERE AdvEngineID <> 0
GROUP BY ALL
ORDER BY visits DESC
LIMIT 5;
```

Explain: Parquet stores each column separately, so DuckDB fetches the columns the query uses, not all 105.

### 6. Show the proof

```sql
EXPLAIN ANALYZE
SELECT RegionID, count(*) FROM hits GROUP BY ALL;
```

Point at the HTTP figures in the output and compare the data received with 14.8 GB. DuckDB may cache what it has already read; if it shows almost nothing, restart DuckDB, run the `CREATE VIEW` line and try again.

### 7. Nothing was downloaded

```sql
.exit
```

```bash
ls -lh
df -h .
```

Explain: only DuckDB is in the folder. The data stayed on the internet.
