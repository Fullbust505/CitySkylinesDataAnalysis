import streamlit as st

st.set_page_config(
    page_title="ClairCity: Skylines Data Analysis",
    layout="wide",
)

# pages are listed in the order i want people to read them.
# to add a page: create the file in pages folder and add a st.Page line here.
pages = [
    st.Page("pages/00_home.py", title="Home", icon=":material/home:", default=True),
    st.Page("pages/01_overview.py", title="Overview", icon=":material/menu_book:"),
    st.Page("pages/02_cleaning.py", title="Cleaning", icon=":material/brush:"),
    st.Page("pages/03_kpi.py", title="KPI", icon=":material/bar_chart:"),
    st.Page("pages/04_analysis.py", title="Analysis", icon=":material/insights:"),
    st.Page("pages/05_conclusion.py", title="Conclusion", icon=":material/flag:"),
]
# icons are from https://fonts.google.com/icons?icon.set=Material+Symbols

nav = st.navigation(pages)

with st.sidebar:
    st.caption("ClairCity: Skylines game data analysis")
    st.caption("Data: [EU Open Data](https://data.europa.eu/data/datasets/oai-zenodo-org-4310126?locale=en)")

nav.run()
