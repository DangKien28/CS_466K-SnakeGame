# snake.py
import pygame
from setting import BLOCK_SIZE, BLACK, GREEN

class Snake:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
        self.body = [[x, y]]
        
        self.x_change = 0
        self.y_change = 0

    def change_direction(self, direction):
        """Thay đổi hướng di chuyển dựa trên phím bấm"""
        if direction == 'LEFT' and self.x_change == 0:
            self.x_change = -BLOCK_SIZE
            self.y_change = 0
        elif direction == 'RIGHT' and self.x_change == 0:
            self.x_change = BLOCK_SIZE
            self.y_change = 0
        elif direction == 'UP' and self.y_change == 0:
            self.y_change = -BLOCK_SIZE
            self.x_change = 0
        elif direction == 'DOWN' and self.y_change == 0:
            self.y_change = BLOCK_SIZE
            self.x_change = 0

    def move(self):
        """Cập nhật vị trí mới của đầu rắn"""
        self.x += self.x_change
        self.y += self.y_change

    def grow(self):
        """Thêm đầu mới vào danh sách thân rắn"""
        self.body.append([self.x, self.y])

    def trim(self):
        """Xóa phần đuôi khi di chuyển (nếu không ăn mồi)"""
        if len(self.body) > 1:
            del self.body[0]

    def draw(self, surface):
        """Vẽ rắn lên màn hình"""
        for block in self.body:
            pygame.draw.rect(surface, BLACK, [block[0], block[1], BLOCK_SIZE, BLOCK_SIZE])