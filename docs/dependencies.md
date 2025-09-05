# 依赖说明文档

## 项目依赖分析

### 前端依赖 (Next.js)

#### 核心框架
- **next**: React 全栈框架，支持 SSR/SSG
- **react**: UI 组件库
- **typescript**: 类型安全的 JavaScript

#### UI 和样式
- **tailwindcss**: 实用优先的 CSS 框架
- **@radix-ui/react-**: 无障碍访问的 UI 基础组件
- **lucide-react**: 现代图标库
- **class-variance-authority**: 样式变体管理
- **clsx** & **tailwind-merge**: 样式类名管理

#### 状态管理和数据请求
- **zustand**: 轻量级状态管理
- **@tanstack/react-query**: 服务端状态管理和缓存
- **axios**: HTTP 客户端

#### 认证
- **next-auth**: Next.js 认证解决方案
- **@auth/pg-adapter**: PostgreSQL 适配器

#### PWA 支持
- **next-pwa**: Progressive Web App 支持
- **workbox-webpack-plugin**: Service Worker 管理

### 后端依赖 (Express.js)

#### 核心框架
- **express**: Node.js Web 框架
- **cors**: 跨域资源共享
- **helmet**: 安全头部设置
- **morgan**: HTTP 请求日志

#### 认证和安全
- **jsonwebtoken**: JWT token 处理
- **bcryptjs**: 密码哈希
- **express-rate-limit**: API 频率限制
- **express-validator**: 输入验证

#### 数据库
- **pg**: PostgreSQL 客户端
- **ioredis**: Redis 客户端
- **drizzle-orm**: 类型安全的 ORM

#### 环境配置
- **dotenv**: 环境变量管理

### MCP 服务器依赖

#### MCP 协议
- **@modelcontextprotocol/sdk**: MCP 协议实现

#### LLM 集成
- **openai**: OpenAI API 客户端
- **@anthropic-ai/sdk**: Claude API 客户端 (可选)

#### 工具和验证
- **zod**: 运行时类型验证
- **axios**: HTTP 客户端

### 外部 API 集成

#### 旅行服务
- **amadeus**: 航班和酒店 API
- **@googlemaps/google-maps-services-js**: Google Maps API

#### 支付
- **stripe**: 支付处理
- **@stripe/stripe-js**: 前端 Stripe 集成

#### 通讯
- **@sendgrid/mail**: 邮件发送
- **twilio**: 短信服务 (可选)

### 开发工具

#### 类型检查和代码质量
- **@types/**: TypeScript 类型定义
- **eslint**: 代码检查
- **prettier**: 代码格式化

#### 构建和部署
- **concurrently**: 并发运行多个命令
- **nodemon**: 开发时自动重启
- **ts-node**: 直接运行 TypeScript

#### 测试 (推荐添加)
- **jest**: 测试框架
- **@testing-library/react**: React 组件测试
- **cypress**: 端到端测试

### 生产环境依赖

#### 监控和日志
- **@sentry/nextjs**: 错误监控
- **winston**: 日志管理
- **pino**: 高性能日志

#### 容器化
- **Docker**: 容器化部署
- **docker-compose**: 多容器编排

## 安装顺序建议

### 1. 首先安装基础依赖
```bash
# 前端基础
cd frontend
pnpm add next react react-dom typescript
pnpm add -D @types/react @types/node

# 后端基础  
cd ../backend
pnpm add express typescript
pnpm add -D @types/express @types/node ts-node nodemon

# MCP 服务器基础
cd ../mcp-server  
pnpm add @modelcontextprotocol/sdk typescript
pnpm add -D @types/node ts-node nodemon
```

### 2. 添加 UI 和样式依赖
```bash
cd ../frontend
pnpm add tailwindcss @tailwindcss/typography
pnpm add @radix-ui/react-slot @radix-ui/react-icons
pnpm add class-variance-authority clsx tailwind-merge
```

### 3. 添加状态管理和数据请求
```bash
pnpm add zustand @tanstack/react-query axios
```

### 4. 添加认证和安全
```bash
# 前端
pnpm add next-auth

# 后端
cd ../backend
pnpm add jsonwebtoken bcryptjs express-rate-limit
pnpm add -D @types/jsonwebtoken @types/bcryptjs
```

### 5. 添加数据库依赖
```bash
pnpm add pg ioredis drizzle-orm
pnpm add -D @types/pg drizzle-kit
```

### 6. 添加外部服务集成
```bash
# 根据需要逐步添加
pnpm add openai @googlemaps/google-maps-services-js
pnpm add stripe @sendgrid/mail
```

## 包管理器选择

推荐使用 **pnpm** 而不是 npm 或 yarn：

### 优势
- 🚀 **更快的安装速度**
- 💾 **节省磁盘空间** (硬链接机制)
- 🔒 **更严格的依赖管理**
- 🛡️ **更好的安全性**

### 安装 pnpm
```bash
npm install -g pnpm
```

### pnpm 常用命令
```bash
pnpm install          # 安装依赖
pnpm add package       # 添加依赖
pnpm remove package    # 删除依赖
pnpm update           # 更新依赖
pnpm run script       # 运行脚本
```

## 依赖版本管理

建议在 `package.json` 中锁定主要依赖的版本：

```json
{
  "dependencies": {
    "next": "^14.0.0",
    "react": "^18.0.0", 
    "openai": "^4.0.0"
  }
}
```

使用 `pnpm-lock.yaml` 锁定所有依赖的确切版本，确保团队开发环境一致。
