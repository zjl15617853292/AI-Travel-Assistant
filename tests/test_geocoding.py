#!/usr/bin/env python3
"""
测试地理编码功能
"""
import asyncio
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.external.weather import WeatherService

async def test_geocoding():
    """测试地理编码功能"""
    print("🌍 测试地理编码功能...")
    
    weather_service = WeatherService()
    
    test_locations = [
        "北京",
        "Beijing, China", 
        "上海",
        "Shanghai",
        "Paris, France",
        "东京"
    ]
    
    for location in test_locations:
        print(f"\n📍 正在查询: {location}")
        try:
            result = await weather_service.geocode_location(location)
            
            if "error" in result:
                print(f"❌ 查询失败: {result['error']}")
            else:
                formatted = weather_service.format_location_for_llm(result)
                print(f"✅ 查询成功:")
                print(formatted)
                
                # 显示原始数据的前3个结果
                locations = result.get("locations", [])
                if locations:
                    print(f"📊 找到 {len(locations)} 个匹配的地点")
                    for i, loc in enumerate(locations[:3], 1):
                        name = loc.get("name", "未知")
                        country = loc.get("country", "")
                        lat = loc.get("lat", "N/A")
                        lon = loc.get("lon", "N/A")
                        print(f"   {i}. {name}, {country} ({lat}, {lon})")
                        
        except Exception as e:
            print(f"❌ 异常: {str(e)}")
    
    print("\n🏁 地理编码测试完成!")

async def test_weather_with_coordinates():
    """使用地理编码获取坐标后查询天气"""
    print("\n🌤️ 测试地理编码+天气查询...")
    
    weather_service = WeatherService()
    
    # 先获取北京的坐标
    print("📍 获取北京的地理编码...")
    geo_result = await weather_service.geocode_location("北京")
    
    if "error" not in geo_result and geo_result.get("locations"):
        location = geo_result["locations"][0]
        lat = location.get("lat")
        lon = location.get("lon")
        print(f"✅ 北京坐标: {lat}, {lon}")
        
        # 使用坐标查询附近的天气站
        print("🌡️ 查询附近天气站...")
        stations_result = await weather_service.get_nearby_weather_stations(lat, lon, 5)
        
        if "error" not in stations_result:
            stations = stations_result.get("list", [])
            print(f"✅ 找到 {len(stations)} 个附近的天气站:")
            for i, station in enumerate(stations[:3], 1):
                name = station.get("name", "未知")
                weather = station.get("weather", [{}])[0]
                description = weather.get("description", "")
                temp = station.get("main", {}).get("temp", "N/A")
                print(f"   {i}. {name}: {description}, {temp}°C")
        else:
            print(f"❌ 天气站查询失败: {stations_result.get('error')}")
    else:
        print("❌ 地理编码失败")

if __name__ == "__main__":
    asyncio.run(test_geocoding())
    asyncio.run(test_weather_with_coordinates())
