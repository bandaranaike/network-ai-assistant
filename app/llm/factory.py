
from app.core.config import settings

from app.llm.openai_provider import OpenAIProvider
from app.llm.groq_provider import GroqProvider
from app.llm.gemini_provider import GeminiProvider


def get_llm_provider():

    providers = {
        "openai": OpenAIProvider,
        "groq": GroqProvider,
        "gemini": GeminiProvider,
    }

    provider = providers.get(settings.llm_provider.lower())

    if not provider:
        raise ValueError(
            f"Unsupported LLM provider: {settings.llm_provider}"
        )

    return provider()
