from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

import base64
import os
import streamlit as st


def encode_image(image_file):
        return base64.b64encode(image_file.read()).decode()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(model="gpt-4o", api_key=OPENAI_API_KEY)
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that verify identification document."),
        (
            "human",
            [
                {"type": "text", "text": "Verify identification details"},
                {"type": "text", "text": "Name: {user_name}"},
                {"type": "text", "text": "DOB: {user_dob}"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,""{image}",
                        "detail": "low",
                    },
                },
            ],
        ),
    ]
)
st.title("KYC Verification Application")

chain = prompt | llm

image_upload = st.file_uploader("Upload the document:",type=["jpg","png"])
user_name = st.text_input("Enter your name")
user_dob = st.text_input("Enter your DOB")

if user_dob and user_name and image_upload is not None:
    image=encode_image(image_upload)
    response = chain.invoke({"user_name":user_name,"user_dob":user_dob,"image":image})
    st.write(response.content)