"""
天气预报项目 — 天气服务单元测试

TODO: Codex — 补全测试用例
"""

import pytest
from unittest.mock import AsyncMock, patch
from backend.services.weather_service import WeatherService
from backend.services.geo_service import GeoService


class TestWeatherService:
    """天气服务测试"""

    @pytest.mark.asyncio
    async def test_get_current_weather_success(self):
        """测试实时天气获取成功"""
        # TODO: Codex — mock httpx 请求，验证返回 CurrentWeather 对象
        pass

    @pytest.mark.asyncio
    async def test_get_current_weather_failure(self):
        """测试实时天气获取失败（网络错误等）"""
        # TODO: Codex — mock 网络错误，验证返回 None
        pass

    @pytest.mark.asyncio
    async def test_get_7day_forecast(self):
        """测试7日预报返回正确数量的数据"""
        # TODO: Codex — mock API 返回 7 天数据，验证长度为 7
        pass

    def test_parse_current(self):
        """测试实时数据解析"""
        # TODO: Codex — 模拟 API JSON 数据，验证解析到模型
        pass

    def test_parse_daily(self):
        """测试每日预报解析"""
        # TODO: Codex — 模拟预报 JSON 数组，验证解析
        pass


class TestGeoService:
    """地理服务测试"""

    @pytest.mark.asyncio
    async def test_search_city(self):
        """测试城市搜索"""
        # TODO: Codex — mock 城市查询 API，验证返回列表
        pass

    @pytest.mark.asyncio
    async def test_search_city_empty(self):
        """测试搜索不存在城市"""
        # TODO: Codex — mock 返回空结果，验证空列表
        pass
