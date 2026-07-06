import os
from langchain_openai import OpenAIEmbeddings

API_KEY = os.getenv("OPENAI_API_KEY")
llm = OpenAIEmbeddings(api_key=API_KEY)

text = input("Enter the text")
response = llm.embed_query(text)
print(response)