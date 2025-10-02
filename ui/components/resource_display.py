import pygame
from utils.constants import WHITE, GREEN, DARK_GRAY, FONT_MEDIUM, FONT_SMALL
from utils.helpers import format_number

class ResourceDisplay:
    def __init__(self):
        pass
    
    def render(self, screen, game_state):
        """Renderiza o display de recursos no HUD"""
        # Ossos
        if hasattr(game_state, 'bone_image'):
            bone_icon = pygame.transform.scale(game_state.bone_image, (24, 24))
            screen.blit(bone_icon, (10, 10))
            bones_text = FONT_MEDIUM.render(f"{format_number(game_state.get_resource('ossos'))}", True, DARK_GRAY)

            screen.blit(bones_text, (40, 10))
        else:
            bones_text = FONT_MEDIUM.render(f"Ossos: {format_number(game_state.bones)}", True, DARK_GRAY)
            screen.blit(bones_text, (10, 10))
        
        # Pernis
        if hasattr(game_state, 'pernil_image'):
            pernil_icon = pygame.transform.scale(game_state.pernil_image, (24, 24))
            screen.blit(pernil_icon, (10, 40))
            pernil_text = FONT_MEDIUM.render(f"{game_state.pernil}", True, DARK_GRAY)
            screen.blit(pernil_text, (40, 45))
        else:
            pernil_text = FONT_MEDIUM.render(f"Pernis: {game_state.pernil}", True, DARK_GRAY)
            screen.blit(pernil_text, (10, 45))
        
        # Produção automática
        if game_state.auto_bones_per_second > 0:
            from utils.constants import SCREEN_WIDTH
            auto_text = FONT_SMALL.render(f"{game_state.auto_bones_per_second:.1f}/s", True, GREEN)
            screen.blit(auto_text, (SCREEN_WIDTH - auto_text.get_width() - 125, 15))

class ResourceHUD:
    def __init__(self):
        self.displays = {}
    
    def add_resource(self, resource_type, pos, icon_path=None):
        self.displays[resource_type] = ResourceDisplayItem(resource_type, pos, icon_path)
    
    def draw(self, screen, game_state):
        for resource_type, display in self.displays.items():
            amount = getattr(game_state, resource_type, 0)
            display.draw(screen, amount)

class ResourceDisplayItem:
    def __init__(self, resource_type, pos, icon_path=None, font=None):
        self.resource_type = resource_type
        self.pos = pos
        self.font = font or FONT_MEDIUM
        self.icon = None
        
        if icon_path:
            try:
                self.icon = pygame.image.load(icon_path)
                self.icon = pygame.transform.scale(self.icon, (32, 32))
            except:
                self.icon = None
    
    def draw(self, screen, amount):
        x, y = self.pos
        
        # Desenha o ícone se disponível
        if self.icon:
            screen.blit(self.icon, (x, y))
            text_x = x + 40
        else:
            text_x = x
        
        # Desenha o texto com o valor formatado
        text = format_number(amount)
        text_surface = self.font.render(text, True, DARK_GRAY)
        screen.blit(text_surface, (text_x, y + 5))