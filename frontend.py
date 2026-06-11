import streamlit as st
import pandas as pd

df_2022 = pd.read_csv("local_world_cup_matrix.csv")
df_2026 = pd.read_csv("world_cup_odds.csv")


st.title("Simulating the 2026 World Cup: A Data-Driven Journey")
st.text("Current Odds")
st.dataframe(df_2026)

st.text("Previous Odds")
st.dataframe(df_2022)