"""
测试OpenWeatherMap API密钥
运行此脚本来验证您的API密钥是否有效
"""

import httpx
import asyncio
from app.core.config import settings

async def test_weather_api():
    """测试天气API"""
    if not settings.WEATHER_API_KEY:
        print("❌ WEATHER_API_KEY 未配置")
        print("请在 .env 文件中添加: WEATHER_API_KEY=your_api_key_here")
        return False
    
    # 测试API调用
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                "http://api.openweathermap.org/data/2.5/weather",
                params={
                    "q": "Beijing,CN",
                    "appid": settings.WEATHER_API_KEY,
                    "units": "metric",
                    "lang": "zh_cn"
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                print("✅ 天气API测试成功!")
                print(f"📍 城市: {data.get('name', 'Unknown')}")
                print(f"🌡️ 温度: {data.get('main', {}).get('temp', 'N/A')}°C")
                print(f"☁️ 天气: {data.get('weather', [{}])[0].get('description', 'N/A')}")
                return True
            elif response.status_code == 401:
                print("❌ API密钥无效")
                print("请检查您的WEATHER_API_KEY是否正确")
                return False
            else:
                print(f"❌ API调用失败: {response.status_code}")
                print(f"响应: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ 网络错误: {str(e)}")
            return False

if __name__ == "__main__":
    print("🔍 测试OpenWeatherMap API密钥...")
    asyncio.run(test_weather_api())
