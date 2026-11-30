import json
import os

import pandas as pd
import streamlit as st

DATA_PATH = "./data/Skylines_GameData_clean.xlsx"
SHEET_NAME = "Skylines_GameData_clean"
# fast copy of the excel, created automatically the first time (reading excel takes ~30s, this takes <1s)
PICKLE_PATH = "./data/Skylines_GameData_clean.pkl"
MAP_PATH = "./variable_map.json"
BLUE = "#1f77b4"
RED = "#d62728"


@st.cache_data(show_spinner="Loading game data...")

def _read_data(last_modified: float) -> pd.DataFrame:
    # last_modified is only there so the cache is refreshed when the excel file changes
    pickle_is_fresh = (
        os.path.exists(PICKLE_PATH)
        and os.path.getmtime(PICKLE_PATH) >= last_modified
    )
    if pickle_is_fresh:
        return pd.read_pickle(PICKLE_PATH)

    df = pd.read_excel(DATA_PATH, sheet_name=SHEET_NAME)
    df.to_pickle(PICKLE_PATH)
    return df


def load_data() -> pd.DataFrame:
    """
    Returns the cleaned dataset. 
    Replaces the pd.read_excel. The file is saved in streamlit cache
    if the excel file changes, the pickle is rebuilt automatically

    Yes i had to use Claude on this one cuz I didn't even know pickle was a thing, aren't you supposed to eat them in the first place ?
    """
    return _read_data(os.path.getmtime(DATA_PATH))


@st.cache_data
def load_maps() -> dict:
    """
    Reads the 'variable_map.json' file created in 'cleaning.ipynb'.
    Will be used later to decypher the results we have.
    """
    
    with open(MAP_PATH, "r") as file:
        return json.load(file)


def decode(series: pd.Series, name: str) -> pd.Series:
    """Turns a mapped column back into readable text, e.g. decode(df["CITY"], "CITY").

    Args:
        series (pd.Series): column full of numbers
        name (str): name of the map in variable_map.json
    
    Returns:
        pd.Series : the deciphered column with the mapped values
        (numbers became string)
    """
    # json keys are always strings, the column holds ints
    mapping = {int(key): value for key, value in load_maps()[name].items()}
    # all shall hail the map keyword that I wish I knew earlier
    return series.map(mapping)


# short column prefix -> name shown on charts
STATS = {
    "env": "Environment",
    "health": "Health",
    "satisf": "Satisfaction",
    "ecny": "Economy",
}

# the AGE map is in "first seen" order, this is the natural one
# one of the many downsides of my cleanign cuz I didn't bother to sort
AGE_ORDER = ["13-15", "16-24", "25-34", "35-49", "50-64", "65+"]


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
