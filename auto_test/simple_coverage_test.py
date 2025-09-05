#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的覆盖率测试脚本
用于测试覆盖率分析的基本功能
"""

import sys
import os
import unittest
import coverage

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_simple_coverage():
    """测试简单的覆盖率功能"""
    print("🚀 开始测试覆盖率功能...")
    
    # 创建覆盖率对象
    cov = coverage.Coverage()
    
    # 开始测量
    cov.start()
    
    # 创建一个简单的测试
    class SimpleTest(unittest.TestCase):
        def test_addition(self):
            self.assertEqual(1 + 1, 2)
            
        def test_subtraction(self):
            self.assertEqual(5 - 3, 2)
    
    # 创建测试套件
    suite = unittest.TestSuite()
    suite.addTest(SimpleTest('test_addition'))
    suite.addTest(SimpleTest('test_subtraction'))
    
    # 运行测试
    print("🧪 正在运行测试...")
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 停止测量
    cov.stop()
    
    # 保存数据
    cov.save()
    
    # 生成报告
    print("\n📊 覆盖率报告:")
    cov.report()
    
    # 获取统计信息
    try:
        data = cov.get_data()
        print(f"\n📈 统计信息:")
        print(f"测量的文件数: {len(data.measured_files())}")
        
        total_lines = 0
        covered_lines = 0
        
        for filename in data.measured_files():
            try:
                executed_lines = data.lines(filename)
                if executed_lines:
                    covered_lines += len(executed_lines)
                    total_lines += len(executed_lines)  # 简化处理
            except Exception as e:
                print(f"处理文件 {filename} 时出错: {e}")
        
        if total_lines > 0:
            coverage_percent = (covered_lines / total_lines) * 100
            print(f"总行数: {total_lines}")
            print(f"覆盖行数: {covered_lines}")
            print(f"覆盖率: {coverage_percent:.2f}%")
    except Exception as e:
        print(f"获取统计信息时出错: {e}")

if __name__ == "__main__":
    test_simple_coverage()