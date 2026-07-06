import os
from langchain_openai import ChatOpenAI
import streamlit as st

st.title("Ask Anything: ")

with st.sidebar:
    st.title("Provide your API Key")
    API_KEY = st.text_input("Enter your OpenAI API Key",type="password")

if not API_KEY:
    st.info("Enter OpenAI API Key to proceed")
    st.stop()

llm = ChatOpenAI(model="gpt-5.5",api_key=API_KEY)

question = st.text_input("Enter the question: ")

if question:
    response = llm.invoke(question)

    st.write(response.content)