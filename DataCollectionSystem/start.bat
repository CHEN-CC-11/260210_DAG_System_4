# 系统启动脚本（Windows批处理文件）
@echo off
chcp 65001 >nul
echo.
echo ================================================
echo   资料收集系统 - 启动向导
echo ================================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未检测到Python
    echo 请先安装Python 3.7或更高版本
    pause
    exit /b 1
)

REM 检查依赖
echo 检查Python依赖...
cd backend
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo 安装依赖中...
    pip install -r requirements.txt
)

cd ..

echo.
echo ================================================
echo   系统启动成功！
echo ================================================
echo.
echo 前端访问地址: http://localhost:8000
echo API服务地址: http://localhost:5000
echo.
echo 启动步骤：
echo 1. 按任意键启动后端服务（Flask）
echo 2. 在新的命令行窗口中，进入 frontend 目录
echo 3. 运行命令: python -m http.server 8000
echo 4. 在浏览器中访问 http://localhost:8000
echo.
echo.

pause

REM 启动Flask应用
python run.py

pause
