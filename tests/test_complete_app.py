#!/usr/bin/env python3
"""
完整的旅行助手功能测试
"""
import asyncio
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.llm.travel_planner import TravelPlannerLLM
from app.services.mcp.context_processor import MetaContextProcessor

async def test_travel_planner():
    """测试旅行规划助手的完整功能"""
    print("🎯 测试旅行规划助手...")
    
    # 初始化服务
    travel_llm = TravelPlannerLLM()
    mcp = MetaContextProcessor()
    
    # 测试用户ID
    user_id = "test_user_001"
    
    # 添加用户偏好
    user_preferences = {
        "budget": "中等",
        "travel_style": "文化探索",
        "accommodation": "酒店",
        "transportation": "飞机+地铁",
        "interests": ["历史文化", "美食", "购物"]
    }
    
    mcp.add_user_context(user_id, {"preferences": user_preferences})
    print(f"✅ 已添加用户偏好: {user_preferences}")
    
    # 测试场景
    test_scenarios = [
        {
            "query": "我想去北京旅游3天，请帮我制定详细的行程计划",
            "destination": "北京"
        },
        {
            "query": "查询一下上海的天气情况",
            "destination": "上海"
        },
        {
            "query": "帮我找找东京的地理位置信息",
            "destination": "东京"
        }
    ]
    
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"\n📝 测试场景 {i}: {scenario['query']}")
        print("=" * 50)
        
        try:
            # 获取增强的上下文
            context_prompt = await mcp.get_enhanced_context_for_llm(
                user_id, scenario["query"], scenario["destination"]
            )
            print(f"🔍 上下文提示: {context_prompt[:200]}...")
            
            # 生成旅行计划
            result = await travel_llm.generate_plan(context_prompt)
            
            print(f"✅ 生成成功!")
            print(f"📝 回答: {result['response'][:300]}...")
            print(f"💡 建议数量: {len(result.get('suggestions', []))}")
            print(f"💰 预估费用: {result.get('estimated_cost', '未知')}")
            print(f"🔧 函数调用次数: {result.get('function_calls', 0)}")
            
            if result.get('suggestions'):
                print("📋 建议列表:")
                for j, suggestion in enumerate(result['suggestions'][:3], 1):
                    print(f"   {j}. {suggestion}")
            
        except Exception as e:
            print(f"❌ 测试失败: {str(e)}")
            import traceback
            traceback.print_exc()
    
    print("\n🏁 旅行规划助手测试完成!")

async def test_function_calls():
    """测试各个函数调用功能"""
    print("\n🔧 测试函数调用功能...")
    
    travel_llm = TravelPlannerLLM()
    
    # 测试天气查询
    print("\n☀️ 测试天气查询...")
    weather_result = await travel_llm._get_weather_tool("北京")
    print(f"天气查询结果: {str(weather_result)[:200]}...")
    
    # 测试地理编码
    print("\n🗺️ 测试地理编码...")
    geo_result = await travel_llm._geocode_location_tool("东京")
    print(f"地理编码结果: {str(geo_result)[:200]}...")
    
    # 测试景点查询
    print("\n🏛️ 测试景点查询...")
    attractions_result = await travel_llm._get_attractions_tool("巴黎")
    print(f"景点查询结果: {str(attractions_result)[:200]}...")
    
    print("✅ 函数调用测试完成!")

if __name__ == "__main__":
    asyncio.run(test_function_calls())
    asyncio.run(test_travel_planner())
