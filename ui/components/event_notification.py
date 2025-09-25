import pygame
import time
from utils.constants import *

class EventNotification:
    def __init__(self, event_data):
        self.event = event_data["event"]
        self.message = event_data["message"]
        self.event_type = event_data["type"]
        
        self.start_time = time.time()
        self.duration = 4.0  # 4 segundos
        self.fade_duration = 0.5  # fade in/out
        
        self.rect = pygame.Rect(20, 120, SCREEN_WIDTH - 40, 80)
        
        # Cores baseadas no tipo de evento
        self.colors = {
            "positive": (34, 139, 34),     # Verde
            "negative": (220, 20, 60),     # Vermelho
            "boost": (255, 215, 0),        # Dourado
            "debuff": (255, 69, 0),        # Laranja
            "rare_positive": (138, 43, 226) # Roxo
        }
        
        self.bg_color = self.colors.get(self.event_type, GRAY)
        
    def update(self, dt):
        """Atualiza a notificação"""
        elapsed = time.time() - self.start_time
        return elapsed < self.duration
    
    def get_alpha(self):
        """Calcula alpha baseado no fade in/out"""
        elapsed = time.time() - self.start_time
        
        if elapsed < self.fade_duration:
            # Fade in
            return int(255 * (elapsed / self.fade_duration))
        elif elapsed > self.duration - self.fade_duration:
            # Fade out
            remaining = self.duration - elapsed
            return int(255 * (remaining / self.fade_duration))
        else:
            # Totalmente visível
            return 255
    
    def draw(self, screen):
        """Desenha a notificação"""
        alpha = self.get_alpha()
        if alpha <= 0:
            return
            
        # Cria surface com alpha
        notification_surface = pygame.Surface((self.rect.width, self.rect.height))
        notification_surface.set_alpha(alpha)
        
        # Background da notificação
        pygame.draw.rect(notification_surface, self.bg_color, (0, 0, self.rect.width, self.rect.height))
        pygame.draw.rect(notification_surface, WHITE, (0, 0, self.rect.width, self.rect.height), 2)
        
        # Título do evento
        title_text = FONT_MEDIUM.render(self.event["name"], True, WHITE)
        title_rect = title_text.get_rect(centerx=self.rect.width // 2, y=10)
        notification_surface.blit(title_text, title_rect)
        
        # Descrição do evento
        desc_text = FONT_SMALL.render(self.message, True, WHITE)
        desc_rect = desc_text.get_rect(centerx=self.rect.width // 2, y=40)
        notification_surface.blit(desc_text, desc_rect)
        
        # Blit na tela
        screen.blit(notification_surface, self.rect)