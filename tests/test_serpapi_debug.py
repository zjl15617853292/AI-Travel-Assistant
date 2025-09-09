#!/usr/bin/env python3
"""
SerpApi 诊断脚本
"""
import asyncio
import sys
import os
import httpx

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.config import settings
from app.utils.proxy import create_http_client

async def test_serpapi_direct():
    """直接测试SerpApi连接"""
    print("🔍 直接测试SerpApi连接...")
    
    api_key = settings.SERPAPI_KEY
    print(f"API Key: {api_key[:20]}...")
    
    # 测试参数
    params = {
        "engine": "google",
        "q": "北京旅游景点",
        "api_key": api_key,
        "location": "Beijing, China",
        "hl": "zh-cn",
        "gl": "cn"
    }
    
    async with create_http_client() as client:
        try:
            print("📡 发送请求到SerpApi...")
            response = await client.get(
                "https://serpapi.com/search",
                params=params,
                timeout=30.0
            )
            
            print(f"✅ 响应状态码: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ 成功！返回数据类型: {type(data)}")
                print(f"📊 数据键: {list(data.keys())}")
                
                if "organic_results" in data:
                    results = data["organic_results"]
                    print(f"🎯 找到 {len(results)} 个搜索结果")
                    for i, result in enumerate(results[:3], 1):
                        title = result.get("title", "无标题")
                        link = result.get("link", "无链接")
                        print(f"   {i}. {title[:50]}... - {link}")
                else:
                    print("⚠️ 没有找到organic_results")
                    
            else:
                print(f"❌ 请求失败: {response.status_code}")
                print(f"错误内容: {response.text}")
                
        except httpx.RequestError as e:
            print(f"❌ 网络请求错误: {str(e)}")
        except httpx.HTTPStatusError as e:
            print(f"❌ HTTP状态错误: {e.response.status_code}")
            print(f"错误内容: {e.response.text}")
        except Exception as e:
            print(f"❌ 未知错误: {str(e)}")

async def test_serpapi_params():
    """测试不同的参数组合"""
    print("\n🧪 测试不同的SerpApi参数...")
    
    api_key = settings.SERPAPI_KEY
    
    test_cases = [
        {
            "name": "基础搜索",
            "params": {
                "engine": "google",
                "q": "Beijing attractions",
                "api_key": api_key
            }
        },
        {
            "name": "本地搜索",
            "params": {
                "engine": "google_local",
                "q": "restaurants in Beijing",
                "api_key": api_key
            }
        },
        {
            "name": "简单查询",
            "params": {
                "q": "test",
                "api_key": api_key
            }
        }
    ]
    
    async with create_http_client() as client:
        for case in test_cases:
            print(f"\n📝 测试: {case['name']}")
            try:
                response = await client.get(
                    "https://serpapi.com/search",
                    params=case["params"],
                    timeout=15.0
                )
                
                print(f"   状态码: {response.status_code}")
                if response.status_code != 200:
                    print(f"   错误: {response.text[:200]}...")
                else:
                    data = response.json()
                    print(f"   成功: 返回 {len(data)} 个键")
                    
            except Exception as e:
                print(f"   异常: {str(e)}")

if __name__ == "__main__":
    asyncio.run(test_serpapi_direct())
    asyncio.run(test_serpapi_params())
