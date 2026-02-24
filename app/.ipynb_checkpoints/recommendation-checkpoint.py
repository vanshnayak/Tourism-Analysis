# ======================================
# Recommendation System Section (MEMORY-SAFE)
# ======================================

import streamlit as st
import pandas as pd


def show_recommendation(df):
    """
    Lightweight Recommendation System
    - Popularity + Rating based
    - NO cosine similarity
    - NO memory error
    """

    st.header("🏖️ Attraction Recommendation System")
    st.caption("Recommended attractions based on popularity and ratings")

    # ----------------------------------
    # SAFETY CHECK
    # ----------------------------------
    required_cols = {"AttractionId", "Rating"}
    if not required_cols.issubset(df.columns):
        st.error("Required columns missing for recommendation system.")
        st.stop()

    # ----------------------------------
    # FILTERS
    # ----------------------------------
    col1, col2 = st.columns(2)

    with col1:
        if "Country" in df.columns:
            country = st.selectbox(
                "🏳️ Select Country",
                ["All"] + sorted(df["Country"].dropna().unique())
            )
        else:
            country = "All"

    with col2:
        top_n = st.slider(
            "🎯 Number of recommendations",
            min_value=3,
            max_value=10,
            value=5
        )

    st.markdown("---")

    # ----------------------------------
    # FILTER DATA
    # ----------------------------------
    rec_df = df.copy()

    if country != "All":
        rec_df = rec_df[rec_df["Country"] == country]

    # ----------------------------------
    # RECOMMENDATION LOGIC
    # ----------------------------------
    if st.button("✨ Recommend Attractions"):
        with st.spinner("Finding best attractions for you..."):

            popular_attractions = (
                rec_df.groupby("AttractionId")
                .agg(
                    AvgRating=("Rating", "mean"),
                    VisitCount=("Rating", "count")
                )
                .sort_values(
                    by=["AvgRating", "VisitCount"],
                    ascending=False
                )
                .head(top_n)
                .reset_index()
            )

            # Map attraction names
            if "Attraction" in df.columns:
                attraction_map = (
                    df.drop_duplicates("AttractionId")
                    .set_index("AttractionId")["Attraction"]
                    .to_dict()
                )

                popular_attractions["Attraction"] = (
                    popular_attractions["AttractionId"]
                    .map(attraction_map)
                )

            # Display
            st.subheader("🌟 Recommended Attractions")
            st.dataframe(
                popular_attractions[
                    ["Attraction", "AvgRating", "VisitCount"]
                ],
                use_container_width=True
            )

            st.caption(
                "Recommendations are based on average ratings and popularity."
            )
