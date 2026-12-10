# Tiger Cloud Sensor Lab

A small MLH Global Hack Week Open Source Week project. Run the three SQL files in numeric order in a TimescaleDB 2.20+ database. The continuous aggregate creation should run as its own statement, outside a transaction.

Verified on a zero-cost Tiger Cloud Shared service: one hypertable, 96 synthetic temperature readings from two fictional devices across four complete hours, and eight hourly device aggregates. All readings are generated in SQL and no real device or personal data is used.

These are functional checks only, not a query performance benchmark. No connection strings, project credentials or API keys are included.
