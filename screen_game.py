# screen_game.py
import pygame
from setting import *
from snake import Snake
from food import Food
from database import Database
from ui import Button, draw_text_center

class GameScreen:
    def __init__(self, screen, db):
        self.screen = screen
        self.db = db
        self.font_text = pygame.font.SysFont("Arial", 30)
        self.font_title = pygame.font.SysFont("Arial", 50, bold=True)
        
        self.btn_restart = Button(200, 400, 180, 50, "Play again", self.font_text)
        self.btn_home = Button(420, 400, 180, 50, "Home Menu", self.font_text)
        
        self.reset()

    def reset(self):
        """Khởi tạo lại dữ liệu game mới"""
        self.snake = Snake(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.food = Food()
        self.score = 0
        self.is_paused = True
        self.is_game_over = False
        self.saved_to_db = False

    def run(self, events):
        self.screen.fill(BLACK)
        
        if not self.is_game_over:
            return self.logic_playing(events)
        else:
            return self.logic_game_over(events)

    def logic_playing(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.is_paused = not self.is_paused
                if not self.is_paused:
                    if event.key == pygame.K_LEFT: self.snake.change_direction('LEFT')
                    elif event.key == pygame.K_RIGHT: self.snake.change_direction('RIGHT')
                    elif event.key == pygame.K_UP: self.snake.change_direction('UP')
                    elif event.key == pygame.K_DOWN: self.snake.change_direction('DOWN')

        if not self.is_paused:
            self.snake.move()
            self.snake.grow()
            
            if self.snake.x == self.food.x and self.snake.y == self.food.y:
                self.food.spawn()
                self.score += 10
            else:
                self.snake.trim()

            if (self.snake.x >= SCREEN_WIDTH or self.snake.x < 0 or 
                self.snake.y >= SCREEN_HEIGHT or self.snake.y < 0):
                self.is_game_over = True
            
            for block in self.snake.body[:-1]:
                if block == [self.snake.x, self.snake.y]:
                    self.is_game_over = True

        self.screen.fill(BLUE if not self.is_paused else DARK_GRAY)
        self.food.draw(self.screen)
        self.snake.draw(self.screen)
        
        score_text = self.font_text.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        if self.is_paused:
            self.draw_overlay("Press SPACE to start")
        
        return None

    def logic_game_over(self, events):
        if not self.saved_to_db:
            self.db.add_record(self.score)
            self.saved_to_db = True

        mouse_pos = pygame.mouse.get_pos()
        
        draw_text_center(self.screen, "END!", self.font_title, RED, SCREEN_WIDTH/2, 150)
        draw_text_center(self.screen, f"TOTAL SCORE: {self.score}", self.font_text, WHITE, SCREEN_WIDTH/2, 250)
        
        self.btn_restart.check_hover(mouse_pos)
        self.btn_home.check_hover(mouse_pos)
        self.btn_restart.draw(self.screen)
        self.btn_home.draw(self.screen)

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.btn_restart.is_clicked(mouse_pos):
                    self.reset()
                    return None 
                elif self.btn_home.is_clicked(mouse_pos):
                    self.reset()
                    return MENU 
        return None

    def draw_overlay(self, text):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0,0))
        draw_text_center(self.screen, text, self.font_text, WHITE, SCREEN_WIDTH/2, SCREEN_HEIGHT/2)