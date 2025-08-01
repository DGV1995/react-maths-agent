from langchain_core.messages.system import SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import MessagesState

from maths_agent.tools import tools

llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools(tools)


# Assistant node
def assistant(state: MessagesState):
    """
    This node will read the HumanMessage from the graph state and update the graph state
    with the response message.
    """

    sys_msg = SystemMessage(
        content="You are a helpful assistant tasked with performing arithmetic on a set of inputs."
    )

    return {"messages": [llm_with_tools.invoke([sys_msg] + state["messages"])]}
