from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator


class Settings(BaseSettings):
    app_name: str = "Atlas Enterprise RAG"
    version: str = "1.0.0"
    environment: str = "development"
    api_prefix: str = "/api/v1"
    cors_origins: list[str] = ["http://localhost:5173"]
    docs_enabled: bool = True
    auth_mode: str = "development"
    oidc_issuer_url: str = "http://localhost:8080/realms/atlas"
    oidc_audience: str = "atlas-api"
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "atlas_chunks"
    ollama_base_url: str = "http://localhost:11434"
    chat_model: str = "llama3.1:8b"
    database_url: str = "sqlite:///./atlas.db"
    s3_endpoint: str = "http://localhost:9000"
    s3_access_key: str = "minio"
    s3_secret_key: str = "miniosecret"
    s3_bucket: str = "atlas-documents"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_origins(cls, value):
        return [x.strip() for x in value.split(",")] if isinstance(value, str) else value


settings = Settings()
