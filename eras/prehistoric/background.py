"""
Sistema de elementos de background para a era pré-histórica
"""

import pygame
import random
import math
from .era_config import PrehistoricEra

class PrehistoricBackground:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.elements = {}
        self._loaded_sprites = {}  # Cache das imagens carregadas

        # Configurações específicas da pré-história
        self.grass_color = (34, 139, 34)      # Verde da grama
        self.sky_color = (135, 206, 235)      # Azul do céu
        self.river_color = (30, 144, 255)     # Azul do rio

        self._init_background_elements()

    def _init_background_elements(self):
        """Inicializa elementos de fundo baseados nos itens"""
        era = PrehistoricEra()
        shop_items = era.get_shop_items()
        self.elements = {}
        for key, item in shop_items.items():
            element_type = item.get("background_element")
            if element_type not in self.elements:
                self.elements[element_type] = {
                    "positions": [],
                    "max_count": item.get("max_owned", 1),
                    "current_count": 0,
                    "item_key": key  # Para associar o sprite
                }

    def add_element(self, element_type, count=1):
        """Adiciona elementos ao background baseado nas compras"""
        if element_type not in self.elements:
            return

        element = self.elements[element_type]
        for _ in range(count):
            if element["current_count"] < element["max_count"]:
                sprite_size = self._get_sprite_size(element["item_key"])
                position = self._generate_safe_position(sprite_size)
                if position:
                    element["positions"].append(position)
                    element["current_count"] += 1

    def _get_sprite_size(self, item_key):
        """Retorna o tamanho da imagem do item"""
        era = PrehistoricEra()
        path = era.get_image_paths()["items"][item_key]
        if item_key not in self._loaded_sprites:
            self._loaded_sprites[item_key] = pygame.image.load(path).convert_alpha()
        sprite = self._loaded_sprites[item_key]
        return sprite.get_size()

    def _generate_safe_position(self, sprite_size):
        """Gera uma posição aleatória que não sobreponha outros elementos"""
        attempts = 50
        for _ in range(attempts):
            x = random.randint(50, self.screen_width - sprite_size[0] - 50)
            y = random.randint(100, self.screen_height - sprite_size[1] - 100)
            if self._is_position_safe((x, y), sprite_size):
                return (x, y)
        return None

    def _is_position_safe(self, pos, size):
        """Verifica se uma posição é segura (sem sobreposição)"""
        test_rect = pygame.Rect(pos[0], pos[1], size[0], size[1])
        for element in self.elements.values():
            for existing_pos in element["positions"]:
                sprite_size = self._get_sprite_size(element["item_key"])
                existing_rect = pygame.Rect(existing_pos[0], existing_pos[1], sprite_size[0], sprite_size[1])
                if test_rect.colliderect(existing_rect):
                    return False
        return True

    def update(self, dt):
        """Atualiza elementos (opcional, caso queira animação depois)"""
        pass  # Por enquanto não precisamos de animação

    def draw_background_base(self, screen):
        """Desenha o fundo base da pré-história (céu, grama, rio)"""
        # Céu gradiente
        for y in range(self.screen_height // 2):
            color_ratio = y / (self.screen_height // 2)
            r = int(self.sky_color[0] * (1 - color_ratio) + 255 * color_ratio)
            g = int(self.sky_color[1] * (1 - color_ratio) + 248 * color_ratio)
            b = int(self.sky_color[2] * (1 - color_ratio) + 220 * color_ratio)
            pygame.draw.line(screen, (r, g, b), (0, y), (self.screen_width, y))

        # Grama e terra
        ground_rect = pygame.Rect(0, self.screen_height // 2, self.screen_width, self.screen_height // 2)
        screen.fill(self.grass_color, ground_rect)

        # Rio serpenteante
        self._draw_river(screen)

        # Montanhas distantes
        self._draw_mountains(screen)

    def _draw_river(self, screen):
        """Desenha um rio serpenteante"""
        river_width = 30
        river_points = []
        for x in range(0, self.screen_width + 20, 20):
            y_center = self.screen_height * 3 // 4 + 20 * math.sin(x * 0.01)
            river_points.append((x, y_center - river_width // 2))
        for i in range(len(river_points) - 1):
            pygame.draw.line(screen, self.river_color, river_points[i], river_points[i + 1], river_width)

    def _draw_mountains(self, screen):
        mountain_color = (105, 105, 105)
        # Montanhas simples
        pygame.draw.polygon(screen, mountain_color, [(0, self.screen_height//2), (100, self.screen_height//3), (200, self.screen_height//2)])
        pygame.draw.polygon(screen, mountain_color, [(150, self.screen_height//2), (300, self.screen_height//4), (450, self.screen_height//2)])
        pygame.draw.polygon(screen, mountain_color, [(400, self.screen_height//2), (self.screen_width-100, self.screen_height//3), (self.screen_width, self.screen_height//2)])

    # Função draw_elements removida para não desenhar o quadrado marrom
    # def draw_elements(self, screen):
    #     pass

    def reset_elements(self):
        """Remove todos os elementos do background"""
        for element in self.elements.values():
            element["positions"].clear()
            element["current_count"] = 0
