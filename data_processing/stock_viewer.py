import random

class StockViewer:
    def get_stock_price(self, symbol='AAPL'):
        """获取股票价格（模拟）"""
        # 模拟API调用
        base_price = {
            'AAPL': 150.0,
            'GOOGL': 2800.0,
            'MSFT': 300.0,
            'AMZN': 3500.0
        }
        
        # 模拟市场波动 ±5%
        volatility = random.uniform(-0.05, 0.05)
        price = base_price.get(symbol, 0) * (1 + volatility)
        return {
            'symbol': symbol,
            'price': round(price, 2),
            'change_percent': round(volatility * 100, 2)
        }

    def display_stock_info(self, symbol='AAPL'):
        """显示股票信息"""
        data = self.get_stock_price(symbol)
        print(f"\n=== {data['symbol']} 股票行情 ===")
        print(f"当前价格: ${data['price']}")
        print(f"涨跌幅: {data['change_percent']}%")