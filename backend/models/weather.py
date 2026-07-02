"""
天气预报项目 — 天气数据模型

定义和风天气 API 返回数据的 Pydantic 模型。
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class LocationInfo(BaseModel):
    """城市信息"""
    city_id: str
    name: str
    adm1: str  # 省级
    adm2: str  # 市级
    lat: str
    lon: str


class CurrentWeather(BaseModel):
    """实时天气数据"""
    temp: str          # 温度（℃）
    feelsLike: str     # 体感温度
    icon: str          # 天气图标代码
    text: str          # 天气状况描述
    windDir: str       # 风向
    windScale: str     # 风力等级
    windSpeed: str     # 风速（km/h）
    humidity: str      # 湿度（%）
    precip: str        # 降水量（mm）
    pressure: str      # 大气压强（hPa）
    vis: str           # 能见度（km）
    cloud: str         # 云量（%）
    dew: str           # 露点温度（℃）
    updateTime: str    # 数据更新时间


class DailyForecast(BaseModel):
    """每日天气预报"""
    date: str          # 日期
    tempMax: str       # 最高温度
    tempMin: str       # 最低温度
    iconDay: str       # 白天天气图标
    textDay: str       # 白天天气描述
    iconNight: str     # 夜间天气图标
    textNight: str     # 夜间天气描述
    windDirDay: str    # 白天风向
    windScaleDay: str  # 白天风力等级
    windDirNight: str  # 夜间风向
    windScaleNight: str # 夜间风力等级
    humidity: str      # 相对湿度
    precip: str        # 降水量
    pressure: str      # 大气压强
    vis: str           # 能见度
    cloud: str         # 云量
    uvIndex: str       # 紫外线指数


class HourlyForecast(BaseModel):
    """逐小时天气预报"""
    date: str          # 时间
    temp: str          # 温度
    icon: str          # 天气图标
    text: str          # 天气描述
    windDir: str       # 风向
    windScale: str     # 风力等级
    humidity: str      # 湿度
    precip: str        # 降水量
    pop: str           # 降水概率（%）
    pressure: str      # 大气压强


class WeatherResponse(BaseModel):
    """整体天气响应"""
    location: LocationInfo
    current: Optional[CurrentWeather] = None
    daily: List[DailyForecast] = []
    hourly: List[HourlyForecast] = []
