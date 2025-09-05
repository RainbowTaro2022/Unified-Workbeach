import os
import subprocess

def download_and_compile_gstreamer():
    # 使用 curl 下载 GStreamer 源码包到 F:\Cone
    # 修改下载地址为 fastgit 加速镜像
    subprocess.run(['curl', '-o', 'F:\\Cone\\gstreamer-1.20.5.tar.xz', 'https://cdn.jsdelivr.net/gh/gstreamer-mirror/gstreamer@1.20.5.tar.xz'], check=True)
    # 解压 GStreamer 源码包
    subprocess.run(['7za', 'x', 'F:\\Cone\\gstreamer-1.20.5.tar.xz', '-oF:\\Cone'], check=True)
    # 进入 GStreamer 源码目录
    os.chdir('F:\\Cone\\gstreamer-1.20.5')
    # 使用 meson 进行配置和编译
    subprocess.run(['meson', 'build'], check=True)
    subprocess.run(['ninja', '-C', 'build'], check=True)
    subprocess.run(['ninja', '-C', 'build', 'install'], check=True)
    # 测试 GStreamer
    subprocess.run(['gst-launch-1.0', 'videotestsrc', '!', 'autovideosink'], check=True)