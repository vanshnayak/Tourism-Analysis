# ======================================
# Dashboard Section
# ======================================

import streamlit as st
import pandas as pd


def show_dashboard(df, AT_COL):
    """
    Dashboard section
    Parameters:
        df      : final merged dataframe
        AT_COL  : attraction type column name (string or None)
    """

    st.header("📊 Dashboard")

    # -------------------------------
    # KPI Metrics
    # -------------------------------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Users", df["UserId"].nunique())
    col2.metric("Total Attractions", df["AttractionId"].nunique())
    col3.metric("Average Rating", round(df["Rating"].mean(), 2))
    col4.metric("Visit Modes", df["VisitMode"].nunique())

    st.markdown("---")

    # -------------------------------
    # Rating Distribution
    # -------------------------------
    st.subheader("⭐ Rating Distribution")

    rating_counts = df["Rating"].value_counts().sort_index()
    st.bar_chart(rating_counts)

    # -------------------------------
    # Attraction Type Distribution
    # -------------------------------
    st.subheader("🏖️ Top Attraction Types")

    if AT_COL is not None:
        attraction_counts = df[AT_COL].value_counts().head(10)
        st.bar_chart(attraction_counts)
    else:
        st.warning("Attraction Type column not available in dataset.")

    st.markdown("---")

    # -------------------------------
    # Visit Mode Distribution
    # -------------------------------
    st.subheader("🧳 Visit Mode Distribution")

    visit_mode_counts = df["VisitMode"].value_counts()
    st.bar_chart(visit_mode_counts)

    # -------------------------------
    # Region-wise Rating (Optional Insight)
    # -------------------------------
    if "Region" in df.columns:
        st.subheader("🌍 Average Rating by Region")

        region_rating = (
            df.groupby("Region")["Rating"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(region_rating)
