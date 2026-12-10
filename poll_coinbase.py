"""Short, read-only pull from Coinbase and bounded inserts into Tiger Cloud."""
import argparse
import json
import os
import time
from datetime import datetime, timezone
from decimal import Decimal
from urllib.request import Request, urlopen

PRODUCT = "BTC-USD"
SOURCE = "Coinbase Exchange"
TICKER = f"https://api.exchange.coinbase.com/products/{PRODUCT}/ticker"


def parse_timestamp(raw):
    if not raw.endswith("Z"):
        raise ValueError("expected a UTC timestamp ending in Z")
    seconds, _, fraction = raw[:-1].partition(".")
    return datetime.fromisoformat(seconds + "." + fraction[:6].ljust(6, "0") + "+00:00")


def read_tick():
    with urlopen(Request(TICKER, headers={"User-Agent": "MLH-Tiger-Sensor-Lab/1.0",
                                         "Cache-Control": "no-cache"}), timeout=8) as response:
        ticker = json.load(response)
    ts = parse_timestamp(ticker["time"])
    price = Decimal(ticker["price"])
    trade_id = int(ticker["trade_id"])
    now = datetime.now(timezone.utc)
    age = (now - ts).total_seconds()
    if not -10 <= age <= 120:
        raise ValueError("ticker timestamp is not current")
    if not price.is_finite() or price <= 0 or trade_id < 1:
        raise ValueError("invalid ticker data")
    return ts, trade_id, price


def ingest(dsn, ticks=4):
    import psycopg
    inserted = 0
    with psycopg.connect(dsn, connect_timeout=8) as conn:
        for attempt in range(12):
            ts, trade_id, price = read_tick()
            with conn.cursor() as cursor:
                cursor.execute(
                    """INSERT INTO mlh_btc_tick (ts, source, product, trade_id, price)
                    VALUES (%s,%s,%s,%s,%s) ON CONFLICT (ts, trade_id) DO NOTHING""",
                    (ts, SOURCE, PRODUCT, trade_id, price),
                )
                inserted += cursor.rowcount
            conn.commit()
            print(f"{SOURCE} {PRODUCT} {ts.isoformat()} | rows inserted: {inserted}", flush=True)
            if inserted >= ticks:
                return
            if attempt < 11:
                time.sleep(3)
    raise RuntimeError(f"Only {inserted} unique live trades were ingested")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-feed", action="store_true", help="check freshness only")
    args = parser.parse_args()
    if args.check_feed:
        ts, _, _ = read_tick()
        print(f"{SOURCE}: {PRODUCT} '{ts.isoformat()}', within two minutes")
    else:
        ingest(os.environ["MLH_TIGER_DSN"])
