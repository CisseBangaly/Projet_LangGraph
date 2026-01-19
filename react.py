from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch
from langchain_cohere.chat_models import ChatCohere

load_dotenv()

@tool
def triple(num:float) -> float:
    """
    param num: a number to triple
    returns: the triple of the input number
    """
    return float(num) * 3

tools = [TavilySearch(max_results=1), triple]
#llm = ChatCohere(model="command-r-plus").bind_tools(tools)
llm = ChatCohere(model="command-r-08-2024", cohere_api_key="WhRpMe1Ft3g0i9CEwXaC810tdb0iQ7trxpaVRO93").bind_tools(tools)
#llm = ChatOllama(model="qwen3:1.7b", temperature=0).bind_tools(tools)