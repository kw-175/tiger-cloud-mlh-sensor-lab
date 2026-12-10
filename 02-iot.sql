WITH boundary AS (SELECT date_trunc('hour', now()) AS through)
INSERT INTO mlh_sensor (ts, device, temp_c)
SELECT g.ts, d.device, round((19 + random() * 4)::numeric, 2)
FROM boundary
CROSS JOIN LATERAL generate_series(
  through - interval '4 hours',
  through - interval '5 minutes',
  interval '5 minutes'
) AS g(ts)
CROSS JOIN (VALUES ('campus-lab-a'), ('campus-lab-b')) AS d(device)
ON CONFLICT (device, ts) DO NOTHING;
SELECT device, count(*) AS readings, min(ts) AS first_reading, max(ts) AS last_reading
FROM mlh_sensor
GROUP BY device ORDER BY device;
