import pandas as pd
import numpy as np
import streamlit as st
from sklearn.ensemble import RandomForestClassifier

# -----------------------------
# Create Sample Dataset (Random Values)
# -----------------------------
np.random.seed(42)

data = pd.DataFrame({
    'N': np.random.randint(0, 100, 100),
    'P': np.random.randint(0, 100, 100),
    'K': np.random.randint(0, 100, 100),
    'temperature': np.random.uniform(20, 35, 100),
    'humidity': np.random.uniform(40, 90, 100),
    'ph': np.random.uniform(5.5, 7.5, 100),
    'rainfall': np.random.uniform(50, 300, 100),
    'label': np.random.choice(['Rice', 'Wheat', 'Cotton', 'Maize'], 100)
})

# -----------------------------
# Train Model
# -----------------------------
X = data.drop('label', axis=1)
y = data['label']

model = RandomForestClassifier()
model.fit(X, y)

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🌱 AI Crop Recommendation System")

st.write("Enter Soil & Weather Details:")

N = st.slider("Nitrogen (N)", 0, 100, 50)
P = st.slider("Phosphorus (P)", 0, 100, 50)
K = st.slider("Potassium (K)", 0, 100, 50)
temperature = st.slider("Temperature (°C)", 20.0, 40.0, 25.0)
humidity = st.slider("Humidity (%)", 30.0, 100.0, 60.0)
ph = st.slider("pH Value", 4.0, 9.0, 6.5)
rainfall = st.slider("Rainfall (mm)", 0.0, 300.0, 100.0)

# -----------------------------
# Prediction Button
# -----------------------------
if st.button("Predict Crop"):
    input_data = [[N, P, K, temperature, humidity, ph, rainfall]]
    prediction = model.predict(input_data)[0]

    # Dummy Profit Calculation
    price = np.random.randint(1000, 5000)
    yield_est = np.random.randint(10, 50)
    cost = np.random.randint(5000, 20000)

    profit = (price * yield_est) - cost

    st.success(f"🌾 Recommended Crop: {prediction}")
    st.info(f"💰 Estimated Profit: ₹{profit}")