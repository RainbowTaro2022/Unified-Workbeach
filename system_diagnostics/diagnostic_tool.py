import ctypes
import os
import psutil
import shutil
import subprocess
import sys

def is_admin():
    """检查当前是否以管理员权限运行"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def auto_fix_high_cpu():
    """自动修复高CPU使用率问题"""
    print("\n🔄 正在检查高CPU占用进程...")
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            if proc.info['cpu_percent'] > 50 and proc.info['cpu_percent'] < 100:
                print(f"⚠️ 发现高CPU占用进程: {proc.info['name']} (PID: {proc.info['pid']})")
                choice = input("是否终止该进程? (y/n): ")
                if choice.lower() == 'y':
                    p = psutil.Process(proc.info['pid'])
                    p.terminate()
                    print(f"✅ 已终止进程: {proc.info['name']}")
        except psutil.NoSuchProcess:
            continue

def auto_clean_disk():
    """自动清理磁盘空间"""
    print("\n🔄 正在扫描临时文件...")
    temp_dir = os.getenv('TEMP')
    if temp_dir and os.path.exists(temp_dir):
        total_size = 0
        files = []
        for root, dirs, _files in os.walk(temp_dir):
            for name in _files:
                try:
                    path = os.path.join(root, name)
                    size = os.path.getsize(path)
                    files.append((path, size))
                    total_size += size
                except Exception:
                    continue
        
        if total_size > 0:
            print(f"⚠️ 发现 {len(files)} 个临时文件，总大小: {total_size/(1024**3):.2f}GB")
            choice = input("是否清理这些临时文件? (y/n): ")
            if choice.lower() == 'y':
                cleaned = 0
                for path, _ in files:
                    try:
                        os.remove(path)
                        cleaned += 1
                    except Exception:
                        continue
                print(f"✅ 成功清理 {cleaned}/{len(files)} 个临时文件")
    
    else:
        print("❌ 无法访问临时文件夹")

def check_dependency(package, description, install_command):
    """检查依赖是否已安装"""
    try:
        __import__(package)
        return True
    except ImportError:
        return False

def main():
    """系统诊断工具主程序"""
    if not is_admin():
        print("⚠️ 警告：建议以管理员权限运行以获取完整诊断信息")
        input("\n按任意键继续（部分功能可能受限）...")
        return
    
    print("\n🧪 系统诊断工具")
    print("="*50)
    print("1. 实时CPU监控（>80%告警）")
    print("2. 内存使用分析")
    print("3. 磁盘空间检查")
    print("4. 自动修复 - 高CPU处理")
    print("5. 自动修复 - 磁盘清理")
    print("6. 返回主菜单")
    
    choice = input("\n请选择功能 (1-6): ")
    
    if choice == '4':
        auto_fix_high_cpu()
    elif choice == '5':
        auto_clean_disk()
    
    # 检查自动化部署相关依赖
    print("\n🚀 自动化部署工具依赖")
    print("="*50)
    
    check_dependency('docker', 'Docker客户端', 'pip install docker')
    check_dependency('kubernetes', 'Kubernetes客户端', 'pip install kubernetes')
    check_dependency('boto3', 'AWS SDK (云存储)', 'pip install boto3')
    check_dependency('cx_Freeze', '跨平台打包工具', 'pip install cx_Freeze')
    check_dependency('APScheduler', '任务调度器', 'pip install APScheduler')
    check_dependency('locust', '性能测试工具', 'pip install locust')
    check_dependency('dash', '监控仪表盘', 'pip install dash plotly')
    
    # 自动化测试框架依赖
    print("\n🧪 自动化测试工具依赖")
    print("="*50)

    check_dependency('unittest', '单元测试框架', '已内置')
    check_dependency('requests', 'HTTP请求库', 'pip install requests')
    check_dependency('transformers', 'AI代码补全', 'pip install transformers torch')
    check_dependency('radon', '代码复杂度分析', 'pip install radon')
    check_dependency('pygof', '设计模式生成', 'pip install pygof')
    check_dependency('gitpython', '环境版本控制', 'pip install gitpython')
    check_dependency('pyenv', '多版本管理', '需手动安装pyenv')
    check_dependency('virtualenv', '虚拟环境支持', 'pip install virtualenv')

    # 初始化dependencies列表
    dependencies = [
        ('docker', 'Docker客户端', 'pip install docker', False),
        ('kubernetes', 'Kubernetes客户端', 'pip install kubernetes', False),
        ('boto3', 'AWS SDK (云存储)', 'pip install boto3', False),
        ('cx_Freeze', '跨平台打包工具', 'pip install cx_Freeze', False),
        ('APScheduler', '任务调度器', 'pip install APScheduler', False),
        ('locust', '性能测试工具', 'pip install locust', False),
        ('dash', '监控仪表盘', 'pip install dash plotly', False),
    ]

    # 显示检查结果
    if any(not dep[3] for dep in dependencies):
        print("\n建议安装缺失的依赖:")
        for dep in dependencies:
            if not dep[3]:
                print(f"- {dep[2]}  # {dep[3]}")
    
        install_choice = input("\n是否自动安装缺失依赖? (y/n): ").strip().lower()
        if install_choice == 'y':
            for dep in dependencies:
                if not dep[3]:
                    try:
                        subprocess.check_call([sys.executable, '-m', 'pip', 'install', dep[0]])
                        print(f"✅ 成功安装: {dep[0]}")
                    except Exception as e:
                        print(f"❌ 安装失败 {dep[0]}: {str(e)}")
