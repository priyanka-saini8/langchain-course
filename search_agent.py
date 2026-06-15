from dotenv import load_dotenv
from langchain.agents import create_agent   # Always remember to create an agent we need 1. LLM 2. TOOLS 
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
# from tavily import TavilyClient
from langchain_tavily import TavilySearch

load_dotenv()

#tavily = TavilyClient()   # When this is initialized , it will be looking for ENV varaible called Tavilly API Key

# @tool
# def search(query: str):
#     '''
#     Tool that searches over internet
#     Args:
#         query: The query to search for
#     Returns: 
#         The search result
#     '''
#     print(f"Searching for {query}")
#     # return "Tokyo weather is sunny"
#     return tavily.search(query=query)

llm = ChatOpenAI()
# tools = [search]  # list of tools
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": HumanMessage(content="What is the weather in Tokyo?")})
    print(result)
    

if __name__ == "__main__":
    main()