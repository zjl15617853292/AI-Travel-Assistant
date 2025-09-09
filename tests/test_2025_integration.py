import asyncio
from app.services.llm.travel_planner import TravelPlannerLLM
from app.services.mcp.context_processor import MetaContextProcessor

async def test_year_2025_integration():
    """测试2025年信息在完整系统中的应用"""
    print("=== 测试2025年时间信息集成 ===")
    
    travel_llm = TravelPlannerLLM()
    mcp = MetaContextProcessor()
    
    user_id = "test_user_2025"
    
    # 测试1: 询问今年的旅行建议
    print("\n1. 测试今年旅行建议")
    query1 = "请推荐今年秋天去日本旅游的最佳时间"
    context1 = mcp.get_context_for_llm(user_id, query1)
    
    try:
        result1 = await travel_llm.generate_plan(context1)
        response1 = result1['response']
        print(f"回复: {response1[:200]}...")
        
        if "2025" in response1:
            print("✅ 正确使用了2025年")
        else:
            print("❌ 没有明确提及2025年")
            
    except Exception as e:
        print(f"❌ 测试1失败: {e}")
    
    # 测试2: 询问明年的计划
    print("\n2. 测试明年旅行计划")
    query2 = "我想明年春天去欧洲，现在开始计划合适吗？"
    context2 = mcp.get_context_for_llm(user_id, query2)
    
    try:
        result2 = await travel_llm.generate_plan(context2)
        response2 = result2['response']
        print(f"回复: {response2[:200]}...")
        
        if "2026" in response2:
            print("✅ 正确推算了明年是2026年")
        elif "2025" in response2:
            print("⚠️ 提及了今年2025年，但可能没有正确理解'明年'")
        else:
            print("❌ 时间信息不清晰")
            
    except Exception as e:
        print(f"❌ 测试2失败: {e}")
    
    # 测试3: 具体日期规划
    print("\n3. 测试具体日期规划")
    query3 = "我计划2025年12月去三亚度假，请帮我制定行程"
    context3 = mcp.get_context_for_llm(user_id, query3)
    
    try:
        result3 = await travel_llm.generate_plan(context3)
        response3 = result3['response']
        print(f"回复: {response3[:200]}...")
        
        if "2025年12月" in response3 or "12月" in response3:
            print("✅ 正确处理了具体的2025年12月时间")
        else:
            print("❌ 没有正确处理具体时间")
            
    except Exception as e:
        print(f"❌ 测试3失败: {e}")

if __name__ == "__main__":
    asyncio.run(test_year_2025_integration())
