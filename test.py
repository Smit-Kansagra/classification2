import pickle
import streamlit as st

st.title("Are You Depressed?")

with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

gender = st.radio("Gender", ["Male", "Female"])

if gender == "Male":
    female = 0
    male = 1
else:
    female = 1
    male = 0


age = st.number_input("Enter Your Age: ", min_value=13 , max_value=19 , step=1)
daily_social_media_hours = st.number_input("Enter Daily Social Media Usage (in hours): ", min_value=0.0, step=0.1)
sleep_hours = st.number_input("Enter Average Sleep Hours (in hours): ", min_value=4.0, step=0.1)

options = {
    "Low": 1,
    "Medium": 2,
    "High": 3
}


stress_level = options[
    st.selectbox("Stress Level", ["Low", "Medium", "High"])
]

anxiety_level = options[
    st.selectbox("Anxiety Level", ["Low", "Medium", "High"])
]

social_interaction_level = options[
    st.selectbox("Social Interaction Level", ["Low", "Medium", "High"])
]

if st.button("Predict"):
    data = [[age, daily_social_media_hours, sleep_hours, stress_level, anxiety_level, social_interaction_level, male, female]]
    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("You may be depressed")   
    else:
        st.success("You are not depressed")


