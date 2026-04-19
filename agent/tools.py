from langchain.tools import tool
from langchain_core.documents import Document
from vectorstore.query_engine import app_store_retriever, play_store_retriever, in_store_retriever
from pydantic import BaseModel

class ReviewFilter(BaseModel):
    query: str
    app_name: str | None = None
    app_version: str | None = None
    rating: int | None = None
    timeframe: str | None = None
    is_competitor: bool | None = None
    company_name: str | None = None

@tool
def app_store_tool(filter_data: ReviewFilter) -> list[Document]:
    """Search App Store reviews for a given user query"""
    print("--APP STORE REVIEW--", filter_data)
    return app_store_retriever(filter_data.model_dump(mode="json"))

@tool
def play_store_tool(filter_data: ReviewFilter) -> list[Document]:
    """Search Play Store reviews for a given user query"""
    print("--PLAY STORE REVIEW--", filter_data)
    return play_store_retriever(filter_data.model_dump(mode="json"))

@tool
def general_chat_tool() -> bool:
    """Handles general chat"""
    return True

tools = [general_chat_tool, app_store_tool, play_store_tool]
