import streamlit as st
import pandas as pd
import numpy as np
import joblib

model = joblib.load("Models/house_price_model.pkl")
encoders = joblib.load("Models/label_encoders.pkl")
features = joblib.load("Models/features.pkl")

st.title("🏠 House Price Prediction")

price_per_sqft = st.number_input(
    "Price per Sq.Ft",
    min_value=0.0,
    value=6000.0
)

location = st.text_input("Location")

carpet_area = st.number_input(
    "Carpet Area",
    min_value=100.0,
    value=1000.0
)

bathroom = st.number_input(
    "Bathroom",
    min_value=1,
    value=2
)

balcony = st.number_input(
    "Balcony",
    min_value=0,
    value=1
)

floor_no = st.number_input(
    "Floor Number",
    min_value=0.0,
    value=1.0
)

if st.button("Predict"):

    row = {
        "Price (in rupees)": price_per_sqft,
        "location": 0,
        "Carpet Area": carpet_area,
        "Status": 0,
        "Transaction": 0,
        "Furnishing": 0,
        "facing": 0,
        "overlooking": 0,
        "Bathroom": bathroom,
        "Balcony": balcony,
        "Ownership": 0,
        "Floor_No": floor_no
    }

    input_df = pd.DataFrame([row])

    pred_log = model.predict(input_df)[0]

    predicted_price = np.expm1(pred_log)

    st.success(
        f"Estimated Price: ₹{predicted_price:,.0f}"
    )