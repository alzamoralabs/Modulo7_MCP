from langchain_ollama import Ollama
from langchain.agents import create_agent
from langchain.tools import tool

llm = Ollama(model="llama3.2-latest")

@tool
def get_current_time():
    """Returns the current date and time as a string."""
    from datetime import datetime
    ## aqui puede ir un API call a un servicio de tiempo real, pero por simplicidad, solo devolvemos la hora local
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

agent = create_agent(
    llm=llm,
    tools=[get_current_time]
)

response = agent.ainvoke(
    {"messages": [{"role": "user", "content": "What is the current time?"}]}
)