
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

genres = ["All"] + sorted(
    df["genre_clean"].dropna().unique().tolist()
)

selected_genre = st.sidebar.selectbox(
    "Select Genre",
    genres
)

if selected_genre != "All":
    filtered_df = df[
        df["genre_clean"] == selected_genre
    ].copy()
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
# FINANCIAL PERFORMANCE
# ----------------------------------

st.header("Financial Performance Analysis")

# BUDGET VS REVENUE

st.subheader("Production Budget vs Revenue")

fig_scatter = px.scatter(
    filtered_df,
    x="budget",
    y="revenue",
    color="financial_success",
    hover_data=["title", "genre_clean"],
    title="Production Budget vs Movie Revenue",
    labels={
        "budget": "Production Budget ($)",
        "revenue": "Revenue ($)",
        "financial_success": "Financial Success",
        "genre_clean": "Genre"
    },
    color_discrete_sequence=["#E07A5F", "#2A9D8F"]
)

fig_scatter.update_layout(
    template="plotly_white",
    height=500
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)

# AVERAGE REVENUE BY GENRE

st.subheader("Average Revenue by Genre")

genre_revenue = (
    filtered_df.groupby("genre_clean")["revenue"]
    .mean()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

fig_genre = px.bar(
    genre_revenue,
    x="genre_clean",
    y="revenue",
    title="Average Movie Revenue Across Genres",
    labels={
        "genre_clean": "Movie Genre",
        "revenue": "Average Revenue ($)"
    },
    color="revenue",
    color_continuous_scale="Blues"
)

fig_genre.update_layout(
    template="plotly_white",
    height=450
)

st.plotly_chart(
    fig_genre,
    use_container_width=True
)

# ----------------------------------
# DATASET EXPLORATION
# ----------------------------------

st.divider()

st.header("Dataset Exploration")

st.caption(
    f"Showing {len(filtered_df):,} movie records"
)

st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)
