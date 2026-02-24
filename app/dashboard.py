# ======================================
# Dashboard Section (IMPROVED)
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

    st.header("📊 Tourism Analytics Dashboard")
    st.caption("Key insights and trends from tourism data")

    # ---------------------------------
    # KPI METRICS
    # ---------------------------------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👤 Total Users", df["UserId"].nunique())
    col2.metric("🏛️ Attractions", df["AttractionId"].nunique())
    col3.metric("⭐ Avg Rating", round(df["Rating"].mean(), 2))
    col4.metric("🧳 Visit Modes", df["VisitMode"].nunique())

    st.markdown("---")

    # ---------------------------------
    # RATING DISTRIBUTION
    # ---------------------------------
    st.subheader("⭐ Rating Distribution")

    rating_counts = (
        df["Rating"]
        .value_counts()
        .sort_index()
    )

    st.bar_chart(rating_counts, use_container_width=True)

    # ---------------------------------
    # ATTRACTION TYPE DISTRIBUTION
    # ---------------------------------
    st.subheader("🏖️ Top Attraction Types")

    if AT_COL and AT_COL in df.columns:
        attraction_counts = (
            df[AT_COL]
            .value_counts()
            .head(10)
        )

        st.bar_chart(attraction_counts, use_container_width=True)
    else:
        st.info("Attraction type information not available.")

    st.markdown("---")

    # ---------------------------------
    # VISIT MODE DISTRIBUTION
    # ---------------------------------
    st.subheader("🧳 Visit Mode Distribution")

    visit_mode_counts = df["VisitMode"].value_counts()
    st.bar_chart(visit_mode_counts, use_container_width=True)

    st.markdown("---")

    # ---------------------------------
    # REGION-WISE RATING
    # ---------------------------------
    if "Region" in df.columns:
        st.subheader("🌍 Average Rating by Region")

        region_rating = (
            df.groupby("Region")["Rating"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(region_rating, use_container_width=True)

    # ---------------------------------
    # TOP ATTRACTIONS TABLE
    # ---------------------------------
    st.subheader("🏆 Top 10 Attractions by Rating")

    if "Attraction" in df.columns:
        top_attractions = (
            df.groupby("Attraction")["Rating"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        st.dataframe(top_attractions, use_container_width=True)

    # ---------------------------------
    # DATA PREVIEW (OPTIONAL)
    # ---------------------------------
    with st.expander("🔍 View Sample Data"):
        st.dataframe(df.head(20), use_container_width=True)
