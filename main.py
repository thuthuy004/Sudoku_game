# sudoku_game.py
import pygame
import os
from grid import Grid

# Đặt vị trí cửa sổ
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (400, 100)

# Khởi tạo pygame
pygame.init()
surface = pygame.display.set_mode((1200, 900))
pygame.display.set_caption('SUDOKU')

game_font = pygame.font.SysFont('Arial', 50)
game_font2 = pygame.font.SysFont('Arial', 30)

grid = Grid(pygame, game_font)
running = True

clock = pygame.time.Clock()
start_time = pygame.time.get_ticks()

# Vòng lặp game
while running:
    surface.fill((250, 250, 250))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and not grid.win:
            pos = pygame.mouse.get_pos()
            grid.get_mouse_click(pos[0], pos[1])
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                grid.restart()
                start_time = pygame.time.get_ticks()
            else:
                grid.handle_key_input(event.key)

    grid.draw_all(pygame, surface)

    if grid.win:
        won_surface = game_font2.render("You Won!", False, (0, 100, 0))
        surface.blit(won_surface, (950, 650))

        press_space_surf = game_font2.render("Press SPACE to restart", False, (0, 100, 0))
        surface.blit(press_space_surf, (900, 700))

        # Thời gian chơi
        elapsed_time = (pygame.time.get_ticks() - start_time) // 1000
        time_surface = game_font2.render(f"Time: {elapsed_time}s", False, (0, 0, 255))
        surface.blit(time_surface, (950, 750))

    pygame.display.flip()
    clock.tick(30)

