"""settings-test-bot's settings. config.schema.json is made from this model (TJM4-477)."""

from pydantic import BaseModel, Field, SecretStr


class Settings(BaseModel):
    model_config = {"json_schema_extra": {"x-output": "config.json"}}

    store_name: str = Field("Test store", json_schema_extra={"x-access": "public"})
    retries: int | str = 3
    API_TOKEN: SecretStr | None = None
    city: str | None = None
    region: str = "north"
    correct: str | None = None
    notes: str | None = Field(None, json_schema_extra={"x-access": "admin-only"})
    client_flag: bool = Field(False, json_schema_extra={"x-access": "public"})
    options: dict[str, str] = Field(default_factory=dict, json_schema_extra={"x-access": "public"})
