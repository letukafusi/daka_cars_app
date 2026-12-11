import streamlit as st
import streamlit.components.v1 as components

from config import GFORM_URL, KOBO_URL
from core import ui

ui.header("📝 Evaluation", "Your feedback matters — pick the form you prefer.")
a, b = st.columns(2, gap="large")
with a:
    ui.card("🧰", "Kobo form", "Answer the evaluation questionnaire on KoboToolbox.", "cyan")
    st.link_button("Open Kobo form", KOBO_URL, type="primary", use_container_width=True)
with b:
    ui.card("📋", "Google Form", "Answer the same questionnaire on Google Forms.", "amber")
    st.link_button("Open Google Form", GFORM_URL, type="primary", use_container_width=True)

with st.expander("Or fill the Google Form right here"):
    components.iframe(GFORM_URL + ("&" if "?" in GFORM_URL else "?") + "embedded=true", height=700, scrolling=True)
