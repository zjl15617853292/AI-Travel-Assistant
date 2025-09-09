import httpx
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from app.core.config import settings

class TravelAPIService:
    """旅行相关API服务集合"""
    
    def __init__(self):
        self.amadeus_api_key = getattr(settings, 'AMADEUS_API_KEY', None)
        self.amadeus_api_secret = getattr(settings, 'AMADEUS_API_SECRET', None)
        self.booking_api_key = getattr(settings, 'BOOKING_API_KEY', None)
    
    async def search_flights(self, origin: str, destination: str, departure_date: str, 
                           return_date: Optional[str] = None, adults: int = 1) -> Dict[str, Any]:
        """搜索航班信息 (模拟实现)"""
        # 实际实现需要接入真实的航班API，如Amadeus
        # 这里提供模拟数据示例
        
        try:
            # 模拟航班搜索结果
            mock_flights = [
                {
                    "flight_number": "CA1234",
                    "airline": "中国国际航空",
                    "departure_time": "08:00",
                    "arrival_time": "12:30",
                    "duration": "4h30m",
                    "price": 1580,
                    "currency": "CNY",
                    "stops": 0,
                    "aircraft": "Boeing 737"
                },
                {
                    "flight_number": "MU5678",
                    "airline": "中国东方航空",
                    "departure_time": "14:20",
                    "arrival_time": "18:55",
                    "duration": "4h35m",
                    "price": 1450,
                    "currency": "CNY",
                    "stops": 0,
                    "aircraft": "Airbus A320"
                }
            ]
            
            return {
                "success": True,
                "flights": mock_flights,
                "search_params": {
                    "origin": origin,
                    "destination": destination,
                    "departure_date": departure_date,
                    "return_date": return_date,
                    "adults": adults
                }
            }
        except Exception as e:
            return {"error": f"航班搜索失败: {str(e)}"}
    
    async def search_hotels(self, location: str, check_in: str, check_out: str, 
                          adults: int = 2, rooms: int = 1) -> Dict[str, Any]:
        """搜索酒店信息 (模拟实现)"""
        # 实际实现需要接入真实的酒店API，如Booking.com API
        
        try:
            # 模拟酒店搜索结果
            mock_hotels = [
                {
                    "name": "豪华大酒店",
                    "rating": 4.5,
                    "price_per_night": 680,
                    "currency": "CNY",
                    "location": location,
                    "amenities": ["免费WiFi", "游泳池", "健身房", "餐厅"],
                    "distance_to_center": "市中心 0.5km",
                    "review_score": 8.7,
                    "image_url": "https://example.com/hotel1.jpg"
                },
                {
                    "name": "商务精选酒店",
                    "rating": 4.0,
                    "price_per_night": 420,
                    "currency": "CNY",
                    "location": location,
                    "amenities": ["免费WiFi", "商务中心", "会议室"],
                    "distance_to_center": "市中心 1.2km",
                    "review_score": 8.2,
                    "image_url": "https://example.com/hotel2.jpg"
                }
            ]
            
            return {
                "success": True,
                "hotels": mock_hotels,
                "search_params": {
                    "location": location,
                    "check_in": check_in,
                    "check_out": check_out,
                    "adults": adults,
                    "rooms": rooms
                }
            }
        except Exception as e:
            return {"error": f"酒店搜索失败: {str(e)}"}
    
    async def get_attractions(self, location: str, category: Optional[str] = None) -> Dict[str, Any]:
        """获取景点信息 (模拟实现)"""
        try:
            # 模拟景点数据
            mock_attractions = [
                {
                    "name": "历史博物馆",
                    "category": "博物馆",
                    "rating": 4.6,
                    "description": "展示当地丰富历史文化的综合性博物馆",
                    "opening_hours": "09:00-17:00",
                    "ticket_price": 30,
                    "currency": "CNY",
                    "estimated_visit_time": "2-3小时",
                    "address": f"{location}市中心历史街区",
                    "highlights": ["古代文物", "互动展览", "文化体验"]
                },
                {
                    "name": "中央公园",
                    "category": "公园",
                    "rating": 4.3,
                    "description": "城市中心的大型休闲公园，适合散步和休闲",
                    "opening_hours": "06:00-22:00",
                    "ticket_price": 0,
                    "currency": "CNY",
                    "estimated_visit_time": "1-2小时",
                    "address": f"{location}市中心",
                    "highlights": ["湖泊", "花园", "儿童游乐区"]
                }
            ]
            
            # 如果指定了类别，过滤结果
            if category:
                mock_attractions = [attr for attr in mock_attractions 
                                  if attr["category"].lower() == category.lower()]
            
            return {
                "success": True,
                "attractions": mock_attractions,
                "location": location,
                "category": category
            }
        except Exception as e:
            return {"error": f"景点信息获取失败: {str(e)}"}
    
    def format_travel_data_for_llm(self, data_type: str, data: Dict[str, Any]) -> str:
        """将旅行数据格式化为LLM可理解的文本"""
        if "error" in data:
            return f"{data_type}信息获取失败: {data['error']}"
        
        try:
            if data_type == "flights" and data.get("success"):
                flights = data.get("flights", [])
                if not flights:
                    return "未找到合适的航班"
                
                formatted = [f"{data_type}搜索结果:"]
                for flight in flights[:3]:  # 显示前3个结果
                    formatted.append(
                        f"- {flight['airline']} {flight['flight_number']}: "
                        f"{flight['departure_time']}-{flight['arrival_time']} "
                        f"(¥{flight['price']}, {flight['duration']})"
                    )
                return "\n".join(formatted)
            
            elif data_type == "hotels" and data.get("success"):
                hotels = data.get("hotels", [])
                if not hotels:
                    return "未找到合适的酒店"
                
                formatted = [f"{data_type}搜索结果:"]
                for hotel in hotels[:3]:
                    formatted.append(
                        f"- {hotel['name']}: ¥{hotel['price_per_night']}/晚 "
                        f"(评分: {hotel['rating']}/5, {hotel['distance_to_center']})"
                    )
                return "\n".join(formatted)
            
            elif data_type == "attractions" and data.get("success"):
                attractions = data.get("attractions", [])
                if not attractions:
                    return "未找到相关景点"
                
                formatted = [f"{data_type}推荐:"]
                for attraction in attractions:
                    formatted.append(
                        f"- {attraction['name']} ({attraction['category']}): "
                        f"{attraction['description']} "
                        f"(门票: ¥{attraction['ticket_price']}, 建议游览: {attraction['estimated_visit_time']})"
                    )
                return "\n".join(formatted)
            
            return f"{data_type}数据格式不正确"
        except Exception as e:
            return f"{data_type}数据解析失败: {str(e)}"
