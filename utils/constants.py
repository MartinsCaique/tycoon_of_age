import pygame
import os

# Inicializa o Pygame
pygame.init()
pygame.font.init()

# Configurações da Tela
SCREEN_WIDTH = 360
SCREEN_HEIGHT = 640
FPS = 60

# Cores
WHITE = (255, 255, 255)
WHITE50 = (255, 255, 255, 128)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)
GREEN = (34, 139, 34)
GOLD = (255, 215, 0)
RED = (220, 20, 60)
BLUE = (30, 144, 255)
GRAY = (128, 128, 128)
LIGHT_GRAY = (211, 211, 211)
DARK_GRAY = (64, 64, 64)
DARK_GREEN = (0, 100, 0)

# Fontes
FONT_LARGE = pygame.font.Font(None, 48)
FONT_MEDIUM = pygame.font.Font(None, 36)
FONT_SMALL = pygame.font.Font(None, 24)
FONT_TINY = pygame.font.Font(None, 18)

# Botões (Retângulos estáticos)
BUTTONS = {
    "click_area": pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT),
    "shop_button": pygame.Rect(SCREEN_WIDTH - 120, 30, 100, 40),
    "roulette_button": pygame.Rect(SCREEN_WIDTH - 120, 80, 100, 40),
    "back_button": pygame.Rect(20, 20, 100, 40),
    "continue_intro": pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 100, 200, 50),
    "continue_ending": pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 100, 200, 50)
}

# Configurações de Efeitos Visuais
FLOATING_ICON_SETTINGS = {
    "bone": {
        "size": (32, 32),
        "speed": -80,
        "duration": 1.5,
        "fade_start": 0.8
    },
    "pernil": {
        "size": (40, 40),
        "speed": -100,
        "duration": 2.0,
        "fade_start": 0.6   
    }
}

# Configurações de Áudio
AUDIO_SETTINGS = {
    "background_music_volume": 0.3,
    "sfx_volume": 0.5,
    "music_fade_duration": 2000  # ms
}

# Caminhos de Áudio
AUDIO_PATHS = {
    "prehistoric": {
        "background": "./assets/audio/prehistoric/backgroundSoundGamePre.mp3",
        "click": "./assets/audio/prehistoric/getBone.mp3",
        "purchase": "./assets/audio/prehistoric/pushButton.mp3",
        "pernil_gift": "./assets/audio/prehistoric/getGift_pre.mp3"
    },
    "egypt": {
        "background": "./assets/audio/prehistoric/backgroundSoundGameEgypt.mp3",
        "click": "./assets/audio/prehistoric/getBone.mp3",
        "purchase": "./assets/audio/prehistoric/pushButton.mp3",
        "pernil_gift": "./assets/audio/prehistoric/getGift_pre.mp3"
    },
}