CREATE TABLE mlh_btc_tick (
  ts timestamptz NOT NULL,
  source text NOT NULL,
  product text NOT NULL,
  trade_id bigint NOT NULL,
  price numeric NOT NULL,
  PRIMARY KEY (ts, trade_id)
);

SELECT source, product, count(*) AS ticks, min(ts) AS first_trade, max(ts) AS last_trade
FROM mlh_btc_tick GROUP BY source, product;
