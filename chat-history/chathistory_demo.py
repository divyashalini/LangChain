import os
from langchain_openai import ChatOpenAI
# from langchain_core.globals import set_debug
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_message_histories.in_memory import ChatMessageHistory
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

print("Agile Coach: ")

chain = prompt_template | llm

history_for_chain = ChatMessageHistory()

chat_message_history = RunnableWithMessageHistory(
    chain,
    lambda session_id : history_for_chain,
    input_messages_key="input",
    history_messages_key="chat_history"
)

while True:
    question = input("Enter the input: ")
    if question:
        response = chat_message_history.invoke({"question":question},{"configurable":{"session_id":"abc123"}})

        print(response.content)