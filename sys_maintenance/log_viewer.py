class LogViewer:
    def view_logs(self, log_file='system.log'):
        print(f"正在查看日志文件: {log_file}")
        try:
            with open(log_file, 'r') as f:
                for line in f.readlines()[-20:]:  # 显示最后20行
                    print(line.strip())
        except FileNotFoundError:
            print(f"错误：日志文件 {log_file} 未找到")