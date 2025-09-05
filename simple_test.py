#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的测试文件，用于测试自动化测试模块
"""

import unittest

class SimpleTest(unittest.TestCase):
    """简单测试类"""
    
    def test_addition(self):
        """测试加法"""
        self.assertEqual(1 + 1, 2)
        
    def test_subtraction(self):
        """测试减法"""
        self.assertEqual(5 - 3, 2)
        
    def test_multiplication(self):
        """测试乘法"""
        self.assertEqual(3 * 4, 12)

if __name__ == '__main__':
    unittest.main()