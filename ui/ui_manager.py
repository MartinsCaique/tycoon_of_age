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
            "intro": IntroScreen(screen, self, next_era=None),
            "game": GameScreen(
                screen, 
                self, 
                game_state, 
                systems["event_system"], 
                systems.get("roulette_system"), 
                systems.get("audio_system")
            ),
            "shop": ShopScreen(screen, self, game_state, systems["shop_system"]),
            "roulette": RouletteScreen(screen, self, game_state, systems["roulette_system"]),
            "ending": EndingScreen(screen, self, game_state)
        }

        self.current_screen = self.screens[self.current_screen_name]

        # Conecta o UIManager ao GameState para progressão de eras
        self.game_state.ui_manager = self

    # ----------------------------
    # Troca de tela
    # ----------------------------
    def change_screen(self, screen_name, **kwargs):
        """Muda para uma nova tela e inicializa se necessário."""
        if self.current_screen:
            # Chama exit na tela atual se existir
            if hasattr(self.current_screen, "exit"):
                self.current_screen.exit()

        # Tela Intro com próxima era
        if screen_name == "intro":
            next_era = kwargs.get("next_era", None)
            self.screens["intro"] = IntroScreen(self.screen, self, next_era=next_era)
            self.current_screen = self.screens["intro"]

        # Troca para telas já existentes
        elif screen_name in self.screens:
            self.current_screen_name = screen_name
            self.current_screen = self.screens[screen_name]

        # Chama enter se existir
        if hasattr(self.current_screen, "enter"):
            self.current_screen.enter()

    # ----------------------------
    # Eventos
    # ----------------------------
    def handle_event(self, event):
        if self.current_screen and hasattr(self.current_screen, "handle_event"):
            self.current_screen.handle_event(event)

    # ----------------------------
    # Atualização
    # ----------------------------
    def update(self, dt):
        if self.current_screen and hasattr(self.current_screen, "update"):
            self.current_screen.update(dt)

    # ----------------------------
    # Desenho
    # ----------------------------
    def draw(self):
        if self.current_screen and hasattr(self.current_screen, "draw"):
            self.current_screen.draw()

    # ----------------------------
    # Função auxiliar para avançar de era
    # ----------------------------
    def start_next_era(self):
        """Chamado pela IntroScreen ao clicar em 'Começar Jornada'."""
        if hasattr(self.game_state, "next_era_instance"):
            self.game_state.advance_to_next_era()
