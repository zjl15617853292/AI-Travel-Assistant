# TravelHelper 系统架构设计

## 整体架构图

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   前端 (Next.js) │    │  后端 API服务    │    │   MCP服务器     │
│                │    │  (Express.js)   │    │  (TypeScript)   │
│  - 用户界面     │◄──►│                │◄──►│                │
│  - 状态管理     │    │  - 路由管理     │    │  - 工具调用     │
│  - PWA支持     │    │  - 认证授权     │    │  - LLM集成     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   用户设备      │    │   数据库层      │    │   外部API集成   │
│                │    │                │    │                │
│  - 浏览器       │    │  - PostgreSQL   │    │  - 航班API     │
│  - 移动端       │    │  - Redis缓存   │    │  - 酒店API     │
│  - PWA应用     │    │  - 会话存储     │    │  - 地图API     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## MCP (Meta-Context Processing) 设计

### 核心组件

1. **工具注册器 (Tool Registry)**
   - 管理所有可用的旅行相关工具
   - 动态加载和卸载工具
   - 工具版本控制

2. **上下文管理器 (Context Manager)**
   - 维护用户会话状态
   - 管理对话历史
   - 保存旅行偏好和设置

3. **函数调用处理器 (Function Call Handler)**
   - 解析LLM的函数调用请求
   - 执行相应的工具函数
   - 处理异步操作和错误

4. **结果聚合器 (Result Aggregator)**
   - 整合多个API的响应数据
   - 数据格式化和清洗
   - 缓存优化

### 工具定义示例

```typescript
interface TravelTool {
  name: string;
  description: string;
  parameters: JSONSchema;
  execute: (params: any, context: UserContext) => Promise<any>;
}

// 航班搜索工具
const flightSearchTool: TravelTool = {
  name: "search_flights",
  description: "搜索航班信息",
  parameters: {
    type: "object",
    properties: {
      origin: { type: "string", description: "出发地" },
      destination: { type: "string", description: "目的地" },
      departDate: { type: "string", description: "出发日期" },
      returnDate: { type: "string", description: "返程日期(可选)" },
      passengers: { type: "number", description: "乘客数量" }
    },
    required: ["origin", "destination", "departDate", "passengers"]
  },
  execute: async (params, context) => {
    // 调用航班API的具体实现
  }
};
```

## 数据库设计

### 核心表结构

```sql
-- 用户表
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    preferences JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- 旅行计划表
CREATE TABLE travel_plans (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    title VARCHAR(255) NOT NULL,
    destination VARCHAR(255) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    budget DECIMAL(10,2),
    status VARCHAR(50) DEFAULT 'planning',
    itinerary JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- 预订记录表
CREATE TABLE bookings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    travel_plan_id UUID REFERENCES travel_plans(id),
    type VARCHAR(50) NOT NULL, -- 'flight', 'hotel', 'activity'
    provider VARCHAR(100) NOT NULL,
    booking_reference VARCHAR(255),
    details JSONB NOT NULL,
    price DECIMAL(10,2),
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- 会话记录表
CREATE TABLE chat_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    travel_plan_id UUID REFERENCES travel_plans(id),
    messages JSONB NOT NULL,
    context JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

## API设计

### RESTful API端点

```
POST   /api/auth/login          # 用户登录
POST   /api/auth/register       # 用户注册
GET    /api/user/profile        # 获取用户信息
PUT    /api/user/profile        # 更新用户信息

GET    /api/travel-plans        # 获取旅行计划列表
POST   /api/travel-plans        # 创建旅行计划
GET    /api/travel-plans/:id    # 获取特定旅行计划
PUT    /api/travel-plans/:id    # 更新旅行计划
DELETE /api/travel-plans/:id    # 删除旅行计划

POST   /api/chat               # 发送聊天消息
GET    /api/chat/sessions      # 获取聊天会话
GET    /api/chat/sessions/:id  # 获取特定会话历史

POST   /api/bookings           # 创建预订
GET    /api/bookings           # 获取预订列表
PUT    /api/bookings/:id       # 更新预订状态
DELETE /api/bookings/:id       # 取消预订
```

### MCP Server协议

```
POST   /mcp/tools/list         # 获取可用工具列表
POST   /mcp/tools/call         # 执行工具调用
POST   /mcp/context/update     # 更新上下文
GET    /mcp/context/current    # 获取当前上下文
```

## 安全考虑

1. **认证和授权**
   - JWT token认证
   - OAuth 2.0集成
   - 角色基础的访问控制

2. **数据保护**
   - API密钥安全存储
   - 用户数据加密
   - HTTPS传输加密

3. **输入验证**
   - 参数校验和清理
   - SQL注入防护
   - XSS攻击防护

4. **速率限制**
   - API调用频率限制
   - 用户级别的配额管理
   - DDoS攻击防护

## 性能优化

1. **缓存策略**
   - Redis缓存热点数据
   - 浏览器缓存静态资源
   - CDN加速全球访问

2. **数据库优化**
   - 索引优化
   - 查询性能调优
   - 连接池管理

3. **前端优化**
   - 代码分割和懒加载
   - 图片优化和压缩
   - Service Worker缓存

## 监控和日志

1. **应用监控**
   - 性能指标监控
   - 错误率统计
   - 用户行为分析

2. **日志管理**
   - 结构化日志记录
   - 日志聚合和搜索
   - 告警机制

3. **健康检查**
   - API健康状态监控
   - 数据库连接监控
   - 外部服务可用性检查
