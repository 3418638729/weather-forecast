"""
天气预报项目 — 和风天气服务

调用和风天气 API 获取实时天气、7日预报、逐小时预报。
"""

import httpx
from typing import Optional, List
from backend.config import QWEATHER_API_KEY, QWEATHER_BASE_URL
from backend.models.weather import (
    LocationInfo, CurrentWeather,
    DailyForecast, HourlyForecast, WeatherResponse
)


class WeatherService:
    """天气查询服务，封装和风天气 API 调用"""

    def __init__(self):
        self.api_key = QWEATHER_API_KEY
        self.base_url = QWEATHER_BASE_URL

    async def get_current_weather(self, city_id: str) -> Optional[CurrentWeather]:
        """
        查询实时天气
        :param city_id: 和风天气城市ID
        :return: CurrentWeather 对象，失败返回 None
        """
        # TODO: Codex — 调用和风天气实时天气 API
        # 参考文档: https://dev.qweather.com/docs/api/weather/weather-now/
        # 接口: GET {base_url}/weather/now?key={api_key}&location={city_id}
        pass

    async def get_7day_forecast(self, city_id: str) -> List[DailyForecast]:
        """
        查询未来7天天气预报
        :param city_id: 和风天气城市ID
        :return: DailyForecast 列表
        """
        # TODO: Codex — 调用和风天气 7天预报 API
        # 接口: GET {base_url}/weather/7d?key={api_key}&location={city_id}
        pass

    async def get_hourly_forecast(self, city_id: str) -> List[HourlyForecast]:
        """
        查询逐小时预报 (未来24小时)
        :param city_id: 和风天气城市ID
        :return: HourlyForecast 列表
        """
        # TODO: Codex — 调用和风天气逐小时预报 API
        # 接口: GET {base_url}/weather/24h?key={api_key}&location={city_id}
        pass

    async def get_all_weather(self, city_id: str) -> WeatherResponse:
        """
        获取完整天气数据（实时+7日+逐小时）
        :param city_id: 和风天气城市ID
        :return: WeatherResponse 完整天气对象
        """
        # TODO: Codex — 并发调用三个接口，合并结果
        pass

    def _parse_current(self, data: dict) -> Optional[CurrentWeather]:
        """
        将和风天气 API 返回的实时天气数据解析为 CurrentWeather 对象
        :param data: API 返回的 JSON 中的 "now" 字段
        :return: CurrentWeather 对象
        """
        # TODO: Codex — 字段映射解析
        pass

    def _parse_daily(self, data_list: list) -> List[DailyForecast]:
        """
        将和风天气 API 返回的预报数据解析为 DailyForecast 列表
        :param data_list: API 返回的 "daily" 数组
        :return: DailyForecast 列表
        """
        # TODO: Codex — 遍历解析每日数据
        pass

    def _parse_hourly(self, data_list: list) -> List[HourlyForecast]:
        """
        将和风天气 API 返回的逐小时数据解析为 HourlyForecast 列表
        :param data_list: API 返回的 "hourly" 数组
        :return: HourlyForecast 列表
        """
        # TODO: Codex — 遍历解析小时数据
        pass
