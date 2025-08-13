import streamlit as st
import numpy as np
import pandas as pd
import pickle

# Load model and features
with open('model.pkl', 'rb') as f:
    model, feature_columns = pickle.load(f)

# Streamlit UI
st.set_page_config(page_title="🏡 House Price Predictor", layout="centered")
st.title("🏡 House Price Prediction App")
st.markdown("Fill the form below to predict the house price.")

# Sidebar for form input
st.sidebar.header("Enter House Details")

# Numeric Inputs
area = st.sidebar.number_input("Total Area (sq ft)", min_value=100.0, max_value=10000.0, step=10.0)
bedrooms = st.sidebar.selectbox("Bedrooms", [1, 2, 3, 4, 5])
bathrooms = st.sidebar.selectbox("Bathrooms", [1, 2, 3, 4])
stories = st.sidebar.selectbox("Number of Stories", [1, 2, 3, 4])
parking = st.sidebar.selectbox("Parking Spaces", [0, 1, 2, 3])

# Categorical Inputs
mainroad = st.sidebar.radio("Is there a main road access?", ['yes', 'no'])
guestroom = st.sidebar.radio("Is there a guest room?", ['yes', 'no'])
basement = st.sidebar.radio("Is there a basement?", ['yes', 'no'])
hotwaterheating = st.sidebar.radio("Hot Water Heating available?", ['yes', 'no'])
airconditioning = st.sidebar.radio("Air Conditioning available?", ['yes', 'no'])
prefarea = st.sidebar.radio("Located in a preferred area?", ['yes', 'no'])
furnishingstatus = st.sidebar.radio("Furnishing Status", ['furnished', 'semi-furnished', 'unfurnished'])

# Prepare input dictionary
input_data = {
    'area': area,
    'bedrooms': bedrooms,
    'bathrooms': bathrooms,
    'stories': stories,
    'parking': parking,
    'mainroad_yes': int(mainroad == 'yes'),
    'guestroom_yes': int(guestroom == 'yes'),
    'basement_yes': int(basement == 'yes'),
    'hotwaterheating_yes': int(hotwaterheating == 'yes'),
    'airconditioning_yes': int(airconditioning == 'yes'),
    'prefarea_yes': int(prefarea == 'yes'),
    'furnishingstatus_semi-furnished': int(furnishingstatus == 'semi-furnished'),
    'furnishingstatus_unfurnished': int(furnishingstatus == 'unfurnished')
}

# Create DataFrame
input_df = pd.DataFrame([input_data], columns=feature_columns)

# Predict button
if st.sidebar.button("Predict Price"):
    try:
        prediction = model.predict(input_df)[0]
        st.success(f"🏠 Estimated House Price: ₹ {round(prediction):,}")
    except Exception as e:
        st.error(f"Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown("🔧 Made with ❤️ using Streamlit | Projects with Mani")
