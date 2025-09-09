import requests
import json

def test_api():
    """测试TravelHelper API"""
    base_url = "http://localhost:8000"
    
    # 测试健康检查
    print("🔍 测试健康检查...")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
    except Exception as e:
        print(f"❌ 健康检查失败: {e}")
    
    # 测试根路径
    print("\n🔍 测试根路径...")
    try:
        response = requests.get(f"{base_url}/")
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
    except Exception as e:
        print(f"❌ 根路径测试失败: {e}")
    
    # 测试旅行规划API
    print("\n🔍 测试旅行规划API...")
    try:
        data = {
            "user_id": "test_user_123",
            "query": "我想去北京旅游3天",
            "destination": "北京",
            "preferences": {
                "budget": "中等",
                "interests": ["历史文化", "美食"]
            }
        }
        
        response = requests.post(
            f"{base_url}/api/v1/plan",
            json=data,
            timeout=60
        )
        
        print(f"状态码: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"✅ 成功!")
            print(f"回答: {result['response'][:200]}...")
            print(f"建议数量: {len(result.get('suggestions', []))}")
            print(f"函数调用: {result.get('function_calls', 0)}")
        else:
            print(f"❌ 失败: {response.text}")
            
    except Exception as e:
        print(f"❌ 旅行规划API测试失败: {e}")

if __name__ == "__main__":
    test_api()
