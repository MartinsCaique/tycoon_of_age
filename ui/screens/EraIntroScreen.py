import pygame
from ui.base_screen import BaseScreen
from ui.components.button import Button
from utils.constants import *

class EraIntroScreen(BaseScreen):
    def __init__(self, screen, ui_manager, era, game_state):
        super().__init__(screen)
        self.ui_manager = ui_manager
        self.era = era
        self.game_state = game_state
        
        self.continue_button = Button(
            BUTTONS["continue_intro"],
            "Começar Era",
            self.start_era,
            FONT_MEDIUM,
            GREEN
        )
    
    def start_era(self):
        # Seta a era atual do game_state e volta para a tela de jogo
        self.game_state.current_era_index += 1
        self.game_state.current_era = self.era
        self.game_state._initialize_resources()
        self.ui_manager.change_screen("game")
    
    def handle_event(self, event):
        self.continue_button.handle_event(event)
    
    def update(self, dt):
        pass
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Título da Era
        title_text = FONT_LARGE.render(f"Era: {self.era.name}", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title_text, title_rect)
        
        # Descrição da Era
        desc_lines = [
            f"Prepare-se para a {self.era.name}!",
            "",
            f"Moeda Principal: {self.era.currency_names['primary']}",
            f"Moeda Secundária: {self.era.currency_names['secondary']}",
            f"Total de Itens na Loja: {len(self.era.get_shop_items())}"
        ]
        
        y_offset = 250
        for line in desc_lines:
            text = FONT_SMALL.render(line, True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 30
        
        # Botão continuar
        self.continue_button.draw(self.screen)
