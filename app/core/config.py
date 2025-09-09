from typing import Optional
from pydantic_settings import BaseSettings
import os
import json
import base64

class SecureKeyLoader:
    """独立的安全密钥加载器"""
    
    @staticmethod
    def _simple_decode(encoded_text: str) -> str:
        """简单解码"""
        try:
            # 反向操作
            # 先解第二次base64
            decoded = base64.b64decode(encoded_text.encode()).decode('latin-1')
            # 反向异或
            result = ""
            for i, char in enumerate(decoded):
                result += chr(ord(char) ^ (i % 7 + 1))
            # 解第一次base64
            return base64.b64decode(result.encode()).decode()
        except:
            return ""
    
    @staticmethod
    def get_key(key_name: str) -> Optional[str]:
        """获取特定的API密钥"""
        encoded_file = "keys.encoded"
        
        if not os.path.exists(encoded_file):
            return None
        
        try:
            with open(encoded_file, 'r') as file:
                encoded_keys = json.load(file)
            
            encoded_value = encoded_keys.get(key_name)
            if encoded_value:
                return SecureKeyLoader._simple_decode(encoded_value)
        
        except Exception:
            pass
        
        return None

class Settings(BaseSettings):
    # 应用基本设置
    APP_NAME: str = "TravelHelper"
    DEBUG: bool = True
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # API密钥 - 使用安全加载器
    @property
    def OPENAI_API_KEY(self) -> Optional[str]:
        """获取OpenAI API密钥"""
        return SecureKeyLoader.get_key("OPENAI_API_KEY")
    
    @property
    def WEATHER_API_KEY(self) -> Optional[str]:
        """获取天气API密钥"""
        return SecureKeyLoader.get_key("WEATHER_API_KEY")
    
    @property
    def SERPAPI_KEY(self) -> Optional[str]:
        """获取SerpAPI密钥"""
        return SecureKeyLoader.get_key("SERPAPI_KEY")
    
    # 其他配置
    OPENAI_API_VERSION: Optional[str] = "2024-08-01-preview"
    OPENAI_API_MODEL: Optional[str] = "gpt-4o"
    AZURE_ENDPOINT: Optional[str] = "https://jense-m5vusc00-eastus2.cognitiveservices.azure.com"
    
    # 数据库设置
    DATABASE_URL: str = "sqlite:///./travel_helper.db"
    
    # 代理设置
    PROXY_HOST: Optional[str] = "15.65.196.8"
    PROXY_PORT: Optional[int] = 8080
    HTTP_PROXY: Optional[str] = "http://15.65.196.8:8080"
    HTTPS_PROXY: Optional[str] = "http://15.65.196.8:8080"
    
    # MCP设置
    MCP_CONTEXT_WINDOW: int = 4000
    MCP_MEMORY_SIZE: int = 100
    
    model_config = {
        "env_file": ".env",
        "extra": "allow"  # 允许额外的环境变量
    }

settings = Settings()
