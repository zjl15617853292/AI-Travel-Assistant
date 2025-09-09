"""
全面测试所有API密钥的有效性
"""

import asyncio
import httpx
from app.core.config import settings

async def test_azure_openai():
    """测试Azure OpenAI服务"""
    print("🔍 测试Azure OpenAI服务...")
    try:
        from openai import AzureOpenAI
        
        client = AzureOpenAI(
            api_key=settings.OPENAI_API_KEY,
            api_version=settings.OPENAI_API_VERSION,
            azure_endpoint=settings.AZURE_ENDPOINT
        )
        
        response = client.chat.completions.create(
            model=settings.OPENAI_API_MODEL,
            messages=[
                {"role": "user", "content": "说'你好'"}
            ],
            max_tokens=10
        )
        
        print("✅ Azure OpenAI测试成功!")
        print(f"📝 响应: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ Azure OpenAI测试失败: {str(e)}")
        return False

async def test_weather_api():
    """测试天气API"""
    print("\n🌤️ 测试天气API...")
    try:
        async with httpx.AsyncClient() as client:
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
            else:
                print(f"❌ 天气API测试失败: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"❌ 天气API测试失败: {str(e)}")
        return False

async def test_google_maps_api():
    """测试Google Maps API"""
    print("\n🗺️ 测试Google Maps API...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                "https://maps.googleapis.com/maps/api/geocode/json",
                params={
                    "address": "北京",
                    "key": settings.GOOGLE_MAPS_API_KEY,
                    "language": "zh-CN"
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "OK":
                    print("✅ Google Maps API测试成功!")
                    result = data.get("results", [{}])[0]
                    print(f"📍 地址: {result.get('formatted_address', 'N/A')}")
                    return True
                else:
                    print(f"❌ Google Maps API错误: {data.get('status')}")
                    return False
            else:
                print(f"❌ Google Maps API测试失败: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"❌ Google Maps API测试失败: {str(e)}")
        return False

async def test_travel_planner_integration():
    """测试旅行规划师集成"""
    print("\n🎯 测试智能旅行规划集成...")
    try:
        from app.services.llm.travel_planner import TravelPlannerLLM
        
        planner = TravelPlannerLLM()
        result = await planner.generate_plan("我想去北京旅游3天，预算5000元")
        
        print("✅ 旅行规划集成测试成功!")
        print(f"📝 规划结果: {result['response'][:100]}...")
        print(f"🔧 函数调用次数: {result.get('function_calls', 0)}")
        return True
        
    except Exception as e:
        print(f"❌ 旅行规划集成测试失败: {str(e)}")
        return False

async def main():
    """主测试函数"""
    print("=" * 60)
    print("🧪 智能旅行规划助手 - API密钥测试")
    print("=" * 60)
    
    # 检查配置
    print("📋 配置检查:")
    print(f"   Azure端点: {settings.AZURE_ENDPOINT}")
    print(f"   OpenAI模型: {settings.OPENAI_API_MODEL}")
    print(f"   API版本: {settings.OPENAI_API_VERSION}")
    print(f"   天气API密钥: {'已配置' if settings.WEATHER_API_KEY else '未配置'}")
    print(f"   地图API密钥: {'已配置' if settings.GOOGLE_MAPS_API_KEY else '未配置'}")
    
    # 运行测试
    tests = [
        ("Azure OpenAI", test_azure_openai),
        ("天气API", test_weather_api),
        ("Google Maps API", test_google_maps_api),
        ("旅行规划集成", test_travel_planner_integration),
    ]
    
    results = {}
    for name, test_func in tests:
        try:
            if asyncio.iscoroutinefunction(test_func):
                results[name] = await test_func()
            else:
                results[name] = test_func()
        except Exception as e:
            print(f"❌ {name} 测试出现异常: {str(e)}")
            results[name] = False
    
    # 总结
    print("\n" + "=" * 60)
    print("📊 测试结果总结:")
    print("=" * 60)
    
    passed = sum(results.values())
    total = len(results)
    
    for name, passed in results.items():
        status = "✅ 通过" if passed else "❌ 失败"
        print(f"   {name}: {status}")
    
    print(f"\n🎯 总体结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 恭喜！所有API都配置正确，应用已准备就绪！")
        print("🚀 您现在可以启动应用: python main.py")
    else:
        print("⚠️ 部分API配置有问题，请检查相关配置")
    
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
