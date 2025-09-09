import asyncio
from app.services.llm.travel_planner import TravelPlannerLLM
from app.services.mcp.context_processor import MetaContextProcessor

async def test_complete_weather_system():
    """测试完整的天气系统集成"""
    print("开始测试完整的天气系统集成...")
    
    # 初始化服务
    travel_llm = TravelPlannerLLM()
    mcp = MetaContextProcessor()
    
    user_id = "test_user_weather"
    
    # 测试1: 直接天气查询
    print("\n1. 测试直接天气查询")
    query1 = "今天北京的天气怎么样？"
    context1 = mcp.get_context_for_llm(user_id, query1)
    
    try:
        result1 = await travel_llm.generate_plan(context1)
        print(f"✅ 天气查询成功")
        print(f"回复内容: {result1['response'][:300]}...")
        print(f"函数调用次数: {result1.get('function_calls', 0)}")
        
        # 记录对话
        mcp.add_conversation_turn(
            user_id=user_id,
            user_message=query1,
            bot_response=result1["response"],
            function_calls=["get_weather"]
        )
        
    except Exception as e:
        print(f"❌ 天气查询失败: {e}")
    
    # 测试2: 旅行规划中的天气信息
    print("\n2. 测试旅行规划中的天气信息")
    query2 = "我想去上海旅游3天，请告诉我当地的天气情况并推荐合适的活动"
    context2 = await mcp.get_enhanced_context_for_llm(user_id, query2, "上海")
    
    try:
        result2 = await travel_llm.generate_plan(context2)
        print(f"✅ 旅行规划成功")
        print(f"回复内容: {result2['response'][:300]}...")
        print(f"函数调用次数: {result2.get('function_calls', 0)}")
        
        # 记录对话
        mcp.add_conversation_turn(
            user_id=user_id,
            user_message=query2,
            bot_response=result2["response"],
            function_calls=["get_weather", "get_attractions"]
        )
        
    except Exception as e:
        print(f"❌ 旅行规划失败: {e}")
    
    # 测试3: 多城市天气对比
    print("\n3. 测试多城市天气对比")
    query3 = "对比一下北京、上海、广州三个城市的天气情况"
    context3 = mcp.get_context_for_llm(user_id, query3)
    
    try:
        result3 = await travel_llm.generate_plan(context3)
        print(f"✅ 多城市天气对比成功")
        print(f"回复内容: {result3['response'][:300]}...")
        print(f"函数调用次数: {result3.get('function_calls', 0)}")
        
    except Exception as e:
        print(f"❌ 多城市天气对比失败: {e}")
    
    # 显示对话历史
    print("\n4. 对话历史记录")
    conversation_history = mcp.get_recent_conversation(user_id)
    print(f"记录了 {len(conversation_history)} 轮对话")
    
    for i, turn in enumerate(conversation_history[:3], 1):  # 只显示前3轮
        print(f"第{i}轮:")
        print(f"  用户: {turn['user_message'][:50]}...")
        print(f"  助手: {turn['bot_response'][:50]}...")
        print(f"  函数调用: {turn.get('function_calls', [])}")

if __name__ == "__main__":
    asyncio.run(test_complete_weather_system())
