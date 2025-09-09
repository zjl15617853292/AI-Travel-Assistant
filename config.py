import os
from typing import Optional
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # 应用基本设置
    APP_NAME: str = "TravelHelper"
    DEBUG: bool = True
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # API密钥 - 已迁移到加密存储系统
    OPENAI_API_KEY: Optional[str] = None  # 从keys.encoded加载
    OPENAI_API_VERSION: Optional[str] = "2024-08-01-preview"
    OPENAI_API_MODEL: Optional[str] = "gpt-4o"
    AZURE_ENDPOINT: Optional[str] = "https://jense-m5vusc00-eastus2.cognitiveservices.azure.com"
    WEATHER_API_KEY: Optional[str] = None  # 从keys.encoded加载
    GOOGLE_MAPS_API_KEY: Optional[str] = None  # 从keys.encoded加载
    
    # 数据库设置
    DATABASE_URL: str = "sqlite:///./travel_helper.db"
    
    # MCP设置
    MCP_CONTEXT_WINDOW: int = 4000
    MCP_MEMORY_SIZE: int = 100
    
    model_config = {
        "env_file": ".env",
        "extra": "allow"
    }

settings = Settings()
