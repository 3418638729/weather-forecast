"""
天气预报项目 — FastAPI 应用入口

初始化 FastAPI 应用，注册路由，配置静态文件、CORS 等。
"""

from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, Response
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


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "ok", "service": "weather-forecast"}


FRONTEND_DIR = Path("frontend")
MIME_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
    ".json": "application/json",
}


@app.get("/{full_path:path}")
async def serve_frontend(full_path: str):
    """提供前端静态文件，API 路由优先"""
    file_path = FRONTEND_DIR / full_path

    if file_path.is_file():
        suffix = file_path.suffix.lower()
        media_type = MIME_TYPES.get(suffix, "application/octet-stream")
        content = file_path.read_bytes()
        return Response(content=content, media_type=media_type)

    # 默认返回 index.html（支持前端路由）
    index_path = FRONTEND_DIR / "index.html"
    if index_path.exists():
        return HTMLResponse(content=index_path.read_text(encoding="utf-8"))

    return HTMLResponse("<h1>天气预报</h1><p>前端文件未找到</p>", status_code=404)
