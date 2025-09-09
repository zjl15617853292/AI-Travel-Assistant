from fastapi import APIRouter
from .travel import router as travel_router

# 导出主路由
__all__ = ["travel_router"]
