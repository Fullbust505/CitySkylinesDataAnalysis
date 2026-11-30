import streamlit as st

from utils import load_data, page_footer

st.title(":material/brush: Cleaning")

st.write(
    "You can find all the code used for the cleaning process inside the jupyter notebook."
)

st.header("Manage missing values")

st.write(
    "As we browse through the dataset, we notice that 37 596 entries have missing" \
    " values in their stats columns (environment, health,...). Without them, the wole" \
    " purpose of the analysis falls to the ground, and with more than 150 000 records," \
    " we can drop them without feeling to much guilt. We could've, maybe, used" \
    " machine learning model to learn from other records, and then fill the gaps, but it" \
    " would have been a painful process. The option of filling the missing values with" \
    " the mean or standard deviation of other values was not a good idea, as there was way" \
    " too many of them, and it would change radically the meaning of our data."
)

st.header("Mapping variables")

st.write(
    "We have tons of variables that are simply plain text, ranging from sessions ids, to desription of options. " \
    "Whilst description of options are long, we can create a dictionnary to map the option number to its description, " \
    "save it in a file and re access it later." \
    "Naturally, the same logic applies to the variables like Location, City, Gender, Age, Area and Type, where the number is generated. " \
    "The best format to register this information should be a JSON."
)

st.write(
    "In the end, we obtain a new excel full of numbers that can be mapped to their original value."
    " You may take a look at the result below."
)

st.dataframe(load_data().head())

page_footer(prev_page=("pages/01_overview.py", "Overview"), next_page=("pages/03_kpi.py", "KPI"))