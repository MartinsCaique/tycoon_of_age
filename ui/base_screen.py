import pygame
from abc import ABC, abstractmethod

class BaseScreen(ABC):
    def __init__(self, screen):
        self.screen = screen
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()
        
    @abstractmethod
    def handle_event(self, event):
        """Processa eventos específicos da tela"""
        pass
    
    @abstractmethod
    def update(self, dt):
        """Atualiza a lógica da tela"""
        pass
    
    @abstractmethod
    def draw(self):
        """Desenha a tela"""
        pass
    
    def enter(self):
        """Chamado quando a tela se torna ativa"""
        pass
    
    def exit(self):
        """Chamado quando a tela deixa de ser ativa"""
        pass