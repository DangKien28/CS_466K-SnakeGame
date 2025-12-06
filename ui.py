# ui.py
import pygame
from setting import *

class Button:
    def __init__(self, x, y, width, height, text, font, color=GRAY, hover_color=WHITE):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False

    def draw(self, surface):
        # Đổi màu khi chuột di vào
        current_color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(surface, current_color, self.rect)
        pygame.draw.rect(surface, BLACK, self.rect, 2) # Viền nút

        # Vẽ text căn giữa nút
        text_surf = self.font.render(self.text, True, BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def check_hover(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

def draw_text_center(surface, text, font, color, center_x, center_y):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect(center=(center_x, center_y))
    surface.blit(text_obj, text_rect)