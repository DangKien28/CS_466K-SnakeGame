# screen_menu.py
import pygame
import sys
from setting import *
from ui import Button, draw_text_center

class MenuScreen:
    def __init__(self, screen):
        self.screen = screen
        # Khởi tạo các nút
        self.btn_play = Button(300, 200, 200, 50, "Play", pygame.font.SysFont("Arial", 30))
        self.btn_settings = Button(300, 270, 200, 50, "Setting", pygame.font.SysFont("Arial", 30))
        self.btn_stats = Button(300, 340, 200, 50, "Statistical", pygame.font.SysFont("Arial", 30))
        self.btn_quit = Button(300, 410, 200, 50, "Exit", pygame.font.SysFont("Arial", 30))
        self.font_title = pygame.font.SysFont("Arial", 50, bold=True)

    def run(self, events):
        """Vẽ menu và xử lý sự kiện, trả về trạng thái tiếp theo"""
        mouse_pos = pygame.mouse.get_pos()
        self.screen.fill(BLACK)
        
        draw_text_center(self.screen, "Snake Game", self.font_title, GREEN, SCREEN_WIDTH/2, 100)

        buttons = [self.btn_play, self.btn_settings, self.btn_stats, self.btn_quit]
        for btn in buttons:
            btn.check_hover(mouse_pos)
            btn.draw(self.screen)

        next_state = None

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.btn_play.is_clicked(mouse_pos):
                    next_state = GAME
                elif self.btn_settings.is_clicked(mouse_pos):
                    next_state = SETTINGS
                elif self.btn_stats.is_clicked(mouse_pos):
                    next_state = STATS
                elif self.btn_quit.is_clicked(mouse_pos):
                    pygame.quit()
                    sys.exit()
        
        return next_state