import time
import random
import pygame
from config import *

class Game:
    def __init__(self):
        # Estado geral do jogo
        self.game_state = "intro"  # intro, playing, shop, ending, roulette
        self.running = True
        self._buttons_initialized = False

        # Recursos do jogador
        self.bones = 0
        self.pernil = 0
        self.bones_per_click = 1
        self.auto_bones_per_second = 0

        # Sistema de XP REFORMULADO - agora baseado em completar a loja
        self.current_era = 1
        self.era_name = "Pré-História"
        self.next_era_cost = 50000  # Custo MUITO alto para próxima era
        self.can_advance_era = False

        # Timers e intervalos
        self.last_auto_collection = time.time()
        self.last_pernil_gift = time.time()
        self.pernil_gift_interval = random.randint(15, 30)
        
        # Sistema de eventos aleatórios
        self.last_random_event = time.time()
        self.random_event_interval = random.randint(60, 180)  # 1-3 minutos
        self.current_event = None
        
        # Sistema de roleta - VALORES ÚNICOS (removida duplicação)
        self.last_roulette_free = time.time() - 300  # Permite giro grátis inicial após 5 min
        self.free_roulette_interval = 300  # 5 minutos entre giros grátis
        self.roulette_cost = 3  # Custo de 3 pernis para giro pago
        self.game_start_time = time.time()
        
        # Variáveis de animação da roleta
        self.roulette_rotation = 0
        self.roulette_spinning = False
        self.roulette_spin_start = 0
        self.roulette_result_display = None
        self.result_display_timer = 0

        # Carrega as imagens dos itens da loja ANTES de definir os itens
        self.shop_item_images = self.load_shop_item_images(self.current_era)

        # Sistema de Loja REFORMULADO - agora com mais itens e balanceamento
        self.shop_items = {
            "pedra_lascada": {
                "name": "Pedra Lascada",
                "base_price_bones": 15,
                "base_price_pernil": 0,
                "current_price_bones": 15,
                "current_price_pernil": 0,
                "owned": 0,
                "max_owned": 15,  # Aumentado
                "bones_per_second": 0.3,
                "description": "Ferramenta primitiva básica\n+0.3 ossos/seg",
                "image_placeholder": ":rock:",
                "image": self.shop_item_images.get("pedra_lascada"),
                "unlocked": True,
                "background_element": "rocks"
            },
            "vara_pesca": {
                "name": "Vara de Pesca", 
                "base_price_bones": 45,
                "base_price_pernil": 0,
                "current_price_bones": 45,
                "current_price_pernil": 0,
                "owned": 0,
                "max_owned": 12,
                "bones_per_second": 0.8,
                "description": "Pesca peixes no rio\n+0.8 ossos/seg",
                "image_placeholder": "🎣",
                "image": self.shop_item_images.get("vara_pesca"),
                "unlocked": False,
                "background_element": "fishing_spots"
            },
            "machado": {
                "name": "Machado de Pedra",
                "base_price_bones": 120,
                "base_price_pernil": 0,
                "current_price_bones": 120,
                "current_price_pernil": 0,
                "owned": 0,
                "max_owned": 10,
                "bones_per_second": 2.0,
                "description": "Corta madeira valiosa\n+2.0 ossos/seg",
                "image_placeholder": "🪓",
                "image": self.shop_item_images.get("machado"),
                "unlocked": False,
                "background_element": "cut_trees"
            },
            "trabalhador": {
                "name": "Trabalhador Tribal",
                "base_price_bones": 350,
                "base_price_pernil": 0,
                "current_price_bones": 350,
                "current_price_pernil": 0,
                "owned": 0,
                "max_owned": 8,
                "bones_per_second": 5.0,
                "description": "Caçador experiente\n+5.0 ossos/seg",
                "image_placeholder": "🧑‍🦲",
                "image": self.shop_item_images.get("trabalhador"),
                "unlocked": False,
                "background_element": "workers"
            },
            "caverna": {
                "name": "Caverna Segura",
                "base_price_bones": 1000,
                "base_price_pernil": 1,
                "current_price_bones": 1000,
                "current_price_pernil": 1,
                "owned": 0,
                "max_owned": 4,
                "bones_per_second": 15.0,
                "description": "Abrigo que atrai recursos\n+15.0 ossos/seg",
                "image_placeholder": "🏠",
                "image": self.shop_item_images.get("caverna"),
                "unlocked": False,
                "background_element": "caves"
            },
            "diplodoco": {
                "name": "Dinossauro Diplodoco",
                "base_price_bones": 3500,
                "base_price_pernil": 3,
                "current_price_bones": 3500,
                "current_price_pernil": 3,
                "owned": 0,
                "max_owned": 2,
                "bones_per_second": 40.0,
                "description": "Gigante herbívoro domesticado\n+40.0 ossos/seg",
                "image_placeholder": "🦕",
                "image": self.shop_item_images.get("diplodoco"),
                "unlocked": False,
                "background_element": "diplodocos"
            },
            "t_rex": {
                "name": "T-Rex Domesticado",
                "base_price_bones": 7500,
                "base_price_pernil": 5,
                "current_price_bones": 7500,
                "current_price_pernil": 5,
                "owned": 0,
                "max_owned": 1,
                "bones_per_second": 80.0,
                "description": "O REI dos dinossauros!\n+80.0 ossos/seg",
                "image_placeholder": "🦖",
                "image": self.shop_item_images.get("t_rex"),
                "unlocked": False,
                "background_element": "t_rex"
            }
        }

        # Elementos visuais do background que aparecem conforme compras
        self.background_elements = {
            "rocks": [],
            "fishing_spots": [],
            "cut_trees": [],
            "campfires": [],
            "workers": [],
            "traps": [],
            "caves": [],
            "totems": [],
            "diplodocos": [],
            "t_rex": []
        }

        # Conquistas
        self.achievements = {
            "Primeiro Osso": {"description": "Colete seu primeiro osso", "achieved": False, "condition": lambda: self.bones >= 1},
            "Colecionador": {"description": "Colete 5000 ossos", "achieved": False, "condition": lambda: self.bones >= 5000},
            "Rico Primitivo": {"description": "Colete 50000 ossos", "achieved": False, "condition": lambda: self.bones >= 50000},
            "Primeiro Pernil": {"description": "Ganhe seu primeiro pernil", "achieved": False, "condition": lambda: self.pernil >= 1},
            "Empreendedor": {"description": "Compre 5 itens diferentes", "achieved": False, "condition": lambda: sum(1 for item in self.shop_items.values() if item["owned"] > 0) >= 5}
        }

        # Efeitos visuais
        self.click_effects = []
        self.pernil_gifts = []
        self.floating_texts = []
        self.floating_icons = []

        # Carrega imagens dos recursos
        self.bone_image = self.load_resource_image(BONE_IMAGE_PATH, FLOATING_ICON_SETTINGS["bone"]["size"])
        self.pernil_image = self.load_resource_image(PERNIL_IMAGE_PATH, FLOATING_ICON_SETTINGS["pernil"]["size"])
        
        # Background
        self.background = self.load_background()
        
        # Interface da loja
        self.shop_scroll_offset = 0
        self.max_shop_scroll = 0  # Será calculado dinamicamente
        self.selected_item = None


    def get_roulette_segments(self):
        """Retorna os 8 segmentos da roleta (4 bons, 4 ruins)."""
        return [
            # 4 SEGMENTOS BONS (50% dos segmentos)
            {
                "name": "Chuva de Ossos",
                "short_name": "Ossos+",
                "description": "Ganhou 50% mais ossos!",
                "effect": lambda: self.add_bones(int(self.bones * 0.5)),
                "good": True
            },
            {
                "name": "Achado Valioso",
                "short_name": "Pernis+",
                "description": "Encontrou 2-4 pernis!",
                "effect": lambda: setattr(self, 'pernil', self.pernil + random.randint(2, 4)),
                "good": True
            },
            {
                "name": "Trabalho Eficiente", 
                "short_name": "Prod+",
                "description": "Produção aumentou 25%!",
                "effect": lambda: setattr(self, 'auto_bones_per_second', self.auto_bones_per_second * 1.25),
                "good": True
            },
            {
                "name": "Descoberta Ancestral",
                "short_name": "XP+",
                "description": "Ganhou experiência extra!",
                "effect": lambda: self.gain_experience_bonus(),
                "good": True
            },
            
            # 4 SEGMENTOS RUINS (50% dos segmentos, com um catastrófico)
            {
                "name": "Roubo Tribal",
                "short_name": "Roubo",
                "description": "Perdeu 30% dos ossos!",
                "effect": lambda: self.apply_roulette_penalty("light", bones_loss=0.3),
                "good": False
            },
            {
                "name": "Ferramentas Quebradas",
                "short_name": "Quebra",
                "description": "Alguns itens foram danificados!",
                "effect": lambda: self.apply_roulette_penalty("medium", item_loss=0.2),
                "good": False
            },
            {
                "name": "Tempestade Destrutiva",
                "short_name": "Storm",
                "description": "Perdeu recursos e produção!",
                "effect": lambda: self.apply_roulette_penalty("heavy", bones_loss=0.4, production_loss=0.3),
                "good": False
            },
            {
                "name": "CATÁSTROFE TOTAL",
                "short_name": "RESET",
                "description": "PERDEU QUASE TUDO!",
                "effect": lambda: self.apply_roulette_penalty("catastrophic"),
                "good": False,
                "probability": 0.02  # 2% de chance (será tratado especialmente)
            }
        ]

    def can_spin_roulette(self, free=False):
        """Verifica se pode girar a roleta."""
        if free:
            time_since_last_free = time.time() - self.last_roulette_free
            return time_since_last_free >= self.free_roulette_interval
        else:
            return self.pernil >= self.roulette_cost

    def spin_roulette(self, free=False):
        """Gira a roleta e retorna resultado."""
        if not self.can_spin_roulette(free):
            return None
        
        # Cobra o custo
        if not free:
            self.pernil -= self.roulette_cost
        else:
            self.last_roulette_free = time.time()
        
        segments = self.get_roulette_segments()
        
        # Trata o resultado catastrófico especialmente (2% de chance)
        catastrophic_segment = segments[-1]  # Último segmento
        if random.random() < catastrophic_segment.get("probability", 0.02):
            result = catastrophic_segment
        else:
            # Seleciona entre os outros 7 segmentos normalmente
            result = random.choice(segments[:-1])
        
        # Aplica o efeito
        result["effect"]()
        
        return result

    def apply_roulette_penalty(self, severity, bones_loss=0, production_loss=0, item_loss=0):
        """Aplica penalidades da roleta com sistema de redução de XP."""
        
        # Sistema de "XP" baseado em progresso total
        total_progress = self.get_total_progress_score()
        
        if severity == "light":
            # Penalidade leve - apenas recursos
            bones_to_lose = int(self.bones * bones_loss)
            self.bones = max(0, self.bones - bones_to_lose)
            self.reduce_experience(total_progress * 0.05)  # 5% do progresso
            
        elif severity == "medium":
            # Penalidade média - recursos e alguns itens
            bones_to_lose = int(self.bones * bones_loss)
            self.bones = max(0, self.bones - bones_to_lose)
            
            # Reduz itens aleatoriamente
            self.reduce_random_items(item_loss)
            self.reduce_experience(total_progress * 0.15)  # 15% do progresso
            
        elif severity == "heavy":
            # Penalidade pesada - recursos, produção e itens
            bones_to_lose = int(self.bones * bones_loss)
            self.bones = max(0, self.bones - bones_to_lose)
            
            # Reduz produção
            production_to_lose = self.auto_bones_per_second * production_loss
            self.auto_bones_per_second = max(0, self.auto_bones_per_second - production_to_lose)
            
            # Reduz itens significativamente
            self.reduce_random_items(item_loss + 0.1)
            self.reduce_experience(total_progress * 0.25)  # 25% do progresso
            
        elif severity == "catastrophic":
            # PENALIDADE CATASTRÓFICA - perde quase tudo (2% de chance)
            self.bones = int(self.bones * 0.1)  # Mantém apenas 10%
            self.pernil = max(0, self.pernil - 2)  # Perde 2 pernis
            self.auto_bones_per_second *= 0.3  # Mantém apenas 30% da produção
            
            # Reduz drasticamente os itens
            for item_key, item in self.shop_items.items():
                if item["owned"] > 0:
                    items_to_keep = max(1, int(item["owned"] * 0.2))  # Mantém 20%
                    items_lost = item["owned"] - items_to_keep
                    item["owned"] = items_to_keep
                    
                    # Remove elementos visuais correspondentes
                    if item["background_element"] in self.background_elements:
                        elements = self.background_elements[item["background_element"]]
                        for _ in range(min(items_lost, len(elements))):
                            if elements:
                                elements.pop()
            
            # Perde muito progresso
            self.reduce_experience(total_progress * 0.6)  # 60% do progresso

    def reduce_random_items(self, loss_percentage):
        """Reduz aleatoriamente a quantidade de itens possuídos."""
        for item_key, item in self.shop_items.items():
            if item["owned"] > 0 and random.random() < 0.7:  # 70% de chance de afetar cada item
                items_to_lose = max(1, int(item["owned"] * loss_percentage))
                items_to_lose = min(items_to_lose, item["owned"])
                
                item["owned"] -= items_to_lose
                
                # Ajusta produção
                production_lost = items_to_lose * item["bones_per_second"]
                self.auto_bones_per_second = max(0, self.auto_bones_per_second - production_lost)
                
                # Remove elementos visuais
                if item["background_element"] in self.background_elements:
                    elements = self.background_elements[item["background_element"]]
                    for _ in range(min(items_to_lose, len(elements))):
                        if elements:
                            elements.pop()

    def get_total_progress_score(self):
        """Calcula pontuação total de progresso baseado em ossos, itens e produção."""
        bones_score = self.bones * 0.1
        items_score = sum(item["owned"] * item["bones_per_second"] * 100 
                         for item in self.shop_items.values()) 
        production_score = self.auto_bones_per_second * 1000
        
        return bones_score + items_score + production_score

    def reduce_experience(self, experience_loss):
        """Simula redução de 'XP' reduzindo preços ligeiramente para compensar."""
        # Para compensar a perda de progresso, reduz ligeiramente os preços dos itens
        # Isso simula "aprender com os erros" e representa perda de XP
        discount_factor = max(0.95, 1.0 - (experience_loss / 10000))  # Desconto de até 5%
        
        for item in self.shop_items.values():
            item["current_price_bones"] = int(item["current_price_bones"] * discount_factor)
            item["current_price_pernil"] = max(0, int(item["current_price_pernil"] * discount_factor))

    def gain_experience_bonus(self):
        """Aplica bônus de experiência (resultado bom da roleta)."""
        # Reduz preços dos itens em 10-20% como bônus de "experiência"
        discount = random.uniform(0.10, 0.20)
        
        for item in self.shop_items.values():
            if item["current_price_bones"] > item["base_price_bones"]:
                item["current_price_bones"] = int(item["current_price_bones"] * (1 - discount))
            if item["current_price_pernil"] > item["base_price_pernil"]:
                item["current_price_pernil"] = max(0, int(item["current_price_pernil"] * (1 - discount)))

    def get_roulette_result_angle(self):
        """Calcula o ângulo do resultado para animação."""
        if hasattr(self, 'roulette_result_display'):
            segments = self.get_roulette_segments()
            result_index = 0
            for i, segment in enumerate(segments):
                if segment["name"] == self.roulette_result_display["name"]:
                    result_index = i
                    break
            
            # Ângulo para alinhar o ponteiro com o resultado
            angle_per_segment = 360 / 8
            target_angle = -(result_index * angle_per_segment + angle_per_segment / 2)
            return target_angle + random.randint(-10, 10)  # Pequena variação
        
        return 0

    def load_shop_item_images(self, era_number=None):
        """Carrega todas as imagens dos itens da loja."""
        if era_number is None:
            era_number = self.current_era
        
        if era_number not in ERA_CONFIGS:
            print(f"❌ Era {era_number} não encontrada!")
            return {}
        
        era_config = ERA_CONFIGS[era_number]
        shop_images = {}
        
        print(f"🎮 Carregando imagens da {era_config['name']} (Era {era_number})")
        
        for item_key, item_config in era_config["items"].items():
            image_path = item_config["image"]
            target_size = item_config["size"]
            
            try:
                image = pygame.image.load(image_path).convert_alpha()
                shop_images[item_key] = pygame.transform.scale(image, target_size)
                print(f"✅ {item_key}: {image_path} ({target_size[0]}x{target_size[1]})")
            except pygame.error as e:
                print(f"❌ Erro ao carregar {item_key}: {image_path}")
                placeholder = self.create_image_placeholder(item_key, target_size)
                shop_images[item_key] = placeholder

        
        return shop_images

    def create_image_placeholder(self, item_key, target_size):
        """Cria um placeholder visual para itens sem imagem."""
        placeholder = pygame.Surface(target_size, pygame.SRCALPHA)
        
        color_map = {
            "pedra_lascada": (128, 128, 128),
            "machado": (139, 69, 19),
            "trabalhador": (222, 184, 135),
            "t_rex": (34, 139, 34),
            "vara_pesca": (65, 105, 225),
            "caverna": (105, 105, 105),
            "diplodoco": (50, 205, 50),
            "fogueira": (255, 140, 0),
            "armadilha": (160, 82, 45),
            "totem": (139, 90, 43)
        }
        
        color = color_map.get(item_key, (200, 200, 200))
        center = (target_size[0] // 2, target_size[1] // 2)
        radius = min(target_size) // 2 - 5
        pygame.draw.circle(placeholder, color, center, radius)
        pygame.draw.circle(placeholder, WHITE, center, radius, 2)
        
        font = pygame.font.Font(None, 16)
        text = font.render(item_key[:3].upper(), True, WHITE)
        text_rect = text.get_rect(center=center)
        placeholder.blit(text, text_rect)
        
        return placeholder

    def load_resource_image(self, image_path, target_size):
        """Carrega e redimensiona imagens dos recursos."""
        try:
            image = pygame.image.load(image_path).convert_alpha()
            return pygame.transform.scale(image, target_size)
        except pygame.error:
            print(f"Aviso: Imagem não encontrada em '{image_path}'. Criando placeholder.")
            placeholder = pygame.Surface(target_size, pygame.SRCALPHA)
            if "osso" in image_path.lower():
                pygame.draw.ellipse(placeholder, WHITE, placeholder.get_rect())
                pygame.draw.ellipse(placeholder, GRAY, placeholder.get_rect(), 2)
            else:
                pygame.draw.rect(placeholder, BROWN, placeholder.get_rect(), border_radius=5)
                pygame.draw.rect(placeholder, RED, placeholder.get_rect(), 2, border_radius=5)
            return placeholder
    
    def load_background(self):
        background_sound_pre = pygame.mixer.Sound("assets/audio/backgroundSoundGamePre.mp3")
        try:
            background = pygame.image.load(BACKGROUND_IMAGE_PATH).convert()
            background_sound_pre.play()
            return pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
        except pygame.error:
            print(f"Aviso: Imagem de fundo não encontrada. Usando fundo padrão.")
            background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            for y in range(SCREEN_HEIGHT):
                color_intensity = int(135 + (120 * y / SCREEN_HEIGHT))
                color = (30, 144, min(255, color_intensity))
                pygame.draw.line(background, color, (0, y), (SCREEN_WIDTH, y))
            return background

    def add_floating_icon(self, icon_type, pos, amount=1):
        """Adiciona um ícone flutuante (osso ou pernil)."""
        settings = FLOATING_ICON_SETTINGS[icon_type]
        
        varied_pos = [
            pos[0] + random.randint(-20, 20),
            pos[1] + random.randint(-10, 10)
        ]
        varied_speed = settings["speed"] + random.randint(-20, 20)
        
        floating_icon = {
            "type": icon_type,
            "pos": varied_pos,
            "speed": varied_speed,
            "timer": settings["duration"],
            "max_timer": settings["duration"],
            "amount": amount,
            "fade_start": settings["fade_start"]
        }
        
        self.floating_icons.append(floating_icon)

    def can_afford_item(self, item_key):
        """Verifica se pode comprar um item."""
        item = self.shop_items[item_key]
        return (self.bones >= item["current_price_bones"] and 
                self.pernil >= item["current_price_pernil"] and
                item["owned"] < item["max_owned"] and
                item["unlocked"])

    def buy_item(self, item_key):
        """Compra um item da loja."""
        if not self.can_afford_item(item_key):
            return False
            
        item = self.shop_items[item_key]
        
        # Deduz recursos
        self.bones -= item["current_price_bones"]
        self.pernil -= item["current_price_pernil"]
        
        # Adiciona o item
        item["owned"] += 1
        
        # Aumenta produção automática
        self.auto_bones_per_second += item["bones_per_second"]
        
        # Adiciona elemento visual ao background
        self.add_background_element(item["background_element"])
        
        # Atualiza preço (aumenta 40% agora para ser menos agressivo)
        item["current_price_bones"] = int(item["current_price_bones"] * 1.4)
        item["current_price_pernil"] = int(item["current_price_pernil"] * 1.4)
        
        # Desbloqueia próximo item
        self.unlock_next_item(item_key)
        
        # Verifica se pode avançar era
        self.check_era_advancement()
        
        return True

    def add_background_element(self, element_type):
        """Adiciona um elemento visual ao background."""
        if element_type == "caves":
            # Posições específicas para cavernas
            cave_positions = [
                (80, 450),   # Caverna esquerda inferior
                (280, 470),  # Caverna direita inferior
                (180, 400),  # Caverna central inferior
                (120, 520)   # Caverna central-esquerda
            ]
            
            cave_count = len(self.background_elements["caves"])
            if cave_count < len(cave_positions):
                pos = cave_positions[cave_count]
            else:
                pos = (random.randint(60, 300), random.randint(400, 520))
            
            scale = random.uniform(0.8, 1.2)
            self.background_elements["caves"].append({"pos": pos, "scale": scale})
            
        elif element_type == "workers":
            # Trabalhadores em áreas de trabalho
            work_zones = [
                (100, 150), (250, 180), (150, 250), (200, 320),
                (80, 300), (280, 280), (120, 380), (240, 350)
            ]
            
            worker_count = len(self.background_elements["workers"])
            if worker_count < len(work_zones):
                pos = work_zones[worker_count]
            else:
                pos = (random.randint(60, 300), random.randint(150, 400))
            
            scale = random.uniform(0.6, 1.0)
            self.background_elements["workers"].append({
                "pos": pos, 
                "scale": scale,
                "animation_offset": 0
            })
            
        elif element_type == "rocks":
            # Posições para pedras lascadas
            rock_positions = [
                (120, 200), (240, 220), (80, 280), (300, 250),
                (160, 350), (200, 180), (260, 320), (100, 400),
                (280, 380), (140, 480), (220, 460), (180, 520),
                (90, 360), (250, 180), (160, 280)
            ]
            
            rock_count = len(self.background_elements["rocks"])
            if rock_count < len(rock_positions):
                pos = rock_positions[rock_count]
            else:
                pos = (random.randint(60, 320), random.randint(180, 540))
            
            scale = random.uniform(0.5, 0.9)
            self.background_elements["rocks"].append({"pos": pos, "scale": scale})
            
        elif element_type == "fishing_spots":
            # Posições para varas de pesca (perto da água)
            fishing_positions = [
                (70, 300), (90, 350), (110, 400), (130, 450),
                (300, 320), (280, 370), (260, 420), (240, 470),
                (150, 480), (180, 500), (200, 520), (220, 540)
            ]
            
            fishing_count = len(self.background_elements["fishing_spots"])
            if fishing_count < len(fishing_positions):
                pos = fishing_positions[fishing_count]
            else:
                pos = (random.randint(60, 320), random.randint(300, 550))
            
            scale = random.uniform(0.7, 1.1)
            self.background_elements["fishing_spots"].append({"pos": pos, "scale": scale})
            
        elif element_type == "cut_trees":
            # Posições para machados (áreas de floresta)
            tree_positions = [
                (250, 150), (280, 200), (300, 250), (270, 300),
                (290, 350), (260, 400), (240, 450), (220, 500),
                (200, 160), (180, 190)
            ]
            
            tree_count = len(self.background_elements["cut_trees"])
            if tree_count < len(tree_positions):
                pos = tree_positions[tree_count]
            else:
                pos = (random.randint(200, 320), random.randint(150, 520))
            
            scale = random.uniform(0.6, 1.0)
            self.background_elements["cut_trees"].append({"pos": pos, "scale": scale})
            
        elif element_type == "diplodocos":
            # Posições para diplodocos (áreas abertas)
            diplo_positions = [
                (180, 250), (200, 350)
            ]
            
            diplo_count = len(self.background_elements["diplodocos"])
            if diplo_count < len(diplo_positions):
                pos = diplo_positions[diplo_count]
            else:
                pos = (random.randint(120, 240), random.randint(200, 400))
            
            scale = random.uniform(1.2, 1.8)
            self.background_elements["diplodocos"].append({
                "pos": pos, 
                "scale": scale,
                "animation_offset": 0
            })
            
        elif element_type == "t_rex":
            # Posição para T-Rex (centro da tela, imponente)
            trex_positions = [
                (180, 300)  # Apenas uma posição central
            ]
            
            trex_count = len(self.background_elements["t_rex"])
            if trex_count < len(trex_positions):
                pos = trex_positions[trex_count]
            else:
                pos = (180, 300)  # Sempre no centro
            
            scale = random.uniform(1.5, 2.2)
            self.background_elements["t_rex"].append({
                "pos": pos, 
                "scale": scale,
                "animation_offset": 0
            })
            
        else:
            # Elementos genéricos
            pos = (random.randint(60, SCREEN_WIDTH-60), random.randint(150, SCREEN_HEIGHT-100))
            scale = random.uniform(0.8, 1.2)
            
            if element_type not in self.background_elements:
                self.background_elements[element_type] = []
            
            self.background_elements[element_type].append({
                "pos": pos, 
                "scale": scale,
                "animation_offset": 0
            })

    def unlock_next_item(self, current_item_key):
        """Desbloqueia o próximo item da sequência."""
        items_order = ["pedra_lascada", "vara_pesca", "machado", 
                      "trabalhador", "caverna",
                      "diplodoco", "t_rex"]
        
        try:
            current_index = items_order.index(current_item_key)
            if current_index + 1 < len(items_order):
                next_item_key = items_order[current_index + 1]
                self.shop_items[next_item_key]["unlocked"] = True
        except ValueError:
            pass

    def check_era_advancement(self):
        """Verifica se o jogador pode avançar para a próxima era."""
        # Verifica se todos os itens foram comprados no máximo
        all_maxed = all(item["owned"] >= item["max_owned"] 
                       for item in self.shop_items.values() 
                       if item["unlocked"])
        
        self.can_advance_era = all_maxed
        return all_maxed

    def advance_era(self):
        """Avança para a próxima era."""
        if self.can_advance_era and self.bones >= self.next_era_cost:
            self.bones -= self.next_era_cost
            self.current_era += 1
            self.era_name = f"Era {self.current_era}"
            self.next_era_cost *= 10  # Próxima era custa 10x mais
            self.can_advance_era = False
            
            # Reset da loja com itens mais caros e poderosos
            self.reset_shop_for_new_era()
            return True
        return False

    def reset_shop_for_new_era(self):
        """Reseta a loja para uma nova era com itens mais poderosos."""
        era_multiplier = self.current_era
        
        for item in self.shop_items.values():
            item["owned"] = 0
            item["current_price_bones"] = int(item["base_price_bones"] * (era_multiplier ** 1.5))
            item["current_price_pernil"] = int(item["base_price_pernil"] * era_multiplier)
            item["bones_per_second"] *= era_multiplier
            if item["name"] != "Pedra Lascada":
                item["unlocked"] = False
            
        # Limpa elementos visuais
        for element_list in self.background_elements.values():
            element_list.clear()
        
        self.auto_bones_per_second = 0

    def trigger_random_event(self):
        """Dispara um evento aleatório."""
        events = [
            {
                "name": "Incêndio na Floresta",
                "description": "Um incêndio destruiu parte dos seus equipamentos!",
                "effect": lambda: self.lose_random_items(["machado", "fogueira"], 0.3),
                "severity": "medium"
            },
            {
                "name": "Tempestade Violenta", 
                "description": "Uma tempestade danificou suas armadilhas e tendas!",
                "effect": lambda: self.lose_random_items(["armadilha", "caverna"], 0.4),
                "severity": "medium"
            },
            {
                "name": "Invasão de Predadores",
                "description": "Predadores atacaram e roubaram seus recursos!",
                "effect": lambda: self.lose_resources(0.2, 0.1),
                "severity": "low"
            },
            {
                "name": "Meteoro Catastrófico",
                "description": "UM METEORO DESTRUIU TUDO! Você perdeu TUDO!",
                "effect": lambda: self.lose_everything(),
                "severity": "catastrophic"
            },
            {
                "name": "Doença na Tribo",
                "description": "Uma doença afetou seus trabalhadores!",
                "effect": lambda: self.lose_random_items(["trabalhador"], 0.5),
                "severity": "high"
            },
            {
                "name": "Enchente",
                "description": "Uma enchente levou suas varas de pesca!",
                "effect": lambda: self.lose_random_items(["vara_pesca"], 0.6),
                "severity": "medium"
            }
        ]
        
        # Eventos mais severos são mais raros
        weights = {
            "low": 0.4,
            "medium": 0.35,
            "high": 0.2,
            "catastrophic": 0.05
        }
        
        # Seleciona evento baseado na probabilidade
        rand = random.random()
        cumulative = 0
        selected_event = None
        
        for event in events:
            cumulative += weights[event["severity"]]
            if rand <= cumulative:
                selected_event = event
                break
        
        if selected_event:
            self.current_event = selected_event
            selected_event["effect"]()

    def lose_random_items(self, item_types, loss_percentage):
        """Perde uma porcentagem de itens específicos."""
        for item_type in item_types:
            if item_type in self.shop_items:
                item = self.shop_items[item_type]
                items_lost = max(1, int(item["owned"] * loss_percentage))
                items_lost = min(items_lost, item["owned"])
                
                item["owned"] -= items_lost
                self.auto_bones_per_second -= items_lost * item["bones_per_second"]
                self.auto_bones_per_second = max(0, self.auto_bones_per_second)
                
                # Remove elementos visuais correspondentes
                elements = self.background_elements.get(item["background_element"], [])
                for _ in range(min(items_lost, len(elements))):
                    if elements:
                        elements.pop()

    def lose_resources(self, bones_percentage, pernil_percentage):
        """Perde uma porcentagem dos recursos."""
        bones_lost = int(self.bones * bones_percentage)
        pernil_lost = int(self.pernil * pernil_percentage)
        
        self.bones = max(0, self.bones - bones_lost)
        self.pernil = max(0, self.pernil - pernil_lost)

    def lose_everything(self):
        """Perde TUDO - evento catastrófico."""
        self.bones = 0
        self.pernil = 0
        self.auto_bones_per_second = 0
        
        # Reseta todos os itens
        for item in self.shop_items.values():
            item["owned"] = 0
            item["current_price_bones"] = item["base_price_bones"]
            item["current_price_pernil"] = item["base_price_pernil"]
            if item["name"] != "Pedra Lascada":
                item["unlocked"] = False
        
        # Limpa todos os elementos visuais
        for element_list in self.background_elements.values():
            element_list.clear()

    def add_bones(self, amount):
        """Adiciona ossos (método auxiliar)."""
        self.bones += amount

    def apply_shop_discount(self):
        """Aplica desconto de 30% em todos os itens da loja."""
        for item in self.shop_items.values():
            item["current_price_bones"] = int(item["current_price_bones"] * 0.7)
            item["current_price_pernil"] = int(item["current_price_pernil"] * 0.7)

    def get_total_items_owned(self):
        """Retorna total de itens possuídos."""
        return sum(item["owned"] for item in self.shop_items.values())

    def get_total_max_items(self):
        """Retorna total máximo de itens."""
        return sum(item["max_owned"] for item in self.shop_items.values())

    def update_shop_scroll_limits(self):
        """Atualiza os limites de scroll da loja."""
        total_items = len(self.shop_items)
        item_height = 85
        visible_height = SCREEN_HEIGHT - 200  # Espaço para header e footer
        
        total_content_height = total_items * item_height
        if total_content_height > visible_height:
            self.max_shop_scroll = -(total_content_height - visible_height)
        else:
            self.max_shop_scroll = 0