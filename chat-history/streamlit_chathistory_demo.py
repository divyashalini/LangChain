import os
from langchain_openai import ChatOpenAI
import streamlit as st
# from langchain_core.globals import set_debug
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_message_histories import StreamlitChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

# set_debug(True)

API_KEY = os.getenv("OPENAI_API_KEY")
# question = input("Enter the question: ")
llm = ChatOpenAI(model="gpt-5.5",api_key=API_KEY)
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system","You are a Agile Coach.Answer any questions "
              "related to the agile process"),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human","{input}")
    ]
)

st.title("Agile Coach: ")
input = st.text_input("Enter the input: ")

chain = prompt_template | llm

history_for_chain = StreamlitChatMessageHistory()

chat_message_history = RunnableWithMessageHistory(
    chain,
    lambda session_id : history_for_chain,
    input_messages_key="input",
    history_messages_key="chat_history"
)

if input:
    response = chat_message_history.invoke({"input":input},{"configurable":{"session_id":"abc123"}})

    st.write(response.content)
    st.write("All History")
    st.write(history_for_chain)