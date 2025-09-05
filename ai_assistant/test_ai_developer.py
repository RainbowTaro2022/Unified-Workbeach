"""AI助手模块测试文件"""
import unittest
import logging
import tempfile
import os
from ai_assistant.ai_developer import CodeAnalyzer, SingletonPattern, FactoryPattern, ObserverPattern, PatternFactory

# 设置测试日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestDesignPatterns(unittest.TestCase):
    """设计模式测试类"""
    
    def test_singleton_pattern(self):
        """测试单例模式"""
        logger.info("测试单例模式...")
        singleton_pattern = SingletonPattern()
        code = singleton_pattern.get_code()
        self.assertIsNotNone(code)
        self.assertIn("class Singleton:", code)
        self.assertIn("__new__", code)
        
    def test_factory_pattern(self):
        """测试工厂模式"""
        logger.info("测试工厂模式...")
        factory_pattern = FactoryPattern()
        code = factory_pattern.get_code()
        self.assertIsNotNone(code)
        self.assertIn("class Dog:", code)
        self.assertIn("class Cat:", code)
        self.assertIn("AnimalFactory", code)
        
    def test_observer_pattern(self):
        """测试观察者模式"""
        logger.info("测试观察者模式...")
        observer_pattern = ObserverPattern()
        code = observer_pattern.get_code()
        self.assertIsNotNone(code)
        self.assertIn("class Subject:", code)
        self.assertIn("class Observer:", code)
        self.assertIn("attach", code)
        self.assertIn("notify", code)

class TestPatternFactory(unittest.TestCase):
    """设计模式工厂测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.factory = PatternFactory()
        
    def test_create_singleton_pattern(self):
        """测试创建单例模式"""
        logger.info("测试创建单例模式...")
        pattern = self.factory.create_pattern('singleton')
        self.assertIsInstance(pattern, SingletonPattern)
        
    def test_create_factory_pattern(self):
        """测试创建工厂模式"""
        logger.info("测试创建工厂模式...")
        pattern = self.factory.create_pattern('factory')
        self.assertIsInstance(pattern, FactoryPattern)
        
    def test_create_observer_pattern(self):
        """测试创建观察者模式"""
        logger.info("测试创建观察者模式...")
        pattern = self.factory.create_pattern('observer')
        self.assertIsInstance(pattern, ObserverPattern)
        
    def test_create_invalid_pattern(self):
        """测试创建无效模式"""
        logger.info("测试创建无效模式...")
        with self.assertRaises(ValueError):
            self.factory.create_pattern('invalid')

class TestCodeAnalyzer(unittest.TestCase):
    """代码分析器测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.analyzer = CodeAnalyzer()
        
    def test_init_code_analyzer(self):
        """测试初始化代码分析器"""
        logger.info("测试初始化代码分析器...")
        self.assertIsInstance(self.analyzer, CodeAnalyzer)
        # code_completer可能为None，取决于transformers库是否可用
        self.assertIsNotNone(self.analyzer.pattern_factory)
        
    def test_analyze_code_complexity(self):
        """测试代码复杂度分析"""
        logger.info("测试代码复杂度分析...")
        # 创建一个临时Python文件用于测试
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write("""
def simple_function():
    return 1

def complex_function():
    if True:
        for i in range(10):
            if i % 2:
                print(i)
    return 0
""")
            temp_file = f.name
            
        try:
            # 分析复杂度
            results = self.analyzer.analyze_code_complexity(temp_file)
            # 结果可能为None（取决于radon库是否可用）
            if results is not None:
                self.assertIsInstance(results, list)
        finally:
            # 清理临时文件
            os.unlink(temp_file)
            
    def test_generate_design_pattern(self):
        """测试生成设计模式代码"""
        logger.info("测试生成设计模式代码...")
        # 测试生成单例模式
        code = self.analyzer.generate_design_pattern('singleton')
        if code is not None:
            self.assertIn("class Singleton:", code)
            
        # 测试生成工厂模式
        code = self.analyzer.generate_design_pattern('factory')
        if code is not None:
            self.assertIn("class Dog:", code)
            
        # 测试生成观察者模式
        code = self.analyzer.generate_design_pattern('observer')
        if code is not None:
            self.assertIn("class Subject:", code)

if __name__ == '__main__':
    unittest.main()