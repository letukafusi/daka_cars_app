import sqlite3
from contextlib import closing

import pandas as pd
import streamlit as st

from config import DB_PATH, TABLES


def save(df, source, mode="replace"):
    """Write a cleaned DataFrame to its table. mode: 'replace' or 'append' (no duplicates)."""
    table = TABLES[source]
    df = df.copy()
    for c in df.select_dtypes(include=["category", "string"]).columns:
        df[c] = df[c].astype(object)
    DB_PATH.parent.mkdir(exist_ok=True)
    with closing(sqlite3.connect(DB_PATH)) as cn:
        if mode == "append":
            try:
                df = pd.concat([pd.read_sql_query(f"SELECT * FROM {table}", cn), df]).drop_duplicates()
            except Exception:
                pass
        df.to_sql(table, cn, if_exists="replace", index=False)
    st.cache_data.clear()
    return len(df)


@st.cache_data(show_spinner=False)
def load(source):
    if not DB_PATH.exists():
        return pd.DataFrame()
    try:
        with closing(sqlite3.connect(DB_PATH)) as cn:
            return pd.read_sql_query(f"SELECT * FROM {TABLES[source]}", cn)
    except Exception:
        return pd.DataFrame()
