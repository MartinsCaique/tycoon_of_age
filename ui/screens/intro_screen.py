import pygame
from ui.base_screen import BaseScreen
from ui.components.button import Button
from utils.constants import *

class IntroScreen(BaseScreen):
    def __init__(self, screen, ui_manager, next_era=None):
        super().__init__(screen)
        self.ui_manager = ui_manager
        self.next_era = next_era

        # Botão maior e centralizado
        button_width = 250
        button_height = 60
        button_x = (SCREEN_WIDTH - button_width) // 2
        button_y = 400  # posição vertical
        self.continue_button = Button(
            pygame.Rect(button_x, button_y, button_width, button_height),
            "Começar Jornada",
            self.start_game,
            FONT_MEDIUM,
            GREEN
        )
        
        # Dados dinâmicos da era
        if self.next_era:
            self.era_name = getattr(self.next_era, "name", "Era Desconhecida")
            if hasattr(self.next_era, "get_intro_lines"):
                self.desc_lines = self.next_era.get_intro_lines()
            elif hasattr(self.next_era, "intro_lines"):
                self.desc_lines = self.next_era.intro_lines
            else:
                self.desc_lines = ["Prepare-se para a nova era!"]
        else:
            self.era_name = "Era Inicial"
            self.desc_lines = ["Bem-vindo!", "Clique para começar."]

    def start_game(self):
        if self.next_era:
            self.ui_manager.game_state.advance_to_next_era()
        else:
            self.ui_manager.change_screen("game")
    
    def handle_event(self, event):
        self.continue_button.handle_event(event)
    
    def update(self, dt):
        pass
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Título do jogo
        title_text = FONT_LARGE.render("Capitalism Tycoon", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title_text, title_rect)
        
        # Subtítulo com o nome da era
        subtitle_text = FONT_MEDIUM.render(self.era_name, True, WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Descrição dinâmica da era
        y_offset = 280
        for line in self.desc_lines:
            if line:
                text = FONT_SMALL.render(line, True, WHITE)
                text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                self.screen.blit(text, text_rect)
            y_offset += 30
        
        # Botão de continuar
        self.continue_button.draw(self.screen)
