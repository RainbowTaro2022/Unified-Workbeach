#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动化测试运行脚本
用于演示和测试自动化测试模块的功能
"""

import sys
import os
import logging

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from auto_test.test_framework import TestFramework
from auto_test.test_executor import TestExecutor

def setup_logging():
    """设置日志配置"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

def main():
    """主函数"""
    setup_logging()
    
    print("🚀 启动自动化测试框架...")
    
    # 创建测试框架实例
    project_root = "."
    framework = TestFramework(project_root)
    
    # 发现测试用例
    print("\n🔍 正在发现测试用例...")
    test_suites = framework.discover_unit_tests()
    
    if not test_suites:
        print("❌ 未能发现任何测试用例")
        return
    
    test_count = test_suites.countTestCases()
    print(f"✅ 发现 {test_count} 个测试用例")
    
    # 使用测试执行器运行测试
    print("\n🧪 正在运行单元测试...")
    executor = TestExecutor()
    result = executor.run_unit_tests(test_suites)
    
    if result:
        print(f"✅ 单元测试完成 - 运行: {result.testsRun}, 错误: {len(result.errors)}, 失败: {len(result.failures)}")
    else:
        print("❌ 单元测试执行失败")
        return
    
    # 运行带覆盖率分析的测试
    print("\n📊 正在运行带覆盖率分析的测试...")
    omit_patterns = [
        "*/test_*",
        "*/__init__.py",
        "*/venv/*",
        "*/site-packages/*",
        "*/AI优化综合工具.py"  # 排除有语法错误的文件
    ]
    
    coverage_result = executor.run_tests_with_coverage(
        test_suites,
        source_dir=project_root,
        omit_patterns=omit_patterns,
        report_format="text"
    )
    
    if coverage_result and coverage_result.get("result"):
        stats = coverage_result.get("stats", {})
        if stats:
            print(f"✅ 覆盖率分析完成 - 覆盖率: {stats.get('coverage_percent', 0):.2f}% "
                  f"({stats.get('covered_lines', 0)}/{stats.get('total_lines', 0)} 行)")
    else:
        print("❌ 覆盖率分析执行失败")

if __name__ == "__main__":
    main()