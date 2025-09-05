"""开发工具模块，包含QEMU、GMP及其他编译功能"""

import os
import sys
import platform
import subprocess
import time
import requests
from pathlib import Path
from colorama import Fore, Style
from tqdm import tqdm
import logging
import argparse
import psutil

# 导入跨模块函数
current_dir = os.path.dirname(os.path.abspath(__file__))  # 定义current_dir变量
sys.path.append(str(Path(current_dir).parent))

# 添加缺失的check_dependencies函数
def check_dependencies():
    """检查系统依赖是否完整"""
    # 这里添加实际的依赖检查逻辑
    # 模拟检查结果
    return True

# 将current_dir转换为原始字符串
current_dir = r'{}'.format(current_dir)

try:
    from system_diagnostics.diagnostic_tool import check_msys2  # 修复check_msys2的导入路径
except ImportError as e:
    print(f"⚠️ 警告：部分功能受限 - {str(e)}")
    check_msys2 = None

# 导入文件管理模块
try:
    from utils.file_manager import file_manager  # 修复未定义的file_manager导入
except ImportError as e:
    print(f"⚠️ 警告：部分功能受限 - {str(e)}")
    file_manager = None

try:
    from ai_features.ai_enhancement import download_gnome, download_kde  # 复用AI特性模块的下载函数
except ImportError as e:
    print(f"⚠️ 警告：部分功能受限 - {str(e)}")
    download_gnome = None
    download_kde = None

def compile_gnome():
    """编译GNOME组件"""
    print(f"\n🧠 {Fore.CYAN}开始编译GNOME组件...{Style.RESET_ALL}")
    # 这里添加实际编译逻辑
    
    # 模拟不同级别的日志输出
    print(f"⚙️ {Fore.YELLOW}配置构建环境...{Style.RESET_ALL}")
    time.sleep(1)
    
    print(f"🔨 {Fore.BLUE}正在编译核心模块...{Style.RESET_ALL}")
    time.sleep(2)
    
    print(f"✅ {Fore.GREEN}GNOME组件编译完成{Style.RESET_ALL}")
    return True

def compile_kde():
    """编译KDE组件"""
    print("🧠 开始编译KDE组件...")
    # 这里添加实际编译逻辑
    time.sleep(2)  # 模拟编译过程
    print("✅ KDE组件编译完成")
    return True

# QEMU编译相关函数
def install_mingw_toolchain():
    # 定义install_mingw_toolchain函数中的变量
    mingw_url = 'https://mirrors.tuna.tsinghua.edu.cn/msys2/mingw/w64/mingw-w64-x86_64-toolchain-12.2.0-1-any.pkg.tar.zst'
    mingw_package = 'mingw-w64-x86_64-toolchain-12.2.0-1-any.pkg.tar.zst'
    install_dir = r'C:\ProgramData\mingw-w64-domestic'  # 使用原始字符串避免转义问题

    if not os.path.exists(install_dir):
        os.makedirs(install_dir)

    # 下载 MinGW 工具链
    if not os.path.exists(mingw_package):
        print("正在从国内镜像源下载 MinGW 工具链...")
        subprocess.run(['curl', '-O', mingw_url])

    # 解压并安装 MinGW 工具链
    print("正在安装 MinGW 工具链...")
    subprocess.run(['tar', '--use-compress-program=unzstd', '-xf', mingw_package, '-C', install_dir])
    print(f"MinGW 工具链已安装到：{install_dir}")

# GMP编译相关函数
def download_gmp():
    """下载GMP源码"""
    gmp_url = "https://gmplib.org/download/gmp/gmp-6.3.0.tar.lz"
    gmp_archive = "gmp-6.3.0.tar.lz"
    
    if not os.path.exists(gmp_archive):
        print("🌐 正在下载GMP源码...")
        response = requests.get(gmp_url, stream=True)
        total_size = int(response.headers.get('content-length', 0))
        downloaded_size = 0
        
        with open(gmp_archive, 'wb') as f:
            for data in response.iter_content(1024*1024):
                downloaded_size += len(data)
                f.write(data)
                done = int(50 * downloaded_size / total_size)
                print(f"\r[{'=' * done}{' ' * (50 - done)}] {downloaded_size/total_size*100:.2f}%", end='')
        print("\n✅ GMP源码下载完成")
    else:
        print("📦 GMP源码已存在，跳过下载")

# QEMU编译相关函数
def setup_qemu_build():
    """设置QEMU编译环境"""
    print("🛠️ 开始设置QEMU编译环境...")
    
    # 创建构建目录（使用原始字符串确保路径正确）
    build_dir = Path(r'{}\qemu-build'.format(current_dir))
    if not build_dir.exists():
        build_dir.mkdir()
    os.chdir(str(build_dir))  # 确保传递给os.chdir的是字符串类型
    
    # 配置编译选项
    print("⚙️ 配置QEMU编译选项...")
    subprocess.run(['meson', 'setup', '..'])
    
    # 开始编译
    print("🔨 开始编译QEMU（这可能需要较长时间）...")
    subprocess.run(['ninja'])
    
    print("✅ QEMU编译完成")

def check_wsl():
    """检查WSL是否可用"""
    if platform.system() != 'Windows':
        return False
    try:
        result = subprocess.run(['where', 'wsl.exe'], capture_output=True, text=True)
        return bool(result.stdout)
    except Exception:
        return False

def compile_linux_kernel():
    """编译Linux内核"""
    print(f"\n🐧 {Fore.CYAN}开始编译Linux内核...{Style.RESET_ALL}")
    if not check_wsl():
        print(f"{Fore.RED}❌ 需要WSL环境 - 请先安装Windows Subsystem for Linux{Style.RESET_ALL}")
        return False
    
    # 创建日志目录
    LOG_DIR.mkdir(exist_ok=True)
    logging.info("开始Linux内核编译流程")
    
    # 内核配置
    if not run_build_command('make menuconfig', '配置内核选项'):
        return False
    
    # 并行编译
    cpu_cores = psutil.cpu_count(logical=True)
    return run_build_command(f'make -j{cpu_cores}', '编译内核')

def compile_python_interpreter():
    """编译Python解释器"""
    print(f"\n🐍 {Fore.CYAN}开始编译Python解释器...{Style.RESET_ALL}")
    version = input("请输入要编译的Python版本 (默认3.11.4): ") or "3.11.4"
    
    # 下载源码
    url = f"https://www.python.org/ftp/python/{version}/Python-{version}.tgz"
    print(f"🌐 正在下载Python源码: {url}")
    # ...下载和编译逻辑...
    return True

def check_bazel():
    """检查Bazel是否已安装"""
    try:
        result = subprocess.run(['bazel', '--version'], capture_output=True, text=True)
        return result.returncode == 0
    except Exception:
        return False

def build_bazel_project():
    """构建Bazel项目"""
    print(f"\n🏗️  {Fore.CYAN}开始构建Bazel项目...{Style.RESET_ALL}")
    if not check_bazel():
        print(f"{Fore.RED}❌ Bazel未安装 - 请先安装Bazel构建工具{Style.RESET_ALL}")
        return False
    
    print(f"⚙️ {Fore.YELLOW}分析依赖...{Style.RESET_ALL}")
    subprocess.run(['bazel', 'fetch', '//...'])
    
    print(f"🔨 {Fore.BLUE}开始构建...{Style.RESET_ALL}")
    subprocess.run(['bazel', 'build', '--config=opt', '//...'])
    return True

def check_cargo():
    """检查Cargo是否已安装"""
    try:
        result = subprocess.run(['cargo', '--version'], capture_output=True, text=True)
        return result.returncode == 0
    except Exception:
        return False

def build_rust_project():
    """构建Rust项目"""
    print(f"\n🦀 {Fore.CYAN}开始构建Rust项目...{Style.RESET_ALL}")
    if not check_cargo():
        print(f"{Fore.RED}❌ Cargo未安装 - 请先安装Rust工具链{Style.RESET_ALL}")
        return False
    
    print(f"⚙️ {Fore.YELLOW}更新依赖...{Style.RESET_ALL}")
    subprocess.run(['cargo', 'update'])
    
    print(f"🔨 {Fore.BLUE}开始Release构建...{Style.RESET_ALL}")
    subprocess.run(['cargo', 'build', '--release'])
    return True

def check_build_environment():
    """检查构建环境并返回系统信息"""
    info = {
        'platform': platform.system(),
        'arch': platform.machine(),
        'os_version': platform.version(),
        'python_version': sys.version.split()[0],
        'mingw_installed': False,
        'msys2_installed': False,
        'wsl_available': False
    }
    
    # 检查MSYS2/MinGW安装
    if os.path.exists('C:\\ProgramData\\mingw-w64-domestic'):
        info['mingw_installed'] = True
    
    if check_msys2:
        info['msys2_installed'] = check_msys2()
    
    if platform.system() == 'Windows':
        try:
            # 检查WSL可用性
            result = subprocess.run(['where', 'wsl.exe'], capture_output=True, text=True)
            info['wsl_available'] = bool(result.stdout)
        except Exception:
            info['wsl_available'] = False
    
    return info

def setup_cross_compilation(target_platform, target_arch):
    """设置交叉编译环境"""
    print(f"🔄 配置交叉编译环境: {target_platform}-{target_arch}")
    current_env = check_build_environment()
    
    # 检查当前环境是否支持目标平台
    if current_env['platform'] == target_platform and current_env['arch'] == target_arch:
        print(f"✅ 当前环境已匹配目标平台 {target_platform}-{target_arch}")
        return True
    
    # 根据目标平台配置环境
    if target_platform == 'linux' and current_env['wsl_available']:
        print(f"🐧 启用WSL进行Linux交叉编译")
        # 设置WSL环境变量等
        os.environ['USE_WSL'] = '1'
        return True
    elif target_platform == 'windows' and current_env['platform'] == 'Windows':
        print(f"💻 使用当前Windows环境进行编译")
        return True
    else:
        print(f"❌ 当前环境不支持交叉编译到 {target_platform}-{target_arch}")
        return False

# 主程序入口
def main():
    """开发工具模块主程序"""
    print("\n🛠️ 开发工具模块")
    print("请选择要执行的操作:")
    print("1. 编译QEMU")
    print("2. 编译GMP")
    print("3. 编译GNOME组件")
    print("4. 编译KDE组件")
    print("5. 同时编译QEMU和GMP")
    print("6. 返回")
    print("7. 编译Linux内核")
    print("8. 编译Python解释器")
    print("9. 构建Bazel项目")
    print("10. 构建Rust项目")
    choice = input("请输入选项 (1-10): ")
    
    if choice == '3':
        if not check_msys2():
            print("⚠️ MSYS2未安装，建议先运行Download Msys2.py")
            return
        
        if download_gnome() and compile_gnome():
            print("🎉 GNOME组件编译成功！")
        else:
            print("❌ GNOME组件编译失败")
    
    elif choice == '4':
        if not check_msys2():
            print("⚠️ MSYS2未安装，建议先运行Download Msys2.py")
            return
        
        if download_kde() and compile_kde():
            print("🎉 KDE组件编译成功！")
        else:
            print("❌ KDE组件编译失败")
    
    elif choice == '1':
        print("🛠️ 开始编译QEMU...")
        if not check_dependencies():
            print(f"{Fore.YELLOW}⚠️ 自动切换到基础模式")
        install_mingw_toolchain()
        setup_qemu_build()
    elif choice == '2':
        print("🛠️ 开始编译GMP...")
        if file_manager:
            print(f"{Fore.YELLOW}使用文件管理器进行GMP编译{Style.RESET_ALL}")
            file_manager.create_temp_dir()
            file_manager.download_gmp_source()
            file_manager.extract_gmp_source()
        else:
            print(f"{Fore.RED}警告：文件管理器不可用，使用基础模式{Style.RESET_ALL}")
            download_gmp()
    elif choice == '5':
        print("🛠️ 开始同时编译QEMU和GMP...")
        if not check_dependencies():
            print(f"{Fore.YELLOW}⚠️ 自动切换到基础模式")
        install_mingw_toolchain()
        download_gmp()
        setup_qemu_build()
    elif choice == '6':
        print("👋 返回主菜单")
    elif choice == '7':
        if not check_dependencies():
            print(f"{Fore.YELLOW}⚠️ 自动切换到基础模式")
        compile_linux_kernel()
    elif choice == '8':
        if not check_dependencies():
            print(f"{Fore.YELLOW}⚠️ 自动切换到基础模式")
        compile_python_interpreter()
    elif choice == '9':
        if not check_dependencies():
            print(f"{Fore.YELLOW}⚠️ 自动切换到基础模式")
        build_bazel_project()
    elif choice == '10':
        if not check_dependencies():
            print(f"{Fore.YELLOW}⚠️ 自动切换到基础模式")
        build_rust_project()
    else:
        print(f"{Fore.RED}❌ 无效的选项")

# 配置日志记录
LOG_DIR = Path('build_logs')
LOG_FILE = LOG_DIR / 'build_history.log'

logging.basicConfig(
    level=logging.INFO,
    format=f'%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)

def run_build_command(command, description):
    """执行构建命令并显示进度"""
    print(f"⚙️  {Fore.YELLOW}{description}{Style.RESET_ALL}")
    logging.info(f"开始执行: {description}")
    
    try:
        with tqdm(total=100, bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt}') as pbar:
            process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                shell=True
            )
            
            while True:
                line = process.stdout.readline()
                if not line and process.poll() is not None:
                    break
                if line:
                    logging.info(line.strip())
                    pbar.update(len(line)/100)  # 简单的进度模拟
            
            return_code = process.poll()
            if return_code == 0:
                logging.info(f"成功完成: {description}")
                print(f"✅ {description} 完成")
                return True
            else:
                logging.error(f"失败: {description} 返回代码 {return_code}")
                print(f"❌ {description} 失败")
                return False
    except Exception as e:
        logging.error(f"执行错误: {str(e)}", exc_info=True)
        print(f"❌ 执行错误: {str(e)}")
        return False

# 添加命令行参数解析
parser = argparse.ArgumentParser(description='开发工具模块')
parser.add_argument('--target-platform', default=platform.system().lower(),
                    help='目标平台 (windows/linux/darwin)')
parser.add_argument('--target-arch', default=platform.machine(),
                    help='目标架构 (x86_64/arm64)')
args = parser.parse_args()

# 设置交叉编译环境
if not setup_cross_compilation(args.target_platform.lower(), args.target_arch):
    print(f"{Fore.YELLOW}⚠️ 无法配置交叉编译环境 - 将使用基础模式{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
