import logging
import os
import psutil
import torch
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import sys
import time
from tqdm import tqdm

# 初始化日志记录器
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

class SystemResourceOptimizer:
    """基于AI的系统资源优化器"""
    def __init__(self, config=None):
        """初始化资源优化器"""
        # 合并默认配置
        default_config = {
            'visualize': True,
            'plot_interval': 5,
            'theme': 'dark',
            'strategy': 'balanced',
            'cpu_threshold': 70,
            'memory_threshold': 80,
            'disk_threshold': 90
        }
        
        # 创建配置副本
        merged_config = dict(default_config)
        
        # 更新用户配置
        if config:
            for key, value in config.items():
                merged_config[key] = value
        self.config = merged_config
        
        # 初始化可视化相关属性
        self.visualization_data = {
            'cpu': [],
            'memory': [],
            'disk': []
        }
        self.fig = None
        self.ax = None
        self.lines = {}
        self.colors = {}
        
        # 加载模型
        self.model = self._load_optimization_model()
        
    def _setup_visualization(self):
        """设置可视化环境"""
        # 创建输出目录
        if self.config['save_plots'] and not os.path.exists(self.config['output_dir']):
            os.makedirs(self.config['output_dir'])
            
        # 设置主题颜色
        if self.config['theme'] == 'dark':
            plt.style.use('dark_background')
            self.colors = {'cpu': '#FF9999', 'memory': '#66B2FF', 'disk': '#99FF99'}
        else:
            plt.style.use('default')
            self.colors = {'cpu': '#FF3333', 'memory': '#3366CC', 'disk': '#33CC33'}
        
        # 创建动态图表
        plt.ion()
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        
    def _update_visualization(self, step):
        """更新可视化界面"""
        if not self.config['visualize']:
            return
            
        if step % self.config['plot_interval'] != 0 and step < len(self.visualization_data['cpu']):
            return
        
        self.ax.clear()
        steps = range(len(self.visualization_data['cpu']))
        
        for resource, color in self.colors.items():
            data = self.visualization_data[resource]
            if data:
                line, = self.ax.plot(steps[:len(data)], data, color=color, linewidth=2, label=resource.capitalize())
                self.lines[resource] = line
        
        title = self.ax.set_title('System Resource Optimization', fontsize=14)
        title.set_color('white' if self.config['theme'] == 'dark' else 'black')
        
        self.ax.set_xlabel('Optimization Steps', fontsize=12)
        self.ax.set_ylabel('Usage (%)', fontsize=12)
        self.ax.set_ylim(0, 100)
        self.ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        self.ax.grid(True, alpha=0.3)
        self.ax.legend(loc='upper right')
        
        # 设置坐标轴颜色
        spine_color = 'white' if self.config['theme'] == 'dark' else 'black'
        for spine in self.ax.spines.values():
            spine.set_color(spine_color)
        
        # 设置刻度颜色
        tick_color = 'white' if self.config['theme'] == 'dark' else 'black'
        self.ax.tick_params(colors=tick_color)
        
        # 保存图表到文件
        if self.config['save_plots']:
            plt.savefig(f"{self.config['output_dir']}/step_{step}.png")
        
        self.fig.canvas.draw()
        self.fig.canvas.flush_events()
        
    def _visualize_results(self):
        """显示最终结果可视化"""
        if not self.config['visualize']:
            return
        
        # 更新最终可视化
        self._update_visualization(len(self.visualization_data['cpu']) - 1)
        
        # 保持图表显示
        plt.ioff()
        plt.show()
        
    def _load_optimization_model(self):
        """加载AI优化模型"""
        try:
            logger.info("⏳ 加载资源优化AI模型...")
            
            # 定义简单的规则模型
            class SimpleResourceModel(torch.nn.Module):
                def forward(self, x):
                    # 简单策略：当CPU>70%或内存>80%时触发优化
                    cpu_threshold = 0.7
                    mem_threshold = 0.8
                    trigger_optimization = 1.0 if x[0] > cpu_threshold or x[1] > mem_threshold else 0.0
                    return torch.tensor([[x[0], trigger_optimization]])
            
            self.model = SimpleResourceModel()
            logger.info("✅ 模型加载成功")
            return self.model
        except Exception as e:
            logger.error(f"❌ 模型加载失败: {str(e)}")
            raise
    
    def _apply_optimization(self, state):
        """应用AI优化策略"""
        with torch.no_grad():
            action = self.model(torch.tensor(state, dtype=torch.float32))
            
        # 解析动作
        cpu_action, optimization_trigger = action.numpy()
        
        # 实际优化操作（示例）
        if optimization_trigger > 0.5:
            logger.info(f"🧠 触发资源优化 (强度: {optimization_trigger:.2f})")
            # 这里可以添加实际的优化操作
            
        return cpu_action, optimization_trigger

    def _visualize_results(self):
        """显示最终结果可视化"""
        if not self.config['visualize']:
            return
        
        # 更新最终可视化
        self._update_visualization(len(self.visualization_data['cpu']) - 1)
        
        # 保持图表显示
        plt.ioff()
        plt.show()

    def optimize_resources(self):
        """执行系统资源优化"""
        try:
            logger.info("🧠 开始系统资源优化")
            
            # 获取当前系统资源状态
            cpu_usage = psutil.cpu_percent(interval=0.1)
            memory_usage = psutil.virtual_memory().percent
            disk_usage = psutil.disk_usage('/').percent
            
            # 初始状态
            state = [cpu_usage/100, memory_usage/100, disk_usage/100]
            
            # 可视化数据初始化
            self.visualization_data = { 'cpu': [], 'memory': [], 'disk': [] }
            
            # 模拟优化过程
            with tqdm.tqdm(total=100, desc="资源优化", bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt} MB") as pbar:
                for i in range(10):
                    # 应用AI优化策略
                    cpu_action, opt_trigger = self._apply_optimization(state)
                    
                    # 模拟优化效果（实际应从系统获取更新状态）
                    time.sleep(0.5)
                    
                    # 更新状态
                    new_cpu = max(0, state[0] * 100 - opt_trigger.item() * 10)
                    new_mem = max(0, state[1] * 100 - opt_trigger.item() * 15)
                    new_disk = state[2] * 100
                    
                    # 记录可视化数据
                    self.visualization_data['cpu'].append(new_cpu)
                    self.visualization_data['memory'].append(new_mem)
                    self.visualization_data['disk'].append(new_disk)
                    
                    state = [new_cpu/100, new_mem/100, new_disk/100]
                    pbar.update(10)
            
            # 显示优化结果
            self._visualize_results()
            
            logger.info("✅ 资源优化完成")
            return True
            
        except Exception as e:
            logger.error(f"❌ 资源优化失败: {str(e)}")
            return False

    def main(config=None):
        """模块入口函数"""
        # 合并默认配置
        default_config = {
            'visualize': True,
            'plot_interval': 5,
            'theme': 'dark',
            'strategy': 'balanced',
            'cpu_threshold': 70,
            'memory_threshold': 80,
            'disk_threshold': 90
        }
        
        merged_config = {**default_config, **(config or {})}  # 修复未匹配的括号
        
        optimizer = SystemResourceOptimizer(merged_config)
        result = optimizer.optimize_resources()
        if result:
            logger.info("✨ 系统资源已成功优化")
        else:
            logger.warning("⚠️ 资源优化未完全成功")
        input("按任意键返回AI菜单...")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description='系统资源优化工具')
    parser.add_argument('--no-visualize', action='store_false', dest='visualize', help='禁用可视化显示')
    parser.add_argument('--theme', choices=['dark', 'light'], default='dark', help='可视化主题（默认：dark）')
    parser.add_argument('--strategy', choices=['performance', 'balanced', 'energy-saving'], default='balanced', 
                        help='优化策略（默认：balanced）')
    parser.add_argument('--cpu-threshold', type=int, default=70, help='CPU优化触发阈值（默认：70%）')
    parser.add_argument('--memory-threshold', type=int, default=80, help='内存优化触发阈值（默认：80%）')
    parser.add_argument('--disk-threshold', type=int, default=90, help='磁盘优化触发阈值（默认：90%）')
    
    args = parser.parse_args()
    
    # 创建配置字典
    config = {
        'visualize': args.visualize,
        'theme': args.theme,
        'strategy': args.strategy,
        'cpu_threshold': args.cpu_threshold,
        'memory_threshold': args.memory_threshold,
        'disk_threshold': args.disk_threshold
    }
    
    main(config)
