"""测试覆盖率分析模块
基于coverage.py库实现测试覆盖率统计和分析功能
"""
import logging
import coverage
import unittest
import os
from typing import Optional, Dict, Any

class CoverageAnalyzer:
    """测试覆盖率分析器"""
    
    def __init__(self, source_dir: str = ".", omit_patterns: list = None):
        """
        初始化覆盖率分析器
        
        Args:
            source_dir: 源代码目录
            omit_patterns: 需要排除的文件模式列表
        """
        self.logger = logging.getLogger(__name__)
        self.source_dir = source_dir
        self.omit_patterns = omit_patterns or []
        self.cov = None
        
    def start_measurement(self):
        """开始覆盖率测量"""
        try:
            self.cov = coverage.Coverage(
                source=[self.source_dir],
                omit=self.omit_patterns
            )
            self.cov.start()
            self.logger.info("✅ 覆盖率测量已启动")
            return True
        except Exception as e:
            self.logger.error(f"❌ 启动覆盖率测量失败: {str(e)}")
            return False
    
    def stop_measurement(self):
        """停止覆盖率测量"""
        try:
            if self.cov:
                self.cov.stop()
                self.logger.info("⏹️ 覆盖率测量已停止")
                return True
            else:
                self.logger.warning("⚠️ 覆盖率测量未启动")
                return False
        except Exception as e:
            self.logger.error(f"❌ 停止覆盖率测量失败: {str(e)}")
            return False
    
    def run_test_with_coverage(self, test_suite: unittest.TestSuite) -> Optional[coverage.Coverage]:
        """
        运行测试并收集覆盖率数据
        
        Args:
            test_suite: 测试套件
            
        Returns:
            coverage.Coverage对象或None
        """
        try:
            # 启动覆盖率测量
            if not self.start_measurement():
                return None
                
            # 运行测试
            self.logger.info("🧪 正在运行测试并收集覆盖率数据...")
            runner = unittest.TextTestRunner(verbosity=2)
            # 运行测试并确保正确处理返回值
            result = runner.run(test_suite)
            self.logger.debug(f"测试运行结果: {result}")
            
            # 停止覆盖率测量
            self.stop_measurement()
            
            return self.cov
        except Exception as e:
            self.logger.error(f"❌ 运行测试并收集覆盖率时出错: {str(e)}")
            # 确保即使出错也停止覆盖率测量
            self.stop_measurement()
            return None
    
    def generate_report(self, output_format: str = "text") -> Optional[str]:
        """
        生成覆盖率报告
        
        Args:
            output_format: 报告格式 ("text", "html", "xml")
            
        Returns:
            生成的报告内容或路径
        """
        try:
            if not self.cov:
                self.logger.error("❌ 没有可用的覆盖率数据")
                return None
                
            timestamp = self._get_timestamp()
            
            if output_format == "text":
                # 生成文本报告
                self.logger.info("📄 生成文本格式覆盖率报告...")
                return self._generate_text_report()
                
            elif output_format == "html":
                # 生成HTML报告
                report_dir = f"coverage_report_{timestamp}"
                self.logger.info(f"🌐 生成HTML格式覆盖率报告到 {report_dir}...")
                return self._generate_html_report(report_dir)
                
            elif output_format == "xml":
                # 生成XML报告
                report_file = f"coverage_{timestamp}.xml"
                self.logger.info(f"📜 生成XML格式覆盖率报告到 {report_file}...")
                return self._generate_xml_report(report_file)
                
            else:
                self.logger.error(f"❌ 不支持的报告格式: {output_format}")
                return None
                
        except Exception as e:
            self.logger.error(f"❌ 生成覆盖率报告失败: {str(e)}")
            return None
    
    def _generate_text_report(self) -> Optional[str]:
        """生成文本格式报告"""
        try:
            # 直接返回报告而不是尝试捕获stdout
            import io
            from contextlib import redirect_stdout
            
            output = io.StringIO()
            with redirect_stdout(output):
                self.cov.report()
            report_content = output.getvalue()
            return report_content
        except Exception as e:
            self.logger.error(f"❌ 生成文本报告失败: {str(e)}")
            return None
    
    def _generate_html_report(self, directory: str) -> Optional[str]:
        """生成HTML格式报告"""
        try:
            self.cov.html_report(directory=directory)
            return directory
        except Exception as e:
            self.logger.error(f"❌ 生成HTML报告失败: {str(e)}")
            return None
    
    def _generate_xml_report(self, filename: str) -> Optional[str]:
        """生成XML格式报告"""
        try:
            self.cov.xml_report(outfile=filename)
            return filename
        except Exception as e:
            self.logger.error(f"❌ 生成XML报告失败: {str(e)}")
            return None
    
    def _get_timestamp(self) -> str:
        """获取时间戳"""
        from datetime import datetime
        return datetime.now().strftime("%Y%m%d_%H%M%S")
    
    def get_coverage_stats(self) -> Optional[Dict[str, Any]]:
        """
        获取覆盖率统计信息
        
        Returns:
            包含覆盖率统计信息的字典
        """
        try:
            if not self.cov:
                self.logger.error("❌ 没有可用的覆盖率数据")
                return None
                
            # 获取覆盖率数据
            self.cov.save()
            
            # 获取数据对象
            try:
                data = self.cov.get_data()
            except Exception as e:
                self.logger.error(f"❌ 获取覆盖率数据失败: {str(e)}")
                return None
            
            total_lines = 0
            covered_lines = 0
            files_count = 0
            
            # 遍历所有测量的文件
            for filename in data.measured_files():
                try:
                    # 获取文件的执行行
                    executed_lines = data.lines(filename)
                    if executed_lines:
                        # 获取文件的可执行行（排除空行和注释）
                        try:
                            # 使用analysis2方法获取更准确的信息
                            file_data = self.cov.analysis2(filename)
                            if file_data:
                                # file_data包含 (filename, statements, excluded, missing, contexts)
                                statements = file_data.statements if hasattr(file_data, 'statements') else file_data[1] if len(file_data) > 1 else []
                                missing = file_data.missing if hasattr(file_data, 'missing') else file_data[3] if len(file_data) > 3 else []
                                
                                # 计算总行数和覆盖行数
                                total_file_lines = len(statements) if statements else 0
                                missing_lines = len(missing) if missing else 0
                                covered_file_lines = total_file_lines - missing_lines
                                
                                total_lines += total_file_lines
                                covered_lines += covered_file_lines
                                files_count += 1
                        except Exception as file_analysis_e:
                            # 如果analysis2失败，使用简单方法
                            self.logger.warning(f"⚠️ 文件分析失败，使用简单方法: {str(file_analysis_e)}")
                            covered_count = len(executed_lines)
                            total_lines += covered_count
                            covered_lines += covered_count
                            files_count += 1
                except Exception as file_e:
                    self.logger.warning(f"⚠️ 分析文件 {filename} 时出错: {str(file_e)}")
            
            coverage_percent = (covered_lines / total_lines * 100) if total_lines > 0 else 0
            
            return {
                "total_lines": total_lines,
                "covered_lines": covered_lines,
                "coverage_percent": coverage_percent,
                "files_count": files_count
            }
        except Exception as e:
            self.logger.error(f"❌ 获取覆盖率统计信息失败: {str(e)}")
            return None