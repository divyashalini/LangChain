from langchain_ollama import ChatOllama
import streamlit as st
# from langchain_core.globals import set_debug
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# set_debug(True)

# question = input("Enter the question: ")
llm = ChatOllama(model="mistral")
llm2 = ChatOllama(model="llama3")

outline_prompt = PromptTemplate(
    input_variables=["topic"],
    template="""You are a professional blogger.
    Create an outline for a blog post on the following topic: {topic}
    The outline should include:
    - Introduction
    - 3 main points with subpoints
    - Conclusion
    """
)

introduction_prompt = PromptTemplate(
    input_variables=["outline"],
    template="""You are a professional blogger.
    Write an engaging introduction paragraph based on the following
    outline:{outline}
    The introduction should hook the reader and provide a brief
    overview of the topic.
    """
)

first_chain = outline_prompt | llm | StrOutputParser() 

second_chain = introduction_prompt | llm2

final_chain = first_chain | second_chain

st.title("Blog Post Generator: ")

topic = st.text_input("Enter the topic: ")

chain = final_chain | llm

if topic:
    response = final_chain.invoke({"topic":topic})

    st.write(response.content)