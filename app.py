import streamlit as st

from config import BASE
from core.ui import CSS

st.set_page_config(page_title="Cars Hub · Senegal", page_icon="🚗", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)
st.logo(str(BASE / "assets" / "logo.svg"), size="large")

st.navigation([
    st.Page("views/home.py", title="Home", icon="🏠", default=True),
    st.Page("views/scrape.py", title="Scrape data", icon="🚀"),
    st.Page("views/dashboard.py", title="Dashboard", icon="📊"),
    st.Page("views/raw.py", title="Raw data", icon="📥"),
    st.Page("views/evaluation.py", title="Evaluation", icon="📝"),
]).run()
