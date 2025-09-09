# 🔧 Scripts 工具脚本说明

这个目录包含了TravelHelper项目的各种工具脚本和调试程序。

## 📂 文件分类

### 🔐 **安全管理脚本**
- `reencode_keys.py` - API密钥重新编码工具
- `verify_security.py` - 安全系统验证脚本
- `clean_sensitive_keys.py` - 清理敏感信息脚本

### 🐛 **调试脚本**
- `debug_encoding.py` - 密钥编码调试
- `debug_weather.py` - 天气API调试
- `debug_weather_detailed.py` - 详细天气API测试
- `debug_serpapi_service.py` - SerpAPI服务调试

### 🧪 **简单测试脚本**
- `simple_weather_test.py` - 简单天气API测试
- `simple_serpapi_test.py` - 简单SerpAPI测试

## 🚀 使用方法

### 安全管理
```bash
# 重新编码API密钥
python scripts/reencode_keys.py

# 验证安全系统
python scripts/verify_security.py
```

### 调试测试
```bash
# 调试天气API
python scripts/debug_weather.py

# 测试SerpAPI
python scripts/simple_serpapi_test.py
```

## ⚠️ 注意事项

1. **环境准备**: 运行前确保已配置虚拟环境
2. **API密钥**: 大部分脚本需要正确的API密钥配置
3. **网络代理**: 某些脚本需要代理配置才能正常工作
4. **依赖包**: 确保已安装requirements.txt中的所有依赖

## 📝 维护建议

- 定期运行`verify_security.py`检查安全状态
- 新增调试脚本时请遵循命名规范
- 废弃的脚本请及时清理或移至archive目录
