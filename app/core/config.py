
from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    app_name: str = "Network AI Assistant"
    app_env: str = "development"

    llm_provider: str = "openai"
    llm_api_key: str = Field(validation_alias=AliasChoices("LLM_API_KEY", "OPENAI_API_KEY"))
    llm_base_url: str | None = None
    llm_model: str = Field(validation_alias=AliasChoices("LLM_MODEL", "OPENAI_MODEL"))

    network_api_base_url: str = ""
    network_api_token: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()
