CREATE MATERIALIZED VIEW mlh_sensor_hourly
WITH (timescaledb.continuous) AS
SELECT time_bucket('1 hour', ts) AS bucket, device, count(*) AS readings,
       round(avg(temp_c), 2) AS avg_temp_c
FROM mlh_sensor GROUP BY 1, 2;
SELECT bucket, device, readings, avg_temp_c FROM mlh_sensor_hourly ORDER BY bucket, device;
