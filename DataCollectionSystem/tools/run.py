"""
资料收集系统启动脚本 (备用)
"""
import os
import sys
from pathlib import Path

# 设置项目根目录
project_root = Path(__file__).parent.parent

# 添加backend目录到Python路径
sys.path.insert(0, str(project_root / 'backend'))
sys.path.insert(0, str(project_root))

# 创建必要的目录
(project_root / 'exports').mkdir(exist_ok=True)
(project_root / 'database').mkdir(exist_ok=True)

# 启动Flask应用
if __name__ == '__main__':
    # 设置环境变量，确保数据库路径正确
    os.environ['DB_PATH'] = str(project_root / 'database' / 'data.db')
    os.chdir(str(project_root / 'backend'))
    from app import app
    print("\n")
    print("="*60)
    print("资料收集系统已启动")
    print("="*60)
    print("\n前端访问地址: http://localhost:8000")
    print("API服务地址: http://localhost:5000")
    print("\n按 Ctrl+C 停止服务")
    print("="*60)
    print("\n")
    
    app.run(debug=True, host='127.0.0.1', port=5000)
