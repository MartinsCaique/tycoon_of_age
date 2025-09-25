import pygame
from ui.base_screen import BaseScreen
from ui.components.button import Button
from utils.constants import *

class IntroScreen(BaseScreen):
    def __init__(self, screen, ui_manager):
        super().__init__(screen)
        self.ui_manager = ui_manager
        self.continue_button = Button(
            BUTTONS["continue_intro"],
            "Começar Jornada",
            self.start_game,
            FONT_MEDIUM,
            GREEN
        )
        
    def start_game(self):
        self.ui_manager.change_screen("game")
    
    def handle_event(self, event):
        self.continue_button.handle_event(event)
    
    def update(self, dt):
        pass
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Título
        title_text = FONT_LARGE.render("Capitalism Tycoon", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title_text, title_rect)
        
        # Subtítulo
        subtitle_text = FONT_MEDIUM.render("Era Pré-Histórica", True, WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Descrição
        desc_lines = [
            "Bem-vindo à era das cavernas!",
            "",
            "Colete ossos clicando na tela",
            "Use ossos para comprar upgrades",
            "Ganhe pernis aleatoriamente",
            "Evolua através das eras!"
        ]
        
        y_offset = 280
        for line in desc_lines:
            if line:
                text = FONT_SMALL.render(line, True, WHITE)
                text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                self.screen.blit(text, text_rect)
            y_offset += 30
        
        # Botão continuar
        self.continue_button.draw(self.screen)
