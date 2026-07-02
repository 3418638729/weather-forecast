"""
天气预报项目 — FastAPI 应用入口

初始化 FastAPI 应用，注册路由，配置静态文件、CORS 等。
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from backend.api.weather_api import router as weather_router

app = FastAPI(
    title="天气预报 API",
    description="基于和风天气 API 的天气预报服务",
    version="1.0.0",
)

# CORS 配置（允许前端跨域访问）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 API 路由
app.include_router(weather_router)

# 挂载前端静态文件
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "ok", "service": "weather-forecast"}
