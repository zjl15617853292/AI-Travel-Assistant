# 📁 TravelHelper 项目结构

```
TravelHelper/
├── 📁 app/                     # 应用核心代码
│   ├── 📁 api/                 # API路由
│   ├── 📁 core/                # 核心配置
│   ├── 📁 services/            # 业务服务
│   │   ├── 📁 llm/            # AI服务
│   │   ├── 📁 mcp/            # MCP架构
│   │   └── 📁 external/       # 外部API服务
│   └── 📁 utils/              # 工具模块
│
├── 📁 frontend/               # 前端文件
│   ├── web.html              # 主页面
│   ├── styles.css            # 样式文件
│   └── script.js             # 前端逻辑
│
├── 📁 docs/                  # 项目文档
│   ├── API_KEY_SECURITY.md          # API密钥安全说明
│   ├── CONVERSATION_MEMORY_UPGRADE.md # 对话记忆功能文档
│   ├── PROJECT_COMPLETION_REPORT.md  # 项目完成报告
│   ├── PROJECT_STATUS.md            # 项目状态
│   └── SECURITY_STATUS_REPORT.md    # 安全状态报告
│
├── 📁 tests/                 # 测试文件
│   ├── test_*_integration.py # 集成测试
│   ├── test_*_apis.py        # API测试
│   ├── test_*_services.py    # 服务测试
│   └── test_*_memory.py      # 记忆功能测试
│
├── 📁 scripts/              # 工具脚本
│   ├── debug_*.py           # 调试脚本
│   ├── simple_*.py          # 简单测试脚本
│   ├── reencode_keys.py     # 密钥重编码工具
│   └── verify_security.py   # 安全验证脚本
│
├── 📁 images/               # 项目截图和图片资源
│   ├── MainUI.png           # 主界面截图
│   └── Swagger.png          # API文档截图
│
├── 📁 venv/                 # Python虚拟环境
├── 📁 __pycache__/          # Python缓存文件
├── 📁 .git/                 # Git版本控制
│
├── 📄 main.py               # 应用入口文件
├── 📄 config.py             # 配置文件
├── 📄 README.md             # 项目说明
├── 📄 requirements.txt      # 依赖包列表
├── 📄 .env                  # 环境变量配置
├── 📄 .env.example          # 环境变量示例
├── 📄 .gitignore           # Git忽略文件
├── 📄 keys.encoded         # 加密API密钥存储
└── 📄 travel_helper.db     # SQLite数据库
```

## 📋 目录说明

### 🔧 **核心文件**
- `main.py` - FastAPI应用启动入口
- `config.py` - 应用配置管理
- `requirements.txt` - Python依赖包
- `README.md` - 项目文档

### 🏗️ **应用架构**
- `app/` - 核心业务代码
  - `api/` - RESTful API接口
  - `core/` - 配置和核心功能
  - `services/` - 业务逻辑服务
  - `utils/` - 工具和帮助函数

### 🌐 **前端界面**
- `frontend/` - Web用户界面
  - 包含HTML、CSS、JavaScript文件

### 📚 **文档管理**
- `docs/` - 所有项目相关文档
  - 安全文档、功能说明、项目报告等

### 🧪 **测试套件**
- `tests/` - 完整的测试文件集合
  - 单元测试、集成测试、API测试

### 🔧 **开发工具**
- `scripts/` - 开发和维护脚本
  - 调试工具、简单测试、安全工具

### 🔐 **安全文件**
- `keys.encoded` - 加密的API密钥存储
- `.env` - 环境变量配置

### 💾 **数据存储**
- `travel_helper.db` - SQLite数据库文件

## 🎯 **整理后的优势**

### ✅ **结构清晰**
- 核心代码与测试代码分离
- 文档集中管理，便于查阅
- 工具脚本单独存放

### ✅ **维护性好**
- 易于定位特定类型的文件
- 新功能开发时结构明确
- 便于新团队成员理解项目

### ✅ **开发效率**
- 根目录简洁，核心文件突出
- 测试文件集中，便于批量运行
- 工具脚本易于查找和使用

## 🚀 **后续建议**

1. **为tests目录添加pytest配置**
2. **在scripts目录添加README说明各脚本用途**
3. **考虑添加Makefile或脚本自动化常用操作**
4. **定期清理不需要的测试文件**
