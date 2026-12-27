import os

import streamlit as st

from src.langgraph.graph.graph_builder import GraphBuilder
from src.langgraph.LLMs.ORLLM import OpenRouterLLM
from src.langgraph.ui.streamlitui.display_result import DisplayResultStreamlit
from src.langgraph.ui.streamlitui.loadui import LoadStreamlitUI


def load_langgraph_agenticai_app():
    """
    Load the LangGraph Agentic AI App
    """
    ui = LoadStreamlitUI()
    user_input = ui.load_streamlit_ui()
    if not user_input:
        st.error("Error: failed to load user input from the UI.")
        return
    if st.session_state.IsFetchButtonClicked:
        user_message = st.session_state.time_frame
    else:
        user_message = st.chat_input("enter your message:")
    if user_message:
        try:
            obj_llm_config = OpenRouterLLM(user_controls_input=user_input)
            model = obj_llm_config.get_llm_model()
            if not model:
                st.error("Error: LLM model could not be initialized.")
                return

            usecase = user_input.get("selected_usecase")
            if not usecase:
                st.error("Error: No use case selected.")
                return
            if usecase == "Chatbot with Tool":
                tavily_api_key = user_input.get("TAVILY_API_KEY") or os.environ.get(
                    "TAVILY_API_KEY"
                )
                if not tavily_api_key:
                    st.error("Error: Please enter your Tavily API key.")
                    return
                os.environ["TAVILY_API_KEY"] = tavily_api_key
            graph_builder = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                DisplayResultStreamlit(
                    usecase, graph, user_message
                ).display_result_on_ui()
            except Exception as e:
                st.error(f"Error: Failed to setup the graph: {e}")
                return

        except Exception as e:
            st.error(f"Error: Failed to load the LangGraph Agentic AI App: {e}")
            return
