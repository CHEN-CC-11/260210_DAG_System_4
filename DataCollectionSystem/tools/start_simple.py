#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
资料收集系统 - 简化启动脚本
不改变工作目录，直接从项目根目录启动
"""
import sys
import os
from pathlib import Path

# 获取项目根目录
project_root = Path(__file__).parent.parent.absolute()

# 添加路径
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / 'backend'))
sys.path.insert(0, str(project_root / 'database'))

# 创建必要的目录
(project_root / 'exports').mkdir(exist_ok=True)
(project_root / 'database').mkdir(exist_ok=True)

# 设置数据库路径（绝对路径）
os.environ['DB_PATH'] = str(project_root / 'database' / 'data.db')

# 重要：不改变工作目录，保持在项目根目录
print("\n" + "="*60)
print("资料收集系统 - 启动")
print("="*60)
print(f"项目目录: {project_root}")
print(f"数据库路径: {os.environ.get('DB_PATH')}")
print(f"工作目录: {os.getcwd()}")
print("="*60 + "\n")

if __name__ == '__main__':
    try:
        from backend.app import app
        
        print("\n✓ 资料收集系统已启动")
        print("="*60)
        print("前端访问地址: http://localhost:8000")
        print("API服务地址: http://localhost:5000")
        print("\n启动步骤:")
        print("  1. 后端已启动在: http://localhost:5000")
        print("  2. 在新的终端中运行:")
        print("     cd " + str(project_root / 'frontend'))
        print("     python -m http.server 8000")
        print("  3. 在浏览器中访问: http://localhost:8000")
        print("\n按 Ctrl+C 停止服务")
        print("="*60 + "\n")
        
        app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)
        
    except Exception as e:
        print(f"\n❌ 启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
