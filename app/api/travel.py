from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime
from sqlalchemy.orm import Session

from app.services.mcp.context_processor import MetaContextProcessor
from app.services.llm.travel_planner import TravelPlannerLLM
from app.core.database import get_db
from app.models.travel import TravelPlan, TravelPlanCreate, TravelPlanResponse
from app.models.travel import UserPreference, UserPreferenceCreate, UserPreferenceResponse

router = APIRouter(tags=["travel"])

# 初始化服务
mcp = MetaContextProcessor()
travel_llm = TravelPlannerLLM()

class TravelRequest(BaseModel):
    user_id: str
    query: str
    destination: Optional[str] = None
    preferences: Optional[Dict[str, Any]] = None

class TravelResponse(BaseModel):
    response: str
    suggestions: list
    estimated_cost: Optional[float] = None
    function_calls: Optional[int] = 0

class QuickSearchRequest(BaseModel):
    query: str
    location: Optional[str] = None
    search_type: str = "general"  # general, weather, hotels, flights, attractions

@router.post("/plan", response_model=TravelResponse)
async def create_travel_plan(request: TravelRequest):
    """创建旅行计划"""
    try:
        # 更新用户上下文
        if request.preferences:
            mcp.add_user_context(request.user_id, {"preferences": request.preferences})
        
        # 获取增强的上下文化的提示
        if request.destination:
            context_prompt = await mcp.get_enhanced_context_for_llm(
                request.user_id, request.query, request.destination
            )
        else:
            context_prompt = mcp.get_context_for_llm(request.user_id, request.query)
        
        # 调用LLM生成计划
        plan_result = await travel_llm.generate_plan(context_prompt)
        
        # 记录函数调用信息
        function_call_names = []
        if hasattr(plan_result, 'function_calls') and plan_result.get('function_calls', 0) > 0:
            # 这里可以更详细地记录具体调用了哪些函数
            function_call_names = ["天气查询", "景点搜索", "地理编码"]  # 示例
        
        # 添加完整的对话轮次到历史记录
        mcp.add_conversation_turn(
            user_id=request.user_id,
            user_message=request.query,
            bot_response=plan_result["response"],
            function_calls=function_call_names
        )
        
        # 更新会话记忆（保持向后兼容）
        mcp.update_session_memory(request.user_id, {
            "type": "query",
            "content": request.query,
            "destination": request.destination
        })
        mcp.update_session_memory(request.user_id, {
            "type": "response", 
            "content": plan_result["response"]
        })
        
        return TravelResponse(
            response=plan_result["response"],
            suggestions=plan_result.get("suggestions", []),
            estimated_cost=plan_result.get("estimated_cost"),
            function_calls=plan_result.get("function_calls", 0)
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成旅行计划时出错: {str(e)}")

@router.post("/quick-search")
async def quick_search(request: QuickSearchRequest):
    """快速搜索功能"""
    try:
        if request.search_type == "weather" and request.location:
            from app.services.external.weather import WeatherService
            weather_service = WeatherService()
            result = await weather_service.get_current_weather(request.location)
            return {"type": "weather", "data": result}
        
        elif request.search_type == "hotels" and request.location:
            from app.services.external.travel_apis import TravelAPIService
            travel_service = TravelAPIService()
            # 模拟搜索参数
            today = datetime.now().strftime("%Y-%m-%d")
            tomorrow = (datetime.now().replace(day=datetime.now().day + 1)).strftime("%Y-%m-%d")
            result = await travel_service.search_hotels(request.location, today, tomorrow)
            return {"type": "hotels", "data": result}
        
        elif request.search_type == "attractions" and request.location:
            from app.services.external.travel_apis import TravelAPIService
            travel_service = TravelAPIService()
            result = await travel_service.get_attractions(request.location)
            return {"type": "attractions", "data": result}
        
        else:
            # 通用搜索，使用LLM
            context_prompt = f"用户查询: {request.query}"
            if request.location:
                context_prompt += f"\n地点: {request.location}"
            
            plan_result = await travel_llm.generate_plan(context_prompt)
            return {"type": "general", "data": plan_result}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"搜索时出错: {str(e)}")

@router.post("/preferences", response_model=UserPreferenceResponse)
async def save_user_preferences(preferences: UserPreferenceCreate, db: Session = Depends(get_db)):
    """保存用户偏好"""
    try:
        # 检查是否已存在
        existing = db.query(UserPreference).filter(
            UserPreference.user_id == preferences.user_id
        ).first()
        
        if existing:
            # 更新现有偏好
            for key, value in preferences.dict(exclude_unset=True).items():
                if key != "user_id":
                    setattr(existing, key, value)
            db.commit()
            db.refresh(existing)
            return existing
        else:
            # 创建新偏好
            db_preferences = UserPreference(**preferences.dict())
            db.add(db_preferences)
            db.commit()
            db.refresh(db_preferences)
            return db_preferences
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"保存偏好时出错: {str(e)}")

@router.get("/preferences/{user_id}", response_model=UserPreferenceResponse)
async def get_user_preferences(user_id: str, db: Session = Depends(get_db)):
    """获取用户偏好"""
    preferences = db.query(UserPreference).filter(
        UserPreference.user_id == user_id
    ).first()
    
    if not preferences:
        raise HTTPException(status_code=404, detail="用户偏好未找到")
    
    return preferences

@router.get("/plans/{user_id}")
async def get_user_plans(user_id: str, db: Session = Depends(get_db)):
    """获取用户的旅行计划列表"""
    plans = db.query(TravelPlan).filter(
        TravelPlan.user_id == user_id
    ).order_by(TravelPlan.created_at.desc()).all()
    
    return {"plans": plans}

@router.get("/conversation-history/{user_id}")
async def get_conversation_history(user_id: str, limit: int = 10):
    """获取用户的对话历史"""
    try:
        history = mcp.get_recent_conversation(user_id, limit)
        return {
            "user_id": user_id,
            "conversation_history": history,
            "total_turns": len(history)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取对话历史失败: {str(e)}")

@router.delete("/conversation-history/{user_id}")
async def clear_conversation_history(user_id: str):
    """清除用户的对话历史"""
    try:
        if user_id in mcp.user_contexts:
            mcp.user_contexts[user_id]["conversation_history"] = []
            mcp.user_contexts[user_id]["current_session"] = []
        return {"message": "对话历史已清除", "user_id": user_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"清除对话历史失败: {str(e)}")

@router.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy", "service": "travel-planner"}
