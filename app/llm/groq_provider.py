
from openai import AsyncOpenAI

from app.core.config import settings
from app.llm.provider import LLMProvider


class GroqProvider(LLMProvider):

    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=settings.llm_api_key,
            base_url="https://api.groq.com/openai/v1",
        )
        self.model = settings.llm_model

    async def generate(self, messages, tools=None):
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            tools=tools or None,
            tool_choice="auto" if tools else "none",
            temperature=0.2,
        )

        message = response.choices[0].message

        return {
            "content": message.content,
            "tool_calls": [
                {
                    "id": call.id,
                    "name": call.function.name,
                    "arguments": call.function.arguments,
                }
                for call in (message.tool_calls or [])
            ],
            "raw": response,
        }
