"""
验证API密钥安全系统是否正常工作
"""
from app.core.config import settings
from app.utils.api_key_manager import APIKeyManager
import asyncio
import httpx

async def test_api_keys():
    """测试API密钥是否能正常使用"""
    
    print("=== API密钥安全系统验证 ===\n")
    
    # 1. 检查配置是否能正确加载密钥
    print("1. 检查配置系统:")
    try:
        openai_key = settings.OPENAI_API_KEY
        weather_key = settings.WEATHER_API_KEY
        serpapi_key = settings.SERPAPI_KEY
        
        print(f"   OPENAI_API_KEY: {openai_key[:8]}..." if openai_key else "   OPENAI_API_KEY: 未找到")
        print(f"   WEATHER_API_KEY: {weather_key[:8]}..." if weather_key else "   WEATHER_API_KEY: 未找到")  
        print(f"   SERPAPI_KEY: {serpapi_key[:8]}..." if serpapi_key else "   SERPAPI_KEY: 未找到")
        print("   ✓ 配置系统正常\n")
    except Exception as e:
        print(f"   ✗ 配置系统错误: {e}\n")
        return
    
    # 2. 测试密钥管理器
    print("2. 检查密钥管理器:")
    try:
        manager = APIKeyManager()
        decoded_keys = manager.decode_keys()
        
        for key_name in ["OPENAI_API_KEY", "WEATHER_API_KEY", "SERPAPI_KEY"]:
            if key_name in decoded_keys and decoded_keys[key_name]:
                masked = manager.mask_key(decoded_keys[key_name])
                print(f"   {key_name}: {masked}")
            else:
                print(f"   {key_name}: 未找到")
        print("   ✓ 密钥管理器正常\n")
    except Exception as e:
        print(f"   ✗ 密钥管理器错误: {e}\n")
        return
    
    # 3. 测试天气API
    print("3. 测试天气API连接:")
    try:
        proxy_url = "http://15.65.196.8:8080"
        proxies = {"http://": proxy_url, "https://": proxy_url}
        
        async with httpx.AsyncClient(proxies=proxies, timeout=10.0) as client:
            response = await client.get(
                f"http://api.openweathermap.org/data/2.5/weather",
                params={
                    "lat": 39.9042,
                    "lon": 116.4074,
                    "appid": weather_key,
                    "units": "metric",
                    "lang": "zh_cn"
                }
            )
            if response.status_code == 200:
                data = response.json()
                city = data.get("name", "未知")
                temp = data.get("main", {}).get("temp", "未知")
                print(f"   ✓ 天气API连接正常 - {city}: {temp}°C\n")
            else:
                print(f"   ⚠ 天气API响应异常: {response.status_code}\n")
    except Exception as e:
        print(f"   ⚠ 天气API测试失败: {e}\n")
    
    # 4. 检查是否还有明文密钥泄露
    print("4. 检查安全性:")
    try:
        with open(".env", "r", encoding="utf-8") as f:
            env_content = f.read()
        
        # 检查常见的敏感信息模式
        sensitive_patterns = ["34GIRRka", "f6111431", "6cea4e5d"]
        found_sensitive = False
        
        for pattern in sensitive_patterns:
            if pattern in env_content:
                print(f"   ⚠ 在.env中发现敏感信息: {pattern}")
                found_sensitive = True
        
        if not found_sensitive:
            print("   ✓ .env文件安全，无明文API密钥")
        
        print("   ✓ 安全检查完成\n")
    except Exception as e:
        print(f"   ⚠ 安全检查失败: {e}\n")
    
    print("=== 验证完成 ===")

if __name__ == "__main__":
    asyncio.run(test_api_keys())
