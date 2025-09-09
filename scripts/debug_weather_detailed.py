import asyncio
from app.utils.proxy import create_http_client
from app.core.config import settings

async def debug_weather_api():
    """调试天气API调用"""
    print("调试天气API调用...")
    
    api_key = settings.WEATHER_API_KEY
    base_url = "http://api.openweathermap.org/data/2.5"
    
    print(f"API密钥: {api_key}")
    print(f"基础URL: {base_url}")
    
    # 测试不同的location格式
    locations = ["北京", "Beijing", "Beijing,CN"]
    
    for location in locations:
        print(f"\n测试位置: {location}")
        
        async with create_http_client() as client:
            try:
                url = f"{base_url}/weather"
                params = {
                    "q": location,
                    "appid": api_key,
                    "units": "metric",
                    "lang": "zh_cn"
                }
                
                print(f"请求URL: {url}")
                print(f"请求参数: {params}")
                
                response = await client.get(url, params=params)
                print(f"响应状态码: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"✅ 成功获取天气数据")
                    print(f"城市: {data.get('name')}")
                    print(f"温度: {data.get('main', {}).get('temp')}°C")
                else:
                    print(f"❌ 请求失败")
                    print(f"响应内容: {response.text}")
                    
            except Exception as e:
                print(f"❌ 异常: {e}")

if __name__ == "__main__":
    asyncio.run(debug_weather_api())
