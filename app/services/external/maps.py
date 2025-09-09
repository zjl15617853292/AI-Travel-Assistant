import httpx
from typing import Dict, Any, List, Optional
from app.core.config import settings

class GoogleMapsService:
    """Google Maps API服务"""
    
    def __init__(self):
        self.api_key = settings.GOOGLE_MAPS_API_KEY
        self.base_url = "https://maps.googleapis.com/maps/api"
    
    async def get_place_details(self, place_name: str, place_type: Optional[str] = None) -> Dict[str, Any]:
        """获取地点详细信息"""
        if not self.api_key:
            return {"error": "Google Maps API key not configured"}
        
        # 首先搜索地点
        search_result = await self.search_places(place_name, place_type)
        if "error" in search_result or not search_result.get("results"):
            return search_result
        
        # 获取第一个结果的详细信息
        place_id = search_result["results"][0].get("place_id")
        if not place_id:
            return {"error": "未找到地点ID"}
        
        async with httpx.AsyncClient(
            proxies=settings.HTTP_PROXY if hasattr(settings, 'HTTP_PROXY') and settings.HTTP_PROXY else None, 
            timeout=30.0
        ) as client:
            try:
                response = await client.get(
                    f"{self.base_url}/place/details/json",
                    params={
                        "place_id": place_id,
                        "key": self.api_key,
                        "language": "zh-CN",
                        "fields": "name,formatted_address,geometry,rating,price_level,opening_hours,photos,reviews"
                    }
                )
                response.raise_for_status()
                return response.json()
            except httpx.RequestError as e:
                return {"error": f"请求Google Maps API失败: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"Google Maps API返回错误: {e.response.status_code}"}
    
    async def search_places(self, query: str, place_type: Optional[str] = None) -> Dict[str, Any]:
        """搜索地点"""
        if not self.api_key:
            return {"error": "Google Maps API key not configured"}
        
        params = {
            "query": query,
            "key": self.api_key,
            "language": "zh-CN"
        }
        
        if place_type:
            params["type"] = place_type
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{self.base_url}/place/textsearch/json",
                    params=params
                )
                response.raise_for_status()
                return response.json()
            except httpx.RequestError as e:
                return {"error": f"请求Google Maps API失败: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"Google Maps API返回错误: {e.response.status_code}"}
    
    async def get_nearby_places(self, location: str, radius: int = 5000, place_type: str = "tourist_attraction") -> Dict[str, Any]:
        """获取附近景点"""
        if not self.api_key:
            return {"error": "Google Maps API key not configured"}
        
        # 首先获取位置坐标
        geocode_result = await self.geocode_location(location)
        if "error" in geocode_result:
            return geocode_result
        
        if not geocode_result.get("results"):
            return {"error": "未找到位置坐标"}
        
        coords = geocode_result["results"][0]["geometry"]["location"]
        location_str = f"{coords['lat']},{coords['lng']}"
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{self.base_url}/place/nearbysearch/json",
                    params={
                        "location": location_str,
                        "radius": radius,
                        "type": place_type,
                        "key": self.api_key,
                        "language": "zh-CN"
                    }
                )
                response.raise_for_status()
                return response.json()
            except httpx.RequestError as e:
                return {"error": f"请求Google Maps API失败: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"Google Maps API返回错误: {e.response.status_code}"}
    
    async def geocode_location(self, address: str) -> Dict[str, Any]:
        """地址转坐标"""
        if not self.api_key:
            return {"error": "Google Maps API key not configured"}
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{self.base_url}/geocode/json",
                    params={
                        "address": address,
                        "key": self.api_key,
                        "language": "zh-CN"
                    }
                )
                response.raise_for_status()
                return response.json()
            except httpx.RequestError as e:
                return {"error": f"请求地理编码API失败: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"地理编码API返回错误: {e.response.status_code}"}
    
    def format_places_for_llm(self, places_data: Dict[str, Any]) -> str:
        """将地点数据格式化为LLM可理解的文本"""
        if "error" in places_data:
            return f"地点信息获取失败: {places_data['error']}"
        
        try:
            results = places_data.get("results", [])
            if not results:
                return "未找到相关地点信息"
            
            formatted_places = []
            for place in results[:5]:  # 只显示前5个结果
                name = place.get("name", "未知地点")
                address = place.get("formatted_address", "地址未知")
                rating = place.get("rating", "无评分")
                price_level = place.get("price_level", "价格未知")
                
                formatted_places.append(f"- {name}: {address}, 评分: {rating}, 价格等级: {price_level}")
            
            return "相关地点信息:\n" + "\n".join(formatted_places)
        except Exception as e:
            return f"地点数据解析失败: {str(e)}"
