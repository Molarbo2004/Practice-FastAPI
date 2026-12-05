from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    cors_origins: list[str] = field(default_factory=lambda: ["*"])


def get_settings() -> Settings:
    return Settings(
        DATABASE_URL="postgresql+psycopg://postgres:admin@127.0.0.1:5432/postgres"
    )
