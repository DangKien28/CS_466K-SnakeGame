import pygame
from setting import *
from ui import Button, draw_text_center

class SettingsScreen:
    def __init__(self, screen):
        self.screen = screen
        self.font_text = pygame.font.SysFont("Arial", 30)
        self.font_title = pygame.font.SysFont("Arial", 50, bold=True)
        
        self.btn_slow = Button(150, 250, 150, 50, "Slow", self.font_text)
        self.btn_normal = Button(325, 250, 150, 50, "Normal", self.font_text)
        self.btn_fast = Button(500, 250, 150, 50, "Fast", self.font_text)
        self.btn_back = Button(300, 500, 200, 50, "Back", self.font_text)

    def run(self, events):
        mouse_pos = pygame.mouse.get_pos()
        self.screen.fill(BLACK)
        draw_text_center(self.screen, "Speed", self.font_title, BLUE, SCREEN_WIDTH/2, 100)

        # Cập nhật màu nút dựa trên tốc độ hiện tại
        current_speed = GAME_CONFIG['speed']
        self.btn_slow.color = GREEN if current_speed == 10 else GRAY
        self.btn_normal.color = GREEN if current_speed == 15 else GRAY
        self.btn_fast.color = GREEN if current_speed == 25 else GRAY

        # Vẽ nút
        buttons = [self.btn_slow, self.btn_normal, self.btn_fast, self.btn_back]
        for btn in buttons:
            btn.check_hover(mouse_pos)
            btn.draw(self.screen)

        # Xử lý sự kiện
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.btn_slow.is_clicked(mouse_pos): GAME_CONFIG['speed'] = 10
                elif self.btn_normal.is_clicked(mouse_pos): GAME_CONFIG['speed'] = 15
                elif self.btn_fast.is_clicked(mouse_pos): GAME_CONFIG['speed'] = 25
                elif self.btn_back.is_clicked(mouse_pos): return MENU
        
        return None