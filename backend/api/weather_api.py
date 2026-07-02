"""
天气预报项目 — API 路由

定义 /weather 相关 RESTful API 接口。
"""

from fastapi import APIRouter, Query, HTTPException
from typing import List
from backend.services.weather_service import WeatherService
from backend.services.geo_service import GeoService
from backend.models.weather import WeatherResponse, LocationInfo

router = APIRouter(prefix="/api", tags=["weather"])
weather_service = WeatherService()
geo_service = GeoService()


@router.get("/weather/current")
async def get_current_weather(city: str = Query(..., description="城市名称")):
    """
    获取某个城市的实时天气
    :param city: 城市名称（中文，如 "北京"）
    :return: 实时天气数据
    """
    # TODO: Codex — 1. 搜索城市ID 2. 查询实时天气 3. 返回结果
    # 错误处理：城市未找到 → 404，API 调用失败 → 502
    pass


@router.get("/weather/forecast")
async def get_forecast(city: str = Query(..., description="城市名称")):
    """
    获取某个城市的 7 天天气预报
    :param city: 城市名称
    :return: 7 天天气预报数据
    """
    # TODO: Codex — 1. 搜索城市ID 2. 查询7日预报 3. 返回结果
    pass


@router.get("/weather/all")
async def get_all_weather(city: str = Query(..., description="城市名称")):
    """
    获取某个城市的完整天气信息（实时+7日+逐小时）
    :param city: 城市名称
    :return: 完整天气数据
    """
    # TODO: Codex — 1. 搜索城市ID 2. 查询所有天气数据 3. 返回
    pass


@router.get("/city/search")
async def search_city(query: str = Query(..., min_length=1, description="城市名称关键词")):
    """
    城市搜索接口
    :param query: 城市名关键词
    :return: 匹配的城市列表
    """
    # TODO: Codex — 调用 geo_service.search_city_suggestions
    pass
