import streamlit as st
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("tennis.db")

# Load data
df = pd.read_sql("SELECT * FROM tournaments", conn)

st.title("🎾 Tennis Tournaments Dashboard")

# Dropdown filter
category = st.selectbox("Select Category", df["category"].unique())

filtered_df = df[df["category"] == category]

st.subheader("Tournament List")
st.dataframe(filtered_df)

st.subheader("Tournament Count")
st.bar_chart(filtered_df["name"].value_counts())