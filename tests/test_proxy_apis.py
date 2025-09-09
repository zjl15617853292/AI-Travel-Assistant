"""
支持代理的API测试脚本
"""

import asyncio
import httpx
import os

# 设置代理
PROXY = "http://15.65.196.8:8080"

async def test_weather_with_proxy():
    """测试天气API（带代理）"""
    print("🌤️ 测试天气API（带代理）...")
    
    api_key = os.getenv("WEATHER_API_KEY", "请设置WEATHER_API_KEY环境变量")
    
    async with httpx.AsyncClient(proxies=PROXY, timeout=30.0) as client:
        try:
            response = await client.get(
                "http://api.openweathermap.org/data/2.5/weather",
                params={
                    "q": "Beijing",
                    "appid": api_key,
                    "units": "metric"
                }
            )
            
            print(f"   状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("   ✅ 天气API测试成功!")
                print(f"   📍 城市: {data.get('name')}")
                print(f"   🌡️ 温度: {data.get('main', {}).get('temp')}°C")
                print(f"   ☁️ 天气: {data.get('weather', [{}])[0].get('description')}")
                return True
            else:
                print(f"   ❌ API返回错误: {response.status_code}")
                print(f"   响应: {response.text}")
                return False
                
        except Exception as e:
            print(f"   ❌ 请求失败: {str(e)}")
            return False

async def test_google_maps_with_proxy():
    """测试Google Maps API（带代理）"""
    print("\n🗺️ 测试Google Maps API（带代理）...")
    
    api_key = os.getenv("SERPAPI_KEY", "请设置SERPAPI_KEY环境变量")
    
    async with httpx.AsyncClient(proxies=PROXY, timeout=30.0) as client:
        try:
            response = await client.get(
                "https://maps.googleapis.com/maps/api/geocode/json",
                params={
                    "address": "北京",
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
                    return True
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

async def test_azure_openai_with_proxy():
    """测试Azure OpenAI（带代理）"""
    print("\n🤖 测试Azure OpenAI（带代理）...")
    
    try:
        from openai import AzureOpenAI
        import httpx
        
        # 创建带代理的HTTP客户端
        http_client = httpx.Client(
            proxies=PROXY,
            timeout=30.0
        )
        
        client = AzureOpenAI(
            api_key=os.getenv("OPENAI_API_KEY", "请设置OPENAI_API_KEY环境变量"),
            api_version="2024-08-01-preview",
            azure_endpoint="https://jense-m5vusc00-eastus2.cognitiveservices.azure.com",
            http_client=http_client
        )
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "user", "content": "说'你好'"}
            ],
            max_tokens=10
        )
        
        print("   ✅ Azure OpenAI测试成功!")
        print(f"   📝 响应: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"   ❌ Azure OpenAI测试失败: {str(e)}")
        return False

async def test_direct_connection():
    """测试不使用代理的直接连接"""
    print("\n🔗 测试直接连接（无代理）...")
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get("https://httpbin.org/ip")
            
            if response.status_code == 200:
                print("   ✅ 直接连接测试成功!")
                print(f"   📍 当前IP: {response.json().get('origin')}")
                return True
            else:
                print(f"   ❌ 直接连接失败: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"   ❌ 直接连接测试失败: {str(e)}")
        return False

async def test_proxy_connection():
    """测试代理连接"""
    print("\n🌐 测试代理连接...")
    
    try:
        async with httpx.AsyncClient(proxies=PROXY, timeout=30.0) as client:
            response = await client.get("https://httpbin.org/ip")
            
            if response.status_code == 200:
                print("   ✅ 代理连接测试成功!")
                print(f"   📍 代理IP: {response.json().get('origin')}")
                return True
            else:
                print(f"   ❌ 代理连接失败: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"   ❌ 代理连接测试失败: {str(e)}")
        return False

async def main():
    """主测试函数"""
    print("=" * 60)
    print("🌐 网络连接和API测试 (支持代理)")
    print("=" * 60)
    print(f"代理设置: {PROXY}")
    
    # 基础连接测试
    await test_direct_connection()
    await test_proxy_connection()
    
    # API测试
    tests = [
        ("天气API", test_weather_with_proxy),
        ("Google Maps API", test_google_maps_with_proxy),
        ("Azure OpenAI", test_azure_openai_with_proxy),
    ]
    
    results = {}
    for name, test_func in tests:
        results[name] = await test_func()
    
    # 总结
    print("\n" + "=" * 60)
    print("📊 测试结果总结:")
    print("=" * 60)
    
    passed = sum(results.values())
    total = len(results)
    
    for name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"   {name}: {status}")
    
    print(f"\n🎯 总体结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 恭喜！所有API都可以通过代理正常访问！")
    else:
        print("⚠️ 部分API仍有问题，可能需要检查密钥或网络设置")

if __name__ == "__main__":
    asyncio.run(main())
