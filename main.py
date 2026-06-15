from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

from tools import search_tool, wiki_tool

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

agent = create_react_agent(
    model=llm,
    tools=[search_tool, wiki_tool]
)

query = input("How can I help you today? ")

response = agent.invoke(
    {
        "messages": [
            ("user", query)
        ]
    }
)

print("\nFINAL RESPONSE:\n")

print(response["messages"][-1].content)