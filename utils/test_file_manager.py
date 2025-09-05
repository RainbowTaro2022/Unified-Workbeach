"""文件管理模块测试文件"""
import unittest
import tempfile
import os
import sys
from pathlib import Path
from utils.file_manager import safe_decode, list_files, show_download_dir

class TestFileManager(unittest.TestCase):
    """文件管理模块测试类"""
    
    def test_safe_decode(self):
        """测试安全解码功能"""
        # 测试ASCII字符串
        ascii_bytes = b"hello.txt"
        decoded = safe_decode(ascii_bytes)
        self.assertEqual(decoded, "hello.txt")
        
        # 测试UTF-8字符串
        utf8_bytes = "测试文件.txt".encode('utf-8')
        decoded = safe_decode(utf8_bytes)
        self.assertEqual(decoded, "测试文件.txt")
        
        # 测试系统编码
        sys_encoding = sys.getfilesystemencoding()
        sys_bytes = "系统文件.txt".encode(sys_encoding)
        decoded = safe_decode(sys_bytes)
        self.assertEqual(decoded, "系统文件.txt")
        
    def test_list_files(self):
        """测试列出文件功能"""
        # 由于list_files函数直接打印到控制台，我们主要测试它不会抛出异常
        try:
            list_files()
            # 如果没有异常，则测试通过
            self.assertTrue(True)
        except Exception as e:
            self.fail(f"list_files函数抛出异常: {e}")
            
    def test_show_download_dir(self):
        """测试显示下载目录功能"""
        # 由于show_download_dir函数直接打印到控制台，我们主要测试它不会抛出异常
        try:
            show_download_dir()
            # 如果没有异常，则测试通过
            self.assertTrue(True)
        except Exception as e:
            self.fail(f"show_download_dir函数抛出异常: {e}")
            
    def test_download_dir_creation(self):
        """测试下载目录自动创建功能"""
        # 创建临时目录用于测试
        with tempfile.TemporaryDirectory() as temp_dir:
            original_cwd = os.getcwd()
            try:
                # 切换到临时目录
                os.chdir(temp_dir)
                
                # 确保downloads目录不存在
                download_dir = Path("downloads")
                if download_dir.exists():
                    download_dir.rmdir()
                    
                # 调用函数，应该自动创建downloads目录
                show_download_dir()
                
                # 检查目录是否已创建
                self.assertTrue(download_dir.exists())
                self.assertTrue(download_dir.is_dir())
                
            finally:
                # 恢复原始工作目录
                os.chdir(original_cwd)

if __name__ == '__main__':
    unittest.main()