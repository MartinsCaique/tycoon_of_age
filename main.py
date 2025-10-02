from utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT
from core.game_engine import GameEngine
import pygame
import sys


def main():
    pygame.init()
    # pygame_emojis.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Capitalism Tycoon - Era do Osso")
    
    game_engine = GameEngine(screen)
    game_engine.run()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()