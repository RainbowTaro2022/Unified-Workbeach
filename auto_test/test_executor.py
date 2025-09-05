"""测试用例执行器"""
import logging
import subprocess
from datetime import datetime
import unittest

class TestExecutor:
    """测试用例执行管理器"""
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def run_unit_tests(self, test_suites):
        """运行单元测试套件"""
        try:
            if not test_suites:
                return False
            
            self.logger.info("🧪 开始运行单元测试...")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            result_file = f"test_results_{timestamp}.xml"
            
            # 使用unittest的TextTestRunner
            test_runner = unittest.TextTestRunner(verbosity=2)
            result = test_runner.run(test_suites)
            
            # 保存测试结果（示例）
            with open(result_file, 'w') as f:
                f.write(f"测试结果 - {datetime.now()}\n")
                f.write(f"总测试数: {result.testsRun}\n")
                f.write(f"成功数: {result.testsRun - len(result.errors) - len(result.failures)}\n")
                f.write(f"错误数: {len(result.errors)}\n")
                f.write(f"失败数: {len(result.failures)}\n")
                
                if result.errors:
                    f.write("\n错误详情:\n")
                    for test, traceback in result.errors:
                        f.write(f"{test}: {traceback}\n")
                        
                if result.failures:
                    f.write("\n失败详情:\n")
                    for test, traceback in result.failures:
                        f.write(f"{test}: {traceback}\n")
            
            self.logger.info(f"✅ 单元测试完成，结果已保存: {result_file}")
            return result
        except Exception as e:
            self.logger.error(f"❌ 单元测试失败: {str(e)}")
            return False

    def run_locust_test(self, locustfile, host, users=10, spawn_rate=5, run_time=60):
        """运行Locust性能测试"""
        try:
            self.logger.info(f"⚡ 运行压力测试: {locustfile}")
            # 示例：调用Locust CLI（实际应使用API集成）
            cmd = [
                'locust',
                '-f', locustfile,
                '--host', host,
                '--users', str(users),
                '--spawn-rate', str(spawn_rate),
                '--run-time', f"{run_time}s",
                '--headless',
                '--csv', f"performance_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0:
                self.logger.info("✅ 性能测试完成")
                return True
            else:
                self.logger.warning("⚠️ 性能测试未完全通过")
                return False
        except Exception as e:
            self.logger.error(f"❌ 压力测试失败: {str(e)}")
            return False

    def run_tests_with_coverage(self, test_suites, source_dir=".", omit_patterns=None, report_format="text"):
        """
        运行测试并生成覆盖率报告
        
        Args:
            test_suites: 测试套件
            source_dir: 源代码目录
            omit_patterns: 需要排除的文件模式
            report_format: 报告格式
            
        Returns:
            覆盖率分析结果
        """
        try:
            self.logger.info("🧪 开始运行带覆盖率分析的测试...")
            
            from auto_test.coverage_analyzer import CoverageAnalyzer
            
            # 创建覆盖率分析器
            analyzer = CoverageAnalyzer(source_dir=source_dir, omit_patterns=omit_patterns)
            
            # 运行测试并收集覆盖率数据
            cov = analyzer.run_test_with_coverage(test_suites)
            if not cov:
                self.logger.error("❌ 覆盖率数据收集失败")
                return False
            
            # 生成报告
            report = analyzer.generate_report(report_format)
            
            # 获取统计信息
            stats = analyzer.get_coverage_stats()
            if stats:
                self.logger.info(f"📈 总体覆盖率: {stats['coverage_percent']:.2f}% "
                               f"({stats['covered_lines']}/{stats['total_lines']} 行)")
                
                # 保存覆盖率统计到文件
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                coverage_file = f"coverage_stats_{timestamp}.txt"
                with open(coverage_file, 'w') as f:
                    f.write(f"覆盖率统计报告 - {datetime.now()}\n")
                    f.write(f"总文件数: {stats['files_count']}\n")
                    f.write(f"总行数: {stats['total_lines']}\n")
                    f.write(f"覆盖行数: {stats['covered_lines']}\n")
                    f.write(f"覆盖率: {stats['coverage_percent']:.2f}%\n")
            
            self.logger.info(f"✅ 带覆盖率的测试完成，报告已生成")
            return {
                "report": report,
                "stats": stats,
                "result": True
            }
        except Exception as e:
            self.logger.error(f"❌ 带覆盖率的测试运行失败: {str(e)}")
            return False