from langgraph.graph import END, START, StateGraph
from src.langgraph.nodes.basic_chatbot_node import BasicChatbotNode
from src.langgraph.nodes.chatbot_with_tool_node import ChatbotWithToolNode
from src.langgraph.state.state import State
from src.langgraph.tools.search_tool import create_tool_node, get_tools
from langgraph.prebuilt import tools_condition, ToolNode


class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)

    def basic_chatbot_build_graph(self):

        self.basic_chatbot_node = BasicChatbotNode(self.llm)
        self.graph_builder.add_node("chatbot", self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_edge("chatbot", END)

    def chatbot_with_web_build_graph(self):
        """
        Build the graph for the chatbot with tool
        """
        tools = get_tools()
        tool_node = create_tool_node(tools)

        llm = self.llm
        chatbot_with_tool_node = ChatbotWithToolNode(llm).create_chatbot(tools)
        self.graph_builder.add_node("chatbot_with_tool", chatbot_with_tool_node)
        self.graph_builder.add_node("tools", tool_node)
        self.graph_builder.add_edge(START, "chatbot_with_tool")
        self.graph_builder.add_conditional_edges("chatbot_with_tool", tools_condition)
        self.graph_builder.add_edge("tools", "chatbot_with_tool")
        self.graph_builder.add_edge("chatbot_with_tool", END)

    def setup_graph(self, usecase: str):
        """
        Setup the graph based on the use case
        """
        if usecase == "Basic Chatbot":
            self.basic_chatbot_build_graph()
        elif usecase == "Chatbot with Tool":
            self.chatbot_with_web_build_graph()
        else:
            raise ValueError(f"Invalid use case: {usecase}")
        return self.graph_builder.compile()
