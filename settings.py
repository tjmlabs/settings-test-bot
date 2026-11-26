"""tag-test-bot's settings, to try the Hub's settings schema check (TJM4-477)."""

from pydantic import BaseModel, Field, SecretStr


class Settings(BaseModel):
    model_config = {"extra": "forbid", "json_schema_extra": {"x-output": "config.json"}}

    store_name: str = Field("Test store", json_schema_extra={"x-access": "readonly"})
    retries: int = 3
    API_TOKEN: SecretStr | None = None
