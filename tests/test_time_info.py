import asyncio
from app.services.llm.travel_planner import TravelPlannerLLM
from app.services.mcp.context_processor import MetaContextProcessor
from datetime import datetime

async def test_current_time_info():
    """测试当前时间信息是否正确传递给LLM"""
    print("测试当前时间信息传递...")
    
    # 初始化服务
    travel_llm = TravelPlannerLLM()
    mcp = MetaContextProcessor()
    
    user_id = "test_user_time"
    
    # 测试查询，明确要求提供当前年份
    query = "现在是什么时候？今年是哪一年？请告诉我现在的季节和日期"
    
    print(f"用户查询: {query}")
    current_date = datetime.now().strftime('%Y-%m-%d')
    print(f"实际当前时间: {current_date}")
    
    # 获取上下文
    context = mcp.get_context_for_llm(user_id, query)
    print(f"\n生成的上下文包含时间信息:")
    print("=" * 50)
    context_lines = context.split('\n')
    for line in context_lines[:10]:  # 只显示前10行
        if '时间' in line or '年份' in line or '季节' in line or '日期' in line:
            print(f">>> {line}")
    print("=" * 50)
    
    # 调用LLM
    try:
        result = await travel_llm.generate_plan(context)
        print(f"\n✅ LLM回复:")
        print(result['response'])
        
        # 检查回复中是否包含正确的年份
        if "2025" in result['response']:
            print("\n✅ LLM正确识别了当前年份2025")
        else:
            print("\n❌ LLM可能没有正确识别当前年份")
            
        # 检查是否包含季节信息
        seasons = ["春季", "夏季", "秋季", "冬季"]
        found_season = any(season in result['response'] for season in seasons)
        if found_season:
            print("✅ LLM包含了季节信息")
        else:
            print("❌ LLM没有包含季节信息")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")

    # 测试旅行规划中的时间应用
    print(f"\n{'='*60}")
    print("测试旅行规划中的时间应用...")
    query2 = "我想下个月去北京旅游，请推荐合适的时间和活动"
    
    try:
        context2 = await mcp.get_enhanced_context_for_llm(user_id, query2, "北京")
        result2 = await travel_llm.generate_plan(context2)
        
        print(f"\n✅ 旅行规划回复:")
        print(result2['response'][:500] + "...")
        
        # 检查是否使用了正确的年份
        if "2025" in result2['response']:
            print("\n✅ 旅行规划使用了正确的2025年")
        elif "2023" in result2['response'] or "2024" in result2['response']:
            print(f"\n❌ 旅行规划仍在使用过时的年份")
        else:
            print(f"\n⚠️ 旅行规划没有明确提及年份")
            
    except Exception as e:
        print(f"❌ 旅行规划测试失败: {e}")

if __name__ == "__main__":
    asyncio.run(test_current_time_info())
