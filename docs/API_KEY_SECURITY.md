# API密钥安全管理系统

## 概述

TravelHelper项目实现了一个安全的API密钥管理系统，用于保护敏感的API密钥不被明文存储。

## 架构

### 组件

1. **APIKeyManager** (`app/utils/api_key_manager.py`)
   - 负责API密钥的编码和解码
   - 使用Base64 + XOR加密算法
   - 支持密钥掩码显示

2. **SecureKeyLoader** (`app/core/config.py`)
   - 集成到配置系统中
   - 自动从加密文件加载API密钥
   - 提供透明的API密钥访问

3. **加密存储** (`keys.encoded`)
   - JSON格式存储加密后的API密钥
   - 使用双重Base64 + XOR加密
   - 不包含任何明文信息

## 加密算法

```
原始密钥 → Base64编码 → XOR加密 → Base64编码 → 存储
```

### 详细步骤

1. **第一次Base64编码**: 将原始API密钥转换为Base64
2. **XOR加密**: 使用位置相关的异或操作进行加密
3. **第二次Base64编码**: 将加密结果再次编码为Base64
4. **存储**: 保存到`keys.encoded`文件

## 使用方法

### 编码新的API密钥

```python
from app.utils.api_key_manager import APIKeyManager

api_keys = {
    "OPENAI_API_KEY": "your_openai_key",
    "WEATHER_API_KEY": "your_weather_key", 
    "SERPAPI_KEY": "your_serpapi_key"
}

manager = APIKeyManager()
manager.encode_keys(api_keys)
```

### 在应用中使用

```python
from app.core.config import settings

# 配置系统会自动解密并提供API密钥
openai_key = settings.OPENAI_API_KEY
weather_key = settings.WEATHER_API_KEY
serpapi_key = settings.SERPAPI_KEY
```

## 安全特性

1. **无明文存储**: API密钥不会以明文形式存储在任何配置文件中
2. **加密保护**: 使用多层加密算法保护敏感信息
3. **动态解密**: 仅在运行时解密，不会留下明文痕迹
4. **掩码显示**: 支持安全的密钥掩码显示用于调试

## 文件结构

```
TravelHelper/
├── keys.encoded          # 加密的API密钥存储
├── .env                 # 环境配置（不包含API密钥）
├── app/
│   ├── core/
│   │   └── config.py    # 配置管理和SecureKeyLoader
│   └── utils/
│       └── api_key_manager.py  # API密钥管理器
└── reencode_keys.py     # 重新编码工具脚本
```

## 迁移指南

### 从明文密钥迁移

1. 确保所有API密钥在`.env`文件中
2. 运行编码脚本生成加密文件
3. 验证解码功能正常
4. 从`.env`文件中移除明文密钥
5. 重启应用程序验证功能

### 添加新的API密钥

1. 创建包含新密钥的字典
2. 使用`APIKeyManager.encode_keys()`进行编码
3. 在`SecureKeyLoader`中添加新的属性
4. 重启应用程序

## 注意事项

1. **备份**: 在迁移前请备份原始的`.env`文件
2. **权限**: 确保`keys.encoded`文件有适当的访问权限
3. **版本控制**: 不要将`keys.encoded`文件提交到版本控制系统
4. **环境隔离**: 不同环境（开发/测试/生产）应使用不同的加密文件

## 故障排除

### 解码失败

如果遇到解码失败，检查：
1. 加密文件是否存在且格式正确
2. 编码算法是否一致
3. 文件编码是否为UTF-8

### 密钥不匹配

如果解码的密钥与原始不匹配：
1. 重新运行编码脚本
2. 检查原始密钥是否包含特殊字符
3. 验证加密算法的实现

## 维护

定期检查：
- 加密文件的完整性
- API密钥的有效性
- 系统日志中是否有解码错误
- 安全更新和算法优化
