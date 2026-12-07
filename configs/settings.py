from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    
    OPENAI_API:str
    DATABASE_URL: str = Field(validation_alias="DATABASE_URL")
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )
    
    
project_settings = Settings()
    