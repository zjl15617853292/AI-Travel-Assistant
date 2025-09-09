#!/usr/bin/env python3
"""
简化的SerpApi测试
"""
import asyncio
import sys
import os
import httpx

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.config import settings
from app.utils.proxy import create_http_client

async def simple_serpapi_test():
    """简化的SerpApi测试"""
    print("🔍 简化SerpApi测试...")
    
    api_key = settings.SERPAPI_KEY
    print(f"API Key: {api_key}")
    
    # 最简单的参数
    params = {
        "q": "北京景点",
        "api_key": api_key
    }
    
    async with create_http_client() as client:
        try:
            print("📡 发送请求...")
            response = await client.get(
                "https://serpapi.com/search",
                params=params,
                timeout=30.0
            )
            
            print(f"状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ 成功!")
                print(f"数据键: {list(data.keys())}")
                
                if "organic_results" in data:
                    results = data["organic_results"]
                    print(f"找到 {len(results)} 个结果")
                    for i, result in enumerate(results[:3], 1):
                        print(f"  {i}. {result.get('title', 'No title')}")
                        
            else:
                print(f"❌ 失败: {response.status_code}")
                print(f"响应内容: {response.text}")
                
        except Exception as e:
            print(f"❌ 异常: {str(e)}")
            import traceback
            traceback.print_exc()

async def test_serpapi_with_engine():
    """测试带engine参数的SerpApi"""
    print("\n🔍 测试带engine参数...")
    
    api_key = settings.SERPAPI_KEY
    
    params = {
        "engine": "google",
        "q": "Beijing attractions",
        "api_key": api_key
    }
    
    async with create_http_client() as client:
        try:
            response = await client.get(
                "https://serpapi.com/search",
                params=params,
                timeout=30.0
            )
            
            print(f"状态码: {response.status_code}")
            
            if response.status_code == 400:
                error_data = response.json()
                print(f"错误详情: {error_data}")
            elif response.status_code == 200:
                print("✅ 成功!")
                data = response.json()
                print(f"数据键: {list(data.keys())}")
                
        except Exception as e:
            print(f"❌ 异常: {str(e)}")

if __name__ == "__main__":
    asyncio.run(simple_serpapi_test())
    asyncio.run(test_serpapi_with_engine())
