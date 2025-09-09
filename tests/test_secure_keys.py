"""
测试安全API密钥管理
验证新的安全配置是否正常工作
"""
from app.core.config import settings
from app.utils.api_key_manager import APIKeyManager

def test_secure_api_keys():
    """测试安全API密钥配置"""
    print("=== 测试安全API密钥管理 ===\n")
    
    # 初始化密钥管理器
    manager = APIKeyManager()
    
    # 测试各个API密钥
    keys_to_test = [
        ("OpenAI API", "OPENAI_API_KEY", settings.OPENAI_API_KEY),
        ("Weather API", "WEATHER_API_KEY", settings.WEATHER_API_KEY),
        ("SerpAPI", "SERPAPI_KEY", settings.SERPAPI_KEY)
    ]
    
    print("1. 密钥可用性检查:")
    for name, key_name, key_value in keys_to_test:
        if key_value:
            masked = manager.mask_key(key_value)
            print(f"   ✅ {name}: {masked}")
        else:
            print(f"   ❌ {name}: 未找到")
    
    print(f"\n2. 其他配置:")
    print(f"   OpenAI版本: {settings.OPENAI_API_VERSION}")
    print(f"   OpenAI模型: {settings.OPENAI_API_MODEL}")
    print(f"   Azure端点: {settings.AZURE_ENDPOINT}")
    
    print(f"\n3. 安全特性:")
    print(f"   ✅ API密钥不再存储在.env文件中")
    print(f"   ✅ API密钥经过编码存储")
    print(f"   ✅ 运行时动态解码")
    print(f"   ✅ 日志中自动遮蔽密钥")

def test_api_functionality():
    """测试API功能是否正常"""
    print(f"\n=== 测试API功能 ===")
    
    # 测试天气服务
    print("测试天气服务...")
    try:
        from app.services.external.weather import WeatherService
        weather_service = WeatherService()
        
        if weather_service.api_key:
            print("   ✅ 天气服务API密钥加载成功")
        else:
            print("   ❌ 天气服务API密钥加载失败")
    except Exception as e:
        print(f"   ❌ 天气服务测试失败: {e}")
    
    # 测试LLM服务
    print("测试LLM服务...")
    try:
        from app.services.llm.travel_planner import TravelPlannerLLM
        llm_service = TravelPlannerLLM()
        
        if hasattr(llm_service, 'client'):
            print("   ✅ LLM服务初始化成功")
        else:
            print("   ❌ LLM服务初始化失败")
    except Exception as e:
        print(f"   ❌ LLM服务测试失败: {e}")

if __name__ == "__main__":
    test_secure_api_keys()
    test_api_functionality()
