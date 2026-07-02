"""
天气预报项目 — 地理位置服务

使用和风天气城市查询 API 实现城市名称搜索和城市 ID 获取。
"""

import httpx
from typing import List, Optional
from backend.config import QWEATHER_API_KEY, QWEATHER_GEO_URL
from backend.models.weather import LocationInfo


class GeoService:
    """地理位置查询服务"""

    def __init__(self):
        self.api_key = QWEATHER_API_KEY
        self.geo_url = QWEATHER_GEO_URL

    async def search_city(self, query: str) -> List[LocationInfo]:
        """
        根据城市名称模糊搜索
        :param query: 城市名关键词（支持中文）
        :return: 匹配的城市列表
        """
        if not self.api_key:
            return []
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.get(
                    f"{self.geo_url}/city/lookup",
                    params={"key": self.api_key, "location": query},
                    timeout=10
                )
                resp.raise_for_status()
                data = resp.json()
                if data.get("code") == "200" and "location" in data:
                    return [self._parse_location(loc) for loc in data["location"] if loc]
                return []
            except Exception:
                return []

    async def get_city_by_id(self, city_id: str) -> Optional[LocationInfo]:
        """
        根据城市ID获取城市信息
        :param city_id: 和风天气城市ID
        :return: LocationInfo 对象
        """
        if not self.api_key:
            return None
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.get(
                    f"{self.geo_url}/city/lookup",
                    params={"key": self.api_key, "location": city_id},
                    timeout=10
                )
                resp.raise_for_status()
                data = resp.json()
                if data.get("code") == "200" and "location" in data and data["location"]:
                    return self._parse_location(data["location"][0])
                return None
            except Exception:
                return None

    def _parse_location(self, data: dict) -> Optional[LocationInfo]:
        """
        将和风天气 API 返回的城市数据解析为 LocationInfo
        :param data: API 返回的 location 对象
        :return: LocationInfo 对象
        """
        if not data:
            return None
        return LocationInfo(
            city_id=data.get("id", ""),
            name=data.get("name", ""),
            adm1=data.get("adm1", ""),
            adm2=data.get("adm2", ""),
            lat=data.get("lat", ""),
            lon=data.get("lon", ""),
        )

    async def search_city_suggestions(self, query: str) -> List[dict]:
        """
        获取城市搜索建议（供前端自动补全使用）
        :param query: 用户输入的部分城市名
        :return: 简洁的城市建议列表 [{name, adm1, city_id}]
        """
        cities = await self.search_city(query)
        return [
            {"name": c.name, "adm1": c.adm1, "city_id": c.city_id}
            for c in cities
        ]
