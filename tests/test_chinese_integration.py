import asyncio
from app.services.llm.travel_planner import TravelPlannerLLM
from app.services.mcp.context_processor import MetaContextProcessor

async def test_chinese_cities_integration():
    """测试中文城市在完整系统中的天气集成"""
    print("=== 测试中文城市天气系统集成 ===")
    
    travel_llm = TravelPlannerLLM()
    mcp = MetaContextProcessor()
    
    user_id = "test_chinese_cities"
    
    # 测试多个中文城市的天气查询
    cities_queries = [
        ("广州", "广州今天天气怎么样？"),
        ("杭州", "杭州适合现在去旅游吗？天气如何？"),
        ("成都", "成都这几天的天气预报如何？"),
        ("南京", "南京的天气情况和旅游建议")
    ]
    
    for city, query in cities_queries:
        print(f"\n{'='*60}")
        print(f"测试城市: {city}")
        print(f"用户查询: {query}")
        
        try:
            # 获取增强上下文
            context = await mcp.get_enhanced_context_for_llm(user_id, query, city)
            
            # 调用LLM生成回复
            result = await travel_llm.generate_plan(context)
            
            print(f"✅ 系统回复:")
            response = result['response']
            print(f"{response[:300]}...")
            
            print(f"函数调用次数: {result.get('function_calls', 0)}")
            
            # 检查回复中是否包含天气信息
            weather_keywords = ["温度", "天气", "°C", "多云", "晴", "雨", "阴"]
            has_weather = any(keyword in response for keyword in weather_keywords)
            
            if has_weather:
                print("✅ 回复包含天气信息")
            else:
                print("❌ 回复可能缺少天气信息")
                
        except Exception as e:
            print(f"❌ 测试失败: {e}")

if __name__ == "__main__":
    asyncio.run(test_chinese_cities_integration())
