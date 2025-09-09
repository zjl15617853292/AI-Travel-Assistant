from typing import Dict, List, Any, Optional
from openai import AzureOpenAI
import json
import re
from datetime import datetime, timedelta
from app.core.config import settings
from app.services.external.weather import WeatherService
from app.services.external.travel_apis import TravelAPIService
from app.services.external.serpapi import SerpAPIService

class TravelPlannerLLM:
    """基于LLM的旅行规划服务"""
    
    def __init__(self):
        from app.utils.proxy import create_sync_http_client
        
        # 创建带代理的HTTP客户端
        http_client = create_sync_http_client() if hasattr(settings, 'HTTP_PROXY') and settings.HTTP_PROXY else None
        
        self.client = AzureOpenAI(
            api_key=settings.OPENAI_API_KEY,
            api_version=settings.OPENAI_API_VERSION,
            azure_endpoint=settings.AZURE_ENDPOINT,
            http_client=http_client
        )
        self.weather_service = WeatherService()
        self.travel_service = TravelAPIService()
        self.serp_service = SerpAPIService()
        
        # 定义可用的函数工具
        self.available_functions = {
            "get_weather": self._get_weather_tool,
            "search_flights": self._search_flights_tool,
            "search_hotels": self._search_hotels_tool,
            "get_attractions": self._get_attractions_tool,
            "geocode_location": self._geocode_location_tool,
            "search_restaurants": self._search_restaurants_tool,
            "search_travel_info": self._search_travel_info_tool
        }
    
    async def generate_plan(self, context_prompt: str) -> Dict[str, Any]:
        """生成旅行计划，支持函数调用"""
        try:
            # 定义函数工具描述
            tools = [
                {
                    "type": "function",
                    "function": {
                        "name": "get_weather",
                        "description": "获取指定城市的天气信息",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "city": {"type": "string", "description": "城市名称"},
                                "country": {"type": "string", "description": "国家名称（可选）"}
                            },
                            "required": ["city"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "search_flights",
                        "description": "搜索航班信息",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "origin": {"type": "string", "description": "出发城市"},
                                "destination": {"type": "string", "description": "目的地城市"},
                                "departure_date": {"type": "string", "description": "出发日期 (YYYY-MM-DD)"},
                                "return_date": {"type": "string", "description": "返程日期 (YYYY-MM-DD，可选)"},
                                "adults": {"type": "integer", "description": "成人乘客数量", "default": 1}
                            },
                            "required": ["origin", "destination", "departure_date"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "search_hotels",
                        "description": "搜索酒店信息",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "location": {"type": "string", "description": "酒店位置"},
                                "check_in": {"type": "string", "description": "入住日期 (YYYY-MM-DD)"},
                                "check_out": {"type": "string", "description": "退房日期 (YYYY-MM-DD)"},
                                "adults": {"type": "integer", "description": "成人数量", "default": 2},
                                "rooms": {"type": "integer", "description": "房间数量", "default": 1}
                            },
                            "required": ["location", "check_in", "check_out"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "get_attractions",
                        "description": "获取指定地点的景点信息",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "location": {"type": "string", "description": "地点名称"},
                                "category": {"type": "string", "description": "景点类别（可选）"}
                            },
                            "required": ["location"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "geocode_location",
                        "description": "获取地点的地理编码信息（经纬度）",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "location": {"type": "string", "description": "地点名称"}
                            },
                            "required": ["location"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "search_restaurants",
                        "description": "搜索餐厅和美食信息",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "location": {"type": "string", "description": "地点名称"},
                                "cuisine": {"type": "string", "description": "菜系类型（可选）"}
                            },
                            "required": ["location"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "search_travel_info",
                        "description": "搜索旅行相关信息和攻略",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "query": {"type": "string", "description": "搜索查询内容"},
                                "location": {"type": "string", "description": "相关地点（可选）"}
                            },
                            "required": ["query"]
                        }
                    }
                }
            ]
            
            response = self.client.chat.completions.create(
                model=settings.OPENAI_API_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": f"""你是一个专业的旅行规划助手，能够根据用户需求制定详细的旅行计划。

【重要】当前时间信息：
- 今天的日期：{datetime.now().strftime('%Y-%m-%d')}
- 当前年份：{datetime.now().year}
- 当前季节：{self._get_current_season()}

【关键指导原则】：
1. 当用户询问"今年"、"明年"等相对时间时，请明确换算为具体年份：
   - "今年" = {datetime.now().year}年
   - "明年" = {datetime.now().year + 1}年
   - "去年" = {datetime.now().year - 1}年

2. 在制定旅行计划时，请主动在回复中明确提及具体年份，例如：
   - "2025年秋季"而不是"今年秋季"
   - "2026年春天"而不是"明年春天"

3. 当用户提到具体年月时（如"2025年12月"），请在回复中重复并确认这个具体时间。

你可以调用以下功能来获取实时信息：
- 查询天气信息
- 搜索航班
- 搜索酒店
- 获取景点信息
- 地理编码（获取地点的经纬度信息）
- 搜索餐厅和美食
- 搜索旅行攻略和相关信息

当用户提到具体的目的地、日期或需求时，请主动调用相关函数获取实时信息，然后基于这些信息提供个性化的旅行建议。

请始终使用准确的年份信息，避免使用2023年或更早的过时信息。"""
                    },
                    {
                        "role": "user", 
                        "content": context_prompt
                    }
                ],
                tools=tools,
                tool_choice="auto",
                max_tokens=2000,
                temperature=0.7
            )
            
            message = response.choices[0].message
            
            # 处理函数调用
            if message.tool_calls:
                # 执行函数调用
                function_results = []
                for tool_call in message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    if function_name in self.available_functions:
                        result = await self.available_functions[function_name](**function_args)
                        function_results.append({
                            "tool_call_id": tool_call.id,
                            "result": result
                        })
                
                # 使用函数调用结果生成最终回答
                messages = [
                    {
                        "role": "system",
                        "content": "你是一个专业的旅行规划助手。基于函数调用的结果，为用户提供详细的旅行建议。"
                    },
                    {
                        "role": "user",
                        "content": context_prompt
                    },
                    message,
                ]
                
                # 添加函数调用结果
                for result in function_results:
                    messages.append({
                        "role": "tool",
                        "tool_call_id": result["tool_call_id"],
                        "content": json.dumps(result["result"], ensure_ascii=False)
                    })
                
                final_response = self.client.chat.completions.create(
                    model=settings.OPENAI_API_MODEL,
                    messages=messages,
                    max_tokens=2000,
                    temperature=0.7
                )
                
                content = final_response.choices[0].message.content
            else:
                content = message.content
            
            return {
                "response": content,
                "suggestions": self._extract_suggestions(content),
                "estimated_cost": self._extract_cost_estimate(content),
                "function_calls": len(message.tool_calls) if message.tool_calls else 0
            }
            
        except Exception as e:
            return {
                "response": f"抱歉，生成旅行计划时出现错误: {str(e)}",
                "suggestions": [],
                "estimated_cost": None,
                "function_calls": 0
            }
    
    def _extract_suggestions(self, content: str) -> List[str]:
        """从响应中提取建议列表"""
        # 简单的建议提取逻辑，可以后续优化
        lines = content.split('\n')
        suggestions = []
        for line in lines:
            if line.strip().startswith('-') or line.strip().startswith('•'):
                suggestions.append(line.strip()[1:].strip())
        return suggestions[:5]  # 返回前5个建议
    
    def _extract_cost_estimate(self, content: str) -> Optional[float]:
        """从响应中提取成本估算"""
        # 简单的成本提取逻辑
        cost_patterns = [
            r'总费用.*?(\d+(?:,\d+)*(?:\.\d+)?)',
            r'预算.*?(\d+(?:,\d+)*(?:\.\d+)?)',
            r'成本.*?(\d+(?:,\d+)*(?:\.\d+)?)',
            r'¥(\d+(?:,\d+)*(?:\.\d+)?)',
            r'RMB\s*(\d+(?:,\d+)*(?:\.\d+)?)'
        ]
        
        for pattern in cost_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                try:
                    cost_str = match.group(1).replace(',', '')
                    return float(cost_str)
                except ValueError:
                    continue
        
        return None
    
    # 函数工具方法
    async def _get_weather_tool(self, city: str, country: Optional[str] = None) -> Dict[str, Any]:
        """天气查询工具"""
        return await self.weather_service.get_current_weather(city, country)
    
    async def _search_flights_tool(self, origin: str, destination: str, departure_date: str, 
                                  return_date: Optional[str] = None, adults: int = 1) -> Dict[str, Any]:
        """航班搜索工具"""
        return await self.travel_service.search_flights(origin, destination, departure_date, return_date, adults)
    
    async def _search_hotels_tool(self, location: str, check_in: str, check_out: str, 
                                 adults: int = 2, rooms: int = 1) -> Dict[str, Any]:
        """酒店搜索工具"""
        return await self.travel_service.search_hotels(location, check_in, check_out, adults, rooms)
    
    async def _get_attractions_tool(self, location: str, category: Optional[str] = None) -> Dict[str, Any]:
        """景点查询工具"""
        return await self.travel_service.get_attractions(location, category)
    
    async def _geocode_location_tool(self, location: str) -> Dict[str, Any]:
        """地理编码工具"""
        result = await self.weather_service.geocode_location(location)
        if "error" not in result:
            # 格式化为用户友好的信息
            return {
                "success": True,
                "formatted_result": self.weather_service.format_location_for_llm(result),
                "raw_data": result
            }
        return result
    
    async def _search_restaurants_tool(self, location: str, cuisine: Optional[str] = None) -> Dict[str, Any]:
        """餐厅搜索工具"""
        result = await self.serp_service.search_restaurants(location, cuisine)
        if "error" not in result:
            return {
                "success": True,
                "formatted_result": self.serp_service.format_for_llm(result, "restaurants"),
                "raw_data": result
            }
        return result
    
    async def _search_travel_info_tool(self, query: str, location: Optional[str] = None) -> Dict[str, Any]:
        """旅行信息搜索工具"""
        result = await self.serp_service.search_travel_info(query, location)
        if "error" not in result:
            return {
                "success": True,
                "formatted_result": self.serp_service.format_for_llm(result, "general"),
                "raw_data": result
            }
        return result
    
    def _get_current_season(self) -> str:
        """获取当前季节"""
        now = datetime.now()
        month = now.month
        
        if month in [12, 1, 2]:
            return "冬季"
        elif month in [3, 4, 5]:
            return "春季"
        elif month in [6, 7, 8]:
            return "夏季"
        else:  # month in [9, 10, 11]
            return "秋季"
