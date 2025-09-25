import pygame
from ui.screens.intro_screen import IntroScreen
from ui.screens.game_screen import GameScreen
from ui.screens.shop_screen import ShopScreen
from ui.screens.roulette_screen import RouletteScreen
from ui.screens.ending_screen import EndingScreen

class UIManager:
    def __init__(self, screen, game_state, systems):
        self.screen = screen
        self.game_state = game_state
        self.systems = systems
        self.current_screen_name = "intro"
        
        # Inicializa todas as telas
        self.screens = {
            "intro": IntroScreen(screen, self),
            "game": GameScreen(screen, self, game_state, systems["event_system"], systems.get("roulette_system"), systems.get("audio_system")),
            "shop": ShopScreen(screen, self, game_state, systems["shop_system"]),
            "roulette": RouletteScreen(screen, self, game_state, systems["roulette_system"]),
            "ending": EndingScreen(screen, self, game_state)
        }
        
        self.current_screen = self.screens[self.current_screen_name]
    
    def change_screen(self, screen_name):
        """Muda para uma nova tela"""
        if screen_name in self.screens:
            if self.current_screen:
                self.current_screen.exit()
            
            self.current_screen_name = screen_name
            self.current_screen = self.screens[screen_name]
            self.current_screen.enter()
    
    def handle_event(self, event):
        """Repassa eventos para a tela atual"""
        if self.current_screen:
            self.current_screen.handle_event(event)
    
    def update(self, dt):
        """Atualiza a tela atual"""
        if self.current_screen:
            self.current_screen.update(dt)
    
    def draw(self):
        """Desenha a tela atual"""
        if self.current_screen:
            self.current_screen.draw()