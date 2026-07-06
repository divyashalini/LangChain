from langchain_ollama import ChatOllama
import streamlit as st
# from langchain_core.globals import set_debug
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# set_debug(True)

# question = input("Enter the question: ")
llm = ChatOllama(model="mistral")

title_prompt = PromptTemplate(
    input_variables=["topic"],
    template="""You are an experienced speech writer.
    You need to craft an impactful title for a speech 
    on the following topic: {topic}
    Answer exactly with one title.	
    """
)

speech_prompt = PromptTemplate(
    input_variables=["title"],
    template="""You need to write a powerful speech of 350 words
     for the following title: {title}
    """
)

first_chain = title_prompt | llm | StrOutputParser() | (lambda title: (st.write(title),title)[1])

second_chain = speech_prompt | llm

final_chain = first_chain | second_chain

st.title("Speech Generator: ")

topic = st.text_input("Enter the topic: ")

chain = final_chain | llm

if topic:
    response = chain.invoke({"topic":topic})

    st.write(response.content)