import os
from langchain_ollama import ChatOllama


API_KEY = os.getenv("OPENAI_API_KEY")
question = input("Enter the question: ")
llm = ChatOllama(model="gemma:2b")
response = llm.invoke(question)

print(response.content)