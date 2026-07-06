import os
from langchain_openai import ChatOpenAI
import streamlit as st
# from langchain_core.globals import set_debug
from langchain_core.prompts import ChatPromptTemplate

# set_debug(True)

API_KEY = os.getenv("OPENAI_API_KEY")
# question = input("Enter the question: ")
llm = ChatOpenAI(model="gpt-5.5",api_key=API_KEY)
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system","You are a Agile Coach.Answer any questions "
              "related to the agile process"),
        ("human","{input}")
    ]
)

st.title("Agile Coach: ")
input = st.text_input("Enter the input: ")

chain = prompt_template | llm

if input:
    response = chain.invoke({"input":input})

    st.write(response.content)