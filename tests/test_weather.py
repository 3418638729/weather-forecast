"""
天气预报项目 — 天气服务单元测试
"""

import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from backend.services.weather_service import WeatherService
from backend.services.geo_service import GeoService
from backend.models.weather import (
    CurrentWeather, DailyForecast, HourlyForecast, LocationInfo
)


class TestWeatherService:
    """天气服务测试"""

    @pytest.fixture
    def service(self):
        svc = WeatherService()
        svc.api_key = "test_api_key"  # 设置测试用 API Key
        return svc

    @pytest.mark.asyncio
    async def test_get_current_weather_success(self, service):
        """测试实时天气获取成功"""
        mock_data = {
            "code": "200",
            "now": {
                "temp": "22", "feelsLike": "20", "icon": "100",
                "text": "晴", "windDir": "南风", "windScale": "3",
                "windSpeed": "15", "humidity": "45", "precip": "0.0",
                "pressure": "1013", "vis": "10", "cloud": "10",
                "dew": "8", "obsTime": "2024-01-15T10:30+08:00"
            }
        }

        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            # httpx.AsyncClient() -> cm -> cm.__aenter__ -> client -> client.get() -> resp
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.get_current_weather("101010100")

            assert result is not None
            assert result.temp == "22"
            assert result.text == "晴"
            assert result.icon == "100"

    @pytest.mark.asyncio
    async def test_get_current_weather_failure(self, service):
        """测试实时天气获取失败（网络错误等）"""
        with patch("httpx.AsyncClient") as mock_async:
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.side_effect = Exception("Network error")

            result = await service.get_current_weather("101010100")
            assert result is None

    @pytest.mark.asyncio
    async def test_get_7day_forecast(self, service):
        """测试7日预报返回正确数量的数据"""
        mock_daily = [{
            "fxDate": f"2024-01-{15+i:02d}", "tempMax": "5", "tempMin": "-2",
            "iconDay": "100", "textDay": "晴", "iconNight": "101",
            "textNight": "多云", "windDirDay": "南", "windScaleDay": "2",
            "windDirNight": "西南", "windScaleNight": "1", "humidity": "50",
            "precip": "0", "pressure": "1020", "vis": "15", "cloud": "20",
            "uvIndex": "3"
        } for i in range(7)]
        mock_data = {"code": "200", "daily": mock_daily}

        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.get_7day_forecast("101010100")
            assert len(result) == 7
            assert isinstance(result[0], DailyForecast)

    @pytest.mark.asyncio
    async def test_get_7day_forecast_empty(self, service):
        """测试7日预报接口返回空数据"""
        mock_data = {"code": "200", "daily": []}
        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.get_7day_forecast("101010100")
            assert result == []

    @pytest.mark.asyncio
    async def test_get_hourly_forecast(self, service):
        """测试逐小时预报"""
        mock_data = {
            "code": "200",
            "hourly": [{
                "fxTime": "2024-06-15T14:00+08:00", "temp": "28", "icon": "100",
                "text": "晴", "windDir": "南风", "windScale": "3",
                "humidity": "45", "precip": "0.0", "pop": "10", "pressure": "1010"
            }]
        }
        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.get_hourly_forecast("101010100")
            assert len(result) == 1
            assert result[0].temp == "28"
            assert result[0].pop == "10"

    def test_parse_current(self, service):
        """测试实时数据解析"""
        data = {
            "temp": "25", "feelsLike": "27", "icon": "104",
            "text": "阴天", "windDir": "东风", "windScale": "2",
            "windSpeed": "10", "humidity": "60", "precip": "0.0",
            "pressure": "1008", "vis": "8", "cloud": "80",
            "dew": "15", "obsTime": "2024-06-15T14:00+08:00"
        }
        result = service._parse_current(data)
        assert result is not None
        assert result.temp == "25"
        assert result.text == "阴天"
        assert result.humidity == "60"

    def test_parse_current_empty(self, service):
        """测试空数据解析"""
        assert service._parse_current(None) is None
        assert service._parse_current({}) is None  # 空字典返回None

    def test_parse_daily(self, service):
        """测试每日预报解析"""
        data_list = [{
            "fxDate": "2024-06-15", "tempMax": "30", "tempMin": "22",
            "iconDay": "100", "textDay": "晴", "iconNight": "101",
            "textNight": "多云", "windDirDay": "南", "windScaleDay": "3",
            "windDirNight": "东南", "windScaleNight": "2", "humidity": "40",
            "precip": "0", "pressure": "1010", "vis": "20", "cloud": "10",
            "uvIndex": "7"
        }]
        result = service._parse_daily(data_list)
        assert len(result) == 1
        assert result[0].tempMax == "30"
        assert result[0].tempMin == "22"

    def test_parse_daily_empty(self, service):
        """测试空列表解析"""
        assert service._parse_daily([]) == []

    def test_parse_hourly(self, service):
        """测试逐小时解析"""
        data_list = [{
            "fxTime": "2024-06-15T14:00+08:00", "temp": "28", "icon": "100",
            "text": "晴", "windDir": "南风", "windScale": "3",
            "humidity": "45", "precip": "0.0", "pop": "10", "pressure": "1010"
        }]
        result = service._parse_hourly(data_list)
        assert len(result) == 1
        assert result[0].temp == "28"
        assert result[0].pop == "10"


class TestGeoService:
    """地理服务测试"""

    @pytest.fixture
    def service(self):
        svc = GeoService()
        svc.api_key = "test_api_key"
        return svc

    @pytest.mark.asyncio
    async def test_search_city(self, service):
        """测试城市搜索"""
        mock_data = {
            "code": "200",
            "location": [{
                "id": "101010100", "name": "北京", "adm1": "北京市",
                "adm2": "北京城区", "lat": "39.90", "lon": "116.41"
            }]
        }
        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.search_city("北京")
            assert len(result) == 1
            assert result[0].name == "北京"
            assert result[0].city_id == "101010100"

    @pytest.mark.asyncio
    async def test_search_city_empty(self, service):
        """测试搜索不存在城市"""
        mock_data = {"code": "200", "location": []}
        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.search_city("不存在的城市")
            assert result == []

    def test_parse_location(self, service):
        """测试城市数据解析"""
        data = {
            "id": "101020100", "name": "上海", "adm1": "上海市",
            "adm2": "上海城区", "lat": "31.23", "lon": "121.47"
        }
        result = service._parse_location(data)
        assert result is not None
        assert result.name == "上海"
        assert result.city_id == "101020100"

    def test_parse_location_empty(self, service):
        """测试空数据解析"""
        assert service._parse_location(None) is None

    @pytest.mark.asyncio
    async def test_get_city_by_id(self, service):
        """测试通过ID查询城市"""
        mock_data = {
            "code": "200",
            "location": [{
                "id": "101020100", "name": "上海", "adm1": "上海市",
                "adm2": "上海城区", "lat": "31.23", "lon": "121.47"
            }]
        }
        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.get_city_by_id("101020100")
            assert result is not None
            assert result.name == "上海"

    @pytest.mark.asyncio
    async def test_get_city_by_id_not_found(self, service):
        """测试通过不存在的ID查询"""
        mock_data = {"code": "200", "location": []}
        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.get_city_by_id("000000000")
            assert result is None

    @pytest.mark.asyncio
    async def test_search_city_suggestions(self, service):
        """测试城市搜索建议"""
        mock_data = {
            "code": "200",
            "location": [{
                "id": "101010100", "name": "北京", "adm1": "北京市",
                "adm2": "北京城区", "lat": "39.90", "lon": "116.41"
            }]
        }
        with patch("httpx.AsyncClient") as mock_async:
            mock_resp = MagicMock()
            mock_resp.json.return_value = mock_data
            mock_resp.raise_for_status.return_value = None
            cm = mock_async.return_value
            cm.__aenter__.return_value.get.return_value = mock_resp

            result = await service.search_city_suggestions("北京")
            assert len(result) == 1
            assert result[0]["name"] == "北京"
            assert "city_id" in result[0]
