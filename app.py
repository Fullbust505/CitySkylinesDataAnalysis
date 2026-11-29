import streamlit as st

st.set_page_config(
    page_title="ClairCity: Skylines Data Analysis",
    layout="wide",
)

# pages are listed in the order i want people to read them.
# to add a page: create the file in pages folder and add a st.Page line here.
pages = [
    st.Page("pages/home.py", title="Home", icon=":material/home:", default=True),
    st.Page("pages/overview.py", title="Overview", icon=":material/menu_book:"),
]

nav = st.navigation(pages)

with st.sidebar:
    st.caption("ClairCity: Skylines game data analysis")
    st.caption("Data: [EU Open Data](https://data.europa.eu/data/datasets/oai-zenodo-org-4310126?locale=en)")

nav.run()
