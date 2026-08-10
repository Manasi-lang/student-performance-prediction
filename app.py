import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/linear_regression_model.pkl")

# Page title
st.title("🎓 Student Performance Prediction")
st.write("Predict a student's final score based on their background and preparation.")

st.divider()

# User inputs
gender = st.selectbox(
    "Gender",
    ["female", "male"]
)

race = st.selectbox(
    "Race/Ethnicity",
    ["group A", "group B", "group C", "group D", "group E"]
)

parental_education = st.selectbox(
    "Parental Level of Education",
    [
        "some college",
        "associate's degree",
        "high school",
        "some high school",
        "bachelor's degree",
        "master's degree"
    ]
)

lunch = st.selectbox(
    "Lunch Type",
    ["standard", "free/reduced"]
)

test_preparation = st.selectbox(
    "Test Preparation Course",
    ["none", "completed"]
)

# Create prediction button
if st.button("Predict Final Score"):

    # Create input dataframe
    input_data = pd.DataFrame({
        "gender": [gender],
        "race/ethnicity": [race],
        "parental level of education": [parental_education],
        "lunch": [lunch],
        "test preparation course": [test_preparation]
    })

    # Convert categorical variables to dummy variables
    input_data = pd.get_dummies(input_data, drop_first=True)

    # Make sure input columns match model training columns
    input_data = input_data.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Display result
    st.success(f"Predicted Final Score: {prediction:.2f}")

    if prediction >= 80:
        st.write("🌟 Excellent performance!")
    elif prediction >= 60:
        st.write("👍 Good performance!")
    elif prediction >= 40:
        st.write("📚 Average performance.")
    else:
        st.write("📖 Needs improvement.")