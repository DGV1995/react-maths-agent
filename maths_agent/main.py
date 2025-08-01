from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from maths_agent.nodes import assistant
from maths_agent.tools import tools

load_dotenv()


def build_graph():
    """
    Builds the agent logic graph.
    """

    # Graph
    builder = StateGraph(MessagesState)

    # Define graph nodes: do the work
    builder.add_node("assistant", assistant)
    builder.add_node("tools", ToolNode(tools=tools))

    # Define edges: control flow
    builder.add_edge(START, "assistant")
    builder.add_conditional_edges(
        "assistant",
        # If the latest message (result) from assistant is a tool call -> tools_condition routes to tools
        # If the latest message (result) from assistant is a not a tool call -> tools_condition routes to END
        tools_condition,
    )
    builder.add_edge("tools", "assistant")

    graph = builder.compile()
    return graph


if __name__ == "__main__":
    graph = build_graph()

    messages = [
        HumanMessage(
            content="Suma 3 más 4. Multiplica el resultado por 2. Divide el resultado por 5"
        )
    ]
    messages = graph.invoke({"messages": messages})

    for message in messages["messages"]:
        message.pretty_print()
