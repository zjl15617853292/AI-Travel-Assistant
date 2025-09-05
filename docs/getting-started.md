# 🚀 TravelHelper 快速开始指南

## 前置准备

### 1. 开发环境安装

```powershell
# 安装 Node.js (建议 v18+)
# 从 https://nodejs.org 下载并安装

# 验证安装
node --version
npm --version

# 安装 pnpm (推荐的包管理器)
npm install -g pnpm

# 安装 PostgreSQL
# 从 https://www.postgresql.org/download/windows/ 下载并安装

# 安装 Redis (可选，用于缓存)
# 使用 WSL 或 Docker 安装
```

### 2. 必需的API密钥

在开始开发前，您需要申请以下服务的API密钥：

```bash
# .env.local 文件配置示例
OPENAI_API_KEY=your_openai_api_key
GOOGLE_MAPS_API_KEY=your_google_maps_key
AMADEUS_API_KEY=your_amadeus_flight_api_key
BOOKING_API_KEY=your_booking_hotel_api_key
STRIPE_SECRET_KEY=your_stripe_payment_key
DATABASE_URL=postgresql://username:password@localhost:5432/travelhelper
REDIS_URL=redis://localhost:6379
NEXTAUTH_SECRET=your_nextauth_secret
NEXTAUTH_URL=http://localhost:3000
```

## 步骤 1: 项目初始化

### 创建 Next.js 应用

```powershell
# 在当前目录创建前端应用
npx create-next-app@latest frontend --typescript --tailwind --eslint --app --src-dir --import-alias "@/*"

# 进入前端目录
cd frontend

# 安装额外依赖
pnpm add @radix-ui/react-icons @radix-ui/react-slot class-variance-authority clsx tailwind-merge lucide-react
pnpm add zustand @tanstack/react-query axios
pnpm add next-auth
pnpm add -D @types/node
```

### 设置 UI 组件库

```powershell
# 安装 shadcn/ui
npx shadcn-ui@latest init

# 添加基础组件
npx shadcn-ui@latest add button
npx shadcn-ui@latest add card
npx shadcn-ui@latest add input
npx shadcn-ui@latest add textarea
npx shadcn-ui@latest add dialog
npx shadcn-ui@latest add toast
npx shadcn-ui@latest add dropdown-menu
npx shadcn-ui@latest add avatar
```

## 步骤 2: 后端服务搭建

### 创建 Express.js 后端

```powershell
# 返回项目根目录
cd ..

# 创建后端目录
mkdir backend
cd backend

# 初始化 Node.js 项目
npm init -y

# 安装依赖
pnpm add express cors helmet morgan dotenv
pnpm add jsonwebtoken bcryptjs
pnpm add pg redis ioredis
pnpm add express-rate-limit express-validator
pnpm add -D @types/express @types/node @types/jsonwebtoken @types/bcryptjs
pnpm add -D nodemon typescript ts-node
pnpm add -D @types/cors @types/morgan
```

### 创建 MCP 服务器

```powershell
# 返回项目根目录
cd ..

# 创建 MCP 服务器目录
mkdir mcp-server
cd mcp-server

# 初始化项目
npm init -y

# 安装依赖
pnpm add @modelcontextprotocol/sdk
pnpm add openai axios zod
pnpm add -D typescript @types/node nodemon ts-node
```

## 步骤 3: 数据库设置

### PostgreSQL 数据库初始化

```powershell
# 创建数据库 (在 PostgreSQL 命令行中执行)
createdb travelhelper

# 或者使用 psql
psql -U postgres
CREATE DATABASE travelhelper;
\q
```

### 创建数据库迁移文件

在项目根目录创建 `database` 文件夹：

```powershell
mkdir database
cd database
```

## 步骤 4: 配置文件设置

### 环境配置

在项目根目录创建环境配置文件：

```powershell
# 项目根目录
copy .env.example .env.local
```

### TypeScript 配置

为每个子项目创建 `tsconfig.json`：

```powershell
# 前端 TypeScript 配置 (已由 create-next-app 创建)

# 后端 TypeScript 配置
cd backend
# 创建 tsconfig.json 文件

# MCP 服务器 TypeScript 配置  
cd ../mcp-server
# 创建 tsconfig.json 文件
```

## 步骤 5: 开发脚本配置

在项目根目录的 `package.json` 中添加开发脚本：

```json
{
  "name": "travelhelper",
  "scripts": {
    "dev": "concurrently \"npm run dev:frontend\" \"npm run dev:backend\" \"npm run dev:mcp\"",
    "dev:frontend": "cd frontend && npm run dev",
    "dev:backend": "cd backend && npm run dev", 
    "dev:mcp": "cd mcp-server && npm run dev",
    "install:all": "npm install && cd frontend && npm install && cd ../backend && npm install && cd ../mcp-server && npm install"
  },
  "devDependencies": {
    "concurrently": "^8.2.2"
  }
}
```

## 步骤 6: Git 版本控制

```powershell
# 初始化 Git 仓库
git init

# 创建 .gitignore 文件
# 添加 node_modules, .env.local, dist, build 等
```

## 步骤 7: 启动开发环境

```powershell
# 安装所有依赖
npm run install:all

# 启动开发服务器
npm run dev
```

## 🎯 接下来的开发重点

### 第一周目标
1. ✅ **环境搭建完成**
2. 🎯 **实现基础认证系统**
3. 🎯 **创建基础UI界面**
4. 🎯 **MCP服务器基础框架**

### 第二周目标
1. 🎯 **LLM集成和聊天功能**
2. 🎯 **第一个旅行工具实现 (目的地推荐)**
3. 🎯 **数据库集成**

### 第三周目标
1. 🎯 **航班搜索功能**
2. 🎯 **酒店搜索功能**
3. 🎯 **基础行程规划**

## 📚 学习资源

- [Next.js 官方文档](https://nextjs.org/docs)
- [MCP 协议规范](https://modelcontextprotocol.io/)
- [shadcn/ui 组件库](https://ui.shadcn.com/)
- [Tailwind CSS](https://tailwindcss.com/)
- [PostgreSQL 文档](https://www.postgresql.org/docs/)

## 🆘 常见问题

### 端口冲突
如果遇到端口占用问题，可以修改各服务的端口：
- 前端: 3000 (Next.js 默认)
- 后端: 5000 (Express.js)
- MCP服务器: 8000

### 数据库连接问题
确保 PostgreSQL 服务正在运行，并且连接字符串正确。

### API密钥问题
开发初期可以先使用模拟数据，后续再集成真实的API服务。

---

准备好了吗？让我们开始构建您的智能旅行助手吧！🚀
