from google import genai

from config.settings import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


async def ask_llm(prompt: str):

    response = await client.aio.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents=prompt
    )

    return response.text