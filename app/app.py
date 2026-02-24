# ======================================
# Tourism Experience Analytics
# Main Streamlit App (FINAL – WORKING)
# ======================================

import streamlit as st

from db_connection import fetch_data
from dashboard import show_dashboard
from rating_prediction import show_rating_prediction
from visit_mode import show_visit_mode_prediction
from recommendation import show_recommendation
from data_loader import (
    load_models,
    detect_attraction_type_column,
    detect_attraction_type_encoder
)

# --------------------------------------
# PAGE CONFIG
# --------------------------------------
st.set_page_config(
    page_title="Tourism Experience Analytics",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Tourism Experience Analytics")
st.caption("Classification • Prediction • Recommendation System")

# --------------------------------------
# LOAD DATA (MYSQL)
# --------------------------------------
@st.cache_data
def load_mysql_data():
    return fetch_data("SELECT * FROM final_merged_data")

df = load_mysql_data()

# --------------------------------------
# LOAD MODELS
# --------------------------------------
models = load_models()
encoders = models["encoders"]
scaler = models["scaler"]

AT_COL = detect_attraction_type_column(df)
AT_ENCODER_KEY = detect_attraction_type_encoder(encoders)

# --------------------------------------
# SIDEBAR
# --------------------------------------
st.sidebar.title("🔍 Navigation")

section = st.sidebar.radio(
    "Select Section",
    [
        "Dashboard",
        "Rating Prediction",
        "Visit Mode Prediction",
        "Recommendation System"
    ]
)

# --------------------------------------
# ROUTING
# --------------------------------------
if section == "Dashboard":
    show_dashboard(df, AT_COL)

elif section == "Rating Prediction":
    show_rating_prediction(
        df,
        models["regression"],
        encoders,
        scaler,
        AT_ENCODER_KEY
    )

elif section == "Visit Mode Prediction":
    show_visit_mode_prediction(
        df,
        models["classification"],
        encoders,
        scaler,
        AT_ENCODER_KEY
    )

elif section == "Recommendation System":
    show_recommendation(df)

# --------------------------------------
# FOOTER
# --------------------------------------
st.markdown("---")
st.caption("Tourism Experience Analytics | Streamlit + MySQL")
