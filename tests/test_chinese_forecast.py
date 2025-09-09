import asyncio
from app.services.external.weather import WeatherService

async def test_chinese_cities_forecast():
    """测试中文城市的天气预报获取"""
    print("测试中文城市天气预报...")
    
    weather_service = WeatherService()
    
    # 测试几个主要城市的天气预报
    cities = ["广州", "杭州", "成都", "南京"]
    
    for city in cities:
        print(f"\n{'='*50}")
        print(f"测试城市预报: {city}")
        
        try:
            forecast_result = await weather_service.get_weather_forecast(city, days=3)
            
            if "error" in forecast_result:
                print(f"❌ 预报获取失败: {forecast_result['error']}")
            else:
                forecasts = forecast_result.get("list", [])
                city_name = forecast_result.get("city", {}).get("name", "未知")
                print(f"✅ 预报获取成功: {city_name}")
                print(f"预报条目数: {len(forecasts)}")
                
                # 显示前3个预报
                for i, forecast in enumerate(forecasts[:3]):
                    dt_txt = forecast.get("dt_txt", "未知时间")
                    temp = forecast.get("main", {}).get("temp", "未知")
                    desc = forecast.get("weather", [{}])[0].get("description", "未知")
                    print(f"  {i+1}. {dt_txt}: {temp}°C, {desc}")
                    
        except Exception as e:
            print(f"❌ 异常: {e}")

if __name__ == "__main__":
    asyncio.run(test_chinese_cities_forecast())
