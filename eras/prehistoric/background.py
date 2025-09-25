"""
Sistema de elementos de background para a era pré-histórica
"""

import pygame
import random
import math

class PrehistoricBackground:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.elements = {}
        self.animated_elements = []
        self.particle_systems = []
        
        # Configurações específicas da pré-história
        self.grass_color = (34, 139, 34)      # Verde da grama
        self.sky_color = (135, 206, 235)      # Azul do céu
        self.river_color = (30, 144, 255)     # Azul do rio
        self.rock_color = (105, 105, 105)     # Cinza das rochas
        
        self._init_background_elements()
    
    def _init_background_elements(self):
        """Inicializa elementos de fundo baseados nos itens"""
        self.elements = {
            "rocks": {
                "positions": [],
                "max_count": 15,
                "current_count": 0,
                "sprite_size": (24, 24),
                "color": (128, 128, 128),
                "animation": "sparkle"
            },
            "fishing_spots": {
                "positions": [],
                "max_count": 12,
                "current_count": 0,
                "sprite_size": (32, 16),
                "color": (0, 100, 255),
                "animation": "ripple"
            },
            "cut_trees": {
                "positions": [],
                "max_count": 10,
                "current_count": 0,
                "sprite_size": (40, 48),
                "color": (139, 69, 19),
                "animation": "sway"
            },
            "workers": {
                "positions": [],
                "max_count": 8,
                "current_count": 0,
                "sprite_size": (24, 32),
                "color": (210, 180, 140),
                "animation": "work"
            },
            "caves": {
                "positions": [],
                "max_count": 4,
                "current_count": 0,
                "sprite_size": (64, 48),
                "color": (64, 64, 64),
                "animation": "fire_glow"
            },
            "diplodocos": {
                "positions": [],
                "max_count": 2,
                "current_count": 0,
                "sprite_size": (80, 60),
                "color": (34, 139, 34),
                "animation": "breathe"
            },
            "t_rex": {
                "positions": [],
                "max_count": 1,
                "current_count": 0,
                "sprite_size": (64, 80),
                "color": (255, 0, 0),
                "animation": "intimidate"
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
        
        # Desenha o rio como uma série de círculos conectados
        for i in range(len(river_points) - 1):
            pygame.draw.line(screen, self.river_color, river_points[i], river_points[i + 1], river_width)
    
    def _draw_mountains(self, screen):
        """Desenha montanhas ao fundo"""
        mountain_color = (105, 105, 105)  # Cinza das montanhas
        
        # Montanha 1
        mountain1_points = [
            (0, self.screen_height // 2),
            (100, self.screen_height // 3),
            (200, self.screen_height // 2)
        ]
        pygame.draw.polygon(screen, mountain_color, mountain1_points)
        
        # Montanha 2
        mountain2_points = [
            (150, self.screen_height // 2),
            (300, self.screen_height // 4),
            (450, self.screen_height // 2)
        ]
        pygame.draw.polygon(screen, mountain_color, mountain2_points)
        
        # Montanha 3
        mountain3_points = [
            (400, self.screen_height // 2),
            (self.screen_width - 100, self.screen_height // 3),
            (self.screen_width, self.screen_height // 2)
        ]
        pygame.draw.polygon(screen, mountain_color, mountain3_points)
    
    def draw_elements(self, screen):
        """Desenha todos os elementos de background"""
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
            # Efeito cintilante para pedras lascadas
            alpha = int(128 + 127 * math.sin(animation_time * 4))
            self._draw_rock_tools(screen, animated_pos, size, color)
        
        elif animation == "ripple":
            # Ondulações na água para pontos de pesca
            ripple_radius = 5 + 3 * math.sin(animation_time * 2)
            self._draw_fishing_spot(screen, animated_pos, size, color, ripple_radius)
        
        elif animation == "sway":
            # Balanço para árvores cortadas
            sway_offset = 2 * math.sin(animation_time * 1.5)
            animated_pos[0] += sway_offset
            self._draw_tree_stump(screen, animated_pos, size, color)
        
        elif animation == "work":
            # Animação de trabalho para trabalhadores
            work_phase = animation_time * 3
            self._draw_worker(screen, animated_pos, size, color, work_phase)
        
        elif animation == "fire_glow":
            # Brilho do fogo para cavernas
            glow_intensity = 0.7 + 0.3 * math.sin(animation_time * 2)
            self._draw_cave(screen, animated_pos, size, color, glow_intensity)
        
        elif animation == "breathe":
            # Respiração para diplodocos
            breath_scale = 1.0 + 0.1 * math.sin(animation_time * 0.8)
            scaled_size = (int(size[0] * breath_scale), int(size[1] * breath_scale))
            self._draw_diplodoco(screen, animated_pos, scaled_size, color)
        
        elif animation == "intimidate":
            # Efeito intimidador para T-Rex
            intimidate_phase = animation_time * 1.2
            self._draw_t_rex(screen, animated_pos, size, color, intimidate_phase)
    
    def _draw_rock_tools(self, screen, pos, size, color):
        """Desenha ferramentas de pedra"""
        # Pedra principal
        pygame.draw.ellipse(screen, color, (*pos, *size))
        
        # Lascas ao redor
        for i in range(3):
            chip_x = pos[0] + random.randint(-5, size[0] + 5)
            chip_y = pos[1] + random.randint(-5, size[1] + 5)
            chip_size = random.randint(2, 4)
            pygame.draw.circle(screen, (160, 160, 160), (chip_x, chip_y), chip_size)
    
    def _draw_fishing_spot(self, screen, pos, size, color, ripple_radius):
        """Desenha local de pesca com ondulações"""
        # Área de água
        water_rect = pygame.Rect(*pos, *size)
        pygame.draw.ellipse(screen, color, water_rect)
        
        # Ondulações concêntricas
        center = (pos[0] + size[0]//2, pos[1] + size[1]//2)
        for i in range(3):
            radius = int(ripple_radius + i * 3)
            if radius > 0:
                pygame.draw.circle(screen, (255, 255, 255), center, radius, 1)
    
    def _draw_tree_stump(self, screen, pos, size, color):
        """Desenha toco de árvore cortada"""
        # Tronco
        trunk_rect = pygame.Rect(pos[0], pos[1] + size[1]//2, size[0], size[1]//2)
        pygame.draw.rect(screen, color, trunk_rect)
        
        # Copa da árvore (parcialmente cortada)
        crown_center = (pos[0] + size[0]//2, pos[1] + size[1]//3)
        crown_radius = size[0]//3
        pygame.draw.circle(screen, (0, 100, 0), crown_center, crown_radius)
        
        # Marcas de corte
        for i in range(2):
            cut_y = pos[1] + size[1]//2 + i * 8
            pygame.draw.line(screen, (160, 82, 45), (pos[0], cut_y), (pos[0] + size[0], cut_y), 2)
    
    def _draw_worker(self, screen, pos, size, color, work_phase):
        """Desenha trabalhador tribal"""
        # Corpo
        body_rect = pygame.Rect(pos[0], pos[1] + size[1]//3, size[0]//2, size[1]*2//3)
        pygame.draw.rect(screen, color, body_rect)
        
        # Cabeça
        head_center = (pos[0] + size[0]//4, pos[1] + size[1]//6)
        head_radius = size[0]//6
        pygame.draw.circle(screen, color, head_center, head_radius)
        
        # Ferramenta (move com animação de trabalho)
        tool_offset = int(3 * math.sin(work_phase))
        tool_x = pos[0] + size[0]//2 + tool_offset
        tool_y = pos[1] + size[1]//2
        pygame.draw.line(screen, (139, 69, 19), (tool_x, tool_y), (tool_x + 10, tool_y - 10), 3)
        
        # Cabelo/pele de animal
        pygame.draw.circle(screen, (101, 67, 33), head_center, head_radius + 2, 2)
    
    def _draw_cave(self, screen, pos, size, color, glow_intensity):
        """Desenha caverna com brilho do fogo"""
        # Entrada da caverna
        cave_points = [
            (pos[0], pos[1] + size[1]),
            (pos[0] + size[0]//4, pos[1]),
            (pos[0] + size[0]*3//4, pos[1]),
            (pos[0] + size[0], pos[1] + size[1])
        ]
        pygame.draw.polygon(screen, color, cave_points)
        
        # Brilho interno do fogo
        fire_color = (255, int(100 * glow_intensity), 0)
        fire_center = (pos[0] + size[0]//2, pos[1] + size[1]*2//3)
        fire_radius = int(8 * glow_intensity)
        if fire_radius > 2:
            pygame.draw.circle(screen, fire_color, fire_center, fire_radius)
        
        # Fumaça
        smoke_color = (128, 128, 128)
        smoke_y = pos[1] - 10
        for i in range(3):
            smoke_x = pos[0] + size[0]//2 + random.randint(-5, 5)
            pygame.draw.circle(screen, smoke_color, (smoke_x, smoke_y - i * 8), 3 - i)
    
    def _draw_diplodoco(self, screen, pos, size, color):
        """Desenha diplodoco (dinossauro herbívoro)"""
        # Corpo principal
        body_rect = pygame.Rect(pos[0] + size[0]//4, pos[1] + size[1]//2, size[0]//2, size[1]//3)
        pygame.draw.ellipse(screen, color, body_rect)
        
        # Pescoço longo
        neck_start = (pos[0] + size[0]//4, pos[1] + size[1]//2)
        neck_end = (pos[0], pos[1] + size[1]//4)
        pygame.draw.line(screen, color, neck_start, neck_end, 8)
        
        # Cabeça
        head_center = neck_end
        pygame.draw.circle(screen, color, head_center, 6)
        
        # Cauda longa
        tail_start = (pos[0] + size[0]*3//4, pos[1] + size[1]*2//3)
        tail_end = (pos[0] + size[0], pos[1] + size[1]//3)
        pygame.draw.line(screen, color, tail_start, tail_end, 6)
        
        # Pernas
        for i in range(4):
            leg_x = pos[0] + size[0]//4 + i * size[0]//8
            leg_y = pos[1] + size[1]*5//6
            pygame.draw.line(screen, color, (leg_x, pos[1] + size[1]*2//3), (leg_x, leg_y), 4)
    
    def _draw_t_rex(self, screen, pos, size, color, intimidate_phase):
        """Desenha T-Rex com efeito intimidador"""
        # Corpo principal
        body_rect = pygame.Rect(pos[0] + size[0]//3, pos[1] + size[1]//3, size[0]//3, size[1]//2)
        pygame.draw.ellipse(screen, color, body_rect)
        
        # Cabeça grande
        head_size = size[0]//3
        head_center = (pos[0] + size[0]//6, pos[1] + size[1]//6)
        pygame.draw.ellipse(screen, color, (head_center[0] - head_size//2, head_center[1] - head_size//2, head_size, head_size))
        
        # Mandíbula (abre e fecha com intimidação)
        jaw_offset = int(3 * abs(math.sin(intimidate_phase)))
        jaw_rect = pygame.Rect(head_center[0] - head_size//3, head_center[1] + jaw_offset, head_size//2, head_size//4)
        pygame.draw.rect(screen, (200, 0, 0), jaw_rect)
        
        # Dentes
        for i in range(4):
            tooth_x = jaw_rect.x + i * 4 + 2
            tooth_y = jaw_rect.y
            pygame.draw.line(screen, (255, 255, 255), (tooth_x, tooth_y), (tooth_x, tooth_y - 3), 1)
        
        # Pernas poderosas
        leg1_start = (pos[0] + size[0]//2, pos[1] + size[1]*5//6)
        leg1_end = (pos[0] + size[0]//2, pos[1] + size[1])
        pygame.draw.line(screen, color, leg1_start, leg1_end, 8)
        
        leg2_start = (pos[0] + size[0]*2//3, pos[1] + size[1]*5//6)
        leg2_end = (pos[0] + size[0]*2//3, pos[1] + size[1])
        pygame.draw.line(screen, color, leg2_start, leg2_end, 8)
        
        # Braços pequenos
        arm_x = pos[0] + size[0]//2
        arm_y = pos[1] + size[1]//2
        pygame.draw.line(screen, color, (arm_x, arm_y), (arm_x + 8, arm_y + 5), 3)
        
        # Cauda
        tail_start = (pos[0] + size[0]*2//3, pos[1] + size[1]//2)
        tail_end = (pos[0] + size[0], pos[1] + size[1]*2//3)
        pygame.draw.line(screen, color, tail_start, tail_end, 6)
        
        # Efeito de intimidação (aura vermelha)
        if intimidate_phase > 0:
            intimidate_intensity = abs(math.sin(intimidate_phase))
            if intimidate_intensity > 0.5:
                aura_color = (255, 0, 0, int(100 * intimidate_intensity))
                # Desenha círculos concêntricos para simular aura
                center = (pos[0] + size[0]//2, pos[1] + size[1]//2)
                for i in range(3):
                    radius = int(size[0]//2 + i * 10 * intimidate_intensity)
                    pygame.draw.circle(screen, (255, 100, 100), center, radius, 1)
    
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