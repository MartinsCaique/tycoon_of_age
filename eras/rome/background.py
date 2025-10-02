"""
Sistema de elementos de background para a era romana
"""

import pygame
import random
import math

class RomeBackground:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.elements = {}
        self.animated_elements = []
        self.particle_systems = []
        
        # Configurações específicas de Roma
        self.marble_color = (248, 248, 255)      # Branco mármore
        self.sky_color = (135, 206, 235)         # Azul mediterrâneo
        self.tiber_color = (30, 144, 255)        # Azul do Tibre
        self.stone_color = (169, 169, 169)       # Cinza pedra
        self.gold_color = (255, 215, 0)          # Dourado imperial
        
        self._init_background_elements()
    
    def _init_background_elements(self):
        """Inicializa elementos de fundo baseados nos itens"""
        self.elements = {
            "weapon_forges": {
                "positions": [],
                "max_count": 15,
                "current_count": 0,
                "sprite_size": (32, 28),
                "color": (255, 69, 0),
                "animation": "forge_fire"
            },
            "aqueducts": {
                "positions": [],
                "max_count": 12,
                "current_count": 0,
                "sprite_size": (48, 24),
                "color": (169, 169, 169),
                "animation": "water_flow"
            },
            "legion_camps": {
                "positions": [],
                "max_count": 10,
                "current_count": 0,
                "sprite_size": (44, 36),
                "color": (220, 20, 60),
                "animation": "military_march"
            },
            "senate_houses": {
                "positions": [],
                "max_count": 8,
                "current_count": 0,
                "sprite_size": (52, 40),
                "color": (128, 0, 128),
                "animation": "political_activity"
            },
            "coliseums": {
                "positions": [],
                "max_count": 4,
                "current_count": 0,
                "sprite_size": (80, 64),
                "color": (255, 215, 0),
                "animation": "arena_spectacle"
            },
            "imperial_palaces": {
                "positions": [],
                "max_count": 2,
                "current_count": 0,
                "sprite_size": (96, 72),
                "color": (255, 215, 0),
                "animation": "imperial_majesty"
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
        """Desenha o fundo base de Roma (céu, colinas, Tibre)"""
        # Céu gradiente mediterrâneo
        for y in range(self.screen_height // 3):
            color_ratio = y / (self.screen_height // 3)
            r = int(self.sky_color[0] * (1 - color_ratio) + 255 * color_ratio)
            g = int(self.sky_color[1] * (1 - color_ratio) + 248 * color_ratio)
            b = int(self.sky_color[2] * (1 - color_ratio) + 220 * color_ratio)
            pygame.draw.line(screen, (r, g, b), (0, y), (self.screen_width, y))
        
        # Colinas romanas
        hills_rect = pygame.Rect(0, self.screen_height // 3, self.screen_width, self.screen_height * 2 // 3)
        screen.fill((144, 238, 144), hills_rect)  # Verde das colinas
        
        # Rio Tibre
        tiber_width = 50
        tiber_x = self.screen_width - tiber_width - 30
        tiber_rect = pygame.Rect(tiber_x, self.screen_height // 2, tiber_width, self.screen_height // 2)
        screen.fill(self.tiber_color, tiber_rect)
        
        # Sete colinas de Roma
        self._draw_seven_hills(screen)
        
        # Via Appia (estrada romana)
        self._draw_roman_road(screen)
    
    def _draw_seven_hills(self, screen):
        """Desenha as famosas sete colinas de Roma"""
        hill_color = (107, 142, 35)  # Verde oliva
        
        # Palatino
        palatine_points = [
            (80, self.screen_height // 2),
            (140, self.screen_height // 3 + 20),
            (200, self.screen_height // 2)
        ]
        pygame.draw.polygon(screen, hill_color, palatine_points)
        
        # Capitólio
        capitol_points = [
            (160, self.screen_height // 2),
            (220, self.screen_height // 3 + 10),
            (280, self.screen_height // 2)
        ]
        pygame.draw.polygon(screen, hill_color, capitol_points)
        
        # Aventino
        aventine_points = [
            (240, self.screen_height // 2),
            (300, self.screen_height // 3 + 30),
            (360, self.screen_height // 2)
        ]
        pygame.draw.polygon(screen, hill_color, aventine_points)
    
    def _draw_roman_road(self, screen):
        """Desenha uma estrada romana (Via Appia)"""
        road_color = (169, 169, 169)  # Cinza das pedras
        road_width = 25
        
        # Estrada principal
        road_y = self.screen_height * 3 // 4
        pygame.draw.rect(screen, road_color, (0, road_y, self.screen_width, road_width))
        
        # Pedras da estrada (detalhamento)
        for x in range(0, self.screen_width, 30):
            for y in range(road_y, road_y + road_width, 8):
                stone_size = random.randint(3, 6)
                stone_color = (random.randint(150, 180), random.randint(150, 180), random.randint(150, 180))
                pygame.draw.circle(screen, stone_color, (x + random.randint(-5, 5), y), stone_size//2)
    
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
        
        if animation == "forge_fire":
            # Fogo da forja para gládios
            fire_intensity = 0.7 + 0.3 * math.sin(animation_time * 3)
            self._draw_weapon_forge(screen, animated_pos, size, color, fire_intensity)
        
        elif animation == "water_flow":
            # Fluxo de água para aquedutos
            flow_phase = animation_time * 2
            self._draw_aqueduct(screen, animated_pos, size, color, flow_phase)
        
        elif animation == "military_march":
            # Marcha militar para legiões
            march_phase = animation_time * 1.5
            self._draw_legion_camp(screen, animated_pos, size, color, march_phase)
        
        elif animation == "political_activity":
            # Atividade política para senado
            activity_phase = animation_time * 1.0
            self._draw_senate_house(screen, animated_pos, size, color, activity_phase)
        
        elif animation == "arena_spectacle":
            # Espetáculo na arena para coliseus
            spectacle_phase = animation_time * 0.8
            self._draw_coliseum(screen, animated_pos, size, color, spectacle_phase)
        
        elif animation == "imperial_majesty":
            # Majestade imperial para palácios de César
            majesty_phase = animation_time * 0.6
            self._draw_imperial_palace(screen, animated_pos, size, color, majesty_phase)
    
    def _draw_weapon_forge(self, screen, pos, size, color, fire_intensity):
        """Desenha forja de armas com fogo"""
        # Base da forja
        forge_color = (64, 64, 64)  # Cinza escuro do ferro
        forge_rect = pygame.Rect(pos[0], pos[1] + size[1]//3, size[0]*2//3, size[1]*2//3)
        pygame.draw.rect(screen, forge_color, forge_rect)
        
        # Fogo da forja
        fire_color = (int(255 * fire_intensity), int(100 * fire_intensity), 0)
        fire_center = (pos[0] + size[0]//2, pos[1] + size[1]//2)
        fire_radius = int(8 * fire_intensity)
        if fire_radius > 2:
            pygame.draw.circle(screen, fire_color, fire_center, fire_radius)
        
        # Fagulhas
        for i in range(3):
            spark_x = pos[0] + size[0]//2 + random.randint(-8, 8)
            spark_y = pos[1] + random.randint(0, size[1]//3)
            spark_color = (255, 255, 0) if fire_intensity > 0.8 else (255, 165, 0)
            pygame.draw.circle(screen, spark_color, (spark_x, spark_y), 1)
        
        # Gládio sendo forjado
        sword_color = (192, 192, 192)  # Prata
        sword_rect = pygame.Rect(pos[0] + size[0]//4, pos[1], size[0]//8, size[1]//3)
        pygame.draw.rect(screen, sword_color, sword_rect)
    
    def _draw_aqueduct(self, screen, pos, size, color, flow_phase):
        """Desenha aqueduto com fluxo de água"""
        # Estrutura do aqueduto
        arch_color = (169, 169, 169)  # Cinza pedra
        
        # Arcos do aqueduto
        for i in range(2):
            arch_x = pos[0] + i * size[0]//2
            arch_center = (arch_x + size[0]//4, pos[1] + size[1]*2//3)
            arch_radius = size[1]//4
            pygame.draw.circle(screen, arch_color, arch_center, arch_radius, 3)
        
        # Canal superior
        canal_rect = pygame.Rect(pos[0], pos[1], size[0], size[1]//4)
        pygame.draw.rect(screen, arch_color, canal_rect)
        
        # Água fluindo
        water_color = (30, 144, 255)
        water_offset = int(5 * math.sin(flow_phase))
        water_rect = pygame.Rect(pos[0] + 2 + water_offset, pos[1] + 2, size[0] - 4, size[1]//4 - 4)
        pygame.draw.rect(screen, water_color, water_rect)
    
    def _draw_legion_camp(self, screen, pos, size, color, march_phase):
        """Desenha acampamento de legião com soldados marchando"""
        # Tendas do acampamento
        tent_color = (139, 69, 19)  # Marrom couro
        for i in range(2):
            tent_x = pos[0] + i * size[0]//2
            tent_points = [
                (tent_x, pos[1] + size[1]),
                (tent_x + size[0]//4, pos[1] + size[1]//2),
                (tent_x + size[0]//2, pos[1] + size[1])
            ]
            pygame.draw.polygon(screen, tent_color, tent_points)
        
        # Estandarte da legião
        pole_color = (139, 69, 19)
        flag_color = (220, 20, 60)
        
        pole_rect = pygame.Rect(pos[0] + size[0]//2 - 1, pos[1], 2, size[1]//2)
        pygame.draw.rect(screen, pole_color, pole_rect)
        
        flag_wave = int(3 * math.sin(march_phase))
        flag_points = [
            (pos[0] + size[0]//2, pos[1]),
            (pos[0] + size[0]//2 + 12 + flag_wave, pos[1] + 4),
            (pos[0] + size[0]//2 + 8 + flag_wave, pos[1] + 12)
        ]
        pygame.draw.polygon(screen, flag_color, flag_points)
    
    def _draw_senate_house(self, screen, pos, size, color, activity_phase):
        """Desenha casa do senado com atividade política"""
        # Base do edifício
        building_color = (248, 248, 255)  # Mármore branco
        building_rect = pygame.Rect(pos[0], pos[1] + size[1]//3, size[0], size[1]*2//3)
        pygame.draw.rect(screen, building_color, building_rect)
        
        # Colunas romanas
        column_color = (220, 220, 220)
        for i in range(4):
            column_x = pos[0] + (i + 1) * size[0] // 5
            column_rect = pygame.Rect(column_x, pos[1] + size[1]//4, 4, size[1]*2//3)
            pygame.draw.rect(screen, column_color, column_rect)
        
        # Frontão triangular
        pediment_points = [
            (pos[0], pos[1] + size[1]//3),
            (pos[0] + size[0]//2, pos[1]),
            (pos[0] + size[0], pos[1] + size[1]//3)
        ]
        pygame.draw.polygon(screen, building_color, pediment_points)
    
    def _draw_coliseum(self, screen, pos, size, color, spectacle_phase):
        """Desenha coliseu com espetáculo"""
        # Estrutura principal do coliseu
        coliseum_color = (222, 184, 135)  # Cor da pedra envelhecida
        
        # Base oval do coliseu
        outer_rect = pygame.Rect(pos[0], pos[1], size[0], size[1])
        pygame.draw.ellipse(screen, coliseum_color, outer_rect)
        
        # Arena interna
        arena_rect = pygame.Rect(pos[0] + size[0]//4, pos[1] + size[1]//4, size[0]//2, size[1]//2)
        arena_color = (210, 180, 140)  # Cor da areia
        pygame.draw.ellipse(screen, arena_color, arena_rect)
    
    def _draw_imperial_palace(self, screen, pos, size, color, majesty_phase):
        """Desenha palácio imperial com majestade"""
        # Base do palácio
        palace_color = (255, 215, 0)  # Dourado imperial
        palace_rect = pygame.Rect(pos[0], pos[1] + size[1]//3, size[0], size[1]*2//3)
        pygame.draw.rect(screen, palace_color, palace_rect)
        
        # Torres imperiais
        tower_width = size[0] // 5
        tower_height = size[1] // 2
        
        # Torre central (mais alta)
        central_tower = pygame.Rect(pos[0] + size[0]//2 - tower_width//2, pos[1] - tower_height//2, tower_width, tower_height)
        pygame.draw.rect(screen, palace_color, central_tower)
    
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