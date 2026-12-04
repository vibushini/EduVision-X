"""
Application settings.

TODO: Load configuration from environment variables.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """TODO: Define application configuration fields."""

    app_name: str = "EduVision X"
    debug: bool = False
    database_url: str = "postgresql://user:password@localhost:5432/eduvision_x"

    class Config:
        env_file = ".env"


settings = Settings()
