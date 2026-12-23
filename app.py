
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ----------------------------------
# MOVIEIQ ANALYTICS APPLICATION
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
    df = pd.read_csv("movieiq_analytical_dataset.csv")
    return df

df = load_data()

# ----------------------------------
# APPLICATION HEADER
# ----------------------------------
st.title("🎬 MovieIQ Analytics")
st.subheader("Turning Movie Data into Business Insights")

st.markdown("""
Welcome to MovieIQ — an interactive analytics
application exploring movie financial performance,
market trends and predictive insights.
""")

st.info(
    "Dashboard initialization successful. "
    "Analytical modules will be integrated next."
)

# ----------------------------------
# DATASET VALIDATION
# ----------------------------------

st.write("### Dataset Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Movies", f"{df.shape[0]:,}")

with col2:
    st.metric("Total Variables", df.shape[1])

st.write("### Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)

