import os
# from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
import streamlit as st
# from langchain_core.globals import set_debug
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser

# set_debug(True)

# question = input("Enter the question: ")
API_KEY = os.getenv("OPENAI_API_KEY")
# llm = ChatOllama(model="mistral")
llm = ChatOpenAI(model="gpt-5.5",api_key=API_KEY)

title_prompt = PromptTemplate(
    input_variables=["topic"],
    template="""You are an experienced speech writer.
    You need to craft an impactful title for a speech 
    on the following topic: {topic}
    Answer exactly with one title.	
    """
)

speech_prompt = PromptTemplate(
    input_variables=["title", "emotion"],
    template="""You need to write a powerful {emotion} speech of 350 words
     for the following title: {title}   
     Result in 2 keys: 'title', 'emotion' and fill up with respective values
    """
)

first_chain = title_prompt | llm | StrOutputParser() | (lambda title: (st.write(title), title)[1])

second_chain = speech_prompt | llm | JsonOutputParser()

final_chain = first_chain | (lambda title:{"title": title, "emotion": emotion}) | second_chain

st.title("Blog Post Generator: ")

topic = st.text_input("Enter the topic: ")
emotion = st.text_input("Enter the emotion: ")

chain = final_chain | llm

if topic and emotion:
    response = final_chain.invoke({"topic":topic})

    # st.write(response["title"])
    st.write(response)