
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
