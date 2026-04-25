import streamlit as st
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Health Predictor", layout="centered")

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Title
st.title("🩺 Smart Diabetes Prediction System")
st.markdown("### Enter patient details")

# Input UI (better UX)
preg = st.slider("Pregnancies", 0, 20, 1)
glucose = st.slider("Glucose", 0, 200, 100)
bp = st.slider("Blood Pressure", 0, 140, 70)
skin = st.slider("Skin Thickness", 0, 100, 20)
insulin = st.slider("Insulin", 0, 900, 80)
bmi = st.slider("BMI", 0.0, 70.0, 25.0)
dpf = st.slider("Diabetes Pedigree Function", 0.0, 3.0, 0.5)
age = st.slider("Age", 1, 100, 30)

# Predict button
if st.button("Predict"):

    input_data = np.array([[preg, glucose, bp, skin, insulin, bmi, dpf, age]])

    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)

    risk = probability[0][1] * 100

    st.subheader("🔍 Prediction Result")

    if prediction[0] == 1:
        st.error(f"⚠️ High Risk of Diabetes ({risk:.2f}%)")
    else:
        st.success(f"✅ Low Risk of Diabetes ({risk:.2f}%)")

    # Feature Importance
    st.subheader("📊 Feature Importance")

    features = [
        "Pregnancies", "Glucose", "BloodPressure",
        "SkinThickness", "Insulin", "BMI",
        "DiabetesPedigreeFunction", "Age"
    ]

    importance = model.feature_importances_

    fig, ax = plt.subplots()
    ax.barh(features, importance)
    ax.set_xlabel("Importance")
    ax.set_title("Feature Importance")

    st.pyplot(fig)