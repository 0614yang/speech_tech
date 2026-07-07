@echo off
chcp 65001 >nul
setlocal

REM ========================================
REM SpeechTech Papers 一键部署脚本
REM 配置一次后，双击即可自动上传到 GitHub Pages
REM ========================================

cd /d "C:\Users\chend\Documents\kimi\workspace\research\speech_tech\deploy"

REM 检查是否已初始化 Git
if not exist ".git\config" (
    echo [INFO] 首次运行，正在初始化 Git 仓库...
    git init
    git branch -M main
    
    echo.
    echo ========================================
    echo 首次配置需要输入你的 GitHub 仓库地址
    echo 格式：https://github.com/你的用户名/speechtech-papers.git
    echo ========================================
    echo.
    
    set /p REMOTE_URL="请粘贴你的 GitHub 仓库地址: "
    git remote add origin %REMOTE_URL%
    
    echo [INFO] 已配置远程仓库: %REMOTE_URL%
    echo.
    echo ========================================
    echo 请确认 Git 已配置用户名和邮箱：
    echo   git config --global user.name "你的名字"
    echo   git config --global user.email "你的邮箱"
    echo ========================================
    echo.
    pause
)

REM 检查远程仓库是否配置
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo [ERROR] 未配置远程仓库
    echo 请删除 deploy 文件夹里的 .git 文件夹，然后重新运行此脚本
    pause
    exit /b 1
)

REM 自动提交并推送
echo [INFO] 正在提交最新更改...
git add -A
git commit -m "update: %date% %time%"

echo [INFO] 正在推送到 GitHub...
git push -u origin main

if errorlevel 1 (
    echo [ERROR] 推送失败，请检查：
    echo 1. 是否已正确配置 GitHub 仓库地址
    echo 2. 是否已在 GitHub 生成 Personal Access Token 并输入正确
    echo 3. 网络连接是否正常（GitHub 可能需要科学上网）
    pause
    exit /b 1
)

echo.
echo ========================================
echo 部署成功！
echo 网站将在 1-2 分钟后自动更新
echo ========================================
echo.
echo 你的公网地址格式：
echo https://[你的用户名].github.io/speechtech-papers
echo.

pause
