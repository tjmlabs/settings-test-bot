"""settings-test-bot's settings. config.schema.json is made from this model (TJM4-477)."""

from pydantic import BaseModel, Field, SecretStr


class Settings(BaseModel):
    model_config = {"extra": "forbid", "json_schema_extra": {"x-output": "config.json"}}

    store_name: str = Field("Test store", json_schema_extra={"x-access": "public"})
    retries: int = 3
    API_TOKEN: SecretStr | None = None
