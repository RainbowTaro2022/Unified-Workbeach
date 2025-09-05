# 自动化测试框架

自动化测试框架提供了完整的测试解决方案，包括单元测试、接口测试、性能测试和测试覆盖率分析。

## 功能模块

### 1. 测试框架 (test_framework.py)
核心测试框架，提供测试发现和执行功能。

主要功能：
- 自动发现单元测试用例
- 生成接口测试用例
- 运行性能压力测试
- 分析测试覆盖率

### 2. 测试执行器 (test_executor.py)
负责测试用例的具体执行和结果收集。

主要功能：
- 运行单元测试套件
- 运行Locust性能测试
- 运行带覆盖率分析的测试

### 3. UI测试 (ui_testing.py)
基于Selenium和PyTest的浏览器自动化测试框架。

### 4. 覆盖率分析器 (coverage_analyzer.py)
基于coverage.py库实现测试覆盖率统计和分析功能。

主要功能：
- 开始/停止覆盖率测量
- 运行测试并收集覆盖率数据
- 生成多种格式的覆盖率报告（文本、HTML、XML）
- 获取覆盖率统计信息

## 使用示例

### 基本测试执行
```python
from auto_test.test_framework import TestFramework
from auto_test.test_executor import TestExecutor

# 创建测试框架实例
framework = TestFramework(".")

# 发现测试用例
test_suites = framework.discover_unit_tests()

# 使用测试执行器运行测试
executor = TestExecutor()
result = executor.run_unit_tests(test_suites)
```

### 覆盖率分析
```python
from auto_test.test_framework import TestFramework
from auto_test.test_executor import TestExecutor

# 创建测试框架实例
framework = TestFramework(".")

# 发现测试用例
test_suites = framework.discover_unit_tests()

# 方法1: 使用测试执行器运行带覆盖率的测试
executor = TestExecutor()
coverage_result = executor.run_tests_with_coverage(
    test_suites,
    source_dir=".",
    omit_patterns=["*/test_*", "*/__init__.py"],
    report_format="text"
)

# 方法2: 使用测试框架分析覆盖率
coverage_analysis = framework.analyze_coverage(
    test_suites,
    source_dir=".",
    omit_patterns=["*/test_*", "*/__init__.py"],
    report_format="html"
)
```

## 报告格式

覆盖率分析支持以下报告格式：
1. **text** - 文本格式报告，直接输出到控制台
2. **html** - HTML格式报告，生成可视化网页报告
3. **xml** - XML格式报告，便于与其他工具集成

## 配置选项

### source_dir
指定要分析覆盖率的源代码目录，默认为当前目录(".")。

### omit_patterns
指定要排除的文件模式列表，例如：
```python
omit_patterns = [
    "*/test_*",           # 排除测试文件
    "*/__init__.py",      # 排除初始化文件
    "*/venv/*",           # 排除虚拟环境目录
    "*/node_modules/*"    # 排除Node模块目录
]
```

## 最佳实践

1. **测试用例组织**：按照功能模块组织测试用例，文件名以`test_`开头
2. **覆盖率目标**：建议设定合理的覆盖率目标（如80%以上）
3. **排除无关文件**：使用omit_patterns排除不需要分析的文件
4. **定期分析**：定期运行覆盖率分析，持续改进测试质量
5. **报告保存**：将HTML报告保存到版本控制系统之外的位置

## 故障排除

### 常见问题

1. **'NoneType' object is not callable**：检查测试套件是否正确构建
2. **语法错误**：确保被测文件都是有效的Python源文件
3. **覆盖率数据为空**：确认测试确实执行了相关代码
4. **权限问题**：确保有足够权限读取源文件和写入报告

### 调试建议

1. 从简单的测试用例开始，逐步扩展到完整测试套件
2. 使用最小化示例验证功能是否正常工作
3. 检查日志输出，定位具体错误信息
4. 确保测试框架和覆盖率分析器的版本兼容性