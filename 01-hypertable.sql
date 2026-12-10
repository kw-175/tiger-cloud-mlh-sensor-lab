SHOW server_version;
SELECT extversion FROM pg_extension WHERE extname = 'timescaledb';
CREATE TABLE mlh_sensor (
  ts timestamptz NOT NULL,
  device text NOT NULL,
  temp_c numeric NOT NULL,
  PRIMARY KEY (device, ts)
) WITH (tsdb.hypertable, tsdb.partition_column='ts');
SELECT hypertable_schema, hypertable_name, num_dimensions
FROM timescaledb_information.hypertables WHERE hypertable_name = 'mlh_sensor';
