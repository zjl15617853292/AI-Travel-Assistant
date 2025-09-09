#!/usr/bin/env python3
"""
测试对话记忆功能
"""
import asyncio
import sys
import os
import requests
import json
import time

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_conversation_memory():
    """测试对话记忆功能"""
    print("🧠 测试对话记忆功能...")
    
    base_url = "http://localhost:8000"
    user_id = f"test_user_{int(time.time())}"
    
    # 定义一系列相关的对话
    conversations = [
        {
            "query": "我想去北京旅游3天，请推荐一下行程",
            "expected_context": "首次询问北京旅游"
        },
        {
            "query": "那边的天气怎么样？",
            "expected_context": "应该理解'那边'指的是北京"
        },
        {
            "query": "有什么特色美食推荐吗？",
            "expected_context": "应该推荐北京的特色美食"
        },
        {
            "query": "住宿方面有什么建议？",
            "expected_context": "应该推荐北京的住宿"
        },
        {
            "query": "从上海出发，交通怎么安排？",
            "expected_context": "应该理解从上海到北京的交通"
        }
    ]
    
    print(f"测试用户ID: {user_id}")
    print("=" * 50)
    
    # 逐个发送对话并观察上下文理解
    for i, conv in enumerate(conversations, 1):
        print(f"\n💬 第{i}轮对话:")
        print(f"用户: {conv['query']}")
        print(f"期望: {conv['expected_context']}")
        
        try:
            # 发送请求
            response = requests.post(
                f"{base_url}/api/v1/plan",
                json={
                    "user_id": user_id,
                    "query": conv["query"],
                    "destination": "北京" if i == 1 else None,  # 只在第一次指定目的地
                    "preferences": {
                        "budget": "中等",
                        "interests": ["文化", "美食", "住宿"]
                    }
                },
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ 助手回答: {result['response'][:200]}...")
                
                # 检查是否理解了上下文
                response_text = result['response'].lower()
                if i == 2 and "北京" in response_text:
                    print("✅ 上下文理解正确: 理解了'那边'指北京")
                elif i == 3 and ("北京" in response_text or "烤鸭" in response_text):
                    print("✅ 上下文理解正确: 推荐了北京美食")
                elif i == 4 and "北京" in response_text:
                    print("✅ 上下文理解正确: 推荐了北京住宿")
                elif i == 5 and ("上海" in response_text or "北京" in response_text):
                    print("✅ 上下文理解正确: 理解了上海到北京的交通")
                
                print(f"🔧 函数调用次数: {result.get('function_calls', 0)}")
                
            else:
                print(f"❌ 请求失败: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"❌ 发送请求失败: {str(e)}")
        
        # 短暂等待
        time.sleep(1)
    
    # 测试对话历史获取
    print(f"\n📜 测试对话历史获取...")
    try:
        response = requests.get(f"{base_url}/api/v1/conversation-history/{user_id}")
        if response.status_code == 200:
            history = response.json()
            print(f"✅ 成功获取对话历史: {history['total_turns']} 轮对话")
            
            for turn in history['conversation_history']:
                print(f"  - 轮次{turn['turn_id']}: {turn['user_message'][:50]}...")
                
        else:
            print(f"❌ 获取对话历史失败: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 获取对话历史异常: {str(e)}")
    
    # 测试清除对话历史
    print(f"\n🗑️ 测试清除对话历史...")
    try:
        response = requests.delete(f"{base_url}/api/v1/conversation-history/{user_id}")
        if response.status_code == 200:
            result = response.json()
            print(f"✅ {result['message']}")
            
            # 验证清除效果
            response = requests.get(f"{base_url}/api/v1/conversation-history/{user_id}")
            if response.status_code == 200:
                history = response.json()
                print(f"验证: 剩余对话轮次 {history['total_turns']}")
                
        else:
            print(f"❌ 清除对话历史失败: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 清除对话历史异常: {str(e)}")
    
    print(f"\n🏁 对话记忆功能测试完成!")

if __name__ == "__main__":
    test_conversation_memory()
