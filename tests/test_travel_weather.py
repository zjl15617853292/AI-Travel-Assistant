import asyncio
import httpx
import json

async def test_travel_weather_api():
    """测试TravelHelper的天气API接口"""
    
    # 测试服务器是否运行
    try:
        async with httpx.AsyncClient() as client:
            # 测试health endpoint
            response = await client.get("http://localhost:8000/health")
            if response.status_code == 200:
                print("✅ 服务器运行正常")
            else:
                print("❌ 服务器异常")
                return
    except Exception as e:
        print(f"❌ 无法连接到服务器: {e}")
        return
    
    # 测试天气快速查询
    weather_request = {
        "query": "北京天气",
        "location": "北京",
        "search_type": "weather"
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "http://localhost:8000/api/travel/quick-search",
                json=weather_request,
                timeout=30.0
            )
            
            print(f"天气查询状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ 天气查询成功")
                print(f"响应数据: {json.dumps(data, indent=2, ensure_ascii=False)}")
            else:
                print(f"❌ 天气查询失败")
                print(f"错误响应: {response.text}")
                
    except Exception as e:
        print(f"❌ 天气查询异常: {e}")
    
    # 测试完整的旅行计划（包含天气）
    travel_request = {
        "user_id": "test_user_001",
        "query": "我想去北京旅游，请告诉我当地的天气情况",
        "destination": "北京"
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "http://localhost:8000/api/travel/plan",
                json=travel_request,
                timeout=60.0
            )
            
            print(f"\n旅行计划状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ 旅行计划生成成功")
                print(f"响应内容: {data.get('response', '')[:500]}...")
                print(f"函数调用次数: {data.get('function_calls', 0)}")
            else:
                print(f"❌ 旅行计划生成失败")
                print(f"错误响应: {response.text}")
                
    except Exception as e:
        print(f"❌ 旅行计划生成异常: {e}")

if __name__ == "__main__":
    asyncio.run(test_travel_weather_api())
