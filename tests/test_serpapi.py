#!/usr/bin/env python3
"""
测试SerpApi搜索功能
"""
import asyncio
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.external.serpapi import SerpAPIService

async def test_serpapi_functions():
    """测试SerpApi各种搜索功能"""
    print("🔍 测试SerpApi搜索功能...")
    
    serp_service = SerpAPIService()
    
    # 检查API密钥配置
    if not serp_service.api_key:
        print("⚠️ SerpApi API密钥未配置，演示模拟结果...")
        print("💡 要获取真实结果，请：")
        print("   1. 访问 https://serpapi.com/dashboard")
        print("   2. 注册免费账户（250次/月）")
        print("   3. 获取API密钥并添加到.env文件：SERPAPI_KEY=your_key_here")
        return
    
    test_scenarios = [
        {
            "name": "景点搜索",
            "function": "search_attractions", 
            "params": {"location": "巴黎", "category": "博物馆"}
        },
        {
            "name": "餐厅搜索",
            "function": "search_restaurants",
            "params": {"location": "东京", "cuisine": "寿司"}
        },
        {
            "name": "酒店搜索", 
            "function": "search_hotels",
            "params": {"location": "纽约", "check_in": "2025-10-01", "check_out": "2025-10-05"}
        },
        {
            "name": "旅行攻略搜索",
            "function": "search_travel_info",
            "params": {"query": "巴黎旅游攻略 最佳路线", "location": "巴黎"}
        }
    ]
    
    for scenario in test_scenarios:
        print(f"\n🎯 测试 {scenario['name']}...")
        print("=" * 50)
        
        try:
            # 获取方法并调用
            method = getattr(serp_service, scenario['function'])
            result = await method(**scenario['params'])
            
            if "error" in result:
                print(f"❌ 搜索失败: {result['error']}")
            else:
                print("✅ 搜索成功!")
                
                # 格式化显示结果
                if scenario['function'] == 'search_attractions':
                    formatted = serp_service.format_for_llm(result, "attractions")
                elif scenario['function'] == 'search_restaurants':
                    formatted = serp_service.format_for_llm(result, "restaurants")
                elif scenario['function'] == 'search_hotels':
                    formatted = serp_service.format_for_llm(result, "hotels")
                else:
                    formatted = serp_service.format_for_llm(result, "general")
                
                print(f"📝 格式化结果:\n{formatted}")
                
                # 显示原始数据统计
                if 'attractions' in result:
                    print(f"📊 找到 {len(result['attractions'])} 个景点")
                elif 'places' in result:
                    print(f"📊 找到 {len(result['places'])} 个地点")
                elif 'hotels' in result:
                    print(f"📊 找到 {len(result['hotels'])} 个酒店")
                elif 'results' in result:
                    print(f"📊 找到 {len(result['results'])} 个结果")
                
        except Exception as e:
            print(f"❌ 测试异常: {str(e)}")
            import traceback
            traceback.print_exc()
    
    print("\n🏁 SerpApi功能测试完成!")

async def demo_serpapi_integration():
    """演示SerpApi与LLM的集成"""
    print("\n🤖 演示SerpApi与LLM集成...")
    
    from app.services.llm.travel_planner import TravelPlannerLLM
    
    travel_llm = TravelPlannerLLM()
    
    # 测试各个工具函数
    test_calls = [
        {
            "name": "餐厅搜索工具",
            "function": travel_llm._search_restaurants_tool,
            "params": {"location": "北京", "cuisine": "烤鸭"}
        },
        {
            "name": "旅行信息搜索工具", 
            "function": travel_llm._search_travel_info_tool,
            "params": {"query": "北京三日游攻略", "location": "北京"}
        }
    ]
    
    for test_call in test_calls:
        print(f"\n🔧 测试 {test_call['name']}...")
        try:
            result = await test_call['function'](**test_call['params'])
            
            if "error" in result:
                print(f"❌ 调用失败: {result.get('error', '未知错误')}")
            else:
                print("✅ 调用成功!")
                formatted_result = result.get('formatted_result', '无格式化结果')
                print(f"📝 LLM格式化结果:\n{formatted_result}")
                
        except Exception as e:
            print(f"❌ 调用异常: {str(e)}")
    
    print("\n✨ SerpApi集成演示完成!")

if __name__ == "__main__":
    asyncio.run(test_serpapi_functions())
    asyncio.run(demo_serpapi_integration())
