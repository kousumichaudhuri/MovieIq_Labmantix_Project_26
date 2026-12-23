
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ==========================================
# MOVIEIQ ANALYTICS DASHBOARD
# ==========================================

st.set_page_config(
    page_title="MovieIQ Analytics",
    page_icon="🎬",
    layout="wide"
)

# ==========================================
# DATA LOADING
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("movieiq_analytical_dataset.csv")

df = load_data()

# ==========================================
# HEADER
# ==========================================

st.title("🎬 MovieIQ Analytics")
st.subheader("Movie Financial Intelligence & Analytics")

st.markdown(
    "An interactive platform exploring movie financial "
    "performance, market trends and business insights."
)

st.divider()

# ==========================================
# SIDEBAR FILTER
# ==========================================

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

# ==========================================
# EXECUTIVE OVERVIEW
# ==========================================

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

# ==========================================
# FINANCIAL PERFORMANCE
# ==========================================

st.header("Financial Performance Analysis")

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

st.plotly_chart(fig_scatter, use_container_width=True)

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

st.plotly_chart(fig_genre, use_container_width=True)

st.divider()

# ==========================================
# FINANCIAL SUCCESS ANALYSIS
# ==========================================

st.header("Financial Success Analysis")

st.markdown(
    "Distribution of movies based on whether "
    "their revenue exceeded their production budget."
)

success_counts = (
    filtered_df["financial_success"]
    .value_counts()
    .reindex([True, False], fill_value=0)
    .rename_axis("Financial Status")
    .reset_index(name="Movie Count")
)

success_counts["Financial Status"] = (
    success_counts["Financial Status"]
    .map({
        True: "Successful",
        False: "Unsuccessful"
    })
)

fig_success = px.pie(
    success_counts,
    names="Financial Status",
    values="Movie Count",
    hole=0.55,
    title="Financial Success Distribution",
    color="Financial Status",
    color_discrete_map={
        "Successful": "#2878B5",
        "Unsuccessful": "#A9CBE8"
    }
)

fig_success.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

fig_success.update_layout(
    template="plotly_white",
    height=450
)

st.plotly_chart(fig_success, use_container_width=True)

# SUCCESS METRICS

success_col1, success_col2 = st.columns(2)

successful_movies = int(
    (filtered_df["financial_success"] == True).sum()
)

unsuccessful_movies = int(
    (filtered_df["financial_success"] == False).sum()
)

success_col1.metric(
    "Successful Movies",
    f"{successful_movies:,}"
)

success_col2.metric(
    "Unsuccessful Movies",
    f"{unsuccessful_movies:,}"
)

st.caption(
    "Note: Financial success is defined as revenue exceeding "
    "production budget. This does not represent net profit."
)

st.divider()

# ==========================================
# DATASET EXPLORATION
# ==========================================

st.header("Dataset Exploration")

st.caption(
    f"Displaying {len(filtered_df):,} records "
    "based on the selected genre filter."
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# DOWNLOAD FILTERED DATA

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset",
    data=csv_data,
    file_name="MovieIQ_filtered_dataset.csv",
    mime="text/csv"
)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "MovieIQ | Movie Financial Intelligence & Analytics | "
    "Python • Streamlit • Plotly"
)
