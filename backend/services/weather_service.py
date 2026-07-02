"""
天气预报项目 — 和风天气服务

调用和风天气 API 获取实时天气、7日预报、逐小时预报。
"""

import httpx
import asyncio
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
        if not self.api_key:
            return None
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.get(
                    f"{self.base_url}/weather/now",
                    params={"key": self.api_key, "location": city_id},
                    timeout=10
                )
                resp.raise_for_status()
                data = resp.json()
                if data.get("code") == "200" and "now" in data:
                    return self._parse_current(data["now"])
                return None
            except Exception:
                return None

    async def get_7day_forecast(self, city_id: str) -> List[DailyForecast]:
        """
        查询未来7天天气预报
        :param city_id: 和风天气城市ID
        :return: DailyForecast 列表
        """
        if not self.api_key:
            return []
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.get(
                    f"{self.base_url}/weather/7d",
                    params={"key": self.api_key, "location": city_id},
                    timeout=10
                )
                resp.raise_for_status()
                data = resp.json()
                if data.get("code") == "200" and "daily" in data:
                    return self._parse_daily(data["daily"])
                return []
            except Exception:
                return []

    async def get_hourly_forecast(self, city_id: str) -> List[HourlyForecast]:
        """
        查询逐小时预报 (未来24小时)
        :param city_id: 和风天气城市ID
        :return: HourlyForecast 列表
        """
        if not self.api_key:
            return []
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.get(
                    f"{self.base_url}/weather/24h",
                    params={"key": self.api_key, "location": city_id},
                    timeout=10
                )
                resp.raise_for_status()
                data = resp.json()
                if data.get("code") == "200" and "hourly" in data:
                    return self._parse_hourly(data["hourly"])
                return []
            except Exception:
                return []

    async def get_all_weather(self, city_id: str) -> WeatherResponse:
        """
        获取完整天气数据（实时+7日+逐小时）
        :param city_id: 和风天气城市ID
        :return: WeatherResponse 完整天气对象
        """
        current_task = self.get_current_weather(city_id)
        daily_task = self.get_7day_forecast(city_id)
        hourly_task = self.get_hourly_forecast(city_id)

        current, daily, hourly = await asyncio.gather(
            current_task, daily_task, hourly_task
        )

        return WeatherResponse(
            current=current,
            daily=daily,
            hourly=hourly,
        )

    def _parse_current(self, data: dict) -> Optional[CurrentWeather]:
        """
        将和风天气 API 返回的实时天气数据解析为 CurrentWeather 对象
        :param data: API 返回的 JSON 中的 "now" 字段
        :return: CurrentWeather 对象
        """
        if not data:
            return None
        return CurrentWeather(
            temp=data.get("temp", ""),
            feelsLike=data.get("feelsLike", ""),
            icon=data.get("icon", ""),
            text=data.get("text", ""),
            windDir=data.get("windDir", ""),
            windScale=data.get("windScale", ""),
            windSpeed=data.get("windSpeed", ""),
            humidity=data.get("humidity", ""),
            precip=data.get("precip", ""),
            pressure=data.get("pressure", ""),
            vis=data.get("vis", ""),
            cloud=data.get("cloud", ""),
            dew=data.get("dew", ""),
            updateTime=data.get("obsTime", ""),
        )

    def _parse_daily(self, data_list: list) -> List[DailyForecast]:
        """
        将和风天气 API 返回的预报数据解析为 DailyForecast 列表
        :param data_list: API 返回的 "daily" 数组
        :return: DailyForecast 列表
        """
        result = []
        for item in data_list:
            if not item:
                continue
            result.append(DailyForecast(
                date=item.get("fxDate", ""),
                tempMax=item.get("tempMax", ""),
                tempMin=item.get("tempMin", ""),
                iconDay=item.get("iconDay", ""),
                textDay=item.get("textDay", ""),
                iconNight=item.get("iconNight", ""),
                textNight=item.get("textNight", ""),
                windDirDay=item.get("windDirDay", ""),
                windScaleDay=item.get("windScaleDay", ""),
                windDirNight=item.get("windDirNight", ""),
                windScaleNight=item.get("windScaleNight", ""),
                humidity=item.get("humidity", ""),
                precip=item.get("precip", ""),
                pressure=item.get("pressure", ""),
                vis=item.get("vis", ""),
                cloud=item.get("cloud", ""),
                uvIndex=item.get("uvIndex", ""),
            ))
        return result

    def _parse_hourly(self, data_list: list) -> List[HourlyForecast]:
        """
        将和风天气 API 返回的逐小时数据解析为 HourlyForecast 列表
        :param data_list: API 返回的 "hourly" 数组
        :return: HourlyForecast 列表
        """
        result = []
        for item in data_list:
            if not item:
                continue
            result.append(HourlyForecast(
                date=item.get("fxTime", ""),
                temp=item.get("temp", ""),
                icon=item.get("icon", ""),
                text=item.get("text", ""),
                windDir=item.get("windDir", ""),
                windScale=item.get("windScale", ""),
                humidity=item.get("humidity", ""),
                precip=item.get("precip", ""),
                pop=item.get("pop", ""),
                pressure=item.get("pressure", ""),
            ))
        return result
