#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
调试覆盖率分析器的脚本
用于诊断和修复覆盖率分析中的问题
"""

import sys
import os
import unittest
import logging

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 设置日志
logging.basicConfig(level=logging.DEBUG)

def test_coverage_analyzer():
    """测试覆盖率分析器"""
    from auto_test.coverage_analyzer import CoverageAnalyzer
    
    # 创建一个简单的测试套件
    class SimpleTest(unittest.TestCase):
        def test_example(self):
            self.assertEqual(1 + 1, 2)
    
    # 创建测试套件
    suite = unittest.TestSuite()
    suite.addTest(SimpleTest('test_example'))
    
    # 创建覆盖率分析器
    analyzer = CoverageAnalyzer(source_dir=".", omit_patterns=["*/test_*"])
    
    # 尝试运行测试并收集覆盖率数据
    print("开始运行测试并收集覆盖率数据...")
    cov = analyzer.run_test_with_coverage(suite)
    
    if cov:
        print("覆盖率数据收集成功")
        # 尝试生成报告
        try:
            report = analyzer.generate_report("text")
            print("生成报告成功")
            print("报告内容:", report)
        except Exception as e:
            print(f"生成报告时出错: {e}")
        
        # 尝试获取统计信息
        try:
            stats = analyzer.get_coverage_stats()
            print("获取统计信息成功")
            print("统计信息:", stats)
        except Exception as e:
            print(f"获取统计信息时出错: {e}")
    else:
        print("覆盖率数据收集失败")

if __name__ == "__main__":
    test_coverage_analyzer()