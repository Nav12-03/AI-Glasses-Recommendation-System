import streamlit as st

st.title("AI Glasses Recommendation System")

st.write("Find the best glasses for your face shape.")

face_shape = st.selectbox(
    "Select your face shape",
    ["Round", "Oval", "Square", "Heart", "Diamond"]
)

if face_shape == "Round":
    glasses = "Rectangular glasses"
elif face_shape == "Square":
    glasses = "Round glasses"
elif face_shape == "Oval":
    glasses = "Almost all styles suit you!"
elif face_shape == "Heart":
    glasses = "Rimless or light frames"
else:
    glasses = "Oval glasses"

st.success(f"Recommended glasses: {glasses}")
