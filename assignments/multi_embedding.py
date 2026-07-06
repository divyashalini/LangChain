import os
from langchain_openai import OpenAIEmbeddings

API_KEY = os.getenv("OPENAI_API_KEY")
embedding = OpenAIEmbeddings(openai_api_key=API_KEY)

response = embedding.embed_documents([

    "I love playing video games",
    "I am going to the movie",
    "I love coding",
    "Hello World!"
])

print(len(response))
print(response[0])