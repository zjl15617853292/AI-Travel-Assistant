# 智能旅行规划助手 (TravelHelper)

基于元上下文处理（Meta-context Processing, MCP）结合大语言模型(LLM)和函数调用的智能旅行规划Web应用。

## 🌟 项目特色

- **🤖 AI智能规划**: 基于GPT-4的个性化旅行规划
- **🔄 元上下文处理**: 智能记忆用户偏好和历史
- **🌦️ 实时数据集成**: 天气、地图、航班、酒店信息
- **⚡ 函数调用**: LLM主动获取实时外部数据
- **📱 现代化界面**: 响应式Web应用

## 📸 项目界面预览

### 主用户界面
![主界面](images/MainUI.png)

*智能旅行规划助手的主界面，提供简洁易用的对话式旅行规划体验*

### API文档界面
![API文档](images/Swagger.png)

*完整的RESTful API文档，支持在线测试和调试*



## � 项目结构

```
TravelHelper/
├── app/                    # 核心应用代码
├── frontend/              # Web前端界面  
├── docs/                  # 项目文档
├── tests/                 # 测试文件
├── scripts/              # 工具脚本
├── images/               # 项目截图和图片资源
├── main.py               # 应用入口
└── README.md             # 项目说明
```

详细结构请查看：[项目结构文档](docs/PROJECT_STRUCTURE.md)

## �🚀 快速开始

### 1. 环境要求
- Python 3.9+
- 虚拟环境 (已配置)
- API密钥 (已安全配置)

### 2. 启动应用
```bash
# 使用智能启动脚本
python start.py

# 或直接启动
python main.py
```

### 3. 访问应用
- **主页**: http://localhost:8000
- **API文档**: http://localhost:8000/docs  
- **健康检查**: http://localhost:8000/health

## 🔧 配置说明

### 必需配置
在 `.env` 文件中配置OpenAI API密钥：
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 可选配置 (增强功能)
```env
WEATHER_API_KEY=your_openweathermap_api_key_here
GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here
```

## 📋 主要功能

### 🎯 智能旅行规划
- 基于自然语言的旅行需求理解
- 个性化行程推荐
- 预算估算和建议
- 实时信息集成

### 🔍 快速搜索
- **天气查询**: 实时天气信息
- **酒店搜索**: 酒店推荐和价格
- **景点推荐**: 热门景点和活动

### 👤 个性化服务
- 用户偏好记忆
- 旅行历史管理
- 连续对话上下文

## 🏗️ 技术架构

### 核心模块
```
app/
├── api/                 # API路由层
├── core/               # 核心配置和数据库
├── models/             # 数据模型
├── services/           # 业务逻辑层
│   ├── mcp/           # 元上下文处理
│   ├── llm/           # LLM集成服务
│   └── external/      # 外部API服务
└── frontend/          # 前端界面
```

### 技术栈
- **后端**: Python 3.10, FastAPI, SQLAlchemy
- **AI/LLM**: OpenAI GPT-4, LangChain
- **数据库**: SQLite (可扩展PostgreSQL)
- **前端**: HTML5, CSS3, JavaScript
- **部署**: Docker, Uvicorn

## 📖 API 文档

### 主要端点
- `POST /api/v1/plan` - 创建智能旅行计划
- `POST /api/v1/quick-search` - 快速信息搜索
- `GET/POST /api/v1/preferences` - 用户偏好管理
- `GET /api/v1/plans/{user_id}` - 获取用户计划

详细API文档请访问: http://localhost:8000/docs

## 🎮 使用示例

### 创建旅行计划
```javascript
// 请求示例
POST /api/v1/plan
{
  "user_id": "user123",
  "query": "我想去日本旅游5天，预算1万元，喜欢美食和文化",
  "destination": "日本"
}
```

### 快速天气查询
```javascript
// 天气查询
POST /api/v1/quick-search
{
  "query": "北京天气",
  "location": "北京",
  "search_type": "weather"
}
```

## 🔄 开发状态

✅ **已完成**
- 完整的后端API服务
- 智能LLM集成和函数调用
- 元上下文处理系统
- 响应式前端界面
- 数据库模型和管理
- 外部API集成框架

⏳ **开发中**
- 真实航班/酒店API集成
- 用户认证系统
- 支付处理
- 移动端优化

🎯 **规划中**  
- 多语言支持
- 社交功能
- 高级数据分析
- AI聊天机器人

详细进度请查看: [PROJECT_STATUS.md](./PROJECT_STATUS.md)

## 🛠️ 开发指南

### 项目结构
- `main.py` - 应用入口
- `start.py` - 智能启动脚本
- `config.py` - 全局配置
- `requirements.txt` - Python依赖

### 开发命令
```bash
# 检查环境和启动
python start.py

# 直接启动开发服务器
python main.py

# 安装新依赖
pip install package_name
pip freeze > requirements.txt
```

### 测试
```bash
# 运行测试
pytest

# 代码格式化
black .

# 代码检查
flake8
```

## 🚀 部署

### Docker部署
```bash
# 构建镜像
docker build -t travel-helper .

# 运行容器
docker run -p 8000:8000 travel-helper
```

### 云端部署
支持部署到:
- AWS (EC2, Lambda)
- Azure (App Service)
- Google Cloud Platform
- Heroku

## 🤝 贡献

欢迎提交Issue和Pull Request来改进项目！

### 贡献指南
1. Fork项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 📞 支持

- 📧 Email: z15617853292@163.com
- 📱 GitHub Issues: [提交问题](https://github.com/zjl15617853292/AI-Travel-Assistant/issues)
- 📖 文档: [项目文档](./docs/)

## 🎉 致谢

感谢以下技术和服务的支持：
- OpenAI GPT-4
- FastAPI框架
- LangChain
- OpenWeatherMap API
- Google Maps API

---

**🌟 让AI让旅行规划更智能、更简单！**
