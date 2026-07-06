import os
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

API_KEY = os.getenv("OPENAI_API_KEY")
llm = OpenAIEmbeddings(api_key=API_KEY)

document = TextLoader("./job_listings.txt").load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=200,chunk_overlap=10)
chunks = text_splitter.split_documents(document)
db = Chroma.from_documents(chunks, llm)
retriver = db.as_retriever()

text = input("Enter the text: ")
docs = retriver.invoke(text)

for doc in docs:
    print(doc.page_content)