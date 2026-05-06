
from typing import Annotated,TypedDict,Sequence
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage,ToolMessage,SystemMessage
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph,END
from langgraph.prebuilt import ToolNode

load_dotenv()
email=Annotated[str,"this has to be be a valid email"]

#sequence - to automatically handle state updates for sequence such as adding a new message to chat history
class AgentState(TypedDict):
    messages:Annotated[Sequence[BaseMessage],add_messages] 

@tool
def add(a:int, b:int):
    """THis is an addition function"""
    return a+b 

tools=[add]   

model=ChatOpenAI(model="gpt-4o").bind_tools(tools)

def model_call(state:AgentState)->AgentState:
    prompt=SystemMessage(content=
                         "You are my ai assistant , answer my queries to the best of your ability."
                         )
    response=model.invoke([prompt]+state["messages"])
    return {"messages":[response]}

def cont(state:AgentState)->AgentState:
    messages=state["messages"]
    lastMess=messages[-1]
    if not lastMess.tool_calls:
        return "end"
    else:
        return "continue"


graph=StateGraph(AgentState)
graph.add_node("our_agent",model_call)

tool_node=ToolNode(tools=tools)
graph.add_node("tools",tool_node)

graph.set_entry_point("our_agent")
graph.add_conditional_edges(
    "our_agent",
    cont,
    {
        "continue":"tools",
        "end":END
    }
    
)
graph.add_edge("tools","our_agent")

app=graph.compile()

result = app.invoke({"messages": [("user", "add 3 and 4")]})
print(result["messages"][-1].content)