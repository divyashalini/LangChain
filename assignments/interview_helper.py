import os
from langchain_openai import ChatOpenAI
import streamlit as st
from langchain_core.prompts import PromptTemplate

API_KEY = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(model="gpt-5.5",api_key=API_KEY)
prompt_template = PromptTemplate(
    input_variables=['company', 'position',
                     'strengths', 'weaknesses'],
    template="""You are a career coach. Provide tailored interview tips for the
    position of {position} at {company}.
    Highlight your strengths in {strengths} and prepare for questions
    about your weaknesses such as {weaknesses}."""
)

st.title("Interview Helper: ")
company = st.text_input("Enter the company: ")
position = st.text_input("Enter the position: ")
strengths = st.text_input("Enter the strengths: ")
weaknesses = st.text_input("Enter the weaknesses: ")

if company:
    response = llm.invoke(prompt_template.format(company=company,position=position,strengths=strengths))

    st.write(response.content)