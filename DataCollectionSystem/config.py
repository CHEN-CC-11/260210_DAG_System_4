"""
资料收集系统配置文件
配置系统的各种参数
"""

# ==================== 应用配置 ====================

# Flask应用配置
FLASK_ENV = 'development'  # development 或 production
DEBUG = True  # 开发模式启用DEBUG
SECRET_KEY = 'your-secret-key-here'  # 改为复杂的随机字符串

# ==================== 服务器配置 ====================

# 后端服务器配置
API_HOST = '0.0.0.0'  # 监听地址，0.0.0.0 允许远程访问
API_PORT = 5000  # API端口
CORS_ORIGINS = ['http://localhost:8000', 'http://localhost:3000']  # 允许的跨域来源

# ==================== 数据库配置 ====================

# SQLite数据库
DATABASE_PATH = 'database/data.db'
DATABASE_ECHO = False  # 是否打印SQL语句

# ==================== 文件配置 ====================

# 文件上传配置
UPLOAD_FOLDER = 'uploads'  # 上传文件存放目录
EXPORT_FOLDER = 'exports'  # 导出文件存放目录
MAX_UPLOAD_SIZE = 10 * 1024 * 1024  # 最大上传文件大小（10MB）
ALLOWED_EXTENSIONS = {'xlsx', 'csv', 'xls'}  # 允许的文件类型

# ==================== 功能配置 ====================

# 功能开关
FEATURES = {
    'export_excel': True,  # 导出Excel功能
    'export_csv': True,  # 导出CSV功能
    'batch_import': False,  # 批量导入功能（可选）
    'data_backup': False,  # 数据备份功能（可选）
    'user_auth': False,  # 用户认证（可选）
    'real_time_notification': False,  # 实时通知（可选）
}

# ==================== 数据验证 ====================

# 数据验证规则
VALIDATION = {
    'department_name_max_length': 100,
    'material_name_max_length': 100,
    'notes_max_length': 500,
    'year_min': 2000,
    'year_max': 2100,
}

# ==================== 日志配置 ====================

LOG_LEVEL = 'INFO'  # DEBUG, INFO, WARNING, ERROR
LOG_FILE = 'logs/system.log'
LOG_FORMAT = '[%(asctime)s] %(levelname)s - %(message)s'

# ==================== 性能配置 ====================

# 缓存配置
CACHE_ENABLED = False
CACHE_TIMEOUT = 300  # 缓存过期时间（秒）

# 分页配置
PAGE_SIZE = 20  # 每页显示记录数

# ==================== 导出配置 ====================

# Excel导出配置
EXCEL_CONFIG = {
    'sheet_name': '资料统计',
    'columns': ['年份', '单位', '资料类型', '状态', '提交时间', '备注'],
    'column_width': [10, 15, 15, 10, 15, 20],
    'header_bg_color': 'CCCCCC',
}

# CSV导出配置
CSV_CONFIG = {
    'encoding': 'utf-8-sig',  # 支持中文
    'delimiter': ',',
}

# ==================== 邮件配置（可选）====================

# 邮件通知配置
EMAIL_CONFIG = {
    'enabled': False,
    'smtp_server': 'smtp.qq.com',
    'smtp_port': 587,
    'sender_email': 'your-email@qq.com',
    'sender_password': 'your-password',
    'use_tls': True,
}

# ==================== 时区配置 ====================

TIMEZONE = 'Asia/Shanghai'  # 时区设置
DATE_FORMAT = '%Y-%m-%d'
DATETIME_FORMAT = '%Y-%m-%d %H:%M:%S'

# ==================== 状态定义 ====================

# 资料提交状态定义
SUBMISSION_STATUSES = {
    'pending': {
        'name': '待提交',
        'color': '#ffc107',  # 黄色
        'icon': 'fas fa-hourglass-start',
    },
    'submitted': {
        'name': '已提交',
        'color': '#198754',  # 绿色
        'icon': 'fas fa-check-circle',
    },
    'approved': {
        'name': '已批准',
        'color': '#0d6efd',  # 蓝色
        'icon': 'fas fa-check-double',
    },
}

# ==================== UI配置 ====================

# 用户界面配置
UI_CONFIG = {
    'app_name': '资料收集系统',
    'theme': 'light',  # light 或 dark
    'language': 'zh-CN',  # zh-CN 或 en-US
    'items_per_page': 20,
    'show_footer': True,
}

# ==================== 高级配置 ====================

# API速率限制
RATE_LIMIT = {
    'enabled': False,
    'requests_per_minute': 60,
}

# 备份配置
BACKUP_CONFIG = {
    'enabled': False,
    'backup_folder': 'backups',
    'retention_days': 30,  # 保留30天的备份
}

# ==================== 开发环境特定配置 ====================

if FLASK_ENV == 'development':
    # 开发环境配置
    DEBUG = True
    CORS_ORIGINS = ['*']  # 允许所有来源（仅用于开发）
    DATABASE_ECHO = True  # 打印SQL语句便于调试
    LOG_LEVEL = 'DEBUG'
else:
    # 生产环境配置
    DEBUG = False
    DATABASE_ECHO = False
    LOG_LEVEL = 'WARNING'
