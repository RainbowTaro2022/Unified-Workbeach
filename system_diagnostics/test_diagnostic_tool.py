"""系统诊断工具模块测试文件"""
import unittest
import sys
from unittest.mock import patch, MagicMock
from system_diagnostics.diagnostic_tool import is_admin, check_dependency, auto_fix_high_cpu, auto_clean_disk

class TestDiagnosticTool(unittest.TestCase):
    """系统诊断工具测试类"""
    
    @patch('system_diagnostics.diagnostic_tool.ctypes.windll.shell32.IsUserAnAdmin')
    def test_is_admin(self, mock_is_user_admin):
        """测试管理员权限检查功能"""
        # 测试管理员权限返回True的情况
        mock_is_user_admin.return_value = 1  # Windows API返回1表示True
        result = is_admin()
        self.assertTrue(result)  # 应该返回True（布尔值）
        
        # 测试管理员权限返回False的情况
        mock_is_user_admin.return_value = 0  # Windows API返回0表示False
        result = is_admin()
        self.assertFalse(result)  # 应该返回False
        
        # 测试异常情况
        mock_is_user_admin.side_effect = Exception("API调用失败")
        result = is_admin()
        self.assertFalse(result)  # 异常时应返回False
        
    def test_check_dependency(self):
        """测试依赖检查功能"""
        # 测试存在的模块
        result = check_dependency('os', '操作系统接口', 'built-in')
        self.assertTrue(result)
        
        # 测试不存在的模块
        result = check_dependency('nonexistent_module_xyz', '不存在的模块', 'pip install nonexistent_module_xyz')
        self.assertFalse(result)
        
    @patch('system_diagnostics.diagnostic_tool.psutil.process_iter')
    def test_auto_fix_high_cpu(self, mock_process_iter):
        """测试自动修复高CPU使用率功能"""
        # 由于auto_fix_high_cpu函数需要用户输入和系统进程，我们使用mock进行测试
        try:
            # 模拟进程迭代器返回
            mock_proc = MagicMock()
            mock_proc.info = {'pid': 1234, 'name': 'test_process', 'cpu_percent': 60}
            mock_process_iter.return_value = [mock_proc]
            
            # 模拟用户输入
            with patch('builtins.input', return_value='n'):  # 模拟用户选择不终止进程
                auto_fix_high_cpu()
                
            # 验证mock被正确调用
            mock_process_iter.assert_called_once()
            
        except Exception as e:
            self.fail(f"auto_fix_high_cpu函数抛出异常: {e}")
            
    @patch('system_diagnostics.diagnostic_tool.os.getenv')
    @patch('system_diagnostics.diagnostic_tool.os.path.exists')
    def test_auto_clean_disk(self, mock_exists, mock_getenv):
        """测试自动清理磁盘功能"""
        # 由于auto_clean_disk函数需要用户输入和文件系统访问，我们使用mock进行测试
        try:
            # 模拟环境变量和路径存在
            mock_getenv.return_value = '/tmp'
            mock_exists.return_value = True
            
            # 模拟用户输入
            with patch('builtins.input', return_value='n'):  # 模拟用户选择不清理文件
                auto_clean_disk()
                
            # 验证mock被正确调用
            mock_getenv.assert_called_with('TEMP')
            mock_exists.assert_called_with('/tmp')
            
        except Exception as e:
            self.fail(f"auto_clean_disk函数抛出异常: {e}")

if __name__ == '__main__':
    unittest.main()