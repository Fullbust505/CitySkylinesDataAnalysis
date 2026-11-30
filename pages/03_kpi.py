import altair as alt
import pandas as pd
import streamlit as st

from utils import AGE_ORDER, STATS, decode, load_data, page_footer

st.title(":material/bar_chart: KPI")

st.write(
    "Before digging into the decisions themselves, let's get a feel for the data : who plays, "
    "what they decide, and how the six city stats behave. Hover any chart to see the exact numbers."
)

BLUE = "#1f77b4"

df = load_data()

# column name -> stat name, e.g. "env_after_policy" -> "Environment"
AFTER_COLS = {f"{prefix}_after_policy": name for prefix, name in STATS.items()}


def heatmap(table: pd.DataFrame, x: str, y: str, value: str, limit: float):
    """
    Red (negative) to blue (positive) grid, with the value written in each cell.
    Rows and columns keep the order they have in the table.
    """
    base = alt.Chart(table).encode(
        x=alt.X(f"{x}:N", sort=None, title=None, axis=alt.Axis(labelAngle=0)),
        y=alt.Y(f"{y}:N", sort=None, title=None),
    )
    cells = base.mark_rect().encode(
        color=alt.Color(f"{value}:Q", scale=alt.Scale(scheme="redblue", domain=[-limit, limit])),
        tooltip=[x, y, value],
    )
    # white text on the dark cells, black on the light ones
    numbers = base.mark_text().encode(
        text=f"{value}:Q",
        color=alt.condition(f"abs(datum['{value}']) > {limit / 2}", alt.value("white"), alt.value("black")),
    )
    return (cells + numbers).properties(height=350)


# city filter (filters the whole page)

city_names = decode(df["CITY"], "CITY")
all_cities = sorted(city_names.unique())
chosen_cities = st.pills(
    "Filter by city played", all_cities, selection_mode="multi", default=all_cities
)
if not chosen_cities:
    st.info("No city selected, showing every city.")
    chosen_cities = all_cities
data = df[city_names.isin(chosen_cities)]


## players info

st.header("Who are the players ?")

# age, gender and expertise never change for a player, so we keep one row per player
players = data.drop_duplicates("anon_id")
st.caption(f"{len(players):,} players in the selected cities.")

left, right = st.columns(2)

with left:
    st.subheader("Age")
    # recall that decode sends back a Series not a Dataframe
    age = (decode(players["AGE"], "AGE").value_counts()
           .reindex(AGE_ORDER, fill_value=0)
           .rename_axis("Age").reset_index(name="Players"))
    # sort=False keeps the age order instead of sorting the bars
    st.bar_chart(age, x="Age", y="Players", color=BLUE, horizontal=True, sort=False)

    st.subheader("Expertise level")
    expertise = (players["EXPERTISE"].astype(str).value_counts().sort_index()
                 .rename_axis("Level").reset_index(name="Players"))
    st.bar_chart(expertise, x="Level", y="Players", color=BLUE, horizontal=True, sort=False)

with right:
    st.subheader("Gender")
    gender = (decode(players["GENDER"], "GENDER").value_counts()
              .rename_axis("Gender").reset_index(name="Players"))
    st.bar_chart(gender, x="Gender", y="Players", color=BLUE, horizontal=True, sort="-Players")

    st.subheader("City played")
    # a player can play several cities, so we count unique players in each city
    cities = (data.groupby(decode(data["CITY"], "CITY"))["anon_id"].nunique()
              .rename_axis("City").reset_index(name="Players"))
    st.bar_chart(cities, x="City", y="Players", color=BLUE, horizontal=True, sort="-Players")


## decisions info

st.header("What do they decide ?")

types = decode(data["TYPE"], "TYPE").value_counts(normalize=True)
col1, col2, col3 = st.columns(3)
col1.metric("Decisions taken", f"{len(data):,}", border=True)
col2.metric("Ideas", f"{types.get('IDEA', 0):.0%}", border=True)
col3.metric("Policies", f"{types.get('POLICY', 0):.0%}", border=True)

st.subheader("Decisions by area")
areas = (decode(data["AREA"], "AREA").value_counts()
         .rename_axis("Area").reset_index(name="Decisions"))
st.bar_chart(areas, x="Area", y="Decisions", color=BLUE, horizontal=True, sort="-Decisions")


# city stats

st.header("How do the city stats look ?")

st.write(
    "Each stat goes from 0 to 100. Here is how often each score shows up after a decision."
)

for column, (stat_col, name) in zip(st.columns(4), AFTER_COLS.items()):
    # we count the scores in groups of 5 here, so the browser doesn't receive 135 000 rows
    groups = (data[stat_col] // 5 * 5).clip(upper=95)  # a score of 100 goes in the 95-100 group
    histogram = groups.value_counts().sort_index().rename_axis("From").reset_index(name="Decisions")
    histogram["Score"] = histogram["From"].astype(str) + "-" + (histogram["From"] + 5).astype(str)
    with column:
        st.markdown(f"**{name}**")
        st.bar_chart(histogram, x="Score", y="Decisions", color=BLUE, sort=False, height=250)

st.subheader("Average stats over the years")

MAX_YEAR = 25
st.write(
    f"How the average city evolves as the game goes on. We stop at year {MAX_YEAR} : "
    "95% of the decisions happen before it, and after that only a few games are left, "
    "so the averages get noisy."
)

recent = data[data["YEAR"] <= MAX_YEAR]
yearly = (recent.groupby("YEAR")[list(AFTER_COLS)].mean()
          .rename(columns=AFTER_COLS).round(1).reset_index().rename(columns={"YEAR": "Year"}))

for column, name in zip(st.columns(4), STATS.values()):
    with column:
        st.markdown(f"**{name}**")
        st.line_chart(yearly, x="Year", y=name, color=BLUE, height=250)

st.write("Number of games still running each year, to keep in mind when reading the charts above :")
games = recent.groupby("YEAR")["game"].nunique().reset_index(name="Games").rename(columns={"YEAR": "Year"})
games["Year"] = games["Year"].astype(str)  # one bar per year
st.bar_chart(games, x="Year", y="Games", color=BLUE, sort=False, height=250)


# correlation

st.header("Correlation matrix")

st.write(
    "How the numeric columns move together : the closer to 1 means they always go up together, "
    "the closer to -1 means one goes up when the other goes down, 0 means no link. Columns like " \
    "City or Age are left out : their numbers are just labels from the mapping, so a correlation " \
    "on them would mean nothing."
)

CORR_COLS = {"YEAR": "Year", "EXPERTISE": "Expertise", **AFTER_COLS}
corr = data[list(CORR_COLS)].rename(columns=CORR_COLS).corr().round(2)
corr_long = corr.rename_axis("Row").reset_index().melt("Row", var_name="Column", value_name="Correlation")
st.altair_chart(heatmap(corr_long, "Column", "Row", "Correlation", limit=1))


# what a decision changes

st.header("What changes after a decision ?")

st.write(
    "For each area, the average change of every stat (after minus before) during the year a "
    "decision of that area was taken. Blue means the stat went up, red means it went down."
)

area_names = decode(data["AREA"], "AREA")
changes = pd.DataFrame({
    name: data[f"{prefix}_after_policy"] - data[f"{prefix}_before_policy"]
    for prefix, name in STATS.items()
})
area_counts = area_names.value_counts()
kept_areas = area_counts[area_counts >= 100].index
left_out = [area for area in area_counts.index if area not in kept_areas]

impact = changes.groupby(area_names).mean().loc[kept_areas].round(2)
impact_long = impact.rename_axis("Area").reset_index().melt("Area", var_name="Stat", value_name="Change")
biggest = max(impact_long["Change"].abs().max(), 0.1)  # same scale on both sides, so 0 stays white
st.altair_chart(heatmap(impact_long, "Stat", "Area", "Change", limit=biggest))
if left_out:
    st.caption(f"Left out because they have fewer than 100 decisions : {', '.join(left_out)}.")

page_footer(prev_page=("pages/02_cleaning.py", "Cleaning"), next_page=("pages/04_analysis.py", "Analysis"))
