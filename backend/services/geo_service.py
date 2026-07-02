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
        # TODO: Codex — 调用和风天气城市查询 API
        # 接口: GET {geo_url}/city/lookup?key={api_key}&location={query}
        pass

    async def get_city_by_id(self, city_id: str) -> Optional[LocationInfo]:
        """
        根据城市ID获取城市信息
        :param city_id: 和风天气城市ID
        :return: LocationInfo 对象
        """
        # TODO: Codex — 通过城市ID查询城市信息
        # 接口: GET {geo_url}/city/lookup?key={api_key}&location={city_id}
        pass

    def _parse_location(self, data: dict) -> Optional[LocationInfo]:
        """
        将和风天气 API 返回的城市数据解析为 LocationInfo
        :param data: API 返回的 location 对象
        :return: LocationInfo 对象
        """
        # TODO: Codex — 字段映射
        pass

    async def search_city_suggestions(self, query: str) -> List[dict]:
        """
        获取城市搜索建议（供前端自动补全使用）
        :param query: 用户输入的部分城市名
        :return: 简洁的城市建议列表 [{name, adm1, city_id}]
        """
        # TODO: Codex — 调用 search_city 并精简返回结果
        pass
