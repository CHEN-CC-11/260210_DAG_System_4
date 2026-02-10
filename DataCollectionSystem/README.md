# 资料收集系统 - 使用指南

## 项目结构

```
DataCollectionSystem/
├── backend/                  # 后端Flask应用
│   ├── app.py               # 主应用文件
│   └── requirements.txt      # Python依赖
├── frontend/                # 前端Web界面
│   ├── index.html          # 主页面
│   ├── styles.css          # 样式文件
│   └── script.js           # JavaScript逻辑
├── database/               # 数据库相关
│   ├── db_handler.py       # 数据库操作模块
│   ├── exporter.py         # 导出功能模块
│   └── data.db             # SQLite数据库（自动创建）
├── exports/                # 导出文件目录
├── run.py                  # 启动脚本
└── README.md               # 本文件
```

## 系统功能

### 1. 仪表板

- 查看统计信息（总提交数、已提交数、待提交数）
- 查看各单位提交进度
- 可视化进度条展示

### 2. 资料管理

- 添加资料需求（单位 + 资料类型 + 年份）
- 查看和筛选资料提交情况
- 修改资料状态（待提交/已提交/已批准）
- 添加备注和记录提交时间
- 删除资料记录

### 3. 数据导出

- 导出为Excel格式
- 支持按单位和年份筛选导出
- 自动格式化和美化导出表格

### 4. 系统设置

- 单位管理（增删单位）
- 资料类型管理（增删资料类型）

## 安装说明

### 1. 安装Python依赖

```bash
cd DataCollectionSystem\backend
pip install -r requirements.txt
```

### 2. 启动系统

```bash
cd DataCollectionSystem
python run.py
```

这将启动Flask后端服务（端口5000）

### 3. 打开前端

- 方式一：使用Python内置HTTP服务器

  ```bash
  cd DataCollectionSystem\frontend
  python -m http.server 8000
  ```

  然后访问 http://localhost:8000

- 方式二：直接在浏览器中打开
  ```
  file:///{项目路径}/DataCollectionSystem/frontend/index.html
  ```

## 使用流程

### 初始化系统

1. 进入"设置"标签页
2. 在"单位管理"中添加需要的单位（如：某某集团、某某部门等）
3. 在"资料类型管理"中添加需要收集的资料类型（如：财务报表、人员名单等）

### 添加资料需求

1. 进入"资料管理"标签页
2. 在"添加资料需求"表单中选择：
   - 单位
   - 资料类型
   - 年份
3. 点击"添加"按钮

### 管理提交状态

1. 在"资料提交情况"列表中找到要修改的记录
2. 点击"编辑"按钮
3. 修改状态：
   - 待提交：资料还未提交
   - 已提交：资料已提交，但未审核
   - 已批准：资料已审核通过
4. 可添加备注说明
5. 点击"保存"

### 导出数据

1. 在"资料管理"标签页
2. 可选择按单位和年份筛选
3. 点击"导出"按钮
4. 系统会自动下载Excel文件

## 数据库说明

系统使用SQLite数据库，存储位置：`DataCollectionSystem/database/data.db`

### 表结构

#### departments（单位表）

- id: 单位ID
- name: 单位名称
- created_at: 创建时间

#### materials（资料类型表）

- id: 资料ID
- name: 资料名称
- created_at: 创建时间

#### submissions（提交记录表）

- id: 记录ID
- dept_id: 单位ID（外键）
- material_id: 资料ID（外键）
- year: 年份
- status: 提交状态（pending/submitted/approved）
- notes: 备注
- submitted_time: 提交时间
- updated_at: 更新时间

## API接口文档

### 单位相关

- GET `/api/departments` - 获取所有单位
- POST `/api/departments` - 添加单位
- DELETE `/api/departments/<id>` - 删除单位

### 资料类型相关

- GET `/api/materials` - 获取所有资料类型
- POST `/api/materials` - 添加资料类型
- DELETE `/api/materials/<id>` - 删除资料类型

### 提交记录相关

- GET `/api/submissions` - 获取提交记录（支持dept_id和year筛选）
- POST `/api/submissions` - 创建提交记录
- PUT `/api/submissions/<id>` - 更新提交状态
- DELETE `/api/submissions/<id>` - 删除提交记录

### 统计相关

- GET `/api/statistics` - 获取统计数据

### 导出相关

- POST `/api/export` - 导出数据
- GET `/api/download/<filename>` - 下载文件

## 常见问题

### Q: 如何修改系统监听的端口？

A: 在 `backend/app.py` 最后修改 `port=5000` 为其他端口号

### Q: 如何在不同机器间共享数据？

A: 修改 `database/db_handler.py` 中的 `db_path`，指向网络共享目录

### Q: 导出的文件在哪里？

A: 在 `DataCollectionSystem/exports/` 目录下

### Q: 如何备份数据？

A: 直接复制 `database/data.db` 文件即可

## 技术栈

- 后端：Flask（Python Web框架）
- 数据库：SQLite（轻量级数据库）
- 前端：HTML5 + CSS3 + JavaScript + Bootstrap 5
- 导出：pandas + openpyxl

## 许可证

MIT License

## 联系方式

如有问题或建议，请联系系统管理员
