from pydantic_settings import BaseSettings, SettingsConfigDict
import os

class Environment(BaseSettings):
    DEVELOPMENT: bool
    GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_CLIENT_ID: str = os.environ["GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_CLIENT_ID"]
    GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_CLIENT_SECRET: str = os.environ["GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_CLIENT_ID"]
    GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_REDIRECT_URI: str = "http://localhost:8000/api/v1/auth/google"
    GOOGLE_CREDENTIALS_SUMMARIES_WEBSITE_TOKEN_URL: str = "https://accounts.google.com/o/oauth2/token"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

