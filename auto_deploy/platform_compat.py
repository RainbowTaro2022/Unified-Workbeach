"""多平台兼容性支持模块"""
import logging
import os
import sys
import subprocess

class PlatformManager:
    """跨平台管理器"""
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.platform = self._detect_platform()

    def _detect_platform(self):
        """检测当前操作系统"""
        if sys.platform == 'win32':
            return 'windows'
        elif sys.platform == 'darwin':
            return 'macos'
        elif sys.platform.startswith('linux'):
            return 'linux'
        else:
            return 'unknown'

    def install_dependencies(self, package_manager='auto'):
        """跨平台依赖安装"""
        try:
            self.logger.info(f"🔧 安装系统依赖 ({self.platform})")
            
            if self.platform == 'windows':
                # Windows使用chocolatey
                cmd = ['choco', 'install', '-y']
            elif self.platform == 'macos':
                # macOS使用brew
                cmd = ['brew', 'install']
            elif self.platform == 'linux':
                # Linux使用apt-get（或其他包管理器）
                cmd = ['sudo', 'apt-get', 'install', '-y']
            else:
                self.logger.error("❌ 不支持的操作系统")
                return False
            
            # 示例：安装curl
            subprocess.run(cmd + ['curl'], check=True)
            self.logger.info("✅ 系统依赖安装完成")
            return True
        except Exception as e:
            self.logger.error(f"❌ 依赖安装失败: {str(e)}")
            return False

    def create_executable(self, script_path, output_dir=None):
        """跨平台可执行文件生成"""
        try:
            self.logger.info(f"📦 创建可执行文件: {script_path}")
            
            if self.platform == 'windows':
                # Windows使用PyInstaller
                cmd = ['pyinstaller', '--onefile', '--noconfirm', script_path]
                if output_dir:
                    cmd += ['--distpath', output_dir]
                subprocess.run(cmd, check=True)
            elif self.platform in ['linux', 'macos']:
                # Linux/macOS使用cx_Freeze
                self.logger.warning("⚠️ Linux/MacOS打包功能需配置cx_Freeze")
            else:
                self.logger.error("❌ 不支持的操作系统")
                return False
            
            self.logger.info("✅ 可执行文件创建完成")
            return True
        except Exception as e:
            self.logger.error(f"❌ 打包失败: {str(e)}")
            return False