import os
from langchain_ollama import OllamaEmbeddings
import numpy as np

# API_KEY = os.getenv("OPENAI_API_KEY")
llm = OllamaEmbeddings(model="llama3")

text1 = input("Enter the text1")
response1 = llm.embed_query(text1)
print(response1)