import os
import sys
import psutil
import platform
import socket
from datetime import datetime
import json
import subprocess
import time
import argparse
import colorama
from colorama import Fore, Style

# 添加缺失的导入
try:
    from dev_tools.compiler import check_wsl, check_bazel, check_cargo  # 修复未定义的check函数导入
except ImportError as e:
    print(f"⚠️ 警告：部分功能受限 - {str(e)}")
    check_wsl = None
    check_bazel = None
    check_cargo = None


def get_system_info():
    """获取系统详细硬件和网络信息"""
    info = {
        'system': {
            'os': f"{platform.system()} {platform.release()}",
            'version': platform.version(),
            'machine': platform.machine(),
            'processor': platform.processor(),
            'boot_time': datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S")
        },
        'cpu': {
            'physical_cores': psutil.cpu_count(logical=False),
            'total_cores': psutil.cpu_count(logical=True),
            'max_freq': f"{psutil.cpu_freq().max:.2f}MHz",
            'current_freq': f"{psutil.cpu_freq().current:.2f}MHz",
            'usage': f"{psutil.cpu_percent(interval=1)}%"
        },
        'memory': {
            'total': f"{psutil.virtual_memory().total / (1024**3):.2f}GB",
            'available': f"{psutil.virtual_memory().available / (1024**3):.2f}GB",
            'used': f"{psutil.virtual_memory().used / (1024**3):.2f}GB",
            'percent': f"{psutil.virtual_memory().percent}%"
        },
        'disk': [],
        'network': []
    }

    # 磁盘信息
    for partition in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            info['disk'].append({
                'device': partition.device,
                'mountpoint': partition.mountpoint,
                'fstype': partition.fstype,
                'total': f"{usage.total / (1024**3):.2f}GB",
                'used': f"{usage.used / (1024**3):.2f}GB",
                'free': f"{usage.free / (1024**3):.2f}GB",
                'percent': f"{usage.percent}%"
            })
        except PermissionError:
            continue

    # 网络信息
    for interface, addrs in psutil.net_if_addrs().items():
        ipv4 = []
        ipv6 = []
        mac = []
        for addr in addrs:
            if addr.family == socket.AF_INET:
                ipv4.append(addr.address)
            elif addr.family == socket.AF_INET6:
                ipv6.append(addr.address)
            elif addr.family == psutil.AF_LINK:
                mac.append(addr.address)
        
        info['network'].append({
            'interface': interface,
            'ipv4': ipv4,
            'ipv6': ipv6,
            'mac': mac,
            'stats': {
                'bytes_sent': f"{psutil.net_io_counters(pernic=True)[interface].bytes_sent / (1024**2):.2f}MB",
                'bytes_recv': f"{psutil.net_io_counters(pernic=True)[interface].bytes_recv / (1024**2):.2f}MB",
                'packets_sent': psutil.net_io_counters(pernic=True)[interface].packets_sent,
                'packets_recv': psutil.net_io_counters(pernic=True)[interface].packets_recv
            }
        })

    return info


def monitor_system(refresh_interval=5):
    """实时监控模式，按指定间隔刷新数据"""
    try:
        first_run = True
        while True:
            # 清屏（跨平台兼容）
            os.system('cls' if os.name == 'nt' else 'clear')
            
            if first_run:
                print("\n📊 实时系统监控")
                print("="*50)
                print(f"刷新间隔: {refresh_interval}秒")
                print("按 Ctrl+C 停止监控")
                first_run = False
            else:
                print("\n📊 实时系统监控 (更新中...)") 
            
            # 显示时间戳
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}]")
                
            # 获取并显示系统信息
            system_info = get_system_info()
            display_system_info(system_info)
            
            # 等待指定间隔
            time.sleep(refresh_interval)
    except KeyboardInterrupt:
        print("\n\n⏹️ 监控已停止")


def colored_bar(value, max_value, length=20, show_percentage=True):
    """生成带颜色的进度条"""
    # 处理百分比值
    if isinstance(value, str):
        if '%' in value:
            value = float(value.replace('%', ''))
        else:
            value = float(value)
    
    percent = value / max_value
    
    # 根据使用率选择颜色
    if percent < 0.7:
        color = Fore.GREEN
    elif percent < 0.9:
        color = Fore.YELLOW
    else:
        color = Fore.RED
        
    filled_length = int(length * percent)
    bar = color + '█' * filled_length + Fore.RESET + '░' * (length - filled_length)
    
    if show_percentage:
        return f"{bar} {Fore.CYAN}{value:.1f}%{Fore.RESET}"
    else:
        return bar

def display_system_info(info):
    """格式化显示系统信息"""
    # 初始化colorama（Windows需要）
    colorama.init()
    
    # 系统信息标题
    print(f"{Style.BRIGHT}🖥️ 系统信息{Style.RESET_ALL}")
    print("-"*40)
    print(f"操作系统: {info['system']['os']}")
    print(f"内核版本: {info['system']['version']}")
    print(f"启动时间: {info['system']['boot_time']}")
    
    # CPU信息
    print(f"\n{Style.BRIGHT}🧠 CPU状态{Style.RESET_ALL}")
    print("-"*40)
    print(f"核心数: 物理-{info['cpu']['physical_cores']} / 逻辑-{info['cpu']['total_cores']}")
    print(f"频率: {info['cpu']['current_freq']} / 最大 {info['cpu']['max_freq']}")
    print(f"使用率: {colored_bar(info['cpu']['usage'].strip('%'), 100)}")
    
    # 内存信息
    print(f"\n{Style.BRIGHT}💾 内存状态{Style.RESET_ALL}")
    print("-"*40)
    mem_percent = float(info['memory']['percent'].strip('%'))
    print(f"使用情况: {colored_bar(mem_percent, 100)}")
    print(f"容量: {info['memory']['used']} / {info['memory']['total']}")
    
    # 交换分区/虚拟内存信息
    swap = psutil.swap_memory()
    if swap.total > 0:
        print(f"\n📦 交换分区:")
        print(f"使用情况: {colored_bar(swap.percent, 100)}")
        print(f"容量: {swap.used / (1024**3):.2f}GB / {swap.total / (1024**3):.2f}GB")
    
    # 磁盘信息
    print(f"\n{Style.BRIGHT}💿 存储设备{Style.RESET_ALL}")
    print("-"*40)
    for disk in info['disk']:
        try:
            usage = float(disk['percent'].strip('%'))
            print(f"\n📁 {disk['mountpoint']} ({disk['device']})")
            print(f"类型: {disk['fstype']}")
            print(f"使用情况: {colored_bar(usage, 100)}")
            print(f"容量: {disk['used']} / {disk['total']}")
        except:
            continue
    
    # 网络信息
    print(f"\n{Style.BRIGHT}🌐 网络状态{Style.RESET_ALL}")
    print("-"*40)
    for net in info['network']:
        print(f"\n🔌 接口: {net['interface']}")
        if net['ipv4']:
            print(f"IPv4: {', '.join(net['ipv4'])}")
        if net['ipv6']:
            print(f"IPv6: {', '.join(net['ipv6'])[:40]}...")  # 限制长度避免显示混乱
        if net['mac']:
            print(f"MAC: {', '.join(net['mac'])}")
        
        # 数据统计
        def parse_bytes(byte_str):
            if 'MB' in byte_str:
                return float(byte_str.replace('MB', '')) * 1024 * 1024
            elif 'KB' in byte_str:
                return float(byte_str.replace('KB', '')) * 1024
            elif 'GB' in byte_str:
                return float(byte_str.replace('GB', '')) * 1024 * 1024 * 1024
            else:
                return float(byte_str.split()[0])
        
        sent = parse_bytes(net['stats']['bytes_sent'])
        recv = parse_bytes(net['stats']['bytes_recv'])
        total = (sent + recv) / (1024 * 1024)  # 转换为MB
        print(f"流量: ↑{net['stats']['bytes_sent']} ↓{net['stats']['bytes_recv']}")
        print(f"累计: {total:.2f}MB (本会话)")
        
    # 显示WSL状态
    if check_wsl and check_wsl():
        print(f"{Fore.GREEN}✅ WSL 已安装{Fore.RESET}")
    else:
        print(f"{Fore.RED}❌ WSL 未安装{Fore.RESET}")
    
    # 显示Bazel状态
    if check_bazel and check_bazel():
        print(f"{Fore.GREEN}✅ Bazel 已安装{Fore.RESET}")
    else:
        print(f"{Fore.RED}❌ Bazel 未安装{Fore.RESET}")
    
    # 显示Cargo状态
    if check_cargo and check_cargo():
        print(f"{Fore.GREEN}✅ Cargo 已安装{Fore.RESET}")
    else:
        print(f"{Fore.RED}❌ Cargo 未安装{Fore.RESET}")

    # 重置颜色
    print(Style.RESET_ALL)


def save_system_info(info):
    """保存系统信息到文件"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"system_info_{timestamp}.json"
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=4, ensure_ascii=False)
    return filename


def main():
    """系统信息监控主程序"""
    parser = argparse.ArgumentParser(description='系统信息监控工具')
    parser.add_argument('--realtime', '-r', type=int, nargs='?', const=5, default=None,
                        help='启用实时监控模式（可选参数：刷新间隔秒数，默认5秒）')
    args = parser.parse_args()
    
    if args.realtime is not None:
        monitor_system(args.realtime)
    else:
        # 单次运行模式
        system_info = get_system_info()
        display_system_info(system_info)
        
        # 保存到JSON文件
        filename = save_system_info(system_info)
        print(f"\n✅ 系统信息已保存到 {filename}")

if __name__ == "__main__":
    main()