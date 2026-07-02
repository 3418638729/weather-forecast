"""
天气预报项目 — 配置管理

从环境变量加载和风天气 API 配置。
"""
import os
from dotenv import load_dotenv

load_dotenv()

# 和风天气 API 配置
QWEATHER_API_KEY = os.getenv("QWEATHER_API_KEY", "")
QWEATHER_BASE_URL = os.getenv("QWEATHER_BASE_URL", "https://devapi.qweather.com/v7")
QWEATHER_GEO_URL = os.getenv("QWEATHER_GEO_URL", "https://geoapi.qweather.com/v2")

# 服务配置
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))
DEBUG = os.getenv("DEBUG", "true").lower() == "true"
