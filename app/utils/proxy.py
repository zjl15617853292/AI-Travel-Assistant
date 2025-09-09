"""
代理配置工具
"""
from typing import Dict, Any, Optional
from app.core.config import settings
import httpx

def get_proxy_config() -> Dict[str, Any]:
    """获取代理配置"""
    config = {'timeout': 30.0}
    
    if hasattr(settings, 'HTTP_PROXY') and settings.HTTP_PROXY:
        config['proxies'] = settings.HTTP_PROXY
    
    return config

def create_http_client() -> httpx.AsyncClient:
    """创建配置了代理的HTTP客户端"""
    return httpx.AsyncClient(**get_proxy_config())

def create_sync_http_client() -> httpx.Client:
    """创建配置了代理的同步HTTP客户端"""
    config = get_proxy_config()
    config.pop('timeout', None)  # 同步客户端使用不同的超时配置
    return httpx.Client(**config, timeout=30.0)
