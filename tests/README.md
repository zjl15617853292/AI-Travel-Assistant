# 🧪 Tests 测试文件说明

这个目录包含了TravelHelper项目的完整测试套件。

## 📂 测试分类

### 🔌 **API测试**
- `test_all_apis.py` - 所有API集成测试
- `test_api_client.py` - API客户端测试
- `test_api_direct.py` - 直接API调用测试
- `test_proxy_apis.py` - 代理API测试

### 🌦️ **天气服务测试**
- `test_weather_api.py` - 天气API基础测试
- `test_weather_service.py` - 天气服务测试
- `test_complete_weather.py` - 完整天气功能测试
- `test_travel_weather.py` - 旅行天气集成测试

### 🇨🇳 **中文城市测试**
- `test_chinese_cities.py` - 中文城市支持测试
- `test_chinese_forecast.py` - 中文城市天气预报
- `test_chinese_integration.py` - 中文城市集成测试

### 🔍 **搜索服务测试**
- `test_serpapi.py` - SerpAPI基础测试
- `test_serpapi_debug.py` - SerpAPI调试测试
- `test_google_maps.py` - 地图服务测试
- `test_geocoding.py` - 地理编码测试

### 💭 **对话记忆测试**
- `test_conversation_memory.py` - 对话记忆功能测试

### 🕒 **时间相关测试**
- `test_time_info.py` - 时间信息准确性测试
- `test_2025_integration.py` - 2025年时间集成测试

### 🔐 **安全测试**
- `test_secure_keys.py` - API密钥安全测试

### 🏗️ **完整应用测试**
- `test_complete_app.py` - 完整应用功能测试

## 🚀 运行测试

### 运行单个测试
```bash
python tests/test_weather_api.py
```

### 运行特定类别测试
```bash
# 运行所有天气相关测试
python tests/test_*weather*.py

# 运行所有中文城市测试
python tests/test_chinese*.py
```

### 批量运行测试（推荐使用pytest）
```bash
pip install pytest
pytest tests/
```

## 📋 测试状态

### ✅ **稳定测试**
- 天气API测试
- 中文城市测试
- 对话记忆测试
- 安全系统测试

### ⚠️ **需要网络的测试**
- 所有外部API测试需要网络连接
- 某些测试需要代理配置
- SerpAPI测试需要有效的API配额

## 🔧 维护指南

### 添加新测试
1. 遵循命名规范：`test_[功能]_[类型].py`
2. 包含适当的错误处理
3. 添加必要的文档说明

### 测试分类建议
- **单元测试**: 测试单个函数或方法
- **集成测试**: 测试服务间的交互
- **端到端测试**: 测试完整的用户场景

### 常见问题
- **网络超时**: 某些外部API可能响应较慢
- **API配额**: 注意SerpAPI等服务的使用限制
- **环境依赖**: 确保测试环境与生产环境一致
