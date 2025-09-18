import streamlit as st
import requests

st.title("Predict Movie Reviwe...")
st.write("This project uses machine learning to predict whether a movie review is positive or negative based on its text. The model is trained on labeled review data using natural language processing techniques such as tokenization and vectorization, combined with a Logistic Regression classifier to achieve high accuracy in sentiment classification.")

review = st.text_input("Enter Movie Review:")
button=st.button("Submit")
if button:
    data={
        'review':review
    }

    response = requests.post('http://127.0.0.1:5000/predict', json=data)
    result=response.json()
    st.title(result['prediction'])
col1,col2=st.columns(2)

with col1:
    Positive=st.button("Positive")
    if Positive:
        response=requests.get('http://127.0.0.1:5000/positive')
        data=response.json()
        result=data['data']
        for i in result:
            st.text(i)
with col2:
    Negative=st.button("Negative")
    if Negative:
        response=requests.get('http://127.0.0.1:5000/negative')
        data=response.json()
        result=data['data']
        for i in result:
            st.text(i)