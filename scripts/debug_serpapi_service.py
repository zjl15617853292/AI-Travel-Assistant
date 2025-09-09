#!/usr/bin/env python3
"""
SerpApi服务详细调试
"""
import asyncio
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.external.serpapi import SerpAPIService

async def debug_serpapi_service():
    """调试SerpApi服务"""
    print("🔧 调试SerpApi服务...")
    
    service = SerpAPIService()
    print(f"API Key: {service.api_key[:20] if service.api_key else 'None'}...")
    print(f"Base URL: {service.base_url}")
    
    # 测试景点搜索
    print("\n🏛️ 测试景点搜索...")
    try:
        result = await service.search_attractions("北京", "博物馆")
        print(f"结果类型: {type(result)}")
        print(f"结果键: {list(result.keys())}")
        if "error" in result:
            print(f"❌ 错误: {result['error']}")
        else:
            print(f"✅ 成功: {len(result.get('attractions', []))} 个景点")
    except Exception as e:
        print(f"❌ 异常: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(debug_serpapi_service())
