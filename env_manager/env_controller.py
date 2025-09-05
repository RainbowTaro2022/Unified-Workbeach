"""Python环境管理器"""
import logging
import os
import subprocess
import venv
import git

class EnvironmentManager:
    """多版本Python环境管理器"""
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.envs_dir = "python_envs"
        self._init_envs_dir()

    def _init_envs_dir(self):
        """初始化环境目录"""
        if not os.path.exists(self.envs_dir):
            try:
                os.makedirs(self.envs_dir)
                self.logger.info(f"📁 创建环境目录: {self.envs_dir}")
            except Exception as e:
                self.logger.error(f"❌ 目录创建失败: {str(e)}")

    def create_virtual_env(self, env_name):
        """创建虚拟环境"""
        try:
            env_path = os.path.join(self.envs_dir, env_name)
            self.logger.info(f"🧱 创建虚拟环境: {env_name}")
            
            # 使用venv创建虚拟环境
            venv.create(env_path, with_pip=True)
            
            # 初始化git仓库进行版本控制
            repo = git.Repo.init(env_path)
            repo.index.add(['*'])
            repo.index.commit("Initial commit: 创建虚拟环境")
            
            self.logger.info(f"✅ 虚拟环境创建完成: {env_path}")
            return env_path
        except Exception as e:
            self.logger.error(f"❌ 环境创建失败: {str(e)}")
            return None

    def switch_python_version(self, version='3.9'):
        """切换Python版本（示例）"""
        try:
            self.logger.info(f"🔄 切换到Python {version}...")
            
            # 示例：使用pyenv切换版本（需要系统已安装pyenv）
            cmd = ['pyenv', 'global', version]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.logger.info(f"✅ Python版本切换成功")
                return True
            else:
                self.logger.warning("⚠️ pyenv未找到 - 请先安装pyenv")
                return False
        except Exception as e:
            self.logger.error(f"❌ 版本切换失败: {str(e)}")
            return False

    def isolate_dependencies(self, project_dir, env_name):
        """依赖隔离沙箱环境"""
        try:
            self.logger.info(f"🛡️ 为 {project_dir} 创建沙箱环境...")
            
            # 示例：创建项目专用虚拟环境
            env_path = os.path.join(project_dir, '.venv')
            venv.create(env_path, with_pip=True)
            
            # 记录环境配置
            with open(os.path.join(env_path, 'environment.log'), 'w') as f:
                f.write(f"创建时间: {datetime.now()}")
                f.write(f"\n项目目录: {project_dir}")
                f.write(f"\n环境名称: {env_name}")
            
            self.logger.info(f"✅ 沙箱环境创建完成: {env_path}")
            return env_path
        except Exception as e:
            self.logger.error(f"❌ 沙箱创建失败: {str(e)}")
            return None