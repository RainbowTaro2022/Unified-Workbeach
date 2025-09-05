# 童话互动故事主入口
# 运行本文件可选择故事并进入交互

import sys
from stories import run_story

# 故事/游戏分组
classic_fairy_tales = [
    "卖火柴的小女孩", "灰姑娘", "一千零一夜", "渔夫和金鱼的故事", "白雪公主", "稻草人", "木偶奇遇记", "爱丽丝漫游奇境记", "咔哧山", "雪女"
]
sci_fi_stories = [
    "时间的皱折", "记忆传授人", "乔治的宇宙大爆炸", "超新星纪元", "火星编年史", "机器人诺比", "永恒的终结", "小灵通漫游未来", "通天洞", "暗夜有星"
]
classic_games = [
    "袋鼠跳跳乐", "抢椅子", "老鹰捉小鸡", "靶环游戏", "乒乓球接力赛", "水果蹲游戏", "拼图与积木", "猜谜游戏", "角色扮演（警察抓小偷）", "律动跳绳"
]
digital_games = [
    "宝宝星际厨房", "儿童交通填色绘画", "儿童水果记忆游戏", "儿童益智汽车", "小小建筑师", "动物乐园", "我的世界", "贪吃蛇大作战", "躺平发育", "画火柴人3"
]
groups = [
    ("经典童话", classic_fairy_tales),
    ("科幻故事", sci_fi_stories),
    ("传统游戏", classic_games),
    ("电子益智游戏", digital_games)
]

def select_from_group():
    print("欢迎来到互动童话世界！请选择分组：")
    for idx, (gname, _) in enumerate(groups, 1):
        print(f"{idx}. {gname}")
    try:
        gidx = int(input("请输入分组编号：").strip())
        if 1 <= gidx <= len(groups):
            gname, items = groups[gidx-1]
            print(f"\n【{gname}】可选：")
            for i, name in enumerate(items, 1):
                print(f"{i}. {name}")
            cidx = int(input("请输入故事/游戏编号：").strip())
            if 1 <= cidx <= len(items):
                run_story(items[cidx-1])
            else:
                print("无效选择。"); return
        else:
            print("无效分组。"); return
    except Exception:
        print("输入有误。")

if __name__ == "__main__":
    select_from_group()
