import os

import streamlit as st
from langchain_openrouter import ChatOpenRouter
from pydantic import SecretStr


class OpenRouterLLM:
    def __init__(self, user_controls_input):
        self.user_controls_input = user_controls_input

    def get_llm_model(self):
        try:
            openrouter_api_key = self.user_controls_input["OR_API_KEY"]
            selected_openrouter_model = self.user_controls_input[
                "selected_openrouter_model"
            ]
            if openrouter_api_key == "" and os.environ["OR_API_KEY"] == "":
                st.error("please enter the Openrouter API KEY")
            api_key = (
                SecretStr(openrouter_api_key)
                if isinstance(openrouter_api_key, str) and openrouter_api_key
                else None
            )
            llm = ChatOpenRouter(api_key=api_key, model=selected_openrouter_model)
        except Exception as e:
            raise ValueError(f"Error occurred with excepton: {e}")
        return llm
