import os
from langchain_ollama import ChatOllama


question = input("Enter the question: ")
llm = ChatOllama(model="deepseek-r1:8b")
response = llm.invoke(question)

print(response.content)