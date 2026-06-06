import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Predictive Maintenance System",
    page_icon="⚙️",
    layout="centered"
)

# Load model and scaler
model = joblib.load("random_forest_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("⚙️ Predictive Maintenance System")
st.markdown("### Machine Failure Prediction")

# Inputs
type_value = st.selectbox(
    "Product Type",
    ["L", "M", "H"]
)

air_temp = st.number_input(
    "Air Temperature [K]",
    min_value=250.0,
    max_value=400.0,
    value=298.0
)

process_temp = st.number_input(
    "Process Temperature [K]",
    min_value=250.0,
    max_value=400.0,
    value=308.0
)

rot_speed = st.number_input(
    "Rotational Speed [rpm]",
    min_value=0,
    value=1500
)

torque = st.number_input(
    "Torque [Nm]",
    min_value=0.0,
    value=40.0
)

tool_wear = st.number_input(
    "Tool Wear [min]",
    min_value=0,
    value=50
)

# Same LabelEncoder mapping used in dataset
type_mapping = {
    "L": 0,
    "M": 1,
    "H": 2
}

if st.button("Predict Failure"):

    input_data = pd.DataFrame([[
        type_mapping[type_value],
        air_temp,
        process_temp,
        rot_speed,
        torque,
        tool_wear
    ]], columns=[
        "Type",
        "Air temperature [K]",
        "Process temperature [K]",
        "Rotational speed [rpm]",
        "Torque [Nm]",
        "Tool wear [min]"
    ])

    scaled_input = scaler.transform(input_data)

    prediction = model.predict(scaled_input)[0]

    try:
        probability = model.predict_proba(scaled_input)[0][1]
    except:
        probability = None

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("⚠️ Machine Failure Predicted")
    else:
        st.success("✅ Machine Operating Normally")

    if probability is not None:
        st.metric(
            "Failure Probability",
            f"{probability * 100:.2f}%"
        )

    st.write("### Input Summary")
    st.dataframe(input_data)