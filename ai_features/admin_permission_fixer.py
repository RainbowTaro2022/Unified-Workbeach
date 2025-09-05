import logging
import sys
import os
import ctypes

# 初始化日志记录器
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def check_admin_permissions():
    """检查当前是否具有管理员权限"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception as e:
        logger.error(f"权限检查失败: {str(e)}")
        return False

def require_admin():
    """如果缺少管理员权限则重新启动程序"""
    if not check_admin_permissions():
        print("⚠️ 需要管理员权限才能执行此操作")
        choice = input("是否以管理员身份重新启动? (y/n): ")
        if choice.lower() == 'y':
            ctypes.windll.shell32.ShellExecuteW(
                None, "runas", sys.executable, os.path.abspath(sys.argv[0]), None, 1)
            sys.exit()
        return False
    return True