
from typing import TypedDict, List,Union
from langchain_core.messages import HumanMessage,AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv
import os


load_dotenv()


class AgentState(TypedDict):
    messages:List[Union[HumanMessage,AIMessage]] 

llm=ChatOpenAI(model="gpt-4o")

def process(state:AgentState)->AgentState:
    response=llm.invoke(state["messages"])
    state["messages"].append(AIMessage(content=response.content))
    print(f"\nAI:{response.content}")
    return state

graph=StateGraph(AgentState)
graph.add_node("process",process)
graph.add_edge(START,"process")
graph.add_edge("process",END)
agent=graph.compile()

history=[]


user_input=input("Enter:" )
while user_input!="exit":
    history.append(HumanMessage(content=user_input))
    result=agent.invoke({"messages":history})
    history=result['messages']
    user_input=input("Enter:" )