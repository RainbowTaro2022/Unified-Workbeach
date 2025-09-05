import os
import sys
import subprocess
import requests
import socket
import time
import json
import traceback
from datetime import datetime
import argparse
import csv
import platform
def ping_test(host):
    """执行ping测试并返回结果"""
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '4', host]
    
    try:
        output = subprocess.check_output(command, stderr=subprocess.STDOUT, universal_newlines=True)
        return {
            'success': True,
            'output': output
        }
    except subprocess.CalledProcessError as e:
        return {
            'success': False,
            'error': str(e),
            'output': e.output
        }

def http_test(url):
    """执行HTTP测试并返回详细响应信息"""
    try:
        if not url or not url.startswith(('http://', 'https://')):
            return {
                'success': False,
                'error': '无效的URL格式，必须以http://或https://开头'
            }
            
        start_time = time.time()
        response = requests.get(url, timeout=10)
        end_time = time.time()
        
        return {
            'success': True,
            'url': url,
            'status_code': response.status_code,
            'reason': response.reason,
            'elapsed': f"{(end_time - start_time)*1000:.2f}ms",
            'headers': dict(response.headers),
            'content_length': len(response.content),
            'encoding': response.encoding,
            'history': [str(r) for r in response.history]
        }
    except requests.exceptions.RequestException as e:
        return {
            'success': False,
            'error': str(e)
        }

def traceroute_test(host):
    """执行traceroute测试（Windows使用tracert）"""
    if platform.system().lower() == 'windows':
        command = ['tracert', host]
    else:
        command = ['traceroute', host]
    
    try:
        output = subprocess.check_output(command, stderr=subprocess.STDOUT, universal_newlines=True)
        return {
            'success': True,
            'output': output
        }
    except subprocess.CalledProcessError as e:
        return {
            'success': False,
            'error': str(e),
            'output': e.output
        }

def dns_lookup(host):
    """执行DNS解析测试"""
    try:
        ip_address = socket.gethostbyname(host)
        return {
            'success': True,
            'host': host,
            'ip': ip_address
        }
    except socket.gaierror as e:
        return {
            'success': False,
            'error': str(e)
        }

def save_test_result(result, test_type):
    """保存测试结果到文件"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # JSON格式保存
    json_filename = f"network_test_{test_type}_{timestamp}.json"
    with open(json_filename, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=4, ensure_ascii=False)
    
    # CSV格式保存（处理嵌套数据）
    csv_filename = f"network_test_{test_type}_{timestamp}.csv"
    try:
        with open(csv_filename, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.writer(f)
            
            # 写入表头
            writer.writerow(['测试类型', '时间戳', '字段', '值'])
            
            # 递归写入数据
            def flatten_data(data, prefix=''):
                if isinstance(data, dict):
                    for key, value in data.items():
                        flatten_data(value, f"{prefix}.{key}" if prefix else key)
                elif isinstance(data, (list, tuple)):
                    for i, item in enumerate(data):
                        flatten_data(item, f"{prefix}[{i}]")
                else:
                    writer.writerow([test_type, timestamp, prefix, data])
            
            flatten_data(result)
            return json_filename, csv_filename
    except Exception as e:
        print(f"❌ CSV保存失败: {str(e)}")
        return json_filename, None

def main():
    """网络测试工具主程序"""
    print("\n🌐 网络测试工具")
    print("="*50)
    print("1. Ping测试")
    print("2. HTTP测试")
    print("3. Traceroute测试")
    print("4. DNS解析测试")
    print("5. 执行所有测试")
    print("6. 返回主菜单")
    
    choice = input("\n请选择测试类型 (1-6): ")
    
    if choice == '6':
        return
    
    host = None
    url = None
    
    if choice in ['1', '3', '4']:
        host = input("请输入要测试的主机名或IP地址: ")
    elif choice == '2':
        url = input("请输入要测试的URL (包含http://或https://): ")
    
    result = None
    test_type = None
    
    try:
        if choice == '1':
            print(f"\n🔄 正在执行Ping测试到 {host}...\n")
            result = ping_test(host)
            test_type = "ping"
            print("\n✅ Ping测试完成")
            print("-"*40)
            print(result['output'])
            
        elif choice == '2':
            print(f"\n🔄 正在执行HTTP测试到 {url}...\n")
            result = http_test(url)
            test_type = "http"
            print("\n✅ HTTP测试完成")
            print("-"*40)
            print(f"状态码: {result['status_code']} {result['reason']}")
            print(f"响应时间: {result['elapsed']}")
            print(f"内容长度: {result['content_length']} 字节")
            print(f"编码: {result['encoding']}")
            
        elif choice == '3':
            print(f"\n🔄 正在执行Traceroute测试到 {host}...\n")
            result = traceroute_test(host)
            test_type = "traceroute"
            print("\n✅ Traceroute测试完成")
            print("-"*40)
            print(result['output'])
            
        elif choice == '4':
            print(f"\n🔄 正在执行DNS解析测试到 {host}...\n")
            result = dns_lookup(host)
            test_type = "dns"
            print("\n✅ DNS解析测试完成")
            print("-"*40)
            if result['success']:
                print(f"域名: {result['host']}")
                print(f"IP地址: {result['ip']}")
            else:
                print(f"❌ 解析失败: {result['error']}")
            
        elif choice == '5':
            host = input("请输入要测试的主机名或IP地址: ")
            print(f"\n🔄 正在执行所有网络测试到 {host}...")
            
            # Ping测试
            print("\n🔄 执行Ping测试...")
            ping_result = ping_test(host)
            
            # Traceroute测试
            print("\n🔄 执行Traceroute测试...")
            trace_result = traceroute_test(host)
            
            # DNS解析测试
            print("\n🔄 执行DNS解析测试...")
            dns_result = dns_lookup(host)
            
            result = {
                'ping': ping_result,
                'traceroute': trace_result,
                'dns': dns_result
            }
            test_type = "full"
            
            print("\n✅ 所有网络测试完成")
            print("-"*40)
            if ping_result['success']:
                print("Ping测试结果:")
                print(ping_result['output'])
            
            if trace_result['success']:
                print("\nTraceroute测试结果:")
                print(trace_result['output'])
            
            if dns_result['success']:
                print("\nDNS解析测试结果:")
                print(f"域名: {dns_result['host']}")
                print(f"IP地址: {dns_result['ip']}")
            
        # 保存测试结果
        if result and test_type:
            filename = save_test_result(result, test_type)
            print(f"\n📄 测试结果已保存到 {filename}")
            
    except Exception as e:
        print(f"❌ 发生错误: {str(e)}")
        traceback.print_exc()

if __name__ == "__main__":
    main()