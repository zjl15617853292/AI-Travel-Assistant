import asyncio
from app.services.external.weather import WeatherService

async def test_weather_service():
    """直接测试WeatherService"""
    print("开始测试WeatherService...")
    
    weather_service = WeatherService()
    
    # 测试获取当前天气
    print("\n1. 测试获取北京当前天气:")
    result = await weather_service.get_current_weather("北京")
    print(f"结果: {result}")
    
    # 测试地理编码
    print("\n2. 测试地理编码:")
    geocode_result = await weather_service.geocode_location("北京")
    print(f"地理编码结果: {geocode_result}")
    
    # 测试天气格式化
    if "error" not in result:
        print("\n3. 测试天气格式化:")
        formatted = weather_service.format_weather_for_llm(result)
        print(f"格式化后的天气信息:\n{formatted}")
    
    # 测试预报
    print("\n4. 测试天气预报:")
    forecast_result = await weather_service.get_weather_forecast("北京", 3)
    if "error" not in forecast_result:
        print(f"预报成功，包含 {len(forecast_result.get('list', []))} 个时间点")
    else:
        print(f"预报失败: {forecast_result}")

if __name__ == "__main__":
    asyncio.run(test_weather_service())
