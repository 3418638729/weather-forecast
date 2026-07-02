"""
天气预报项目 — 工具函数

通用工具函数集合。
"""

from datetime import datetime
from typing import Optional


def format_timestamp(ts: str) -> str:
    """
    将 ISO 时间戳格式化为可读时间
    :param ts: ISO 格式时间戳，如 "2024-01-15T10:30+08:00"
    :return: 格式化后的时间，如 "2024-01-15 10:30"
    """
    if not ts:
        return ""
    try:
        if "+" in ts:
            ts_clean = ts.split("+")[0]
        elif len(ts) > 10 and "-" in ts[10:]:
            ts_clean = ts[:19]
        else:
            ts_clean = ts[:19]
        dt = datetime.fromisoformat(ts_clean)
        return dt.strftime("%Y-%m-%d %H:%M")
    except (ValueError, IndexError):
        return ts[:16].replace("T", " ") if len(ts) >= 16 else ts


def get_weather_icon_url(icon_code: str) -> str:
    """
    根据天气图标代码获取图标 URL
    :param icon_code: 天气图标代码，如 "100"（晴）
    :return: 完整的图标 URL
    """
    if not icon_code:
        return ""
    return f"https://devapi.qweather.com/img/weather/{icon_code}.png"


def celsius_to_fahrenheit(celsius: str) -> float:
    """
    摄氏度转华氏度（可选功能）
    :param celsius: 摄氏度字符串
    :return: 华氏度数值
    """
    try:
        c = float(celsius)
        return round(c * 9 / 5 + 32, 1)
    except (ValueError, TypeError):
        return 0.0


def get_wind_description(scale: str) -> str:
    """
    根据风力等级返回描述性文字
    :param scale: 风力等级字符串，如 "3"
    :return: 描述，如 "微风"
    """
    wind_map = {
        "0": "无风", "1": "软风", "2": "轻风", "3": "微风",
        "4": "和风", "5": "清风", "6": "强风", "7": "疾风",
        "8": "大风", "9": "烈风", "10": "狂风", "11": "暴风",
        "12": "飓风",
    }
    return wind_map.get(scale, f"{scale}级")
