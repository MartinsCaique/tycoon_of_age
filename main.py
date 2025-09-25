import pygame
import sys
from core.game_engine import GameEngine
from utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Capitalism Tycoon - Era do Osso")
    
    game_engine = GameEngine(screen)
    game_engine.run()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()