import streamlit as st
import requests

api_url = ' http://127.0.0.1:8002/predict'

st.title('StudentPerformance')
gender = st.selectbox('Gender', ['Male', 'Female'])
race_ethnicity = st.selectbox('race_ethnicity', ['group A', 'group B', 'group C', 'group D', 'group E'])
parent_education = st.selectbox('parent_education', ["bachelor' s degree", 'high school', "master's degree", 'come college', 'come high school'])
lunch = st.selectbox('lunch', ['standard'])
test_preparation = st.selectbox('test_preparation',['none'])
math_score = st.number_input('math_score', min_value=0.0, step=0.1)
reading_score = st.number_input('reading_score', min_value=0.0, step=0.1)


student_dict = {
    'gender': gender,
    'race_ethnicity': race_ethnicity,
    'parent_education': parent_education,
    'lunch': lunch,
    'test_preparation': test_preparation,
    'math_score': math_score,
    'reading_score': reading_score,
}


if st.button('Predict'):
    try:
        answer = requests.post(api_url, json=student_dict, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f"predict: {result.get('predict')}")
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error('Ошибка подключения к API')