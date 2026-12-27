from typing import Literal, Self

from pydantic import PostgresDsn, SecretStr, computed_field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    PROJECT_NAME: str = "Excerpts"
    ENVIRONMENT: Literal["dev", "test", "prod"]

    # API
    API_PREFIX: str = "/api"
    API_OPENAPI_URL: str | None = None
    API_DOCS_URL: str | None = "/api/docs"
    API_STATIC_ASSETS_DIR: str = "/excerpts/assets"

    # Admin
    ADMIN_SECRET_KEY: SecretStr | None = None

    # Database
    ECHO_SQL: bool = False
    POSTGRES_USER: str = "user"
    POSTGRES_PASSWORD: str = "password"  # noqa: S105
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "dev"

    @computed_field
    @property
    def DATABASE_URL(self) -> str:  # noqa: N802
        dsn = PostgresDsn.build(
            scheme="postgresql+psycopg",
            username=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host=self.POSTGRES_HOST,
            port=self.POSTGRES_PORT,
            path=self.POSTGRES_DB,
        )
        return str(dsn)

    @model_validator(mode="after")
    def _enforce_non_default_secrets(self) -> Self:
        if self.POSTGRES_PASSWORD == "password" and self.ENVIRONMENT not in ["dev", "test"]:  # noqa: S105
            raise ValueError("Refusing to use default value for POSTGRES_PASSWORD.")

        if not self.ADMIN_SECRET_KEY and self.ENVIRONMENT not in ["dev", "test"]:
            raise ValueError("ADMIN_SECRET_KEY must be set.")

        return self


config = Config()  # pyright: ignore[reportCallIssue] - Values loaded from ENV.
