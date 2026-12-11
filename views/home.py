import streamlit as st

from config import DB_PATH, RAW_FILES, resolve
from core import db, ui

st.markdown("""
<div class="hero">
  <h1>Explore the Senegalese car market</h1>
  <p>Scrape, clean and analyse car listings from Dakar-Auto and Gaaraas —
  from live scraping to an interactive dashboard, all in one place.</p>
  <span class="pill">🤖 Selenium</span><span class="pill">🧲 Web Scraper</span>
  <span class="pill">🗄️ SQLite</span><span class="pill">📊 Streamlit</span>
</div>""", unsafe_allow_html=True)

n_d, n_g = len(db.load("Dakar-Auto")), len(db.load("Gaaraas"))
raw_ok = sum(resolve(f).exists() for f in RAW_FILES.values())
k = st.columns(4)
with k[0]: ui.kpi("Dakar-Auto listings", f"{n_d:,}", "🚘")
with k[1]: ui.kpi("Gaaraas listings", f"{n_g:,}", "🚙")
with k[2]: ui.kpi("Raw files ready", f"{raw_ok} / 2", "📦")
with k[3]: ui.kpi("Database", "Connected" if DB_PATH.exists() else "Empty", "🗄️")

st.markdown("#### What you can do here")
feats = [
    ("🚀", "Scrape data", "Pick a source and a number of pages, run live Selenium scraping, then clean and save to the database.", "views/scrape.py", "Start scraping", "indigo"),
    ("📊", "Dashboard", "Filter and explore the cleaned data: KPIs, prices, brands, fuel, gearbox, regions and more.", "views/dashboard.py", "Open dashboard", "cyan"),
    ("📥", "Raw data", "Download the uncleaned CSV files collected with the no-code Web Scraper extension.", "views/raw.py", "Get raw files", "amber"),
    ("📝", "Evaluation", "Rate the app with the Kobo or the Google Forms questionnaire — it takes a minute.", "views/evaluation.py", "Give feedback", "pink"),
]
for col, (ic, t, d, page, lab, acc) in zip(st.columns(4), feats):
    with col:
        ui.card(ic, t, d, acc)
        st.page_link(page, label=lab, icon="➡️", use_container_width=True)

st.markdown("#### How it works")
steps = ["<b>Collect</b><br>Live scraping with Selenium, or raw files exported with Web Scraper.",
         "<b>Clean & store</b><br>Types fixed, outliers removed, data saved in SQLite — one table per source.",
         "<b>Explore & evaluate</b><br>The dashboard reads the database; share your opinion through the forms."]
for c, (i, t) in zip(st.columns(3), enumerate(steps, 1)):
    c.markdown(f'<div class="step"><i>{i}</i><div>{t}</div></div>', unsafe_allow_html=True)

st.markdown('<div class="foot">Data: dakar-auto.com · gaaraas.com — Built with Streamlit</div>', unsafe_allow_html=True)
