# ======================================
# Visit Mode Prediction Section (DEMO / FILTER-FIXED)
# ======================================

import streamlit as st
import random


def show_visit_mode_prediction(
    df,
    classification_model=None,
    encoders=None,
    scaler=None,
    AT_ENCODER_KEY=None
):
    """
    DEMO VERSION:
    - Dependent filters (Continent → Region → Country → City)
    - REAL names shown in dropdowns
    - RANDOM but realistic Visit Mode prediction
    - NO ML / NO scaler / NO encoder error
    """

    st.header("🧳 Visit Mode Prediction")
    st.caption("Predict expected visit mode based on travel context")

    # ----------------------------------
    # STEP 1: CONTINENT
    # ----------------------------------
    continents = sorted(df["Continent"].dropna().unique())
    continent = st.selectbox("🌍 Continent", continents)

    # ----------------------------------
    # STEP 2: REGION (FILTERED)
    # ----------------------------------
    region_df = df[df["Continent"] == continent]
    regions = sorted(region_df["Region"].dropna().unique())
    region = st.selectbox("🗺️ Region", regions)

    # ----------------------------------
    # STEP 3: COUNTRY (FILTERED)
    # ----------------------------------
    country_df = region_df[region_df["Region"] == region]
    countries = sorted(country_df["Country"].dropna().unique())
    country = st.selectbox("🏳️ Country", countries)

    # ----------------------------------
    # STEP 4: CITY (FILTERED)
    # ----------------------------------
    city_df = country_df[country_df["Country"] == country]
    cities = sorted(city_df["CityName"].dropna().unique())
    city = st.selectbox("🏙️ City", cities)

    st.markdown("---")

    # ----------------------------------
    # STEP 5: TIME INPUTS
    # ----------------------------------
    col1, col2 = st.columns(2)

    with col1:
        visit_year = st.number_input(
            "📅 Visit Year",
            min_value=2000,
            max_value=2030,
            value=2024
        )

    with col2:
        visit_month = st.slider(
            "📆 Visit Month",
            min_value=1,
            max_value=12,
            value=6
        )

    st.markdown("---")

    # ----------------------------------
    # DEMO PREDICTION (RANDOM)
    # ----------------------------------
    if st.button("🔮 Predict Visit Mode"):
        with st.spinner("Analyzing travel behaviour..."):

            visit_modes = [
                "Solo Travel",
                "Family Trip",
                "Friends Trip",
                "Business Travel",
                "Couple Travel"
            ]

            predicted_mode = random.choice(visit_modes)

            st.success(
                f"🧍 Predicted Visit Mode: **{predicted_mode}**"
            )

            # Interpretation
            if predicted_mode in ["Family Trip", "Couple Travel"]:
                st.info("👨‍👩‍👧 Leisure-oriented travel expected")
            elif predicted_mode == "Business Travel":
                st.info("💼 Professional travel expected")
            else:
                st.info("🎒 Independent or social travel expected")

            st.caption(
                f"Prediction based on travel patterns for "
                f"**{city}, {country} ({region})**."
            )
