from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.agents import initialize_agent
from langchain_community.tools import TavilySearchResults
load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)


search_tools=TavilySearchResults(search_depth='basic')

tools=[search_tools]

agent=initialize_agent(
    tools=tools,
    llm=model,
    handle_parsing_errors=True,
    agent='zero-shot-react-description',
    verbose=True
)

response = agent.invoke("give me the latest tweet by Narendra modi ")

print(response)