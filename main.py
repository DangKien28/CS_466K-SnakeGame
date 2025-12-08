import pygame
import sys
from setting import *
from database import Database
#các màn hình quản lý
from screen_menu import MenuScreen
from screen_game import GameScreen
from screen_setting import SettingsScreen
from screen_start import StatsScreen

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Snake Game CS_466_K')
clock = pygame.time.Clock()

db = Database()
menu_screen = MenuScreen(screen)
game_screen = GameScreen(screen, db)
settings_screen = SettingsScreen(screen)
stats_screen = StatsScreen(screen, db)

current_state = MENU

def main():
    global current_state
    
    while True:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                db.close()
                pygame.quit()
                sys.exit()

        next_state = None

        if current_state == MENU:
            next_state = menu_screen.run(events)
        
        elif current_state == GAME:
            next_state = game_screen.run(events)
            
        elif current_state == SETTINGS:
            next_state = settings_screen.run(events)
            
        elif current_state == STATS:
            next_state = stats_screen.run(events)

        if next_state is not None:
            current_state = next_state

        pygame.display.update()
        clock.tick(GAME_CONFIG['speed'])

if __name__ == "__main__":
    main()