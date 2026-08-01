import streamlit as st  # type: ignore
import pandas as pd
import pickle

model = pickle.load(
    open("car_price_model.pkl", "rb")
)

st.set_page_config(
    page_title="CarValue AI",
    page_icon="🚗",
    layout="centered"
)

st.title("🚗 CarValue AI")

st.write(
    "AI-powered Used Car Price Prediction System"
)

brand = st.selectbox(
    "Car Brand",
    [
        "Maruti",
        "Hyundai",
        "Honda",
        "Toyota",
        "Ford",
        "Tata",
        "Mahindra",
        "BMW",
        "Audi",
        "Other"
    ]
)

vehicle_age = st.number_input(
    "Vehicle Age (Years)",
    min_value=0,
    max_value=30,
    value=5
)

km_driven = st.number_input(
    "Kilometers Driven",
    min_value=0,
    value=50000
)

seller_type = st.selectbox(
    "Seller Type",
    [
        "Dealer",
        "Individual"
    ]
)

fuel_type = st.selectbox(
    "Fuel Type",
    [
        "Petrol",
        "Diesel",
        "CNG"
    ]
)

transmission_type = st.selectbox(
    "Transmission Type",
    [
        "Manual",
        "Automatic"
    ]
)

mileage = st.number_input(
    "Mileage (km/l)",
    min_value=0.0,
    value=18.0
)

engine = st.number_input(
    "Engine Capacity (CC)",
    min_value=500,
    value=1200
)

max_power = st.number_input(
    "Maximum Power (bhp)",
    min_value=0.0,
    value=80.0
)

seats = st.selectbox(
    "Number of Seats",
    [
        2,
        4,
        5,
        6,
        7,
        8
    ]
)

if st.button("Predict Price"):

    input_data = pd.DataFrame(
        {
            "brand": [brand],
            "vehicle_age": [vehicle_age],
            "km_driven": [km_driven],
            "seller_type": [seller_type],
            "fuel_type": [fuel_type],
            "transmission_type": [transmission_type],
            "mileage": [mileage],
            "engine": [engine],
            "max_power": [max_power],
            "seats": [seats]
        }
    )


    prediction = model.predict(input_data)


    st.success(
        f"Estimated Selling Price: ₹ {prediction[0]:,.2f}"
    )