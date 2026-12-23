
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ==========================================
# MOVIEIQ - FINANCIAL INTELLIGENCE DASHBOARD
# ==========================================

st.set_page_config(
    page_title="MovieIQ | Financial Intelligence",
    page_icon="🎬",
    layout="wide"
)

# ==========================================
# CUSTOM STYLING
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #F4F8FD 0%, #FFFFFF 45%);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    color: #163A63;
    font-weight: 800;
}

h2, h3 {
    color: #245B91;
}

div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #FFFFFF, #EAF3FC);
    border: 1px solid #D5E5F5;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(30, 80, 130, 0.06);
}

div[data-testid="stMetricLabel"] {
    color: #476581;
}

div[data-testid="stMetricValue"] {
    color: #163A63;
    font-weight: 700;
}

section[data-testid="stSidebar"] {
    background-color: #EDF4FB;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #D5E5F5;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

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

st.title("🎬 MovieIQ")
st.subheader("Movie Financial Intelligence & Analytics")

st.markdown("""
**Turning Movie Data into Business Insights**

An interactive financial analytics platform exploring
movie investment, revenue performance and financial success.
""")

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("MOVIEIQ")
st.sidebar.caption("Financial Intelligence Dashboard")

st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

genres = ["All"] + sorted(
    df["genre_clean"].dropna().unique().tolist()
)

selected_genre = st.sidebar.selectbox(
    "Select Movie Genre",
    genres
)

if selected_genre != "All":
    filtered_df = df[
        df["genre_clean"] == selected_genre
    ].copy()
else:
    filtered_df = df.copy()

st.sidebar.divider()

st.sidebar.caption(
    "Data Source: MovieIQ Analytical Dataset"
)

# ==========================================
# EXECUTIVE OVERVIEW
# ==========================================

st.header("01 | Executive Overview")

total_movies = len(filtered_df)
avg_budget = filtered_df["budget"].mean()
avg_revenue = filtered_df["revenue"].mean()

success_rate = (
    filtered_df["financial_success"].mean() * 100
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Movies Analysed", f"{total_movies:,}")
col2.metric("Average Production Budget", f"${avg_budget:,.0f}")
col3.metric("Average Revenue", f"${avg_revenue:,.0f}")
col4.metric("Financial Success Rate", f"{success_rate:.1f}%")

st.caption(
    "KPIs dynamically update according to the selected genre."
)

st.divider()

# ==========================================
# FINANCIAL PERFORMANCE
# ==========================================

st.header("02 | Financial Performance Analysis")

st.subheader("Production Budget vs Revenue")

fig_scatter = px.scatter(
    filtered_df,
    x="budget",
    y="revenue",
    color="financial_success",
    hover_data=["title", "genre_clean"],
    labels={
        "budget": "Production Budget ($)",
        "revenue": "Revenue ($)",
        "financial_success": "Financial Success",
        "genre_clean": "Genre"
    },
    color_discrete_map={
        True: "#2878B5",
        False: "#A9CBE8"
    },
    title="Relationship Between Production Investment and Revenue"
)

fig_scatter.update_layout(
    template="plotly_white",
    height=480,
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF"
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
    color="revenue",
    color_continuous_scale=[
        "#DCEAF7",
        "#8AB8E0",
        "#2878B5",
        "#163A63"
    ],
    title="Average Revenue Across Movie Genres",
    labels={
        "genre_clean": "Movie Genre",
        "revenue": "Average Revenue ($)"
    }
)

fig_genre.update_layout(
    template="plotly_white",
    height=430,
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF"
)

st.plotly_chart(fig_genre, use_container_width=True)

st.divider()

# ==========================================
# FINANCIAL SUCCESS ANALYSIS
# ==========================================

st.header("03 | Financial Success Analysis")

st.markdown(
    "Examining the distribution of movies whose revenue "
    "exceeded their production budget."
)

success_counts = (
    filtered_df["financial_success"]
    .value_counts()
    .reindex([True, False], fill_value=0)
    .rename_axis("Financial Status")
    .reset_index(name="Movie Count")
)

success_counts["Financial Status"] = (
    success_counts["Financial Status"].map({
        True: "Successful",
        False: "Unsuccessful"
    })
)

fig_success = px.pie(
    success_counts,
    names="Financial Status",
    values="Movie Count",
    hole=0.58,
    color="Financial Status",
    color_discrete_map={
        "Successful": "#2878B5",
        "Unsuccessful": "#C5DDF2"
    },
    title="Financial Success Distribution"
)

fig_success.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

fig_success.update_layout(
    template="plotly_white",
    height=420
)

st.plotly_chart(fig_success, use_container_width=True)

col1, col2 = st.columns(2)

col1.metric(
    "Successful Movies",
    f"{(filtered_df['financial_success'] == True).sum():,}"
)

col2.metric(
    "Unsuccessful Movies",
    f"{(filtered_df['financial_success'] == False).sum():,}"
)

st.info(
    "Financial success is defined as revenue exceeding "
    "production budget. It does not represent actual net profit."
)

st.divider()

# ==========================================
# ANALYTICAL FINDINGS
# ==========================================

st.header("04 | Key Analytical Findings")

st.markdown(
    "The following findings are from the completed "
    "full-dataset analytical study."
)

insight1, insight2 = st.columns(2)

with insight1:
    st.markdown("### Investment & Revenue")
    st.metric("Budget-Revenue Correlation", "0.7598")
    st.write(
        "Production budget demonstrates a strong positive "
        "relationship with movie revenue."
    )

with insight2:
    st.markdown("### Predictive Relationship")
    st.metric("Regression R-squared", "0.5774")
    st.write(
        "The regression model explains approximately "
        "57.74% of the observed revenue variation."
    )

insight3, insight4 = st.columns(2)

with insight3:
    st.markdown("### Audience Popularity")
    st.metric("Popularity-Revenue Correlation", "0.0141")
    st.write(
        "Popularity has an almost negligible linear "
        "relationship with revenue in this dataset."
    )

with insight4:
    st.markdown("### Audience Ratings")
    st.metric("Rating-Revenue Correlation", "-0.0052")
    st.write(
        "Audience ratings show almost no linear "
        "relationship with revenue."
    )

st.caption(
    "These analytical findings describe the complete dataset "
    "and remain unchanged when genre filters are applied."
)

st.divider()

# ==========================================
# DATASET EXPLORATION
# ==========================================

st.header("05 | Dataset Exploration")

st.write(
    f"Records available under current filter: "
    f"**{len(filtered_df):,}**"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    "⬇ Download Filtered Dataset",
    data=csv_data,
    file_name="MovieIQ_filtered_dataset.csv",
    mime="text/csv"
)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style='text-align:center; color:#52708E;'>
        <b>MOVIEIQ</b> | Movie Financial Intelligence & Analytics
        <br>
        Python • Pandas • Plotly • Streamlit • Scikit-learn
        <br>
        <small>Interactive Business Intelligence Project</small>
    </div>
    """,
    unsafe_allow_html=True
)
