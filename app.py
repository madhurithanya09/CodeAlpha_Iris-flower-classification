import streamlit as st
import pickle
import numpy as np

# ==================================
# LOAD SAVED FILES
# ==================================

model = pickle.load(open('iris_model.pkl', 'rb'))

scaler = pickle.load(open('scaler.pkl', 'rb'))

encoder = pickle.load(open('encoder.pkl', 'rb'))

# ==================================
# APP TITLE
# ==================================

st.title("Iris Flower Classification")

st.write("Enter flower measurements below:")

# ==================================
# USER INPUTS
# ==================================

sepal_length = st.number_input(
    "Sepal Length (cm)",
    min_value=0.0
)

sepal_width = st.number_input(
    "Sepal Width (cm)",
    min_value=0.0
)

petal_length = st.number_input(
    "Petal Length (cm)",
    min_value=0.0
)

petal_width = st.number_input(
    "Petal Width (cm)",
    min_value=0.0
)

# ==================================
# PREDICTION BUTTON
# ==================================

if st.button("Predict"):

    # Create input array

    sample = np.array([[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]])

    # Scale input

    sample_scaled = scaler.transform(sample)

    # Predict

    prediction = model.predict(sample_scaled)

    # Convert prediction to label

    flower_name = encoder.inverse_transform(prediction)

    # Display result

    st.success(
        f"Predicted Flower Species: {flower_name[0]}"
    )