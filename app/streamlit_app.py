import streamlit as st
import joblib 
import numpy as np

#Load train model 
model = joblib.load("saved_model/course_purchase_model.pkl")

#User Inputs
age = st.number_input("Age", min_value = 15, max_value = 60)
study_hours = st.number_input("Study Hours Per Week", min_value = 0, max_value = 50)
courses_completed = st.number_input("Previous Courses Completed", min_value=0, max_value=20)
platform_visits = st.number_input("Platform Visits Per Month", min_value=0, max_value=100)
assignment_completion = st.number_input("Assignment Completion Rate (%)", min_value=0, max_value=100)

#Prediction
if st.button("Predict"):
    input_data = np.array([[age, study_hours, courses_completed, platform_visits, assignment_completion]])
    prediction = model.predict(input_data)
    if prediction[0]==1:
        st.success("Student Likely to Purchase Course")
    else:
        st.warning("Student Unlikely to Purchase course")    


