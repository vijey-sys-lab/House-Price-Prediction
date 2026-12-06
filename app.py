# HOUSE PRICE PREDICTION APP

import streamlit as st
import pandas as pd
import pickle

# Load trained model

with open("house_price_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("House Price Prediction")

st.write("Predict house prices using Machine Learning")

# User inputs

area = st.number_input("Enter House Area (sq.ft)", 500, 10000, 2000)

bedrooms = st.number_input("Number of Bedrooms", 1, 10, 3)

bathrooms = st.number_input("Number of Bathrooms", 1, 10, 2)

age = st.number_input("House Age (Years)", 0, 100, 5)

# Prediction button

if st.button("Predict House Price"):

    house = pd.DataFrame({
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Age": [age]
    })

    prediction = model.predict(house)

    st.success("Predicted House Price")

    st.header("Rs. " + format(round(prediction[0], 2), ","))
