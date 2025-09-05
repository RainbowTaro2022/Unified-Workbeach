"""系统维护模块，包含下载、安装和修复功能"""

import os
import subprocess
import sys
import argparse
from pathlib import Path
import requests
import time
from colorama import Fore, Style, init

# 初始化colorama
init()

# 全局变量
current_dir = Path.cwd()

def check_dependencies():
    """检查必要的依赖是否安装"""
    print("🔍 正在检查系统维护依赖...")
    try:
        # 检查7-Zip
        subprocess.run(['7z', '--version'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # 检查PowerShell
        subprocess.run(['powershell', '--version'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        print("✅ 所有依赖已找到")
        return True
    except FileNotFoundError as e:
        print(f"{Fore.RED}❌ 缺少必要依赖: {e.filename}")
        print("请确保已安装: 7-Zip 和 PowerShell")
        return False

# Rust安装相关函数
def install_rust():
    """安装Rust开发环境的主函数"""
    print("🔄 开始安装 Rust 开发环境...")
    
    # 创建工作目录
    work_dir = current_dir / "rust-install"
    if not work_dir.exists():
        work_dir.mkdir()
    os.chdir(work_dir)
    
    # 下载 rustup-init
    print("🌐 正在下载 Rust 安装程序...")
    rustup_url = "https://static.rust-lang.org/rustup/dist/x86_64-pc-windows-msvc/rustup-init.exe"
    rustup_path = work_dir / "rustup-init.exe"
    
    if not rustup_path.exists():
        # 使用PowerShell下载官方源
        result = subprocess.run(
            ['powershell', '-command', f'Invoke-WebRequest {rustup_url} -OutFile rustup-init.exe'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            print(f"{Fore.RED}❌ 下载失败: {result.stderr}")
            return False
    
    # 运行安装程序
    print("🛠️ 正在运行 Rust 安装程序...")
    result = subprocess.run([rustup_path, '-y'])
    if result.returncode != 0:
        print(f"{Fore.RED}❌ 安装失败，错误代码: {result.returncode}")
        return False
    
    print("✅ Rust 安装完成")
    return True

# Winget修复相关函数
def fix_winget():
    """修复Winget包管理器"""
    print("🔧 正在尝试修复 Winget...")
    
    # 重新注册Winget应用
    print("🔄 重新注册Winget应用...")
    result = subprocess.run([
        'powershell', 
        '-command', 
        r'Get-AppxPackage -allusers Microsoft.StoreForWindows10 | ForEach {Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\AppXManifest.xml"}'
    ])
    
    if result.returncode == 0:
        print("✅ Winget 修复成功")
        return True
    else:
        print(f"{Fore.RED}❌ Winget 修复失败，错误代码: {result.returncode}")
        return False

# 主程序入口
def main():
    """系统维护模块主程序"""
    print("🔧 系统维护模块")
    print("请选择要执行的操作:")
    print("1. 下载并安装 Rust")
    print("2. 下载并编译 GStreamer")
    print("3. 修复 Winget")
    print("4. 返回")
    
    choice = input("请输入选项 (1-4): ")
    
    if choice == '1':
        print("📥 下载并安装 Rust...")
        install_rust()
    elif choice == '2':
        print("📥 下载并编译 GStreamer...")
        # 这里添加GStreamer编译逻辑
    elif choice == '3':
        print("🔧 修复 Winget...")
        fix_winget()
    elif choice == '4':
        print("👋 返回主菜单")
    else:
        print(f"{Fore.RED}❌ 无效的选项")