from typing import Annotated
from typing_extensions import TypedDict
from langchain_openai import ChatOpenAI
from langgraph.graph import END,START
from langgraph.graph.state import StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langchain_core.tools import tool 
from langchain_core.messages import BaseMessage
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")


class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    
model=ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

def make_default_graph():
    graph=StateGraph(State)

    def call_models(state):
        return {"messages": [model.invoke(state["messages"])]}
    
    graph.add_node("agent", call_models)
    graph.add_edge(START, "agent")
    graph.add_edge("agent", END)

    app=graph.compile()
    return app

agent=make_default_graph()