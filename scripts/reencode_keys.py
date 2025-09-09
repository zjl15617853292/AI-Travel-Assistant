"""
重新编码API密钥
"""
from app.utils.api_key_manager import APIKeyManager
from dotenv import load_dotenv
import os

def main():
    # 加载环境变量
    load_dotenv()
    
    # 获取API密钥
    api_keys = {
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY", ""),
        "WEATHER_API_KEY": os.getenv("WEATHER_API_KEY", ""),
        "SERPAPI_KEY": os.getenv("SERPAPI_KEY", "")
    }
    
    # 检查是否有空值
    for key, value in api_keys.items():
        if not value:
            print(f"警告: {key} 为空")
    
    # 过滤掉空值
    api_keys = {k: v for k, v in api_keys.items() if v}
    
    # 创建管理器并编码
    manager = APIKeyManager()
    manager.encode_keys(api_keys)
    print("重新编码完成")
    
    # 测试解码
    decoded_keys = manager.decode_keys()
    for key in api_keys:
        decoded = decoded_keys.get(key, "")
        original = api_keys[key]
        if decoded == original:
            print(f"{key}: 编码解码成功 ✓")
        else:
            print(f"{key}: 编码解码失败 ✗")
            print(f"  原始: {original[:10]}...")
            print(f"  解码: {decoded[:10]}...")

if __name__ == "__main__":
    main()
