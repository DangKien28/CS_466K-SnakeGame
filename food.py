# food.py
import pygame
import random
from setting import SCREEN_WIDTH, SCREEN_HEIGHT, BLOCK_SIZE, RED

class Food:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.spawn()

    def spawn(self):
        """Tạo vị trí ngẫu nhiên cho mồi"""
        # Tính toán để mồi luôn nằm khít trong lưới (grid)
        self.x = round(random.randrange(0, SCREEN_WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
        self.y = round(random.randrange(0, SCREEN_HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE

    def draw(self, surface):
        """Vẽ mồi lên màn hình"""
        pygame.draw.rect(surface, RED, [self.x, self.y, BLOCK_SIZE, BLOCK_SIZE])