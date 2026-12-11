import pandas as pd
import streamlit as st

from config import RAW_FILES, resolve
from core import ui

ui.header("📥 Raw data", "Uncleaned data collected with the no-code Web Scraper (Chrome extension).")

for name, std in RAW_FILES.items():
    f = resolve(std)
    with st.container(border=True):
        st.subheader(name)
        if not f.exists():
            st.warning(f"File not found. Put it at `data/{std.name}`.")
            continue
        df = pd.read_csv(f)
        c = st.columns([1, 1, 2])
        with c[0]: ui.kpi("Rows", f"{len(df):,}")
        with c[1]: ui.kpi("Columns", len(df.columns))
        with c[2]:
            st.write("")
            st.download_button(f"⬇️ Download {std.name}", f.read_bytes(), std.name, "text/csv",
                               type="primary", use_container_width=True)
        with st.expander("Preview"):
            st.dataframe(df.head(100), use_container_width=True)
