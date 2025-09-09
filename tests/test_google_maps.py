"""
测试新的Google Maps API密钥
"""

import asyncio
import os
import httpx

async def test_new_google_maps_api():
    """测试新的Google Maps API密钥"""
    print("🗺️ 测试新的Google Maps API密钥...")
    
    api_key = os.getenv("SERPAPI_KEY", "请设置SERPAPI_KEY环境变量")
    proxy = "http://15.65.196.8:8080"
    
    async with httpx.AsyncClient(proxies=proxy, timeout=30.0) as client:
        try:
            # 测试地理编码API
            response = await client.get(
                "https://maps.googleapis.com/maps/api/geocode/json",
                params={
                    "address": "北京天安门",
                    "key": api_key,
                    "language": "zh-CN"
                }
            )
            
            print(f"   状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"   API状态: {data.get('status')}")
                
                if data.get("status") == "OK":
                    print("   ✅ Google Maps API测试成功!")
                    result = data.get("results", [{}])[0]
                    print(f"   📍 地址: {result.get('formatted_address')}")
                    
                    # 测试附近搜索
                    location = result.get('geometry', {}).get('location', {})
                    if location:
                        print(f"   📌 坐标: {location.get('lat')}, {location.get('lng')}")
                        
                        # 测试Places API
                        places_response = await client.get(
                            "https://maps.googleapis.com/maps/api/place/nearbysearch/json",
                            params={
                                "location": f"{location['lat']},{location['lng']}",
                                "radius": 1000,
                                "type": "tourist_attraction",
                                "key": api_key,
                                "language": "zh-CN"
                            }
                        )
                        
                        if places_response.status_code == 200:
                            places_data = places_response.json()
                            if places_data.get("status") == "OK":
                                places = places_data.get("results", [])
                                print(f"   🎭 找到 {len(places)} 个附近景点")
                                if places:
                                    print(f"   🏛️ 示例景点: {places[0].get('name')}")
                            else:
                                print(f"   ⚠️ Places API状态: {places_data.get('status')}")
                    
                    return True
                    
                elif data.get("status") == "REQUEST_DENIED":
                    print("   ❌ API密钥被拒绝")
                    if "error_message" in data:
                        print(f"   错误信息: {data['error_message']}")
                    return False
                    
                elif data.get("status") == "OVER_QUERY_LIMIT":
                    print("   ❌ API调用次数超限")
                    return False
                    
                else:
                    print(f"   ❌ API错误: {data.get('status')}")
                    if "error_message" in data:
                        print(f"   错误信息: {data['error_message']}")
                    return False
            else:
                print(f"   ❌ HTTP错误: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"   ❌ 请求失败: {str(e)}")
            return False

async def test_maps_api_quota():
    """测试API配额和限制"""
    print("\n📊 测试API配额...")
    
    api_key = os.getenv("SERPAPI_KEY", "请设置SERPAPI_KEY环境变量")
    proxy = "http://15.65.196.8:8080"
    
    # 测试多个城市
    cities = ["北京", "上海", "广州", "深圳", "杭州"]
    
    async with httpx.AsyncClient(proxies=proxy, timeout=30.0) as client:
        success_count = 0
        
        for city in cities:
            try:
                response = await client.get(
                    "https://maps.googleapis.com/maps/api/geocode/json",
                    params={
                        "address": city,
                        "key": api_key,
                        "language": "zh-CN"
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get("status") == "OK":
                        success_count += 1
                        print(f"   ✅ {city}: 成功")
                    else:
                        print(f"   ❌ {city}: {data.get('status')}")
                else:
                    print(f"   ❌ {city}: HTTP {response.status_code}")
                    
                # 添加小延迟避免速率限制
                await asyncio.sleep(0.5)
                
            except Exception as e:
                print(f"   ❌ {city}: {str(e)}")
        
        print(f"\n   📈 成功率: {success_count}/{len(cities)} ({success_count/len(cities)*100:.1f}%)")
        return success_count == len(cities)

async def main():
    """主测试函数"""
    print("=" * 60)
    print("🗺️ Google Maps API密钥测试")
    print("=" * 60)
    
    # 基础API测试
    basic_test = await test_new_google_maps_api()
    
    # 配额测试
    quota_test = await test_maps_api_quota()
    
    print("\n" + "=" * 60)
    print("📊 测试结果总结:")
    print("=" * 60)
    
    print(f"   基础功能: {'✅ 通过' if basic_test else '❌ 失败'}")
    print(f"   配额测试: {'✅ 通过' if quota_test else '❌ 失败'}")
    
    if basic_test and quota_test:
        print("\n🎉 Google Maps API配置完美！可以正常使用所有功能。")
    elif basic_test:
        print("\n⚠️ Google Maps API基础功能正常，但可能有配额限制。")
    else:
        print("\n❌ Google Maps API配置有问题，请检查密钥或权限设置。")

if __name__ == "__main__":
    asyncio.run(main())
