import pygame
from utils.constants import *

class ProgressBar:
    def __init__(self, rect, max_value, current_value=0, color=GREEN, bg_color=GRAY, border_color=BLACK):
        self.rect = pygame.Rect(rect)
        self.max_value = max_value
        self.current_value = current_value
        self.color = color
        self.bg_color = bg_color
        self.border_color = border_color
        
    def set_value(self, value):
        self.current_value = min(value, self.max_value)
    
    def set_max_value(self, max_value):
        self.max_value = max_value
    
    def get_progress(self):
        if self.max_value <= 0:
            return 0
        return self.current_value / self.max_value
    
    def draw(self, screen):
        # Background
        pygame.draw.rect(screen, self.bg_color, self.rect)
        
        # Progress
        if self.current_value > 0 and self.max_value > 0:
            progress = self.get_progress()
            progress_width = int(self.rect.width * progress)
            progress_rect = pygame.Rect(self.rect.x, self.rect.y, progress_width, self.rect.height)
            pygame.draw.rect(screen, self.color, progress_rect)
        
        # Border
        pygame.draw.rect(screen, self.border_color, self.rect, 2)
        
        # Text (opcional)
        percentage = int(self.get_progress() * 100)
        text = f"{percentage}%"
        text_surface = FONT_SMALL.render(text, True, BLACK)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
