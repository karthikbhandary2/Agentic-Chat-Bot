from typing import Annotated, NotRequired

from typing_extensions import List, TypedDict

from langgraph.graph.message import add_messages


class State(TypedDict):
    """
    Represent the structure of the state used in graph
    """

    messages: Annotated[List, add_messages]
    news_data: NotRequired[list]
    summary: NotRequired[str]
    filename: NotRequired[str]
