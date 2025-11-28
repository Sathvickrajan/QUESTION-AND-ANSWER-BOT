from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", api_key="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")

def chatting_llm(state):
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "you are a chatting bot, if user wants to chat, chat with them.."),
            ("user", "isuue: {issue}")
        ]
    )
    chain = prompt|llm
    user_msg = state["messages"][-2].content
    response = chain.invoke({"issue": user_msg})
    return {"messages": state["messages"] + [response]}