# 童话故事交互引擎（多轮分支对话增强版）

def run_story(story_name):
    # 故事分组
    classic_fairy_tales = [
        "卖火柴的小女孩", "灰姑娘", "一千零一夜", "渔夫和金鱼的故事", "白雪公主", "稻草人", "木偶奇遇记", "爱丽丝漫游奇境记", "咔哧山", "雪女"
    ]
    sci_fi_stories = [
        "时间的皱折", "记忆传授人", "乔治的宇宙大爆炸", "超新星纪元", "火星编年史", "机器人诺比", "永恒的终结", "小灵通漫游未来", "通天洞", "暗夜有星"
    ]
    # 游戏分组
    classic_games = [
        "袋鼠跳跳乐", "抢椅子", "老鹰捉小鸡", "靶环游戏", "乒乓球接力赛", "水果蹲游戏", "拼图与积木", "猜谜游戏", "角色扮演（警察抓小偷）", "律动跳绳"
    ]
    digital_games = [
        "宝宝星际厨房", "儿童交通填色绘画", "儿童水果记忆游戏", "儿童益智汽车", "小小建筑师", "动物乐园", "我的世界", "贪吃蛇大作战", "躺平发育", "画火柴人3"
    ]
    # 分类总表
    fairy_tales = classic_fairy_tales + sci_fi_stories
    games = classic_games + digital_games
    if story_name in classic_fairy_tales:
        # 经典童话
        if story_name == "卖火柴的小女孩":
            match_girl()
        elif story_name == "灰姑娘":
            cinderella()
        elif story_name == "一千零一夜":
            arabian_nights()
        elif story_name == "渔夫和金鱼的故事":
            fisherman_goldfish()
        elif story_name == "白雪公主":
            snow_white()
        elif story_name == "稻草人":
            scarecrow()
        elif story_name == "木偶奇遇记":
            pinocchio()
        elif story_name == "爱丽丝漫游奇境记":
            alice()
        elif story_name == "咔哧山":
            kachiyama()
        elif story_name == "雪女":
            snow_woman()
        else:
            print("故事未收录。")
    elif story_name in sci_fi_stories:
        # 儿童科幻故事
        if story_name == "时间的皱折":
            wrinkle_in_time()
        elif story_name == "记忆传授人":
            the_giver()
        elif story_name == "乔治的宇宙大爆炸":
            georges_cosmic()
        elif story_name == "超新星纪元":
            super_nova_era()
        elif story_name == "火星编年史":
            martian_chronicles()
        elif story_name == "机器人诺比":
            norby()
        elif story_name == "永恒的终结":
            end_of_eternity()
        elif story_name == "小灵通漫游未来":
            xlt_future()
        elif story_name == "通天洞":
            cave_of_light()
        elif story_name == "暗夜有星":
            star_in_dark()
        else:
            print("故事未收录。")
    elif story_name in classic_games:
        # 传统经典游戏
        if story_name == "袋鼠跳跳乐":
            kangaroo_jump()
        elif story_name == "抢椅子":
            musical_chairs()
        elif story_name == "老鹰捉小鸡":
            eagle_chick()
        elif story_name == "靶环游戏":
            target_ring()
        elif story_name == "乒乓球接力赛":
            pingpong_relay()
        elif story_name == "水果蹲游戏":
            fruit_squat()
        elif story_name == "拼图与积木":
            puzzle_blocks()
        elif story_name == "猜谜游戏":
            riddle_game()
        elif story_name == "角色扮演（警察抓小偷）":
            role_play()
        elif story_name == "律动跳绳":
            jump_rope()
        else:
            print("游戏未收录。")
    elif story_name in digital_games:
        # 电子益智类游戏
        if story_name == "宝宝星际厨房":
            star_kitchen()
        elif story_name == "儿童交通填色绘画":
            traffic_coloring()
        elif story_name == "儿童水果记忆游戏":
            fruit_memory()
        elif story_name == "儿童益智汽车":
            smart_car()
        elif story_name == "小小建筑师":
            little_builder()
        elif story_name == "动物乐园":
            animal_park()
        elif story_name == "我的世界":
            minecraft_clone()
        elif story_name == "贪吃蛇大作战":
            snake_battle()
        elif story_name == "躺平发育":
            tangping_game()
        elif story_name == "画火柴人3":
            draw_stickman()
        else:
            print("游戏未收录。")
    else:
        print("未收录的故事或游戏。")

# 多轮分支互动示例

def match_girl():
    print("你是卖火柴的小女孩，寒冷的夜晚，你有几根火柴。你要：")
    while True:
        print("1. 点燃一根火柴取暖\n2. 去敲门求助\n3. 坚持不点火柴")
        choice = input("你的选择：").strip()
        if choice == '1':
            print("火柴点燃了，你看到了温暖的幻象：\nA. 圣诞大餐\nB. 温暖的壁炉\nC. 奶奶的微笑")
            sub = input("你想靠近哪个幻象？(A/B/C)：").strip().upper()
            if sub == 'A':
                print("你仿佛闻到了烤鹅的香味，肚子不再那么饿了。\n你还要继续点火柴吗？(y/n)")
                again = input().strip().lower()
                if again == 'y':
                    continue
                else:
                    print("你沉浸在温暖的幻象中，渐渐睡去。")
                    break
            elif sub == 'B':
                print("你靠近壁炉，感受到久违的温暖。你想：\n1. 继续幻想\n2. 试着敲门求助")
                sub2 = input("你的选择：").strip()
                if sub2 == '2':
                    print("有人同情你，给了你食物和温暖。你得救了！")
                    break
                else:
                    print("你在幻象中安详地睡去。")
                    break
            else:
                print("你看到奶奶微笑着向你招手，你扑进奶奶怀里，感到无比幸福。")
                break
        elif choice == '2':
            print("你敲开了一户人家的门，对方：\nA. 冷漠拒绝\nB. 热情接纳")
            sub = input("你觉得会遇到哪种？(A/B)：").strip().upper()
            if sub == 'B':
                print("你获得了温暖和食物，幸福地活了下来！")
                break
            else:
                print("你被拒绝了，只能回到街头。\n你要点火柴吗？(y/n)")
                again = input().strip().lower()
                if again == 'y':
                    continue
                else:
                    print("你在寒冷中坚持，最终在幻想中离开了人世。")
                    break
        else:
            print("你忍着寒冷，幻想着美好，最终在梦中安详地离开了。")
            break

def cinderella():
    print("你是灰姑娘，继母让你做家务。你要：")
    while True:
        print("1. 默默忍受\n2. 请求仙女帮助\n3. 反抗")
        choice = input("你的选择：").strip()
        if choice == '2':
            print("仙女出现了，问你想要什么？\nA. 漂亮的裙子\nB. 南瓜马车\nC. 舞会门票")
            sub = input("你的选择：").strip().upper()
            if sub == 'A':
                print("你穿上美丽的裙子，成为舞会的焦点。王子邀请你跳舞。\n你要：1. 接受 2. 拒绝")
                sub2 = input("你的选择：").strip()
                if sub2 == '1':
                    print("你和王子共舞，最终获得幸福！")
                else:
                    print("你错过了机会，但依然善良，生活变好。")
                break
            elif sub == 'B':
                print("你坐上南瓜马车，顺利赶到舞会。王子注意到你。")
                break
            else:
                print("你获得了门票，但没有漂亮衣服，王子没注意到你。你要请求仙女再帮忙吗？(y/n)")
                again = input().strip().lower()
                if again == 'y':
                    continue
                else:
                    print("你依然善良，最终王子发现了你。")
                    break
        elif choice == '3':
            print("你勇敢反抗，继母被感化，生活变好了。")
            break
        else:
            print("你默默忍受，最终王子发现了你，幸福生活。")
            break

def arabian_nights():
    print("你是山鲁佐德，要用故事打动国王。你要讲：")
    print("1. 阿拉丁\n2. 阿里巴巴\n3. 辛巴达")
    choice = input("你的选择：").strip()
    print(f"你讲了{['阿拉丁','阿里巴巴','辛巴达'][int(choice)-1]}的故事，国王被吸引，决定再听一个，最终你用智慧改变了命运！")

def fisherman_goldfish():
    print("你是渔夫，捉到一条金鱼。你要：")
    print("1. 放生金鱼\n2. 向金鱼许愿\n3. 卖掉金鱼")
    choice = input("你的选择：").strip()
    if choice == '1':
        print("金鱼感激你，赐予你平安幸福。")
    elif choice == '2':
        print("你许了很多愿望，最后一无所有，明白了知足常乐。")
    else:
        print("你卖掉金鱼，得了一点钱，但失去了奇迹。")

def snow_white():
    print("你是白雪公主，继母要害你。你要：")
    print("1. 躲进森林\n2. 求助小矮人\n3. 反抗继母")
    choice = input("你的选择：").strip()
    if choice == '1':
        print("你在森林遇到小矮人，大家保护你，最终幸福生活。")
    elif choice == '3':
        print("你勇敢反抗，正义战胜邪恶。")
    else:
        print("小矮人帮助你，王子救了你，幸福结局！")

def scarecrow():
    print("你是稻草人，看到农民的苦难。你要：")
    print("1. 尝试帮助农民\n2. 默默流泪\n3. 祈祷")
    choice = input("你的选择：").strip()
    if choice == '1':
        print("你努力挥手吓鸟，虽然不能行动，但你的善良感动了大家。")
    elif choice == '3':
        print("你的祈祷让天降甘霖，庄稼得救。")
    else:
        print("你流下泪水，成为田野里最温柔的守护者。")

def pinocchio():
    print("你是匹诺曹，遇到诱惑。你要：")
    print("1. 说谎\n2. 勇敢承认错误\n3. 逃学")
    choice = input("你的选择：").strip()
    if choice == '2':
        print("你勇敢承认错误，最终变成真正的男孩。")
    elif choice == '3':
        print("你变成了驴子，经历冒险后明白了责任。")
    else:
        print("你鼻子变长，学会了诚实。")

def alice():
    print("你是爱丽丝，掉进兔子洞。你要：")
    print("1. 喝下变大药水\n2. 跟随白兔\n3. 质问疯帽子")
    choice = input("你的选择：").strip()
    if choice == '1':
        print("你变得很大，吓跑了怪物。")
    elif choice == '2':
        print("你跟随白兔，展开奇幻冒险。")
    else:
        print("你和疯帽子展开荒诞对话，收获了友谊。")

def kachiyama():
    print("你是善良的兔子，要惩罚狸猫。你要：")
    print("1. 设计陷阱\n2. 直接对抗\n3. 联合老公公")
    choice = input("你的选择：").strip()
    if choice == '1':
        print("你用智慧惩罚了狸猫，正义获胜。")
    elif choice == '3':
        print("你和老公公合作，狸猫被感化。")
    else:
        print("你勇敢对抗，虽然受伤但最终胜利。")

def snow_woman():
    print("你遇到神秘的雪女。你要：")
    print("1. 答应保守秘密\n2. 追问雪女来历\n3. 离开")
    choice = input("你的选择：").strip()
    if choice == '1':
        print("你守口如瓶，雪女感激你，留下一段美好回忆。")
    elif choice == '2':
        print("雪女消失在风雪中，你终生难忘。")
    else:
        print("你离开了雪夜，心中充满神秘与感慨。")

def wrinkle_in_time():
    print("你是梅格，为寻找失踪的父亲，和弟弟查尔斯、朋友卡尔文一起踏上时空之旅。")
    stage = 1
    while True:
        if stage == 1:
            print("你遇到三位神秘女士，她们说可以用‘时空折叠’帮你穿越。你要：\n1. 相信她们 2. 怀疑并拒绝")
            c = input("你的选择：").strip()
            if c == '1':
                print("你们被带到另一个星球，遇到黑暗势力。")
                stage = 2
            else:
                print("你选择拒绝，错失了寻找父亲的机会。游戏结束。")
                break
        elif stage == 2:
            print("查尔斯被黑暗控制，你要：\n1. 用爱唤醒他 2. 强行带走他")
            c = input("你的选择：").strip()
            if c == '1':
                print("你用爱感动了查尔斯，他恢复了自我。你们一起救出了父亲，回到地球！胜利！")
                break
            else:
                print("查尔斯反抗，你们被困在异世界。游戏结束。")
                break

# 记忆传授人

def the_giver():
    print("你是乔纳斯，被选为‘记忆传授人’学徒。你要：\n1. 接受任务 2. 拒绝")
    c = input("你的选择：").strip()
    if c == '2':
        print("你被送回普通岗位，永远无法了解真相。游戏结束。")
        return
    print("你开始接受记忆传授，体验到痛苦与快乐。你发现社会隐藏了真实情感。\n你要：\n1. 逃离社区 2. 继续隐瞒")
    c = input("你的选择：").strip()
    if c == '1':
        print("你带着记忆逃向未知，给世界带来希望。胜利！")
    else:
        print("你选择沉默，社会继续无痛苦也无自由。游戏结束。")

# 乔治的宇宙大爆炸

def georges_cosmic():
    print("你是乔治，与科学家女儿安妮一起用宇宙地图寻找外星宝藏。")
    stage = 1
    while True:
        if stage == 1:
            print("你们遇到黑洞。你要：\n1. 靠近黑洞探险 2. 绕开黑洞")
            c = input("你的选择：").strip()
            if c == '1':
                print("你们差点被吸进去，但学会了黑洞知识，成功脱险。")
                stage = 2
            else:
                print("你们错过了宝藏线索。游戏结束。")
                break
        elif stage == 2:
            print("你们发现一颗神秘小行星。你要：\n1. 登陆探索 2. 继续寻找")
            c = input("你的选择：").strip()
            if c == '1':
                print("你们找到外星宝藏，收获科学知识和友谊！胜利！")
                break
            else:
                print("你们继续旅行，收获更多宇宙知识。游戏开放结局！")
                break

# 超新星纪元

def super_nova_era():
    print("超新星爆发，13岁以上人类全部死亡。你是幸存儿童领袖。你要：\n1. 组织大家学习成人知识 2. 只顾玩耍")
    c = input("你的选择：").strip()
    if c == '1':
        print("你们建立了新的社会秩序，世界充满希望。胜利！")
    else:
        print("世界陷入混乱，最终大家明白了责任的重要。")

# 火星编年史

def martian_chronicles():
    print("你是第一批火星移民。你要：\n1. 探索火星文明 2. 建立人类基地")
    c = input("你的选择：").strip()
    if c == '1':
        print("你发现火星人遗迹，获得启示。\n你要：1. 保护遗迹 2. 占为己有")
        c2 = input("你的选择：").strip()
        if c2 == '1':
            print("你成为火星守护者，促进地球与火星的和平。胜利！")
        else:
            print("你引发冲突，火星文明消失。游戏结束。")
    else:
        print("你建立基地，但地球核战爆发，火星成为人类新家园。")

# 机器人诺比

def norby():
    print("你是太空学院学员杰夫，拥有会思考的机器人诺比。你要：\n1. 带诺比参加太空竞赛 2. 让诺比帮你做作业")
    c = input("你的选择：").strip()
    if c == '1':
        print("你们在竞赛中遇到危机，诺比用创造力救了大家，成为英雄！")
    else:
        print("诺比帮你作弊被发现，但他用幽默化解了危机。你们成为好朋友。")

# 永恒的终结

def end_of_eternity():
    print("你是‘永恒时空’组织成员，能穿越时间修正历史。你要：\n1. 服从命令消除灾难 2. 质疑永恒的意义")
    c = input("你的选择：").strip()
    if c == '2':
        print("你发现‘永恒’阻碍了人类进步，决定冒险改变历史。\n你要：1. 破坏时间力场 2. 离开组织")
        c2 = input("你的选择：").strip()
        if c2 == '1':
            print("你成功让人类重新拥有自由，世界充满变数和希望。胜利！")
        else:
            print("你离开组织，成为时间流浪者。游戏开放结局。")
    else:
        print("你服从命令，世界表面安定但失去活力。游戏结束。")

# 小灵通漫游未来

def xlt_future():
    print("你是小灵通，参观未来市。你要先去：\n1. 人工腮体验馆 2. 记忆芯片工厂 3. 复活动物园")
    c = input("你的选择：").strip()
    if c == '1':
        print("你体验了水下呼吸，学到生物科技知识。\n你还想去哪？(2/3/结束)")
        c2 = input().strip()
        if c2 == '2':
            print("你参观了记忆芯片工厂，了解脑机接口。未来无限可能！")
        elif c2 == '3':
            print("你见到复活的猛犸象，感叹科技的神奇。")
        else:
            print("未来之旅结束，收获满满！")
    elif c == '2':
        print("你参观了记忆芯片工厂，了解脑机接口。未来无限可能！")
    else:
        print("你见到复活的猛犸象，感叹科技的神奇。")

# 通天洞

def cave_of_light():
    print("你是远古少年‘勇’，要驯服火种。你要尝试：\n1. 木棍摩擦 2. 阳光曝晒 3. 求助长者")
    c = input("你的选择：").strip()
    if c == '1':
        print("你反复尝试，终于钻出火星，成为部落英雄！")
    elif c == '2':
        print("你用放大镜聚光，点燃了干草，大家欢呼！")
    else:
        print("长者教你技巧，你学会了钻木取火。")

# 暗夜有星

def star_in_dark():
    print("地球移居地下城，12岁男孩李星被评为‘思想者’。你要：\n1. 参加思想者训练 2. 探索地表世界")
    c = input("你的选择：").strip()
    if c == '1':
        print("你在训练中发现AI异常，勇敢揭露真相，成为英雄！")
    else:
        print("你偷偷来到地表，发现星空依然美丽，获得新希望。")

# === 传统经典儿童游戏 ===
def kangaroo_jump():
    print("袋鼠跳跳乐：你穿上麻布袋，准备和小伙伴一起跳到终点！")
    print("1. 用力起跳  2. 慢慢跳  3. 摔倒了怎么办？")
    c = input("你的选择：").strip()
    if c == '1':
        print("你跳得很快，领先大家！继续保持！")
    elif c == '2':
        print("你稳稳地跳，虽然慢但很安全。")
    else:
        print("你摔倒了，家长鼓励你站起来继续，加油！")
    print("最终你和大家一起到达终点，收获了快乐和勇气！")

def musical_chairs():
    print("抢椅子：音乐响起，大家围着椅子转圈。音乐突然停止！")
    print("1. 迅速抢椅子  2. 观察别人  3. 故意让给朋友")
    c = input("你的选择：").strip()
    if c == '1':
        print("你抢到了椅子，进入下一轮！")
    elif c == '2':
        print("你犹豫了一下，差点没抢到，下次要快点哦！")
    else:
        print("你让给了朋友，大家都夸你有爱心！")

def eagle_chick():
    print("老鹰捉小鸡：你想扮演谁？1. 老鹰 2. 母鸡 3. 小鸡")
    c = input("你的选择：").strip()
    if c == '1':
        print("你是老鹰，努力追小鸡，考验你的反应力！")
    elif c == '2':
        print("你是母鸡，张开双臂保护小鸡，大家都很信任你！")
    else:
        print("你是小鸡，紧跟母鸡，灵活躲避老鹰，团队合作最重要！")

def target_ring():
    print("靶环游戏：你有3次机会投掷沙包，目标是中心环。")
    score = 0
    for i in range(1,4):
        hit = input(f"第{i}次投掷，输入‘中’表示命中中心，其它为未中：").strip()
        if hit == '中':
            print("命中中心！得10分！")
            score += 10
        else:
            print("没中，再接再厉！")
    print(f"总分：{score}分。锻炼了你的手眼协调！")

def pingpong_relay():
    print("乒乓球接力赛：你和家长一起用球拍运球。途中遇到障碍！")
    print("1. 稳住慢慢走  2. 加速冲刺  3. 球掉了怎么办？")
    c = input("你的选择：").strip()
    if c == '1':
        print("你们配合默契，顺利完成接力！")
    elif c == '2':
        print("太快了，球差点掉，幸好及时稳住！")
    else:
        print("球掉了，捡起来继续，重在参与！")

def fruit_squat():
    print("水果蹲游戏：你是‘苹果’，听到‘苹果蹲’要蹲下，‘香蕉蹲’不能动。")
    print("1. 认真听口令  2. 故意搞怪  3. 帮助小伙伴")
    c = input("你的选择：").strip()
    if c == '1':
        print("你反应很快，赢得了比赛！")
    elif c == '2':
        print("你逗乐了大家，气氛很欢乐！")
    else:
        print("你帮助小伙伴，大家都很喜欢你！")

def puzzle_blocks():
    print("拼图与积木：你选择1. 拼图 2. 积木")
    c = input("你的选择：").strip()
    if c == '1':
        print("你完成了一幅漂亮的动物拼图，锻炼了观察力！")
    else:
        print("你用积木搭建了高高的城堡，大家都来参观！")

def riddle_game():
    print("猜谜游戏：‘红果子，麻点子，咬一口，甜丝丝’是什么？")
    ans = input("你的答案：").strip()
    if '草莓' in ans:
        print("答对了！你很聪明！")
    else:
        print("再想想哦，答案是‘草莓’！")

def role_play():
    print("角色扮演：你想扮演1. 警察 2. 小偷 3. 市民")
    c = input("你的选择：").strip()
    if c == '1':
        print("你抓住了小偷，大家为你鼓掌！")
    elif c == '2':
        print("你被警察追，体验了刺激的逃跑！")
    else:
        print("你见证了正义战胜邪恶，学会了守法！")

def jump_rope():
    print("律动跳绳：你选择1. 单人跳 2. 双人跳 3. 花样跳")
    c = input("你的选择：").strip()
    if c == '1':
        print("你跳得很稳，锻炼了身体！")
    elif c == '2':
        print("你和小伙伴配合默契，跳得很开心！")
    else:
        print("你挑战了交叉跳、双摇，大家都为你加油！")

# === 电子益智类游戏 ===
def star_kitchen():
    print("宝宝星际厨房：你是星际小厨师，选择1. 光波煎饼 2. 行星烧烤串 3. 创意汤锅")
    c = input("你的选择：").strip()
    if c == '1':
        print("你用机器人烤箱做出美味煎饼，获得星际美食奖章！")
    elif c == '2':
        print("你用飞碟锅烤出彩色串串，大家都来品尝！")
    else:
        print("你发明了新口味汤锅，获得创新奖！")

def traffic_coloring():
    print("儿童交通填色绘画：你选择1. 汽车 2. 飞机 3. 红绿灯")
    c = input("你的选择：").strip()
    if c == '1':
        print("你给汽车涂上了彩虹色，认识了交通标志！")
    elif c == '2':
        print("你画的飞机飞上了蓝天，学会了安全知识！")
    else:
        print("你学会了红灯停、绿灯行，成为交通小卫士！")

def fruit_memory():
    print("儿童水果记忆游戏：你翻开卡片，配对相同水果。1. 草莓 2. 香蕉 3. 苹果")
    c = input("你先翻哪一对？(1/2/3)").strip()
    print("配对成功，有动画奖励！继续挑战更高难度吧！")

def smart_car():
    print("儿童益智汽车：你驾驶卡通汽车穿越迷宫。遇到红灯，怎么办？1. 停下 2. 继续开")
    c = input("你的选择：").strip()
    if c == '1':
        print("你遵守交通规则，顺利通关！")
    else:
        print("你被扣分，下次要注意红灯哦！")

def little_builder():
    print("小小建筑师：你设计1. 房屋 2. 花园 3. 城堡")
    c = input("你的选择：").strip()
    print(f"你建造了漂亮的{['房屋','花园','城堡'][int(c)-1]}，大家都来参观！")

def animal_park():
    print("动物乐园：你想和哪种动物互动？1. 大象 2. 长颈鹿 3. 熊猫")
    c = input("你的选择：").strip()
    print(f"你给{['大象','长颈鹿','熊猫'][int(c)-1]}喂食、拍照，学到了动物知识！")

def minecraft_clone():
    print("我的世界：你可以1. 建造房屋 2. 种植作物 3. 挑战怪物")
    c = input("你的选择：").strip()
    if c == '1':
        print("你建了一个温馨的家园，邀请朋友参观！")
    elif c == '2':
        print("你种下了小麦和胡萝卜，体验农场生活！")
    else:
        print("你勇敢挑战怪物，获得了宝藏！")

def snake_battle():
    print("贪吃蛇大作战：你控制小蛇吃食物，1. 向上 2. 向左 3. 向右 4. 向下")
    for i in range(3):
        c = input(f"第{i+1}步，选择方向(1/2/3/4)：").strip()
        print("小蛇变长了，注意别撞墙哦！")
    print("你获得高分，成为贪吃蛇高手！")

def tangping_game():
    print("躺平发育：你扮演小人收集资源，1. 建造防御 2. 升级装备 3. 抵御怪物")
    c = input("你的选择：").strip()
    if c == '1':
        print("你建起了坚固的堡垒，成功防守！")
    elif c == '2':
        print("你升级了武器，怪物被击退！")
    else:
        print("你和队友配合，守住了阵地！")

def draw_stickman():
    print("画火柴人3：你用画笔绘制火柴人，1. 画跳跃动作 2. 画射击动作 3. 画滑梯")
    c = input("你的选择：").strip()
    print("你完成了创意关卡，火柴人顺利通关，发挥了你的想象力！")
