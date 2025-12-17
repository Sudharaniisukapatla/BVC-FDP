import streamlit as st
import google.generativeai as genai
st.title("Google Generative AI with Streamlit")
st.write('my App')
user_input=st.text_input("Enter your prompt:")
genai.configure(api_key="AIzaSyDiBbRxo4A-4CmNiKFuUkyPz3kjQCi4c-I")
Model=genai.GenerativeModel("Model/gemini-2.5-flash")
if user_input:
response=Model.generate_content(user_input)
st.write(response.text)
