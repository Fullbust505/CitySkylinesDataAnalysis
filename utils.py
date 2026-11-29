import json

import pandas as pd
import streamlit as st

DATA_PATH = "./data/Skylines_GameData_clean.xlsx"
SHEET_NAME = "Skylines_GameData_clean"
MAP_PATH = "./variable_map.json"


@st.cache_data(show_spinner="Loading game data...")
def load_data() -> pd.DataFrame:
    """Reads the cleaned dataset once and keeps it in cache for every page."""
    return pd.read_excel(DATA_PATH, sheet_name=SHEET_NAME)


@st.cache_data
def load_maps() -> dict:
    """Reads the number -> description maps built in tests.ipynb."""
    with open(MAP_PATH, "r") as file:
        return json.load(file)


def page_footer(prev_page: tuple | None = None, next_page: tuple | None = None):
    """Shows 'previous' / 'next' links at the bottom of a page.

    Args:
        prev_page (tuple): (path, label) of the previous page, or None
        next_page (tuple): (path, label) of the next page, or None
    """
    st.divider()
    left, _, right = st.columns([2, 3, 2])
    if prev_page:
        path, label = prev_page
        left.page_link(path, label=f"Back: {label}", icon=":material/arrow_back:")
    if next_page:
        path, label = next_page
        right.page_link(path, label=f"Next: {label}", icon=":material/arrow_forward:")
