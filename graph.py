from typing import TypedDict
from typing_extensions import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from agents.interface import interface_llm, router_decision
from agents.chatting import chatting_llm
from agents.questions import questions_llm

import os
class state(TypedDict):
    messages: Annotated[list, add_messages]

graph_builder = StateGraph(state)
#add nodes
graph_builder.add_node("interface_node", interface_llm)
graph_builder.add_node("chatting_node", chatting_llm)
graph_builder.add_node("questions_node", questions_llm)


#add edges
graph_builder.add_edge(START, "interface_node")
graph_builder.add_conditional_edges(
    "interface_node",
    router_decision,
    {
        "chatting_node": "chatting_node",
        "questions_node": "questions_node",
    }
)
graph_builder.add_edge("chatting_node", END)
graph_builder.add_edge("questions_node", END)


graph = graph_builder.compile()

class State(TypedDict):
    messages : Annotated[list, add_messages]

def create_graph():
    graph_builder = StateGraph(State)


    graph_builder.add_node("interface_node", interface_llm)
    graph_builder.add_node("chatting_node", chatting_llm)
    graph_builder.add_node("questions_node", questions_llm)


    graph_builder.add_edge(START, "interface_node")
    graph_builder.add_conditional_edges(
        "interface_node",
        router_decision,
        {
            "chatting_node": "chatting_node",
            "questions_node": "questions_node",
           
        }
    )
    graph_builder.add_edge("chatting_node", END)
    graph_builder.add_edge("questions_node", END)
 

    return graph_builder.compile()

graph = create_graph()