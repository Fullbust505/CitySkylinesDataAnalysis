import streamlit as st

from utils import load_data, page_footer

st.title("ClairCity: Skylines Game Data Analysis")

st.write(
    "Welcome ! This app is dedicated to analysing a sample of game data gathered from "
    "**ClairCity: Skylines**. The game is all about taking decisions and understanding a city's needs."
)

st.write(
    "**The data may take a while to load. It is normal. Please wait a bit. Thank you for your" \
    " comprehension.**"
)

df = load_data()

st.subheader("The dataset at a glance")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Players", f"{df['anon_id'].nunique():,}", border=True)
col2.metric("Game sessions", f"{df['SESSION_ID'].nunique():,}", border=True)
col3.metric("Decisions recorded", f"{len(df):,}", border=True)
col4.metric("Cities", df["CITY"].nunique(), border=True)
# the ":," is used to put a comma after each 10^3

st.subheader("How to read this app")
st.write(
    "Use the sidebar to move between pages, or the links at the bottom of each page. "
    "I recommend following the order below, as each page builds on the previous one."
)

with st.container(border=True):
    st.page_link("pages/01_overview.py", label="**Overview**", icon=":material/menu_book:")
    st.caption("What the game is, where the data comes from, and what we are looking for.")

with st.container(border=True):
    st.page_link("pages/02_cleaning.py", label="**Cleaning**", icon=":material/brush:")
    st.caption("How the raw data was cleaned and prepared for the analysis.")

with st.container(border=True):
    st.page_link("pages/03_kpi.py", label="**KPI**", icon=":material/bar_chart:")
    st.caption("Who plays, what they decide, and how the city stats behave.")

with st.container(border=True):
    st.page_link("pages/04_analysis.py", label="**Analysis**", icon=":material/insights:")
    st.caption("Digging deeper into the players' decisions.")

with st.container(border=True):
    st.page_link("pages/05_conclusion.py", label="**Conclusion**", icon=":material/flag:")
    st.caption("What we learned, and what a better dataset could tell us.")

page_footer(next_page=("pages/01_overview.py", "Overview"))
