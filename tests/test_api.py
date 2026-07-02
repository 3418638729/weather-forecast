"""
天气预报项目 — API 接口测试
"""

import pytest
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient
from backend.app import app
from backend.api.weather_api import geo_service, weather_service

client = TestClient(app)


def _make_mock_location():
    """创建模拟的 LocationInfo 对象"""
    class MockLocation:
        def __init__(self):
            self.city_id = '101010100'
            self.name = '北京'
            self.adm1 = '北京市'
            self.adm2 = '北京城区'
            self.lat = '39.90'
            self.lon = '116.41'
        def model_dump(self):
            return {
                'city_id': self.city_id, 'name': self.name,
                'adm1': self.adm1, 'adm2': self.adm2,
                'lat': self.lat, 'lon': self.lon,
            }
    return MockLocation()


def _make_mock_current():
    """创建模拟的 CurrentWeather 对象"""
    class MockCurrent:
        def __init__(self):
            self.temp = '22'
            self.feelsLike = '20'
            self.icon = '100'
            self.text = '晴'
            self.windDir = '南风'
            self.windScale = '3'
            self.windSpeed = '15'
            self.humidity = '45'
            self.precip = '0.0'
            self.pressure = '1013'
            self.vis = '10'
            self.cloud = '10'
            self.dew = '8'
            self.updateTime = '2024-01-15T10:30+08:00'
        def model_dump(self):
            return {
                'temp': self.temp, 'feelsLike': self.feelsLike,
                'icon': self.icon, 'text': self.text,
                'windDir': self.windDir, 'windScale': self.windScale,
                'windSpeed': self.windSpeed, 'humidity': self.humidity,
                'precip': self.precip, 'pressure': self.pressure,
                'vis': self.vis, 'cloud': self.cloud, 'dew': self.dew,
                'updateTime': self.updateTime,
            }
    return MockCurrent()


class TestWeatherAPI:
    """天气 API 测试"""

    def test_health_check(self):
        """健康检查接口测试"""
        resp = client.get("/health")
        assert resp.status_code == 200
        data = resp.json()
        assert data["status"] == "ok"
        assert data["service"] == "weather-forecast"

    def test_city_search_empty_query(self):
        """搜索空关键词返回 422"""
        resp = client.get("/api/city/search")
        assert resp.status_code == 422

    def test_city_search_empty_string(self):
        """搜索空字符串返回 422"""
        resp = client.get("/api/city/search?query=")
        assert resp.status_code == 422

    def test_get_weather_no_city(self):
        """不传城市参数返回 422"""
        resp = client.get("/api/weather/current")
        assert resp.status_code == 422

    @patch.object(geo_service, "search_city", new_callable=AsyncMock)
    def test_get_weather_city_not_found(self, mock_search):
        """查询不存在的城市返回 404"""
        mock_search.return_value = []
        resp = client.get("/api/weather/current?city=不存在的城市")
        assert resp.status_code == 404
        assert "未找到" in resp.json()["detail"]

    @patch.object(geo_service, "search_city_suggestions", new_callable=AsyncMock)
    def test_city_search_success(self, mock_suggestions):
        """城市搜索成功"""
        mock_suggestions.return_value = [
            {"name": "北京", "adm1": "北京市", "city_id": "101010100"}
        ]
        resp = client.get("/api/city/search?query=北京")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data["cities"]) == 1
        assert data["cities"][0]["name"] == "北京"

    @patch.object(geo_service, "search_city", new_callable=AsyncMock)
    @patch.object(weather_service, "get_current_weather", new_callable=AsyncMock)
    def test_get_current_weather_success(self, mock_weather, mock_search):
        """获取实时天气成功"""
        mock_search.return_value = [_make_mock_location()]
        mock_weather.return_value = _make_mock_current()

        resp = client.get("/api/weather/current?city=北京")
        assert resp.status_code == 200
        data = resp.json()
        assert data["current"]["temp"] == "22"
        assert data["current"]["text"] == "晴"
        assert data["location"]["name"] == "北京"

    @patch.object(geo_service, "search_city", new_callable=AsyncMock)
    @patch.object(weather_service, "get_current_weather", new_callable=AsyncMock)
    def test_get_current_weather_api_error(self, mock_weather, mock_search):
        """天气API调用失败返回 502"""
        mock_search.return_value = [_make_mock_location()]
        mock_weather.return_value = None

        resp = client.get("/api/weather/current?city=北京")
        assert resp.status_code == 502

    def test_frontend_index(self):
        """测试前端首页可访问"""
        resp = client.get("/")
        assert resp.status_code == 200
        assert "天气预报" in resp.text

    def test_frontend_css(self):
        """测试CSS文件可访问"""
        resp = client.get("/css/style.css")
        assert resp.status_code == 200

    def test_frontend_js(self):
        """测试JS文件可访问"""
        resp = client.get("/js/app.js")
        assert resp.status_code == 200
