import pygame
import time
from utils.constants import *

class FloatingText:
    def __init__(self, text, pos, color=WHITE, font=None, duration=2.0, speed=-50):
        self.text = text
        self.start_pos = pos
        self.pos = list(pos)
        self.color = color
        self.font = font or FONT_MEDIUM
        self.duration = duration
        self.speed = speed
        self.start_time = time.time()
        self.alpha = 255
        
    def update(self, dt):
        elapsed = time.time() - self.start_time
        
        # Move o texto para cima
        self.pos[1] += self.speed * dt
        
        # Fade out no final da duração
        fade_start = self.duration * 0.7
        if elapsed > fade_start:
            fade_progress = (elapsed - fade_start) / (self.duration - fade_start)
            self.alpha = int(255 * (1 - fade_progress))
        
        return elapsed < self.duration
    
    def draw(self, screen):
        if self.alpha <= 0:
            return
            
        text_surface = self.font.render(str(self.text), True, self.color)
        text_surface.set_alpha(self.alpha)
        
        text_rect = text_surface.get_rect(center=self.pos)
        screen.blit(text_surface, text_rect)

class FloatingIcon:
    def __init__(self, image_path, pos, duration=1.5, speed=-80):
        self.pos = list(pos)
        self.start_pos = pos
        self.duration = duration
        self.speed = speed
        self.start_time = time.time()
        self.alpha = 255
        
        try:
            self.image = pygame.image.load(image_path)
        except:
            self.image = None
    
    def update(self, dt):
        elapsed = time.time() - self.start_time
        
        # Move o ícone
        self.pos[1] += self.speed * dt
        
        # Fade out
        fade_start = self.duration * 0.6
        if elapsed > fade_start:
            fade_progress = (elapsed - fade_start) / (self.duration - fade_start)
            self.alpha = int(255 * (1 - fade_progress))
        
        return elapsed < self.duration
    
    def draw(self, screen):
        if self.alpha <= 0 or not self.image:
            return
            
        image_copy = self.image.copy()
        image_copy.set_alpha(self.alpha)
        
        image_rect = image_copy.get_rect(center=self.pos)
        screen.blit(image_copy, image_rect)
