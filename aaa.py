import pygame
import sys

# 初始化pygame
pygame.init()

# 游戏设置
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
BLOCK_SIZE = 40

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)

# 创建屏幕
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("推箱子游戏")

# 字体设置
font = pygame.font.Font(None, 36)

# 关卡地图（0-空地，1-墙，2-目标点，3-箱子，4-玩家）
levels = [
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 0, 1, 1, 1, 1, 0, 0, 1],
        [1, 0, 0, 2, 0, 0, 1, 0, 0, 1],
        [1, 0, 0, 3, 0, 0, 1, 0, 0, 1],
        [1, 0, 0, 0, 3, 3, 2, 0, 0, 1],
        [1, 0, 0, 4, 0, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ],
    [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 0, 1, 1, 1, 1],
        [1, 0, 1, 1, 0, 0, 2, 0, 2, 1],
        [1, 0, 1, 0, 0, 3, 3, 0, 2, 1],
        [1, 0, 1, 0, 3, 0, 0, 0, 2, 1],
        [1, 0, 0, 0, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 4, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ]
]

current_level = 0
player_pos = [0, 0]

# 初始化游戏
def init_game():
    global player_pos
    # 找到玩家位置
    for y in range(len(levels[current_level])):
        for x in range(len(levels[current_level][y])):
            if levels[current_level][y][x] == 4:
                player_pos = [x, y]
                break

# 绘制游戏元素
def draw_elements():
    screen.fill(WHITE)
    
    for y in range(len(levels[current_level])):
        for x in range(len(levels[current_level][y])):
            rect = pygame.Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            
            # 绘制墙
            if levels[current_level][y][x] == 1:
                pygame.draw.rect(screen, GRAY, rect)
                pygame.draw.rect(screen, BLACK, rect, 2)
            
            # 绘制目标点
            if levels[current_level][y][x] == 2:
                pygame.draw.rect(screen, WHITE, rect)
                pygame.draw.circle(screen, RED, 
                                  (x * BLOCK_SIZE + BLOCK_SIZE // 2, y * BLOCK_SIZE + BLOCK_SIZE // 2), 
                                  BLOCK_SIZE // 4)
            
            # 绘制箱子
            if levels[current_level][y][x] == 3:
                pygame.draw.rect(screen, BROWN, rect)
                pygame.draw.rect(screen, BLACK, rect, 2)
            
            # 绘制箱子在目标点上
            if levels[current_level][y][x] == 5:
                pygame.draw.circle(screen, RED, 
                                  (x * BLOCK_SIZE + BLOCK_SIZE // 2, y * BLOCK_SIZE + BLOCK_SIZE // 2), 
                                  BLOCK_SIZE // 4)
                pygame.draw.rect(screen, BROWN, rect)
                pygame.draw.rect(screen, BLACK, rect, 2)
            
            # 绘制玩家
            if levels[current_level][y][x] == 4:
                pygame.draw.rect(screen, WHITE, rect)
                pygame.draw.circle(screen, BLUE, 
                                  (x * BLOCK_SIZE + BLOCK_SIZE // 2, y * BLOCK_SIZE + BLOCK_SIZE // 2), 
                                  BLOCK_SIZE // 3)
            
            # 绘制玩家在目标点上
            if levels[current_level][y][x] == 6:
                pygame.draw.circle(screen, RED, 
                                  (x * BLOCK_SIZE + BLOCK_SIZE // 2, y * BLOCK_SIZE + BLOCK_SIZE // 2), 
                                  BLOCK_SIZE // 4)
                pygame.draw.circle(screen, BLUE, 
                                  (x * BLOCK_SIZE + BLOCK_SIZE // 2, y * BLOCK_SIZE + BLOCK_SIZE // 2), 
                                  BLOCK_SIZE // 3)
    
    # 绘制关卡信息
    level_text = font.render(f"关卡: {current_level + 1}/{len(levels)}", True, BLACK)
    screen.blit(level_text, (10, 10))

# 检查关卡是否完成
def check_level_complete():
    for y in range(len(levels[current_level])):
        for x in range(len(levels[current_level][y])):
            if levels[current_level][y][x] == 2 or levels[current_level][y][x] == 3:
                return False
    return True

# 移动玩家
def move_player(dx, dy):
    global player_pos
    
    new_x = player_pos[0] + dx
    new_y = player_pos[1] + dy
    
    # 检查新位置是否是墙
    if levels[current_level][new_y][new_x] == 1:
        return
    
    # 检查新位置是否是箱子或箱子在目标点上
    if levels[current_level][new_y][new_x] in [3, 5]:
        # 箱子要移动到的位置
        box_new_x = new_x + dx
        box_new_y = new_y + dy
        
        # 检查箱子新位置是否合法
        if levels[current_level][box_new_y][box_new_x] in [0, 2]:
            # 移动箱子
            if levels[current_level][box_new_y][box_new_x] == 2:
                levels[current_level][box_new_y][box_new_x] = 5  # 箱子在目标点上
            else:
                levels[current_level][box_new_y][box_new_x] = 3  # 普通箱子
            
            # 原来的箱子位置
            if levels[current_level][new_y][new_x] == 5:
                levels[current_level][new_y][new_x] = 2  # 目标点
            else:
                levels[current_level][new_y][new_x] = 0  # 空地
        else:
            return
    
    # 移动玩家
    old_x = player_pos[0]
    old_y = player_pos[1]
    
    # 更新旧位置
    if levels[current_level][old_y][old_x] == 4:
        levels[current_level][old_y][old_x] = 0
    elif levels[current_level][old_y][old_x] == 6:
        levels[current_level][old_y][old_x] = 2
    
    # 更新新位置
    if levels[current_level][new_y][new_x] == 2:
        levels[current_level][new_y][new_x] = 6  # 玩家在目标点上
    else:
        levels[current_level][new_y][new_x] = 4  # 普通玩家位置
    
    # 更新玩家位置
    player_pos = [new_x, new_y]

# 主游戏循环
def main():
    global current_level
    init_game()
    
    clock = pygame.time.Clock()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # 键盘控制
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    move_player(0, -1)
                elif event.key == pygame.K_DOWN:
                    move_player(0, 1)
                elif event.key == pygame.K_LEFT:
                    move_player(-1, 0)
                elif event.key == pygame.K_RIGHT:
                    move_player(1, 0)
                elif event.key == pygame.K_r:
                    # 重新开始当前关卡
                    init_game()
            
            # 鼠标控制（可选）
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    grid_x = mouse_x // BLOCK_SIZE
                    grid_y = mouse_y // BLOCK_SIZE
                    
                    # 计算玩家到点击位置的方向
                    dx = grid_x - player_pos[0]
                    dy = grid_y - player_pos[1]
                    
                    # 只允许上下左右移动
                    if abs(dx) > abs(dy):
                        dy = 0
                        dx = 1 if dx > 0 else -1
                    else:
                        dx = 0
                        dy = 1 if dy > 0 else -1
                    
                    move_player(dx, dy)
        
        # 绘制游戏
        draw_elements()
        
        # 检查关卡是否完成
        if check_level_complete():
            level_complete_text = font.render("关卡完成！", True, GREEN)
            screen.blit(level_complete_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50))
            
            next_level_text = font.render("按任意键进入下一关", True, BLACK)
            screen.blit(next_level_text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 10))
            
            pygame.display.flip()
            
            # 等待玩家按键
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN:
                        waiting = False
                        current_level += 1
                        if current_level >= len(levels):
                            # 所有关卡完成
                            screen.fill(WHITE)
                            game_complete_text = font.render("游戏完成！", True, RED)
                            screen.blit(game_complete_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50))
                            pygame.display.flip()
                            pygame.time.delay(3000)
                            pygame.quit()
                            sys.exit()
                        init_game()
        
        pygame.display.flip()
        clock.tick(30)

if __name__ == "__main__":
    main()