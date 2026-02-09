import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from backend.prompt import system_prompt
from backend.tools import get_tools
from langgraph.prebuilt import create_react_agent

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

 # hugging face model : deepseek-ai/DeepSeek-V3.2
model = ChatGroq(model="qwen/qwen3-32b")


def get_chat_agent():
   
    tools = get_tools(model)
    graph = create_react_agent(model, tools, prompt=system_prompt)    
    return graph
