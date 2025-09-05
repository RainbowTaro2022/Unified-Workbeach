"""
自动化测试模块
包含单元测试、接口测试、性能测试和覆盖率分析功能
"""

from .test_framework import TestFramework
from .test_executor import TestExecutor
from .ui_testing import UITesting, run_ui_tests
from .coverage_analyzer import CoverageAnalyzer

__all__ = [
    'TestFramework',
    'TestExecutor', 
    'UITesting',
    'run_ui_tests',
    'CoverageAnalyzer'
]