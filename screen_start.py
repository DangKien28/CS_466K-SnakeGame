import pygame
from setting import *
from ui import Button, draw_text_center

class StatsScreen:
    def __init__(self, screen, db):
        self.screen = screen
        self.db = db
        self.font_text = pygame.font.SysFont("Arial", 24)
        self.font_title = pygame.font.SysFont("Arial", 50, bold=True)
        self.btn_back = Button(300, 500, 200, 50, "Back", pygame.font.SysFont("Arial", 30))

    def run(self, events):
        mouse_pos = pygame.mouse.get_pos()
        self.screen.fill(BLACK)
        draw_text_center(self.screen, "HISTORY", self.font_title, BLUE, SCREEN_WIDTH/2, 80)

        # Vẽ bảng
        pygame.draw.line(self.screen, WHITE, (150, 140), (650, 140), 2)
        draw_text_center(self.screen, "Time", self.font_text, GRAY, 250, 160)
        draw_text_center(self.screen, "Score", self.font_text, GRAY, 550, 160)

        # Lấy dữ liệu
        records = self.db.get_top_records()
        start_y = 200
        
        for i, (score, time) in enumerate(records):
            y = start_y + (i * 30)
            draw_text_center(self.screen, time, self.font_text, WHITE, 250, y)
            draw_text_center(self.screen, str(score), self.font_text, GREEN, 550, y)

        self.btn_back.check_hover(mouse_pos)
        self.btn_back.draw(self.screen)

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.btn_back.is_clicked(mouse_pos):
                    return MENU
        return None