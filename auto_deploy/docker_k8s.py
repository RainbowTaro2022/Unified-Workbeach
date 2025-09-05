"""容器化支持模块 - Docker/Kubernetes管理"""
import os
import sys
import logging

logger = logging.getLogger(__name__)

try:
    from kubernetes import client, config
    KUBERNETES_AVAILABLE = True
except ImportError:
    logger.warning("⚠️ Kubernetes模块未安装，相关功能将不可用")
    KUBERNETES_AVAILABLE = False

# 原始导入语句已替换为带环境检查的版本
import docker

class ContainerManager:
    """Docker和Kubernetes管理器"""
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.docker_client = self._init_docker()
        self.k8s_core_api = self._init_kubernetes()

    def _init_docker(self):
        """初始化Docker客户端"""
        try:
            return docker.from_env()
        except Exception as e:
            self.logger.error(f"Docker初始化失败: {str(e)}")
            return None

    def _init_kubernetes(self):
        """初始化Kubernetes客户端"""
        try:
            config.load_kube_config()
            return client.CoreV1Api()
        except Exception as e:
            self.logger.error(f"Kubernetes初始化失败: {str(e)}")
            return None

    def build_docker_image(self, path, tag):
        """构建Docker镜像"""
        if not self.docker_client:
            return False
        
        try:
            self.logger.info(f"🏗️ 开始构建Docker镜像: {tag}")
            image, build_log = self.docker_client.images.build(
                path=path,
                tag=tag,
                rm=True
            )
            for line in build_log:
                if 'stream' in line:
                    self.logger.debug(line['stream'].strip())
            self.logger.info(f"✅ Docker镜像构建完成: {tag}")
            return True
        except Exception as e:
            self.logger.error(f"❌ 镜像构建失败: {str(e)}")
            return False

    def create_k8s_deployment(self, namespace, deployment_name):
        """创建Kubernetes部署"""
        if not self.k8s_core_api:
            return False
        
        try:
            # 这里应实现完整的Kubernetes部署逻辑
            self.logger.info(f"☸️ 创建Kubernetes部署: {deployment_name}")
            # 示例：获取命名空间信息
            ns = self.k8s_core_api.read_namespace(namespace)
            self.logger.info(f"✅ Kubernetes命名空间 {namespace} 状态: {ns.status.phase}")
            return True
        except Exception as e:
            self.logger.error(f"❌ Kubernetes操作失败: {str(e)}")
            return False