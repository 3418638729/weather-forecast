# 天气预报 (Weather Forecast)

一个基于 **FastAPI + 和风天气 API** 的天气预报 Web 应用。

## 功能

- 实时天气查询（温度、湿度、风力、天气状况）
- 未来 7 天天气预报
- 城市搜索（中文城市名自动补全）
- 响应式设计（手机 + 桌面）

## 技术栈

- **后端**: Python FastAPI
- **前端**: HTML + CSS + JavaScript (原生)
- **数据源**: 和风天气 API (QWeather)
- **HTTP 客户端**: httpx

## 快速开始

### 1. 获取和风天气 API Key

前往 [和风天气官网](https://dev.qweather.com/) 注册并获取 API Key。

### 2. 配置

```bash
# 复制环境变量模板
cp .env.example .env
# 编辑 .env 填入你的 API Key
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 启动服务

```bash
uvicorn backend.app:app --reload --host 0.0.0.0 --port 8000
```

### 5. 访问

浏览器打开 `http://localhost:8000`

## API 文档

启动服务后访问 `http://localhost:8000/docs` 查看自动生成的 API 文档。

## 项目结构

```
weather-forecast/
├── backend/          # 后端代码
│   ├── app.py        # FastAPI 入口
│   ├── config.py     # 配置管理
│   ├── models/       # 数据模型
│   ├── services/     # 业务逻辑
│   ├── api/          # API 路由
│   └── utils/        # 工具函数
├── frontend/         # 前端代码
├── tests/            # 测试
└── docs/             # 文档
```
