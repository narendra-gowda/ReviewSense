from langchain.agents import create_agent
from agent.tools import tools
from template.agent_prompt import retrieval_agent_prompt
from utils.modelConfig import get_model

model = get_model()
agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=retrieval_agent_prompt
)