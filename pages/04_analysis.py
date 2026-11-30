import streamlit as st

from utils import load_data, page_footer

st.title(":material/insights: Analysis")

df = load_data()

st.write("Coming soon.")

page_footer(prev_page=("pages/03_kpi.py", "KPI"))
