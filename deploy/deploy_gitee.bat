@echo off
chcp 65001 >nul
setlocal

REM ========================================
REM SpeechTech Trends — Gitee Pages 一键部署脚本
REM 配置一次后，双击即可自动上传到 Gitee（国内访问快）
REM ========================================

cd /d "C:\Users\chend\Documents\kimi\workspace\research\speech_tech\deploy"

REM 检查是否已初始化 Git
if not exist ".git\config" (
    echo [INFO] 首次运行，正在初始化 Git 仓库...
    git init
    git branch -M main
    
    echo.
    echo ========================================
    echo 首次配置：请输入你的 Gitee 仓库地址
    echo 格式：https://gitee.com/你的用户名/speechtech-trends.git
    echo ========================================
    echo.
    
    set /p REMOTE_URL="请粘贴 Gitee 仓库地址: "
    git remote add origin %REMOTE_URL%
    
    echo [INFO] 已配置远程仓库
    echo.
    echo ========================================
    echo 请确认 Git 已配置用户名和邮箱：
    echo   git config --global user.name "你的名字"
    echo   git config --global user.email "你的邮箱"
    echo ========================================
    echo.
    pause
)

REM 检查远程仓库
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo [ERROR] 未配置远程仓库
    echo 请删除 deploy 文件夹里的 .git 文件夹，然后重新运行此脚本
    pause
    exit /b 1
)

REM 提交并推送
echo [INFO] 正在提交最新更改...
git add -A
git commit -m "update: %date% %time%"

echo [INFO] 正在推送到 Gitee...
git push -u origin main

if errorlevel 1 (
    echo [ERROR] 推送失败，请检查：
    echo 1. 是否已正确配置 Gitee 仓库地址
    echo 2. 是否已在 Gitee 登录并授权
    echo 3. 网络连接是否正常
    pause
    exit /b 1
)

echo.
echo ========================================
echo 代码推送成功！
echo 接下来需要在 Gitee 开启 Pages 服务（只需做一次）
echo ========================================
echo.
echo 操作步骤：
echo 1. 打开 Gitee 仓库页面
echo 2. 点击顶部【服务】→【Gitee Pages】
echo 3. 部署分支选择【main】，部署目录选【/ (root)】
echo 4. 点击【启动】
echo 5. 等待 1-2 分钟，获得 .gitee.io 公网链接
echo.

REM 尝试提取用户名显示链接
for /f "tokens=3 delims=/" %%a in ('git remote get-url origin') do (
    for /f "tokens=1 delims=." %%b in ("%%a") do (
        echo 你的公网地址格式：
        echo https://%%b.gitee.io/speechtech-trends
        echo.
    )
)

pause
