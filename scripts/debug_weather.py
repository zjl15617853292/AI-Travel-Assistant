import os
import asyncio
import httpx
import json
from datetime import datetime

# API配置
API_KEY = os.getenv("WEATHER_API_KEY", "请设置WEATHER_API_KEY环境变量")
BASE_URL = "http://api.openweathermap.org/data/2.5"
GEO_URL = "http://api.openweathermap.org/geo/1.0"
PROXY = "http://15.65.196.8:8080"

async def test_api_key():
    """测试API密钥有效性"""
    print("=== 测试API密钥有效性 ===")
    
    # 使用一个简单的天气查询测试API密钥
    url = f"{BASE_URL}/weather"
    params = {
        "q": "Beijing",
        "appid": API_KEY,
        "units": "metric"
    }
    
    try:
        async with httpx.AsyncClient(
            proxies={"http://": PROXY, "https://": PROXY},
            timeout=30.0
        ) as client:
            response = await client.get(url, params=params)
            print(f"状态码: {response.status_code}")
            print(f"响应头: {dict(response.headers)}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ API密钥有效")
                print(f"天气数据: {json.dumps(data, indent=2, ensure_ascii=False)}")
                return True
            else:
                print(f"❌ API调用失败")
                print(f"错误响应: {response.text}")
                return False
                
    except Exception as e:
        print(f"❌ 请求异常: {e}")
        return False

async def test_geocoding():
    """测试地理编码API"""
    print("\n=== 测试地理编码API ===")
    
    url = f"{GEO_URL}/direct"
    params = {
        "q": "Beijing,CN",
        "limit": 1,
        "appid": API_KEY
    }
    
    try:
        async with httpx.AsyncClient(
            proxies={"http://": PROXY, "https://": PROXY},
            timeout=30.0
        ) as client:
            response = await client.get(url, params=params)
            print(f"状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ 地理编码API正常")
                print(f"位置数据: {json.dumps(data, indent=2, ensure_ascii=False)}")
                return data
            else:
                print(f"❌ 地理编码API失败")
                print(f"错误响应: {response.text}")
                return None
                
    except Exception as e:
        print(f"❌ 地理编码请求异常: {e}")
        return None

async def test_weather_by_coordinates():
    """通过坐标测试天气API"""
    print("\n=== 通过坐标测试天气API ===")
    
    # 北京坐标
    lat, lon = 39.906217, 116.3912757
    
    url = f"{BASE_URL}/weather"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric",
        "lang": "zh_cn"
    }
    
    try:
        async with httpx.AsyncClient(
            proxies={"http://": PROXY, "https://": PROXY},
            timeout=30.0
        ) as client:
            response = await client.get(url, params=params)
            print(f"状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ 坐标天气API正常")
                print(f"天气数据: {json.dumps(data, indent=2, ensure_ascii=False)}")
                return data
            else:
                print(f"❌ 坐标天气API失败")
                print(f"错误响应: {response.text}")
                return None
                
    except Exception as e:
        print(f"❌ 坐标天气请求异常: {e}")
        return None

async def test_forecast():
    """测试天气预报API"""
    print("\n=== 测试天气预报API ===")
    
    # 北京坐标
    lat, lon = 39.906217, 116.3912757
    
    url = f"{BASE_URL}/forecast"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric",
        "lang": "zh_cn"
    }
    
    try:
        async with httpx.AsyncClient(
            proxies={"http://": PROXY, "https://": PROXY},
            timeout=30.0
        ) as client:
            response = await client.get(url, params=params)
            print(f"状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ 天气预报API正常")
                print(f"预报条目数: {len(data.get('list', []))}")
                if data.get('list'):
                    first_forecast = data['list'][0]
                    print(f"第一个预报: {json.dumps(first_forecast, indent=2, ensure_ascii=False)}")
                return data
            else:
                print(f"❌ 天气预报API失败")
                print(f"错误响应: {response.text}")
                return None
                
    except Exception as e:
        print(f"❌ 天气预报请求异常: {e}")
        return None

async def test_without_proxy():
    """测试不使用代理的情况"""
    print("\n=== 测试不使用代理 ===")
    
    url = f"{BASE_URL}/weather"
    params = {
        "q": "Beijing",
        "appid": API_KEY,
        "units": "metric"
    }
    
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url, params=params)
            print(f"状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ 不使用代理可以访问")
                return True
            else:
                print(f"❌ 不使用代理也失败")
                print(f"错误响应: {response.text}")
                return False
                
    except Exception as e:
        print(f"❌ 不使用代理请求异常: {e}")
        return False

async def main():
    """主诊断函数"""
    print(f"开始天气API诊断 - {datetime.now()}")
    print(f"API密钥: {API_KEY}")
    print(f"基础URL: {BASE_URL}")
    print(f"地理URL: {GEO_URL}")
    print(f"代理: {PROXY}")
    print("=" * 50)
    
    # 测试步骤
    results = {
        "api_key_valid": await test_api_key(),
        "geocoding_works": await test_geocoding() is not None,
        "weather_by_coords": await test_weather_by_coordinates() is not None,
        "forecast_works": await test_forecast() is not None,
        "works_without_proxy": await test_without_proxy()
    }
    
    print("\n" + "=" * 50)
    print("=== 诊断结果汇总 ===")
    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
    
    if all(results.values()):
        print("\n🎉 所有测试通过！天气API工作正常。")
    else:
        print("\n⚠️ 部分测试失败，需要进一步检查。")

if __name__ == "__main__":
    asyncio.run(main())
