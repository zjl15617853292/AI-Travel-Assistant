import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from app.api import travel_router
from app.core.config import settings
from app.core.database import create_tables

app = FastAPI(
    title="智能旅行规划助手",
    description="基于MCP和LLM的智能旅行规划Web应用",
    version="1.0.0"
)

# CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 启动时创建数据表
@app.on_event("startup")
async def startup_event():
    create_tables()

# 静态文件服务
try:
    app.mount("/static", StaticFiles(directory="frontend"), name="static")
except Exception:
    # 如果frontend目录不存在，跳过
    pass

# API路由
app.include_router(travel_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {
        "message": "欢迎使用智能旅行规划助手",
        "version": "1.0.0",
        "docs": "/docs",
        "api_prefix": "/api/v1",
        "web_ui": "/static/web.html"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "travel-helper",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
