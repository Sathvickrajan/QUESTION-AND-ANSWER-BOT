from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", api_key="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")

def interface_llm(state):
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "you are a queston answer helper, tell me whether if the user wants to chat or wants to ask question regarding the help"),
            ("user", "isuue: {issue}")
        ]
    )
    chain = prompt|llm
    user_msg = state["messages"][-1].content
    response = chain.invoke({"issue": user_msg})
    return {"messages": state["messages"] + [response]}


def router_decision(state) :
    classification = state["messages"][-1].content.lower().strip()

    if "chatting" in classification:
        return "chatting_node"
    elif "questions" in classification:
        return "questions_node"
    else:
        return "questions_node"