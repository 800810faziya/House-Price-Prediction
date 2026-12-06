import streamlit as st
import joblib

# Load model
model = joblib.load("../models/house_price_model.pkl")

# App title
st.title("House Price Prediction System")

st.write(
    "Enter house details below to predict the estimated house price."
)

# User inputs
overall_qual = st.number_input("Overall Quality", min_value=1, max_value=10, value=5)

gr_liv_area = st.number_input("Living Area (sq.ft.)", min_value=100, value=1500)

garage_cars = st.number_input("Garage Capacity (Cars)", min_value=0, max_value=5, value=2)

garage_area = st.number_input("Garage Area", min_value=0, value=500)

total_bsmt_sf = st.number_input("Basement Area", min_value=0, value=800)

# Predict button
if st.button("Predict House Price"):

    house_data = [[
        overall_qual,
        gr_liv_area,
        garage_cars,
        garage_area,
        total_bsmt_sf
    ]]

    prediction = model.predict(house_data)

    st.success(
    f"🏠 Estimated House Price: ${prediction[0]:,.0f}"
)