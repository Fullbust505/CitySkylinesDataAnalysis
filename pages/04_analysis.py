import streamlit as st
import pandas as pd

from utils import (AGE_ORDER,
                   STATS,
                   decode,
                   load_data,
                   page_footer,
                   BLUE,
                   RED)


st.title(":material/insights: Analysis")

df = load_data()

# age, gender and expertise never change for a player, so we keep one row per player
players = df.drop_duplicates("anon_id")
genders_name = decode(players["GENDER"], "GENDER")

st.header("Understanding the players")

st.write("Before even talking about the game itself, we need to know who played it.")


# age

st.subheader("The Age")

text, chart = st.columns([3, 2], gap="large")

with text:
    st.write(
        "Across every city, the most common playerbase was the 16 to 24 years olds. " \
        "Coming strong behind were the 25 to 34 years old, and third place was " \
        "contested by 13-15 years old and 35-49 years old. Players who played in Sosnowiec " \
        "and Amsterdam were the 25-34, whilst the rest of the time it was pretty even. " \
        "Lastly, the eldest come as expected on the podium, finishing naturally by the 65+."
    )
    st.write(
        "This result could have been expected, as 'gamers' such as I tend to " \
        "have grown up with video games in hand. The study could be redone in 2050, " \
        "in a time where more and more people play across all age ranges."
    )

with chart:
    age = (decode(players["AGE"], "AGE").value_counts()
           .reindex(AGE_ORDER, fill_value=0)
           .rename_axis("Age").reset_index(name="Players"))
    st.bar_chart(age, x="Age", y="Players", color=BLUE, horizontal=True, sort=False, height=250)


# gender

st.subheader("The Gender")

text, chart = st.columns([3, 2], gap="large")

with text:
    st.write(
        "Naturally, more men were expected, as video games started out being portrayed for boys rather " \
        "than girls. This stereotype however is shifting, as we can see nowadays the emergence " \
        "of more games directed by women and representing women for what they are. Mobile games " \
        "however tend to lack such refinement, so they are bound to stereotypes."
    )

with chart:
    gender = (genders_name.value_counts()
              .rename_axis("Gender").reset_index(name="Players"))
    st.bar_chart(gender, x="Gender", y="Players", color=BLUE, horizontal=True, sort="-Players", height=200)


# expertise repartition over genders

st.subheader("Player Level")

st.write(
    "As this stat has been ranked by the players themselves to gauge their affinity " \
    "with video games in general, it is hard to even deduce something out of this variable. " \
    "The correlation matrix shows it perfectly : whether the level is estimated high or low, " \
    "it is not correlated to the decisions taken."
)

st.write("Nonetheless, we can understand the level of confidence each gender has.")

duo = players[genders_name.isin(["Male", "Female"])]

# one row per expertise level, one column per gender, values in % of that gender
expertise = (pd.crosstab(duo["EXPERTISE"], genders_name[duo.index], normalize="columns") * 100).round(1)
expertise.index = expertise.index.astype(str)  # levels as labels, not numbers

st.bar_chart(expertise, y=["Male", "Female"], color=[BLUE, RED], stack=False,
             x_label="Expertise level", y_label="% of players", height=300)

st.write(
    "Oddly, women tend to rate themselves on higher levels than men. This can " \
    "be explained by the fact that perhaps more women play city simulators " \
    "(the infamous The Sims game comes to mind, " \
    "[see this article](https://gamerant.com/sims-4-players-majority-young-women/)). " \
    "Lastly, we can see that the average player places themselves at level 1 or 2."
)


# age and decisions

st.header("Age and decisions")

st.write(
    "Now that we know who played, the real question : does age change the way you rule a city ? " \
    "Do teenagers burn everything down while their parents plant trees ? Let's find out."
)

ages = decode(df["AGE"], "AGE")
areas = decode(df["AREA"], "AREA")


# what they pick

st.subheader("Where they spend their decisions")

st.write(
    "First surprise : every age range spends its decisions in pretty much the same way. " \
    "Around a third of them go to the Townhall, the rest is shared almost evenly between " \
    "Economy, Environment, Satisfaction and Health. Landmarks are so rare they don't even " \
    "show up. Whether you are 14 or 60, the game puts you in front of the same kind of problems."
)

area_share = (pd.crosstab(ages, areas, normalize="index") * 100).reindex(AGE_ORDER)
area_share = area_share.drop(columns="Landmark")  # less than 0.1 % of the decisions
st.dataframe(area_share.style.format("{:.0f} %"))


# green or not green

st.subheader("Green or not green ?")

st.write(
    "So the areas are the same, but the choices inside them might not be. Looking closely at " \
    "the options, they come in pairs : a 'clean' one, and its exact opposite. For instance " \
    "'Plant more trees' comes with 'Remove hedges and widen roads', and 'More reliable and " \
    "affordable bus services' with 'Do not improve bus services in the city'. In the mapping, " \
    "the clean options have an ID up to 252, and their opposite is the same ID + 256."
)

st.write(
    "This gives us a nice way to measure things : when a player is offered both kinds of " \
    "options, how often do they go for the clean one ?"
)

# an option with an ID up to 252 is a "clean" one, the opposite has the same ID + 256
CLEAN_MAX_ID = 252

options = df[["OPTION_1_ID", "OPTION_2_ID", "OPTION_3_ID", "OPTION_4_ID"]]
clean_offered = (options <= CLEAN_MAX_ID).sum(axis=1)
n_offered = options.notna().sum(axis=1)  # options 3 and 4 are not always offered
both_offered = (clean_offered > 0) & (clean_offered < n_offered)

choices = pd.DataFrame({
    "Age": ages,
    "Area": areas,
    "Clean choices": df["CHOSEN_ID"] <= CLEAN_MAX_ID,
    # what we would get by picking an option at random
    "Random pick": clean_offered / n_offered,
})[both_offered]

clean_by_age = (choices.groupby("Age")[["Clean choices", "Random pick"]].mean() * 100).round(1).reindex(AGE_ORDER)

st.bar_chart(clean_by_age, y=["Clean choices", "Random pick"], color=[BLUE, RED], stack=False,
             x_label="Age", y_label="% of clean options picked", height=300)

st.write(
    f"And here we go : the older the player, the greener the city. The 13-15 years old pick the " \
    f"clean option {clean_by_age.loc['13-15', 'Clean choices']:.0f} % of the time, and it goes up " \
    f"steadily to {clean_by_age.loc['50-64', 'Clean choices']:.0f} % for the 50-64. The red bars " \
    "show what we would get by clicking randomly : around 53 % for everyone, so it is not just luck " \
    "in the options each age range got."
)

st.write(
    "Perhaps the older players are simply the ones paying the bills, breathing the city air " \
    "and driving their kids to school every day, so these issues feel more real to them. As for " \
    "the teenagers, I can't blame them : who has never picked the worst option in a game just " \
    "to see what happens ?"
)

st.write(
    f"The 65+ break the trend and fall back to {clean_by_age.loc['65+', 'Clean choices']:.0f} %, " \
    "but they are only 40 players, so I would take this one with a pinch of salt."
)


# economy vs environment

st.subheader("The price of being green")

st.write(
    "Not all areas tell the same story though. Environment is green for everyone, but the " \
    "Economy area is where the generations really split."
)

clean_by_area = (pd.crosstab(choices["Age"], choices["Area"], values=choices["Clean choices"],
                             aggfunc="mean") * 100).round(1).reindex(AGE_ORDER)

st.bar_chart(clean_by_area, y=["Environment", "Economy"], color=[BLUE, RED], stack=False,
             x_label="Age", y_label="% of clean options picked", height=300)

st.write(
    f"In the Environment area, every age range picks the clean option at least " \
    f"{clean_by_area['Environment'].min():.0f} % of the time. In the Economy area however, the " \
    f"13-15 only do it {clean_by_area.loc['13-15', 'Economy']:.0f} % of the time, against " \
    f"{clean_by_area.loc['50-64', 'Economy']:.0f} % for the 50-64. My guess : the clean economic " \
    "options usually mean taxes and costs, and that's a much harder sell when you have never " \
    "seen a payslip. Saving a tree is easy, paying for it is another story."
)

page_footer(prev_page=("pages/03_kpi.py", "KPI"), next_page=("pages/05_conclusion.py", "Conclusion"))
