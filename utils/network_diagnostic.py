import os
import platform

class NetworkDiagnostic:
    def ping(self, host='8.8.8.8'):
        """测试网络连通性"""
        param = '-n' if platform.system().lower() == 'windows' else '-c'
        command = ['ping', param, '4', host]
        return os.system(' '.join(command)) == 0

    def trace_route(self, host='8.8.8.8'):
        """路由跟踪"""
        if platform.system().lower() == 'windows':
            os.system(f'tracert {host}')
        else:
            os.system(f'traceroute {host}')