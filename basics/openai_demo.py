import os
from langchain_openai import ChatOpenAI


API_KEY = os.getenv("OPENAI_API_KEY")
question = input("Enter the question: ")
llm = ChatOpenAI(model="gpt-5.5",api_key=API_KEY)
response = llm.invoke(question)

print(response.content)