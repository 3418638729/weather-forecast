"""
天气预报项目 — API 接口测试

TODO: Codex — 补全 FastAPI TestClient 测试
"""

from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)


class TestWeatherAPI:
    """天气 API 测试"""

    def test_health_check(self):
        """健康检查接口测试"""
        # TODO: Codex — GET /health 验证 200 和返回字段
        pass

    def test_city_search_empty_query(self):
        """搜索空关键词返回 422"""
        # TODO: Codex — GET /api/city/search?query= 验证 422
        pass

    def test_get_weather_invalid_city(self):
        """查询不存在的城市"""
        # TODO: Codex — mock 服务层，验证返回友好错误
        pass
