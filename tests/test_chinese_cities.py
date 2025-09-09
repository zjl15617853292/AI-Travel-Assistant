import asyncio
from app.services.external.weather import WeatherService

async def test_chinese_cities_weather():
    """测试多个中文城市的天气获取"""
    print("测试中文城市天气获取...")
    
    weather_service = WeatherService()
    
    # 测试不同的中文城市
    cities = [
        "北京",
        "上海", 
        "广州",
        "深圳",
        "杭州",
        "南京",
        "成都",
        "西安",
        "武汉",
        "重庆"
    ]
    
    for city in cities:
        print(f"\n{'='*50}")
        print(f"测试城市: {city}")
        
        try:
            # 测试地理编码
            geo_result = await weather_service.geocode_location(city)
            if geo_result.get("success") and geo_result.get("locations"):
                location_data = geo_result["locations"][0]
                english_name = location_data.get("name", "未知")
                lat = location_data.get("lat", 0)
                lon = location_data.get("lon", 0)
                country = location_data.get("country", "未知")
                print(f"地理编码成功: {city} -> {english_name} ({country})")
                print(f"坐标: {lat}, {lon}")
            else:
                print(f"地理编码失败: {geo_result}")
                continue
            
            # 测试天气获取
            weather_result = await weather_service.get_current_weather(city)
            if "error" in weather_result:
                print(f"❌ 天气获取失败: {weather_result['error']}")
            else:
                temp = weather_result.get("main", {}).get("temp", "未知")
                desc = weather_result.get("weather", [{}])[0].get("description", "未知")
                name = weather_result.get("name", "未知")
                print(f"✅ 天气获取成功: {name}, {temp}°C, {desc}")
                
        except Exception as e:
            print(f"❌ 异常: {e}")

if __name__ == "__main__":
    asyncio.run(test_chinese_cities_weather())
