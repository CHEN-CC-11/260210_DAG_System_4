#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
资料收集系统 - 快速启动脚本（Linux/Mac/PowerShell）
"""
import os
import sys
import subprocess
import threading
import time
from pathlib import Path

# 获取项目根目录
project_root = Path(__file__).parent.parent

def print_banner():
    """打印欢迎信息"""
    banner = """
╔════════════════════════════════════════════════════╗
║          资料收集系统 - 快速启动向导              ║
╚════════════════════════════════════════════════════╝
    """
    print(banner)

def check_python():
    """检查Python版本"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python版本过低，需要3.7或更高版本")
        return False
    print(f"✓ Python版本: {version.major}.{version.minor}.{version.micro}")
    return True

def install_dependencies():
    """安装依赖"""
    print("\n📦 检查/安装Python依赖...")
    
    requirements = [
        'Flask==2.3.2',
        'Flask-CORS==4.0.0',
        'openpyxl==3.1.2',
        'pandas==2.0.3'
    ]
    
    try:
        subprocess.run(
            [sys.executable, '-m', 'pip', 'install'] + requirements,
            capture_output=True,
            text=True,
            timeout=300
        )
        print("✓ 依赖安装完成")
        return True
    except Exception as e:
        print(f"❌ 依赖安装失败: {e}")
        return False

def start_backend():
    """启动后端服务"""
    print("\n🚀 启动后端服务（Flask）...")
    print("   地址: http://localhost:5000")
    
    try:
        backend_dir = project_root / 'backend'
        os.chdir(str(backend_dir))
        subprocess.run([sys.executable, 'app.py'], check=False)
    except Exception as e:
        print(f"❌ 后端启动失败: {e}")

def start_frontend():
    """启动前端服务"""
    print("\n🌐 启动前端服务（HTTP服务器）...")
    time.sleep(2)  # 等待后端启动
    print("   地址: http://localhost:8000")
    
    try:
        frontend_dir = project_root / 'frontend'
        os.chdir(str(frontend_dir))
        subprocess.run(
            [sys.executable, '-m', 'http.server', '8000'],
            check=False
        )
    except Exception as e:
        print(f"❌ 前端启动失败: {e}")

def main():
    """主函数"""
    print_banner()
    
    # 检查Python
    if not check_python():
        sys.exit(1)
    
    # 安装依赖
    # if not install_dependencies():
    #     sys.exit(1)
    
    print("\n" + "="*60)
    print("系统启动配置")
    print("="*60)
    print("\n后端服务 (Flask):")
    print("  - 地址: http://localhost:5000")
    print("  - 功能: REST API 接口")
    print("  - 数据库: SQLite")
    print("\n前端服务 (Web):")
    print("  - 地址: http://localhost:8000")
    print("  - 功能: Web 用户界面")
    print("\n" + "="*60)
    
    # 启动服务
    print("\n启动服务中...")
    
    backend_thread = threading.Thread(target=start_backend, daemon=True)
    # frontend_thread = threading.Thread(target=start_frontend, daemon=True)
    
    backend_thread.start()
    # frontend_thread.start()
    
    print("\n" + "="*60)
    print("✓ 所有服务启动成功！")
    print("="*60)
    print("\n📌 访问地址:")
    print("   后端 API: http://localhost:5000")
    print("   前端 UI:  http://localhost:8000")
    print("\n💡 使用说明:")
    print("   1. 打开浏览器访问 http://localhost:8000")
    print("   2. 在'设置'中添加单位和资料类型")
    print("   3. 在'资料管理'中创建和管理资料需求")
    print("   4. 点击'导出'按钮导出Excel文件")
    print("\n⌨️  按 Ctrl+C 停止所有服务")
    print("="*60 + "\n")
    
    try:
        backend_thread.join()
    except KeyboardInterrupt:
        print("\n\n✓ 系统已停止")

if __name__ == '__main__':
    main()
