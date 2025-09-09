import httpx
from typing import Dict, Any, Optional
from app.core.config import settings

class WeatherService:
    """天气API服务 - 包含地理编码功能"""
    
    def __init__(self):
        self.api_key = settings.WEATHER_API_KEY
        self.base_url = "http://api.openweathermap.org/data/2.5"
        self.geo_url = "http://api.openweathermap.org/geo/1.0"
    
    async def get_current_weather(self, city: str, country: Optional[str] = None) -> Dict[str, Any]:
        """获取当前天气"""
        if not self.api_key:
            return {"error": "Weather API key not configured"}
        
        # 首先尝试地理编码获取坐标
        geocode_result = await self.geocode_location(city)
        
        # 使用代理工具
        from app.utils.proxy import create_http_client
        
        async with create_http_client() as client:
            try:
                # 如果地理编码成功，优先使用坐标查询
                if geocode_result.get("success") and geocode_result.get("locations"):
                    location_data = geocode_result["locations"][0]
                    lat = location_data.get("lat")
                    lon = location_data.get("lon")
                    
                    if lat is not None and lon is not None:
                        # 使用坐标查询天气
                        response = await client.get(
                            f"{self.base_url}/weather",
                            params={
                                "lat": lat,
                                "lon": lon,
                                "appid": self.api_key,
                                "units": "metric",
                                "lang": "zh_cn"
                            }
                        )
                        response.raise_for_status()
                        return response.json()
                
                # 如果地理编码失败或没有坐标，尝试使用城市名称
                location = f"{city},{country}" if country else city
                response = await client.get(
                    f"{self.base_url}/weather",
                    params={
                        "q": location,
                        "appid": self.api_key,
                        "units": "metric",
                        "lang": "zh_cn"
                    }
                )
                response.raise_for_status()
                return response.json()
                
            except httpx.RequestError as e:
                return {"error": f"请求天气API失败: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"天气API返回错误: {e.response.status_code}"}
    
    async def get_weather_forecast(self, city: str, country: Optional[str] = None, days: int = 5) -> Dict[str, Any]:
        """获取天气预报"""
        if not self.api_key:
            return {"error": "Weather API key not configured"}
        
        # 首先尝试地理编码获取坐标
        geocode_result = await self.geocode_location(city)
        
        # 使用代理工具
        from app.utils.proxy import create_http_client
        
        async with create_http_client() as client:
            try:
                # 如果地理编码成功，优先使用坐标查询
                if geocode_result.get("success") and geocode_result.get("locations"):
                    location_data = geocode_result["locations"][0]
                    lat = location_data.get("lat")
                    lon = location_data.get("lon")
                    
                    if lat is not None and lon is not None:
                        # 使用坐标查询天气预报
                        response = await client.get(
                            f"{self.base_url}/forecast",
                            params={
                                "lat": lat,
                                "lon": lon,
                                "appid": self.api_key,
                                "units": "metric",
                                "lang": "zh_cn",
                                "cnt": days * 8  # 每天8个时间点（3小时间隔）
                            }
                        )
                        response.raise_for_status()
                        return response.json()
                
                # 如果地理编码失败或没有坐标，尝试使用城市名称
                location = f"{city},{country}" if country else city
                response = await client.get(
                    f"{self.base_url}/forecast",
                    params={
                        "q": location,
                        "appid": self.api_key,
                        "units": "metric",
                        "lang": "zh_cn",
                        "cnt": days * 8  # 每天8个时间点（3小时间隔）
                    }
                )
                response.raise_for_status()
                return response.json()
                
            except httpx.RequestError as e:
                return {"error": f"请求天气预报API失败: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"天气预报API返回错误: {e.response.status_code}"}
    
    def format_weather_for_llm(self, weather_data: Dict[str, Any]) -> str:
        """将天气数据格式化为LLM可理解的文本"""
        if "error" in weather_data:
            return f"天气信息获取失败: {weather_data['error']}"
        
        try:
            main = weather_data.get("main", {})
            weather = weather_data.get("weather", [{}])[0]
            
            return f"""
当前天气信息:
- 温度: {main.get('temp', 'N/A')}°C (体感温度: {main.get('feels_like', 'N/A')}°C)
- 天气状况: {weather.get('description', 'N/A')}
- 湿度: {main.get('humidity', 'N/A')}%
- 风速: {weather_data.get('wind', {}).get('speed', 'N/A')} m/s
- 能见度: {weather_data.get('visibility', 'N/A')} 米
"""
        except Exception as e:
            return f"天气数据解析失败: {str(e)}"
    
    async def geocode_location(self, location: str) -> Dict[str, Any]:
        """地理编码 - 获取城市的经纬度信息"""
        if not self.api_key:
            return {"error": "Weather API key not configured"}
        
        from app.utils.proxy import create_http_client
        
        async with create_http_client() as client:
            try:
                response = await client.get(
                    f"{self.geo_url}/direct",
                    params={
                        "q": location,
                        "limit": 5,
                        "appid": self.api_key
                    }
                )
                response.raise_for_status()
                return {"success": True, "locations": response.json()}
            except httpx.RequestError as e:
                return {"error": f"地理编码请求失败: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"地理编码API返回错误: {e.response.status_code}"}
    
    async def get_nearby_weather_stations(self, lat: float, lon: float, cnt: int = 10) -> Dict[str, Any]:
        """获取附近的天气站信息"""
        if not self.api_key:
            return {"error": "Weather API key not configured"}
        
        from app.utils.proxy import create_http_client
        
        async with create_http_client() as client:
            try:
                response = await client.get(
                    f"{self.base_url}/find",
                    params={
                        "lat": lat,
                        "lon": lon,
                        "cnt": cnt,
                        "appid": self.api_key,
                        "units": "metric",
                        "lang": "zh_cn"
                    }
                )
                response.raise_for_status()
                return response.json()
            except httpx.RequestError as e:
                return {"error": f"附近天气站查询失败: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"天气站查询API返回错误: {e.response.status_code}"}
    
    def format_location_for_llm(self, location_data: Dict[str, Any]) -> str:
        """将地理位置数据格式化为LLM可理解的文本"""
        if "error" in location_data:
            return f"地理位置获取失败: {location_data['error']}"
        
        try:
            locations = location_data.get("locations", [])
            if not locations:
                return "未找到相关地理位置信息"
            
            formatted_locations = []
            for loc in locations[:3]:  # 只显示前3个结果
                name = loc.get("name", "未知地点")
                country = loc.get("country", "")
                state = loc.get("state", "")
                lat = loc.get("lat", "N/A")
                lon = loc.get("lon", "N/A")
                
                location_str = f"{name}"
                if state:
                    location_str += f", {state}"
                if country:
                    location_str += f", {country}"
                location_str += f" (纬度: {lat}, 经度: {lon})"
                
                formatted_locations.append(f"- {location_str}")
            
            return "相关地理位置:\n" + "\n".join(formatted_locations)
        except Exception as e:
            return f"地理位置数据解析失败: {str(e)}"
