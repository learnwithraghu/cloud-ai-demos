-- Amazon Athena powered by DuckDB (preview)
-- Run these in order inside the duckdb-preview workgroup.
-- Table assumed: nyc.yellow_taxi (see README step 3).

-- 1) Revenue by pickup hour — classic aggregation, one columnar read
SELECT
  hour(tpep_pickup_datetime)  AS pickup_hour,
  count(*)                    AS trips,
  round(sum(total_amount), 2) AS revenue_usd
FROM nyc.yellow_taxi
GROUP BY 1
ORDER BY pickup_hour;

-- 2) DuckDB flavour: GROUP BY ALL + QUALIFY
--    Top 3 pickup->dropoff routes per hour. The classic Athena engine
--    rejects both GROUP BY ALL and QUALIFY.
SELECT
  hour(tpep_pickup_datetime) AS pickup_hour,
  pulocationid               AS pickup_zone,
  dolocationid               AS dropoff_zone,
  count(*)                   AS trips
FROM nyc.yellow_taxi
GROUP BY ALL
QUALIFY rank() OVER (
  PARTITION BY hour(tpep_pickup_datetime)
  ORDER BY count(*) DESC
) <= 3
ORDER BY pickup_hour, trips DESC;

-- 3) FROM-first syntax — pure DuckDB, and a good "agents pick this engine" moment
FROM nyc.yellow_taxi
SELECT
  count(*)                    AS trips,
  round(sum(total_amount), 2) AS total_revenue,
  round(avg(tip_amount), 2)   AS avg_tip;

-- 4) Optional bonus: per-column statistics in one line
SUMMARIZE nyc.yellow_taxi;
