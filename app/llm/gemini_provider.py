
import json

from google import genai
from google.genai import types

from app.core.config import settings
from app.llm.provider import LLMProvider


class GeminiProvider(LLMProvider):

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.llm_api_key
        )
        self.model = settings.llm_model

    async def generate(self, messages, tools=None):
        # Convert chat messages into Gemini contents.
        contents = []

        for message in messages:
            role = message.get("role", "user")

            if role == "system":
                continue

            contents.append(
                types.Content(
                    role="model" if role == "assistant" else "user",
                    parts=[
                        types.Part.from_text(
                            text=message.get("content") or ""
                        )
                    ],
                )
            )

        config = types.GenerateContentConfig(
            temperature=0.2,
        )

        response = await self.client.aio.models.generate_content(
            model=self.model,
            contents=contents,
            config=config,
        )

        return {
            "content": response.text,
            "tool_calls": [],
            "raw": response,
        }
