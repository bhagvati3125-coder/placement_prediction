# import streamlit as st
# import requests

# st.title("Placement Predictor")

# cgpa = st.slider("CGPA",0.0,10.0,7.0)
# aptittude = st.slider("Aptittude Score",0,100,70)
# communication = st.slider("Communication",1,10,5)
# projects = st.slider("Projects",0,5,2)

# if st.button("predict"):
#     url = "http://127.0.0.1:5000/predict"
    
#     data = {
#         "cgpa":cgpa,
#         "aptittude":aptittude,
#         "communication":communication,
#         "projects":projects
#     }
    
#     response = requests.post(url,json=data)
#     result = response.json()
    
#     if result['prediction'] == 1:
#         st.success("You Will Get Placed")
#     else:
#         st.error("Not Likely To Placed")

import streamlit as st
import requests

st.title("🎓 Placement Predictor")

# Inputs
cgpa = st.slider("CGPA", 0.0, 10.0, 7.0)
aptitude = st.slider("Aptitude Score", 0, 100, 70)
communication = st.slider("Communication", 1, 10, 5)
projects = st.slider("Projects", 0, 5, 2)

# Predict button
if st.button("Predict"):
    url = "http://127.0.0.1:3000/predict"

    data = {
        "cgpa": cgpa,
        "aptitude": aptitude,
        "communication": communication,
        "projects": projects
    }

    response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()

        if result['placement_prediction'] == 1:
            st.success("Student is likely to be Placed")
        else:
            st.error(" Student is NOT likely to be Placed")
    else:
        st.error("API Error")