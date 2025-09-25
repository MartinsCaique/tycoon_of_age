import pygame
import time
import random
from utils.constants import BUTTONS

class EventSystem:
    def __init__(self):
        # Sistema de eventos pygame
        self.handlers = {
            pygame.MOUSEBUTTONDOWN: self.handle_mouse_click,
            pygame.MOUSEWHEEL: self.handle_mouse_wheel,
            pygame.KEYDOWN: self.handle_key_press
        }
        
        # Sistema pub/sub para eventos customizados
        self.subscribers = {}
    
    def subscribe(self, event_name, callback):
        """Inscreve um callback para um evento"""
        if event_name not in self.subscribers:
            self.subscribers[event_name] = []
        self.subscribers[event_name].append(callback)
    
    def unsubscribe(self, event_name, callback):
        """Remove um callback de um evento"""
        if event_name in self.subscribers:
            if callback in self.subscribers[event_name]:
                self.subscribers[event_name].remove(callback)
    
    def publish(self, event_name, data=None):
        """Publica um evento para todos os subscribers"""
        if event_name in self.subscribers:
            for callback in self.subscribers[event_name]:
                try:
                    callback(data or {})
                except Exception as e:
                    print(f"Erro ao processar evento {event_name}: {e}")
    
    def handle_event(self, event, game_state, game_engine):
        if event.type in self.handlers:
            self.handlers[event.type](event, game_state, game_engine)
    
    def handle_mouse_click(self, event, game_state, game_engine):
        if event.button == 1:  # Clique esquerdo
            self.process_click(event.pos, game_state, game_engine)
    
    def handle_mouse_wheel(self, event, game_state, game_engine):
        if hasattr(game_state, 'current_screen') and game_state.current_screen == "shop":
            self.handle_shop_scroll(event.y, game_state)
    
    def handle_key_press(self, event, game_state, game_engine):
        if event.key == pygame.K_ESCAPE:
            if hasattr(game_state, 'current_screen'):
                if game_state.current_screen in ["shop", "roulette"]:
                    game_state.current_screen = "playing"
                elif game_state.current_screen == "playing":
                    game_engine.running = False
    
    def process_click(self, pos, game_state, game_engine):
        """Processa cliques do mouse baseado na tela atual"""
        current_screen = getattr(game_state, 'current_screen', 'intro')
        
        if current_screen == "intro":
            self.handle_intro_click(pos, game_state)
        elif current_screen == "playing":
            self.handle_playing_click(pos, game_state)
        elif current_screen == "shop":
            self.handle_shop_click(pos, game_state)
        elif current_screen == "roulette":
            self.handle_roulette_click(pos, game_state)
        elif current_screen == "ending":
            self.handle_ending_click(pos, game_state)
    
    def handle_intro_click(self, pos, game_state):
        if "continue_intro" in BUTTONS and BUTTONS["continue_intro"].collidepoint(pos):
            game_state.current_screen = "playing"
    
    def handle_playing_click(self, pos, game_state):
        if "click_area" in BUTTONS and BUTTONS["click_area"].collidepoint(pos):
            # Adiciona ossos
            bones_gained = getattr(game_state, 'bones_per_click', 1)
            game_state.bones += bones_gained
            
            # Publica evento
            self.publish("resource_gained", {
                "type": "bones",
                "amount": bones_gained,
                "pos": pos
            })
            
            # Chance de ganhar pernil
            if random.random() < 0.1:  # 10% de chance
                game_state.pernil += 1
                self.publish("resource_gained", {
                    "type": "pernil", 
                    "amount": 1,
                    "pos": pos
                })
                self.publish("pernil_gift", {
                    "pos": pos,
                    "amount": 1
                })
            
        elif "shop_button" in BUTTONS and BUTTONS["shop_button"].collidepoint(pos):
            game_state.current_screen = "shop"
        elif "roulette_button" in BUTTONS and BUTTONS["roulette_button"].collidepoint(pos):
            if game_state.bones >= 100:
                game_state.current_screen = "roulette"
    
    def handle_shop_click(self, pos, game_state):
        if "back_button" in BUTTONS and BUTTONS["back_button"].collidepoint(pos):
            game_state.current_screen = "playing"
    
    def handle_roulette_click(self, pos, game_state):
        if "back_button" in BUTTONS and BUTTONS["back_button"].collidepoint(pos):
            game_state.current_screen = "playing"
    
    def handle_ending_click(self, pos, game_state):
        if "continue_ending" in BUTTONS and BUTTONS["continue_ending"].collidepoint(pos):
            game_state.running = False
    
    def handle_shop_scroll(self, scroll_direction, game_state):
        """Manipula o scroll da loja"""
        scroll_speed = 40
        if scroll_direction > 0:  # Scroll para cima
            game_state.shop_scroll_offset = min(0, getattr(game_state, 'shop_scroll_offset', 0) + scroll_speed)
        else:  # Scroll para baixo
            max_scroll = getattr(game_state, 'max_shop_scroll', 0)
            game_state.shop_scroll_offset = max(max_scroll, getattr(game_state, 'shop_scroll_offset', 0) - scroll_speed)
    
    def update(self, dt):
        """Atualiza eventos periódicos"""
        # Implementar atualizações periódicas se necessário
        pass