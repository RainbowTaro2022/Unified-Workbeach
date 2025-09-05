"""帮助文档模块，包含使用说明和场景说明"""

from colorama import Fore, Style

def show_help():
    """显示帮助文档"""
    print("\n📚 帮助文档 - 使用说明")
    print("=" * 50)
    
    print(f"{Fore.CYAN}1. 毛毛虫游戏模块:")
    print(f"   🎮 游戏控制:")
    print(f"   ↑↓←→键: 控制方向")
    print(f"   空格键: 切换自动/手动模式")
    print(f"   R键: 重置游戏")
    print(f"   Esc键: 退出游戏")
    print(f"   游戏包含三阶段成长系统（幼虫→蛹→成虫）")
    print(f"   完成10个关卡后会找到妈妈并进入胜利画面")
    print(f"   可以通过AI图片生成功能保存精彩瞬间{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}2. 开发工具模块:")
    print(f"   ⚙️ 提供QEMU和GMP的编译功能")
    print(f"   支持国内镜像加速下载")
    print(f"   自动检测并安装必要依赖")
    print(f"   包含完整的错误处理和进度提示{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}3. 系统维护模块:")
    print(f"   🔧 支持下载并安装Rust开发环境")
    print(f"   可以修复winget包管理器")
    print(f"   提供详细的错误提示和进度跟踪{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}4. 资源管理模块:")
    print(f"   📦 可以查看下载目录内容")
    print(f"   自动创建缺失的下载目录")
    print(f"   支持彩色输出显示文件类型{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}5. 其他功能:")
    print(f"   💡 主菜单显示系统信息（Python版本、Pygame版本等）")
    print(f"   所有模块都包含完善的错误处理机制")
    print(f"   支持Windows/Linux双平台运行{Style.RESET_ALL}")
    
    print(f"\n{Fore.YELLOW}注意：所有功能都需要安装必要的依赖库")
    print(f"请先运行依赖检查功能确保环境配置正确{Style.RESET_ALL}")