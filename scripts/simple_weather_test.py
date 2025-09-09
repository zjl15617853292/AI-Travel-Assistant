import os
"""
简单的天气API测试
"""
import asyncio
import httpx

async def simple_weather_test():
    api_key = os.getenv("WEATHER_API_KEY", "请设置WEATHER_API_KEY环境变量")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                "http://api.openweathermap.org/data/2.5/weather",
                params={
                    "q": "Beijing",
                    "appid": api_key,
                    "units": "metric"
                }
            )
            
            print(f"状态码: {response.status_code}")
            print(f"响应: {response.text}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"城市: {data.get('name')}")
                print(f"温度: {data.get('main', {}).get('temp')}°C")
            elif response.status_code == 401:
                print("❌ API密钥无效或未激活")
            
        except Exception as e:
            print(f"错误: {e}")

if __name__ == "__main__":
    asyncio.run(simple_weather_test())
