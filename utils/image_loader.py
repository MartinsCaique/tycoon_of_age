import pygame
import os
from utils.constants import FLOATING_ICON_SETTINGS, SCREEN_WIDTH, SCREEN_HEIGHT

class ImageLoader:
    def __init__(self):
        self.loaded_images = {}
    
    def load_background(self, era):
        """Carrega imagem de fundo da era"""
        image_paths = era.get_image_paths()
        background_path = image_paths.get("background")
        
        if background_path and os.path.exists(background_path):
            try:
                background = pygame.image.load(background_path).convert()
                return pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
            except pygame.error as e:
                print(f"Erro ao carregar background: {e}")
        
        # Fallback para fundo padrão
        return self.create_default_background()
    
    def load_resource_image(self, resource_type, era):
        """Carrega imagem de recurso (bone/pernil)"""
        image_paths = era.get_image_paths()
        resource_path = image_paths.get(resource_type)
        
        if resource_type in FLOATING_ICON_SETTINGS:
            target_size = FLOATING_ICON_SETTINGS[resource_type]["size"]
        else:
            target_size = (32, 32)
        
        if resource_path and os.path.exists(resource_path):
            try:
                image = pygame.image.load(resource_path).convert_alpha()
                return pygame.transform.scale(image, target_size)
            except pygame.error as e:
                print(f"Erro ao carregar recurso {resource_type}: {e}")
        
        return self.create_resource_placeholder(resource_type, target_size)
    
    def load_shop_items(self, era):
        """Carrega imagens dos itens da loja"""
        image_paths = era.get_image_paths()
        item_paths = image_paths.get("items", {})
        
        shop_images = {}
        target_size = (60, 60)
        
        for item_key, image_path in item_paths.items():
            if os.path.exists(image_path):
                try:
                    image = pygame.image.load(image_path).convert_alpha()
                    shop_images[item_key] = pygame.transform.scale(image, target_size)
                    print(f"✅ Imagem carregada: {item_key}")
                except pygame.error as e:
                    print(f"❌ Erro ao carregar {item_key}: {e}")
                    shop_images[item_key] = self.create_item_placeholder(item_key, target_size)
            else:
                print(f"❌ Arquivo não encontrado: {image_path}")
                shop_images[item_key] = self.create_item_placeholder(item_key, target_size)
        
        return shop_images
    
    def create_default_background(self):
        """Cria fundo padrão"""
        background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        for y in range(SCREEN_HEIGHT):
            color_intensity = int(135 + (120 * y / SCREEN_HEIGHT))
            color = (30, 144, min(255, color_intensity))
            pygame.draw.line(background, color, (0, y), (SCREEN_WIDTH, y))
        return background
    
    def create_resource_placeholder(self, resource_type, target_size):
        """Cria placeholder para recursos"""
        from utils.constants import WHITE, GRAY, BROWN, RED
        
        placeholder = pygame.Surface(target_size, pygame.SRCALPHA)
        if resource_type == "bone":
            pygame.draw.ellipse(placeholder, WHITE, placeholder.get_rect())
            pygame.draw.ellipse(placeholder, GRAY, placeholder.get_rect(), 2)
        else:  # pernil
            pygame.draw.rect(placeholder, BROWN, placeholder.get_rect(), border_radius=5)
            pygame.draw.rect(placeholder, RED, placeholder.get_rect(), 2, border_radius=5)
        return placeholder
    
    def create_item_placeholder(self, item_key, target_size):
        """Cria placeholder para itens da loja"""
        from utils.constants import WHITE, GRAY, BROWN, GREEN, BLUE, FONT_TINY
        
        placeholder = pygame.Surface(target_size, pygame.SRCALPHA)
        
        color_map = {
            "pedra_lascada": GRAY,
            "machado": BROWN,
            "trabalhador": (222, 184, 135),
            "t_rex": GREEN,
            "vara_pesca": BLUE,
            "caverna": (105, 105, 105),
            "diplodoco": (50, 205, 50)
        }
        
        color = color_map.get(item_key, (200, 200, 200))
        center = (target_size[0] // 2, target_size[1] // 2)
        radius = min(target_size) // 2 - 5
        
        pygame.draw.circle(placeholder, color, center, radius)
        pygame.draw.circle(placeholder, WHITE, center, radius, 2)
        
        # Texto abreviado
        if hasattr(FONT_TINY, 'render'):  # Verifica se fonte existe
            text = FONT_TINY.render(item_key[:3].upper(), True, WHITE)
            text_rect = text.get_rect(center=center)
            placeholder.blit(text, text_rect)
        
        return placeholder