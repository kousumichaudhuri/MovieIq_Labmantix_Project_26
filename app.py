
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="MovieIQ Analytics",
    page_icon="🎬",
    layout="wide"
)

# ----------------------------------
# DATA LOADING
# ----------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("movieiq_analytical_dataset.csv")

df = load_data()

# ----------------------------------
# HEADER
# ----------------------------------

st.title("🎬 MovieIQ Analytics")
st.subheader("Movie Financial Intelligence & Analytics")

st.markdown(
    "An interactive platform exploring movie financial "
    "performance, market trends and business insights."
)

st.divider()

# ----------------------------------
# SIDEBAR FILTER
# ----------------------------------

st.sidebar.header("Dashboard Filters")

if "genre" in df.columns:
    genres = ["All"] + sorted(df["genre"].dropna().unique().tolist())
    selected_genre = st.sidebar.selectbox("Select Genre", genres)

    if selected_genre != "All":
        filtered_df = df[df["genre"] == selected_genre]
    else:
        filtered_df = df.copy()
else:
    filtered_df = df.copy()

# ----------------------------------
# EXECUTIVE OVERVIEW
# ----------------------------------

st.header("Executive Overview")

total_movies = len(filtered_df)
avg_budget = filtered_df["budget"].mean()
avg_revenue = filtered_df["revenue"].mean()
success_rate = (
    filtered_df["financial_success"].mean() * 100
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Movies Analysed", f"{total_movies:,}")
col2.metric("Average Budget", f"${avg_budget:,.0f}")
col3.metric("Average Revenue", f"${avg_revenue:,.0f}")
col4.metric("Financial Success Rate", f"{success_rate:.1f}%")

st.divider()

# ----------------------------------
# DATASET EXPLORATION
# ----------------------------------

st.header("Dataset Exploration")

st.caption(f"Showing {len(filtered_df):,} movie records")

st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)
