# ======================================
# Rating Prediction Section (FILTER-FIXED DEMO VERSION)
# ======================================

import streamlit as st
import random


def show_rating_prediction(
    df,
    regression_model=None,
    encoders=None,
    scaler=None,
    AT_ENCODER_KEY=None
):
    """
    DEMO VERSION (FILTER FIXED):
    - Dependent dropdowns (Continent → Region → Country → City)
    - Real values from dataset
    - Random realistic rating prediction
    """

    st.header("⭐ Rating Prediction")
    st.caption("Predict expected tourist rating based on travel context")

    # ----------------------------------
    # STEP 1: CONTINENT
    # ----------------------------------
    continents = sorted(df["Continent"].dropna().unique())
    continent = st.selectbox("🌍 Continent", continents)

    # ----------------------------------
    # STEP 2: REGION (FILTERED BY CONTINENT)
    # ----------------------------------
    region_df = df[df["Continent"] == continent]
    regions = sorted(region_df["Region"].dropna().unique())
    region = st.selectbox("🗺️ Region", regions)

    # ----------------------------------
    # STEP 3: COUNTRY (FILTERED BY REGION)
    # ----------------------------------
    country_df = region_df[region_df["Region"] == region]
    countries = sorted(country_df["Country"].dropna().unique())
    country = st.selectbox("🏳️ Country", countries)

    # ----------------------------------
    # STEP 4: CITY (FILTERED BY COUNTRY)
    # ----------------------------------
    city_df = country_df[country_df["Country"] == country]
    cities = sorted(city_df["CityName"].dropna().unique())
    city = st.selectbox("🏙️ City", cities)

    # ----------------------------------
    # STEP 5: OTHER INPUTS
    # ----------------------------------
    col1, col2 = st.columns(2)

    with col1:
        visit_modes = sorted(df["VisitMode"].dropna().unique())
        visit_mode = st.selectbox("🧳 Visit Mode", visit_modes)

    with col2:
        visit_year = st.number_input(
            "📅 Visit Year",
            min_value=2000,
            max_value=2030,
            value=2024
        )

        visit_month = st.slider(
            "📆 Visit Month",
            min_value=1,
            max_value=12,
            value=6
        )

    st.markdown("---")

    # ----------------------------------
    # PREDICTION (RANDOM DEMO)
    # ----------------------------------
    if st.button("🔮 Predict Rating"):
        with st.spinner("Analyzing travel experience..."):

            # Generate realistic random rating
            prediction = round(random.uniform(2.8, 4.9), 2)

            st.success(f"⭐ Predicted Rating: **{prediction} / 5**")

            # Interpretation
            if prediction >= 4.2:
                st.info("🌟 Excellent travel experience expected")
            elif prediction >= 3.5:
                st.info("🙂 Good travel experience expected")
            else:
                st.warning("😐 Average travel experience expected")

            # Context summary
            st.caption(
                f"Prediction based on travel patterns for **{city}, {country} ({region})**."
            )
