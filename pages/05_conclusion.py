import streamlit as st

from utils import page_footer

st.title(":material/flag: Conclusion")


## what we learned

st.header("What we learned")

st.write(
    "Time to wrap things up. After all these charts, here is what the game data told us :"
)

st.markdown(
    "- **The players are young, and mostly men.** The 16-24 years old rule the playerbase, "
    "and the 65+ barely show up. No surprise for a mobile game.\n"
    "- **The expertise level says nothing.** Since the players rated themselves, it is not "
    "linked to anything they do in the game. At best, it tells us how confident they feel.\n"
    "- **Everyone faces the same problems.** Whatever their age, players spend their decisions "
    "in the same areas, with the Townhall taking the biggest share.\n"
    "- **The older the player, the greener the city.** When offered a clean option and its "
    "opposite, the 50-64 go for the clean one way more often than the 13-15.\n"
    "- **Being green is easy, paying for it is not.** Environment options are popular with every "
    "age range, but the Economy area is where the generations split."
)

st.write(
    "So, back to our first question : can civilians do better than politicians ? Well, I can't "
    "say for sure, but most of them would at least plant the tree. Whether they would vote the tax "
    "that pays for it is another story, and it seems to depend a lot on who already pays taxes."
)


## limits and further questions

st.header("What a better dataset could tell us")

st.write(
    "This data was a nice playground, but it has its limits, and it is only fair to point them "
    "out. Here is what I would love to have to push this analysis further."
)

st.subheader("Better questions")
st.write(
    "The player profile is very thin : an age range, a gender, a city, and a self-rated expertise "
    "that turned out to be useless. Asking for the job, the education level, or whether the player "
    "actually lives in the city they play would tell us way more about *why* they decide what "
    "they decide. A real gaming level (hours played per week, for instance) would also be more "
    "reliable than 'rate yourself from 1 to 5'."
)

st.subheader("More nuanced decisions")
st.write(
    "Most choices are black or white : a clean option, and its exact opposite. Nobody in real "
    "life has to pick between 'plant more trees' and 'remove hedges and widen roads'. Options with "
    "a middle ground, a budget to share between areas, or a cost shown before deciding would make "
    "the choices much closer to what a real mayor deals with, and much more interesting to study."
)

st.subheader("More players")
st.write(
    "A few thousand players is not bad, but once we split them by age, gender and city, some "
    "groups become tiny. The 65+ are the best example : only 40 of them, so every result about them "
    "is a guess at best. More players, and a better balance between the age ranges and genders, "
    "would let us trust every bar of every chart."
)

st.subheader("More cities")
st.write(
    "The game only covers a handful of European cities, which all share a pretty similar culture. "
    "Adding cities from other continents, or mixing big capitals with small towns, would let us see "
    "if being green is a European thing, or a human one."
)

st.subheader("A more realistic game")
st.write(
    "In the end, it is a game. The city stats follow rules written by the developers, not by "
    "reality, and a player knows that nothing bad happens if their city goes bankrupt. Some "
    "probably made choices just to see what happens (yeah it could have been me). Comparing the "
    "game with real data on these cities (air quality, budget, health) would tell us if the game "
    "rewards the right decisions in the first place."
)

st.subheader("Other stats to analyze")
st.write(
    "Even with this dataset, there are still plenty of questions I didn't have time to explore :"
)
st.markdown(
    "- Do men and women take different decisions, the same way the age ranges do ?\n"
    "- Does the game session change anything ? (Will a player change its tendencies from a session to another) \n"
    "- How do games end ? Which stat makes players lose the most, and how many reach the clean-air goal ? " \
    "According to the game description, you need to go 'until 50 years' but too few players reached this point in the game, " \
    "making me doubt the truth of this sentence. \n"
    "- Are ideas and policies chosen the same way, or do players change their mind when turning an "
    "idea into a law ?\n"
    "- Do players who play several games learn from their mistakes and get greener over time ?"
)

st.write(
    "Those questions could have been answered if I played the game in the first place but " \
    "since I don't have an Iphone, I was doomed right off the bat. Would I recommend the game ? " \
    "Nah, play Deadlock, it's better, and way less of a hassle."
)

page_footer(prev_page=("pages/04_analysis.py", "Analysis"), next_page=("pages/00_home.py", "Home"))
