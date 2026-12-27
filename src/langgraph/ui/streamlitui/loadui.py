import os

import streamlit as st

from src.langgraph.ui.uiconfigfile import Config


class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        st.set_page_config(page_title=self.config.get_page_title(), layout="wide")
        st.header(self.config.get_page_title())
        st.session_state.time_frame = ""
        st.session_state.IsFetchButtonClicked = False

        with st.sidebar:
            llm_options = self.config.get_llm_options()
            usecase_options = self.config.get_usecase_options()

            self.user_controls["llm_options"] = st.selectbox("Select LLM", llm_options)

            if self.user_controls["llm_options"] == "OpenRouter":
                model_options = self.config.get_openrouter_model_options()
                self.user_controls["selected_openrouter_model"] = st.selectbox(
                    "Select Model", model_options
                )
                self.user_controls["OR_API_KEY"] = st.session_state["OR_API_KEY"] = (
                    st.text_input("API KEY", type="password")
                )
                if not self.user_controls["OR_API_KEY"]:
                    st.warning(
                        "please enter your OpenRouter API Key to proceed. Dont have? Refer: https://openrouter.ai/workspaces/default/keys"
                    )

            self.user_controls["selected_usecase"] = st.selectbox(
                "Select use cases", usecase_options
            )
            if self.user_controls["selected_usecase"] == "Chatbot with Tool":
                os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"] = (
                    st.session_state["TAVILY_API_KEY"]
                ) = st.text_input("TAVILY API KEY", type="password")
                if not self.user_controls["TAVILY_API_KEY"]:
                    st.warning(
                        "please enter your Tavily API Key to proceed. Dont have? Refer: https://tavily.ai/api"
                    )
            if self.user_controls["selected_usecase"] == "AI News":
                os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"] = (
                    st.session_state["TAVILY_API_KEY"]
                ) = st.text_input("TAVILY API KEY", type="password")
                if not self.user_controls["TAVILY_API_KEY"]:
                    st.warning(
                        "please enter your Tavily API Key to proceed. Dont have? Refer: https://tavily.ai/api"
                    )
                st.subheader("AI News Explorer")
                with st.sidebar:
                    time_frame = st.selectbox(
                        "Select Timeframe", ["Daily", "Weekly", "Monthly"], index=0
                    )
                if st.button("Fetch Latest AI News", use_container_width=True):
                    st.session_state.IsFetchButtonClicked = True
                    st.session_state.time_frame = time_frame
        return self.user_controls
