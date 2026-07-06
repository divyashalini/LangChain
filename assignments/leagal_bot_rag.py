import os
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_classic.chains import create_retrieval_chain, create_history_aware_retriever
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
import streamlit as st
from langchain_community.chat_message_histories import StreamlitChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

API_KEY = os.getenv("OPENAI_API_KEY")
embeddings = OpenAIEmbeddings(api_key=API_KEY)
llm = ChatOpenAI(model="gpt-5.5",api_key=API_KEY)

document = TextLoader("./Legal_Document_Analysis_Data.txt").load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
chunks = text_splitter.split_documents(document)
vector_data = Chroma.from_documents(chunks, embeddings)
retriver = vector_data.as_retriever()

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system","""You are an assistant for answering questions.
        Use the provided context to respond.If the answer 
        isn't clear, acknowledge that you don't know. 
        Limit your response to few concise sentences.
        {context}
        
        """),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human","{input}")
    ]
)

history_retirever = create_history_aware_retriever(llm, retriver, prompt_template)
qa_chain = create_stuff_documents_chain(llm, prompt_template)
rag_chain = create_retrieval_chain(history_retirever, qa_chain)

st.title("Chat with Legal Bot")
ques = st.text_input("Enter question: ")

history_for_chain = StreamlitChatMessageHistory()

chat_message_history = RunnableWithMessageHistory(
    rag_chain,
    lambda session_id : history_for_chain,
    input_messages_key="input",
    history_messages_key="chat_history"
)

if ques:
    resp = chat_message_history.invoke({"input":ques},{"configurable":{"session_id":"abc123"}})
    st.write("Answer:",resp["answer"])