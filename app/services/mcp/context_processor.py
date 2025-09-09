from typing import Dict, List, Any, Optional
from datetime import datetime
import json
from app.services.external.weather import WeatherService
from app.services.external.travel_apis import TravelAPIService

class MetaContextProcessor:
    """元上下文处理器 - 管理用户上下文、偏好和历史信息"""
    
    def __init__(self, context_window: int = 4000):
        self.context_window = context_window
        self.user_contexts = {}
        self.session_memories = {}
        
        # 初始化外部服务
        self.weather_service = WeatherService()
        self.travel_service = TravelAPIService()
    
    def add_user_context(self, user_id: str, context: Dict[str, Any]) -> None:
        """添加用户上下文信息"""
        if user_id not in self.user_contexts:
            self.user_contexts[user_id] = {
                "preferences": {},
                "travel_history": [],
                "current_session": [],
                "profile": {},
                "conversation_history": [],
                "last_interaction": None
            }
        
        self.user_contexts[user_id].update(context)
    
    def add_conversation_turn(self, user_id: str, user_message: str, bot_response: str, function_calls: List[str] = None) -> None:
        """添加对话轮次到历史记录"""
        if user_id not in self.user_contexts:
            self.add_user_context(user_id, {})
        
        conversation_turn = {
            "timestamp": datetime.now().isoformat(),
            "user_message": user_message,
            "bot_response": bot_response,
            "function_calls": function_calls or [],
            "turn_id": len(self.user_contexts[user_id]["conversation_history"]) + 1
        }
        
        # 添加到对话历史
        self.user_contexts[user_id]["conversation_history"].append(conversation_turn)
        self.user_contexts[user_id]["last_interaction"] = datetime.now().isoformat()
        
        # 保持对话历史在合理长度内（最近20轮对话）
        if len(self.user_contexts[user_id]["conversation_history"]) > 20:
            self.user_contexts[user_id]["conversation_history"] = \
                self.user_contexts[user_id]["conversation_history"][-20:]
    
    def get_recent_conversation(self, user_id: str, turns: int = 5) -> List[Dict[str, Any]]:
        """获取最近的对话历史"""
        if user_id not in self.user_contexts:
            return []
        
        conversation_history = self.user_contexts[user_id].get("conversation_history", [])
        return conversation_history[-turns:] if conversation_history else []
    
    def get_context_for_llm(self, user_id: str, query: str) -> str:
        """为LLM生成结构化的上下文信息"""
        if user_id not in self.user_contexts:
            return f"用户查询: {query}"
        
        context = self.user_contexts[user_id]
        recent_conversations = self.get_recent_conversation(user_id, 3)
        
        # 格式化对话历史
        conversation_text = "无历史对话"
        if recent_conversations:
            conversation_parts = []
            for turn in recent_conversations:
                conversation_parts.append(f"用户: {turn['user_message']}")
                conversation_parts.append(f"助手: {turn['bot_response'][:200]}...")
                if turn.get('function_calls'):
                    conversation_parts.append(f"功能调用: {', '.join(turn['function_calls'])}")
                conversation_parts.append("---")
            conversation_text = "\n".join(conversation_parts)
        
        # 获取当前时间信息
        current_time = datetime.now()
        current_season = self._get_current_season(current_time.month)
        
        context_prompt = f"""
当前时间信息:
- 今天的日期: {current_time.strftime('%Y-%m-%d')}
- 当前年份: {current_time.year}
- 当前季节: {current_season}

用户背景信息:
- 旅行偏好: {json.dumps(context.get('preferences', {}), ensure_ascii=False)}
- 历史行程: {context.get('travel_history', [])}
- 用户画像: {json.dumps(context.get('profile', {}), ensure_ascii=False)}

最近对话历史:
{conversation_text}

用户当前查询: {query}

请基于上述上下文信息和对话历史，提供连贯的、个性化的旅行建议。如果用户的问题与之前的对话相关，请保持话题的连贯性。
请始终使用当前的年份（{current_time.year}）来制定旅行计划和推荐时间。
"""
        return context_prompt
    
    def update_session_memory(self, user_id: str, interaction: Dict[str, Any]) -> None:
        """更新会话记忆"""
        if user_id not in self.user_contexts:
            self.add_user_context(user_id, {})
        
        interaction["timestamp"] = datetime.now().isoformat()
        self.user_contexts[user_id]["current_session"].append(interaction)
        
        # 限制会话记忆大小
        if len(self.user_contexts[user_id]["current_session"]) > 10:
            self.user_contexts[user_id]["current_session"] = \
                self.user_contexts[user_id]["current_session"][-10:]
    
    def _format_session_history(self, session: List[Dict]) -> str:
        """格式化会话历史"""
        if not session:
            return "无历史对话"
        
        formatted = []
        for item in session[-5:]:  # 只显示最近5条
            formatted.append(f"- {item.get('type', 'unknown')}: {item.get('content', '')}")
        
    async def get_enhanced_context_for_llm(self, user_id: str, query: str, destination: Optional[str] = None) -> str:
        """为LLM生成增强的上下文信息，包括实时数据"""
        base_context = self.get_context_for_llm(user_id, query)
        
        enhanced_context = [base_context]
        
        # 如果提到了目的地，获取相关实时信息
        if destination:
            # 获取天气信息
            weather_data = await self.weather_service.get_current_weather(destination)
            weather_text = self.weather_service.format_weather_for_llm(weather_data)
            enhanced_context.append(f"\n目的地天气信息:\n{weather_text}")
            
            # 获取景点信息
            attractions_data = await self.travel_service.get_attractions(destination)
            attractions_text = self.travel_service.format_travel_data_for_llm("attractions", attractions_data)
            enhanced_context.append(f"\n{attractions_text}")
            
            # 获取附近地点信息（使用地理编码）
            geo_data = await self.weather_service.geocode_location(destination)
            geo_text = self.weather_service.format_location_for_llm(geo_data)
            enhanced_context.append(f"\n{geo_text}")
        
        return "\n".join(enhanced_context)
    
    def _get_current_season(self, month: int) -> str:
        """获取当前季节"""
        if month in [12, 1, 2]:
            return "冬季"
        elif month in [3, 4, 5]:
            return "春季"
        elif month in [6, 7, 8]:
            return "夏季"
        else:  # month in [9, 10, 11]
            return "秋季"
