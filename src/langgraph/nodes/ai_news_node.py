from typing import Literal

from langchain_core.prompts import ChatPromptTemplate
from tavily import TavilyClient

from src.langgraph.state.state import State


class AINewsNode:
    def __init__(self, model):
        """
        Initialize the AINewsNode with API Keys for Tavily and OpenRouter
        """
        self.tavily = TavilyClient()
        self.llm = model
        self.state = {}

    def fetch_news(self, state: State) -> State:
        """
        Fetch AI News based on the specified frequency.

        Args:
            state: dict - The state dict containing the frequency

        Returns:
            dict: Updated state with 'news_data' key containing fetched news
        """

        frequency = state["messages"][0].content.lower()
        self.state["frequency"] = frequency
        time_range_map: dict[str, Literal["day", "week", "month", "year"]] = {
            "daily": "day",
            "weekly": "week",
            "monthly": "month",
            "yearly": "year",
        }
        days_map = {"daily": 1, "weekly": 7, "monthly": 30, "yearly": 366}

        response = self.tavily.search(
            query="Top Aritificial Intelligence (AI) Technology News India and Globally",
            topic="news",
            time_range=time_range_map[frequency],
            include_answers="advanced",
            max_results=20,
            days=days_map[frequency],
        )
        state["news_data"] = response.get("results", [])
        self.state["news_data"] = state["news_data"]
        return state

    def summarize_news(self, state: State) -> State:
        """
        Summarize the fetched news using the LLM.

        Args:
            state: dict - The state dict containing the 'news_data'

        Returns:
            dict: Updated state with 'summary' key containing the summarized news
        """
        news_items = state.get("news_data", [])
        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    """Summarize AI news articles into markdown format. For each item include:
            - Date in **YYYY-MM-DD** format in IST timezone
            - concise sentences summary from latest news
            - sort news date wise (latest first)
            - source urls as links
            Use format:
            ### [Date]
            - [Summary](URL)""",
                ),
                ("user", "Articles:\n{articles}"),
            ]
        )
        article_str = "\n\n".join(
            [
                f"Content: {item.get('content', "")}\nURL: {item.get('url', '')}\nDate: {item.get('published_date', '')}"
                for item in news_items
            ]
        )
        response = self.llm.invoke(prompt.format(articles=article_str))
        state["summary"] = response.content
        self.state["summary"] = state["summary"]
        return state

    def save_result(self, state: State) -> State:
        frequency = self.state["frequency"]
        summary = self.state["summary"]
        filename = f"./AINews/{frequency}_summary.md"
        with open(filename, "w") as f:
            f.write(f"# {frequency.capitalize()} AI News Summary\n\n")
            f.write(summary)
        state["filename"] = filename
        self.state["filename"] = filename
        return state
