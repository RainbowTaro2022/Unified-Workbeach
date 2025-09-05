"""毛毛虫游戏核心模块，包含完整的游戏逻辑和AI功能"""

import os
import sys
import pygame
import argparse
from datetime import datetime
import json
import traceback
import pygame_gui
import random
import math
import numpy as np
from collections import deque
from typing import List, Tuple, Optional
from colorama import Fore, Style, init
import time

# 初始化colorama
init()

# 检查依赖
try:
    import pygame
    import pygame_gui
except ImportError as e:
    print(f"{Fore.RED}❌ 依赖检查失败，请安装必要库:")
    print("pip install pygame pygame-gui colorama")
    sys.exit(1)

# 屏幕尺寸
WIDTH, HEIGHT = 800, 600

# 初始化pygame
pygame.init()

# 设置显示模式
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🧩 毛毛虫找妈妈")

# 定义颜色
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 100, 0)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# 加载字体
try:
    title_font = pygame.font.SysFont("simhei", 36)
    info_font = pygame.font.SysFont("simhei", 24)
except Exception as e:
    print(f"{Fore.YELLOW}⚠️ 字体加载失败，使用默认字体")
    title_font = pygame.font.Font(None, 36)
    info_font = pygame.font.Font(None, 24)

# 全局变量
score = 0

def increase_difficulty():
    """增加游戏难度，提升速度并调整毛毛虫形态"""
    global score
    # 增加速度
    caterpillar.speed += 1
    # 缩短身体段长度
    caterpillar.segment_size = max(10, caterpillar.segment_size - 2)
    # 最多15段
    if caterpillar.segments < 15:
        caterpillar.segments += 1
        caterpillar.positions = [(caterpillar.positions[0][0], caterpillar.positions[0][1]) for _ in range(caterpillar.segments)]

# 毛毛虫核心类
class Caterpillar:
    def __init__(self, segments: int = 5, segment_size: int = 20):
        self.segments = segments
        self.segment_size = segment_size
        self.positions = [(WIDTH // 2, HEIGHT // 2) for _ in range(segments)]
        self.colors = [(0, 255, 0), (0, 200, 0), (0, 150, 0)]  # 渐变绿色
        self.direction = 0  # 初始方向向右
        self.speed = 3
        self.target = None  # AI目标点
        self.auto_path = False  # AI自动寻路开关
        self.ml_mode = False  # 机器学习模式开关
        self.state = self._get_state()
        self.q_table = {}
        self.epsilon = 0.1
        self.alpha = 0.5
        self.gamma = 0.9
        self.episode = 0
        self.stage = 0  # 生命周期阶段（0幼虫，1蛹，2成虫）
        self.growth_timer = 0
        self.max_growth_timer = 300  # 蜕变所需帧数
        self.morphing = False
        
        # 动画相关变量
        self.animation_frame = 0
    
    def change_direction(self, degrees):
        """改变移动方向"""
        self.direction = degrees % 360
    
    def get_head_position(self) -> Tuple[int, int]:
        """获取头部位置"""
        pos = self.positions[0]
        return (int(pos[0]), int(pos[1]))
    
    def update(self):
        """更新身体各段位置（跟随头部）"""
        # 更新动画帧
        self.animation_frame = (self.animation_frame + 1) % 60
        
        # 处理生命周期阶段
        if self.stage == 0 and score >= 5:
            self.stage = 1  # 进入蛹阶段
            self.colors = [(139, 69, 19), (210, 105, 30), (255, 165, 0)]  # 变为棕色/橙色
            self.morphing = True
            self.morph_time = 60  # 蜕变持续时间（帧）
        elif self.stage == 1 and self.morph_time > 0:
            self.morph_time -= 1
        elif self.stage == 1 and self.morph_time <= 0:
            self.stage = 2  # 进入成虫阶段
            self.colors = [(75, 0, 130), (123, 104, 238), (147, 112, 219)]  # 紫色渐变
            self.segment_size = 15  # 减小身体段长度
            self.speed = 5  # 提高速度
            self.positions = [(WIDTH // 2, HEIGHT // 2) for _ in range(self.segments)]  # 重置位置
    
    def draw(self, surface):
        """绘制毛毛虫"""
        # 绘制身体段
        for i, pos in enumerate(self.positions):
            # 计算当前段的颜色
            color_index = min(i, len(self.colors) - 1)
            color = self.colors[color_index]
            
            # 绘制圆形身体段
            radius = int(self.segment_size / 2)
            
            # 添加阴影效果
            shadow_color = tuple(max(0, c - 50) for c in color)
            pygame.draw.circle(surface, shadow_color, (pos[0]+2, pos[1]+2), radius)
            
            # 绘制身体段
            pygame.draw.circle(surface, color, pos, radius)
            
            # 绘制眼睛（只在头部绘制）
            if i == 0:
                # 根据方向绘制不同位置的眼睛
                angle_rad = math.radians(self.direction)
                eye_distance = radius * 0.6
                eye_x = pos[0] + math.cos(angle_rad) * eye_distance
                eye_y = pos[1] + math.sin(angle_rad) * eye_distance
                
                # 绘制眼睛
                pygame.draw.circle(surface, WHITE, (int(eye_x), int(eye_y)), int(radius * 0.3))
                
                # 绘制瞳孔
                pupil_radius = int(radius * 0.15)
                pupil_distance = radius * 0.2
                pupil_x = eye_x + math.cos(angle_rad) * pupil_distance
                pupil_y = eye_y + math.sin(angle_rad) * pupil_distance
                pygame.draw.circle(surface, BLACK, (int(pupil_x), int(pupil_y)), pupil_radius)
    
    def _get_state(self):
        """获取当前状态"""
        head_pos = self.get_head_position()
        return tuple(head_pos)
    
    def _choose_action(self, state):
        """选择动作"""
        if random.uniform(0, 1) < self.epsilon:
            return random.choice([0, 90, 180, 270])
        else:
            return max(range(4), key=lambda a: self.q_table.get((state, a), 0))
    
    def _update_q_table(self, action, reward, next_state):
        """更新Q表"""
        current_value = self.q_table.get((self.state, action), 0)
        next_max = max(self.q_table.get((next_state, a), 0) for a in range(4))
        
        # 更新Q值
        new_value = (1 - self.alpha) * current_value + self.alpha * (reward + self.gamma * next_max)
        self.q_table[(self.state, action)] = new_value
        
        # 更新状态
        self.state = next_state
    
    def _ai_move(self):
        """AI自动寻路算法"""
        head = self.get_head_position()
        dx = self.target[0] - head[0]
        dy = self.target[1] - head[1]
        distance = math.hypot(dx, dy)
        
        if distance > 0:
            rad = math.atan2(dy, dx)
            self.direction = math.degrees(rad)
            speed_factor = min(self.speed * 2, distance)
            new_x = head[0] + speed_factor * math.cos(rad)
            new_y = head[1] + speed_factor * math.sin(rad)
            self.positions[0] = (int(new_x), int(new_y))
            
            # 当接近目标时更新目标
            if distance < self.segment_size:
                self.target = None
                self.auto_path = False
                global score
                score += 1
                increase_difficulty()

# 找到定义snake函数的位置

def caterpillar():
    """毛毛虫游戏主函数"""
    # 初始化游戏变量
    
    # 创建窗口
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("🐛 毛毛虫游戏")
    
    # 创建毛毛虫实例
    caterpillar = Caterpillar()
    running = True
    target_set = False
    target_pos = None
    clock = pygame.time.Clock()
    
    # 创建树木位置
    trees = [(-200, -100), (100, -150)]
    
    while running:
        time_delta = clock.tick(60)/1000.0
        
        # 事件处理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
        # 键盘事件处理
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            caterpillar.change_direction(90)
        elif keys[pygame.K_DOWN]:
            caterpillar.change_direction(270)
        elif keys[pygame.K_LEFT]:
            caterpillar.change_direction(180)
        elif keys[pygame.K_RIGHT]:
            caterpillar.change_direction(0)
        
        # 自动寻路逻辑
        if caterpillar.auto_path and not target_set:
            target_pos = (random.randint(100, WIDTH-100), random.randint(100, HEIGHT-100))
            caterpillar.target = target_pos
            target_set = True
        
        # 到达目标逻辑
        if caterpillar.auto_path and target_set:
            head = caterpillar.get_head_position()
            dx = target_pos[0] - head[0]
            dy = target_pos[1] - head[1]
            distance = math.hypot(dx, dy)
            if distance < caterpillar.segment_size:
                target_set = False
        
        # 更新毛毛虫
        caterpillar.update()
        
        # 绘制界面
        update_gui(screen, score, trees, caterpillar)
    
    # 保存进度
    save_progress(score)
    
    # 关闭pygame
    pygame.quit()
    sys.exit(0)

def update_gui(screen, score, trees, caterpillar):
    """更新GUI显示"""
    # 清屏
    screen.fill((135, 206, 235))  # 天空蓝背景
    
    # 确保score参数有默认值
    if 'score' not in globals():
        global score
        score = 0
    
    # 绘制草地
    grass_rect = pygame.Rect(0, HEIGHT-200, WIDTH, 200)
    pygame.draw.rect(screen, (34, 139, 34), grass_rect)  # 草地颜色
    
    # 绘制树木
    for tree_pos in trees:
        pygame.draw.rect(screen, (139, 69, 19), (*tree_pos, 40, 100))  # 树干
        pygame.draw.circle(screen, (34, 139, 34), (tree_pos[0]+20, tree_pos[1]+30), 30)  # 树冠
    
    # 绘制毛毛虫
    caterpillar.draw(screen)
    
    # 绘制得分
    score_text = info_font.render(f"得分: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))
    
    # 绘制操作说明
    instructions = [
        "操作说明:",
        "↑↓←→键: 控制方向",
        "空格键: 切换自动/手动模式",
        "R键: 重置游戏",
        "Esc键: 退出游戏"
    ]
    
    for i, text in enumerate(instructions):
        instr_text = info_font.render(text, True, BLACK)
        screen.blit(instr_text, (WIDTH - 250, 20 + i * 30))
    
    # 绘制进度条
    progress_bg = pygame.Rect(50, 50, 700, 30)
    pygame.draw.rect(screen, pygame.Color('#444444'), progress_bg)
    
    # 绘制进度条内容
    progress_width = int(progress_bg.width * score / 10)
    pygame.draw.rect(screen, pygame.Color('#00FFFF'), 
                     (progress_bg.x, progress_bg.y, progress_width, progress_bg.height))
    
    # 绘制进度文本
    progress_text = info_font.render(f"进度: {score}/10", 
                                    True, pygame.Color('#00FFFF'))
    screen.blit(progress_text, (progress_bg.x, progress_bg.y + 40))
    
    # 如果完成，绘制完成提示
    if score >= 10:
        complete_text = [
            info_font.render("🌼 找到妈妈啦！", True, pygame.Color('#FF00FF')),
            info_font.render("🌸 妈妈说：递归就像花瓣，每一步都是成长的痕迹！", True, pygame.Color('#FFFFFF'))
        ]
        screen.blit(complete_text[0], (50, 250))
        screen.blit(complete_text[1], (50, 300))
    
    # 更新显示
    pygame.display.flip()

def save_progress(score):
    """保存游戏进度到JSON文件"""
    progress_data = {
        "score": score,
        "timestamp": datetime.now().isoformat(),
        "version": "1.0"
    }
    
    with open("progress.json", 'w') as f:
        json.dump(progress_data, f, indent=4)
    
    print(f"💾 进度已保存（得分: {score}）")

if __name__ == "__main__":
    main()
