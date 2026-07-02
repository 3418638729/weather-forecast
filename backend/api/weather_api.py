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
    cities = await geo_service.search_city(city)
    if not cities:
        raise HTTPException(status_code=404, detail=f"未找到城市: {city}")

    city_id = cities[0].city_id
    weather = await weather_service.get_current_weather(city_id)

    if weather is None:
        raise HTTPException(
            status_code=502,
            detail="天气 API 调用失败，请稍后重试"
        )

    return {
        "location": cities[0].model_dump(),
        "current": weather.model_dump(),
    }


@router.get("/weather/forecast")
async def get_forecast(city: str = Query(..., description="城市名称")):
    """
    获取某个城市的 7 天天气预报
    :param city: 城市名称
    :return: 7 天天气预报数据
    """
    cities = await geo_service.search_city(city)
    if not cities:
        raise HTTPException(status_code=404, detail=f"未找到城市: {city}")

    city_id = cities[0].city_id
    forecast = await weather_service.get_7day_forecast(city_id)

    return {
        "location": cities[0].model_dump(),
        "daily": [day.model_dump() for day in forecast],
    }


@router.get("/weather/all")
async def get_all_weather(city: str = Query(..., description="城市名称")):
    """
    获取某个城市的完整天气信息（实时+7日+逐小时）
    :param city: 城市名称
    :return: 完整天气数据
    """
    cities = await geo_service.search_city(city)
    if not cities:
        raise HTTPException(status_code=404, detail=f"未找到城市: {city}")

    city_id = cities[0].city_id
    weather = await weather_service.get_all_weather(city_id)

    return {
        "location": cities[0].model_dump(),
        "current": weather.current.model_dump() if weather.current else None,
        "daily": [day.model_dump() for day in weather.daily],
        "hourly": [h.model_dump() for h in weather.hourly],
    }


@router.get("/city/search")
async def search_city(query: str = Query(..., min_length=1, description="城市名称关键词")):
    """
    城市搜索接口
    :param query: 城市名关键词
    :return: 匹配的城市列表
    """
    suggestions = await geo_service.search_city_suggestions(query)
    return {"cities": suggestions}
