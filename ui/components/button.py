import pygame
from utils.constants import *

class Button:
    def __init__(self, rect, text, callback=None, font=None, color=BLUE, text_color=WHITE):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.callback = callback
        self.font = font or FONT_MEDIUM
        self.color = color
        self.text_color = text_color
        self.hover_color = tuple(min(255, c + 30) for c in color)
        self.is_hovered = False
        self.is_pressed = False
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.is_pressed = True
                return True
        elif event.type == pygame.MOUSEBUTTONUP:
            if self.is_pressed and self.rect.collidepoint(event.pos):
                self.is_pressed = False
                if self.callback:
                    self.callback()
                return True
            self.is_pressed = False
        elif event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        return False
    
    def draw(self, screen):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
        
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

class ImageButton(Button):
    def __init__(self, rect, image_path, callback=None, scale=None):
        super().__init__(rect, "", callback)
        try:
            self.image = pygame.image.load(image_path)
            if scale:
                self.image = pygame.transform.scale(self.image, scale)
        except:
            # Fallback para botão sem imagem
            self.image = None
    
    def draw(self, screen):
        if self.image:
            # Desenha a imagem
            image_rect = self.image.get_rect(center=self.rect.center)
            screen.blit(self.image, image_rect)
            
            # Efeito de hover
            if self.is_hovered:
                overlay = pygame.Surface(self.rect.size)
                overlay.set_alpha(50)
                overlay.fill(WHITE)
                screen.blit(overlay, self.rect)
        else:
            # Fallback para botão normal
            super().draw(screen)
