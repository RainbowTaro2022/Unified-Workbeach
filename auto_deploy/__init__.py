"""自动化部署工具包初始化文件"""

# 初始化日志配置
import logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

__version__ = "1.1.0"  # 版本升级，新增测试/AI辅助/环境管理功能