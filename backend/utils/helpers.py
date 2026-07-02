"""
天气预报项目 — 工具函数

通用工具函数集合。
"""

from datetime import datetime, date
from typing import Optional


def format_timestamp(ts: str) -> str:
    """
    将 ISO 时间戳格式化为可读时间
    :param ts: ISO 格式时间戳，如 "2024-01-15T10:30+08:00"
    :return: 格式化后的时间，如 "2024-01-15 10:30"
    """
    # TODO: Codex — 解析 ISO 时间戳并格式化
    pass


def get_weather_icon_url(icon_code: str) -> str:
    """
    根据天气图标代码获取图标 URL
    和风天气图标: https://dev.qweather.com/assets/img/icon/{code}.png
    :param icon_code: 天气图标代码，如 "100"（晴）
    :return: 完整的图标 URL
    """
    # TODO: Codex — 返回和风天气图标资源链接
    pass


def celsius_to_fahrenheit(celsius: str) -> float:
    """
    摄氏度转华氏度（可选功能）
    :param celsius: 摄氏度字符串
    :return: 华氏度数值
    """
    # TODO: Codex — 单位转换
    pass


def get_wind_description(scale: str) -> str:
    """
    根据风力等级返回描述性文字
    :param scale: 风力等级字符串，如 "3"
    :return: 描述，如 "微风"
    """
    # TODO: Codex — 风力等级对照表
    pass
