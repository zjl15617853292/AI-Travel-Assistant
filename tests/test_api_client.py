#!/usr/bin/env python3
"""
TravelHelper API 客户端测试
"""
import asyncio
import httpx
import json

async def test_travel_api():
    """测试旅行规划API"""
    print("🚀 测试TravelHelper API...")
    
    base_url = "http://localhost:8000"
    
    # 测试健康检查
    print("\n💚 测试健康检查...")
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{base_url}/health")
            print(f"健康检查状态: {response.status_code}")
            if response.status_code == 200:
                print(f"响应: {response.json()}")
        except Exception as e:
            print(f"❌ 健康检查失败: {str(e)}")
    
    # 测试旅行规划
    print("\n🎯 测试旅行规划...")
    travel_request = {
        "user_id": "test_user_123",
        "query": "我想去北京旅游3天，请帮我制定一个详细的行程计划",
        "destination": "北京",
        "preferences": {
            "budget": "中等",
            "interests": ["历史文化", "美食", "购物"],
            "accommodation": "酒店"
        }
    }
    
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            response = await client.post(
                f"{base_url}/api/v1/travel/plan",
                json=travel_request
            )
            print(f"旅行规划状态: {response.status_code}")
            if response.status_code == 200:
                result = response.json()
                print(f"✅ 成功生成旅行计划!")
                print(f"📝 回答: {result['response'][:300]}...")
                print(f"💡 建议数量: {len(result.get('suggestions', []))}")
                print(f"💰 预估费用: {result.get('estimated_cost', '未知')}")
                print(f"🔧 函数调用次数: {result.get('function_calls', 0)}")
            else:
                print(f"❌ 请求失败: {response.status_code}")
                print(f"错误: {response.text}")
        except Exception as e:
            print(f"❌ 旅行规划测试失败: {str(e)}")
    
    # 测试快速搜索
    print("\n🔍 测试快速搜索...")
    search_request = {
        "query": "北京天气",
        "location": "北京",
        "search_type": "weather"
    }
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(
                f"{base_url}/api/v1/travel/quick-search",
                json=search_request
            )
            print(f"快速搜索状态: {response.status_code}")
            if response.status_code == 200:
                result = response.json()
                print(f"✅ 搜索成功!")
                print(f"📊 结果: {str(result)[:200]}...")
            else:
                print(f"❌ 快速搜索失败: {response.status_code}")
                print(f"错误: {response.text}")
        except Exception as e:
            print(f"❌ 快速搜索测试失败: {str(e)}")
    
    print("\n🏁 API测试完成!")

if __name__ == "__main__":
    asyncio.run(test_travel_api())
