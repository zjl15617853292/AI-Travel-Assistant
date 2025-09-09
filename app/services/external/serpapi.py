import httpx
from typing import Dict, Any, List, Optional
from app.core.config import settings

class SerpAPIService:
    """SerpApi Google搜索结果API服务"""
    
    def __init__(self):
        self.api_key = getattr(settings, 'SERPAPI_KEY', None)
        self.base_url = "https://serpapi.com/search"
    
    async def search_attractions(self, location: str, category: Optional[str] = None) -> Dict[str, Any]:
        """搜索景点信息"""
        if not self.api_key:
            return {"error": "SerpApi API key not configured"}
        
        # 构建搜索查询
        query = f"{location} attractions tourist places"
        if category:
            query += f" {category}"
        
        from app.utils.proxy import create_http_client
        
        async with create_http_client() as client:
            try:
                response = await client.get(
                    self.base_url,
                    params={
                        "engine": "google",
                        "q": query,
                        "api_key": self.api_key,
                        "num": 10
                    }
                )
                response.raise_for_status()
                return self._format_attractions_results(response.json())
            except httpx.RequestError as e:
                return {"error": f"SerpApi request failed: {str(e)}"}
            except httpx.HTTPStatusError as e:
                try:
                    error_detail = response.json() if hasattr(response, 'json') else response.text
                    return {"error": f"SerpApi API error: {e.response.status_code} - {error_detail}"}
                except:
                    return {"error": f"SerpApi API error: {e.response.status_code}"}
    
    async def search_restaurants(self, location: str, cuisine: Optional[str] = None) -> Dict[str, Any]:
        """搜索餐厅信息"""
        if not self.api_key:
            return {"error": "SerpApi API key not configured"}
        
        query = f"{location} restaurants"
        if cuisine:
            query += f" {cuisine} cuisine"
        
        from app.utils.proxy import create_http_client
        
        async with create_http_client() as client:
            try:
                response = await client.get(
                    self.base_url,
                    params={
                        "engine": "google",
                        "q": query,
                        "api_key": self.api_key,
                        "num": 10
                    }
                )
                response.raise_for_status()
                return self._format_local_results(response.json())
            except httpx.RequestError as e:
                return {"error": f"SerpApi request failed: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"SerpApi API error: {e.response.status_code}"}
    
    async def search_hotels(self, location: str, check_in: Optional[str] = None, 
                           check_out: Optional[str] = None) -> Dict[str, Any]:
        """搜索酒店信息"""
        if not self.api_key:
            return {"error": "SerpApi API key not configured"}
        
        query = f"{location} hotels"
        if check_in and check_out:
            query += f" {check_in} to {check_out}"
        
        from app.utils.proxy import create_http_client
        
        async with create_http_client() as client:
            try:
                response = await client.get(
                    self.base_url,
                    params={
                        "engine": "google",
                        "q": query,
                        "api_key": self.api_key,
                        "num": 10
                    }
                )
                response.raise_for_status()
                return self._format_hotels_results(response.json())
            except httpx.RequestError as e:
                return {"error": f"SerpApi request failed: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"SerpApi API error: {e.response.status_code}"}
    
    async def search_travel_info(self, query: str, location: Optional[str] = None) -> Dict[str, Any]:
        """通用旅行信息搜索"""
        if not self.api_key:
            return {"error": "SerpApi API key not configured"}
        
        search_query = query
        if location:
            search_query += f" {location}"
        
        from app.utils.proxy import create_http_client
        
        async with create_http_client() as client:
            try:
                response = await client.get(
                    self.base_url,
                    params={
                        "q": search_query,
                        "location": location if location else "United States",
                        "hl": "en",
                        "gl": "us",
                        "api_key": self.api_key,
                        "num": 8
                    }
                )
                response.raise_for_status()
                return self._format_general_results(response.json())
            except httpx.RequestError as e:
                return {"error": f"SerpApi request failed: {str(e)}"}
            except httpx.HTTPStatusError as e:
                return {"error": f"SerpApi API error: {e.response.status_code}"}
    
    def _format_attractions_results(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """格式化景点搜索结果"""
        try:
            results = []
            
            # 处理有机搜索结果
            organic_results = data.get("organic_results", [])
            for result in organic_results[:5]:
                formatted_result = {
                    "title": result.get("title", ""),
                    "link": result.get("link", ""),
                    "snippet": result.get("snippet", ""),
                    "source": result.get("displayed_link", "")
                }
                results.append(formatted_result)
            
            # 处理知识图谱
            knowledge_graph = data.get("knowledge_graph", {})
            if knowledge_graph:
                kg_result = {
                    "title": knowledge_graph.get("title", ""),
                    "description": knowledge_graph.get("description", ""),
                    "type": "knowledge_graph"
                }
                results.insert(0, kg_result)
            
            return {
                "success": True,
                "attractions": results,
                "total_results": len(results)
            }
        except Exception as e:
            return {"error": f"Failed to format attractions results: {str(e)}"}
    
    def _format_local_results(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """格式化本地搜索结果（餐厅等）"""
        try:
            results = []
            
            # 处理本地结果
            local_results = data.get("local_results", {}).get("places", [])
            for place in local_results:
                formatted_place = {
                    "name": place.get("title", ""),
                    "address": place.get("address", ""),
                    "rating": place.get("rating", "N/A"),
                    "reviews": place.get("reviews", 0),
                    "price": place.get("price", ""),
                    "type": place.get("type", ""),
                    "hours": place.get("hours", ""),
                    "phone": place.get("phone", "")
                }
                results.append(formatted_place)
            
            return {
                "success": True,
                "places": results,
                "total_results": len(results)
            }
        except Exception as e:
            return {"error": f"Failed to format local results: {str(e)}"}
    
    def _format_hotels_results(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """格式化酒店搜索结果"""
        try:
            results = []
            
            # 处理有机搜索结果
            organic_results = data.get("organic_results", [])
            for result in organic_results:
                if any(keyword in result.get("title", "").lower() 
                      for keyword in ["hotel", "resort", "inn", "lodge", "accommodation"]):
                    formatted_result = {
                        "name": result.get("title", ""),
                        "link": result.get("link", ""),
                        "description": result.get("snippet", ""),
                        "source": result.get("displayed_link", "")
                    }
                    results.append(formatted_result)
            
            return {
                "success": True,
                "hotels": results,
                "total_results": len(results)
            }
        except Exception as e:
            return {"error": f"Failed to format hotels results: {str(e)}"}
    
    def _format_general_results(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """格式化通用搜索结果"""
        try:
            results = []
            
            # 处理答案框
            answer_box = data.get("answer_box")
            if answer_box:
                results.append({
                    "type": "answer_box",
                    "title": answer_box.get("title", ""),
                    "answer": answer_box.get("answer", ""),
                    "source": answer_box.get("displayed_link", "")
                })
            
            # 处理有机搜索结果
            organic_results = data.get("organic_results", [])
            for result in organic_results[:5]:
                formatted_result = {
                    "type": "organic",
                    "title": result.get("title", ""),
                    "link": result.get("link", ""),
                    "snippet": result.get("snippet", ""),
                    "source": result.get("displayed_link", "")
                }
                results.append(formatted_result)
            
            # 处理相关问题
            related_questions = data.get("related_questions", [])
            if related_questions:
                for question in related_questions[:3]:
                    results.append({
                        "type": "related_question",
                        "question": question.get("question", ""),
                        "answer": question.get("snippet", ""),
                        "source": question.get("displayed_link", "")
                    })
            
            return {
                "success": True,
                "results": results,
                "total_results": len(results)
            }
        except Exception as e:
            return {"error": f"Failed to format general results: {str(e)}"}
    
    def format_for_llm(self, search_result: Dict[str, Any], search_type: str = "general") -> str:
        """将搜索结果格式化为LLM可理解的文本"""
        if "error" in search_result:
            return f"搜索失败: {search_result['error']}"
        
        try:
            if search_type == "attractions":
                return self._format_attractions_for_llm(search_result)
            elif search_type == "restaurants":
                return self._format_restaurants_for_llm(search_result)
            elif search_type == "hotels":
                return self._format_hotels_for_llm(search_result)
            else:
                return self._format_general_for_llm(search_result)
        except Exception as e:
            return f"格式化搜索结果失败: {str(e)}"
    
    def _format_attractions_for_llm(self, data: Dict[str, Any]) -> str:
        """为LLM格式化景点信息"""
        attractions = data.get("attractions", [])
        if not attractions:
            return "未找到相关景点信息"
        
        formatted = "🏛️ 景点信息:\n"
        for i, attraction in enumerate(attractions[:5], 1):
            title = attraction.get("title", "未知景点")
            snippet = attraction.get("snippet", "暂无描述")
            formatted += f"{i}. **{title}**\n   {snippet[:200]}...\n\n"
        
        return formatted
    
    def _format_restaurants_for_llm(self, data: Dict[str, Any]) -> str:
        """为LLM格式化餐厅信息"""
        places = data.get("places", [])
        if not places:
            return "未找到相关餐厅信息"
        
        formatted = "🍽️ 餐厅推荐:\n"
        for i, place in enumerate(places[:5], 1):
            name = place.get("name", "未知餐厅")
            rating = place.get("rating", "N/A")
            reviews = place.get("reviews", 0)
            price = place.get("price", "")
            address = place.get("address", "")
            
            formatted += f"{i}. **{name}** {price}\n"
            formatted += f"   评分: ⭐ {rating} ({reviews} 评价)\n"
            if address:
                formatted += f"   地址: {address}\n"
            formatted += "\n"
        
        return formatted
    
    def _format_hotels_for_llm(self, data: Dict[str, Any]) -> str:
        """为LLM格式化酒店信息"""
        hotels = data.get("hotels", [])
        if not hotels:
            return "未找到相关酒店信息"
        
        formatted = "🏨 酒店推荐:\n"
        for i, hotel in enumerate(hotels[:5], 1):
            name = hotel.get("name", "未知酒店")
            description = hotel.get("description", "暂无描述")
            formatted += f"{i}. **{name}**\n   {description[:150]}...\n\n"
        
        return formatted
    
    def _format_general_for_llm(self, data: Dict[str, Any]) -> str:
        """为LLM格式化通用搜索结果"""
        results = data.get("results", [])
        if not results:
            return "未找到相关信息"
        
        formatted = "🔍 搜索结果:\n"
        for i, result in enumerate(results[:5], 1):
            result_type = result.get("type", "")
            title = result.get("title", "")
            
            if result_type == "answer_box":
                answer = result.get("answer", "")
                formatted += f"💡 **快速答案**: {answer}\n\n"
            elif result_type == "related_question":
                question = result.get("question", "")
                answer = result.get("answer", "")
                formatted += f"❓ **{question}**\n   {answer[:150]}...\n\n"
            else:
                snippet = result.get("snippet", "")
                formatted += f"{i}. **{title}**\n   {snippet[:150]}...\n\n"
        
        return formatted
