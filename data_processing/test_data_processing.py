"""数据处理模块测试文件"""
import unittest
import random
from unittest.mock import patch
from data_processing.stock_viewer import StockViewer

class TestStockViewer(unittest.TestCase):
    """股票查看器测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.stock_viewer = StockViewer()
        
    def test_get_stock_price(self):
        """测试获取股票价格功能"""
        # 测试默认股票AAPL
        with patch('data_processing.stock_viewer.random.uniform', return_value=0.0):
            data = self.stock_viewer.get_stock_price()
            
        self.assertIsInstance(data, dict)
        self.assertEqual(data['symbol'], 'AAPL')
        self.assertEqual(data['price'], 150.0)  # 无波动时的价格
        self.assertEqual(data['change_percent'], 0.0)
        
        # 测试其他股票
        with patch('data_processing.stock_viewer.random.uniform', return_value=0.0):
            data = self.stock_viewer.get_stock_price('GOOGL')
            
        self.assertEqual(data['symbol'], 'GOOGL')
        self.assertEqual(data['price'], 2800.0)  # 无波动时的价格
        
        # 测试不存在的股票
        with patch('data_processing.stock_viewer.random.uniform', return_value=0.0):
            data = self.stock_viewer.get_stock_price('UNKNOWN')
            
        self.assertEqual(data['symbol'], 'UNKNOWN')
        self.assertEqual(data['price'], 0.0)  # 不存在股票的价格为0
        
    def test_get_stock_price_with_volatility(self):
        """测试带波动的股票价格获取"""
        # 模拟正波动
        with patch('data_processing.stock_viewer.random.uniform', return_value=0.05):
            data = self.stock_viewer.get_stock_price('AAPL')
            
        expected_price = 150.0 * 1.05  # 5% 正波动
        self.assertEqual(data['price'], round(expected_price, 2))
        self.assertEqual(data['change_percent'], 5.0)
        
        # 模拟负波动
        with patch('data_processing.stock_viewer.random.uniform', return_value=-0.03):
            data = self.stock_viewer.get_stock_price('AAPL')
            
        expected_price = 150.0 * 0.97  # 3% 负波动
        self.assertEqual(data['price'], round(expected_price, 2))
        self.assertEqual(data['change_percent'], -3.0)
        
    def test_display_stock_info(self):
        """测试显示股票信息功能"""
        # 由于display_stock_info函数直接打印到控制台，我们主要测试它不会抛出异常
        with patch('data_processing.stock_viewer.random.uniform', return_value=0.0):
            try:
                self.stock_viewer.display_stock_info('AAPL')
                # 如果没有异常，则测试通过
                self.assertTrue(True)
            except Exception as e:
                self.fail(f"display_stock_info函数抛出异常: {e}")

if __name__ == '__main__':
    unittest.main()