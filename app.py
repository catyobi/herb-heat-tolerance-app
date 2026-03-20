import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("herb_classifier.pkl")

st.title("🌿 Herb Heat Tolerance Predictor")

st.markdown("### 🌱 How to use this tool")
st.markdown("""
This tool predicts how well an herb can tolerate heat based on its growing conditions.

👉 Adjust the sliders based on what you know about the plant:

- **Salt Tolerance** → How well the plant handles salty soil or coastal conditions
- **Drought Tolerance** → Ability to survive with little water
- **Cold Tolerance** → Resistance to cold temperatures
- **Shade Tolerance** → Ability to grow with less sunlight
- **USDA Zone** → The climate range where the plant grows best

💡 Adjust the sliders to instantly see the predicted heat tolerance.
""")

st.subheader("Enter herb characteristics")

salt = st.slider("Salt Tolerance (0 = low, 5 = very high)", 0, 5, 1)
drought = st.slider("Drought Tolerance (0 = needs water, 5 = very drought resistant)", 0, 5, 1)
cold = st.slider("Cold Tolerance (0 = sensitive, 5 = very cold hardy)", 0, 5, 1)
shade = st.slider("Shade Tolerance (0 = full sun, 5 = full shade)", 0, 5, 1)
usda_min = st.slider("USDA Zone min (lowest climate zone)", 1, 13, 8)
usda_max = st.slider("USDA Zone max (highest climate zone)", 1, 13, 11)

input_data = pd.DataFrame({
    "Salt Tolerance": [salt],
    "Drought Tolerance": [drought],
    "Cold Tolerance": [cold],
    "Shade Tolerance": [shade],
    "USDA Zone min": [usda_min],
    "USDA Zone max": [usda_max]
})

if st.info("💡 Higher values mean the plant is better suited for hot climates like South Florida."):
    prediction = model.predict(input_data)[0]

    prediction = model.predict(input_data)[0]

if prediction < 2:
    level = "Low heat tolerance"
elif prediction < 4:
    level = "Moderate heat tolerance"
else:
    level = "High heat tolerance"

st.success(f"🔥 Predicted Heat Tolerance: {prediction:.2f} ({level})")