"""
Sistema de elementos de background para a era do Egito Antigo
"""

import pygame
import random
import math

class EgyptBackground:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.elements = {}
        self.animated_elements = []
        self.particle_systems = []
        
        # Configurações específicas do Egito
        self.desert_color = (237, 201, 175)  # Cor da areia
        self.sky_color = (135, 206, 235)     # Azul do céu
        self.nile_color = (30, 144, 255)     # Azul do Nilo
        
        self._init_background_elements()
    
    def _init_background_elements(self):
        """Inicializa elementos de fundo baseados nos itens"""
        self.elements = {
            "salt_mines": {
                "positions": [],
                "max_count": 15,
                "current_count": 0,
                "sprite_size": (32, 32),
                "color": (255, 255, 255),
                "animation": "sparkle"
            },
            "camel_caravans": {
                "positions": [],
                "max_count": 12,
                "current_count": 0,
                "sprite_size": (48, 36),
                "color": (139, 69, 19),
                "animation": "walk"
            },
            "mummy_tombs": {
                "positions": [],
                "max_count": 10,
                "current_count": 0,
                "sprite_size": (40, 40),
                "color": (255, 215, 0),
                "animation": "glow"
            },
            "pyramids": {
                "positions": [],
                "max_count": 8,
                "current_count": 0,
                "sprite_size": (64, 64),
                "color": (255, 215, 0),
                "animation": "monument"
            },
            "royal_palaces": {
                "positions": [],
                "max_count": 4,
                "current_count": 0,
                "sprite_size": (80, 60),
                "color": (128, 0, 128),
                "animation": "royal"
            },
            "anubis_statues": {
                "positions": [],
                "max_count": 2,
                "current_count": 0,
                "sprite_size": (56, 72),
                "color": (0, 0, 0),
                "animation": "divine"
            }
        }
    
    def add_element(self, element_type, count=1):
        """Adiciona elementos ao background baseado nas compras"""
        if element_type not in self.elements:
            return
        
        element = self.elements[element_type]
        for _ in range(count):
            if element["current_count"] < element["max_count"]:
                # Gera posição aleatória evitando sobreposição
                position = self._generate_safe_position(element["sprite_size"])
                if position:
                    element["positions"].append({
                        "pos": position,
                        "animation_time": random.uniform(0, 2 * math.pi),
                        "created_time": pygame.time.get_ticks()
                    })
                    element["current_count"] += 1
    
    def _generate_safe_position(self, sprite_size):
        """Gera uma posição que não sobreponha outros elementos"""
        attempts = 50
        for _ in range(attempts):
            x = random.randint(50, self.screen_width - sprite_size[0] - 50)
            y = random.randint(100, self.screen_height - sprite_size[1] - 100)
            
            # Verifica se não há sobreposição com outros elementos
            if self._is_position_safe((x, y), sprite_size):
                return (x, y)
        return None
    
    def _is_position_safe(self, pos, size):
        """Verifica se uma posição é segura (sem sobreposição)"""
        test_rect = pygame.Rect(pos[0], pos[1], size[0], size[1])
        
        for element_type, element in self.elements.items():
            for existing_pos in element["positions"]:
                existing_rect = pygame.Rect(
                    existing_pos["pos"][0], 
                    existing_pos["pos"][1],
                    element["sprite_size"][0], 
                    element["sprite_size"][1]
                )
                if test_rect.colliderect(existing_rect):
                    return False
        return True
    
    def update(self, dt):
        """Atualiza animações dos elementos de background"""
        current_time = pygame.time.get_ticks()
        
        for element_type, element in self.elements.items():
            for pos_data in element["positions"]:
                pos_data["animation_time"] += dt * 0.001  # Converte para segundos
    
    def draw_background_base(self, screen):
        """Desenha o fundo base do Egito (céu, areia, Nilo)"""
        # Céu gradiente
        for y in range(self.screen_height // 3):
            color_ratio = y / (self.screen_height // 3)
            r = int(self.sky_color[0] * (1 - color_ratio) + 255 * color_ratio)
            g = int(self.sky_color[1] * (1 - color_ratio) + 248 * color_ratio)
            b = int(self.sky_color[2] * (1 - color_ratio) + 220 * color_ratio)
            pygame.draw.line(screen, (r, g, b), (0, y), (self.screen_width, y))
        
        # Deserto (areia)
        desert_rect = pygame.Rect(0, self.screen_height // 3, self.screen_width, self.screen_height * 2 // 3)
        screen.fill(self.desert_color, desert_rect)
        
        # Rio Nilo (pequena faixa azul)
        nile_width = 40
        nile_x = self.screen_width - nile_width - 20
        nile_rect = pygame.Rect(nile_x, self.screen_height // 2, nile_width, self.screen_height // 2)
        screen.fill(self.nile_color, nile_rect)
        
        # Dunas (ondulações na areia)
        self._draw_dunes(screen)
    
    def _draw_dunes(self, screen):
        """Desenha dunas de areia"""
        dune_color = (220, 182, 150)  # Tom mais escuro da areia
        
        for i in range(3):
            y_base = self.screen_height // 3 + i * 60 + 40
            points = []
            for x in range(0, self.screen_width + 20, 20):
                wave_height = 15 * math.sin((x + i * 100) * 0.01)
                points.append((x, y_base + wave_height))
            
            # Adiciona pontos para fechar a forma
            points.append((self.screen_width, self.screen_height))
            points.append((0, self.screen_height))
            
            if len(points) > 2:
                pygame.draw.polygon(screen, dune_color, points)
    
    def draw_elements(self, screen):
        """Desenha todos os elementos de background"""
        current_time = pygame.time.get_ticks()
        
        for element_type, element in self.elements.items():
            for pos_data in element["positions"]:
                pos = pos_data["pos"]
                animation_time = pos_data["animation_time"]
                
                self._draw_element(screen, element_type, pos, animation_time, element)
    
    def _draw_element(self, screen, element_type, pos, animation_time, element):
        """Desenha um elemento específico com sua animação"""
        size = element["sprite_size"]
        color = element["color"]
        animation = element["animation"]
        
        # Calcular posição com animação
        animated_pos = list(pos)
        
        if animation == "sparkle":
            # Efeito cintilante para minas de sal
            alpha = int(128 + 127 * math.sin(animation_time * 3))
            sparkle_color = (*color, alpha)
            self._draw_sparkle_effect(screen, animated_pos, size, sparkle_color)
        
        elif animation == "walk":
            # Animação de caminhada para camelos
            bob_offset = 3 * math.sin(animation_time * 2)
            animated_pos[1] += bob_offset
            self._draw_camel(screen, animated_pos, size, color)
        
        elif animation == "glow":
            # Brilho místico para tumbas de múmias
            glow_intensity = 0.5 + 0.5 * math.sin(animation_time * 1.5)
            self._draw_glowing_tomb(screen, animated_pos, size, color, glow_intensity)
        
        elif animation == "monument":
            # Efeito majestoso para pirâmides
            shine_phase = animation_time * 0.8
            self._draw_pyramid(screen, animated_pos, size, color, shine_phase)
        
        elif animation == "royal":
            # Efeito real para palácios de Cleópatra
            pulse = 1.0 + 0.2 * math.sin(animation_time * 1.2)
            royal_size = (int(size[0] * pulse), int(size[1] * pulse))
            adjusted_pos = (animated_pos[0] - (royal_size[0] - size[0]) // 2,
                          animated_pos[1] - (royal_size[1] - size[1]) // 2)
            self._draw_palace(screen, adjusted_pos, royal_size, color)
        
        elif animation == "divine":
            # Poder divino para estátuas de Anúbis
            power_wave = math.sin(animation_time * 0.7)
            self._draw_anubis_statue(screen, animated_pos, size, color, power_wave)
    
    def _draw_sparkle_effect(self, screen, pos, size, color):
        """Desenha efeito cintilante para minas de sal"""
        # Base da mina
        pygame.draw.rect(screen, (200, 200, 200), (*pos, *size))
        
        # Partículas cintilantes
        for i in range(3):
            sparkle_x = pos[0] + random.randint(0, size[0])
            sparkle_y = pos[1] + random.randint(0, size[1])
            sparkle_size = random.randint(2, 4)
            pygame.draw.circle(screen, color[:3], (sparkle_x, sparkle_y), sparkle_size)
    
    def _draw_camel(self, screen, pos, size, color):
        """Desenha um camelo"""
        # Corpo do camelo (simplificado)
        body_rect = pygame.Rect(pos[0], pos[1] + size[1]//3, size[0]*2//3, size[1]//2)
        pygame.draw.ellipse(screen, color, body_rect)
        
        # Corcova
        hump_rect = pygame.Rect(pos[0] + size[0]//4, pos[1] + size[1]//4, size[0]//3, size[1]//3)
        pygame.draw.ellipse(screen, color, hump_rect)
        
        # Cabeça
        head_rect = pygame.Rect(pos[0] + size[0]*2//3, pos[1] + size[1]//2, size[0]//4, size[1]//4)
        pygame.draw.ellipse(screen, color, head_rect)
    
    def _draw_glowing_tomb(self, screen, pos, size, color, intensity):
        """Desenha tumba com brilho místico"""
        # Base da tumba
        tomb_color = (139, 69, 19)  # Marrom como pedra
        pygame.draw.rect(screen, tomb_color, (*pos, *size))
        
        # Brilho dourado
        glow_color = tuple(int(c * intensity) for c in color)
        glow_rect = pygame.Rect(pos[0]-2, pos[1]-2, size[0]+4, size[1]+4)
        pygame.draw.rect(screen, glow_color, glow_rect, 2)
        
        # Hieróglifos simulados (pequenos retângulos)
        for i in range(2):
            for j in range(3):
                hieroglyph_x = pos[0] + 8 + i * 12
                hieroglyph_y = pos[1] + 6 + j * 8
                pygame.draw.rect(screen, glow_color, (hieroglyph_x, hieroglyph_y, 6, 4))
    
    def _draw_pyramid(self, screen, pos, size, color, shine_phase):
        """Desenha pirâmide com efeito de brilho"""
        # Base da pirâmide
        pyramid_color = (218, 165, 32)  # Dourado escuro
        
        # Pontos da pirâmide
        points = [
            (pos[0] + size[0]//2, pos[1]),  # Topo
            (pos[0], pos[1] + size[1]),      # Base esquerda
            (pos[0] + size[0], pos[1] + size[1])  # Base direita
        ]
        pygame.draw.polygon(screen, pyramid_color, points)
        
        # Efeito de brilho que se move
        shine_offset = int(20 * math.sin(shine_phase))
        shine_x = pos[0] + size[0]//2 + shine_offset
        if pos[0] <= shine_x <= pos[0] + size[0]:
            pygame.draw.line(screen, color, (shine_x, pos[1]), (shine_x, pos[1] + size[1]), 3)
    
    def _draw_palace(self, screen, pos, size, color):
        """Desenha palácio real"""
        # Base do palácio
        palace_color = (128, 0, 128)  # Roxo real
        pygame.draw.rect(screen, palace_color, (*pos, *size))
        
        # Torres
        tower_width = size[0] // 4
        tower_height = size[1] // 3
        
        # Torre esquerda
        left_tower = pygame.Rect(pos[0], pos[1] - tower_height//2, tower_width, tower_height)
        pygame.draw.rect(screen, color, left_tower)
        
        # Torre direita
        right_tower = pygame.Rect(pos[0] + size[0] - tower_width, pos[1] - tower_height//2, tower_width, tower_height)
        pygame.draw.rect(screen, color, right_tower)
        
        # Detalhes dourados
        gold = (255, 215, 0)
        pygame.draw.rect(screen, gold, (*pos, *size), 2)
    
    def _draw_anubis_statue(self, screen, pos, size, color, power_wave):
        """Desenha estátua de Anúbis com poder divino"""
        # Corpo da estátua
        statue_color = (64, 64, 64)  # Cinza escuro como pedra
        body_rect = pygame.Rect(pos[0] + size[0]//4, pos[1] + size[1]//3, size[0]//2, size[1]*2//3)
        pygame.draw.rect(screen, statue_color, body_rect)
        
        # Cabeça de chacal
        head_points = [
            (pos[0] + size[0]//2, pos[1]),  # Topo da cabeça
            (pos[0] + size[0]//4, pos[1] + size[1]//3),  # Base esquerda
            (pos[0] + size[0]*3//4, pos[1] + size[1]//3)  # Base direita
        ]
        pygame.draw.polygon(screen, color, head_points)
        
        # Aura de poder divino
        if power_wave > 0:
            aura_intensity = int(100 * abs(power_wave))
            aura_color = (255, 215, 0, aura_intensity)  # Dourado translúcido
            aura_radius = int(size[0] * (1 + 0.3 * abs(power_wave)))
            center = (pos[0] + size[0]//2, pos[1] + size[1]//2)
            
            # Desenha círculos concêntricos para efeito de aura
            for i in range(3):
                radius = aura_radius - i * 8
                if radius > 0:
                    alpha = max(0, aura_intensity - i * 30)
                    # Pygame não suporta alpha em draw.circle diretamente, então usamos aproximação
                    circle_color = (255, 215, 0) if alpha > 50 else (200, 180, 50)
                    pygame.draw.circle(screen, circle_color, center, radius, 1)
    
    def get_total_elements(self):
        """Retorna contagem total de elementos no background"""
        return sum(element["current_count"] for element in self.elements.values())
    
    def reset_elements(self):
        """Remove todos os elementos do background"""
        for element in self.elements.values():
            element["positions"].clear()
            element["current_count"] = 0
    
    def get_element_count(self, element_type):
        """Retorna quantidade atual de um tipo específico de elemento"""
        if element_type in self.elements:
            return self.elements[element_type]["current_count"]
        return 0