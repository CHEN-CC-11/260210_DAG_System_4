````markdown
# 资料收集系统 - 系统架构文档

## 📐 系统架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                        用户浏览器                                │
│                    (Web Interface)                              │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                ┌──────────┴──────────┐
                │                     │
                ▼                     ▼
        ┌──────────────┐      ┌──────────────┐
        │  前端代码    │      │  静态文件    │
        │ (HTML/CSS/JS)│      │  (CSS/JS)    │
        └──────────────┘      └──────────────┘
                │                     │
                └──────────┬──────────┘
                           │
                    HTTP/WebSocket
                           │
                ┌──────────▼──────────┐
                │   Flask后端应用     │
                │  (API Server)      │
                └──────────┬──────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
   ┌────────────┐  ┌─────────────┐  ┌───────────────┐
   │ 数据库层   │  │ 业务逻辑层  │  │ 文件处理层   │
   │(SQLite)   │  │(Models)     │  │(导出/备份)  │
   └────────────┘  └─────────────┘  └───────────────┘
        │                │                  │
   database/         app.py             exporter.py
   data.db         db_handler.py      converter.py
```

## 🏗️ 模块结构

### 前端模块 (frontend/)

```
frontend/
├── index.html          # 主界面结构
├── styles.css          # 样式表
├── script.js           # 主要业务逻辑
└── advanced.js         # 高级功能（可选）

主要功能:
- 仪表板（统计、进度）
- 资料管理（增删改查、导出）
- 系统设置（单位/资料类型管理）
- 实时搜索和筛选
```

### 后端模块 (backend/)

```
backend/
├── app.py                    # Flask应用主文件
├── requirements.txt          # Python依赖
└── 路由定义:
    ├── /api/departments      # 单位管理
    ├── /api/materials        # 资料管理
    ├── /api/submissions      # 提交管理
    ├── /api/export           # 导出功能
    └── /api/statistics       # 统计查询
```

### 数据库模块 (database/)

```
database/
├── data.db                   # SQLite数据库文件
├── db_handler.py             # 数据库操作类
└── exporter.py               # 导出功能

表结构:
- departments     # 单位表
- materials       # 资料类型表
- submissions     # 提交记录表
```

## 💾 数据库设计

### 表：departments（单位表）

```sql
CREATE TABLE departments (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    name              TEXT NOT NULL UNIQUE,
    created_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**字段说明**：

- `id`: 单位ID（主键）
- `name`: 单位名称（唯一）
- `created_at`: 创建时间

**示例数据**：

```
| id | name | created_at |
|----|------|-----------|
| 1 | 财务部 | 2024-01-01 |
| 2 | 人力资源部 | 2024-01-01 |
```

### 表：materials（资料类型表）

```sql
CREATE TABLE materials (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    name              TEXT NOT NULL UNIQUE,
    created_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**字段说明**：

- `id`: 资料ID（主键）
- `name`: 资料类型名称（唯一）
- `created_at`: 创建时间

**示例数据**：

```
| id | name | created_at |
|----|------|-----------|
| 1 | 财务报表 | 2024-01-01 |
| 2 | 人员名单 | 2024-01-01 |
```

### 表：submissions（提交记录表）

```sql
CREATE TABLE submissions (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    dept_id           INTEGER NOT NULL,
    material_id       INTEGER NOT NULL,
    year              INTEGER NOT NULL,
    status            TEXT DEFAULT 'pending',
    notes             TEXT,
    submitted_time    TIMESTAMP,
    updated_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (dept_id) REFERENCES departments(id),
    FOREIGN KEY (material_id) REFERENCES materials(id),
    UNIQUE(dept_id, material_id, year)
);
```

**字段说明**：

- `id`: 记录ID（主键）
- `dept_id`: 单位ID（外键）
- `material_id`: 资料ID（外键）
- `year`: 年份
- `status`: 提交状态（pending/submitted/approved）
- `notes`: 备注信息
- `submitted_time`: 提交时间
- `updated_at`: 最后更新时间

**状态流程**：

```
pending（待提交）
    ↓
submitted（已提交）
    ↓
approved（已批准）
```

**示例数据**：

```
| id | dept_id | material_id | year | status | submitted_time | notes |
|----|---------|-------------|------|--------|---|-------|
| 1 | 1 | 1 | 2024 | pending | NULL | - |
| 2 | 1 | 2 | 2024 | submitted | 2024-01-15 | 已上传 |
```

## 🔄 API 接口详解

### 1. 单位管理接口

#### 获取所有单位

```
GET /api/departments

响应:
{
  "success": true,
  "data": [
    { "id": 1, "name": "财务部", "created_at": "2024-01-01" },
    { "id": 2, "name": "技术部", "created_at": "2024-01-01" }
  ]
}
```

#### 添加单位

```
POST /api/departments

请求:
{
  "name": "市场部"
}

响应:
{
  "success": true,
  "message": "单位添加成功",
  "id": 3
}
```

#### 删除单位

```
DELETE /api/departments/1

响应:
{
  "success": true,
  "message": "单位删除成功"
}
```

### 2. 资料类型接口

类似单位接口，端点为 `/api/materials`

### 3. 提交记录接口

#### 获取提交记录

```
GET /api/submissions?dept_id=1&year=2024

参数:
- dept_id: 单位ID（可选）
- year: 年份（可选）

响应:
{
  "success": true,
  "data": [
    {
      "id": 1,
      "dept_name": "财务部",
      "material_name": "财务报表",
      "year": 2024,
      "status": "pending",
      "submitted_time": null,
      "notes": ""
    }
  ]
}
```

#### 创建提交记录

```
POST /api/submissions

请求:
{
  "dept_id": 1,
  "material_id": 1,
  "year": 2024,
  "status": "pending"
}

响应:
{
  "success": true,
  "message": "资料记录创建成功",
  "id": 1
}
```

#### 更新提交状态

```
PUT /api/submissions/1

请求:
{
  "status": "submitted",
  "notes": "已上传文件"
}

响应:
{
  "success": true,
  "message": "资料状态更新成功"
}
```

### 4. 导出接口

#### 导出数据

```
POST /api/export

请求:
{
  "dept_id": 1,
  "year": 2024,
  "format": "excel"
}

响应:
{
  "success": true,
  "message": "数据导出成功",
  "file_path": "exports/资料收集汇总_20240115_100000.xlsx"
}
```

### 5. 统计接口

#### 获取统计信息

```
GET /api/statistics?year=2024

响应:
{
  "success": true,
  "data": {
    "total": 20,
    "by_status": {
      "pending": 5,
      "submitted": 10,
      "approved": 5
    },
    "by_department": [
      {
        "id": 1,
        "name": "财务部",
        "submitted": 3,
        "total": 4
      }
    ]
  }
}
```

## 🔌 前后端通信流程

### 用户流程示例：添加资料需求

```
用户界面
   │
   ├─ 用户在表单中输入数据
   │  (dept_id, material_id, year)
   │
   ├─ 点击"添加"按钮
   │
   └─→ JavaScript 发送 POST 请求
      /api/submissions
         │
         │
      Flask后端
         │
         ├─ 验证数据
         │
         ├─ 检查重复
         │
         ├─ 插入数据库
         │
         └─→ 返回成功响应
            {
              "success": true,
              "id": 1,
              "message": "资料记录创建成功"
            }
         │
         │
      JavaScript
         │
         ├─ 显示成功提示
         │
         ├─ 刷新数据列表
         │
         └─ 更新UI显示
```

## 📦 依赖管理

### Python依赖 (requirements.txt)

```
Flask==2.3.2              # Web框架
Flask-CORS==4.0.0         # 跨域支持
SQLAlchemy==2.0.19        # ORM（可选）
openpyxl==3.1.2           # Excel操作
pandas==2.0.3             # 数据处理
```

### 前端依赖（CDN）

```
Bootstrap 5              # UI框架
Font Awesome 6           # 图标库
```

## 🚀 部署架构

### 开发环境

```
单机运行:
Flask (5000) → SQLite db
HTTP Server (8000) → 前端文件
```

### 生产环境建议

```
Nginx              (反向代理，端口80/443)
  ↓
Gunicorn/uWSGI     (Flask应用服务器)
  ↓
Flask应用          (业务逻辑)
  ↓
MySQL/PostgreSQL   (数据库，替代SQLite)
  ↓
文件存储           (导出文件，可用S3/OSS)
```

## 📊 性能指标

### 支持的规模

| 项目     | 估算容量 |
| -------- | -------- |
| 单位数   | 1000+    |
| 资料类型 | 100+     |
| 年份数   | 100+     |
| 总记录数 | 1000000+ |
| 并发用户 | 50+      |

### 优化建议

1. **数据库优化**：
   - 为常用字段添加索引
   - 定期清理历史数据

2. **缓存优化**：
   - 缓存统计信息
   - 缓存单位和资料列表

3. **查询优化**：
   - 使用筛选条件减少数据量
   - 分页加载大数据集

4. **文件优化**：
   - 定期清理导出文件
   - 压缩大型Excel文件

## 🔒 安全考虑

### 当前版本

- ✅ 基础的数据隔离
- ✅ SQL注入防护（使用参数化查询）
- ✅ CORS配置

### 推荐增强

- [ ] 用户认证 (JWT/Session)
- [ ] 权限控制 (RBAC)
- [ ] 加密存储敏感数据
- [ ] HTTPS传输
- [ ] 操作日志审计
- [ ] 数据备份和恢复

## 📝 扩展点

### 可扩展的功能

1. **用户管理**：
   - 用户注册/登录
   - 角色和权限管理
   - 操作审计日志

2. **工作流**：
   - 多级审批流程
   - 提醒通知系统
   - 模板管理

3. **报表**：
   - 自定义报表
   - 数据可视化
   - 趋势分析

4. **集成**：
   - 与HR系统集成
   - 与OA系统集成
   - 与企业邮箱集成

5. **移动适配**：
   - 响应式设计
   - 移动App版本
   - 离线功能

## 📚 技术文档结构

```
项目根目录/
├── README.md           # 项目说明
├── GUIDE.md            # 用户使用指南
├── ARCHITECTURE.md     # 本文件（系统架构）
├── API_DOCS.md         # API详细文档
├── DEPLOYMENT.md       # 部署指南
└── TROUBLESHOOTING.md  # 故障排除
```

---

**版本**: 1.0  
**最后更新**: 2024年  
**维护者**: 系统管理员
````
