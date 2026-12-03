"""Extract: one function per source. Each returns a DataFrame."""
from __future__ import annotations

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

from pipeline.db import is_postgres
from pipeline.settings import FALLBACK_PAYMENTS_CSV, TARGETS_CSV

PAYMENTS_SQL = """
SELECT p.payment_id,
       p.amount,
       p.payment_date::timestamp AS payment_date,
       r.return_date::timestamp  AS return_date,
       i.store_id
FROM main.payment AS p
JOIN main.rental AS r
  ON r.rental_id = p.rental_id
JOIN main.inventory AS i
  ON i.inventory_id = r.inventory_id
"""


def extract_payments(engine: Engine) -> pd.DataFrame:
    """Every payment in the report period, with its rental's return date and store."""
    if is_postgres(engine):
        return pd.read_sql(text(PAYMENTS_SQL), engine,
                           parse_dates=["payment_date", "return_date"])

    # Offline fallback: the same columns, saved from the database as a CSV file
    payments = pd.read_csv(FALLBACK_PAYMENTS_CSV, parse_dates=["payment_date", "return_date"])
    return payments


def extract_targets() -> pd.DataFrame:
    """Finance's monthly revenue target for each store, as finance sent it."""
    return pd.read_csv(TARGETS_CSV)
