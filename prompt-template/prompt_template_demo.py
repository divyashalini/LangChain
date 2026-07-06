import os
from langchain_openai import ChatOpenAI
import streamlit as st
# from langchain_core.globals import set_debug
from langchain_core.prompts import PromptTemplate

# set_debug(True)

API_KEY = os.getenv("OPENAI_API_KEY")
# question = input("Enter the question: ")
llm = ChatOpenAI(model="gpt-5.5",api_key=API_KEY)
prompt_template = PromptTemplate(
    input_variables=["country","language","no_of_paras"],
    template="""
    If entered any fictional or non-exsitent country then answer: I don't know
    What is the famous cuisine in {country}
    Answer between {no_of_paras} in {language} language
    """
)

st.title("Famous cuisine: ")
country = st.text_input("Enter the country: ")
language = st.text_input("Enter the language: ")
no_of_paras = st.number_input("Enter the number of paragraphs: ",min_value=1,max_value=500)

if country:
    response = llm.invoke(prompt_template.format(country=country,language=language,no_of_paras=no_of_paras))

    st.write(response.content)