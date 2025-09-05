"""文件管理模块，包含查看下载目录等功能"""

import os
import sys
import traceback
from pathlib import Path
from colorama import Fore, Style
def safe_decode(path_bytes):
    """安全解码文件名，支持中文和特殊字符"""
    try:
        # 尝试使用系统默认编码解码
        return path_bytes.decode(sys.getfilesystemencoding())
    except UnicodeDecodeError:
        try:
            # 备用UTF-8解码
            return path_bytes.decode('utf-8')
        except UnicodeDecodeError:
            # 最后尝试忽略错误
            return path_bytes.decode('utf-8', errors='ignore')

def list_files():
    """列出当前目录文件，增强中文路径支持"""
    print("\n📁 文件管理模块")
    print("="*50)
    print("\n当前目录: ", os.getcwd())
    print("\n文件列表:")
    try:
        for item in os.listdir(b'.'):
            try:
                # 使用安全解码方法
                decoded_item = safe_decode(item)
                full_path = os.path.join('.', decoded_item)
                
                if os.path.isdir(full_path):
                    print(f"[DIR]  {decoded_item}")
                else:
                    size = os.path.getsize(full_path)
                    print(f"{size:10d}  {decoded_item}")
            except Exception as e:
                print(f"⚠️ 解码错误: {item} - {str(e)}")
    except Exception as e:
        print(f"❌ 发生错误: {str(e)}")
        traceback.print_exc()

def main():
    """文件管理模块主程序"""
    list_files()
    input("\n按任意键返回主菜单...")

def show_download_dir():
    """显示下载目录内容"""
    print("\n📁 下载目录内容:")
    
    # 获取当前工作目录下的downloads文件夹
    download_dir = Path.cwd() / "downloads"
    
    if not download_dir.exists():
        print(f"{Fore.YELLOW}⚠️ 下载目录不存在，正在创建...")
        download_dir.mkdir(parents=True)
    
    try:
        # 获取目录内容
        contents = os.listdir(download_dir)
        
        if not contents:
            print(f"{Fore.CYAN}📂 目录为空")
        else:
            print(f"{Fore.CYAN}📂 文件和文件夹:")
            for item in contents:
                item_path = download_dir / item
                
                # 显示文件类型
                if item_path.is_dir():
                    print(f"{Fore.BLUE}📁 {item}/")
                else:
                    print(f"{Fore.GREEN}📄 {item}")
    except Exception as e:
        print(f"{Fore.RED}❌ 无法读取目录: {e}")
    
    print(Style.RESET_ALL)
