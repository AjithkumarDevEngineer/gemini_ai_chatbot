from llm.llm_client import ask_llm
from .genai_agent import run_agent

async def run_chat(conversation_id: str, user_message: str):
    return await run_agent(conversation_id, user_message)