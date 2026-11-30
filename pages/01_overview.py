import streamlit as st

from utils import page_footer

st.title(":material/menu_book: Overview")

st.header("The game")

st.write(
    "Before even starting our work, we need to understand what we will work with. "
    "**ClairCity: Skylines** is a modern city simulation mobile game available on the App Store. The pitch is as follows : " \
    "Visit areas representing environment, economy, health, and satisfaction. " \
    "Collect ideas for city policies that you think sound good, then visit city hall to turn them into law." \
    "Policies you create will have consequences for your city and citizens, and you must unlock a clean-air future in less than fifty years. "
    "But be careful! If your city goes bankrupt, gets too polluted or if your citizens get too unwell or unhappy with their lot in life it’ll be game over!" \
    "The app is available for download for each of our five partner cities: Amsterdam, Aveiro, Bristol, Ljubljana and Sosnowiec."
)

st.write(
    "In short, it's a rip-off of City: Skylines, but for mobile addicts. And I'm fine with it." \
    " I don't have a single care in the world for city simulation games, simply because I'm not a big" \
    " fan of them, but if people enjoy it, that's what matters."
    )

st.header("The data")

st.write(
    "This data can be found in the EU open repository. It followed a bunch of players across their "
    "playthroughs, and recorded, after each in-game year, what decision they took and how it "
    "influenced their city's stats, which are :"
)

stat1, stat2, stat3, stat4 = st.columns(4)
stat1.info("**Environment**")
stat2.info("**Health**")
stat3.info("**Satisfaction**")
stat4.info("**Economy**")

st.write(
    "Additional information is known about the users, such as their age range and their location, "
    "but also their session id, which can tell us a lot of things."
)

st.link_button("See the dataset", "https://data.europa.eu/data/datasets/oai-zenodo-org-4310126?locale=en", icon=":material/open_in_new:")

st.header("What we are looking for")

st.write(
    "We, civilians, tend to react strongly when observing politicians :"
)
st.markdown(
    "> *'I can definitely do better than them'*, *'He is just a show-off'*, "
    "*'She doesn't understand the real issues the people have !'*"
)
st.write(
    "Maybe today's the day to prove this theory. Of course, not all players, if not none of them, "
    "have a degree in political science, but maybe we can try to see through the eyes of civilians what "
    "their real preoccupations are. Eventually, we can also learn about gaming tendencies across age "
    "ranges, or even countries."
)

st.write("Let's answer all these questions through this analysis !")

page_footer(prev_page=("pages/00_home.py", "Home"), next_page=("pages/02_cleaning.py", "Cleaning"))
