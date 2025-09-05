from auto_test.ui_testing import UITesting
from auto_deploy.cloud_manager import CloudManager
from sys_maintenance.installer import main as install_component
from system_diagnostics.diagnostic_tool import main as run_diagnostics
from system_diagnostics.system_monitor import SystemMonitor
from sys_maintenance.log_viewer import LogViewer
from utils.network_diagnostic import NetworkDiagnostic
from system_diagnostics.security_scanner import SecurityScanner
from data_processing.stock_viewer import StockViewer
from auto_test.test_framework import TestFramework
from auto_test.test_executor import TestExecutor
from auto_test.coverage_analyzer import CoverageAnalyzer


# === 2025年Top10主流开源编程语言自动化模板 ===
TOP10_LANGS = [
    {"name": "Python", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pip setuptools wheel", "test": "python --version", "manager": "pip", "doc": "https://www.python.org/doc/"},
    {"name": "JavaScript", "install": "npm install -g npm", "test": "node --version", "manager": "npm", "doc": "https://developer.mozilla.org/docs/Web/JavaScript"},
    {"name": "Rust", "install": "curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y && set PATH=%USERPROFILE%/.cargo/bin;%PATH%", "test": "rustc --version", "manager": "cargo", "doc": "https://www.rust-lang.org/zh-CN/learn"},
    {"name": "Go", "install": "choco install -y golang", "test": "go version", "manager": "go", "doc": "https://go.dev/doc/"},
    {"name": "Java", "install": "choco install -y openjdk", "test": "java -version", "manager": "maven", "doc": "https://docs.oracle.com/en/java/"},
    {"name": "C#", "install": "choco install -y dotnet-sdk", "test": "dotnet --version", "manager": "dotnet", "doc": "https://learn.microsoft.com/dotnet/"},
    {"name": "Kotlin", "install": "choco install -y kotlin", "test": "kotlinc -version", "manager": "gradle", "doc": "https://kotlinlang.org/docs/home.html"},
    {"name": "Swift", "install": "choco install -y swift", "test": "swift --version", "manager": "swiftpm", "doc": "https://swift.org/documentation/"},
    {"name": "Zig", "install": "choco install -y zig", "test": "zig version", "manager": "zig", "doc": "https://ziglang.org/learn/"},
    {"name": "Ada", "install": "choco install -y gnat", "test": "gnat --version", "manager": "gnat", "doc": "https://learn.adacore.com/"},
]
# === 2025年Top10主流开源学习工具自动化模板 ===
TOP10_LEARN_TOOLS = [
    {"name": "FreeCodeCamp", "install": "npm install -g freecodecamp", "test": "freecodecamp --help", "manager": "npm", "doc": "https://www.freecodecamp.org/learn/"},
    {"name": "d2l-zh", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple d2l pandas jupyter", "test": "python -c 'import d2l'", "manager": "pip", "doc": "https://zh.d2l.ai/"},
    {"name": "Public-apis", "install": "git clone https://github.com/public-apis/public-apis.git", "test": "", "manager": "git", "doc": "https://github.com/public-apis/public-apis"},
    {"name": "LLPlayer", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple llplayer", "test": "python -m llplayer --help", "manager": "pip", "doc": "https://github.com/llplayer/llplayer"},
    {"name": "Scratch", "install": "choco install -y scratch-desktop", "test": "", "manager": "choco", "doc": "https://scratch.mit.edu/"},
    {"name": "Arduino IDE", "install": "choco install -y arduino", "test": "arduino --version", "manager": "choco", "doc": "https://www.arduino.cc/en/software"},
    {"name": "Code.org", "install": "", "test": "", "manager": "web", "doc": "https://code.org/"},
    {"name": "Storybook", "install": "npm install -g @storybook/cli", "test": "npx sb --version", "manager": "npm", "doc": "https://storybook.js.org/docs"},
    {"name": "Next.js SaaS Starter", "install": "git clone https://github.com/async-labs/saas.git && cd saas && npm install --registry=https://registry.npmmirror.com", "test": "npm run dev", "manager": "npm", "doc": "https://github.com/async-labs/saas"},
    {"name": "NautilusTrader", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple nautilustrader", "test": "python -c 'import nautilustrader'", "manager": "pip", "doc": "https://github.com/nautechsystems/nautilus-trader"},
]
# === 2025年Top10主流开源库自动化模板 ===
TOP10_LIBS = [
    {"name": "Hugging Face Transformers", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple transformers", "test": "python -c 'import transformers'", "manager": "pip", "doc": "https://huggingface.co/docs/transformers"},
    {"name": "Scikit-Learn", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple scikit-learn", "test": "python -c 'import sklearn'", "manager": "pip", "doc": "https://scikit-learn.org/stable/user_guide.html"},
    {"name": "TensorFlow", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple tensorflow", "test": "python -c 'import tensorflow'", "manager": "pip", "doc": "https://tensorflow.google.cn/"},
    {"name": "PyTorch", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple torch torchvision torchaudio", "test": "python -c 'import torch'", "manager": "pip", "doc": "https://pytorch.org/"},
    {"name": "DeepSpeed", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple deepspeed", "test": "python -c 'import deepspeed'", "manager": "pip", "doc": "https://www.deepspeed.ai/"},
    {"name": "LlamaIndex", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple llama-index", "test": "python -c 'import llama_index'", "manager": "pip", "doc": "https://docs.llamaindex.ai/"},
    {"name": "Keras", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple keras", "test": "python -c 'import keras'", "manager": "pip", "doc": "https://keras.io/zh/"},
    {"name": "OpenCV", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple opencv-python", "test": "python -c 'import cv2'", "manager": "pip", "doc": "https://opencv.org/"},
    {"name": "FastText", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fasttext", "test": "python -c 'import fasttext'", "manager": "pip", "doc": "https://fasttext.cc/docs/en/support.html"},
    {"name": "Magenta", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple magenta", "test": "python -c 'import magenta'", "manager": "pip", "doc": "https://magenta.tensorflow.org/"},
]
# === 2025年Top10主流开源工具自动化模板 ===
TOP10_TOOLS = [
    {"name": "Git", "install": "choco install -y git", "test": "git --version", "manager": "choco", "doc": "https://git-scm.com/doc"},
    {"name": "Docker", "install": "choco install -y docker-desktop", "test": "docker --version", "manager": "choco", "doc": "https://docs.docker.com/"},
    {"name": "Visual Studio Code", "install": "choco install -y vscode", "test": "code --version", "manager": "choco", "doc": "https://code.visualstudio.com/docs"},
    {"name": "Jenkins", "install": "choco install -y jenkins", "test": "jenkins --version", "manager": "choco", "doc": "https://www.jenkins.io/doc/"},
    {"name": "PostgreSQL", "install": "choco install -y postgresql", "test": "psql --version", "manager": "choco", "doc": "https://www.postgresql.org/docs/"},
    {"name": "Kubernetes", "install": "choco install -y kubernetes-cli", "test": "kubectl version --client", "manager": "choco", "doc": "https://kubernetes.io/zh-cn/docs/"},
    {"name": "Postman", "install": "choco install -y postman", "test": "postman --version", "manager": "choco", "doc": "https://learning.postman.com/docs/"},
    {"name": "Elasticsearch", "install": "choco install -y elasticsearch", "test": "elasticsearch --version", "manager": "choco", "doc": "https://www.elastic.co/guide/en/elasticsearch/reference/current/index.html"},
    {"name": "Ansible", "install": "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple ansible", "test": "ansible --version", "manager": "pip", "doc": "https://docs.ansible.com/"},
    {"name": "Dokploy", "install": "npm install -g dokploy", "test": "dokploy --version", "manager": "npm", "doc": "https://github.com/dokploy/dokploy"},
]
# === 2025年Top10开源游戏项目自动化模板 ===
TOP10_GAMES = [
    {"name": "Battle for Wesnoth", "install": "choco install -y wesnoth", "test": "wesnoth --version", "platform": "Windows/macOS/Linux/移动端", "doc": "https://www.wesnoth.org/", "desc": "回合制策略，支持多人联机/自定义地图/丰富战役"},
    {"name": "SuperTuxKart", "install": "choco install -y supertuxkart", "test": "supertuxkart --version", "platform": "Windows/macOS/Linux", "doc": "https://supertuxkart.net/", "desc": "卡通赛车，支持多人在线，多赛道多角色"},
    {"name": "0 A.D.", "install": "choco install -y 0ad", "test": "0ad --version", "platform": "Windows/macOS/Linux", "doc": "https://play0ad.com/", "desc": "古战争RTS，多文明，持续更新"},
    {"name": "Minetest", "install": "choco install -y minetest", "test": "minetest --version", "platform": "Windows/macOS/Linux/移动端", "doc": "https://www.minetest.net/", "desc": "沙盒建造，支持模组/创造/生存"},
    {"name": "Life Restart", "install": "git clone https://github.com/VickScarlet/lifeRestart.git && cd lifeRestart && npm install --registry=https://registry.npmmirror.com", "test": "npm run build", "platform": "Windows/macOS/Linux/网页", "doc": "https://github.com/VickScarlet/lifeRestart", "desc": "文字冒险，人生模拟，结局多样"},
    {"name": "Plants vs. Zombies GMO", "install": "git clone https://github.com/zhangyongjie2000/PvZ-GMO.git && cd PvZ-GMO && pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt", "test": "python main.py --help", "platform": "Windows/macOS/Linux", "doc": "https://github.com/zhangyongjie2000/PvZ-GMO", "desc": "塔防，转基因元素，关卡丰富"},
    {"name": "SSHTron", "install": "git clone https://github.com/zachlatta/sshtron.git && cd sshtron && go build .", "test": "./sshtron --help", "platform": "Windows/macOS/Linux/服务器", "doc": "https://github.com/zachlatta/sshtron", "desc": "SSH命令行多人游戏，极客风"},
    {"name": "3072", "install": "git clone https://github.com/yangshun/3072.git && cd 3072 && npm install --registry=https://registry.npmmirror.com", "test": "npm run build", "platform": "Windows/macOS/Linux/移动端", "doc": "https://github.com/yangshun/3072", "desc": "数字消除，创新玩法，移动端支持"},
    {"name": "Memory Match", "install": "git clone https://github.com/Code-Bullet/Memory-Game.git && cd Memory-Game && npm install --registry=https://registry.npmmirror.com", "test": "npm run build", "platform": "Windows/macOS/Linux/网页", "doc": "https://github.com/Code-Bullet/Memory-Game", "desc": "益智翻牌，支持自定义卡牌"},
    {"name": "三国:谋定天下", "install": "git clone https://github.com/ljq1993/ThreeKingdomsSLG.git && cd ThreeKingdomsSLG && pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt", "test": "python main.py --help", "platform": "Windows/macOS/Linux/网页", "doc": "https://github.com/ljq1993/ThreeKingdomsSLG", "desc": "策略SLG，多职业/联机/城建/战场"},
]
# ====== 以下为D自动诊断系统（AI版）核心类迁移 ======
import os
import subprocess
import sys
import requests
import json
import time
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
from itertools import cycle
import tarfile
import shutil
import docker
import matplotlib.pyplot as plt
import platform
import logging
import ctypes
import psutil
import wmi
import pandas as pd
import zipfile

class DownloadProgressBar:
    """下载进度条类"""
    def __init__(self, total, width=40):
        self.total = total
        self.width = width
        self.progress = 0

    def update(self, current):
        """更新进度"""
        self.progress = current
        self._print_bar()

    def _print_bar(self):
        """打印进度条"""
        percent = self.progress / self.total
        filled_length = int(self.width * percent)
        bar = '█' * filled_length + '-' * (self.width - filled_length)
        print(f'\r|{bar}| {self.progress}/{self.total}', end='\r')
        if self.progress == self.total:
            print()

def get_available_versions(tool_name):
    """获取可用的工具版本"""
    # 这里以TensorFlow为例，实际可根据工具不同而定
    if tool_name == "tensorflow":
        response = requests.get("https://api.github.com/repos/tensorflow/tensorflow/tags")
        if response.status_code == 200:
            versions = [item['name'] for item in response.json()]
            return versions
    return []

class SystemDiagnostic:
    """系统诊断类"""
    def __init__(self):
        self.results = {}
        self.repair_suggestions = {}

    def check_permissions(self):
        """检查权限"""
        if os.name == 'nt':
            try:
                import ctypes
                is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
            except Exception:
                is_admin = False
            if not is_admin:
                raise PermissionError("请以管理员身份运行")
        else:
            if not hasattr(os, 'geteuid') or os.geteuid() != 0:
                raise PermissionError("请以管理员身份运行")

    def run_diagnostics(self):
        """运行诊断"""
        self.results['cpu'] = self.check_cpu()
        self.results['memory'] = self.check_memory()
        self.results['disk'] = self.check_disk()
        self.results['network'] = self.check_network()
        return self.results

    def check_cpu(self):
        """检查CPU信息"""
        cpu_info = {}
        try:
            if platform.system() == "Windows":
                import wmi
                w = wmi.WMI()
                cpu = w.Win32_Processor()[0]
                cpu_info['name'] = cpu.Name
                cpu_info['cores'] = cpu.NumberOfCores
                cpu_info['threads'] = cpu.ThreadCount
                cpu_info['max_clock_speed'] = cpu.MaxClockSpeed
            else:
                import psutil
                cpu_info['name'] = "N/A"
                cpu_info['cores'] = psutil.cpu_count(logical=False)
                cpu_info['threads'] = psutil.cpu_count(logical=True)
                cpu_info['max_clock_speed'] = "N/A"
        except Exception as e:
            cpu_info['error'] = str(e)
        return cpu_info

    def check_memory(self):
        """检查内存信息"""
        memory_info = {}
        try:
            import psutil
            svmem = psutil.virtual_memory()
            memory_info['total'] = svmem.total
            memory_info['available'] = svmem.available
            memory_info['used'] = svmem.used
            memory_info['percent'] = svmem.percent
        except Exception as e:
            memory_info['error'] = str(e)
        return memory_info

    def check_disk(self):
        """检查磁盘信息"""
        disk_info = {}
        try:
            import psutil
            partitions = psutil.disk_partitions()
            disk_info['partitions'] = []
            for partition in partitions:
                partition_info = {}
                partition_info['device'] = partition.device
                partition_info['mountpoint'] = partition.mountpoint
                partition_info['fstype'] = partition.fstype
                partition_info['opts'] = partition.opts
                usage = psutil.disk_usage(partition.mountpoint)
                partition_info['total'] = usage.total
                partition_info['used'] = usage.used
                partition_info['free'] = usage.free
                partition_info['percent'] = usage.percent
                disk_info['partitions'].append(partition_info)
        except Exception as e:
            disk_info['error'] = str(e)
        return disk_info

    def check_network(self):
        """检查网络状态"""
        network_info = {}
        try:
            import psutil
            if_addrs = psutil.net_if_addrs()
            if_stats = psutil.net_if_stats()
            network_info['interfaces'] = []
            for interface, addrs in if_addrs.items():
                interface_info = {}
                interface_info['name'] = interface
                interface_info['addresses'] = [{'address': addr.address, 'netmask': addr.netmask} for addr in addrs]
                if interface in if_stats:
                    stats = if_stats[interface]
                    interface_info['is_up'] = stats.isup
                    interface_info['speed'] = stats.speed
                network_info['interfaces'].append(interface_info)
        except Exception as e:
            network_info['error'] = str(e)
        return network_info

    def analyze_results(self, results):
        """分析诊断结果"""
        # 简单示例：如果内存使用率超过80%，则建议增加内存
        if results['memory']['percent'] > 80:
            self.repair_suggestions['memory'] = "内存使用率较高，建议增加内存或关闭一些应用"
        return self.repair_suggestions

    def auto_repair(self, suggestions):
        """自动修复"""
        actions = []
        for key, value in suggestions.items():
            if key == 'memory':
                actions.append("关闭一些应用以释放内存")
        return actions

    def generate_detailed_report(self, results, suggestions):
        """生成详细报告"""
        report = "系统诊断详细报告\n"
        report += "="*30 + "\n"
        report += "诊断结果:\n"
        for key, value in results.items():
            report += f"{key}: {value}\n"
        report += "修复建议:\n"
        for key, value in suggestions.items():
            report += f"{key}: {value}\n"
        return report

class BuildSystem:
    """自动化构建系统类"""
    def __init__(self, version, install_path, tool="gstreamer"):
        self.version = version
        self.install_path = install_path
        self.tool = tool

    def download_tool(self):
        """下载工具"""
        try:
            os.makedirs(self.install_path, exist_ok=True)
            url = f"https://example.com/{self.tool}/releases/download/v{self.version}/{self.tool}-{self.version}-windows-x64.zip"
            response = requests.get(url, stream=True)
            total_size = int(response.headers.get('content-length', 0))
            progress_bar = DownloadProgressBar(total_size)
            with open(os.path.join(self.install_path, f"{self.tool}.zip"), "wb") as file:
                for data in response.iter_content(chunk_size=4096):
                    file.write(data)
                    progress_bar.update(file.tell())
            print(f"\n{self.tool} {self.version} 下载完成")
        except Exception as e:
            print(f"下载失败: {e}")

    def install_tool(self):
        """安装工具"""
        try:
            with zipfile.ZipFile(os.path.join(self.install_path, f"{self.tool}.zip"), 'r') as zip_ref:
                zip_ref.extractall(self.install_path)
            print(f"{self.tool} {self.version} 安装完成")
        except Exception as e:
            print(f"安装失败: {e}")

    def build_project(self):
        """构建项目"""
        try:
            subprocess.run(["cmake", "."], check=True)
            subprocess.run(["cmake", "--build", "."], check=True)
            print("项目构建完成")
        except Exception as e:
            print(f"构建失败: {e}")

    def run(self):
        """运行整个构建流程"""
        self.download_tool()
        self.install_tool()
        self.build_project()

def run_system_diagnostics():
    """运行系统诊断"""
    print("\n🔧 系统诊断")
    print("-" * 30)
    try:
        diagnostics = SystemDiagnostic()
        results = diagnostics.run_diagnostics()
        print("系统诊断完成")
    except Exception as e:
        print(f"系统诊断出错: {e}")

def run_network_diagnostics():
    """运行网络诊断"""
    print("\n🌐 网络诊断")
    print("-" * 30)
    try:
        network_diag = NetworkDiagnostic()
        if network_diag.ping():
            print("网络连接正常")
        else:
            print("网络连接异常")
    except Exception as e:
        print(f"网络诊断出错: {e}")

def run_security_scan():
    """运行安全扫描"""
    print("\n🛡️ 安全扫描")
    print("-" * 30)
    try:
        scanner = SecurityScanner()
        result = scanner.scan()
        if result:
            print("安全扫描完成")
        else:
            print("安全扫描失败")
    except Exception as e:
        print(f"安全扫描出错: {e}")

def view_logs():
    """查看日志"""
    print("\n📝 日志查看")
    print("-" * 30)
    try:
        log_viewer = LogViewer()
        log_viewer.display_logs()
    except Exception as e:
        print(f"日志查看出错: {e}")

def monitor_system():
    """监控系统"""
    print("\n📈 系统监控")
    print("-" * 30)
    try:
        monitor = SystemMonitor()
        monitor.start_monitoring()
    except Exception as e:
        print(f"系统监控出错: {e}")

def manage_cloud():
    """管理云资源"""
    print("\n☁️ 云资源管理")
    print("-" * 30)
    try:
        # 创建云管理实例
        cloud_manager = CloudManager()
        # 这里可以添加云资源管理的具体功能
        print("云资源管理功能占位")
    except Exception as e:
        print(f"❌ 云资源管理出错: {e}")

def run_ui_test():
    """运行UI测试"""
    print("\n🔍 UI自动化测试")
    print("-" * 30)
    try:
        # 创建UI测试实例
        ui_tester = UITesting()
        result = ui_tester.run_test("sample_test")
        if result:
            print("✅ UI测试执行完成")
        else:
            print("❌ UI测试执行失败")
    except Exception as e:
        print(f"❌ UI测试执行出错: {e}")

def view_stock_data():
    """查看股票数据"""
    print("\n📊 股票数据查看")
    print("-" * 30)
    try:
        stock_viewer = StockViewer()
        stock_viewer.display()
    except Exception as e:
        print(f"股票数据查看出错: {e}")

def run_test_framework():
    """运行测试框架"""
    print("\n🧪 测试框架")
    print("-" * 30)
    
    try:
        # 创建测试框架实例
        framework = TestFramework(".")
        
        # 发现测试用例
        print("🔍 发现测试用例...")
        test_suites = framework.discover_unit_tests()
        
        if not test_suites:
            print("⚠️ 未发现测试用例")
            return
        
        # 询问用户选择操作
        print("\n请选择操作:")
        print("1. 运行测试")
        print("2. 分析测试覆盖率")
        
        sub_choice = input("请选择 (1-2): ").strip()
        
        if sub_choice == "1":
            # 运行测试
            executor = TestExecutor()
            result = executor.run_unit_tests(test_suites)
            
            if result:
                print(f"✅ 测试执行完成，共运行 {result.testsRun} 个测试")
            else:
                print("❌ 测试执行失败")
                
        elif sub_choice == "2":
            # 分析测试覆盖率
            print("📊 分析测试覆盖率...")
            omit_patterns = ["*/test_*", "*/__init__.py", "*/run_tests.py"]
            
            coverage_result = framework.analyze_coverage(
                test_suites,
                source_dir=".",
                omit_patterns=omit_patterns,
                report_format="text"
            )
            
            if coverage_result:
                stats = coverage_result.get("stats")
                if stats:
                    print(f"📈 覆盖率统计:")
                    print(f"  总文件数: {stats['files_count']}")
                    print(f"  总行数: {stats['total_lines']}")
                    print(f"  覆盖行数: {stats['covered_lines']}")
                    print(f"  覆盖率: {stats['coverage_percent']:.2f}%")
            else:
                print("❌ 覆盖率分析失败")
        else:
            print("无效选择")
            
    except Exception as e:
        print(f"❌ 运行测试框架时出错: {e}")

def run_coverage_analysis():
    """运行覆盖率分析"""
    print("\n📊 测试覆盖率分析")
    print("-" * 30)
    
    try:
        # 创建测试框架实例
        framework = TestFramework(".")
        
        # 发现测试用例
        print("🔍 发现测试用例...")
        test_suites = framework.discover_unit_tests()
        
        if not test_suites:
            print("⚠️ 未发现测试用例")
            return
        
        # 创建测试执行器
        executor = TestExecutor()
        
        # 运行带覆盖率的测试
        print("🚀 运行带覆盖率的测试...")
        omit_patterns = ["*/test_*", "*/__init__.py", "*/run_tests.py"]
        
        coverage_result = executor.run_tests_with_coverage(
            test_suites,
            source_dir=".",
            omit_patterns=omit_patterns,
            report_format="text"
        )
        
        if coverage_result and coverage_result.get("result"):
            stats = coverage_result.get("stats")
            if stats:
                print(f"📈 覆盖率统计:")
                print(f"  总文件数: {stats['files_count']}")
                print(f"  总行数: {stats['total_lines']}")
                print(f"  覆盖行数: {stats['covered_lines']}")
                print(f"  覆盖率: {stats['coverage_percent']:.2f}%")
                
                # 询问是否生成HTML报告
                generate_html = input("\n是否生成HTML报告? (y/n): ").strip().lower()
                if generate_html == 'y':
                    print("🌐 生成HTML报告...")
                    html_result = executor.run_tests_with_coverage(
                        test_suites,
                        source_dir=".",
                        omit_patterns=omit_patterns,
                        report_format="html"
                    )
                    
                    if html_result and html_result.get("report"):
                        print(f"✅ HTML报告已生成: {html_result['report']}")
                    else:
                        print("❌ HTML报告生成失败")
        else:
            print("❌ 覆盖率分析失败")
            
    except Exception as e:
        print(f"❌ 运行覆盖率分析时出错: {e}")

def run_tests():
    """运行所有测试"""
    print("\n🧪 运行所有测试")
    print("-" * 30)
    try:
        # 导入并运行测试
        import subprocess
        import sys
        result = subprocess.run([sys.executable, "run_all_tests.py"], 
                              capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("错误输出:")
            print(result.stderr)
            
        if result.returncode == 0:
            print("✅ 所有测试通过!")
        else:
            print("❌ 部分测试失败!")
            
    except Exception as e:
        print(f"❌ 运行测试时出错: {e}")

def main():
    """主函数"""
    while True:
        print("\n" + "="*60)
        print("欢迎使用统一工作台 v1.0")
        print("="*60)
        print("1. 系统诊断")
        print("2. 网络诊断")
        print("3. 安全扫描")
        print("4. 日志查看")
        print("5. 系统监控")
        print("6. 云资源管理")
        print("7. UI自动化测试")
        print("8. 股票数据查看")
        print("9. 组件安装")
        print("10. 编程语言环境管理")
        print("11. 学习工具安装")
        print("12. 开源库安装")
        print("13. 工具安装")
        print("14. 游戏项目安装")
        print("15. 测试框架")
        print("16. 测试覆盖率分析")
        print("17. 运行所有测试")
        print("0. 退出")
        print("-"*60)
        
        choice = input("请选择功能 (0-17): ").strip()
        
        if choice == "0":
            print("感谢使用统一工作台，再见！")
            break
        elif choice == "1":
            run_system_diagnostics()
        elif choice == "2":
            run_network_diagnostics()
        elif choice == "3":
            run_security_scan()
        elif choice == "4":
            view_logs()
        elif choice == "5":
            monitor_system()
        elif choice == "6":
            manage_cloud()
        elif choice == "7":
            run_ui_test()
        elif choice == "8":
            view_stock_data()
        elif choice == "9":
            install_components()
        elif choice == "10":
            manage_languages()
        elif choice == "11":
            install_learn_tools()
        elif choice == "12":
            install_libraries()
        elif choice == "13":
            install_tools()
        elif choice == "14":
            install_games()
        elif choice == "15":
            run_test_framework()
        elif choice == "16":
            run_coverage_analysis()
        elif choice == "17":
            run_tests()
        else:
            print("无效选择，请重新输入！")

if __name__ == "__main__":
    main()
