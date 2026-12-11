import pandas as pd
import streamlit as st

from config import TABLES
from core import cleaning, db, scraper, ui

ui.header("🚀 Scrape data", "Live scraping with Selenium across as many pages as you want.")

left, right = st.columns([1, 2], gap="large")
with left:
    with st.container(border=True):
        src = st.radio("Data source", list(TABLES), horizontal=True)
        pages = st.slider("Number of pages", 1, scraper.MAX_PAGES[src], 2)
        if src == "Dakar-Auto":
            st.caption("Each Dakar-Auto listing is opened one by one, so a page can take a while. Use few pages.")
        do_save = st.toggle("Clean & save to database", True)
        mode = st.selectbox("Save mode", ["Add to existing (no duplicates)", "Replace table"],
                            disabled=not do_save)
        go = st.button("🚀 Start scraping", type="primary", use_container_width=True)
    st.caption("Tip: start with 2–3 pages to test, then scale up.")

with right:
    if go:
        rows, bar = [], st.progress(0.0, text="Starting browser…")
        try:
            for p, batch in scraper.iter_pages(src, pages):
                rows += batch
                bar.progress(p / pages, text=f"Page {p}/{pages} · {len(rows)} listings")
            bar.progress(1.0, text=f"Done · {len(rows)} listings")
        except Exception as e:
            st.error(f"Scraping failed: {e}")
        if rows:
            raw = pd.DataFrame(rows)
            clean = cleaning.clean(src, raw)
            saved = None
            if do_save:
                saved = db.save(clean, src, "replace" if mode.startswith("Replace") else "append")
            st.session_state["scrape"] = (src, raw, clean, saved)
        elif not st.session_state.get("scrape"):
            st.warning("No listing found. Check the selectors in core/scraper.py.")

    res = st.session_state.get("scrape")
    if res:
        s, raw, clean, saved = res
        if saved is not None:
            st.success(f"{s}: {len(clean)} clean listings scraped · table now holds {saved} rows.")
        t1, t2 = st.tabs([f"Cleaned ({len(clean)})", f"Raw ({len(raw)})"])
        t1.dataframe(clean, use_container_width=True, height=380)
        t2.dataframe(raw, use_container_width=True, height=380)
        st.download_button("⬇️ Download cleaned CSV", clean.to_csv(index=False).encode("utf-8"),
                           f"{s.lower()}_clean.csv", "text/csv")
    else:
        st.info("Choose a source and press **Start scraping**. Results will appear here.")
