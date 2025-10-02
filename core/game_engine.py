# SEU CÓDIGO MODIFICADO PARA INCLUIR O DEBUGGER:

import pygame
from core.game_state import GameState
from core.event_system import EventSystem
from ui.ui_manager import UIManager
from systems.production_system import ProductionSystem
from systems.shop_system import ShopSystem
from systems.roulette_system import RouletteSystem
from systems.event_system import RandomEventSystem
from systems.audio_system import AudioSystem
from utils.constants import FPS
# ADICIONAR ESTA LINHA:

class GameEngine:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Inicializa sistemas
        self.event_system = EventSystem()
        
        # Inicializa estado do jogo (precisa do event_system)
        self.game_state = GameState(self.event_system)
        self.production_system = ProductionSystem(self.game_state)
        self.audio_system = AudioSystem()
        self.shop_system = ShopSystem(self.game_state, self.audio_system)
        self.roulette_system = RouletteSystem(self.game_state)
        self.random_event_system = RandomEventSystem(self.game_state, self.event_system)
        
        # ADICIONAR ESTA LINHA:
        
        # Inicia música de fundo da era atual
        self.audio_system.play_background_music("prehistoric")
        
        # Dicionário de sistemas para passar para UI
        self.systems = {
            "event_system": self.event_system,
            "production_system": self.production_system,
            "shop_system": self.shop_system,
            "roulette_system": self.roulette_system,
            "audio_system": self.audio_system
        }
        
        # Inicializa UI Manager
        self.ui_manager = UIManager(screen, self.game_state, self.systems)

        self.game_state.ui_manager = self.ui_manager
        
    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            
            # Processa eventos
            events = pygame.event.get()
            self.handle_events(events)
            
            # Atualiza sistemas
            self.update(dt)
            
            # Renderiza
            self.render()
            
            pygame.display.flip()
    
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            else:
                # ADICIONAR ESTA LINHA antes de repassar para UI:
               
                
                # Repassa eventos para UI Manager
                self.ui_manager.handle_event(event)
    
    def update(self, dt):
        # Atualiza todos os sistemas
        self.production_system.update(dt)
        self.shop_system.update()
        self.roulette_system.update(dt)
        self.random_event_system.update(dt)
        
        # Atualiza UI Manager
        self.ui_manager.update(dt)
    
    def render(self):
        # Limpa tela
        self.screen.fill((0, 0, 0))
        
        # Renderiza através do UI Manager
        self.ui_manager.draw()
        
        # ADICIONAR ESTAS LINHAS NO FINAL: