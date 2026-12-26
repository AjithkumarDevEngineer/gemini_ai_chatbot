
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY"),
    http_options={"api_version": "v1beta"}
)

# Temporary conversation storage
conversation_history = {}


def run_agent_sync(conversation_id: str, user_message: str):

    previous = conversation_history.get(conversation_id)

    if previous:
        # Continue previous conversation
        interaction = client.interactions.create(
            agent="antigravity-preview-09-2026",
            previous_interaction_id=previous["interaction_id"],
            environment=previous["environment_id"],
            input=user_message,
        )

    else:
        # Start new conversation
        interaction = client.interactions.create(
            agent="antigravity-preview-09-2026",
            input=user_message,
            environment="remote",
        )

    # Save latest interaction details
    conversation_history[conversation_id] = {
        "interaction_id": interaction.id,
        "environment_id": interaction.environment_id,
    }

    return {
        "conversation_id": conversation_id,
        "interaction_id": interaction.id,
        "response": interaction.output_text,
    }


async def run_agent(conversation_id: str, user_message: str):
    import asyncio

    return await asyncio.to_thread(
        run_agent_sync,
        conversation_id,
        user_message
    )
